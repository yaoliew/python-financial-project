import numpy as np
from src.portfolio import min_variance


def test_min_variance_weights():
    cov = np.array([
        [0.04, 0.01],
        [0.01, 0.09]
    ])

    weights = min_variance(cov)

    assert np.isclose(weights.sum(), 1.0)
    assert all(w >= 0 for w in weights)
