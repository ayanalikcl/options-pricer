import numpy as np
from pricer import black_scholes, delta


def test_call_price():
    # Known textbook answer for these standard inputs
    price = black_scholes(100, 100, 0.05, 0.20, 1.0, "call")
    assert abs(price - 10.4506) < 0.001


def test_put_call_parity():
    #  An iron rule: call - put must equal S - K*exp(-rT)
    c = black_scholes(100, 100, 0.05, 0.20, 1.0, "call")
    p = black_scholes(100, 100, 0.05, 0.20, 1.0, "put")
    assert abs((c-p) - (100 - 100 * np.exp(-0.05 ))) < 1e-9


def test_delta_call():
    assert abs(delta(100, 100, 0.05, 0.20, 1.0, "call") - 0.6368) < 0.001

def test_monte_carlo_matches_formula():
    from pricer import monte_carlo
    mc = monte_carlo(100, 100, 0.05, 0.20, 1.0, "call")
    formula = black_scholes(100, 100, 0.05, 0.20, 1.0, "call")
    assert abs(mc - formula) < 0.1