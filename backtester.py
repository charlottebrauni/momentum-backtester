import yfinance

# input tickers of ETFs you want to backtest
tickers = ["SPY", "GLD", "TLT", "EFA", "VNQ"]

# download prices from yahoo finance using yfinance
prices = yfinance.download(tickers, "2025-01-01")
closing_prices = prices["Close"]

# find monthly_prices by resampling by month and only collecting last per month
monthly_prices = closing_prices.resample("ME").last()

# calculate change in price (return) compared to same month last year
yearly_returns = monthly_prices.pct_change(periods = 12)

# shift one month down so signal is allocated to month in which you decide what to hold
signal = yearly_returns.shift(periods = 1)

# drop empty rows, then return ETF with max return per month (row)
maximum = signal.dropna().idxmax(axis = 1)
print(maximum)

# calculate monthly returns
monthly_returns = monthly_prices.pct_change()

# find monthly return of only the winning ETF