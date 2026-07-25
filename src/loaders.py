"""Data loaders for the Left-Right Atlas.

Every CSV in ../data carries a header comment block documenting its source.
These helpers strip the comments and return tidy pandas DataFrames.
"""
from pathlib import Path
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def _read(name):
    """Read a CSV, skipping the leading '#'-prefixed source/comment lines."""
    path = DATA_DIR / name
    return pd.read_csv(path, comment="#")


def tax():
    """US top marginal federal income tax rate, annual 1913-2023."""
    return _read("us_top_marginal_tax.csv")


def gini():
    """US Census Gini coefficient of household income, selected years."""
    return _read("us_gini.csv")


def welfare():
    """Cross-country social spending vs disposable-income inequality (~2022)."""
    return _read("country_welfare_inequality.csv")


def rile():
    """Manifesto Project RILE party positions over time."""
    return _read("rile_party_positions.csv")


def compass():
    """Two-dimensional (economic x social) map of ideological families."""
    return _read("ideology_compass.csv")


def timeline():
    """Milestone events in the history of the left-right cleavage."""
    return _read("ideology_timeline.csv")


if __name__ == "__main__":
    for fn in (tax, gini, welfare, rile, compass, timeline):
        df = fn()
        print(f"{fn.__name__:10s} -> {df.shape[0]:3d} rows x {df.shape[1]} cols")


def presidents():
    """US per-president economic performance (GDP, jobs, unemployment)."""
    return _read("presidents_economy.csv")


def scorecard():
    """Blinder-Watson Democratic vs Republican economic scorecard."""
    return _read("partisan_scorecard.csv")


def social_policy():
    """Landmark social/rights policy by administration (descriptive)."""
    return _read("social_policy_landmarks.csv")


def cross_country():
    """US vs UK: within-country left-vs-right GDP growth gap."""
    return _read("cross_country_gdp.csv")


def uk_summary():
    """UK Labour vs Conservative economic record summary."""
    return _read("uk_party_summary.csv")
