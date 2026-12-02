# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

A learning repo for Data Engineering: each "drill" is a small, self-contained proof-of-concept exercising one idea (ingestion, transformation, orchestration, storage, data quality). Per the README, drills are intended to live in their own folders and be runnable/reviewable independently. The repo is currently a bare scaffold (only `src/drills/__init__.py` with a `main` entry point), so there is little architecture yet.

## Tooling

Managed with [uv](https://docs.astral.sh/uv/); Python 3.15 is pinned in `.python-version` (`requires-python >= 3.15`). Build backend is `uv_build`, package lives under `src/drills/`. Dev tools declared as regular dependencies: `pytest`, `ruff`, `mypy`.

## Commands

- Install/sync env: `uv sync`
- Run the CLI entry point (`drills = "drills:main"`): `uv run drills`
- Tests: `uv run pytest`; single test: `uv run pytest path/to/test_file.py::test_name`
- Lint/format: `uv run ruff check .` / `uv run ruff format .`
- Type check: `uv run mypy src`

## Notes

- The README mentions pre-commit hooks (`.pre-commit-config.yaml`) and `.vscode/` settings, but neither exists in the repo yet.
- Commit `uv.lock` alongside dependency changes (`uv add <pkg>`) rather than editing `pyproject.toml` by hand.
