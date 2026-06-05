"""
Download NVDA daily closing prices for the likelihood post.

Usage:
    python scripts/likelihood.py

Output:
    posts/data/likelihood.csv
"""

import yfinance as yf
from pathlib import Path

from datetime import date

TICKER = "NVDA"
START = "2020-01-01"
END = date.today().isoformat()
OUTPUT = Path(__file__).resolve().parent.parent / "posts" / "data" / "likelihood.csv"

df = yf.download(TICKER, start=START, end=END, auto_adjust=True)[["Close"]]
df = df.dropna()
df.columns = ["price"]
df.index.name = "date"

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT)

print(f"Saved {len(df)} rows to {OUTPUT}")
print(df.head())
