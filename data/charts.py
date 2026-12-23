"""Draw the two charts of the short post from matched_translations.csv. Needs matplotlib.

python charts.py            writes same_verses.png and own_passages.png next to this file
"""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).parent
BLUE, GRAY, INK, SOFT, GRID = "#257de0", "#9a9a9a", "#191919", "#666666", "#e7e7e7"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "text.color": INK, "axes.edgecolor": GRID,
                     "xtick.color": SOFT, "ytick.color": SOFT})
rows = list(csv.DictReader(open(HERE / "matched_translations.csv", encoding="utf-8")))
SAHIH = "Sahih International (1997)"


def frame(ax):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.tick_params(length=0)
    ax.set_axisbelow(True)


# Chart 1: the passage from GPTZero's own list
one = sorted((r for r in rows if r["verses"] == "64:1-12"), key=lambda r: float(r["document_ai_score"]))
fig, ax = plt.subplots(figsize=(10, 4.6), dpi=160)
for i, r in enumerate(one):
    v = 100 * float(r["document_ai_score"])
    ax.barh(i, v, height=0.5, color=BLUE if r["translation"] == SAHIH else GRAY)
    ax.text(v + 1.2, i, f"{v:.0f}%" if v >= 99.5 else f"{v:.1f}%", va="center", fontsize=13)
ax.set_yticks(range(len(one)), [r["translation"] for r in one], color=INK)
ax.set_xlim(0, 108)
ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
ax.xaxis.grid(True, color=GRID, lw=0.8)
frame(ax)
fig.suptitle("Quran 64:1-12 in five English translations", x=0.02, ha="left", fontsize=17, fontweight="bold")
fig.text(0.02, 0.86, "AI score from GPTZero 5.0", color=SOFT, fontsize=13)
fig.subplots_adjust(left=0.33, right=0.97, top=0.81, bottom=0.1)
fig.savefig(HERE / "same_verses.png", facecolor="white")

# Chart 2: eight passages from our own search
own = {}
for r in rows:
    if r["selected_by"] == "own search":
        own.setdefault(r["verses"], {})[r["translation"]] = 100 * float(r["document_ai_score"])
order = sorted(own, key=lambda k: -own[k][SAHIH])
fig, ax = plt.subplots(figsize=(10, 5.6), dpi=160)
for i, k in enumerate(order):
    ax.scatter([i] * 4, [v for t, v in own[k].items() if t != SAHIH], s=90, color=GRAY, edgecolor="white", lw=1.3, zorder=3,
               label="The other four translations" if i == 0 else None)
    ax.scatter(i, own[k][SAHIH], s=130, color=BLUE, edgecolor="white", lw=1.3, zorder=4, label="Sahih International" if i == 0 else None)
ax.set_xticks(range(len(order)), order)
ax.set_ylim(-3, 100)
ax.set_yticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
ax.yaxis.grid(True, color=GRID, lw=0.8)
frame(ax)
h, l = ax.get_legend_handles_labels()
ax.legend(h[::-1], l[::-1], loc="upper right", frameon=False, fontsize=13)
fig.suptitle("Eight more passages, picked because Sahih International scored high", x=0.02, ha="left", fontsize=17, fontweight="bold")
fig.text(0.02, 0.885, "AI score from GPTZero 5.0. Each column is one passage; dots near 0% overlap.", color=SOFT, fontsize=13)
fig.subplots_adjust(left=0.07, right=0.98, top=0.83, bottom=0.08)
fig.savefig(HERE / "own_passages.png", facecolor="white")
