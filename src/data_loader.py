import yfinance as yf
import pandas as pd


def load_prices(tickers, start, end):
    data = yf.download(
        tickers,
        start=start,
        end=end,
        auto_adjust=True,   # 🔥 THIS fixes it
        progress=False
    )

    # When auto_adjust=True, prices are already adjusted
    prices = data["Close"]

    if isinstance(prices, pd.Series):
        prices = prices.to_frame()

    return prices.dropna()
