# Florida Measles Insights

## Overview and objectives
Independent exploratory analysis of school-level vaccination coverage, focused on Florida: distributions, a Florida comparison, a correlation heatmap and a school map. It is **descriptive only**. It does not predict or explain any outbreak, and it references no later events.

## Data source and attribution
School vaccination data compiled by The Wall Street Journal (Dylan Moriarty, Taylor Umlauf, Brianna Abbot): https://github.com/WSJ/measles-data, licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Florida rates are for 2018-19. The dataset is not copied here. Map tiles: © OpenStreetMap contributors.

## Technologies used
Python, pandas, NumPy, Matplotlib, Seaborn, Folium, DataCamp DataLab.

## My contribution and AI assistance
I built the notebook analysis. AI use during the original notebook was not documented. The limitations review in METHODOLOGY.md was added with AI assistance in December 2026 and is **not** part of my original observations.

## Read this before using any chart
The value `-1` appears to mean "rate not reported," and the notebook plots it as a real rate. This creates the large bar near zero nationally (about 20,000 of 46,411 schools) and distorts the Florida comparison and correlations.

## Technical evidence
![Florida school map](output-florida-map.png)

| File | Content |
|---|---|
| [measles_analysis.py](measles_analysis.py) | Original notebook code, transcribed unchanged |
| [METHODOLOGY.md](METHODOLOGY.md) | Methods, observations and limitations |
| [output-us-histogram.png](output-us-histogram.png) | National distribution |
| [output-florida-histogram.png](output-florida-histogram.png) | Florida distribution |
| [output-florida-vs-us.png](output-florida-vs-us.png) | Florida vs. other states |
| [output-correlation-heatmap.png](output-correlation-heatmap.png) | Correlation heatmap |

## How to run
Download `measles.csv` from the source to `data/`, check the file name and columns match, then `pip install -r requirements.txt` and run the cells in a notebook. This repository copy has not been re-run against a fresh download.

## Links
- [Original DataCamp workspace](https://www.datacamp.com/datalab/w/e2970261-68d3-4695-a04f-c147e9e3a5f2) (viewable by anyone with the link)

---
Maintained by Eryka Vincent, MSHI, PMP®. Private repository: restricted-access technical evidence.
This documentation was organized with AI assistance (Claude) in December 2026 from existing project materials.
