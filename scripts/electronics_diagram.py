"""Block diagram of the fast coincidence electronics (Fig. 2 of the paper).

Input : none
Output: figures/electronics.pdf
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parent.parent
plt.rcParams.update({"font.family": ["Latin Modern Roman", "DejaVu Serif"],
                     "mathtext.fontset": "cm", "font.size": 7.5, "pdf.fonttype": 42})
ink, mut = "#0b0b0b", "#52514e"
fig = plt.figure(figsize=(3.4, 1.55))
bx = fig.add_axes([0, 0, 1, 1]); bx.set_xlim(0, 10); bx.set_ylim(0.05, 4.62); bx.axis("off")

def box(x, y, w, h, t):
    bx.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc="white", ec=ink, lw=0.8))
    bx.text(x + w / 2, y + h / 2, t, ha="center", va="center", fontsize=6.6)

def arr(x0, y0, x1, y1):
    bx.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", lw=0.7, color=ink, mutation_scale=7))

for y, lab, amp in [(3.6, "Fixed", "ORTEC 571"), (1.6, "Movable", "ORTEC 572A")]:
    box(0.1, y, 1.2, 0.9, lab + "\nPMT")
    box(1.7, y, 1.7, 0.9, "Amplifier\n" + amp)
    box(3.8, y, 1.7, 0.9, "Timing SCA\nORTEC 551")
    arr(1.3, y + 0.45, 1.7, y + 0.45); arr(3.4, y + 0.45, 3.8, y + 0.45)
box(6.0, 2.4, 1.6, 1.3, "Coincidence\nLeCroy 465")
arr(5.5, 4.05, 6.0, 3.35); arr(5.5, 2.05, 6.0, 2.75)
box(8.0, 3.4, 1.95, 0.9, "Counter\nORTEC 994")
box(8.0, 1.0, 1.95, 0.9, "MCA\nAmptek 8000D")
arr(7.6, 3.25, 8.0, 3.75); arr(7.6, 2.85, 8.0, 1.7)
bx.text(7.45, 2.05, "gate", fontsize=6, color=mut, ha="center")
bx.plot([2.55, 2.55], [1.6, 0.55], color=mut, lw=0.6, ls=(0, (3, 2)))
bx.plot([2.55, 8.975], [0.55, 0.55], color=mut, lw=0.6, ls=(0, (3, 2)))
bx.annotate("", xy=(8.975, 1.0), xytext=(8.975, 0.55),
            arrowprops=dict(arrowstyle="-|>", lw=0.6, color=mut, mutation_scale=6))
bx.text(5.5, 0.2, "energy signal", fontsize=6, color=mut, ha="center")
(ROOT / "figures").mkdir(exist_ok=True)
fig.savefig(ROOT / "figures/electronics.pdf")
