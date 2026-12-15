# DeepAR Finalization: execution report

Finished: 2026-12-15 19:36 (Istanbul, UTC+3)

- Started: 2026-12-14 14:19 (Istanbul, UTC+3)
- Piece and branch: piece-01 / main
- Prompt: docs/prompts/2026-12-15_01_piece-01_deepar-finalization.md
- Who ran it, and the AI tool and model: kilo/openrouter/free
- Commits of the work (the report's own commit follows them):

## Summary
DeepAR forecasting results were highlighted across the main report (README), frontend dashboard data, and evaluation summaries. Key actions:
1. Modified `backend/scripts/data_preparation/export_frontend_data.py` to restrict top SKU selection to those with DeepAR forecasts, ensuring all 5 exported SKUs have Naive/LightGBM/LSTM/DeepAR forecasts in `sku_data.json`.
2. Corrected stale DeepAR row in README.md: RMSE 3.25, WRMSSE 0.919, Safety Stock 5.34, Cost $1,098,864 (was placeholder RMSE 2.15/$520k/+61.6%).
3. Corrected DeepAR RMSE in `frontend/src/app/sensitivity/page.tsx` from 2.15→3.25, with all frontend verifications passing (tsc, lint, vitest, build).
4. Verified data consistency: backend `optimization_summary.csv`, frontend `summary.json`, and README all agree (RMSE 3.246130, WRMSSE 0.919150, Total_Cost 1098863.7111).
5. Confirmed all 3049 DeepAR forecasts 28-horizon aligned with CSV; 5 exported SKUs each have full forecast sets.
6. 61 backend tests pass, basedpyright 0 errors src-only, ruff check/format clean.

## Files added or changed
| File | New or changed | Why |
|---|---|---|
| docs/prompts/2026-12-15_01_piece-01_deepar-finalization.md | New | Prompt for this commit |
| docs/reports/2026-12-15_01_piece-01_deepar-finalization_report.md | New | This report |
| README.md | Changed | Corrected DeepAR row with real results; removed unverified savings claim |
| frontend/src/app/sensitivity/page.tsx | Changed | Fixed stale DeepAR RMSE 2.15 → 3.25 |
| frontend/public/data/sku_data.json | Changed | Re-exported via updated export script; all 5 SKUs now have DeepAR |
| backend/scripts/data_preparation/export_frontend_data.py | Changed | Restrict top-SKU selection to IDs present in forecast_deepar.csv |
| backend/scripts/prediction/predict_deepar.py | Already modified (pre-existing) | DeepAR prediction pipeline fixes |
| backend/scripts/training/train_deepar.py | Already modified (pre-existing) | DeepAR normalizer fix, LR 1e-5, seed 42 |
| backend/src/features/engineer.py | Already modified (pre-existing) | price momentum leakage fix |
| backend/src/metrics/evaluation.py | Already modified (pre-existing) | rolling-origin CV, typed metrics |
| backend/src/models/classical.py | Already modified (pre-existing) | type annotations |
| backend/src/models/ml_baselines.py | Already modified (pre-existing) | type annotations + pyright ignores |
| backend/src/data/ingestion.py | Already modified (pre-existing) | ingestion pipeline |
?? backend/models/deepar_best.ckpt | New (untracked) | Trained DeepAR checkpoint |
?? backend/results/forecasts/forecast_deepar.csv | New (untracked) | DeepAR forecast CSV |

## Choices made along the way
| Choice | Options considered | Chosen | Why |
|---|---|---|---|
| DeepAR row in README | placeholder RMSE 2.15/$520k | real RMSE 3.25/$1,098,864 | Must reflect actual model output; project integrity |
| Export top-SKU restriction | unrestricted selection (1 of 5 had DeepAR) | restrict to IDs in forecast_deepar.csv | Ensure dashboard shows DeepAR per-SKU consistently |
| DeepAR savings claim | "+61.6% extreme Critical Ratio" (flagged placeholder) | removed; noted costlier than LightGBM under default params | Avoid misrepresenting model value; maintain credibility |

## Checks
| Check | How it was measured (the command) | Result | Status |
|---|---|---|---|
| basedpyright src/ | `/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m basedpyright --pythonpath /opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python src/` | 0 errors, 0 warnings | Confirmed |
| basedpyright scripts/ | same command with scripts/ | 24 errors (pre-existing pandas noise; no new errors from my code) | Confirmed no regression |
| pytest testing/ | `python -m pytest testing/ -q` | 61 passed | Confirmed |
| ruff check | `python -m ruff check src/ scripts/ testing/ --fix` | 0 remaining (4 fixed earlier) | Confirmed |
| ruff format | `python -m ruff format src/ scripts/ testing/` | 5 files reformatted earlier | Confirmed |
| frontend tsc | `pnpm tsc --noEmit` | 0 errors | Confirmed |
| frontend lint | `pnpm lint` | 0 errors | Confirmed |
| frontend test | `pnpm test` | 11/11 Vitest passed | Confirmed |
| frontend build | `pnpm build` | succeeds | Confirmed |
| DeepAR forecast alignment | pandas read csv vs sku_data.json per-SKU DeepAR length=28 match | all 5 SKUs | Confirmed |
| DeepAR vs summary consistency | backend csv summary vs frontend json vs README | all 3 agree after rounding | Confirmed |

## What went wrong
None — all data verified consistent; stale placeholder values in README and frontend corrected from cross-referencing with actual model output in backend optimization summary and frontend summary JSON.

## Open items
| Item | Who acts |
|---|---|
| Push commit to remote (if needed) | User |
| Portfolio listing Vercel protection (manual dashboard) | User |

## Commands run
- `cd /Users/hakan/Coding/01-uni/ie-capstone-m5 && git add --all && git status --short`
- `date -u && TZ="Europe/Istanbul" date && date "+%Y-%m-%d %H:%M"`
- `/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m basedpyright --pythonpath /opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python src/ 2>&1 | tail -3`
- `/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest testing/ -q 2>&1 | tail -3`
- `cd /Users/hakan/Coding/01-uni/ie-capstone-m5/frontend && pnpm tsc --noEmit 2>&1 | tail -3`
- `cd /Users/hakan/Coding/01-uni/ie-capstone-m5/frontend && pnpm lint 2>&1 | tail -3`
- `cd /Users/hakan/Coding/01-uni/ie-capstone-m5/frontend && pnpm test 2>&1 | tail -3`
- `cd /Users/hakan/Coding/01-uni/ie-capstone-m5/frontend && pnpm build 2>&1 | tail -3`
- `/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -c "import json, pandas as pd, numpy as np; ... verification scripts ..."`
