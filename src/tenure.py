"""Partisan-tenure analysis: what changed under Democratic vs Republican presidents.

Primary source: Blinder & Watson (2016), AER 106(4); plus BLS/BEA per-president series
and CFRA/NBER extras. This module prints the comparison and builds three figures.

IMPORTANT (read before quoting): this compares the party of the *president*, which is a
proxy for a left/right tenure. Blinder & Watson themselves conclude the Democratic growth
edge is mostly NOT due to presidential policy -- it traces to oil shocks, productivity (TFP),
global conditions and expectations ("good luck" more than "good policy"). Presidents also
inherit conditions, effects act with lags, and control of Congress matters.
"""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

import theme
import loaders

theme.apply()
FIG_DIR = Path(__file__).resolve().parent.parent / "figures"
DEM, REP = theme.LEFT, theme.RIGHT
PARTY_C = {"Democratic": DEM, "Republican": REP}


# --------------------------------------------------------------------------
# Analysis
# --------------------------------------------------------------------------
def per_president_means():
    """Mean of the per-president BLS/BEA series, grouped by party."""
    df = loaders.presidents()
    g = df.groupby("party").agg(
        n=("president", "size"),
        gdp_growth=("gdp_growth", "mean"),
        job_growth=("job_growth", "mean"),
        unemp_change=("unemp_change", "mean"),
    ).round(2)
    return g


def welch_gdp():
    """Welch t-test on per-president GDP growth, Dem vs Rep (illustrative, small n)."""
    df = loaders.presidents()
    d = df[df.party == "Democratic"].gdp_growth
    r = df[df.party == "Republican"].gdp_growth
    t, p = stats.ttest_ind(d, r, equal_var=False)
    return round(d.mean(), 2), round(r.mean(), 2), round(t, 2), round(p, 3)


def report():
    sc = loaders.scorecard()
    print("=" * 72)
    print("  WHAT CHANGED UNDER LEFT (DEM) vs RIGHT (REP) TENURES  --  US, ~1949-2013")
    print("  Source: Blinder & Watson (2016), AER 106(4)")
    print("=" * 72)
    print(f"\n  {'Metric':30s} {'Dem':>8s} {'Rep':>8s} {'Diff':>8s} {'p':>7s}")
    print("  " + "-" * 63)
    for _, r in sc.iterrows():
        print(f"  {r.metric:30s} {r.democrats:8.2f} {r.republicans:8.2f} "
              f"{r.difference_pp:8.2f} {r.p_value:7.2f}")
    print("\n  Statistically significant (p<=0.05): real GDP growth, job-creation rate,")
    print("  and unemployment-rate change. Others (unemployment level, inflation,")
    print("  deficit, S&P return) are NOT significant at conventional thresholds.")

    print("\n  Per-president BLS/BEA series (independent cross-check):")
    print(per_president_means().to_string().replace("\n", "\n    "))
    d, r, t, p = welch_gdp()
    print(f"\n  GDP growth by president: Dem {d}%  vs  Rep {r}%  "
          f"(Welch t={t}, p={p}, n=14 -- illustrative only)")

    print("\n  Extras (CFRA Research / NBER): corporate EPS grew 12.8%/yr (Dem) vs 1.8% (Rep);")
    print("  of 50 recession-quarters 1949-2020, 42 fell under Republicans and 8 under Democrats;")
    print("  10 of the last 11 recessions began under Republican presidents.")

    print("\n  CAVEAT: Blinder & Watson attribute most of the Democratic edge to oil shocks,")
    print("  productivity and global conditions -- NOT to presidential policy. Read as")
    print("  'the economy performed better under Democrats', not 'Democratic policy caused it'.")
    print("=" * 72)


# --------------------------------------------------------------------------
# Figure 7 -- the scorecard as a diverging comparison
# --------------------------------------------------------------------------
def fig_scorecard():
    sc = loaders.scorecard().iloc[::-1].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(12, 7))
    y = np.arange(len(sc))
    h = 0.36
    ax.barh(y + h/2, sc.democrats, height=h, color=DEM, label="Democratic", zorder=3)
    ax.barh(y - h/2, sc.republicans, height=h, color=REP, label="Republican", zorder=3)

    for i, r in sc.iterrows():
        ax.text(r.democrats + 0.12*np.sign(r.democrats or 1), i + h/2,
                f"{r.democrats:.2f}", va="center",
                ha="left" if r.democrats >= 0 else "right", fontsize=8.5, color=DEM)
        ax.text(r.republicans + 0.12*np.sign(r.republicans or 1), i - h/2,
                f"{r.republicans:.2f}", va="center",
                ha="left" if r.republicans >= 0 else "right", fontsize=8.5, color=REP)
        sig = "*" if r.p_value <= 0.05 else ""
        ax.text(-0.3, i, f"p={r.p_value:.2f}{sig}", va="center", ha="right",
                fontsize=8, color="#4A4A4A",
                transform=ax.get_yaxis_transform())

    ax.axvline(0, color=theme.INK, lw=1.0)
    ax.set_yticks(y)
    ax.set_yticklabels([f"{m}\n({u})" for m, u in zip(sc.metric, sc.unit)], fontsize=9)
    ax.set_xlabel("Average value during presidential tenures")
    fig.suptitle("What Changed: Left vs Right Tenures, Scored", x=0.5, y=0.98,
                 fontsize=18, fontweight="bold")
    ax.set_title("US economy under Democratic vs Republican presidents  (Blinder & Watson 2016; * = p<=0.05)",
                 fontsize=10.5, fontweight="normal", color="#4A4A4A", pad=10)
    ax.legend(frameon=False, fontsize=10, loc="lower right")
    theme.credit(fig, "Source: Blinder & Watson (2016), American Economic Review 106(4). Assoc., not proof of cause.")
    out = FIG_DIR / "7_partisan_scorecard.png"
    fig.savefig(out); plt.close(fig)
    return out


# --------------------------------------------------------------------------
# Figure 8 -- GDP growth president-by-president
# --------------------------------------------------------------------------
def fig_gdp_by_president():
    df = loaders.presidents()
    fig, ax = plt.subplots(figsize=(13, 6.8))
    colors = [PARTY_C[p] for p in df.party]
    x = np.arange(len(df))
    ax.bar(x, df.gdp_growth, color=colors, zorder=3, width=0.7)
    for i, r in df.iterrows():
        ax.text(i, r.gdp_growth + 0.08, f"{r.gdp_growth:.1f}", ha="center",
                va="bottom", fontsize=8.3, color=theme.INK)
    dmean = df[df.party == "Democratic"].gdp_growth.mean()
    rmean = df[df.party == "Republican"].gdp_growth.mean()
    ax.axhline(dmean, color=DEM, ls="--", lw=1.4, alpha=0.8)
    ax.axhline(rmean, color=REP, ls="--", lw=1.4, alpha=0.8)
    ax.text(len(df)-0.4, dmean+0.06, f"Dem avg {dmean:.1f}%", color=DEM,
            fontsize=9, ha="right", fontweight="bold")
    ax.text(len(df)-0.4, rmean-0.20, f"Rep avg {rmean:.1f}%", color=REP,
            fontsize=9, ha="right", fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(df.president, rotation=40, ha="right", fontsize=9)
    ax.set_ylabel("Average annual real GDP growth (%)")
    handles = [plt.Rectangle((0,0),1,1,color=DEM), plt.Rectangle((0,0),1,1,color=REP)]
    ax.legend(handles, ["Democratic", "Republican"], frameon=False, fontsize=10)
    fig.suptitle("Real GDP Growth, President by President", x=0.5, y=0.98,
                 fontsize=18, fontweight="bold")
    ax.set_title("US, 1949-2024  (quarter a president takes office attributed to them)",
                 fontsize=11, fontweight="normal", color="#4A4A4A", pad=10)
    theme.credit(fig, "Source: BEA real GDP via Wikipedia summary. Presidents inherit conditions; effects lag.")
    out = FIG_DIR / "8_gdp_by_president.png"
    fig.savefig(out); plt.close(fig)
    return out


# --------------------------------------------------------------------------
# Figure 9 -- jobs vs unemployment change, colored by party
# --------------------------------------------------------------------------
def fig_jobs_unemp():
    df = loaders.presidents()
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 6.6))
    colors = [PARTY_C[p] for p in df.party]
    x = np.arange(len(df))

    a1.bar(x, df.job_growth, color=colors, zorder=3, width=0.7)
    a1.axhline(0, color=theme.INK, lw=0.9)
    a1.set_xticks(x); a1.set_xticklabels(df.president, rotation=55, ha="right", fontsize=7.8)
    a1.set_ylabel("Annual job growth (nonfarm payrolls, %)")
    a1.set_title("Jobs added per year", fontsize=12)

    a2.bar(x, df.unemp_change, color=colors, zorder=3, width=0.7)
    a2.axhline(0, color=theme.INK, lw=0.9)
    a2.set_xticks(x); a2.set_xticklabels(df.president, rotation=55, ha="right", fontsize=7.8)
    a2.set_ylabel("Change in unemployment over tenure (pp)")
    a2.set_title("Unemployment: fell (down) or rose (up)?", fontsize=12)

    handles = [plt.Rectangle((0,0),1,1,color=DEM), plt.Rectangle((0,0),1,1,color=REP)]
    a1.legend(handles, ["Democratic", "Republican"], frameon=False, fontsize=9.5)
    fig.suptitle("Jobs and Unemployment, by Tenure", x=0.5, y=0.99,
                 fontsize=18, fontweight="bold")
    theme.credit(fig, "Source: Bureau of Labor Statistics (nonfarm payrolls; unemployment rate).")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    out = FIG_DIR / "9_jobs_unemployment.png"
    fig.savefig(out); plt.close(fig)
    return out


def uk_report():
    """Does the pattern generalize? The UK Labour-vs-Conservative comparison."""
    cc = loaders.cross_country()
    uk = loaders.uk_summary()
    print("\n" + "=" * 72)
    print("  DOES IT GENERALIZE?  UK LABOUR vs CONSERVATIVE  (a very different answer)")
    print("  Source: Algarhi (2024), Economics & Business Letters; Channel 4 FactCheck")
    print("=" * 72)
    print("\n  Within-country GDP-growth gap (left party minus right party):")
    for _, r in cc.iterrows():
        sig = "SIGNIFICANT" if r.left_advantage_sig == "yes" else "not significant"
        direction = "left faster" if r.left_minus_right > 0 else "right faster"
        print(f"    {r.country:16s} {r.left_party:10s} {r.left_gdp:.2f}%  vs  "
              f"{r.right_party:12s} {r.right_gdp:.2f}%   "
              f"gap {r.left_minus_right:+.2f} pp  ({direction}, {sig})")
    print("\n  UK Labour vs Conservative record:")
    for _, r in uk.iterrows():
        print(f"    {r.metric:36s} edge: {r.edge}")
    print("\n  TAKEAWAY: the US Democratic growth edge does NOT transfer to the UK.")
    print("  Across 50+ years UK growth and unemployment are statistically indistinguishable")
    print("  by party; Conservatives do modestly better only on inflation. Once in office both")
    print("  parties converge on centrist economic policy (a Downsian median-voter result).")
    print("  Lesson: a real partisan effect in one country is NOT a universal law.")
    print("=" * 72)


# --------------------------------------------------------------------------
# Figure 10 -- does the pattern generalize? US vs UK
# --------------------------------------------------------------------------
def fig_us_uk_contrast():
    cc = loaders.cross_country()
    fig, ax = plt.subplots(figsize=(11, 6.8))
    x = np.arange(len(cc))
    w = 0.34
    ax.bar(x - w/2, cc.left_gdp, width=w, color=DEM, label="Left party (Dem / Labour)", zorder=3)
    ax.bar(x + w/2, cc.right_gdp, width=w, color=REP, label="Right party (Rep / Conservative)", zorder=3)

    for i, r in cc.iterrows():
        ax.text(i - w/2, r.left_gdp + 0.06, f"{r.left_gdp:.2f}", ha="center", va="bottom",
                fontsize=9.5, color=DEM, fontweight="bold")
        ax.text(i + w/2, r.right_gdp + 0.06, f"{r.right_gdp:.2f}", ha="center", va="bottom",
                fontsize=9.5, color=REP, fontweight="bold")
        top = max(r.left_gdp, r.right_gdp)
        if r.left_advantage_sig == "yes":
            msg = f"left edge +{r.left_minus_right:.2f} pp\n(significant, p=0.01)"
            col = DEM
        else:
            msg = f"gap {r.left_minus_right:+.2f} pp\n(not significant)"
            col = "#4A4A4A"
        ax.text(i, top + 0.55, msg, ha="center", va="bottom", fontsize=9,
                color=col, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels([f"{c}\n({p}, {src.split('(')[0].strip()})"
                        for c, p, src in zip(cc.country, cc.period, cc.source)], fontsize=9)
    ax.set_ylabel("Average annual real GDP growth (%)")
    ax.set_ylim(0, 5.6)
    ax.legend(frameon=False, fontsize=10, loc="upper right")
    fig.suptitle("Does 'Left = Faster Growth' Generalize? US vs UK", x=0.5, y=0.98,
                 fontsize=18, fontweight="bold")
    ax.set_title("A robust partisan gap in the US; essentially none in the UK  "
                 "(levels not cross-comparable; the sign & significance are)",
                 fontsize=10, fontweight="normal", color="#4A4A4A", pad=10)
    theme.credit(fig, "Sources: Blinder & Watson (2016), AER 106(4); Algarhi (2024), Econ. & Business Letters.")
    out = FIG_DIR / "10_us_uk_growth_gap.png"
    fig.savefig(out); plt.close(fig)
    return out


ALL = [fig_scorecard, fig_gdp_by_president, fig_jobs_unemp, fig_us_uk_contrast]


def build_all():
    for fn in ALL:
        print(f"  saved  {fn().name}")


if __name__ == "__main__":
    report()
    uk_report()
    print("\nBuilding tenure figures...")
    build_all()
    print("Done.")
