"""One look for every figure."""

import os
from pathlib import Path

import matplotlib as mpl
import matplotlib.font_manager as fm
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
YELLOW, MAGENTA = "#f2a600", "#ee7fac"
INK, MUTED, GRID, SURFACE = "#191919", "#666666", "#e6e6e6", "#ffffff"
GREY = "#b8b8b8"  # context marks that are not the point of the chart

SEQUENTIAL = LinearSegmentedColormap.from_list(
    "blues", ["#eef5fe", "#b6d5f8", "#6aabf1", "#257de0", "#1757ac", "#0e3d7e"]
)
DIVERGING = LinearSegmentedColormap.from_list(
    "blue_red", ["#1757ac", "#6aabf1", "#efefef", "#f08c8c", "#c22f30"]
)


def use():
    installed = {font.name for font in fm.fontManager.ttflist}
    family = next(name for name in ("Segoe UI", "Arial", "DejaVu Sans") if name in installed)
    mpl.rcParams.update({
        "figure.dpi": 110,
        "savefig.dpi": 200,
        "figure.facecolor": SURFACE,
        "axes.facecolor": SURFACE,
        "font.family": family,
        "font.size": 10.5,
        "text.color": INK,
        "axes.labelcolor": MUTED,
        "axes.edgecolor": "#cccccc",
        "axes.linewidth": 0.8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.axisbelow": True,
        "axes.titlesize": 11.5,
        "axes.titleweight": "semibold",
        "axes.titlelocation": "left",
        "axes.titlepad": 10,
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "xtick.major.size": 0,
        "ytick.major.size": 0,
        "lines.linewidth": 2,
        "lines.solid_capstyle": "round",
        "legend.frameon": False,
        "axes.prop_cycle": mpl.cycler(color=[BLUE, ORANGE, AQUA, YELLOW, MAGENTA]),
    })


def headline(fig, title, subtitle=""):
    """Put the finding above the axes, left aligned, and keep room for it."""
    height = fig.get_figheight()
    fig.tight_layout(rect=(0, 0, 1, 1 - (0.78 if subtitle else 0.5) / height), w_pad=3)
    fig.text(0.012, 1 - 0.1 / height, title, fontsize=15, fontweight="semibold", va="top")
    if subtitle:
        fig.text(0.012, 1 - 0.42 / height, subtitle, fontsize=10.5, color=MUTED, va="top")


def reference(ax, value, text, axis="y", at=1.0, ha="right"):
    """Dashed line with its name, for baselines and targets."""
    dash = dict(color=MUTED, linewidth=1.5, linestyle=(0, (4, 2.7)), zorder=1.5)
    if axis == "y":
        ax.axhline(value, **dash)
        ax.text(at, value, text, transform=ax.get_yaxis_transform(), color=MUTED,
                fontsize=9.5, ha=ha, va="bottom")
    else:
        ax.axvline(value, **dash)
        ax.text(value, at, f" {text}", transform=ax.get_xaxis_transform(), color=MUTED,
                fontsize=9.5, ha="left", va="top")


def save(fig, name):
    """Save to figures/ next to the notebook. A check run leaves the files alone."""
    if "MLF_RESULTS" not in os.environ:
        Path("figures").mkdir(exist_ok=True)
        fig.savefig(f"figures/{name}.png")
    plt.show()
