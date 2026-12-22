import yfinance as yf
import pandas as pd

def get_nifty(start="2018-01-01", end="2025-12-31"):
    df = yf.download("^NSEI", start=start, end=end, auto_adjust=True)
    df = df[['Close']].copy()
    df.columns = ['close']
    df.to_csv("data/nifty.csv")
    return df

if __name__ == "__main__":
    df = get_nifty()
    print(df.head())
    print(df.tail())
    print(f"Rows: {len(df)}")
