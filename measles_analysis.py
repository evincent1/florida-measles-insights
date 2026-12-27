# Florida measles vaccination analysis
# Transcribed cell by cell from my DataCamp notebook "Measles Vaccination Insights".
# Code is unchanged, including the known issues listed in METHODOLOGY.md.
# Written for a notebook (uses display()). Place the dataset at data/measles.csv (see README).

# %% Cell 1: load
import pandas as pd

measles = pd.read_csv("data/measles.csv")
print(measles.shape)
measles.head(100)

# %% Cell 2: national distribution
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

measles = pd.read_csv("data/measles.csv")

plt.figure(figsize=(10, 6))

sns.histplot(measles['overall'], bins=30, kde=True, color='red')

plt.title("Distribution of Overall Vaccination Rate")
plt.xlabel("Overall Vaccination Rate")
plt.ylabel("Frequency")

plt.show()

# %% Cell 3: Florida distribution
measles_fl = measles[measles['state'] == 'Florida']

display(measles_fl.head())

plt.figure(figsize=(10, 6))
sns.histplot(measles_fl['overall'], bins=30, kde=True, color='blue')
plt.title("Distribution of Overall Vaccination Rate in Florida")
plt.xlabel("Overall Vaccination Rate")
plt.ylabel("Frequency")
plt.show()

# %% Cell 4: Florida vs. other states
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

measles = pd.read_csv("data/measles.csv")
measles['Region'] = measles['state'].apply(lambda x: 'Florida' if x == 'Florida' else 'United States')

plt.figure(figsize=(10, 6))

sns.histplot(data=measles[measles['Region'] == 'Florida'],
             x='overall', bins=30, kde=True, stat='density', color='blue', label='Florida')

sns.histplot(data=measles[measles['Region'] == 'United States'],
             x='overall', bins=30, kde=True, stat='density', color='red', label='United States', alpha=0.5)

plt.title("Comparison of Overall Vaccination Rates: Florida vs United States")
plt.xlabel("Overall Vaccination Rate")
plt.ylabel("Density")
plt.legend()
plt.show()

# %% Cell 5: correlation heatmap
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

measles = pd.read_csv("data/measles.csv")

numeric_measles = measles.select_dtypes(include=[float, int])
corr_matrix = numeric_measles.corr()

plt.figure(figsize=(12, 8))

sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title("Correlation Heatmap of Measles Dataset")
plt.show()

# %% Cell 6: Florida school map
import pandas as pd
import folium

measles = pd.read_csv("data/measles.csv")

measles_fl = measles[measles['state'] == 'Florida']

fl_map = folium.Map(location=[27.9944024, -81.7602544], zoom_start=7)

threshold = 90

for idx, row in measles_fl.iterrows():
    if pd.notnull(row['lat']) and pd.notnull(row['lng']) and pd.notnull(row['overall']):
        color = 'red' if row['overall'] < threshold else 'blue'
        folium.CircleMarker(
            location=[row['lat'], row['lng']],
            radius=5,
            popup=f"{row['name']}: {row['overall']}",
            color=color,
            fill=True,
            fill_color=color,
            fill_opacity=0.7
        ).add_to(fl_map)

legend_html = '''
<div style="
    position: fixed;
    bottom: 50px; left: 50px; width: 200px; height: 80px;
    background-color: white;
    border:2px solid grey; z-index:9999; font-size:14px;
    padding: 10px;
    ">
    <b>Legend</b><br>
    <i style="background: red; width: 15px; height: 15px; float: left; margin-right: 8px;"></i>
    Low Vaccination (< 90)<br>
    <i style="background: blue; width: 15px; height: 15px; float: left; margin-right: 8px;"></i>
    High Vaccination (>= 90)
</div>
'''
fl_map.get_root().html.add_child(folium.Element(legend_html))

fl_map.save("florida_measles_risk_map.html")
fl_map
