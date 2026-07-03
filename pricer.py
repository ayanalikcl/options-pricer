import numpy as np
from scipy.stats import norm  # norm.cdf is the "N()" normal-distribution function


def black_scholes(S, K, r, sigma, T, option_type="call"):
    """Price a European option with the Black-Scholes formula."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    if option_type == "call":
        return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    else:  # put
        return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)


def delta(S, K, r, sigma, T, option_type="call"):
    """Delta: how much the option price moves when the share moves by 1."""
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    return norm.cdf(d1) if option_type == "call" else norm.cdf(d1) - 1

def monte_carlo(S, K, r, sigma, T, option_type="call", n=200_000, seed=1):
    """Price the same option by simulating thousands of random futures."""
    rng = np.random.default_rng(seed)
    Z = rng.standard_normal(n)
    ST = S * np.exp((r - 0.5 * sigma**2) * T + sigma * np.sqrt(T) * Z)
    payoff = np.maximum(ST - K, 0) if option_type == "call" else np.maximum(K - ST, 0)
    return np.exp(-r * T) * payoff.mean()

if __name__ == "__main__":
    S, K, r, sigma, T = 100, 100, 0.05, 0.20, 1.0
    print(f"Call price: {black_scholes(S, K, r, sigma, T, 'call'):.4f}")
    print(f"Put price:  {black_scholes(S, K, r, sigma, T, 'put'):.4f}")
    print(f"Call delta: {delta(S, K, r, sigma, T, 'call'):.4f}")
    print(f"Monte Carlo call: {monte_carlo(S, K, r, sigma, T, 'call'):.4f}")