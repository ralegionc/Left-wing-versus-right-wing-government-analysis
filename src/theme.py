"""Shared visual theme for the Left-Right Atlas figures.

A cohesive editorial style so every chart looks like it belongs to one report.
"""
import matplotlib as mpl
import matplotlib.font_manager as fm

# --- Palette --------------------------------------------------------------
INK        = "#1A1A1A"   # near-black text
PAPER      = "#FBF8F3"   # warm off-white background
GRID       = "#D9D2C7"   # muted grid lines
LEFT       = "#2166AC"   # the Left  -> blue
RIGHT      = "#B2182B"   # the Right -> red
CENTER     = "#8A8078"   # centrist / neutral grey
ACCENT     = "#C77D0A"   # highlight (amber)
LEFT_SOFT  = "#7FA9D0"
RIGHT_SOFT = "#D98A96"

FAMILY_COLORS = {"Left": LEFT, "Right": RIGHT, "Center": CENTER}


def apply():
    """Apply the house style to matplotlib's global rcParams."""
    mpl.rcParams.update({
        "figure.facecolor":  PAPER,
        "axes.facecolor":    PAPER,
        "savefig.facecolor": PAPER,
        "axes.edgecolor":    INK,
        "axes.labelcolor":   INK,
        "text.color":        INK,
        "xtick.color":       INK,
        "ytick.color":       INK,
        "axes.linewidth":    0.9,
        "axes.grid":         True,
        "grid.color":        GRID,
        "grid.linewidth":    0.7,
        "grid.alpha":        0.9,
        "axes.spines.top":   False,
        "axes.spines.right": False,
        "font.size":         11,
        "axes.titlesize":    15,
        "axes.titleweight":  "bold",
        "figure.dpi":        120,
        "savefig.dpi":       200,
        "savefig.bbox":      "tight",
    })
    # Use a clean sans stack if available.
    for f in ("DejaVu Sans", "Arial", "Helvetica"):
        if any(f in font.name for font in fm.fontManager.ttflist):
            mpl.rcParams["font.family"] = f
            break


def credit(fig, source):
    """Add a small source credit in the lower-left of a figure."""
    fig.text(0.01, 0.005, source, ha="left", va="bottom",
             fontsize=7.5, color=CENTER, style="italic")
