import yfinance as yf
import pandas as pd

# List of companies (NSE stocks)
stocks = {
    "infy": "INFY.NS",
    "tcs": "TCS.NS",
    "reliance": "RELIANCE.NS"
}

for name, ticker in stocks.items():
    print(f"Fetching data for {name}...")

    # Download 1 year data
    df = yf.download(ticker, period="1y")

    # Reset index so Date becomes a column
    df.reset_index(inplace=True)

    # Save to CSV
    df.to_csv(f"data/{name}.csv", index=False)

print("Data fetching completed!")