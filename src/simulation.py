import numpy as np

def monte_carlo(mu, sigma, days=252, sims=1000):
    returns = np.random.normal(mu, sigma, (days, sims))
    price_paths = (1 + returns).cumprod(axis=0)
    return price_paths