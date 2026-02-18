from src.risk import var, cvar
import numpy as np

def test_var_cvar():
    data = np.random.normal(0, 0.01, 1000)
    assert var(data) < 0
    assert cvar(data) < var(data)