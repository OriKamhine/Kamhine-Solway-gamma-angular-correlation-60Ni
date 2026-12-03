"""Reads the Amptek MCA spectra, calibrates channels with the two 60Co peaks,
and prints the singles rate inside the 60Co energy window and the dead time.

Input : data/co60_spectrum_movable_detector.mca, data/na22_spectrum_movable_detector.mca
Output: numbers printed to the screen (used in the Conclusions).
"""
from pathlib import Path
import numpy as np
from scipy.ndimage import uniform_filter1d

ROOT = Path(__file__).resolve().parent.parent

def load(path):
    text = Path(path).read_text(encoding="latin-1")
    counts = np.array(text.split("<<DATA>>")[1].split("<<END>>")[0].split(), dtype=int)
    real = float(text.split("Real Time:")[1].split()[0])
    live = float(text.split("Live Time:")[1].split()[0])
    return counts, real, live

def peak(s, lo, hi):
    sm = uniform_filter1d(s.astype(float), 60)
    return lo + np.argmax(sm[lo:hi])

co, real, live = load(ROOT / "data/co60_spectrum_movable_detector.mca")
p1, p2 = peak(co, 5800, 6800), peak(co, 6800, 7600)
gain = (1332.5 - 1173.2) / (p2 - p1); off = 1173.2 - gain * p1
ch = lambda e: int((e - off) / gain)
print(f"calibration: E[keV] = {gain:.4f} * channel + {off:.1f}")
print(f"60Co singles rate (all channels)   = {co.sum()/live:.0f} 1/s")
print(f"60Co singles rate (1.10-1.41 MeV)  = {co[ch(1100):ch(1410)].sum()/live:.0f} 1/s")
print(f"MCA dead time                      = {100*(real-live)/real:.2f} %")
na, _, _ = load(ROOT / "data/na22_spectrum_movable_detector.mca")
n1, n2 = peak(na, 2500, 3400), peak(na, 6500, 7400)
print(f"22Na peaks at {gain*n1+off:.0f} and {gain*n2+off:.0f} keV (expected 511 and 1275)")
