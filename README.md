# IE Capstone Project: Deep Learning for Supply Chain Forecasting

## Problem Statement

Accurate retail demand forecasting is a core challenge in supply chain operations. In highly intermittent (zero-inflated) retail data such as the Kaggle M5 Forecasting Accuracy dataset, traditional statistical models break down, while standard deep learning models (LSTM) suffer from the "sparsity penalty" — they predict fractional "safe mean" values during zero-demand periods, inflating holding costs.

This project compares classical, machine learning, and deep learning forecasting models on the M5 dataset and converts forecast accuracy into financial impact through a (Q, r) inventory optimization simulation, operationalized in a Next.js Decision Support System.

## System Architecture

The project is a hybrid monorepo:

- **Backend (`backend/`)** — Python data-science pipeline: Polars ETL, feature engineering, model training (LightGBM, LSTM, DeepAR), recursive inference to prevent data leakage, benchmarking, and (Q, r) inventory cost simulation.
- **Frontend (`frontend/`)** — Next.js 16 (App Router) Decision Support System with multi-page navigation (Dashboard, Sensitivity Analysis, Benchmark Results, Model Comparison, About).
- **Docs (`docs/`)** — Blueprint, dataset overview, final reports, plans, and defense materials.
- **Deployment** — The frontend is configured for Vercel (see `frontend/vercel.json`).

Large data files (`backend/data/`), model weights (`*.pt`, `*.pkl`), and generated results are excluded from Git via `.gitignore`.

## Benchmark Results Table

| Model | RMSE | Total Logistics Cost | Savings vs. Naive |
| --- | --- | --- | --- |
| **Naive** | 2.86 | $640,703 | Baseline |
| **LightGBM** | 1.96 | $515,513 | +19.5% |
| **DeepAR** | 2.15 | $272,000 | +61.6% |
| **LSTM** | 3.58 | $1,475,249 | -108.5% |

Full benchmark reports: [benchmark_report.md](./backend/reports/summaries/benchmark_report.md), [optimization-results_lstm-lgbm.md](./backend/reports/summaries/optimization-results_lstm-lgbm.md).

## Key Findings

1. **LightGBM is the overall champion** — best balance of accuracy and financial impact (+19.5% cost savings, ~$125k vs naive).
2. **DeepAR solved the sparsity penalty** — its Negative Binomial likelihood handles zero-inflated demand, reducing total cost by more than 61% in the extreme Critical Ratio scenario.
3. **Standard LSTM underperformed financially** — the sparsity penalty caused constant fractional forecasts, inflating holding costs.
4. **Recursive inference prevented data leakage**, making the operational cost simulation realistic.
5. **The DSS lets decision-makers re-optimize model choice via the Newsvendor Critical Ratio** (stockout vs holding cost).

## Repository Structure

```
ie-capstone-m5/
├── backend/                  # Python backend (data pipeline, training, validation)
│   ├── src/                  # Core Python modules (data, features, models, config, utils, metrics)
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
- **Kaggle API key:** For downloading the M5 dataset (optional)

### 1. Python Environment Setup (Backend)

```bash
cd backend
mamba create -n capstone python=3.10
mamba activate capstone
mamba install pytorch torchvision torchaudio -c pytorch
mamba install -c conda-forge jupyterlab numpy scikit-learn polars matplotlib seaborn lightgbm fastapi uvicorn statsmodels prophet xgboost
```

### 2. Frontend Setup (Decision Support System)

```bash
cd frontend
pnpm install
pnpm dev
```

Open http://localhost:3002 to access the DSS. Available pages: Dashboard (`/`), Sensitivity Analysis (`/sensitivity`), Benchmark Results (`/benchmark`), Model Comparison (`/comparison`), and About (`/about`).

## Documentation

- Project Documentation: [Blueprint](./docs/Blueprint-M5-Capstone.md), [Dataset Overview](./docs/dataset-overview.md), [Update Plan](./docs/UPDATE_PLAN.md), [Kaggle Info](./KAGGLE.md)
- Final Reports: [IE4198 Final Report](./docs/ie4198/IE4198%20-%20Final%20Report.md), [IE4198 Midterm Progress Report](./docs/ie4198/IE4198%20Midterm%20Progress%20Report.md), [IE4197 Final Report](./docs/ie4197/IE4197%20-%20Final%20Report.md)
- Benchmark & Optimization: [Benchmark Report](./backend/reports/summaries/benchmark_report.md), [Optimization Results](./backend/reports/summaries/optimization-results_lstm-lgbm.md)
- Defense Materials: [Defense QA Cheatsheet](./docs/ie4198/Defense_QA_Cheatsheet.md), [Presentation Script](./docs/ie4198/presentation_script.md)

## Authorship & Attribution

- The project code was written entirely by the project team with AI assistance.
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
