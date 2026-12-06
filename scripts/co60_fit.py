"""60Co angular correlation: fit of W(theta) = A (1 + a2 cos^2 + a4 cos^4).

Two fits are done:
  1. plain fit (coefficients include the smearing by the finite detectors);
  2. fit of W(theta) convolved with the Gaussian angular response measured
     with 22Na (sigma = 9.09 deg). This gives the coefficients of the nucleus
     itself (Table I of the paper).
Accidental coincidences are subtracted from every point.

Input : data/co60_angular.csv, data/backgrounds.csv
Output: figures/co60_correlation.pdf (Fig. 4) and the fit results printed
        to the screen.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import curve_fit
from matplotlib.ticker import MultipleLocator
import matplotlib.pyplot as plt
from plot_style import set_style, DATA_STYLE, FIT_COLOR

SIGMA_NA22_DEG = 9.09            # angular resolution from na22_fit.py

ROOT = Path(__file__).resolve().parent.parent
th, t, N = np.loadtxt(ROOT / "data/co60_angular.csv", delimiter=",", comments="#",
                      skiprows=2, unpack=True)
import csv
with open(ROOT / "data/backgrounds.csv") as fh:
    rows = list(csv.DictReader(line for line in fh if not line.startswith("#")))
row = next(x for x in rows if x["measurement"] == "co60_accidental")
n_acc, t_acc = float(row["counts"]), float(row["time_s"])
acc, eacc = n_acc / t_acc, np.sqrt(n_acc) / t_acc

r = N / t - acc                               # rate after accidental subtraction
er = np.sqrt((np.sqrt(N) / t) ** 2 + eacc ** 2)
ex = 1 / np.sqrt(12)

c2 = lambda x: np.cos(np.radians(x)) ** 2
W = lambda x, A, a2, a4: A * (1 + a2 * c2(x) + a4 * c2(x) ** 2)

# convolution with a Gaussian: cos(n theta) -> exp(-n^2 sigma^2 / 2) cos(n theta)
s = np.radians(SIGMA_NA22_DEG)
k2, k4 = np.exp(-2 * s ** 2), np.exp(-8 * s ** 2)
def W_conv(x, A, a2, a4):
    c0 = 1 + a2 / 2 + 3 * a4 / 8
    d2 = (a2 + a4) / 2 * k2
    d4 = a4 / 8 * k4
    x = np.radians(x)
    return A * (c0 + d2 * np.cos(2 * x) + d4 * np.cos(4 * x))

def report(name, f):
    p, cov = curve_fit(f, th, r, p0=[0.85, 0.12, 0.04], sigma=er, absolute_sigma=True)
    pe = np.sqrt(np.diag(cov))
    J = np.array([0, 1, 1]); eA = np.sqrt(J @ cov @ J)
    print(f"{name}: A0 = {p[0]:.3f} +- {pe[0]:.3f}, a2 = {p[1]:.3f} +- {pe[1]:.3f}, "
          f"a4 = {p[2]:.3f} +- {pe[2]:.3f}, anisotropy a2+a4 = {p[1]+p[2]:.3f} +- {eA:.3f}")
    return p

p_plain = report("plain fit      ", W)
p_conv = report("convolved fit  ", W_conv)

set_style()
fig, ax = plt.subplots(figsize=(3.4, 2.75))
xx = np.linspace(-95, 95, 800)
ax.plot(xx, W_conv(xx, *p_conv), color=FIT_COLOR, lw=1.4, zorder=2, label="Fit")
ax.errorbar(th, r, yerr=er, xerr=ex, **DATA_STYLE)
ax.set_xlim(-95, 95); ax.set_ylim(0.70, 1.15)
ax.xaxis.set_major_locator(MultipleLocator(30)); ax.xaxis.set_minor_locator(MultipleLocator(10))
ax.yaxis.set_major_locator(MultipleLocator(0.1)); ax.yaxis.set_minor_locator(MultipleLocator(0.05))
ax.set_xlabel(r"Angle $\theta$ [°]"); ax.set_ylabel("Rate [coincidences/s]")
ax.set_title(r"$\mathit{Angular\ correlation\ of\ the\ ^{60}Ni\ cascade}$", fontsize=10.5, pad=6)
h, l = ax.get_legend_handles_labels()
ax.legend(h[::-1], l[::-1], loc="upper left", frameon=False, handlelength=1.8, borderaxespad=0.3)
fig.tight_layout(pad=0.3)
(ROOT / "figures").mkdir(exist_ok=True)
fig.savefig(ROOT / "figures/co60_correlation.pdf")
