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
| **About / Executive Summary** | `/about` | 1. Read key outcomes<br>2. Verify team/supervisor info | Summary of savings (~$167k, 26.1%), DeepAR breakthrough, team members listed. |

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
| **P1** | Add CI pipeline (GitHub Actions): lint → typecheck → test (pytest/vitest) → e2e (playwright) → build → deploy | Automate QA; prevent broken deploys. |
| **P1** | Add `backend/requirements.txt` (pinned ML stack) | Enable full backend test suite in CI. |
| **P2** | Expand Vitest coverage: test SidebarLayout, Skeleton, utility functions (`cn`, date helpers) | Increase unit test coverage from 1 component to >50%. |
| **P2** | Expand Playwright tests: data loading, SKU dropdown interaction, slider drag, chart tooltips | Validate interactive features end-to-end. |
| **P3** | Resilience simulation tab (data poisoning / adversarial shocks) | Demonstrate robustness to noisy/corrupted inputs — differentiates portfolio. |

**Recommendation:** Prioritize **P0–P1** immediately (deployment protection + CI + requirements.txt). The project is production-ready with CI/CD pipeline and dependency manifest; automated CI/CD is the highest-leverage QA investment. **P2** (test coverage) can be done incrementally. **P3** (resilience) is a differentiator for admissions/interviews.

---

## Testing Architecture & Strategy

### Structure Evaluation (Centralized vs. Decentralized vs. Hybrid)

| Approach | Description | Pros | Cons |
|----------|-------------|------|------|
| **Centralized** | All tests in `backend/testing/` and `frontend/e2e/` | Simple layout; one place for all tests | Large repos become unwieldy; harder to find relevant tests |
| **Decentralized** | Tests colocated next to source (`src/components/*.test.tsx`, `backend/src/**/test_*.py`) | Easy to find/modify tests for a given file; modern JS convention | Cluttered source dirs; Python convention varies |
| **Hybrid (Recommended)** | Frontend: colocated `*.test.tsx` (Vitest). Backend: centralized `testing/` (pytest). E2E: `e2e/` (Playwright) | Best of both worlds — JS uses colocation (industry standard), Python keeps a single test dir (pytest best practice), E2E separate | — |

**Decision:** Hybrid model. The frontend follows the modern JavaScript convention of colocating unit tests with components (`src/components/InfoTooltip.test.tsx`, `SidebarLayout.test.tsx`, `Skeleton.test.tsx`). The backend keeps its centralized `testing/` folder because pytest's auto-discovery and `sys.path` insertion make a single directory cleaner for a Python monorepo. Playwright E2E tests live in `e2e/` as a separate top-level concern.

### Tool Selection

| Layer | Framework | Rationale |
|-------|-----------|-----------|
| **Frontend Unit/Integration** | **Vitest** | Native ESM, fast, React Testing Library, v8 coverage, jsdom. Industry standard for Vite/Next.js. |
| **Frontend E2E** | **Playwright** | Cross-browser, auto-provisions dev server, trace viewer. Industry standard for E2E. |
| **Backend Unit/Integration** | **pytest** + pytest-cov | Python standard, fixtures, parametrization, coverage. |

### Execution Environment

- **Frontend unit tests:** Run headless (jsdom). No dev server needed: `cd frontend && pnpm test`.
- **Frontend E2E tests:** Playwright auto-provisions `pnpm dev` on port 3002 via `webServer` in `playwright.config.ts`. No manual server start required.
- **Backend tests:** Require `pandas`, `polars`, `lightgbm`, `statsmodels`, `prophet`, `xgboost`, `torch`, `pytest`, `pytest-cov`. Use the capstone conda environment or install via `backend/requirements.txt` for CI:
  ```bash
  # Local (conda)
  /opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/
  # CI (pip via requirements.txt)
  pip install -r backend/requirements.txt && python -m pytest backend/testing/
  ```

### Coverage Status

| Layer | Coverage | Threshold | Status |
|-------|----------|-----------|--------|
| Backend (`backend/src/`) | 94% | 80% | ✅ |
| Frontend (`frontend/src/`) | 93% | 80% | ✅ |

Backend uncovered lines: `paths.py:25` (warning print), `evaluation.py` edge cases (NaN/inf handling), `classical.py` fallback branches, `ml_baselines.py` Prophet fallback.

Frontend uncovered: `InfoTooltip.tsx:17` (hover handler).

### Test Commands

```bash
# Backend
/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/

# Backend with coverage
/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/ \
  --cov=backend/src --cov-report=term-missing

# Frontend unit tests
cd frontend && pnpm test

# Frontend with coverage
cd frontend && pnpm test:coverage

# Frontend E2E (auto-provisions dev server)
cd frontend && pnpm test:e2e
```

