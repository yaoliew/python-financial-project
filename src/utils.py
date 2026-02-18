import numpy as np
import pandas as pd


def validate_prices(prices: pd.DataFrame):
    if prices.empty:
        raise ValueError("Price data is empty")
    if prices.isnull().values.any():
        raise ValueError("Price data contains NaNs")


def annualize_return(returns, periods=252):
    return returns.mean() * periods


def sharpe_ratio(returns, risk_free_rate=0.0, periods=252):
    excess = returns - risk_free_rate / periods
    return np.sqrt(periods) * excess.mean() / excess.std()
