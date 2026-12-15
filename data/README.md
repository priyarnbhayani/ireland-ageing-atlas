# Data provenance

The [Central Statistics Office regional population projections](https://www.cso.ie/en/releasesandpublications/ep/p-rpp/regionalpopulationprojections2023-2042/regionalpopulationprojectionsresults/) were released on 29 January 2025. The source for this reconstruction is **Table 2.2**, in thousands of people. Retrieved 14 December 2026. The original academic extraction file was unavailable. The new source snapshot was independently transcribed by a parser from the official HTML table.

© Government of Ireland. Statistical information from the Central Statistics Office, Ireland, is reused under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) in accordance with the [CSO copyright policy](https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/). Changes include reshaping, filtering, baseline duplication, growth and ratio calculations, standardisation, ranking and classification. The CSO does not produce or endorse this index. The licence statement concerns the statistical information.

## Reconciliation

| File | Origin and role |
|---|---|
| [table_2_2.csv](table_2_2.csv) | 104 rows. Eight actual 2022 records and 96 projections across 2027, 2032, 2037 and 2042 for M1, M2 and M3. Retain all scenarios to preserve the published context. |
| [academic.csv](academic.csv) | Frozen comparison copy of the processed academic CSV. Never used to supply inputs to the index. |
| [regional_pressure_processed.csv](regional_pressure_processed.csv) | Reconstructed primary analysis of 80 rows. The two migration scenarios each include the same eight 2022 records. |
| [sensitivity.csv](sensitivity.csv) | Five methods applied to 80 rows each. Each scenario pair shares the same signed M2 minus M1 gap. |

The primary study covers M1 and M2 only. The 80 region, year and scenario keys agree exactly. All 320 selected age-group and total counts agree with the submission. All derived fields match at the recorded precision, including the 80 score and band pairs. The inputs have one decimal place in thousands. In 19 of the 80 observations, adding the published age groups differs from the published total by 0.1 thousand (100 people), consistent with independent rounding. Both totals are retained. The published total is the denominator of age shares. Age shares may therefore sum to slightly more or less than 100%.

The original submission cites [PEC26](https://data.cso.ie/table/PEC26) and [PEC28](https://data.cso.ie/table/PEC28). The rebuild computes ratios from the released Table 2.2 populations. No claim is made that a separately downloaded ratio series matches at higher precision.

## Reproduction and safeguards

From the repository root, run `python src/preprocess_cso_regional_pressure.py` for the offline rebuild. Use `--html path/to/release.html` for a saved CSO release page or `--fetch` to retrieve it online. The parser checks table shape, age cells, regions and dates. The script compares the selected results against the academic record before writing outputs. The tests also check snapshot hashes, including the out-of-scope M3 data. A later source revision warrants a separate provenance review before adopting any new values.

SHA-256 of the reconstructed official-source CSV

```
7fa0479cd2173c6e6914c7c3472ac16d18b84340220e6f38ccbff83d8fbe6cd3
```
