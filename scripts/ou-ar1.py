"""
Download KO and PEP daily closing prices for the ou-ar1 post.

Usage:
    python scripts/ou-ar1.py

Output:
    posts/data/ou-ar1.csv
"""

import yfinance as yf
import pandas as pd
from pathlib import Path

from datetime import date

TICKERS = ["KO", "PEP"]
START = "2015-01-01"
END = date.today().isoformat()
OUTPUT = Path(__file__).resolve().parent.parent / "posts" / "data" / "ou-ar1.csv"

df = yf.download(TICKERS, start=START, end=END, auto_adjust=True)["Close"]
df = df.dropna()
df.index.name = "date"
df.columns = TICKERS

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
df.to_csv(OUTPUT)

print(f"Saved {len(df)} rows to {OUTPUT}")
print(df.head())
