import numpy as np

def var(returns, level=0.05):
    return np.percentile(returns, level * 100)

def var99(returns, level=0.01):
    return np.percentile(returns, level * 100)

def var999(returns, level=0.001):
    return np.percentile(returns, level * 100)

def cvar(returns, level=0.05):
    cutoff = np.percentile(returns, level * 100)
    return returns[returns <= cutoff].mean()

def cvar99(returns, level=0.01):
    cutoff = np.percentile(returns, level * 100)
    return returns[returns <= cutoff].mean()

def cvar999(returns, level=0.001):
    cutoff = np.percentile(returns, level * 100)
    return returns[returns <= cutoff].mean()