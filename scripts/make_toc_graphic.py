"""Table-of-contents graphic for Molecular Informatics.

The journal requires a colour graphic for every contribution type and caps its
final width at 5 cm, so this carries one claim and no more: the apparent domain
effect against an unmatched control, and what is left of it once the control is
matched on physicochemical properties. That is the paper's most transferable
result and the one an editor should see first.

Numbers come from results/confirmatory_real.json, never from prose.

Usage: ./env/bin/python -I scripts/make_toc_graphic.py
"""
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

real = json.load(open("results/confirmatory_real.json"))
r = real["results"]["random"]
p = real["results"]["property"]

# The journal caps final width at 5 cm. bbox_inches="tight" grows the canvas past
# the requested figsize, so the figure is drawn narrower and the saved file is
# asserted at the end to be within the cap.
CM = 1 / 2.54
MAX_CM = 5.0
fig, ax = plt.subplots(figsize=(4.4 * CM, 3.8 * CM), dpi=600)

bars = [("unmatched\ncontrol", r["delta"], "#b0b7bd"),
        ("property-matched\ncontrol", p["delta"], "#1f4e79")]

for i, (label, d, colour) in enumerate(bars):
    ax.barh(i, d, height=0.55, color=colour, zorder=3)
    ax.text(d + 0.0025, i, f"+{d:.3f}", va="center", ha="left",
            fontsize=5.0, color="#222222", zorder=4)

ax.set_yticks(range(len(bars)))
ax.set_yticklabels([b[0] for b in bars], fontsize=4.8)
ax.set_xlim(0, max(b[1] for b in bars) * 1.38)
ax.set_xlabel("apparent domain effect ($\\Delta$ROC-AUC)", fontsize=4.8, labelpad=2)
ax.tick_params(axis="x", labelsize=4.2, length=2, pad=1)
ax.tick_params(axis="y", length=0, pad=1)
ax.set_title("Half of it is physicochemical", fontsize=5.6, pad=3,
             fontweight="bold", color="#1f4e79")
for side in ("top", "right", "left"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_linewidth(0.4)
ax.grid(axis="x", linewidth=0.3, color="#dddddd", zorder=0)

fig.tight_layout(pad=0.25)
out = "results/toc_graphic.png"
fig.savefig(out, dpi=600, facecolor="white", bbox_inches="tight")
import sys
from PIL import Image
w_px, h_px = Image.open(out).size
w_cm, h_cm = w_px / 600 * 2.54, h_px / 600 * 2.54
if w_cm > MAX_CM:
    sys.exit(f"{out} is {w_cm:.2f} cm wide, over the journal's {MAX_CM} cm cap")
print(f"wrote {out}  ({w_cm:.2f} x {h_cm:.2f} cm at 600 dpi, cap {MAX_CM} cm; "
      f"unmatched +{r['delta']:.3f}, matched +{p['delta']:.3f})")
