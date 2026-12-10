# Backend Engineering Standards (Python, PyTorch, ML tooling)

These rules apply to all backend work in `backend/`. Loaded by the AI workflow at the start of each session.

## 1. Toolchain & Verification

- **Environment:** The project uses a miniforge/conda environment at `/opt/homebrew/Caskroom/miniforge/base/envs/capstone`. Activate it for all backend runs:
  ```bash
  /opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/
  ```
- **Package management:** Use `conda` or `pip` within the conda environment. Do not use `uv`. `ruff` v0.17.6 and `basedpyright` v1.40.x are installed directly into the conda environment.
- **Linting & Formatting:** `ruff` v0.17.6 and `basedpyright` v1.40.x are installed via conda-forge in the capstone environment. Run `ruff check backend/src backend/scripts backend/testing` and `ruff format --check backend/src backend/scripts backend/testing` for lint/format checks.
- **Type checking:** `basedpyright` v1.40.x is available in the conda environment. Run `basedpyright src/ scripts/ testing/` from the `backend/` directory. See `backend/pyproject.toml` for configured diagnostics (all `report*` set to `true`, all warnings enabled).
- **Git commits:** Write detailed, dev-focused commit messages following conventional-commit style (e.g. `fix(scope): summary`). Make theme-focused commits: divide changes so each commit is about one theme. Commit frequently, but do not push, to keep a soft revert option available.

## 2. PyTorch & ML Best Practices

- **Safe Checkpointing:** Never use `torch.save()` / `torch.load()` without `weights_only=True`. Prefer `safetensors.torch.save_file` and `load_file` for model weights to prevent arbitrary code execution via pickle.
- **Device Agnosticism:** Never hardcode `.cuda()` or `"cuda:0"`. Pass `device: torch.device` explicitly or resolve dynamically (`cuda` -> `mps` -> `cpu`), and create tensors directly on target devices (`torch.zeros(..., device=device)`).
- **Performance & Memory:**
  - Wrap validation and inference loops in `with torch.inference_mode():` (not just `torch.no_grad()`).
  - Use `optimizer.zero_grad(set_to_none=True)` instead of `optimizer.zero_grad()`.
  - Detach tensors (`.detach().cpu().item()`) before logging metrics to prevent computation graph memory leaks.
- **Reproducibility:** Seed `random`, `numpy`, and `torch` explicitly via a central `seed_everything(seed: int)` utility, and store hyperparameters in a validated Pydantic `BaseModel`.

## 3. Security & Full-Stack Hygiene

- **Secrets:** Load API keys, W&B tokens, and DB URLs via `pydantic-settings` from `.env`. Never hardcode credentials.
- **Frontend/API Contract (if Next.js/TS is present):** Use `pnpm` on the frontend. Define API schemas with Pydantic v2 (FastAPI) and auto-generate TypeScript types via OpenAPI—never manually duplicate interfaces.

## 4. Definition of Done

Before finishing any backend task, verify:
1. `/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/ -q` — all tests pass
2. `/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/ --cov=backend/src --cov-report=term-missing` — coverage >80%
3. `basedpyright src/ scripts/ testing/` — 0 errors, 0 warnings
4. `ruff check backend/src backend/scripts backend/testing` — all checks pass
5. `ruff format --check backend/src backend/scripts backend/testing` — no formatting issues
6. Git commit with conventional-commit message describing the change.

## 5. Testing

- **Backend tests:** `pytest` with `pytest-cov` in `backend/testing/`. Use the capstone conda environment.
- **Run commands:**
  - Quick: `/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/`
  - With coverage: `/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/ --cov=backend/src --cov-report=term-missing`
- **Coverage target:** >80% for backend source (`backend/src/`).

## 6. Code Style & Patterns

- **Imports:** Group standard library, third-party, and local imports. Use absolute imports from `backend.src` root.
- **Paths:** Use `src.config.paths` for all data/model/results directory references. Do not hardcode paths.
- **Logging:** Use `src.utils.logger.get_logger(__name__)` for structured logging.
- **Error handling:** Catch specific exceptions; avoid bare `except:` clauses. Log errors with context before falling back.
- **Dead code:** Remove unreachable code (e.g., duplicate `return` statements).
