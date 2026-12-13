"""Forecasting evaluation metrics for the M5 capstone project.

Implements WRMSSE-style error metrics (official M5 accuracy measure) and
RMSE-driven safety stock formulas used in the (Q, r) inventory simulation.
"""

import numpy as np
from numpy.typing import NDArray


def rmse(forecast: NDArray[np.floating], actual: NDArray[np.floating]) -> float:
    """Root Mean Squared Error."""
    f = np.asarray(forecast, dtype=np.float64)
    a = np.asarray(actual, dtype=np.float64)
    return float(np.sqrt(np.mean((f - a) ** 2)))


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
    f = np.asarray(forecast, dtype=float)
    a = np.asarray(actual, dtype=float)

    # Ensure 2D: (items, timesteps)
    if f.ndim == 1:
        f = f.reshape(1, -1)
    if a.ndim == 1:
        a = a.reshape(1, -1)
    n_items = f.shape[0]

    rmse_model = np.sqrt(np.mean((f - a) ** 2, axis=1))
    rmse_naive = rmse_model.copy()

    if naive_forecast is not None:
        nf = np.asarray(naive_forecast, dtype=float)
        if nf.ndim == 1:
            nf = nf.reshape(1, -1)
        rmse_naive = np.sqrt(np.mean((nf - a) ** 2, axis=1))

    # scaled error per item: model error / naive error
    scaled = np.full(n_items, np.nan)
    positive = rmse_naive > 0
    scaled[positive] = rmse_model[positive] / rmse_naive[positive]
    zero_naive = ~positive
    scaled[zero_naive] = np.where(rmse_model[zero_naive] > 0, np.inf, 0.0)

    if weights is None:
        weights = np.ones(n_items)
    else:
        weights = np.asarray(weights, dtype=float)

    w = weights[:n_items]
    s = scaled
    valid = np.isfinite(s)
    if not np.any(valid) or np.sum(w[valid]) == 0:
        return float('nan')

    numerator = float(np.sum(w[valid] * s[valid] ** 2))
    denominator = float(np.sum(w[valid]))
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
    f = np.asarray(forecast, dtype=float)
    a = np.asarray(actual, dtype=float)
    err = a - f
    loss = np.maximum(quantile * err, (quantile - 1) * err)
    return float(np.mean(loss))


def safety_stock(rmse: float, z_score: float = 1.645, lead_time: float = 1.0) -> float:
    """Safety stock under the (Q, r) continuous-review policy.

    SS = z * sigma_e * sqrt(L), where sigma_e ~ RMSE is the forecast-error
    standard deviation and z is the service-level factor (z=1.645 for 95%).
    """
    return float(z_score * rmse * np.sqrt(lead_time))


__all__ = ['rmse', 'wrmsse', 'pinball_loss', 'safety_stock']
