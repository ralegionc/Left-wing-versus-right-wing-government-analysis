"""Quantitative analysis of the left-right cleavage.

Produces the numeric findings that the figures visualize and that the
README reports. All statistics are computed from the CSVs in ../data.
"""
import numpy as np
from scipy import stats
import loaders


def tax_era_means():
    """Average US top marginal rate by political era."""
    df = loaders.tax()
    eras = {
        "Pre-income-tax build-up (1913-1931)": (1913, 1931),
        "New Deal + WWII + postwar (1932-1963)": (1932, 1963),
        "Great Society to pre-Reagan (1964-1980)": (1964, 1980),
        "Reagan neoliberal turn (1981-1992)": (1981, 1992),
        "Modern era (1993-2023)": (1993, 2023),
    }
    out = {}
    for label, (a, b) in eras.items():
        sub = df[(df.year >= a) & (df.year <= b)]
        out[label] = round(sub.top_marginal_rate.mean(), 1)
    return out


def tax_peak_and_trough():
    df = loaders.tax()
    peak = df.loc[df.top_marginal_rate.idxmax()]
    trough = df.loc[df.top_marginal_rate.idxmin()]
    return (int(peak.year), peak.top_marginal_rate,
            int(trough.year), trough.top_marginal_rate)


def gini_change():
    """Rise in US income inequality since the 1970 trough of the postwar era."""
    df = loaders.gini().set_index("year").gini
    lo, hi = df.loc[1970], df.loc[2022]
    pct = (hi - lo) / lo * 100
    return lo, hi, round(pct, 1)


def welfare_inequality_correlation():
    """Do bigger welfare states have lower inequality? (Pearson r)"""
    df = loaders.welfare()
    r, p = stats.pearsonr(df.social_spending_pct_gdp, df.gini_disposable)
    return round(r, 3), p


def regime_inequality():
    """Mean disposable-income Gini by Esping-Andersen welfare regime."""
    df = loaders.welfare()
    g = df.groupby("welfare_regime").agg(
        n=("country", "size"),
        mean_spending=("social_spending_pct_gdp", "mean"),
        mean_gini=("gini_disposable", "mean"),
    ).round(3).sort_values("mean_gini")
    return g


def party_drift():
    """Net RILE shift (last minus first observation) for each party."""
    df = loaders.rile()
    rows = []
    for (country, party), g in df.groupby(["country", "party"]):
        g = g.sort_values("year")
        first, last = g.iloc[0], g.iloc[-1]
        rows.append((country, party, int(first.year), int(last.year),
                     round(last.rile - first.rile, 1)))
    rows.sort(key=lambda r: r[4])
    return rows


def axis_correlation():
    """Are the economic and social axes independent? Correlation across ideologies."""
    df = loaders.compass()
    r, p = stats.pearsonr(df.econ_axis, df.social_axis)
    return round(r, 3), round(p, 3)


def report():
    print("=" * 70)
    print("  LEFT-RIGHT ATLAS  --  KEY QUANTITATIVE FINDINGS")
    print("=" * 70)

    print("\n[1] US top marginal income tax rate, by political era (%)")
    for era, mean in tax_era_means().items():
        print(f"    {era:42s} {mean:6.1f}")
    py, pr, ty, tr = tax_peak_and_trough()
    print(f"    Peak: {pr:.0f}% in {py}   |   Trough: {tr:.0f}% in {ty}")

    print("\n[2] US income inequality (Census Gini)")
    lo, hi, pct = gini_change()
    print(f"    1970: {lo:.3f}  ->  2022: {hi:.3f}   (+{pct}% more unequal)")

    print("\n[3] Welfare state size vs inequality (20 OECD countries, ~2022)")
    r, p = welfare_inequality_correlation()
    print(f"    Pearson r(social spending %GDP, disposable Gini) = {r}  (p={p:.4f})")
    print("    Mean disposable Gini by welfare regime:")
    print(regime_inequality().to_string().replace("\n", "\n    "))

    print("\n[4] Party ideological drift (Manifesto Project RILE, net shift)")
    print("    (negative = moved left, positive = moved right)")
    for country, party, y0, y1, d in party_drift():
        arrow = "<< left " if d < 0 else "right >>"
        print(f"    {country:16s} {party:16s} {y0}->{y1}: {d:+6.1f}  {arrow}")

    print("\n[5] Are the two axes independent?")
    r, p = axis_correlation()
    print(f"    Pearson r(economic axis, social axis) across 15 ideologies = {r} (p={p})")
    print("    -> weak/moderate coupling: the spectrum is genuinely 2-D, not a line.")
    print("=" * 70)


if __name__ == "__main__":
    report()
