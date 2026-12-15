"""Forecasting methods using untyped statistical libraries.

Type-checking note: statsmodels and pmdarima lack type stubs.
Line-level ignores suppress untyped-library noise.
"""

import logging
from typing import Final

import numpy as np
import pandas as pd
import pmdarima as pm  # pyright: ignore[reportMissingTypeStubs]
from statsmodels.tsa.arima.model import ARIMA  # pyright: ignore[reportMissingTypeStubs]
from statsmodels.tsa.exponential_smoothing.ets import ETSModel  # pyright: ignore[reportMissingTypeStubs]
from statsmodels.tsa.holtwinters import ExponentialSmoothing, SimpleExpSmoothing  # pyright: ignore[reportMissingTypeStubs]

logger = logging.getLogger(__name__)


class ClassicalForecaster:
    """
    Implements Tier 1 (Excel-like) and Tier 2 (ARIMA) forecasting methods.
    """

    history: Final[pd.Series]
    horizon: Final[int]

    def __init__(self, history: pd.Series, horizon: int = 28) -> None:
        self.history = history
        self.horizon = horizon

    def naive(self) -> pd.Series:
        """Forecast = Last observed value"""
        last_val: float = self.history.iloc[-1]  # pyright: ignore[reportAny]
        return pd.Series([last_val] * self.horizon)

    def moving_average(self, window: int = 28) -> pd.Series:
        """Simple Moving Average of the last 'window' days"""
        ma = self.history.iloc[-window:].mean()
        return pd.Series([ma] * self.horizon)

    def weighted_moving_average(self, weights: list[float] | None = None) -> pd.Series:
        """
        Weighted Moving Average.
        Weights should sum to 1 and be ordered from most recent to oldest.
        Example: [0.5 (t-1), 0.3 (t-2), 0.2 (t-3)]
        """
        if weights is None:
            weights = [0.5, 0.3, 0.2]
        window = len(weights)
        # Grab last 'window' values.
        # History is [... t-3, t-2, t-1].
        recent = self.history.iloc[-window:]

        # If weights are [0.5, 0.3, 0.2] (Most recent to oldest)
        # We need to reverse 'recent' to align: [t-1, t-2, t-3]
        recent_reversed = recent.iloc[::-1]

        if len(recent) < window:
            # Fallback to simple mean if not enough data
            return self.moving_average(window)

        wma: float = float(np.dot(recent_reversed.values, weights))  # pyright: ignore[reportAny, reportArgumentType]
        return pd.Series([wma] * self.horizon)

    def exponential_smoothing(self, alpha: float = 0.2) -> pd.Series:
        """Single Exponential Smoothing (SES)"""
        try:
            model = SimpleExpSmoothing(  # pyright: ignore[reportUnknownMemberType]
                self.history, initialization_method='estimated'
            ).fit(smoothing_level=alpha, optimized=False)
            return model.forecast(self.horizon)  # pyright: ignore[reportAny]
        except Exception as e:
            logger.exception(f'SES fit failed: {e}')
            return self.naive()

    def holt_linear(self) -> pd.Series:
        """Holt's Linear Trend method"""
        try:
            model = ExponentialSmoothing(self.history, trend='add', seasonal=None).fit()  # pyright: ignore[reportUnknownMemberType]
            return model.forecast(self.horizon)  # pyright: ignore[reportAny]
        except Exception as e:
            logger.exception(f'Holt Linear fit failed: {e}')
            return self.naive()

    def holt_winters(self, seasonal_periods: int = 7) -> pd.Series:
        """Holt-Winters (Triple Exponential Smoothing) with Additive Seasonality"""
        try:
            # We need enough data for seasonality
            if len(self.history) < 2 * seasonal_periods:
                return self.holt_linear()

            model = ExponentialSmoothing(  # pyright: ignore[reportUnknownMemberType]
                self.history,
                trend='add',
                seasonal='add',
                seasonal_periods=seasonal_periods,
            ).fit()
            return model.forecast(self.horizon)  # pyright: ignore[reportAny]
        except Exception as e:
            logger.exception(f'Holt-Winters fit failed: {e}')
            return self.holt_linear()

    def arima(self, order: tuple[int, int, int] = (1, 1, 1)) -> pd.Series:
        """
        ARIMA Model (Tier 2).
        Default order (1,1,1) is a basic starting point.
        In a real scenario, you'd use auto_arima to find the best order.
        """
        try:
            model = ARIMA(self.history, order=order).fit()  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]
            return model.forecast(self.horizon)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]
        except Exception as e:
            logger.exception(f'ARIMA fit failed: {e}')
            return self.naive()

    def auto_arima(self) -> pd.Series:
        """
        Auto ARIMA using pmdarima (Tier 2).
        Automatically selects the best (p,d,q) parameters based on AIC.
        """
        try:
            # We use a seasonal=True with m=7 for weekly seasonality
            # stepwise=True makes it faster
            model = pm.auto_arima(  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]
                self.history,
                seasonal=True,
                m=7,
                stepwise=True,
                suppress_warnings=True,
                error_action='ignore',
                max_p=3,
                max_q=3,  # Limiting for speed in benchmark
            )
            forecast = model.predict(n_periods=self.horizon)  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]
            return pd.Series(forecast)  # pyright: ignore[reportUnknownArgumentType]
        except Exception as e:
            # Fallback to simple ARIMA if auto fails
            logger.exception(f'auto_arima failed: {e}')
            return self.arima()

    def ets(self) -> pd.Series:
        """
        ETS (Error, Trend, Seasonal) Model using State Space approach.
        We use (Error=Add, Trend=Add, Seasonal=Add) which is robust for this data.
        """
        try:
            # We enforce positive data for ETS usually, but Additive is fine with 0s.
            # Seasonal periods = 7 for weekly data
            model = ETSModel(  # pyright: ignore[reportUnknownVariableType, reportUnknownMemberType]
                self.history.astype(float),
                error='add',
                trend='add',
                seasonal='add',
                seasonal_periods=7,
            ).fit(disp=False)
            return model.forecast(self.horizon)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType, reportAttributeAccessIssue]
        except Exception as e:
            # Fallback to Holt-Winters or Naive
            logger.exception(f'ETS fit failed: {e}')
            return self.holt_winters()
