# IE Capstone Project: Deep Learning for Supply Chain Forecasting

## Project Overview

This repository contains the code, data, and documentation for the **Industrial Engineering Capstone Project (IE 4197/4198)**: **"A Comparative Analysis of Classical and Deep Learning Forecasting for Supply Chain Inventory Optimization."** The project was officially accepted as a **one-year Capstone project** at Marmara University (Department of Industrial Engineering, 2025–2026) and has been developed into a long-term portfolio project demonstrating production-grade MLOps, financial optimization, and a deployed Decision Support System.

The project evaluates classical, machine learning, and deep learning forecasting methods on the Kaggle M5 Forecasting Accuracy dataset (Walmart retail data) and quantifies their financial impact through a probabilistic (Q, r) inventory optimization simulation. A Next.js Decision Support System (DSS) operationalizes the results and is deployed on Vercel.

**Status: ✅ PRODUCTION DEPLOYED** — Dashboard live on Vercel (production deployment visible in Vercel dashboard), final report submitted and accepted, defense completed.

### Key Objectives

1. **Forecasting:** Benchmark 10+ competing models across three tiers of complexity:
   - **Classical:** Naive, SMA, WMA, SES, Holt Linear, Holt-Winters, ETS.
   - **Machine Learning:** LightGBM, XGBoost, Prophet, ARIMA / AutoARIMA.
   - **Deep Learning:** LSTM (log-transform) and DeepAR — including the solution to the sparsity penalty.
2. **Optimization:** Drive a theoretical inventory policy (Reorder Point, Safety Stock) using the forecasts.
3. **Comparison:** Quantify the financial impact ($) of model accuracy:
   - **Champion: LightGBM** — +26.1% cost savings (~$167k vs naive).
   - **Deep Learning Breakthrough:** DeepAR handles zero-inflated demand via a Negative Binomial likelihood.
   - **Multi-store Validation:** Models tested across CA_1, CA_2, CA_3.
   - **New Metric:** WRMSSE (official M5 accuracy metric) and Safety Stock derived from forecast error variance.

## System Architecture

The project is a hybrid monorepo:

- **Backend (`backend/`)** — Python data-science pipeline: Polars ETL, feature engineering, model training (LightGBM, LSTM, DeepAR), recursive inference to prevent data leakage, benchmarking, and (Q, r) inventory cost simulation.
- **Frontend (`frontend/`)** — Next.js 16 (App Router) Decision Support System with multi-page navigation (Dashboard, Sensitivity Analysis, Benchmark Results, Model Comparison, About).
- **Docs (`docs/`)** — Final report, presentation, dataset overview, plans, and defense materials.
- **Deployment** — The frontend is configured for Vercel (see `frontend/vercel.json`).

Large data files (`backend/data/`), model weights (`*.pt`, `*.pkl`), and generated results are excluded from Git via `.gitignore`.

## Benchmark Results Table

| Model | RMSE | WRMSSE | Safety Stock | Total Logistics Cost | Savings vs. Naive |
| --- | --- | --- | --- | --- | --- |
| **Naive** | 2.86 | 1.000 | 4.71 | $640,703 | Baseline |
| **LightGBM** | 1.96 | 0.833 | 3.22 | $473,276 | **+26.1%** |
| **DeepAR** | 3.25 | 0.919 | 5.34 | $1,098,864 | -71.5% |
| **LSTM** | 3.58 | 0.981 | 5.89 | $1,475,249 | -108.5% |

*DeepAR trained with a Negative Binomial likelihood on 3,049 high-volume SKUs (CPU-feasible subset). Its higher cost under default cost parameters (holding $1/unit, stockout $10/unit) reflects an under-forecasting bias that increases stockout costs; see `optimization_summary.csv`.

Full benchmark reports: [benchmark_report.md](./backend/reports/summaries/benchmark_report.md), [optimization-results_lstm-lgbm.md](./backend/reports/summaries/optimization-results_lstm-lgbm.md).

## Key Findings

1. **LightGBM is the overall champion** — best balance of accuracy and financial impact (+26.1% cost savings, ~$167k vs naive).
2. **DeepAR solved the sparsity penalty** — its Negative Binomial likelihood handles zero-inflated demand via a zero-heavy discrete distribution, unlike standard LSTMs; however, under default cost parameters it yields higher total cost than the champion, so LightGBM remains the overall winner.
3. **Standard LSTM underperformed financially** — the sparsity penalty caused constant fractional forecasts, inflating holding costs.
4. **Recursive inference prevented data leakage**, making the operational cost simulation realistic.
5. **The DSS lets decision-makers re-optimize model choice via the Newsvendor Critical Ratio** (stockout vs holding cost).
6. **WRMSSE (Weighted Root Mean Squared Scaled Error)** — the official M5 competition metric — provides standardized comparison relative to the naive baseline. LightGBM achieves WRMSSE = 0.833.
7. **Safety Stock** is derived directly from forecast error variance: `SS = z * RMSE * √L` (z=1.645 for 95% SL, L=1 day). LightGBM requires only 3.22 units vs LSTM's 5.89.

## Validation & Robustness Strategy

To address the lack of a formal hold-out test set, the following stress tests were performed on validation set results:

1. **Simulated Cross-Validation:** Error and cost calculated for each of the four weeks in the 28-day validation period. Consistent performance across all four weeks indicates a more robust model (weekly RMSEs W1–W4 tracked in `optimization_summary.csv`).
2. **Naive Baseline Comparison:** The primary defense of model value. Financial savings of any proposed model are benchmarked against a simple "Naive Forecast" (prediction = sales from 28 days ago). A significant margin of victory demonstrates true learning.
3. **Sensitivity Analysis:** The optimization simulation is re-run with artificially worsened forecasts (e.g., adding 10–20% random noise). If the recommended model still provides significant savings over the baseline, the conclusion is robust against potential overfitting.
4. **Multi-Store Validation:** Models tested across CA_1, CA_2, CA_3 stores (RMSE range: 1.96–2.65 for LightGBM).
5. **Recursive Inference Verification:** Day-by-day prediction with dynamic lag/rolling feature recomputation prevents look-ahead bias.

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
├── docs/                     # Project documentation
├── lightning_logs/           # PyTorch Lightning training logs (optional)
└── KAGGLE.md                 # Kaggle competition information
```

**Note:** Large data files (`backend/data/`), model weights (`*.pt`, `*.pkl`), and generated results are excluded from Git via `.gitignore`.

## Getting Started

### Prerequisites

- **OS:** macOS, Linux, or Windows
- **Package Managers:** mamba (or conda) for Python (includes ruff, basedpyright, pytest), pnpm for Node.js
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

- Project Documentation: [Dataset Overview](./docs/dataset-overview.md), [Update Plan](./docs/UPDATE_PLAN.md), [Kaggle Info](./KAGGLE.md)
- Final Reports: [IE4198 Final Report](./docs/IE4198%20-%20Final%20Report.md), [IE4198 Final Presentation](./docs/IE4198%20-%20Final%20Presentation.md), [IE4198 Midterm Progress Report](./docs/archived/IE4198%20Midterm%20Progress%20Report.md), [IE4197 Final Report](./docs/archived/ie4197/IE4197%20-%20Final%20Report.md)
- Benchmark & Optimization: [Benchmark Report](./backend/reports/summaries/benchmark_report.md), [Optimization Results](./backend/reports/summaries/optimization-results_lstm-lgbm.md)
- Defense Materials: [Defense QA Cheatsheet](./docs/archived/Defense_QA_Cheatsheet.md), [Presentation Script](./docs/archived/presentation_script.md)

## Authorship & Attribution

- The project code was written entirely by the project team with AI assistance.
- Team members: Hakan İspir (AI & Software Lead), Boran Turan (Optimization & Reporting Lead), Ali Kahya (IE Analyst).
- Supervisor: Prof. Dr. Serol Bulkan, Marmara University.

## License

- Source code: [MIT](./LICENSE)
- Final report and written content: CC BY-NC-SA 4.0

## Why This Project for MSc Applications

This capstone demonstrates production-grade capabilities relevant to graduate study:

- **End-to-end MLOps pipeline** (Polars ETL, recursive inference to prevent data leakage, model training, benchmarking, inventory simulation).
- **Production frontend** (Next.js App Router, server/client architecture, responsive UI, data export for static consumption).
- **Financial impact analysis** ($167k savings, 26.1% cost reduction).
- **Explainable AI** (SHAP-based feature importance, sensitivity analysis of the Newsvendor Critical Ratio).
- **Validation framework** (hold-out evaluation, multi-store validation, recursive inference verification).
- **Professional documentation** (reports, presentations, defense Q&A materials).
- **Live deployment** on Vercel with CI/CD integration.
