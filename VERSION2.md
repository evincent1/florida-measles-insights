# Version 2: data-quality correction

Version 1 is preserved unchanged (notebook, transcribed code and charts). Version 2 is a later quality review, built with AI assistance in December 2026.

## What was wrong
Version 1 treated `-1` as a real vaccination rate.

## What the dataset documentation says
The [source README](https://github.com/WSJ/measles-data) marks `mmr` and `overall` as optional fields. **It does not define `-1`.** Treating it as "not reported" is an inference, based on two checks: a percentage cannot be negative, and many states have `-1` for every school in one rate column while reporting the other.

## Corrections
1. `-1` set to missing in `mmr` and `overall`.
2. One `xper` value above 100% set to missing.
3. Florida compared only with other states that report an overall rate.
4. Identifiers and coordinates removed from the correlation matrix.
5. Four Florida rows with coordinates outside the state left off the map (they stay in the statistics).
6. A 95% band added beside the original 90% threshold.

## Effect (overall rate, share of schools)
| Measure | Version 1 | Version 2 |
|---|---|---|
| Other states: median | 79.0 | 95.0 |
| Other states: mean | 49.5 | 92.0 |
| Other states: below 90 | 58.2% | 23.1% |
| Florida: mean | 92.3 | 92.5 |
| Florida: below 90 | 18.6% | 18.3% |
| Florida schools shown red (below 90) | 416 | 410 (406 mapped) |
| Correlation, MMR vs overall | -0.33 | 0.90 |

## Version 2 findings (descriptive)
- Florida reports **no MMR rate for any of its 2,242 schools**, so this is not a measles-specific measure for Florida.
- Florida overall rate: median 94.4, enrollment-weighted mean 93.1; 57.1% of reporting schools are below 95.
- Against other reporting states, Florida has fewer schools below 90 (18.3% vs 23.1%) but more below 95 (57.1% vs 44.9%).
- 15 of 32 states report no overall rate and 11 report no MMR rate.

![Map](v2-florida-map.png)
![Florida](v2-florida-histogram.png)
![Comparison](v2-florida-vs-others.png)
![National](v2-national-histogram.png)
![Correlation](v2-correlation.png)

## Quality assurance lesson
A sentinel value passed every technical step: the code ran and the charts looked plausible. It was caught by asking whether each value was possible. For any new dataset: check ranges first, count missing-value codes by group, compare only like with like, and validate coordinates before mapping.

## Limits
School years, grade coverage and reporting rules differ by state. Unweighted school rates are not population coverage. This analysis does not predict or explain any outbreak, and no later events are included.

Run: `python v2_measles_analysis.py data/measles.csv`. Per-state reporting: [v2-reporting-completeness.csv](v2-reporting-completeness.csv).
