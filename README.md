# A Sub-Picosecond Memory: γ–γ Directional and Polarization Correlations in 60Ni

## Abstract

This repository contains the data and analysis code for our Advanced Lab
experiment on gamma-gamma angular correlations in the 60Ni cascade
(Tel Aviv University). We measured the angular response of two NaI(Tl)
detectors with a 22Na source, the directional correlation of the
1.173–1.332 MeV cascade of 60Co, and triple coincidences sensitive to the
linear polarization of the photons. The scripts read the raw counts, fit
the data, and produce the figures and the numbers reported in the paper
(Figs. 2–4 and Table I).

## How to run

```
pip install -r requirements.txt
cd scripts
python na22_fit.py
python co60_fit.py
python triple_ratio.py
python mca_check.py
python spectra_plot.py
python electronics_diagram.py
```

All figures are saved as vector PDF files in `figures/`.

## File descriptions

### Data (`data/`)

| File | Content |
|---|---|
| `na22_angular.csv` | 22Na coincidence counts vs angle (angle, measurement time, counts). Angle 0 = detectors facing each other. |
| `co60_angular.csv` | 60Co coincidence counts vs angle, same format. |
| `backgrounds.csv` | Accidental-coincidence and cosmic-ray background measurements. |
| `triple_coincidence.csv` | Triple-coincidence counts for detector C perpendicular (phi = 90°) and parallel (phi = 0°) to the plane of A, B and the source. |
| `co60_spectrum_movable_detector.mca` | 60Co energy spectrum of the movable detector (Amptek MCA 8000D file). |
| `na22_spectrum_movable_detector.mca` | 22Na energy spectrum of the movable detector (Amptek MCA 8000D file). |

### Scripts (`scripts/`)

**`na22_fit.py`**
- Description: fits a Gaussian to the 22Na coincidence rate vs angle and prints the center and the width σ (the angular resolution of the setup). Because the points scatter more than their Poisson errors, the printed uncertainties are scaled by sqrt(χ²/ndf); these are the values quoted in the paper.
- Inputs: `data/na22_angular.csv`
- Outputs: `figures/na22_coincidence.pdf` (Fig. 3b); fit parameters printed to the screen.

**`co60_fit.py`**
- Description: subtracts accidental coincidences and fits W(θ) = A(1 + a2 cos²θ + a4 cos⁴θ) to the 60Co data, once directly and once after convolution with the Gaussian angular response from 22Na. Prints a2, a4 and the anisotropy.
- Inputs: `data/co60_angular.csv`, `data/backgrounds.csv`
- Outputs: `figures/co60_correlation.pdf` (Fig. 4); fit results printed to the screen (Table I).

**`triple_ratio.py`**
- Description: computes the triple-coincidence rates N⊥ and N∥ and their ratio with Poisson errors.
- Inputs: `data/triple_coincidence.csv`
- Outputs: rates and ratio printed to the screen (Table I).

**`mca_check.py`**
- Description: reads the MCA spectra, calibrates the energy scale with the two 60Co photopeaks, and prints the singles rate in the 60Co energy window and the MCA dead time.
- Inputs: `data/co60_spectrum_movable_detector.mca`, `data/na22_spectrum_movable_detector.mca`
- Outputs: numbers printed to the screen (used in the Conclusions).

**`electronics_diagram.py`**
- Description: draws the block diagram of the coincidence electronics.
- Inputs: none
- Outputs: `figures/electronics.pdf` (Fig. 2).

**`plot_style.py`**
- Description: common plot settings used by the other scripts (not run by itself).

**`spectra_plot.py`**
- Description: calibrates the MCA channels with the four photopeaks (linear fit), and plots the normalized 22Na and 60Co energy spectra of the movable detector with the energy windows.
- Inputs: `data/na22_spectrum_movable_detector.mca`, `data/co60_spectrum_movable_detector.mca`
- Outputs: `figures/spectra.pdf` (Fig. 3a); calibration printed to the screen.

### Other figures

Fig. 1 (the setup drawings) was assembled by the authors from their own drawings of the setup, with the labels added in LaTeX/TikZ; it is not produced by the analysis code.
