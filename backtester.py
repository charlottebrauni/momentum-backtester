import yfinance

tickers = ["SPY", "GLD", "TLT", "EFA", "VNQ"]

spy = yfinance.download(tickers, "2025-01-01")
print(spy["Close"])