"""Energy spectra of 22Na and 60Co recorded by the movable detector, with the
energy windows used in the coincidence measurements (Fig. 3a of the paper).

The channel-to-energy calibration is a linear least-squares fit to the four
photopeaks (0.511 and 1.275 MeV of 22Na, 1.173 and 1.332 MeV of 60Co).
Each spectrum is rebinned (32 channels per bin) and normalized to its maximum,
so the y axis is a relative rate in arbitrary units. Only energies above
XMIN = 0.3 MeV are shown (the low-energy region is not used in the analysis);
the normalization is to the maximum inside the shown range.

Input : data/na22_spectrum_movable_detector.mca, data/co60_spectrum_movable_detector.mca
Output: figures/spectra.pdf (Fig. 3a); calibration printed to the screen.
"""
from pathlib import Path
import numpy as np
from scipy.ndimage import uniform_filter1d
from matplotlib.ticker import MultipleLocator
import matplotlib.pyplot as plt
from plot_style import set_style

ROOT = Path(__file__).resolve().parent.parent
REBIN = 32                                    # channels per plotted bin
XMIN = 0.30                                   # MeV, lower edge of the plot
WINDOWS = {"na": (0.43, 0.58), "co": (1.10, 1.41)}   # MeV, movable detector

def load(path):
    text = Path(path).read_text(encoding="latin-1")
    return np.array(text.split("<<DATA>>")[1].split("<<END>>")[0].split(), dtype=float)

def peak(s, lo, hi):
    sm = uniform_filter1d(s, 60)
    return lo + np.argmax(sm[lo:hi])

na = load(ROOT / "data/na22_spectrum_movable_detector.mca")
co = load(ROOT / "data/co60_spectrum_movable_detector.mca")
ch = np.array([peak(na, 2500, 3400), peak(na, 6500, 7400),
               peak(co, 5800, 6800), peak(co, 6800, 7600)])
E = np.array([0.511, 1.2745, 1.1732, 1.3325])
gain, off = np.polyfit(ch, E, 1)
print(f"calibration: E[MeV] = {gain:.3e} * channel + {off:.4f}")
print("residuals [keV]:", np.round(1e3 * (E - (gain * ch + off)), 1))

def prep(s):
    n = len(s) // REBIN * REBIN
    y = s[:n].reshape(-1, REBIN).sum(1)
    x = gain * (np.arange(n).reshape(-1, REBIN).mean(1)) + off
    keep = (y > 0) & (x >= XMIN)
    return x[keep], y[keep] / y[keep].max()

set_style()
fig, ax = plt.subplots(figsize=(3.4, 2.4))
for key, s, color, label in [("na", na, "#2a78d6", r"$^{22}$Na"),
                             ("co", co, "#d1495b", r"$^{60}$Co")]:
    x, y = prep(s)
    ax.axvspan(*WINDOWS[key], color=color, alpha=0.12, lw=0)
    ax.plot(x, y, color=color, lw=1.0, label=label)
ax.set_xlim(XMIN, 1.6); ax.set_ylim(0, 1.08)
ax.xaxis.set_major_locator(MultipleLocator(0.2)); ax.xaxis.set_minor_locator(MultipleLocator(0.1))
ax.yaxis.set_major_locator(MultipleLocator(0.2)); ax.yaxis.set_minor_locator(MultipleLocator(0.1))
ax.set_xlabel("Energy [MeV]"); ax.set_ylabel("Normalized rate [a.u.]")
ax.set_title(r"$\mathit{Energy\ spectra\ of\ ^{22}Na\ and\ ^{60}Co}$", fontsize=10.5, pad=6)
ax.legend(loc="upper center", frameon=False, handlelength=1.8, borderaxespad=0.3)
fig.tight_layout(pad=0.3)
(ROOT / "figures").mkdir(exist_ok=True)
fig.savefig(ROOT / "figures/spectra.pdf")
