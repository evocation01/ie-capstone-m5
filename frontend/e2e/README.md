# Frontend E2E Testing (Playwright)

End-to-end tests for the IE Capstone Decision Support System. Tests run against the Next.js dev server at `http://localhost:3002`.

## Configuration

Playwright config is at `frontend/playwright.config.ts`:

```typescript
webServer: {
  command: 'pnpm dev',           // auto-starts Next.js dev server
  url: 'http://localhost:3002', // base URL for all tests
  reuseExistingServer: true,    // reuse server across test files
  timeout: 120000,              // 2 min timeout for dev server start
},
```

## Test Files

| File | Page | Key Checks |
|------|------|------------|
| `e2e/pages.test.ts` | Dashboard | title, nav links (Dashboard, Sensitivity, Benchmark, Comparison, Executive Summary), main heading |
| | Benchmark | heading, table data, RMSE leaderboard |
| | Sensitivity | heading, Cost Parameters, Cost Trade-off Curve |
| | Comparison | heading, Tier 1 Classical / Tier 2 ML / Tier 3 Deep Learning |
| | About | heading "Executive Summary", 19.5% Cost Reduction text |

## Running Tests

```bash
cd frontend
pnpm test:e2e          # run all 5 tests
pnpm test:e2e:ui       # run with Playwright UI mode
```

## Debugging

```bash
# Open Playwright Inspector interactively
npx playwright test --ui

# Open trace viewer for the last test
npx playwright test --trace on

# Run a single file
npx playwright test e2e/pages.test.ts --workers=1
```

## Common Issues

- **Dev server not starting:** Ensure port 3002 is free. Kill any process on port 3002 first.
- **Element not found:** Run `pnpm test:e2e` with `--debug` flag to see the browser.
- **Console errors:** Open DevTools in the test browser; errors appear in the instrumented console.