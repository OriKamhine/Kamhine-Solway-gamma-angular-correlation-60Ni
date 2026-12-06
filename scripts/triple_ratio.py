"""Triple-coincidence (polarization) rates and the ratio N_par / N_perp.

Input : data/triple_coincidence.csv
Output: rates and ratio printed to the screen (Table I of the paper).
"""
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
phi, t, N = np.loadtxt(ROOT / "data/triple_coincidence.csv", delimiter=",", comments="#",
                       skiprows=2, unpack=True)
rate, erate = N / t, np.sqrt(N) / t
for f, n, rr, ee in zip(phi, N, rate, erate):
    print(f"phi = {f:>4.0f} deg: {n:.0f} counts, rate = ({rr*1e4:.1f} +- {ee*1e4:.1f}) x 1e-4 1/s")
N_perp, N_par = rate[phi == 90][0], rate[phi == 0][0]
n_perp, n_par = N[phi == 90][0], N[phi == 0][0]
ratio = N_par / N_perp
print(f"N_par / N_perp = {ratio:.2f} +- {ratio*np.sqrt(1/n_par + 1/n_perp):.2f}")
