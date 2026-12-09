# Frontend engineering standards (Next.js, TypeScript, tests)

These rules apply to all frontend work in `frontend/`. Loaded by the AI workflow at the start of each session.

## 1. Package manager and toolchain

- **Package manager:** use `pnpm` over `npm` (or `yarn`). Always check `frontend/package.json` for dependency versions before adding new packages.
- **Next.js config:** always check `frontend/next.config.ts` for current configuration before starting new work.
- **Port:** the dev server runs on port `3002` (`next dev -p 3002`). Do not hardcode other ports.
- **Framework:** Next.js 16 (App Router), React 19, Tailwind CSS v4, Recharts, lucide-react, clsx/tailwind-merge.

## 2. Component and code conventions

- Follow existing patterns in `frontend/src/app/` and `frontend/src/components/`.
- Place shared utilities in `frontend/src/lib/` (e.g. `cn()`). Do not duplicate utilities across components.
- Use TypeScript strict mode. All props must be typed interfaces/types.
- Use `'use client'` only where client-side interactivity is needed; prefer server components otherwise.
- Use `@/components/` and `@/lib/` path aliases (configured in `tsconfig.json`).
- Keep components small and single-responsibility. Extract repeated UI into shared components.
- Do not add comments to code unless asked (per Kilo code style).
- Follow existing Tailwind class ordering and naming conventions.

## 3. Verification before finishing

Before declaring any frontend task complete, run all of the following:

1. `pnpm tsc --noEmit` — must pass with zero TypeScript errors
2. `pnpm lint` — must pass with zero ESLint errors
3. `pnpm test` — Vitest unit tests must pass
4. `pnpm build` — Next.js production build must succeed

Report the exact commands and results.

## 4. Testing

- **Unit tests:** Vitest + React Testing Library, colocated as `*.test.tsx` next to components (e.g. `InfoTooltip.test.tsx`).
- **E2E tests:** Playwright in `frontend/e2e/` (`pages.test.ts` covers all 5 pages).
- **Coverage target:** >80% for both backend and frontend.
- Run `pnpm test:coverage` when coverage matters.

## 5. Git commits

- Write detailed, dev-focused commit messages following conventional-commit style (e.g. `fix(scope): summary`).
- Make theme-focused commits: divide changes so each commit is about one theme.
- Commit frequently, but do not push, to keep a soft revert option available.
