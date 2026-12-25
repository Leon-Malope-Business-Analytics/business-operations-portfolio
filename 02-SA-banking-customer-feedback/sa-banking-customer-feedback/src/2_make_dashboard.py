"""Step 2: draw dashboard.png from customer_feedback.csv.

Run from the project folder:  python src/2_make_dashboard.py
"""
import logging
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

PROJECT = Path(__file__).resolve().parents[1]
INK, MUTED, GRID = "#1f1f1d", "#62615c", "#e4e3de"
BLUE, GREY = "#2a78d6", "#b9b8b2"
ACCESS = ["Login & verification", "App won't open or crashes", "Install, update & device"]
OTHER = "No specific issue given"

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)  # quiet if Arial is missing
plt.rcParams.update({"font.family": ["Arial", "Liberation Sans", "DejaVu Sans"],
                     "text.color": INK, "axes.labelcolor": MUTED})

df = pd.read_csv(PROJECT / "data" / "customer_feedback.csv")
low = df[df["Star_Rating"] <= 2]
issues = low["Issue_Category"].value_counts()
issues = pd.concat([issues.drop(OTHER), issues[[OTHER]]])   # keep the catch-all last
banks = sorted(df["Bank"].unique())
low_share = (df["Star_Rating"] <= 2).groupby(df["Bank"]).mean().sort_values(ascending=False)

fig = plt.figure(figsize=(14, 10.2), facecolor="white")
fig.text(0.04, 0.955, "South African banking apps: what customers complain about", fontsize=22, weight="bold")
fig.text(0.04, 0.927, f"{len(df):,} public Google Play reviews, newest 500 for each of five anonymised banks, "
         "25 Sep to 16 Dec 2026", fontsize=12, color=MUTED)

cards = [("Reviews", f"{len(df):,}"),
         ("Average rating", f"{df['Star_Rating'].mean():.2f} / 5"),
         ("Low ratings (1-2 stars)", f"{len(low)} ({len(low) / len(df):.1%})"),
         ("Complaints about getting into the app", f"{low['Issue_Category'].isin(ACCESS).mean():.0%}")]
for i, (label, value) in enumerate(cards):
    x = 0.04 + i * 0.235
    fig.text(x, 0.873, label, fontsize=11.5, color=MUTED)
    fig.text(x, 0.832, value, fontsize=24, weight="bold")


def clean(ax, title):
    ax.set_title(title, loc="left", fontsize=13.5, weight="bold", pad=12)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, labelsize=11.5, labelcolor=INK)


ax = fig.add_axes([0.205, 0.44, 0.31, 0.32])
ax.barh(issues.index, issues.values, height=0.62, color=[BLUE if n in ACCESS else GREY for n in issues.index])
ax.invert_yaxis()
ax.set_xticks([])
for y, v in enumerate(issues.values):
    ax.text(v + 2, y, str(v), va="center", fontsize=11.5)
clean(ax, "Low-star reviews by issue")
ax.text(0, -0.05, "Blue = problems getting into the app", transform=ax.transAxes, fontsize=10.5, color=MUTED)

ax = fig.add_axes([0.62, 0.44, 0.34, 0.32])
ax.barh(low_share.index, low_share.values, height=0.56,
        color=[BLUE if i == 0 else GREY for i in range(len(low_share))])
ax.invert_yaxis()
ax.set_xticks([])
for y, v in enumerate(low_share.values):
    ax.text(v + 0.005, y, f"{v:.1%}", va="center", fontsize=11.5)
clean(ax, "Share of each bank's reviews that are low-star")

table = pd.crosstab(low["Issue_Category"], low["Bank"]).reindex(index=issues.index, columns=banks, fill_value=0)
ax = fig.add_axes([0.205, 0.075, 0.755, 0.27])
cmap = LinearSegmentedColormap.from_list("blue", ["#f3f7fd", "#1c5cab"])
ax.pcolormesh(table.values, cmap=cmap, edgecolors="white", linewidth=2, vmin=0)
ax.invert_yaxis()
ax.set_xticks([i + 0.5 for i in range(len(banks))], banks)
ax.set_yticks([i + 0.5 for i in range(len(table))], table.index)
ax.xaxis.tick_top()
for r in range(table.shape[0]):
    for c in range(table.shape[1]):
        v = table.values[r, c]
        ax.text(c + 0.5, r + 0.5, v, ha="center", va="center", fontsize=11.5,
                color="white" if v > table.values.max() * 0.55 else INK)
clean(ax, "Low-star reviews by issue and bank (every bank has 500 reviews, so counts compare directly)")

fig.text(0.04, 0.025, "Issue categories come from keyword rules that matched a separate reading 75% of the time. "
         "Reviews show what app users chose to write, not all customers.", fontsize=10.5, color=MUTED)
fig.savefig(PROJECT / "images" / "dashboard.png", dpi=130)
print("Saved dashboard.png")
