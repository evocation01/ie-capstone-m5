# Frontend Testing Overview

The frontend uses two layers of tests:

| Layer | Framework | Location | Needs dev server? |
|-------|-----------|----------|-------------------|
| Unit / integration | Vitest + React Testing Library | Colocated `src/**/*.test.tsx` | No (jsdom) |
| End-to-end | Playwright | `frontend/e2e/` | Yes (auto-started) |

Dedicated test-folder docs:

- `e2e/README.md` — Playwright E2E guide
- `src/components/*.test.tsx` — unit tests colocated next to each component

## One-time setup

```bash
cd frontend
pnpm install
pnpm dlx playwright install chromium
```

## Run unit tests (no server)

```bash
cd frontend
pnpm test            # single run
pnpm test:watch      # watch mode
pnpm test:coverage   # v8 coverage report -> coverage/index.html
```

## Run E2E tests (auto-starts `pnpm dev` on :3002)

```bash
cd frontend
pnpm test:e2e
pnpm test:e2e:ui     # interactive UI mode
```

## Current coverage

- Frontend `src/`: **93% statements**, 100% branches (goal: >80%).
- Unit test files: `InfoTooltip.test.tsx`, `SidebarLayout.test.tsx`, `Skeleton.test.tsx`.
- E2E: `e2e/pages.test.ts` covers all 5 pages (Dashboard, Benchmark, Sensitivity, Comparison, About).

See `docs/UPDATE_PLAN.md` → "Testing Architecture & Strategy" for tool rationale and the full test matrix.
