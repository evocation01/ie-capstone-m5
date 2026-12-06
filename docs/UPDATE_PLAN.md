# IE Capstone Project: Update Plan

## Status

All repository-hygiene, documentation, and deployment tasks are complete.

---

## Checklist 1: Deliverables

- [x] Update `.gitignore` with comprehensive patterns for Python/Next.js artifacts (model weights, results, logs, coverage, build outputs).
- [x] Remove tracked artifacts (data, models, results, logs, PDFs/docx) from the repository while keeping them locally.
- [x] Rewrite root `README.md` (professional structure, no placeholders, fixed links, Vercel instructions, authorship statement).
- [x] Rewrite `backend/README.md` (clean structure, correct command paths and result table).
- [x] Rewrite `frontend/README.md` (actual stack, correct dev port, Vercel guidance).
- [x] Add `frontend/vercel.json` for Vercel deployment.
- [x] Fix ESLint errors in `frontend/src/app/page.tsx`.
- [x] Update `docs/images/README.md` to reflect actual assets.

---

## Checklist 2: Testing

- [x] Run `pnpm lint` in `frontend/` (0 errors).
- [x] Run `pnpm build` in `frontend/` (build succeeds, all pages generated).
- [x] Verify all relative links in README files resolve.
- [x] Verify image assets exist at referenced paths.

---

## #B. Deployment & QA Strategy

### Vercel Production Deployment — Manual Testing Guide

The project is deployed on Vercel at the production URL (check Vercel dashboard for exact domain; current production deployment: `https://ie-capstone-m5-bte8s1xok-evocation01.vercel.app`). Deployment Protection is enabled (Vercel Auth), so access requires either:
- **CLI bypass:** `pnpm dlx vercel curl <deployment-url>`
- **Browser:** log into Vercel dashboard, open the deployment, or disable "Deployment Protection" in Project Settings → Deployment Protection for public access.

**Step-by-step manual testing checklist for production:**

| Page | URL Path | Test Actions | Expected Result |
|------|----------|--------------|-----------------|
| **Dashboard** | `/` | 1. Select a SKU from dropdown<br>2. Adjust Service Level, Holding Cost, Stockout Cost sliders<br>3. Click "Optimize (Newsvendor)" button<br>4. Switch chart type (Sales ↔ Inventory) | Forecast curves render (Actual, LightGBM, LSTM, DeepAR, Naive). Inventory simulator updates with cost breakdown. Model comparison table shows all models with RMSE, Total Cost, Savings. |
| **Sensitivity Analysis** | `/sensitivity` | 1. Select SKU<br>2. Vary Service Level slider<br>3. Observe cost trade-off curves | Cost curves (Holding, Stockout, Total) shift dynamically per model. Vertical line marks current service level. |
| **Benchmark Results** | `/benchmark` | 1. View leaderboard table<br>2. Check tier classification (Classical / ML / Deep Learning) | Table shows Model, RMSE, Total Cost, Savings %, Tier. LightGBM ranked #1. |
| **Model Comparison** | `/comparison` | 1. Scroll through methodology cards<br>2. Verify tier descriptions | Classical, ML, Deep Learning tiers described with algorithms, strengths, limitations. |
| **About / Executive Summary** | `/about` | 1. Read key outcomes<br>2. Verify team/supervisor info | Summary of savings ($125k, 19.5%), DeepAR breakthrough, team members listed. |

**Regression checks:**
- No console errors (open DevTools → Console).
- All 5 pages load without blank states.
- JSON data loads correctly (`/data/summary.json`, `/data/sku_data.json`, etc.).
- Responsive layout works on mobile viewport (resize browser).

### QA Roadmap

| Priority | Action | Rationale |
|----------|--------|-----------|
| **P0 — Pre-launch** | Disable Vercel Deployment Protection (or verify bypass works) | Allow public access for CV/portfolio links. |
| **P0** | Verify `frontend/vercel.json` Root Directory = `frontend` in Vercel dashboard | Ensure correct monorepo deployment. |
| **P1** | Run full E2E test suite locally: `cd frontend && pnpm dev` (in background) → `npx playwright test` | Catch regressions before production deploys. |
| **P1** | Add CI pipeline (GitHub Actions): lint → build → vitest → playwright → deploy on merge to `main` | Automate QA; prevent broken deploys. |
| **P2** | Expand Vitest coverage: test SidebarLayout, Skeleton, utility functions (`cn`, date helpers) | Increase unit test coverage from 1 component to >50%. |
| **P2** | Expand Playwright tests: data loading, SKU dropdown interaction, slider drag, chart tooltips | Validate interactive features end-to-end. |
| **P2** | Backend test env automation: add `requirements.txt` or `environment.yml` for CI to install pandas/statsmodels/prophet | Enable full backend test suite in CI. |
| **P3** | Resilience simulation tab (data poisoning / adversarial shocks) | Demonstrate robustness to noisy/corrupted inputs — differentiates portfolio. |

**Recommendation:** Prioritize **P0–P1** immediately (deployment protection + CI). The project is production-ready; automated CI/CD is the highest-leverage QA investment. **P2** (test coverage) can be done incrementally. **P3** (resilience) is a differentiator for admissions/interviews.

