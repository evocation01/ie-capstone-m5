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

## #A. Quick Technical & Repo Upgrades 💻

- [x] Clean Up the README (1–2 hours): Remove "Midterm Status / Phase III Upcoming" labels since you have graduated. Replace heavy emojis with a clean academic structure: Problem Statement → System Architecture Diagram → Benchmark Results Table → Key Findings.

- [x] Upgrade the Metric & Math Rigor (1 weekend): Add Quantile Loss (Pinball Loss) or WRMSSE (the official M5 metric) alongside RMSE, and explicitly show how your predicted error variance feeds into the $(R, Q)$ safety stock formula.

- [ ] Add a "Resilience / Anomaly" Angle (Optional, 1 weekend): Add a lightweight simulation tab or notebook testing adversarial shocks / data poisoning (e.g., what happens to inventory costs if a cyberattack corrupts 5% of SKU demand telemetry?).

- [ ] Deploy a Static Demo on Vercel (2 hours): Host the Next.js frontend with pre-computed JSON results from your 3 California stores so an admissions professor can click one link in your CV and test the "What-If" dashboard in 10 seconds.
