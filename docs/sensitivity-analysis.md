# How sensitive are the findings?

We changed one design choice at a time, then compared the original Python recipe with the primary academic results. All five methods use the same population counts and output 80 scores. Alternative coefficients are +1, +0.75 and −0.55 for older dependency, older growth and working-age growth respectively. These coefficients came from the archived script and carry no empirical priority.

| Reference and coefficients | Rank changes / 80 | Band changes / 80 | Reversed M2−M1 signs / 32 | Dublin gap in 2042 | Mid-West gap in 2042 |
|---|---:|---:|---:|---:|---:|
| A · Pooled, equal | 0 | 0 | 0 | +1.470 | +0.995 |
| Pooled, alternative | 12 | 10 | 0 | +0.923 | +0.657 |
| Within each scenario and year, equal | 35 | 46 | 19 | +0.885 | −0.068 |
| B · Within each scenario and year, alternative | 33 | 49 | 19 | +0.511 | −0.029 |
| Pooled, equal, 2022 counted once | 0 | 6 | 0 | +1.642 | +1.103 |

Each rank comparison counts a changed position once per region, year and scenario. Band thresholds are re-estimated for each method from its reference scores. Each sign comparison counts a region and projection year once. All eight 2022 gaps are zero. The [full results](../data/sensitivity.csv) include these baseline rows. Differences in that file use unrounded values before six-decimal storage.

## Why the sign changes matter

The primary score is higher under M2 in all 32 projected region-year pairs. Grouping by scenario and year forces each group mean to zero. A region can lose ground relative to its peers while its score on the common scale rises. In 2042, five of eight regions change sign under B. Mid-West illustrates this distinction with a small negative peer-relative gap and a positive pooled gap.

Under both A and B, Mid-West ranks first and Dublin last in 2042 for both scenarios. The South-East moves from fifth to third in M2 and from fourth to second in M1 under B. The highest-ranked region also changes in 2027, from Border under A to South-East in M1 and Mid-West in M2 under B.

## Shared baseline

The fifth method fits both indicator standardisation and band thresholds on 72 rows, keeping one copy of each actual 2022 record. It scores all 80 rows for comparison. No regional ranking changes, but six observations change bands. Re-estimating only the indicator distributions and then fitting thresholds on all 80 scored rows would answer a different question.

## Limits

These comparisons measure sensitivity to specified assumptions. They provide no probability distribution for future migration or projected populations. Population growth and dependency share inputs. Review the dependency ratios and age counts alongside any composite comparison, especially where a small score difference changes the ranking.
