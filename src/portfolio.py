import numpy as np
from scipy.optimize import minimize

def min_variance(cov):
    n = cov.shape[0]
    init = np.ones(n) / n

    def objective(w):
        return w.T @ cov @ w

    constraints = ({'type': 'eq', 'fun': lambda w: w.sum() - 1})
    bounds = [(0, 1)] * n

    result = minimize(objective, init, bounds=bounds, constraints=constraints)
    return result.x