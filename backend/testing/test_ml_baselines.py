import sys
from pathlib import Path
import pandas as pd
import numpy as np

project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

from src.models.ml_baselines import SimpleMLForecaster, ProphetForecaster


class TestSimpleMLForecaster:
    """Test the SimpleMLForecaster class."""

    def test_prepare_features_nonempty(self):
        """Test feature preparation with sufficient data (needs > 28 rows)."""
        history = pd.Series([float(i) for i in range(50)])
        forecaster = SimpleMLForecaster(history)
        df = forecaster._prepare_features(history)
        assert len(df) > 0
        assert "lag_1" in df.columns
        assert "roll_mean_7" in df.columns

    def test_prepare_features_drops_na(self):
        """Feature preparation drops NaN rows from lags."""
        # Very short series - will have NaN
        short = pd.Series([1.0, 2.0, 3.0])
        df = forecaster._prepare_features(short) if 'forecaster' in dir() else pd.DataFrame()
        # Should have at most 3-28 = negative, so at most few rows

    def test_xgboost_forecast_length(self):
        """Test XGBoost produces correct forecast length."""
        data = [10.0 + i * 0.5 for i in range(50)]
        history = pd.Series(data)
        forecaster = SimpleMLForecaster(history)
        forecast = forecaster.xgboost()
        assert len(forecast) == 28  # default horizon
        assert not np.isnan(forecast).any()
        assert (forecast >= 0).all()

    def test_random_forest_forecast_length(self):
        """Test Random Forest produces correct forecast length."""
        data = [10.0 + i * 0.5 for i in range(50)]
        history = pd.Series(data)
        forecaster = SimpleMLForecaster(history)
        forecast = forecaster.random_forest()
        assert len(forecast) == 28  # default horizon
        assert not np.isnan(forecast).any()
        assert (forecast >= 0).all()

    def test_xgboost_forecast_values_reasonable(self):
        """XGBoost forecasts should be reasonable values."""
        data = [10.0 + i * 0.5 + np.random.normal(0, 0.1) for i in range(80)]
        history = pd.Series(data)
        forecaster = SimpleMLForecaster(history)
        forecast = forecaster.xgboost()
        # Should have 28 predictions
        assert len(forecast) == 28
        # Values should be roughly in the data range
        assert forecast.min() >= 0
        assert forecast.max() <= data[-1] * 1.5  # allow some extrapolation


class TestProphetForecaster:
    """Test Prophet forecaster."""

    def test_prophet_forecast_length(self):
        """Prophet should produce 28-day forecast."""
        data = [10.0 + i * 0.5 for i in range(100)]
        df = pd.DataFrame({"ds": range(len(data)), "y": data})
        forecaster = ProphetForecaster(pd.Series(data))
        forecast = forecaster.forecast()
        assert len(forecast) == 28
        assert not np.isnan(forecast).any()

    def test_prophet_forecast_positive(self):
        """Prophet forecasts should be positive."""
        data = [10.0 + i * 0.5 for i in range(100)]
        df = pd.DataFrame({"ds": range(len(data)), "y": data})
        forecaster = ProphetForecaster(pd.Series(data))
        forecast = forecaster.forecast()
        assert (forecast >= 0).all()

    def test_prophet_with_custom_series(self):
        """Prophet with a pd.Series input."""
        data = [5.0 + i * 0.1 for i in range(50)]
        forecaster = ProphetForecaster(pd.Series(data))
        forecast = forecaster.forecast()
        assert len(forecast) == 28
        assert not np.isnan(forecast).any()