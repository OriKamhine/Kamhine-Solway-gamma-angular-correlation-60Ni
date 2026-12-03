"""Common plot style for all figures (PRL single-column width)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def set_style():
    plt.rcParams.update({
        "font.family": ["Latin Modern Roman", "DejaVu Serif"],
        "mathtext.fontset": "cm", "font.size": 9,
        "axes.labelsize": 10, "xtick.labelsize": 9, "ytick.labelsize": 9,
        "legend.fontsize": 8, "axes.linewidth": 0.7,
        "xtick.direction": "in", "ytick.direction": "in",
        "xtick.top": True, "ytick.right": True,
        "xtick.major.size": 3.5, "ytick.major.size": 3.5,
        "xtick.minor.size": 2, "ytick.minor.size": 2,
        "xtick.minor.visible": True, "ytick.minor.visible": True,
        "pdf.fonttype": 42, "svg.fonttype": "none"})

DATA_STYLE = dict(fmt="o", ms=3.6, mfc="#0b0b0b", mec="#0b0b0b", ecolor="#0b0b0b",
                  elinewidth=0.8, capsize=1.8, capthick=0.8, zorder=3, label="Data")
FIT_COLOR = "#eb6834"
