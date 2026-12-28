"""Version 2: the same exploratory questions with data-quality corrections.
Version 1 (measles_analysis.py) is preserved unchanged.
Input: all-measles-rates.csv + individual-states/florida.csv from https://github.com/WSJ/measles-data
(CC BY-SA 4.0), or the notebook's combined data/measles.csv (has lat/lng).
Run: python v2_measles_analysis.py path/to/measles.csv
"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

raw = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "data/measles.csv", low_memory=False)
df = raw.copy()

# 1. Data-quality rules
rate_cols = ["mmr", "overall"]
df[rate_cols] = df[rate_cols].replace(-1, np.nan)          # -1 = missing-value code (inferred)
for c in ["xmed", "xper", "xrel"]:
    print(f"{c}: {(df[c] > 100).sum()} values above 100%, set to missing")
    df.loc[df[c] > 100, c] = np.nan
if not df[rate_cols].stack().dropna().between(0, 100).all():
    raise ValueError("vaccination rates outside 0-100 after cleaning")

# 2. Reporting completeness by state
comp = df.groupby("state").agg(schools=("name", "size"), mmr_reported=("mmr", "count"),
                               overall_reported=("overall", "count"))
comp.to_csv("v2-reporting-completeness.csv")
print(f"schools: {len(df)}  overall reported: {df.overall.count()}  mmr reported: {df.mmr.count()}")
print(f"states with no overall rate at all: {(comp.overall_reported == 0).sum()} of {len(comp)}")
print(f"states with no MMR rate at all: {(comp.mmr_reported == 0).sum()} of {len(comp)}")

fl_all = df[df.state == "Florida"]
fl = fl_all.dropna(subset=["overall"])
oth = df[(df.state != "Florida")].dropna(subset=["overall"])

def summary(label, s):
    print(f"{label}: n={len(s)} median={s.median():.2f} mean={s.mean():.2f} "
          f"<90={100*(s < 90).mean():.1f}% <95={100*(s < 95).mean():.1f}%")

print(f"Florida: {len(fl_all)} schools, MMR reported for {fl_all.mmr.count()}, "
      f"overall not reported for {fl_all.overall.isna().sum()}")
summary("Florida overall (V2)", fl.overall)
summary("Other states that report overall (V2)", oth.overall)
summary("Florida overall (V1, -1 kept)", raw[raw.state == "Florida"].overall)
summary("All other states (V1, -1 kept)", raw[raw.state != "Florida"].overall)
w = fl.dropna(subset=["enroll"])
w = w[w.enroll > 0]
print(f"Florida enrollment-weighted mean overall: {np.average(w.overall, weights=w.enroll):.2f}")
print(f"Florida red points: V1={int((raw[raw.state=='Florida'].overall < 90).sum())} "
      f"V2={int((fl.overall < 90).sum())}")

def save(name):
    plt.tight_layout()
    plt.savefig(name, dpi=120)
    plt.close()

bins = np.arange(0, 102, 2)
plt.figure(figsize=(10, 6))
plt.hist(df.overall.dropna(), bins=bins, color="#c0392b")
plt.title(f"Overall vaccination rate, reported values only (n={df.overall.count():,})")
plt.xlabel("Overall rate (%)")
plt.ylabel("Schools")
save("v2-national-histogram.png")

plt.figure(figsize=(10, 6))
plt.hist(fl.overall, bins=bins, color="#1f4e9c")
plt.title(f"Florida overall vaccination rate (n={len(fl):,})")
plt.xlabel("Overall rate (%)")
plt.ylabel("Schools")
save("v2-florida-histogram.png")

plt.figure(figsize=(10, 6))
plt.hist(fl.overall, bins=bins, density=True, alpha=.7, color="#1f4e9c", label="Florida")
plt.hist(oth.overall, bins=bins, density=True, alpha=.5, color="#c0392b",
         label="Other states reporting an overall rate")
plt.title("Florida vs other reporting states")
plt.xlabel("Overall rate (%)")
plt.ylabel("Density")
plt.legend()
save("v2-florida-vs-others.png")

cols = ["enroll", "mmr", "overall", "xmed", "xper", "xrel"]
d = df[cols].copy()
d.loc[d.enroll <= 0, "enroll"] = np.nan
corr = d.corr(min_periods=30)
plt.figure(figsize=(8, 6.5))
plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar()
plt.xticks(range(6), cols)
plt.yticks(range(6), cols)
for i in range(6):
    for j in range(6):
        v = corr.iat[i, j]
        plt.text(j, i, "n/a" if pd.isna(v) else f"{v:.2f}", ha="center", va="center", fontsize=9,
                 color="white" if abs(v) > 0.7 else "black")
plt.title("Pairwise correlations, reported values only")
save("v2-correlation.png")
print(corr.round(2).to_string())

# Map: reject coordinates outside Florida's bounding box
if {"lat", "lng"} <= set(fl_all.columns):
    ok = fl_all.lat.between(24.3, 31.1) & fl_all.lng.between(-87.7, -79.8)
    print(f"Florida rows with invalid coordinates (not mapped): {(~ok).sum()}")
    m = fl_all[ok]
    fig, ax = plt.subplots(figsize=(10, 9))
    for mask, color, label in [(m.overall >= 95, "#1f4e9c", "95 or higher"),
                               ((m.overall >= 90) & (m.overall < 95), "#7fb3e6", "90 to 94.9"),
                               (m.overall < 90, "#c0392b", "Below 90"),
                               (m.overall.isna(), "#777777", "Not reported")]:
        ax.scatter(m.lng[mask], m.lat[mask], s=9, c=color, label=f"{label} ({mask.sum()})")
    ax.set_aspect(1 / np.cos(np.radians(28)))
    ax.set(title="Florida schools by overall vaccination rate, 2018-19",
           xlabel="Longitude", ylabel="Latitude")
    ax.legend(loc="lower left")
    save("v2-florida-map.png")
