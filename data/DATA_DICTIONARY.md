# Data dictionary

The unit of analysis is a region in a year under one migration assumption. CSV files are UTF-8. Numeric population values are in thousands. Year is an integer. The combination of scenario, year and region is unique within each method.

| Field | Definition |
|---|---|
| scenario, scenario_label | M1 high migration or M2 moderate migration. The official snapshot additionally uses Actual and M3. |
| year | 2022 observed, then four five-year projection points through 2042 |
| region, nuts2_group | NUTS-3 region and the broad regional grouping used to filter the dashboard |
| pop_0_14_k, pop_15_64_k, pop_65_plus_k | Counts in the three age groups |
| pop_total_k, pop_total_calc_k | Published total and independently summed age-group total |
| young_dependency_ratio, old_dependency_ratio, total_dependency_ratio | Ages 0–14, 65+, or both per 100 people aged 15–64 |
| older_share_pct, working_age_share_pct, youth_share_pct | Percentage of published total aged 65+, 15–64 and 0–14 respectively |
| base_total_k, base_65_plus_k, base_15_64_k | Same-region 2022 populations |
| base_old_dependency_ratio, base_total_dependency_ratio | Same-region 2022 dependency measures |
| total_growth_pct_since_2022, older_growth_pct_since_2022, working_age_growth_pct_since_2022 | Percentage change from the corresponding 2022 count |
| old_dependency_pp_change_since_2022, total_dependency_pp_change_since_2022 | Subtraction of the 2022 ratio from the current ratio, in people per 100 working-age residents. The original column names are preserved. |
| pressure_index | Unitless composite stored to three decimals |
| pressure_band | Lower, Moderate or High pressure relative to the pooled thresholds |
| method, score, rank, band | Sensitivity method, index to six decimals, descending regional position within year and scenario, and classification for that method |
| gap_m2_minus_m1 | M2 minus M1 score in index points for the same year and region. Positive means M2 is higher. |

The dashboard uses stored three-decimal values for interactive differences. The sensitivity CSV takes differences before rounding, so the final displayed digit may differ.
