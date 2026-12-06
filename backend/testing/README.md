# Backend Testing

This directory contains the Python pytest test suite for the backend.

## Quick Start

```bash
# Use the capstone conda environment (required for pandas, polars, lightgbm, statsmodels, prophet, torch)
/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/ -v

# Or activate the environment first:
conda activate capstone
python -m pytest backend/testing/ -v
```

## With Coverage

```bash
# Terminal output with missing lines
/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/ \
  --cov=backend/src --cov-report=term-missing

# HTML report (opens in browser)
/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/ \
  --cov=backend/src --cov-report=html
```

## Test Files

| File | Purpose |
|------|---------|
| `test_metrics.py` | RMSE, WRMSSE, pinball loss, safety stock formulas |
| `test_models.py` | Classical forecasters (Holt-Winters, ARIMA, ETS) + Baseline LightGBM |
| `test_optimization.py` | RMSE calculation, financial cost functions |
| `test_paths.py` | Configuration path resolution |
| `test_logger.py` | Logger utility (handlers, levels, dedup) |
| `test_features.py` | Polars feature engineering (date, lag, rolling, price momentum) |
| `test_lstm.py` | M5LSTM PyTorch model shape/initialization |
| `test_ml_baselines.py` | XGBoost, RandomForest, Prophet forecasters |
| `test_paths.py` | Project path configuration |
| `validate_deepar.py` | DeepAR output validation |
| `validate_experiment_outputs.py` | Experiment output format validation |

## CI / Automation

For CI pipelines, install dependencies into a clean environment:

```bash
# Create env
mamba create -n ci python=3.10 -y
mamba activate ci
mamba install pandas polars lightgbm statsmodels prophet xgboost scikit-learn pytorch pytest pytest-cov -y

# Run tests
python -m pytest backend/testing/ --cov=backend/src --cov-report=xml
```

## Requirements

- Python 3.10+
- pandas, polars, lightgbm, statsmodels, prophet, xgboost, scikit-learn, torch, pytest, pytest-cov
- Use the provided `capstone` conda environment or create your own with the packages above