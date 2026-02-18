import numpy as np

def log_returns(prices):
    return np.log(prices / prices.shift(1)).dropna()

def annualized_vol(returns, periods=252):
    return returns.std() * np.sqrt(periods)