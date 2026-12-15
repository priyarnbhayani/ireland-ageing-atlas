"""Rebuild the Atlas from Table 2.2. No network access unless --fetch is used."""
import argparse
import csv
import html
import json
import re
import statistics
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
URL = "https://www.cso.ie/en/releasesandpublications/ep/p-rpp/regionalpopulationprojections2023-2042/regionalpopulationprojectionsresults/"
YEARS = (2022, 2027, 2032, 2037, 2042)
SCENARIOS = {"M1": "High migration scenario", "M2": "Moderate migration scenario"}
GROUPS = {"Northern & Western": ("Border", "West"),
          "Eastern & Midland": ("Dublin", "Mid-East", "Midland"),
          "Southern": ("Mid-West", "South-East", "South-West")}
REGIONS = {r: group for group, regions in GROUPS.items() for r in regions}
FIELDS = {"0-14": "pop_0_14_k", "15-64": "pop_15_64_k", "65+": "pop_65_plus_k", "Total": "pop_total_k"}
INDICATORS = ("old_dependency_ratio", "older_growth_pct_since_2022", "working_age_growth_pct_since_2022")
METHODS = ("pooled", "pooled_weighted", "grouped", "grouped_weighted", "single_baseline")


def extract(page):
    """Reshape the published HTML table. Reject an unexpected table layout."""
    table, = [s for s in re.findall(r"<table\b.*?</table>", page, re.S | re.I)
              if "Table 2.2 Actual and projected regional populations" in s]
    records = {}
    scenario = None
    for row in re.findall(r"<tr\b.*?</tr>", table, re.S | re.I):
        cells = [html.unescape(re.sub("<.*?>", "", c)).strip()
                 for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S | re.I)]
        if len(cells) != 10:
            continue
        label, age, *values = cells
        if label == "Actual":
            regions = values
            if set(regions) != set(REGIONS):
                raise ValueError("Unexpected regions")
            scenario = "Actual"
        elif label in {"M1", "M2", "M3"}:
            scenario = label
        elif age in FIELDS:
            if label:
                year = int(label)
            for region, value in zip(regions, values):
                entry = records.setdefault((scenario, year, region),
                                           dict(scenario=scenario, year=year, region=region))
                if FIELDS[age] in entry:
                    raise ValueError("Duplicate age cell")
                entry[FIELDS[age]] = float(value.replace(",", ""))
    return list(records.values())


def read_csv(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write_csv(name, rows):
    with (DATA / name).open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def key(row):
    return row["scenario"], int(row["year"]), row["region"]


def derive(source):
    raw = {key(r): {k: float(r[k]) for k in FIELDS.values()} for r in source}
    expected = {(s, y, region) for region in REGIONS for y in YEARS
                for s in (["Actual"] if y == 2022 else ["M1", "M2", "M3"])}
    if set(raw) != expected or len(raw) != len(source):
        raise ValueError("Expected 104 unique Table 2.2 rows")
    result = []
    for scenario, label in SCENARIOS.items():
        for year in YEARS:
            for region in sorted(REGIONS):
                base = raw["Actual", 2022, region]
                pop = raw["Actual" if year == 2022 else scenario, year, region]
                row = dict(scenario=scenario, scenario_label=label, year=year,
                           region=region, nuts2_group=REGIONS[region], **pop)
                young, work, old, total = [pop[k] for k in FIELDS.values()]
                row["pop_total_calc_k"] = young + work + old
                for name, count in (("young", young), ("old", old), ("total", young + old)):
                    row[name + "_dependency_ratio"] = 100 * count / work
                for name, count in (("older", old), ("working_age", work), ("youth", young)):
                    row[name + "_share_pct"] = 100 * count / total
                for field, name in (("total", "total"), ("65_plus", "older"), ("15_64", "working_age")):
                    col = "pop_" + field + "_k"
                    row["base_" + field + "_k"] = base[col]
                    row[name + "_growth_pct_since_2022"] = 100 * (pop[col] / base[col] - 1)
                for name, count in (("old", base["pop_65_plus_k"]),
                                    ("total", base["pop_0_14_k"] + base["pop_65_plus_k"])):
                    ratio = name + "_dependency_ratio"
                    row["base_" + ratio] = 100 * count / base["pop_15_64_k"]
                    row[name + "_dependency_pp_change_since_2022"] = row[ratio] - row["base_" + ratio]
                result.append(row)
    return result


def percentile(values, p):
    ordered = sorted(values)
    position = (len(ordered) - 1) * p
    j = int(position)
    return ordered[j] + (ordered[j+1] - ordered[j]) * (position-j)


def evaluate(rows, method, single_cutoffs=True):
    """Score all 80 rows. Only reference fitting changes in the single-baseline case."""
    if method not in METHODS:
        raise ValueError(method)
    weights = (1, .75, -.55) if method.endswith("weighted") else (1, 1, -1)
    reference = [r for r in rows if not (method == "single_baseline" and key(r)[:2] == ("M2", 2022))]
    def pool(r):
        return key(r)[:2] if method.startswith("grouped") else ()
    params = {}
    for group in {pool(r) for r in rows}:
        params[group] = []
        for field in INDICATORS:
            vals = [r[field] for r in reference if pool(r) == group]
            params[group].append((statistics.mean(vals), statistics.pstdev(vals)))
    def score(r):
        return sum(w * (r[field] - mu) / sd if sd else 0.0
                   for field, w, (mu, sd) in zip(INDICATORS, weights, params[pool(r)]))
    sample = [score(r) for r in (reference if single_cutoffs else rows)]
    lo, hi = [percentile(sample, p) for p in (.33, .66)]
    output = []
    for row in rows:
        value = score(row)
        band = "Lower" if value <= lo else "Moderate" if value <= hi else "High"
        output.append(dict(row, pressure_index=value, pressure_band=band+" pressure"))
    return output, (lo, hi)


def compare(rows):
    results = []
    for method in METHODS:
        scored, limits = evaluate(rows, method)
        table = {key(r): r for r in scored}
        for row in scored:
            s, y, region = key(row)
            value = row["pressure_index"]
            rank = 1 + sum(table[s, y, r]["pressure_index"] > value for r in REGIONS)
            gap = table["M2", y, region]["pressure_index"] - table["M1", y, region]["pressure_index"]
            results.append(dict(method=method, scenario=s, year=y, region=region,
                                score=round(value, 6), rank=rank, band=row["pressure_band"],
                                gap_m2_minus_m1=round(gap, 6)))
    return results


def rounded(rows):
    return [{k: round(v, 3) if isinstance(v, float) else v for k, v in r.items()} for r in rows]


def reconcile(rows):
    academic = read_csv("academic.csv")
    lookup = {key(r): r for r in academic}
    if len(lookup) != 80 or len(academic) != 80 or set(lookup) != set(map(key, rows)):
        raise ValueError("Inconsistent academic keys")
    errors = []
    for r in rows:
        old = lookup[key(r)]
        for field, v in r.items():
            if (float(old[field]) if isinstance(v, (int, float)) else old[field]) != v:
                errors.append((key(r), field, old[field], v))
    return errors


def main():
    parser = argparse.ArgumentParser()
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--fetch", action="store_true")
    source.add_argument("--html", type=Path)
    args = parser.parse_args()
    if args.fetch:
        with urllib.request.urlopen(URL, timeout=30) as resp:
            source_rows = extract(resp.read().decode("utf-8"))
    elif args.html:
        source_rows = extract(args.html.read_text(encoding="utf-8"))
    else:
        source_rows = read_csv("table_2_2.csv")
    rows = derive(source_rows)
    primary, limits = evaluate(rows, "pooled")
    clean = rounded(primary)
    errors = reconcile(clean)
    if errors:
        raise ValueError(f"{len(errors)} mismatches with academic.csv, no outputs written: {errors[:10]}")
    if args.fetch or args.html:
        write_csv("table_2_2.csv", source_rows)
    write_csv("regional_pressure_processed.csv", clean)
    write_csv("sensitivity.csv", compare(rows))
    dashboard = ROOT / "index.html"
    text = dashboard.read_text(encoding="utf8")
    start = text.index("const DATA = ") + len("const DATA = ")
    _, end = json.JSONDecoder().raw_decode(text, start)
    dashboard.write_text(text[:start] + json.dumps(clean, ensure_ascii=False) + text[end:], encoding="utf8", newline="\n")
    print("80 academic observations verified. Cut points", limits)


if __name__ == "__main__":
    main()
