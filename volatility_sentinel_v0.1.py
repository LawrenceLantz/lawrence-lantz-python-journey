import yfinance as yf
import pandas as pd
from datetime import datetime
import numpy as np

# Your configurable watchlist - customize freely!
WATCHLIST = ["SPY", "NVDA", "AAPL", "PLTR", "TSLA", "SLM", "^VIX"]

def fetch_data(tickers):
    """Fetch latest data with robust error handling"""
    data = {}
    for ticker in tickers:
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period="30d")
            if hist.empty:
                print(f"Warning: No data for {ticker} (invalid ticker or market closed?)")
                continue
            
            latest = hist.iloc[-1]
            prev_close = hist.iloc[-2]['Close'] if len(hist) > 1 else latest['Close']
            
            price = latest['Close']
            change_pct = ((price - prev_close) / prev_close) * 100
            
            # 20-day annualized historical volatility
            returns = hist['Close'].pct_change().dropna()
            vol_20d = returns[-20:].std() * np.sqrt(252) * 100 if len(returns) >= 20 else 0.0
            
            data[ticker] = {
                'Price': round(price, 2),
                'Daily % Change': round(change_pct, 2),
                '20-Day Vol (%)': round(vol_20d, 1)
            }
        except Exception as e:
            print(f"Error fetching {ticker}: {e}")
    
    return pd.DataFrame.from_dict(data, orient='index')

def generate_report(df):
    today = datetime.now().strftime("%Y-%m-%d")
    print(f"\n=== Volatility Sentinel Daily Risk Report - {today} ===\n")
    print(df.to_string())
    
    print("\n--- Red Flags (Human Review Advised) ---")
    high_vol = df[df['20-Day Vol (%)'] > 40]
    if not high_vol.empty:
        print("High Volatility (>40% annualized):")
        print(", ".join(high_vol.index.tolist()))
    else:
        print("No extreme volatility flags.")
    
    if "^VIX" in df.index:
        vix = df.loc["^VIX"]['Price']
        print(f"\nVIX Fear Gauge: {vix:.2f} — ", end="")
        if vix > 30:
            print("Elevated market stress")
        elif vix > 20:
            print("Moderate caution")
        else:
            print("Relatively calm market")

# Run the report
if __name__ == "__main__":
    print("Fetching latest market data...\n")
    df = fetch_data(WATCHLIST)
    if not df.empty:
        generate_report(df)
    else:
        print("Failed to fetch any data — check connection or tickers.")
