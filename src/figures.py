"""Publication-quality figures for the Left-Right Atlas.

Each function saves one PNG into ../figures and returns its path.
Run `python figures.py` to build them all, or import individual functions.
"""
from pathlib import Path
from textwrap import fill
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

import theme
import loaders

theme.apply()
FIG_DIR = Path(__file__).resolve().parent.parent / "figures"
FIG_DIR.mkdir(exist_ok=True)


# --------------------------------------------------------------------------
# 1. ORIGINS  --  a narrative timeline of the cleavage
# --------------------------------------------------------------------------
def fig_timeline():
    df = loaders.timeline().reset_index(drop=True)
    axis_color = {"ORIGIN": theme.ACCENT, "ECON": theme.LEFT,
                  "SOCIAL": theme.RIGHT, "ELECTORAL": theme.CENTER}
    axis_label = {"ORIGIN": "Origin of the terms", "ECON": "Economic axis",
                  "SOCIAL": "Social / cultural axis", "ELECTORAL": "Electoral strategy"}
    n = len(df)
    fig, ax = plt.subplots(figsize=(15, 9.6))
    rows = np.arange(n)[::-1]          # even spacing; newest at top
    ax.axvline(0, color=theme.INK, lw=1.6, zorder=1)

    for i, row in df.iterrows():
        y = rows[i]
        side = 1 if i % 2 == 0 else -1
        c = axis_color[row.axis]
        ax.plot([0, side * 0.14], [y, y], color=c, lw=1.6, zorder=2)
        ax.scatter([0], [y], s=90, color=c, zorder=4,
                   edgecolor=theme.PAPER, linewidth=1.4)
        ha = "left" if side > 0 else "right"
        x = side * 0.17
        ax.text(x, y + 0.16, f"{row.year}  {row.event}", ha=ha, va="bottom",
                fontsize=9.6, fontweight="bold", color=theme.INK)
        note = fill(row.note, width=54)
        ax.text(x, y - 0.16, note, ha=ha, va="top", fontsize=7.9,
                color="#4A4A4A", style="italic", linespacing=1.15)

    ax.set_ylim(-2.7, n + 0.2)
    ax.set_xlim(-1.78, 2.0)
    ax.set_xticks([]); ax.set_yticks([])
    for s in ("top", "right", "bottom", "left"):
        ax.spines[s].set_visible(False)
    ax.grid(False)

    handles = [plt.Line2D([0], [0], marker="o", color=c, lw=0, markersize=9,
               label=axis_label[k]) for k, c in axis_color.items()]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, 0.02),
              frameon=False, ncol=4, fontsize=9,
              title="Which dimension drove the shift", title_fontsize=9.5)
    fig.suptitle("From a Seating Chart to a Spectrum",
                 x=0.5, y=0.975, fontsize=19, fontweight="bold")
    ax.set_title("230 years that reshaped what 'Left' and 'Right' mean  (newest at top)",
                 fontsize=11.5, fontweight="normal", color="#4A4A4A", pad=14)
    theme.credit(fig, "Source: standard historiography; Wikipedia 'Left-right political spectrum'.")
    out = FIG_DIR / "1_origins_timeline.png"
    fig.savefig(out); plt.close(fig)
    return out


# --------------------------------------------------------------------------
# 2. ECONOMIC  --  a century of US top marginal tax rates
# --------------------------------------------------------------------------
def fig_tax():
    df = loaders.tax()
    fig, ax = plt.subplots(figsize=(13, 6.6))
    ax.fill_between(df.year, df.top_marginal_rate, color=theme.LEFT_SOFT, alpha=0.35)
    ax.plot(df.year, df.top_marginal_rate, color=theme.LEFT, lw=2.2)

    for a, b, c in [(1932, 1945, theme.LEFT), (1981, 1989, theme.RIGHT)]:
        ax.axvspan(a, b, color=c, alpha=0.08)
    ax.annotate("94% peak (1944)", xy=(1944, 94), xytext=(1949, 99),
                fontsize=9, fontweight="bold", color=theme.INK,
                arrowprops=dict(arrowstyle="->", color=theme.INK, lw=0.9))
    ax.annotate("28% (1988)\nlowest since 1931", xy=(1988, 28), xytext=(1968, 15),
                fontsize=9, fontweight="bold", color=theme.RIGHT,
                arrowprops=dict(arrowstyle="->", color=theme.RIGHT, lw=0.9))
    ax.annotate(">90% for two\ndecades (1944-63)", xy=(1955, 91), xytext=(1958, 66),
                fontsize=8.6, color="#4A4A4A",
                arrowprops=dict(arrowstyle="->", color="#8A8078", lw=0.8))

    ax.set_ylim(0, 105)
    ax.set_xlim(df.year.min(), df.year.max())
    ax.set_ylabel("Top marginal rate (%)")
    ax.set_xlabel("Year")
    fig.suptitle("The Economic Axis, Made Visible", x=0.5, y=0.98,
                 fontsize=18, fontweight="bold")
    ax.set_title("US top marginal federal income tax rate, 1913-2023",
                 fontsize=11.5, fontweight="normal", color="#4A4A4A", pad=10)
    theme.credit(fig, "Source: Tax Policy Center, Historical Highest Marginal Income Tax Rates (2023).")
    out = FIG_DIR / "2_us_top_tax_rate.png"
    fig.savefig(out); plt.close(fig)
    return out


# --------------------------------------------------------------------------
# 3. ECONOMIC  --  inequality rises as top rates fall
# --------------------------------------------------------------------------
def fig_inequality_vs_tax():
    tax = loaders.tax().set_index("year").top_marginal_rate
    gini = loaders.gini()
    fig, ax1 = plt.subplots(figsize=(13, 6.4))

    ax1.plot(gini.year, gini.gini, color=theme.RIGHT, lw=2.6, marker="o",
             markersize=4, label="Income inequality (Gini)")
    ax1.set_ylabel("US income inequality (Gini)", color=theme.RIGHT)
    ax1.tick_params(axis="y", labelcolor=theme.RIGHT)
    ax1.set_ylim(0.34, 0.51)

    ax2 = ax1.twinx()
    yrs = [y for y in tax.index if y >= 1947]
    ax2.plot(yrs, [tax[y] for y in yrs], color=theme.LEFT, lw=2.0,
             alpha=0.85, label="Top marginal tax rate")
    ax2.set_ylabel("Top marginal tax rate (%)", color=theme.LEFT)
    ax2.tick_params(axis="y", labelcolor=theme.LEFT)
    ax2.set_ylim(0, 100)
    ax2.grid(False)
    ax2.spines["top"].set_visible(False)

    ax1.set_xlim(1947, 2023)
    ax1.set_xlabel("Year")
    fig.suptitle("As Top Taxes Fell, Inequality Rose", x=0.5, y=0.98,
                 fontsize=18, fontweight="bold")
    ax1.set_title("US since 1947: two series, mirror images  (association, not proof of cause)",
                  fontsize=11.5, fontweight="normal", color="#4A4A4A", pad=10)
    lines = ax1.get_lines() + ax2.get_lines()
    ax1.legend(lines, [l.get_label() for l in lines], loc="center right",
               frameon=False, fontsize=10)
    theme.credit(fig, "Sources: US Census Bureau / OWID (Gini); Tax Policy Center (top rate).")
    out = FIG_DIR / "3_inequality_vs_tax.png"
    fig.savefig(out); plt.close(fig)
    return out


# --------------------------------------------------------------------------
# 4. COMPARATIVE  --  welfare state size vs inequality
# --------------------------------------------------------------------------
def fig_welfare_scatter():
    df = loaders.welfare()
    regime_c = {"Social-democratic": theme.LEFT, "Conservative": "#5AAE61",
                "Mediterranean": theme.ACCENT, "Liberal": theme.RIGHT}
    fig, ax = plt.subplots(figsize=(12, 7.2))

    for regime, g in df.groupby("welfare_regime"):
        ax.scatter(g.social_spending_pct_gdp, g.gini_disposable, s=130,
                   color=regime_c[regime], edgecolor=theme.INK, linewidth=0.7,
                   alpha=0.9, label=regime, zorder=3)
    for _, r in df.iterrows():
        ax.annotate(r.country, (r.social_spending_pct_gdp, r.gini_disposable),
                    xytext=(4, 4), textcoords="offset points",
                    fontsize=7.8, color="#333333")

    x, y = df.social_spending_pct_gdp, df.gini_disposable
    slope, intercept, r, p, se = stats.linregress(x, y)
    xs = np.linspace(x.min(), x.max(), 50)
    ax.plot(xs, intercept + slope * xs, color=theme.INK, lw=1.6, ls="--",
            alpha=0.7, zorder=2)
    ax.text(0.97, 0.93, f"r = {r:.2f}   (p = {p:.3f})", transform=ax.transAxes,
            ha="right", fontsize=11, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.4", fc=theme.PAPER, ec=theme.INK, lw=0.8))

    ax.set_xlabel("Public social spending (% of GDP, ~2022)")
    ax.set_ylabel("Income inequality after taxes & transfers (Gini)")
    fig.suptitle("Bigger Welfare States, Lower Inequality", x=0.5, y=0.98,
                 fontsize=18, fontweight="bold")
    ax.set_title("20 OECD economies: the core empirical claim of the economic left",
                 fontsize=11.5, fontweight="normal", color="#4A4A4A", pad=10)
    ax.legend(frameon=False, fontsize=9.5, title="Welfare regime (Esping-Andersen)",
              title_fontsize=9.5, loc="lower left")
    theme.credit(fig, "Sources: OECD SOCX (social spending); OECD Income Distribution Database (Gini).")
    out = FIG_DIR / "4_welfare_vs_inequality.png"
    fig.savefig(out); plt.close(fig)
    return out


# --------------------------------------------------------------------------
# 5. ELECTORAL  --  party ideological drift (RILE)
# --------------------------------------------------------------------------
def fig_rile_drift():
    df = loaders.rile()
    fig, ax = plt.subplots(figsize=(13, 7.2))
    ax.axhspan(-45, 0, color=theme.LEFT, alpha=0.05)
    ax.axhspan(0, 40, color=theme.RIGHT, alpha=0.05)
    ax.axhline(0, color=theme.INK, lw=1.0)

    styles = {
        "Labour": ("-", theme.LEFT), "Conservatives": ("-", theme.RIGHT),
        "Democrats": ("--", theme.LEFT), "Republicans": ("--", theme.RIGHT),
        "SPD": (":", theme.LEFT), "CDU/CSU": (":", theme.RIGHT),
        "Gruene": (":", "#5AAE61"), "Linke/PDS": (":", "#762A83"),
        "AfD": (":", "#8B0000"),
    }
    for (country, party), g in df.groupby(["country", "party"]):
        g = g.sort_values("year")
        ls, c = styles.get(party, ("-", theme.CENTER))
        ax.plot(g.year, g.rile, ls, color=c, lw=2.0, marker="o", markersize=4.5,
                label=f"{party} ({country[:2].upper()})")
        last = g.iloc[-1]
        ax.text(last.year + 0.6, last.rile, party, fontsize=8.2,
                color=c, fontweight="bold", va="center")

    ax.text(1979, -42, "LEFT", fontsize=12, fontweight="bold", color=theme.LEFT, alpha=0.5)
    ax.text(1979, 36, "RIGHT", fontsize=12, fontweight="bold", color=theme.RIGHT, alpha=0.5)
    ax.set_xlim(1978, 2027)
    ax.set_xlabel("Election year")
    ax.set_ylabel("RILE score   (<-- left      right -->)")
    fig.suptitle("Parties Move. The Spectrum Breathes.", x=0.5, y=0.98,
                 fontsize=18, fontweight="bold")
    ax.set_title("Manifesto Project RILE positions of major Western parties, 1980-2021",
                 fontsize=11.5, fontweight="normal", color="#4A4A4A", pad=10)
    ax.legend(frameon=False, fontsize=8.2, ncol=3, loc="upper left")
    theme.credit(fig, "Source: Manifesto Project (MARPOR); representative election-year estimates.")
    out = FIG_DIR / "5_party_rile_drift.png"
    fig.savefig(out); plt.close(fig)
    return out


# --------------------------------------------------------------------------
# 6. SOCIAL  --  the two-dimensional political compass
# --------------------------------------------------------------------------
def fig_compass():
    df = loaders.compass()
    camp_c = {"Left": theme.LEFT, "Right": theme.RIGHT, "Center": theme.CENTER}
    fig, ax = plt.subplots(figsize=(10.5, 10))

    ax.axhspan(-11, 0, color=theme.LEFT_SOFT, alpha=0.06)
    ax.axhline(0, color=theme.INK, lw=1.1)
    ax.axvline(0, color=theme.INK, lw=1.1)

    for _, r in df.iterrows():
        ax.scatter(r.econ_axis, r.social_axis, s=150, color=camp_c[r.camp],
                   edgecolor=theme.INK, linewidth=0.8, alpha=0.9, zorder=3)
        ax.annotate(r.ideology, (r.econ_axis, r.social_axis),
                    xytext=(6, 5), textcoords="offset points",
                    fontsize=8.6, fontweight="bold", color=theme.INK)

    q = dict(fontsize=10, fontweight="bold", alpha=0.45, ha="center")
    ax.text(-6.5, 9.5, "AUTHORITARIAN LEFT", color=theme.LEFT, **q)
    ax.text(6.5, 9.5, "AUTHORITARIAN RIGHT", color=theme.RIGHT, **q)
    ax.text(-6.5, -9.4, "LIBERTARIAN LEFT", color=theme.LEFT, **q)
    ax.text(6.5, -10.4, "LIBERTARIAN RIGHT", color=theme.RIGHT, **q)

    ax.set_xlim(-11, 11); ax.set_ylim(-11, 11)
    ax.set_xlabel("ECONOMIC   <-- state / redistribution        free market / minimal state -->",
                  fontsize=10)
    ax.set_ylabel("SOCIAL   <-- libertarian (GAL)        authoritarian (TAN) -->", fontsize=10)
    ax.set_xticks(range(-10, 11, 5)); ax.set_yticks(range(-10, 11, 5))
    fig.suptitle("The Spectrum Is a Map, Not a Line", x=0.5, y=0.97,
                 fontsize=18, fontweight="bold")
    ax.set_title("Ideological families on two axes (V-Dem economic x CHES GAL-TAN framework)",
                 fontsize=11, fontweight="normal", color="#4A4A4A", pad=10)
    handles = [plt.Line2D([0], [0], marker="o", lw=0, color=c, markersize=9,
               label=k) for k, c in camp_c.items()]
    leg = ax.legend(handles=handles, frameon=True, fontsize=9.5, loc="lower left",
                    title="Conventional camp", facecolor=theme.PAPER,
                    edgecolor=theme.GRID, framealpha=0.95)
    leg.set_zorder(6)
    theme.credit(fig, "Framework: V-Dem (Coppedge et al.) economic axis; Chapel Hill Expert Survey GAL-TAN.")
    out = FIG_DIR / "6_political_compass.png"
    fig.savefig(out); plt.close(fig)
    return out


ALL = [fig_timeline, fig_tax, fig_inequality_vs_tax,
       fig_welfare_scatter, fig_rile_drift, fig_compass]


def build_all():
    paths = []
    for fn in ALL:
        p = fn()
        print(f"  saved  {p.name}")
        paths.append(p)
    return paths


if __name__ == "__main__":
    print("Building figures...")
    build_all()
    print("Done.")
