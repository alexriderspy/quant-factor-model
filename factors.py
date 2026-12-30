"""Why did a rule make money? Split its profit into known reasons (factors) and what's left over (alpha)."""
import io
from pathlib import Path

import numpy as np
import pandas as pd

DATA = Path(__file__).parent / "data"
DAYS = 252
NAMES = {"Mkt-RF": "market", "SMB": "small", "HML": "cheap", "RMW": "profitable", "CMA": "careful", "Mom": "momentum"}


def read_table(lines, header):
    """0.56 in the file means 0.56 percent, so we divide by 100."""
    table = pd.read_csv(io.StringIO("\n".join([header] + lines)), index_col=0)
    table.columns = table.columns.str.strip()
    table.index = pd.to_datetime(table.index.astype(str).str.strip(), format="%Y%m%d")
    return table.astype(float).replace([-99.99, -999], np.nan) / 100


def daily_lines(file):
    return [line for line in (DATA / file).read_text().splitlines() if line.strip()[:8].isdigit()]


def load_factors():
    five = read_table(daily_lines("F-F_Research_Data_5_Factors_2x3_daily.csv"), ",Mkt-RF,SMB,HML,RMW,CMA,RF")
    momentum = read_table(daily_lines("F-F_Momentum_Factor_daily.csv"), ",Mom")
    table = five.join(momentum, how="inner")
    return table[list(NAMES)].rename(columns=NAMES), table["RF"]


def load_industries():
    lines = (DATA / "49_Industry_Portfolios_Daily.csv").read_text().splitlines()
    first = next(n for n, line in enumerate(lines) if "Average Value Weighted" in line)
    last = next(n for n, line in enumerate(lines) if "Average Equal Weighted" in line)
    return read_table([line for line in lines[first + 2:last] if line.strip()], lines[first + 1])


def momentum_rule(returns, top=5, cost=0.0005):
    """The winner of the first project: once a month, own the 5 industries that did best over the last year."""
    prices = (1 + returns.fillna(0)).cumprod()
    score = (prices / prices.shift(DAYS) - 1).where(returns.notna())
    best = score.rank(axis=1, ascending=False) <= top
    month = best.index.to_period("M")
    weights = (best[~month.duplicated(keep="last")] / top).reindex(best.index).ffill().fillna(0)
    owned = weights.shift(1).fillna(0)
    return (owned * returns).sum(axis=1) - owned.diff().abs().sum(axis=1) * cost


def explain(profit, factors):
    """Linear regression: which mix of factors looks most like this profit?"""
    both = factors.join(profit.rename("profit"), how="inner").dropna()
    x = np.column_stack([np.ones(len(both)), both[factors.columns]])
    y = both["profit"].to_numpy()
    betas, *_ = np.linalg.lstsq(x, y, rcond=None)
    left = y - x @ betas
    error = np.sqrt(np.diag(np.linalg.inv(x.T @ x)) * left.var(ddof=x.shape[1]))
    return {"alpha": betas[0] * DAYS, "t": betas[0] / error[0], "r2": 1 - left.var() / y.var(),
            "betas": dict(zip(factors.columns, betas[1:])), "given": {n: b * both[n].mean() * DAYS for n, b in zip(factors.columns, betas[1:])},
            "profit": y.mean() * DAYS}
