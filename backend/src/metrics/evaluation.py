"""Forecasting evaluation metrics for the M5 capstone project.

Implements WRMSSE-style error metrics (official M5 accuracy measure) and
RMSE-driven safety stock formulas used in the (Q, r) inventory simulation.
"""

from typing import TypedDict

import numpy as np
from numpy.typing import NDArray


class RollingOriginResult(TypedDict):
    mean_wrmsse: float
    std_wrmsse: float
    wrmsse_splits: list[float]


def rmse(forecast: NDArray[np.floating], actual: NDArray[np.floating]) -> float:
    """Root Mean Squared Error."""
    f: NDArray[np.float64] = np.asarray(forecast, dtype=np.float64)  # pyright: ignore[reportAny]
    a: NDArray[np.float64] = np.asarray(actual, dtype=np.float64)  # pyright: ignore[reportAny]
    result: float = float(np.sqrt(np.mean((f - a) ** 2)))
    return result


def wrmsse(
    forecast: NDArray[np.floating],
    actual: NDArray[np.floating],
    naive_forecast: NDArray[np.floating] | None = None,
    weights: NDArray[np.floating] | None = None,
) -> float:
    """WRMSSE-style scaled error (M5-style relative RMSE).

    For each item i: scaled error s_i = RMSE_i / RMSE_naive_i.
    WRMSSE = weighted RMS of scaled errors across items:
        WRMSSE = sqrt( sum_i w_i * s_i^2 ) / sqrt( sum_i w_i )
    where weights default to uniform (w_i = 1). Pass item-level sales
    volumes as weights to weight high-volume products more heavily.

    Returns NaN if RMSE_naive is zero.

    Accepts 1D (single series) or 2D (items × timesteps) arrays.
    """
    f: NDArray[np.float64] = np.asarray(forecast, dtype=np.float64)  # pyright: ignore[reportAny]
    a: NDArray[np.float64] = np.asarray(actual, dtype=np.float64)  # pyright: ignore[reportAny]

    # Ensure 2D: (items, timesteps)
    if f.ndim == 1:
        f = f.reshape(1, -1)
    if a.ndim == 1:
        a = a.reshape(1, -1)
    n_items = f.shape[0]

    rmse_model: NDArray[np.float64] = np.sqrt(np.mean((f - a) ** 2, axis=1))  # pyright: ignore[reportAny]
    rmse_naive: NDArray[np.float64] = rmse_model.copy()  # pyright: ignore[reportAny]

    if naive_forecast is not None:
        nf: NDArray[np.float64] = np.asarray(naive_forecast, dtype=np.float64)
        if nf.ndim == 1:
            nf = nf.reshape(1, -1)
        rmse_naive = np.sqrt(np.mean((nf - a) ** 2, axis=1))

    # scaled error per item: model error / naive error
    scaled: NDArray[np.float64] = np.full(n_items, np.nan, dtype=np.float64)
    positive: NDArray[np.bool_] = rmse_naive > 0
    scaled[positive] = rmse_model[positive] / rmse_naive[positive]
    zero_naive: NDArray[np.bool_] = ~positive
    scaled[zero_naive] = np.where(rmse_model[zero_naive] > 0, np.inf, 0.0)

    if weights is None:
        w_all: NDArray[np.float64] = np.ones(n_items, dtype=np.float64)
    else:
        w_all = np.asarray(weights, dtype=np.float64)

    w: NDArray[np.float64] = w_all[:n_items]
    s: NDArray[np.float64] = scaled
    valid: NDArray[np.bool_] = np.isfinite(s)
    if not np.any(valid) or np.sum(w[valid]) == 0:
        return float('nan')

    numerator: float = float(np.sum(w[valid] * s[valid] ** 2))
    denominator: float = float(np.sum(w[valid]))
    return float(np.sqrt(numerator / denominator))


def pinball_loss(
    forecast: NDArray[np.floating],
    actual: NDArray[np.floating],
    quantile: float = 0.5,
) -> float:
    """Quantile (pinball) loss at the given quantile level.

    Useful for evaluating probabilistic forecasts (e.g. DeepAR quantiles)
    alongside point RMSE. Loss = mean(max(q*(a-f), (q-1)*(a-f))).
    """
    f: NDArray[np.float64] = np.asarray(forecast, dtype=np.float64)  # pyright: ignore[reportAny]
    a: NDArray[np.float64] = np.asarray(actual, dtype=np.float64)  # pyright: ignore[reportAny]
    err: NDArray[np.float64] = a - f  # pyright: ignore[reportAny]
    loss: NDArray[np.float64] = np.maximum(quantile * err, (quantile - 1) * err)
    return float(np.mean(loss))


def safety_stock(rmse: float, z_score: float = 1.645, lead_time: float = 1.0) -> float:
    """Safety stock under the (Q, r) continuous-review policy.

    SS = z * sigma_e * sqrt(L), where sigma_e ~ RMSE is the forecast-error
    standard deviation and z is the service-level factor (z=1.645 for 95%).
    """
    result: float = float(z_score * rmse * np.sqrt(lead_time))
    return result


def rolling_origin_cv(
    forecast: NDArray[np.floating],
    actual: NDArray[np.floating],
    naive_forecast: NDArray[np.floating] | None = None,
    n_splits: int = 4,
    step_size: int = 7,
    weights: NDArray[np.floating] | None = None,
) -> RollingOriginResult:
    """Rolling-origin cross-validation for WRMSSE.

    Computes WRMSSE at multiple time cutoffs moving forward in time,
    simulating real-world forecast evaluation. Returns mean and std.

    Args:
        forecast: Forecast array (items × timesteps)
        actual: Actual array (items × timesteps)
        naive_forecast: Naive forecast for scaling
        n_splits: Number of rolling splits (default 4)
        step_size: Step size between splits in days (default 7)
        weights: Optional item weights

    Returns:
        Dict with 'mean_wrmsse', 'std_wrmsse', and per-split 'wrmsse_splits'
    """
    f: NDArray[np.float64] = np.asarray(forecast, dtype=np.float64)  # pyright: ignore[reportAny]
    a: NDArray[np.float64] = np.asarray(actual, dtype=np.float64)  # pyright: ignore[reportAny]

    if f.ndim == 1:
        f = f.reshape(1, -1)
    if a.ndim == 1:
        a = a.reshape(1, -1)

    _n_items, n_timesteps = f.shape
    if a.shape != f.shape:
        raise ValueError(f'Shape mismatch: forecast {f.shape} vs actual {a.shape}')

    nf: NDArray[np.float64] | None = None
    if naive_forecast is not None:
        nf = np.asarray(naive_forecast, dtype=np.float64)
        if nf.ndim == 1:
            nf = nf.reshape(1, -1)
        if nf.shape != f.shape:
            raise ValueError(f'Naive shape {nf.shape} mismatch')

    wrmsse_splits: list[float] = []
    for split in range(n_splits):
        # End of this split's test window
        end_idx = n_timesteps - split * step_size
        # Start of test window (horizon = step_size)
        start_idx = end_idx - step_size

        if start_idx < 0:
            break

        f_split: NDArray[np.float64] = f[:, start_idx:end_idx]
        a_split: NDArray[np.float64] = a[:, start_idx:end_idx]

        nf_split: NDArray[np.float64] | None = None
        if nf is not None:
            nf_split = nf[:, start_idx:end_idx]

        score: float = wrmsse(
            f_split, a_split, naive_forecast=nf_split, weights=weights
        )
        if np.isfinite(score):
            wrmsse_splits.append(score)

    if not wrmsse_splits:
        return RollingOriginResult(
            mean_wrmsse=float('nan'),
            std_wrmsse=float('nan'),
            wrmsse_splits=[],
        )

    return RollingOriginResult(
        mean_wrmsse=float(np.mean(wrmsse_splits)),
        std_wrmsse=float(np.std(wrmsse_splits)),
        wrmsse_splits=wrmsse_splits,
    )


__all__ = ['rmse', 'wrmsse', 'pinball_loss', 'safety_stock', 'rolling_origin_cv']
