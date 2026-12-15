# Measuring relative demographic pressure

## Question and scope

How do regional age structures change from 2022 to 2042 under high and moderate migration assumptions? The Atlas covers eight Irish NUTS-3 regions at five-year intervals. It uses a common comparison scale to preserve changes over time. The 2022 observation for each region belongs to both trajectories. This gives 80 equally weighted observations, of which 72 are distinct region-year-scenario records after removing the shared baseline copies. Regions are not weighted by population.

## From populations to the index

For each region, let $O_t$ be the population aged 65+ and $W_t$ the population aged 15–64. Both come from the same row of Table 2.2. The baseline uses the same region's observed population in 2022.

$$D=100 O_t/W_t,\qquad G_O=100(O_t/O_{2022}-1),\qquad G_W=100(W_t/W_{2022}-1).$$

Older dependency is a ratio per 100 working-age residents. Growth is a percentage. Age is a demographic proxy and does not establish employment, care needs or financial dependence.

For each indicator independently, compute its mean and population standard deviation (ddof 0) across the 80 rows. Define $Z(X)=(X-\mu_X)/\sigma_X$. A constant indicator contributes zero. This matters when comparing only the eight baseline rows, where both growth terms are constant.

$$P_A=Z(D)+Z(G_O)-Z(G_W).$$

A one-standard-deviation increase in either of the first two variables adds one index point. A corresponding increase in working-age growth subtracts one point. This convention is transparent, but the choice of coefficients is a judgement. The dependency ratio already uses both age groups, so the three terms overlap. Equal coefficients do not guarantee equal contributions to variation.

## Interpretation and boundaries

Compute the 33rd and 66th percentiles over unrounded scores. For probability p, linearly interpolate at position (n − 1) × p in the zero-indexed sorted array. The reference thresholds are approximately −0.584014 and 0.203405. Values at either threshold go into the lower adjoining band. There are 27 lower, 26 moderate and 27 high observations. These cut points are descriptive. They do not designate a service threshold.

All calculations use unrounded intermediate values. The CSV stores scores to three decimals. The Atlas displays two decimals and exposes the stored precision in the table. Ranking orders regions by descending score within the selected year and scenario. Filters never refit the reference distribution or the colour scale. The displayed scenario comparison subtracts M1 from M2 for matching regions and years and orders bars by absolute difference.

In 2042 under M2, Dublin ranks eighth at 1.064, yet all eight regions exceed the global high-band threshold. A low rank among peers can coexist with a high score compared with earlier observations. A negative score indicates relative position, not population decline.

## Version policy

The 2025 release, the 80-row definition and the comparison CSV form a fixed reference for this edition. Adding years, scenarios or new boundaries can change every standardised score. Treat an updated reference as a new series and retain this edition for comparisons. See the [five-method comparison](sensitivity-analysis.md).
