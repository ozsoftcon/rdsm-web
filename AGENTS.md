# AGENTS.md

## Development

- Install dependencies: `uv sync`
- Run the FastAPI server: `uv run fastapi run main.py`
- Stop the server with `Ctrl‑C`.

## Project basics

- Source lives in the `site/` Python package.
- The stack is FastAPI, Jinja2 templates, and Bootstrap CSS.
- No CI pipeline; run linting and type‑checking manually if tools are present.

## Gotchas

- Keep lock‑file (`uv.lock`) and `pyproject.toml` in sync; use `uv lock` to update.
- Do not commit the `.venv` virtual‑env directory.
- Preserve the `.gitignore` entries for generated artifacts.
