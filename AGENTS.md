# AGENTS.md - mstutils Project Instructions

## Project Overview

`mstutils` is a lightweight personal Python utility package designed primarily for Google Colab workflows (PyTorch GPU memory management, batch PIL image helpers, Matplotlib grid plotting, and terminal/plot styling).

## Architecture & Directory Layout

- `src/mstutils/__init__.py`: Public API entry point. All public classes and functions must be re-exported here and listed in `__all__`.
- `src/mstutils/performance.py`: CUDA inspection and GPU/CPU memory cleanup utilities (`Performance`, `CudaInfo`).
- `src/mstutils/image.py`: Image loading, saving, and grid plotting utilities (`ImageHelpers`, `ImagePlotter`).
- `src/mstutils/coloring.py`: Console and Matplotlib styling utilities (`cc`, `setup_plt`).
- `pyproject.toml`: Package metadata, dependency bounds, and `uv_build` configuration.
- `README.md`: PyPI and GitHub documentation.

## Coding Standards

1. **Language:** All code identifiers, variable names, docstrings, `#` comments, and error messages must be written in clear, concise **English**.
2. **Python Compatibility:** Target Python `>=3.10` (`from __future__ import annotations` for modern type hints). Avoid Python 3.14+ exclusive syntax so the package runs smoothly across Google Colab runtimes (Python 3.11–3.13).
3. **Lazy Imports (Critical):** Keep heavy or environment-specific imports (`torch`, `matplotlib`, `requests`, `google.colab`, etc.) **inside the methods/functions** that use them, not at module top-level. Top-level imports are restricted to standard library modules and `if TYPE_CHECKING:` blocks.
4. **Type Annotations:** Include full type hints for all function parameters and return types.
5. **Dependencies:** Do not add heavy packages already pre-installed in Google Colab (`torch`, `matplotlib`, `numpy`) to `pyproject.toml` `dependencies`. Keep core dependencies minimal (`pillow>=10.0.0`, `requests>=2.31.0`).
6. **Maintenance & Audit Rule:** Whenever asked to review, audit, or update the codebase, automatically add missing English docstrings, fill in missing parameter/return type annotations, and verify type safety (ensuring `TYPE_CHECKING` guards prevent runtime `NameError` on lazy-imported modules).

## Documentation (`README.md`) Rules

- Whenever updating `README.md`, inspect all files in `src/mstutils/` first so documentation accurately reflects current signatures, default arguments, and return types.
- Keep examples short, copy-pasteable, and tailored for Google Colab (`import mstutils as msu` or `from mstutils import ...`).
- Preserve the warning note stating that `mstutils` is a personal Colab utility library where breaking changes may occur.

## Release & Git Workflow Rules

- **Never** run `uv publish`, `git commit`, or `git push` automatically unless explicitly instructed in the prompt. Version bumps and publishing are controlled manually by the maintainer.
- Never hardcode or log `UV_PUBLISH_TOKEN` or any API keys in files.
