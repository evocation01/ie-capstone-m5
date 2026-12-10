# Backend ML & Data Pipeline

This directory contains the Python code for the data processing, model training, forecasting, and optimization pipeline.

## Directory Structure

```
backend/
├── data/
│   ├── processed/       # Parquet files (ETL outputs)
│   └── raw/             # Original M5 competition files
├── models/              # Saved model artifacts (lstm_best.pt, baseline_lgbm.pkl)
├── notebooks/           # Jupyter notebooks for EDA and prototyping
├── reports/
│   ├── diagrams/        # Fishbone, Gantt, pipeline diagrams
│   └── summaries/       # Benchmark, optimization, training summaries
├── results/
│   ├── benchmark/       # Leaderboard CSVs
│   ├── forecasts/       # 28-day forecast CSVs
│   └── optimization/    # Cost comparison and optimization summaries
├── scripts/
│   ├── data_preparation/  # ETL, feature engineering, sample extraction
│   ├── optimization/      # Inventory cost simulation (calculate_ss, optimize)
│   ├── prediction/        # Forecast generation (benchmark_models, predict_*)
│   ├── training/          # Model training (train_lgbm, train_lstm, train_deepar)
│   └── validation/        # Cross-store and model validation
├── src/
│   ├── config/          # Path and experiment configuration
│   ├── data/            # Dataset and ingestion modules
│   ├── features/        # Feature engineering modules
│   ├── models/          # Model definitions (baseline, classical, lstm, ml_baselines)
│   └── utils/           # Logging and utility helpers
└── testing/             # Output format and integrity validation
```

## Getting Started

### Prerequisites

- **mamba** or **conda** for Python ML runtime environment (PyTorch, LightGBM, etc.)
- **uv** for development tooling (ruff, basedpyright, pytest)
- **Python 3.10**
- **GPU support** (optional, for LSTM/DeepAR; CPU-only is supported)

### Environment Setup

```bash
# From the project root
cd backend

# Create and activate the conda environment for ML runtime
mamba create -n capstone python=3.10
mamba activate capstone

# Install ML dependencies
mamba install pytorch torchvision torchaudio -c pytorch
mamba install -c conda-forge numpy scikit-learn polars matplotlib seaborn lightgbm fastapi uvicorn statsmodels prophet xgboost

# Install dev tools (ruff, basedpyright, pytest) included in conda env
# (or install separately: mamba install -c conda-forge ruff basedpyright pytest)
```

### Data Preparation

The M5 dataset should be downloaded to `backend/data/raw/`. If you have a Kaggle API key:

```bash
kaggle competitions download -c m5-forecasting-accuracy
unzip m5-forecasting-accuracy.zip -d backend/data/raw/
```

## Running the Pipeline

All commands are run from the project root (`ie-capstone-m5/`).

### 1. Data Preparation

```bash
python backend/scripts/data_preparation/preprocess.py
python backend/scripts/data_preparation/make_features.py
```

### 2. Model Training

```bash
# Train LightGBM (champion)
python backend/scripts/training/train_lgbm.py

# Train LSTM (log-transform, addresses sparsity)
python backend/scripts/training/train_lstm.py
# or the zero-inflated variant
python backend/scripts/training/train_lstm_zero_inflated.py

# Train DeepAR (probabilistic)
python backend/scripts/training/train_deepar.py
```

### 3. Generate Forecasts

```bash
python backend/scripts/prediction/predict_lgbm.py
python backend/scripts/prediction/predict_lstm.py
python backend/scripts/prediction/predict_deepar.py
```

### 4. Run Benchmark

```bash
python backend/scripts/prediction/benchmark_models.py
```

### 5. Run Optimization

```bash
python backend/scripts/optimization/optimize.py
```

### 6. Validate Outputs

```bash
python backend/testing/validate_experiment_outputs.py
```

## Key Results

| Model          | RMSE | Total Logistics Cost | Savings vs. Naive |
| -------------- | ---- | -------------------- | ----------------- |
| **Naive**      | 2.86 | $640,703             | Baseline          |
| **LightGBM**   | 1.96 | $515,513             | **+19.5%**        |
| **DeepAR**     | 2.15 | $272,000             | **+61.6%**        |
| **LSTM**       | 3.58 | $1,475,249           | -108.5%           |

See [benchmark_report.md](./reports/summaries/benchmark_report.md) and [optimization-results_lstm-lgbm.md](./reports/summaries/optimization-results_lstm-lgbm.md) for full details.