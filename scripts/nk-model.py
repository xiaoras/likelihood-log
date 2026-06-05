"""
Download US macro data for the NK model post from FRED.

Series:
    - GDPC1:    Real GDP (billions of chained 2017 dollars, SA, quarterly)
    - GDPDEF:   GDP Deflator (index, SA, quarterly)
    - FEDFUNDS: Effective Federal Funds Rate (%, monthly → quarterly avg)

Usage:
    python scripts/nk-model.py

Output:
    posts/data/nk-model.csv
"""

import pandas as pd
from pathlib import Path
from datetime import date

FRED_URL = "https://fred.stlouisfed.org/graph/fredgraph.csv"
OUTPUT = Path(__file__).resolve().parent.parent / "posts" / "data" / "nk-model.csv"
START = "1960-01-01"
END = date.today().isoformat()


def fetch_fred(series_id: str, start: str = START, end: str = END) -> pd.Series:
    """Download a single FRED series as a pandas Series."""
    url = f"{FRED_URL}?id={series_id}&cosd={start}&coed={end}"
    df = pd.read_csv(url, parse_dates=["observation_date"],
                     index_col="observation_date", na_values=".")
    return df[series_id].dropna()


def main():
    print("Downloading GDPC1 (Real GDP)...")
    gdp = fetch_fred("GDPC1")

    print("Downloading GDPDEF (GDP Deflator)...")
    deflator = fetch_fred("GDPDEF")

    print("Downloading FEDFUNDS (Federal Funds Rate)...")
    ffr_monthly = fetch_fred("FEDFUNDS")

    # Resample FFR to quarterly (average of monthly values)
    ffr = ffr_monthly.resample("QS").mean()
    ffr.name = "FEDFUNDS"

    # Align on common quarterly index
    df = pd.DataFrame({
        "gdp": gdp,
        "deflator": deflator,
        "ffr": ffr,
    }).dropna()

    df.index.name = "date"

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT)

    print(f"\nSaved {len(df)} quarters to {OUTPUT}")
    print(f"Date range: {df.index[0].date()} to {df.index[-1].date()}")
    print(df.head())


if __name__ == "__main__":
    main()
