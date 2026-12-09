# Contributing to COX22

Thanks for your interest in COX22. The project is in early alpha; interfaces may change.

## Development setup

1. Install Python 3.11 and uv.
2. Run `uv sync --all-groups`.
3. Run `uv run ruff check .`, `uv run ruff format --check .`, and `uv run pytest`.

## Engineering rules

- Keep runtime integrations behind backend interfaces.
- Do not claim performance improvements without reproducible benchmark results.
- Keep GPU-specific code out of the Mac-compatible control plane.
- Add tests for behavior changes.
- Never commit secrets, API keys, customer prompts, model weights, or private datasets.
