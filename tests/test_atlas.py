"""Independent arithmetic checks against approved academic results and official counts."""
import hashlib
import json
import math
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import preprocess_cso_regional_pressure as atlas


class AtlasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = atlas.read_csv("table_2_2.csv")
        cls.rows = atlas.derive(cls.raw)
        cls.primary, cls.bounds = atlas.evaluate(cls.rows, "pooled")
        cls.index = {atlas.key(r): r for r in cls.primary}
        cls.sensitivity = atlas.compare(cls.rows)

    def test_snapshot_identity(self):
        for name, digest in [
            ("academic.csv","6e16fe6fbd616486ede79523bc8c52dd244dc92a85354f8fa04b481c5750a26d"),
            ("table_2_2.csv","7fa0479cd2173c6e6914c7c3472ac16d18b84340220e6f38ccbff83d8fbe6cd3")]:
            self.assertEqual(hashlib.sha256((atlas.DATA/name).read_bytes()).hexdigest(), digest.lower())

    def test_coverage(self):
        self.assertEqual(len(self.raw),104)
        self.assertEqual(len(self.rows),80)
        self.assertEqual(len(self.index),80)
        self.assertEqual(len(atlas.REGIONS),8)
        self.assertEqual(set(self.index),{(s,y,r) for s in ("M1","M2")
                         for y in range(2022,2043,5) for r in atlas.REGIONS})
        for bad in [self.raw[:-1], self.raw + self.raw[:1]]:
            with self.assertRaises(ValueError):
                atlas.derive(bad)

    def test_official_counts_and_totals(self):
        reference = {atlas.key(x): x for x in self.raw}
        differences = 0
        for (s,y,r), row in self.index.items():
            raw = reference["Actual" if y==2022 else s,y,r]
            for field in atlas.FIELDS.values():
                self.assertEqual(row[field],float(raw[field]))
            delta = abs(row["pop_total_k"]-row["pop_total_calc_k"])
            self.assertLessEqual(delta,.100001)
            differences += delta > .0001
        self.assertEqual(differences,19)

    def test_growth_and_dependency(self):
        for (s,y,r), v in self.index.items():
            baseline = self.index[s,2022,r]
            for col, field in [("older","pop_65_plus_k"),("working_age","pop_15_64_k"),("total","pop_total_k")]:
                self.assertAlmostEqual(v[col+"_growth_pct_since_2022"],
                    (v[field]-baseline[field])*100/baseline[field])
            self.assertAlmostEqual(v["old_dependency_ratio"], 100*v["pop_65_plus_k"]/v["pop_15_64_k"])
            self.assertAlmostEqual(v["total_dependency_ratio"],
                100*(v["pop_65_plus_k"]+v["pop_0_14_k"])/v["pop_15_64_k"])

    def test_pooled_formula(self):
        def z(row, field):
            nums = [x[field] for x in self.rows]
            avg = sum(nums)/80
            return (row[field]-avg)/math.sqrt(sum((a-avg)**2 for a in nums)/80)
        for v in self.primary:
            self.assertAlmostEqual(v["pressure_index"],z(v,"old_dependency_ratio")
                +z(v,"older_growth_pct_since_2022")-z(v,"working_age_growth_pct_since_2022"))
        self.assertAlmostEqual(self.bounds[0],-.5840141476)
        self.assertAlmostEqual(self.bounds[1],.2034053533)

    def test_regression_and_rankings(self):
        self.assertEqual(atlas.reconcile(atlas.rounded(self.primary)),[])
        self.assertEqual(round(self.index["M2",2042,"Mid-West"]["pressure_index"],3),3.270)
        self.assertEqual(round(self.index["M2",2042,"Dublin"]["pressure_index"],3),1.064)
        self.assertEqual(round(self.index["M2",2042,"Mid-East"]["older_growth_pct_since_2022"],2),107.27)
        for s in atlas.SCENARIOS:
            for y in atlas.YEARS:
                expected = sorted([x for x in atlas.read_csv("academic.csv") if atlas.key(x)[:2]==(s,y)],
                                  key=lambda r:-float(r["pressure_index"]))
                actual = sorted([x for x in self.sensitivity[:80] if atlas.key(x)[:2]==(s,y)],key=lambda r:r["rank"])
                self.assertEqual([x["region"] for x in expected],[x["region"] for x in actual])

    def test_sensitivity(self):
        self.assertEqual(len(self.sensitivity),400)
        for method, expected in zip(atlas.METHODS,[(0,0,0),(12,10,0),(35,46,19),(33,49,19),(0,6,0)]):
            alt = [r for r in self.sensitivity if r["method"]==method]
            pairs = list(zip(self.sensitivity[:80],alt))
            self.assertEqual((sum(a["rank"]!=b["rank"] for a,b in pairs),
                sum(a["band"]!=b["band"] for a,b in pairs),
                sum(a["gap_m2_minus_m1"]*b["gap_m2_minus_m1"]<0 for a,b in pairs if a["scenario"]=="M2")),expected)
            for x in alt:
                if x["year"]==2022:
                    self.assertEqual(x["gap_m2_minus_m1"],0)
                    self.assertTrue(math.isfinite(x["score"]))
                else:
                    if method=="pooled":
                        self.assertGreater(x["gap_m2_minus_m1"],0)
                if x["scenario"]=="M1":
                    other=next(a for a in alt if atlas.key(a)==("M2",x["year"],x["region"]))
                    self.assertAlmostEqual(other["score"]-x["score"],x["gap_m2_minus_m1"],delta=.0000011)

    def test_outputs_and_dashboard(self):
        text = (ROOT/"index.html").read_text(encoding="utf8")
        embedded = json.JSONDecoder().raw_decode(text.split("const DATA = ")[1])[0]
        self.assertEqual(embedded,atlas.rounded(self.primary))
        for filename, rows in [("regional_pressure_processed.csv",embedded),("sensitivity.csv",self.sensitivity)]:
            self.assertEqual(atlas.read_csv(filename),[{k:str(v) for k,v in row.items()} for row in rows])

    def test_mismatch_guard(self):
        changed = atlas.rounded(self.primary)
        changed[0]["pop_total_k"]+=1
        self.assertEqual(len(atlas.reconcile(changed)),1)


if __name__=="__main__":
    unittest.main()
