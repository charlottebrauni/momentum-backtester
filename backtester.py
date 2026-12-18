import yfinance

tickers = ["SPY", "GLD", "TLT", "EFA", "VNQ"]

returns = yfinance.download(tickers, "2025-01-01")
print(spy["Close"])