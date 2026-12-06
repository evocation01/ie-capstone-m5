# IE Capstone Project: Update Plan for MSc Application

## Phase 1: Repository Hygiene & Cleanup

### 1.1 Update `.gitignore`
- Add comprehensive patterns to prevent committing Python/Next.js artifacts:
  - `*.pkl`, `*.pt`, `*.h5`, `*.onnx`, `*.tflite` (model weights)
  - `backend/results/`, `backend/logs/`, `lightning_logs/` (large outputs)
  - `backend/.coverage`, `htmlcov/` (coverage)
  - `.pytest_cache/`, `*.pyc`, `__pycache__/`
  - `.next/`, `out/`, `.vercel/` (Next.js builds)
  - `node_modules/`, `pnpm-lock.yaml` (already ignored but verify)
  - `*.pdf`, `*.docx` (project-specific docs if desired)
- Run `git rm --cached -r backend/data/ backend/models/ backend/results/ backend/logs/ lightning_logs/ .pytest_cache htmlcov .next .vercel` to remove from tracking while keeping locally

### 1.2 Clean Tracked Artifacts
- Remove `.geminiignore` if no longer needed, or ensure it's correct
- Remove `firebase-debug.log` from root (debug file)
- Ensure no `.DS_Store` tracked (already gitignored)

## Phase 2: README Overhaul

### 2.1 Root `README.md`
- Rewrite with professional structure for MSc applications
- Remove placeholders (`[Your Name]`, `[Name]`)
- Update project status: "Final Report Completed May 2026"
- Add deployment badge for Vercel
- Restructure to: Overview → Key Objectives → Results → Repository Structure → Getting Started → Timeline → Team → License → Documentation
- Fix broken doc references: `./docs/Final_Report_Template.md` → actual path `./docs/ie4198/IE4198 - Final Report.md`
- Add section: "Why This Project Matters for MSc Applications" highlighting:
  - Production-grade MLOps pipeline (Polars, recursive inference)
  - Decision Support System (Next.js + React)
  - Financial impact analysis (19.5% cost savings)
  - Explainable AI (SHAP values)
  - Multi-store validation

### 2.2 `backend/README.md`
- Clean up redundant/misleading comments (e.g., "This is a bit of a misnomer")
- Clarify pipeline steps with correct command paths
- Add Python environment management notes (mamba activate capstone)

### 2.3 `frontend/README.md`
- Update boilerplate to match actual stack (Next.js 16, Tailwind CSS v4)
- Keep Vercel deployment guidance but add vercel.json config

## Phase 3: Documentation Updates

### 3.1 Create `docs/ROADMAP.md`
- High-level roadmap for MSc application:
  - Project summary
  - Key achievements (LightGBM champion, DeepAR sparsity solution, DSS dashboard)
  - Technical stack evidence
  - Financial/ESG impact metrics
  - Reproducibility evidence (pipeline scripts, validation)

### 3.2 Fix Doc References
- Ensure all relative links in READMEs point to actual files
- Update `docs/images/README.md` to reflect actual image filenames in repo
- Add summary of image assets available in `docs/images/`

### 3.3 Cleanup `docs/guidelines/`
- Rename/clarify Word template docs if needed for MSc portfolio
- Keep PDF reference documents but ensure they don't bloat git

## Phase 4: Vercel Deployment Configuration

### 4.1 Create `frontend/vercel.json`
```json
{
  "framework": "nextjs",
  "buildCommand": "next build",
  "outputDirectory": ".next",
  "installCommand": "pnpm install"
}
```
- Place in `frontend/` (set Vercel Root Directory to `frontend`)

### 4.2 Update `frontend/next.config.ts`
- Ensure `reactCompiler: true` remains (already set)
- Add environment variable references if needed for production

### 4.3 Add Deployment Badge
- Add Vercel badge to root README: `[![Vercel Deployment](https://vercel.com/badge.svg)](https://vercel.com/new/git-import?repository=evocation01/ie-capstone-m5)`

## Phase 5: Final Verification

### 5.1 Lint & TypeCheck
- Run `pnpm lint` in frontend directory
- Verify no TypeScript errors

### 5.2 Git Status Check
- Verify `.gitignore` is effective
- Confirm no large/origin-ineffective files tracked
- Ensure `git status` is clean (or only intended changes)

### 5.3 Documentation Review
- Confirm all links resolve
- Verify image assets exist at expected paths

## Success Criteria for MSc Application
- Professional, error-free documentation
- Deployable on Vercel with one command
- Clear demonstration of end-to-end MLOps pipeline
- Quantifiable business impact (19.5% cost savings)
- Reproducible research (pipeline scripts, validation framework)
- Explainable AI implementation (SHAP)