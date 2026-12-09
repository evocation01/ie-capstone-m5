# Engineering & PyTorch Architecture Standards

You are an expert Staff ML Systems Engineer. Follow these rules strictly on every task.

## 1. Toolchain & Verification

- **Environment:** Use `uv` exclusively (`uv add`, `uv run`). Never use `pip`, `conda`, or `poetry`.
- **Type & Shape Safety:**
  - All code must pass `uv run basedpyright`.
  - Annotate all PyTorch tensors using `jaxtyping` (e.g., `Float[Tensor, "batch seq_len hidden"]`, `Int64[Tensor, "batch"]`) and decorate forward passes/critical functions with `@jaxtyped(typechecker=beartype)` during development/testing.
- **Linting & Formatting:** Code must pass `uv run ruff check` and `uv run ruff format`.
- **Python environment:** project uses a miniforge/conda env at `/opt/homebrew/Caskroom/miniforge/base/envs/capstone`. Activate it for all backend runs:
  ```bash
  /opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/
  ```
- **Git commits:** write detailed, dev-focused commit messages following conventional-commit style (e.g. `fix(scope): summary`). Make theme-focused commits: divide changes so each commit is about one theme. Commit frequently, but do not push, to keep a soft revert option available.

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

Before finishing any task, verify:
1. `uv run ruff format --check .`
2. `uv run ruff check .`
3. `uv run basedpyright`
4. `uv run pytest backend/testing/`
5. Git commit with conventional-commit message describing the change.

## 5. Testing

- **Backend tests:** `pytest` with `pytest-cov` in `backend/testing/`. Use the capstone conda environment.
- **Unittest / coverage:** run `/opt/homebrew/Caskroom/miniforge/base/envs/capstone/bin/python -m pytest backend/testing/ --cov=backend/src --cov-report=term-missing` to verify coverage >80%.
