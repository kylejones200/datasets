"""Synthetic data for "Portfolio Management in Quant Finance".

https://medium.com/@kyle-t-jones/portfolio-management-in-quant-finance-e7625cc3fbe9

Reproduces the article's own data-generation code, copied verbatim from the
article as it appears in the Medium export. Run: python generate.py
Writes: asset_returns.csv, random_portfolios.csv, market_asset_returns.csv
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent

import numpy as np

def generate_asset_returns(n_assets=3, n_periods=1000, seed=42):
    np.random.seed(seed)
    mean_returns = np.random.uniform(0.05, 0.15, n_assets)
    cov_matrix = np.random.uniform(0.001, 0.02, size=(n_assets, n_assets))
    cov_matrix = 0.5 * (cov_matrix + cov_matrix.T)  # Symmetric
    np.fill_diagonal(cov_matrix, np.random.uniform(0.01, 0.03, n_assets))
    returns = np.random.multivariate_normal(mean_returns, cov_matrix, size=n_periods)
    return returns, mean_returns, cov_matrix

def portfolio_performance(weights, mean_returns, cov_matrix):
    ret = np.dot(weights, mean_returns)
    vol = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights)))
    return ret, vol

# Generate efficient frontier
def efficient_frontier(mean_returns, cov_matrix, n_portfolios=1000):
    n_assets = len(mean_returns)
    results = np.zeros((n_portfolios, 3))
    weights_record = []
    for i in range(n_portfolios):
        weights = np.random.dirichlet(np.ones(n_assets))
        ret, vol = portfolio_performance(weights, mean_returns, cov_matrix)
        sharpe = ret / vol
        results[i, 0], results[i, 1], results[i, 2] = ret, vol, sharpe
        weights_record.append(weights)
    return results, weights_record

returns, mean_returns, cov_matrix = generate_asset_returns()

results, _ = efficient_frontier(mean_returns, cov_matrix)

market_returns = np.random.normal(0.1, 0.15, size=1000)
asset_returns = 1.1 * market_returns + np.random.normal(0, 0.05, size=1000)

# --- save (added) ---
import pandas as pd
pd.DataFrame(returns, columns=[f'asset_{i + 1}' for i in range(returns.shape[1])]).to_csv(OUT / 'asset_returns.csv', index_label='period')
pd.DataFrame(results, columns=['return', 'volatility', 'sharpe']).to_csv(OUT / 'random_portfolios.csv', index=False)
pd.DataFrame({'market_returns': market_returns, 'asset_returns': asset_returns}).to_csv(OUT / 'market_asset_returns.csv', index=False)
