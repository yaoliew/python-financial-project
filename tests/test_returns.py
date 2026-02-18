import numpy as np
import pandas as pd
from src.returns import log_returns, annualized_vol


def test_log_returns_shape():
    prices = pd.DataFrame({
        "AAPL": [100, 101, 102, 103]
    })
    returns = log_returns(prices)
    assert len(returns) == len(prices) - 1


def test_annualized_vol_positive():
    returns = pd.Series(np.random.normal(0, 0.01, 500))
    vol = annualized_vol(returns)
    assert vol > 0
