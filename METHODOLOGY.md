# Methodology, observations and limitations (Version 1)

Corrections are in [VERSION2.md](VERSION2.md).

## Cleaning and transformation in the original notebook
The workbook's loaded table has 46,411 rows and 16 columns. Transformations are light: filter to Florida, label other states as "United States", keep numeric columns for correlation, and skip map rows without coordinates or an overall rate. There is no missing-value recoding.

## Coverage analysis
- Overall rate distribution, national and Florida (30 bins with density curve).
- Florida map: red below 90 overall, blue at 90 or above.

## Original observations
The notebook describes what each chart shows and why it could help public health planning. It does not state numeric findings.

## Visual observations added during documentation (December 2026)
- Florida schools cluster mostly in the 90s for overall rate.
- Red points (below 90) appear in several parts of the state, visibly in the larger metro areas. Dense areas also hold more schools, so this is not a rate comparison.

## Limitations
1. `-1` is treated as a real rate (affects histograms, comparison, heatmap, and may color schools red on the map).
2. The map and charts use `overall`, not `mmr`; the Florida rows previewed show `mmr = -1`, so this is **not** a measles-specific coverage measure for Florida.
3. "United States" excludes Florida and only covers states in the dataset.
4. The heatmap includes identifiers and coordinates (`index`, `lat`, `lng`) and an empty `district` column.
5. The notebook text calls map points "districts"; they are schools.
6. The 90 threshold was chosen in the code. About 95% is the level commonly cited for measles community protection.
7. School years differ by state, and unweighted school rates ignore enrollment size.

## Recommended next version
Recode `-1` as missing, report the share not reported by state, use MMR where available, weight by enrollment, compare against 95%, and aggregate by county.
