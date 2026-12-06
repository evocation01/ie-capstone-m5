# IE Capstone Project: Deep Learning for Supply Chain Forecasting

## Project Overview

This repository contains the code, data, and documentation for the Industrial Engineering Capstone Project: **"A Comparative Analysis of Classical and Deep Learning Forecasting for Supply Chain Inventory Optimization."**

The project evaluates classical, machine learning, and deep learning forecasting methods on the Kaggle M5 Forecasting Accuracy dataset (Walmart retail data) and quantifies their financial impact through a (Q, r) inventory optimization simulation. A Next.js Decision Support System (DSS) operationalizes the results.

**Status: ✅ COMPLETED** — Final report, defense presentation, and deployment-ready frontend are included.

### Key Objectives

1. **Forecasting:** Benchmark 10+ competing models across three tiers of complexity:
   - **Classical:** Naive, SMA, WMA, SES, Holt Linear, Holt-Winters, ETS.
   - **Machine Learning:** LightGBM, XGBoost, Prophet, ARIMA / AutoARIMA.
   - **Deep Learning:** LSTM (log-transform) and DeepAR — including the solution to the sparsity penalty.
2. **Optimization:** Drive a theoretical inventory policy (Reorder Point, Safety Stock) using the forecasts.
3. **Comparison:** Quantify the financial impact ($) of model accuracy:
   - **Champion: LightGBM** — +19.5% cost savings ($125k).
   - **Deep Learning Breakthrough:** DeepAR handles zero-inflated demand via a Negative Binomial likelihood.
   - **Multi-store Validation:** Models tested across CA_1, CA_2, CA_3.

## Repository Structure

This is a **hybrid monorepo** containing a Python data-science backend and a Next.js frontend application.

```
ie-capstone-m5/
├── backend/                  # Python backend (data pipeline, training, validation)
│   ├── src/                  # Core Python modules (data, features, models, config, utils)
│   ├── scripts/              # Executable pipeline scripts (data prep, training, prediction, optimization)
│   ├── notebooks/            # Jupyter notebooks for EDA and prototyping
│   ├── testing/              # Pipeline output validation scripts
│   ├── reports/              # Summaries and diagram generators
│   └── results/              # Generated pipeline outputs (forecasts, optimization)
├── frontend/                 # Next.js Decision Support System (React, Recharts, Tailwind CSS)
│   ├── src/app/              # App Router pages (Dashboard, Sensitivity, Benchmark, Comparison, About)
│   ├── src/components/       # Shared React components (Sidebar, tooltips, skeletons)
│   └── public/               # Static assets and exported data (JSON)
├── docs/                     # Project documentation (blueprint, dataset overview, plans, reports)
├── lightning_logs/           # PyTorch Lightning training logs (optional)
└── KAGGLE.md                 # Kaggle competition information
```

**Note:** Large data files (`backend/data/`), model weights (`*.pt`, `*.pkl`), and generated results are excluded from Git via `.gitignore`.

## Getting Started

### Prerequisites

- **OS:** macOS, Linux, or Windows
- **Package Managers:** mamba (or conda) for Python, pnpm for Node.js
- **Git:** Version control
- **Kaggle API key:** For downloading the M5 dataset (optional; data can also be sourced from `backend/data/raw/`)

### 1. Python Environment Setup (Backend)

We use a dedicated **Mamba/Conda** environment for reproducibility.

```bash
# From the project root
cd backend

# Create and activate the environment
mamba create -n capstone python=3.10
mamba activate capstone

# Install dependencies
mamba install pytorch torchvision torchaudio -c pytorch
mamba install -c conda-forge jupyterlab numpy scikit-learn polars matplotlib seaborn lightgbm fastapi uvicorn statsmodels prophet xgboost

# Download the M5 dataset (requires Kaggle API key)
# kaggle competitions download -c m5-forecasting-accuracy
```

### 2. Frontend Setup (Decision Support System)

```bash
# From the project root
cd frontend

# Install dependencies
pnpm install

# Run the development server
pnpm dev
```

Open http://localhost:3002 to access the DSS.

**Available pages:**
- **Dashboard** (`/`): Main forecasting interface with SKU selection and inventory simulation
- **Sensitivity Analysis** (`/sensitivity`): Interactive What-If scenario analysis
- **Benchmark Results** (`/benchmark`): Comprehensive model performance comparison
- **Model Comparison** (`/comparison`): Detailed analysis of algorithms and use cases
- **About** (`/about`): Executive summary and key outcomes

## Methodology & Results

### Data Processing

- **Polars:** Used for high-performance data manipulation (the dataset has ~59M rows).
- **Feature Engineering:** Lags, rolling windows, and categorical encoding of calendar events.
- **Recursive Inference:** Multi-horizon forecasts are generated day-by-day to prevent data leakage.

### Modeling (The "Drag Race")

Ten-plus models were benchmarked across three tiers:

1. **Tier 1 (Classical):** Naive, SMA, WMA, SES, Holt Linear, Holt-Winters, ETS.
2. **Tier 2 (ML Baselines):** XGBoost, Random Forest, Prophet, ARIMA / AutoARIMA.
3. **Tier 3 (Deep Learning):**
   - **LightGBM:** Overall accuracy & financial champion (+19.5% savings).
   - **DeepAR:** Probabilistic model with Negative Binomial likelihood; addresses the sparsity penalty.
   - **LSTM (log-transform):** Handles zero-inflation via log(x+1).

### Optimization Results (Validated)

Inventory was simulated for 3,049 items over 28 days:

- **Baseline Cost (Naive):** $640,703
- **LightGBM Cost:** $515,513 → **+19.5% savings ($125k)**
- **DeepAR Cost:** **$272,000** → **+61.6% savings** (extreme CR scenario)
- **Multi-store Validation:** Models tested across CA_1, CA_2, CA_3 (RMSE range: 1.96–2.65)

### Visualization: Decision Support System

- **Next.js 16 (App Router):** Multi-page dashboard with sidebar navigation.
- **Interactive Components:** SKU selection, real-time inventory simulation, What-If analysis.
- **Advanced Analytics:** Sensitivity analysis, cost impact visualization, model comparison.
- **Recharts / D3:** For plotting forecast curves, confidence intervals, and performance metrics.
- **Tailwind CSS:** For responsive, professional styling.
- **SHAP:** Feature importance to explain model behavior.

## Project Timeline & Status

- **Phase I (IE4197) — COMPLETED:** Benchmarking framework, LightGBM champion, preliminary dashboard.
- **Phase II (IE4198) — COMPLETED:** DeepAR, Multi-Page DSS, Multi-Store Validation, SHAP explainability.
- **Phase III (Final Report) — COMPLETED:** Final report, defense presentation, and Vercel deployment.

## Team Members

- **AI & Software Lead:** Hakan İspir (Architecture, PyTorch, Pipeline, Frontend)
- **Optimization & Reporting Lead:** Boran Turan (Inventory Policy, Cost Analysis)
- **IE Analyst:** Ali Kahya (Classical Forecasting, EDA)

## Deployment on Vercel

The frontend is a standard Next.js app and can be deployed on Vercel:

1. Go to [vercel.com/new](https://vercel.com/new) and import this repository.
2. Set the **Root Directory** to `frontend`.
3. Click **Deploy**.

A `vercel.json` is included in the `frontend/` directory for explicit configuration. Alternatively, install the Vercel CLI:

```bash
cd frontend
pnpm dlx vercel --yes
```

## Documentation

### Project Documentation

- [Blueprint](./docs/Blueprint-M5-Capstone.md)
- [Dataset Overview](./docs/dataset-overview.md)
- [Update Plan](./docs/UPDATE_PLAN.md)
- [Kaggle Competition Info](./KAGGLE.md)

### Final Reports

- [IE4198 Final Report](./docs/ie4198/IE4198%20-%20Final%20Report.md)
- [IE4198 Midterm Progress Report](./docs/ie4198/IE4198%20Midterm%20Progress%20Report.md)
- [IE4197 Final Report](./docs/ie4197/IE4197%20-%20Final%20Report.md)

### Benchmark & Optimization

- [Benchmark Report](./backend/reports/summaries/benchmark_report.md)
- [Optimization Results](./backend/reports/summaries/optimization-results_lstm-lgbm.md)
- [Algorithm Comparison Plan](./backend/reports/summaries/algorithm-plan.md)

### Defense Materials

- [Defense QA Cheatsheet](./docs/ie4198/Defense_QA_Cheatsheet.md)
- [Presentation Script](./docs/ie4198/presentation_script.md)
- [IE4198 Final Presentation](./docs/ie4198/IE4198%20-%20Final%20Presentation.md)

## Authorship & Attribution

- The project code was written entirely by the project team, with AI assistance.
- Team members contributed additionally to reports, analysis, and recommendations.

## License

- Source code: [MIT](./LICENSE)
- Final report and written content: CC BY-NC-SA 4.0

## Why This Project for MSc Applications

This capstone demonstrates production-grade capabilities relevant to graduate study:

- **End-to-end MLOps pipeline** (Polars ETL, recursive inference to prevent data leakage, model training, benchmarking, inventory simulation).
- **Production frontend** (Next.js App Router, server/client architecture, responsive UI, data export for static consumption).
- **Financial impact analysis** ($125k savings, 19.5% cost reduction).
- **Explainable AI** (SHAP-based feature importance, sensitivity analysis of the Newsvendor Critical Ratio).
- **Validation framework** (hold-out evaluation, multi-store validation, recursive inference verification).
- **Professional documentation** (reports, presentations, defense Q&A materials).
