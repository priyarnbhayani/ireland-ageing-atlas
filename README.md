# Ireland Regional Ageing Atlas

[Explore the live atlas](https://priyarnbhayani.github.io/ireland-ageing-atlas/)

**How could the balance between older and working-age residents change across Ireland’s eight regions by 2042?** The Atlas compares high and moderate migration assumptions using the Central Statistics Office’s 2023–2042 regional population projections.

**[Open the dashboard file](index.html)** · [Full desktop view](assets/desktop.png) · [Mobile view](assets/mobile.png) · [Methodology](docs/methodology.md) · [Data and attribution](data/README.md)

[Download the standalone dashboard](https://raw.githubusercontent.com/priyarnbhayani/ireland-ageing-atlas/main/index.html) and open it in a browser to explore the five linked views. On GitHub, use **Download raw file**. The dashboard works offline without a server or installation.

[![Desktop Atlas showing the M2 regional age structure and Mid-West and Dublin trajectories](assets/desktop-preview.png)](index.html)

## What stands out in 2042?

Under moderate migration (M2), Mid-West has the highest index score and Dublin the lowest. **All eight regions still fall in the high band** relative to the full 2022–2042 distribution. This distinction matters for planners comparing regions while demographic conditions change across Ireland.

| 2042 observation | Evidence | Planning question |
|---|---|---|
| Mid-West has the highest older dependency ratio under M2 | 40.2 people aged 65+ per 100 aged 15–64, with a score of 3.270 | Where might age structure warrant a closer review of service access? |
| Dublin has the largest score difference between scenarios | 1.064 in M2 and −0.406 in M1, a gap of +1.470 points | How dependent is the assessment on migration assumptions? |
| Mid-East has the fastest growth of the older population under M2 | +107.27% from 2022 | How might the number of people needing services change even where relative pressure ranks lower? |

To investigate, choose **M2**, set the year to **2042**, and select **Mid-East**. Switch the trajectory metric from older dependency to 65+ growth. The two measures tell different stories because the working-age population also changes.

## How to read the five views

1. Choose a region and compare its 2022 and 2042 values.
2. Switch migration scenarios and check how the region’s ranking changes.
3. Compare the older population share with the dependency ratio. A larger older population does not always imply the same change in the working-age population.

| View | Design and interaction |
|---|---|
| Regional age structure | Select a region in the ranked list. Stacked bars compare age shares while adjacent population counts show scale. |
| Regional trajectory | Compare two regions over time. Solid and dashed lines distinguish the series. Select a point to change the year. |
| Pressure compass | Read working-age growth horizontally and older dependency vertically. Circle area represents population. |
| Migration gap | Signed bars show M2 minus M1, ordered by absolute difference. The shared baseline has zero gap. |
| Pressure ribbon | Select a region and year together. Fixed colours and numeric labels show whether higher scores persist. |

The five views prioritise comparisons across time and assumptions over geographic area. Keyboard users can move through controls with Tab, adjust the year with arrow keys and select chart elements with Enter or Space. Escape dismisses tooltips. The regional data table provides the selected observations in text.

## Analytical workflow

```mermaid
flowchart TD
    A[CSO Table 2.2] --> B[104 region and time records]
    B --> C[Select M1 and M2 with shared 2022 baseline]
    C --> D[Derive dependency and population growth]
    D --> E[Pooled index and pressure bands]
    D --> F[Compare five methods]
    E --> G{Match all 80 academic records?}
    G -->|Yes| H[Processed CSV and offline Atlas]
    G -->|No| I[Stop and report differences]
    F --> J[Rank, band and scenario comparisons]
```

**Primary score** = standardised older dependency + standardised growth of the 65+ population − standardised growth of the working-age population. All three terms use a common 80-row reference and population standard deviation. Growth uses the same region’s 2022 count. The [methodology](docs/methodology.md) explains the bands, rounding and overlapping inputs.

### What changed from the academic package?

The submitted dashboard and report used a pooled equal-weight score. The accompanying Python script standardised each year and scenario separately and applied different weights. This edition reconstructs the dashboard results directly from published population counts. It preserves all 80 original scores and bands.

[Five-method sensitivity analysis](docs/sensitivity-analysis.md) shows that the alternative script would change **33 regional positions and 49 band assignments**. Counting the shared baseline once for both standardisation and band thresholds changes six bands and no rankings. See the [400-row comparison](data/sensitivity.csv).

## Reproduce the analysis

Python 3.10 or later is sufficient for the build and numerical tests. Run these commands from the repository root.

```sh
python src/preprocess_cso_regional_pressure.py
python -m unittest discover -s tests -v
```

The default build uses [the official table snapshot](data/table_2_2.csv). It checks the derived rows against [the academic CSV](data/academic.csv) before updating [the processed dataset](data/regional_pressure_processed.csv), sensitivity results and embedded dashboard data. For an optional live source check, run `python src/preprocess_cso_regional_pressure.py --fetch`. See [provenance](data/README.md) and the [data dictionary](data/DATA_DICTIONARY.md).

For optional browser validation, install the testing dependency in a virtual environment with Google Chrome available locally.

```sh
python -m pip install -r requirements.txt
python tests/browser_check.py
```

This checks local file operation with networking disabled, exercises the controls and refreshes the desktop and mobile screenshots in `assets/`.

## Scope and limitations

The Ireland Regional Ageing Atlas compares how the age structure of the population and dependency ratios could change across Irish regions by 2042 under two migration scenarios. Population figures are in thousands. The pressure score combines standardised indicators to compare regions. I created it for this visualisation. The CSO does not publish that score.

Migration paths are scenario assumptions. The index summarises demographic conditions, with no measured effect on healthcare costs, labour participation or demand for services. Its inputs overlap and its bands depend on the selected reference period. A change of rank alone is insufficient grounds for resource allocation. The release’s age counts are rounded, so sums can differ slightly from published totals.

## Author and sources

**Priya RN Bhayani** developed the original research question, demographic visualisation and coordinated interactions for UCD Information Visualisation. This portfolio edition adds a reconstructed source pipeline, sensitivity checks, tests and interface refinements with AI assistance.

- Central Statistics Office, Ireland. [Regional Population Projections 2023–2042, Table 2.2](https://www.cso.ie/en/releasesandpublications/ep/p-rpp/regionalpopulationprojections2023-2042/regionalpopulationprojectionsresults/), released 29 January 2025. Reference tables [PEC26](https://data.cso.ie/table/PEC26) and [PEC28](https://data.cso.ie/table/PEC28).
- Statistical data © Government of Ireland, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). [CSO copyright policy](https://www.cso.ie/en/aboutus/whoweare/copyrightpolicy/). Data reshaped and indicators derived for this analysis. The index is independent of the CSO.

[Research portfolio](portfolio/README.md) · [Other offline examples](portfolio/demos)
