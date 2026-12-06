"""22Na angular response: Gaussian fit of the coincidence rate vs angle.

Input : data/na22_angular.csv
Output: figures/na22_coincidence.pdf (Fig. 3b) and the fit parameters printed
        to the screen (center and width sigma).
"""
from pathlib import Path
import numpy as np
from scipy.optimize import curve_fit
from matplotlib.ticker import MultipleLocator
import matplotlib.pyplot as plt
from plot_style import set_style, DATA_STYLE, FIT_COLOR

ROOT = Path(__file__).resolve().parent.parent
th, t, N = np.loadtxt(ROOT / "data/na22_angular.csv", delimiter=",", comments="#",
                      skiprows=2, unpack=True)
r = N / t                        # rate [1/s]
er = np.sqrt(N) / t              # Poisson error
ex = 1 / np.sqrt(12)             # angle reading error (1 deg divisions)

gauss = lambda x, A, mu, s: A * np.exp(-(x - mu) ** 2 / (2 * s ** 2))
p, cov = curve_fit(gauss, th, r, p0=[5, 0, 9], sigma=er, absolute_sigma=True)
pe = np.sqrt(np.diag(cov))
chi2 = np.sum(((r - gauss(th, *p)) / er) ** 2); ndf = len(th) - 3
scale = np.sqrt(chi2 / ndf)                 # the scatter is larger than the Poisson errors
print(f"chi2/ndf = {chi2:.1f}/{ndf}; uncertainties below are scaled by {scale:.2f}")
print(f"peak rate = {p[0]:.2f} +- {scale*pe[0]:.2f} 1/s")
print(f"center    = {p[1]:.2f} +- {scale*pe[1]:.2f} deg")
print(f"sigma     = {p[2]:.2f} +- {scale*pe[2]:.2f} deg   (values quoted in the paper)")

set_style()
fig, ax = plt.subplots(figsize=(3.4, 2.75))
xx = np.linspace(-28, 28, 600)
ax.plot(xx, gauss(xx, *p), color=FIT_COLOR, lw=1.4, zorder=2, label="Fit")
ax.errorbar(th, r, yerr=er, xerr=ex, **DATA_STYLE)
ax.set_xlim(-27, 27); ax.set_ylim(0, 6.5)
ax.xaxis.set_major_locator(MultipleLocator(6)); ax.xaxis.set_minor_locator(MultipleLocator(3))
ax.yaxis.set_major_locator(MultipleLocator(1)); ax.yaxis.set_minor_locator(MultipleLocator(0.5))
ax.set_xlabel(r"Angle $\theta$ [°]"); ax.set_ylabel("Rate [coincidences/s]")
ax.set_title(r"$\mathit{Angular\ response\ measured\ with\ ^{22}Na}$", fontsize=10.5, pad=6)
h, l = ax.get_legend_handles_labels()
ax.legend(h[::-1], l[::-1], loc="upper left", frameon=False, handlelength=1.8, borderaxespad=0.3)
fig.tight_layout(pad=0.3)
(ROOT / "figures").mkdir(exist_ok=True)
fig.savefig(ROOT / "figures/na22_coincidence.pdf")
