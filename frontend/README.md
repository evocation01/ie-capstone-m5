# Frontend: Next.js Decision Support System

This is a [Next.js 16](https://nextjs.org) App Router application built with React, Recharts, Tailwind CSS, and lucide-react. It consumes the pre-generated forecast data from `frontend/public/data/` (SKU forecasts, benchmark summary, SHAP feature importance) and provides interactive analysis:

- **Dashboard** (`/`): Forecast curves (Actual vs. LightGBM, LSTM, DeepAR, Naive), SKU selector, inventory simulator with service level / holding cost / stockout cost sliders, and a model performance comparison table.
- **Sensitivity Analysis** (`/sensitivity`): Cost trade-off curves showing how model total cost changes with target service level.
- **Benchmark Results** (`/benchmark`): Leaderboard with RMSE, total cost, and tier classification.
- **Model Comparison** (`/comparison`): Methodology comparison across the Classical, Machine Learning, and Deep Learning tiers.
- **About** (`/about`): Executive summary with project outcomes.

## Getting Started

First, run the development server:

```bash
pnpm install
pnpm dev
```

Open http://localhost:3002 with your browser to see the result.

## Available Scripts

- `pnpm dev` — Start the development server (port 3002 by default via `next dev -p 3002`).
- `pnpm build` — Create a production build.
- `pnpm start` — Start the production server.
- `pnpm lint` — Run ESLint.

## Project Structure

```
frontend/
├── public/
│   └── data/          # Exported data consumed by the app (summary.json, sku_data.json, shap_importance.json, feature_importance.json)
└── src/
    ├── app/           # Next.js App Router pages
    └── components/    # Sidebar layout, tooltips, skeletons
```

## Deploy on Vercel

The easiest way to deploy this project is to use the [Vercel Platform](https://vercel.com/new) from the creators of Next.js. Alternatively, use the Vercel CLI:

```bash
pnpm dlx vercel --yes
```

When importing the repo on Vercel, set the **Root Directory** to `frontend`. A `vercel.json` in `frontend/` configures the build.

## Learn More

- [Next.js Documentation](https://nextjs.org/docs)
- [Learn Next.js](https://nextjs.org/learn)
- [Recharts Documentation](https://recharts.org)
- [Tailwind CSS](https://tailwindcss.com)
