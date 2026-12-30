import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from factors import explain


def test_finds_a_mix_we_made_ourselves():
    random = np.random.default_rng(1)
    days = pd.date_range("2000", periods=5000)
    factors = pd.DataFrame(random.normal(0, 0.01, (5000, 2)), index=days, columns=["market", "momentum"])
    profit = 0.9 * factors["market"] + 0.5 * factors["momentum"] + random.normal(0, 0.001, 5000)
    found = explain(profit, factors)
    assert abs(found["betas"]["market"] - 0.9) < 0.01 and abs(found["betas"]["momentum"] - 0.5) < 0.01
    assert abs(found["t"]) < 3 and found["r2"] > 0.95
