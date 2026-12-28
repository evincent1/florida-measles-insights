# Florida Measles Insights

| Type | Status | Data | Public release |
|---|---|---|---|
| Independent analytics project | Exploratory analysis | Public WSJ dataset (CC BY-SA 4.0), not stored here | Candidate, after owner review |

## Overview and objectives
Independent exploratory analysis of school-level vaccination coverage, focused on Florida: distributions, a Florida comparison, a correlation heatmap and a school map. Florida records carry an overall vaccination rate only, with no measles-specific (MMR) rate, so this is not a measles-coverage analysis for Florida. It is **descriptive only**. It does not predict or explain any outbreak, and it references no later events.

## Data source and attribution
School vaccination data compiled by The Wall Street Journal (Dylan Moriarty, Taylor Umlauf, Brianna Abbot): https://github.com/WSJ/measles-data, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Florida rates are for 2018-19. The dataset is not copied here. Map tiles: © OpenStreetMap contributors.

## Technologies used
Python, pandas, NumPy, Matplotlib, Seaborn, Folium, DataCamp DataLab.

## My contribution and AI assistance
I built the notebook analysis. AI use during the original notebook was not documented. The limitations review in METHODOLOGY.md was added with AI assistance in December 2026 and is **not** part of my original observations.

## Two versions
- **Version 1** is my original exploratory analysis, preserved unchanged.
- **Version 2** corrects a data-quality error: Version 1 plotted `-1` (inferred to mean "not reported") as a real rate, which badly distorted the state comparison and correlations. See [VERSION2.md](VERSION2.md).

Use Version 2 for any finding.

## Technical evidence
Version 2 map:

![Florida school map, Version 2](v2-florida-map.png)

| File | Content |
|---|---|
| [measles_v1_original.ipynb](measles_v1_original.ipynb) | Original notebook with saved outputs (Version 1) |
| [v1-geographic-heatmap-export.html](v1-geographic-heatmap-export.html) | Earlier heat map export from the workspace; its code is not in the notebook and it includes `-1` values. Download to view |
| [VERSION2.md](VERSION2.md), [v2_measles_analysis.py](v2_measles_analysis.py) | Corrected analysis, findings and QA lesson |
| [measles_analysis.py](measles_analysis.py) | Original notebook code, transcribed unchanged |
| [METHODOLOGY.md](METHODOLOGY.md) | Methods, observations and limitations |
| [output-us-histogram.png](output-us-histogram.png) | National distribution |
| [output-florida-histogram.png](output-florida-histogram.png) | Florida distribution |
| [output-florida-vs-us.png](output-florida-vs-us.png) | Florida vs. other states |
| [output-correlation-heatmap.png](output-correlation-heatmap.png) | Correlation heatmap |

## How to run
Download `measles.csv` from the source to `data/`, check the file name and columns match, then `pip install -r requirements.txt` and run the cells in a notebook. This repository copy has not been re-run against a fresh download. `measles_analysis.py` is a transcription of notebook cells and runs only in a notebook; use `v2_measles_analysis.py` as a script. Versions in `requirements.txt` were tested with Python 3.13.

## Links
- [Original DataCamp workspace](https://www.datacamp.com/datalab/w/e2970261-68d3-4695-a04f-c147e9e3a5f2) (viewable by anyone with the link)

---
Maintained by Eryka Vincent, MSHI, PMP®. Private repository: restricted-access technical evidence.
This documentation was organized with AI assistance (Claude) in December 2026 from existing project materials.

## Presentation files

[PowerPoint](presentations/florida-measles-insights-executive-presentation.pptx) | [PDF](presentations/florida-measles-insights-executive-presentation.pdf) | [Folder](presentations/)
