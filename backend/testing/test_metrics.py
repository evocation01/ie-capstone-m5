import sys
from pathlib import Path
from typing import Any

import numpy as np
import pytest

# Add backend root to sys.path to import src
project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

from src.metrics.evaluation import pinball_loss, rmse, safety_stock, wrmsse


def test_rmse_known_value():
    forecast = np.array([[10, 20, 30]])
    actual = np.array([[10, 20, 30]])
    assert rmse(forecast, actual) == 0.0

    forecast = np.array([[15, 25, 35]])
    actual = np.array([[10, 20, 30]])
    assert rmse(forecast, actual) == pytest.approx(5.0)  # pyright: ignore[reportUnknownMemberType]


def test_wrmsse_perfect_model_beats_naive():
    actual = np.array([[10, 20, 30] * 4])
    naive = np.array([[15, 25, 35] * 4])
    forecast = actual.copy()
    assert wrmsse(forecast, actual, naive_forecast=naive) == 0.0


def test_wrmsse_equal_to_naive_is_one():
    actual = np.array([[10, 20, 30] * 4])
    naive = np.array([[12, 22, 32] * 4])
    forecast = naive.copy()
    assert wrmsse(forecast, actual, naive_forecast=naive) == pytest.approx(1.0)  # pyright: ignore[reportUnknownMemberType]


def test_wrmsse_2d_two_items():
    actual = np.array([[10, 20, 30] * 4, [10, 20, 30] * 4])
    naive = np.array(
        [[10, 20, 30] * 4, [12, 22, 32] * 4]
    )  # second item has nonzero naive error
    forecast = np.array([[10, 20, 30] * 4, [11, 21, 31] * 4])
    value = wrmsse(forecast, actual, naive_forecast=naive)
    assert value > 0.0


def test_safety_stock_formula():
    # SS = z * rmse * sqrt(L) = 1.645 * 2.0 * 1.0
    assert safety_stock(2.0, z_score=1.645, lead_time=1.0) == pytest.approx(3.29)  # pyright: ignore[reportUnknownMemberType]


def test_pinball_loss_median():
    forecast = np.array([1.0, 2.0, 3.0])
    actual = np.array([1.0, 4.0, 3.0])
    # Errors: 0, -2, 0 -> loss at q=0.5: 0, 1, 0 -> mean = 1/3
    assert pinball_loss(forecast, actual, quantile=0.5) == pytest.approx(1.0 / 3.0)  # pyright: ignore[reportUnknownMemberType]
