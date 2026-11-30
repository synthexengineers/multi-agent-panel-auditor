# Contributing to Multi-Agent Panel Auditor

Thank you for contributing to **Multi-Agent Panel Auditor** by Synthex Engineers. This repository follows strict engineering, testing, and documentation hygiene standards.

## Development Workflow

1. **Fork and Branch:** Fork `synthexengineers/multi-agent-panel-auditor` and create a dedicated feature or fix branch from `main` (for example, `feat/archetype-g` or `fix/vw-plateau`).
2. **TDD First (Red -> Green -> Refactor):** Write a failing test under `tests/` before changing any script in `scripts/`.
3. **Commit Convention:** Follow [Conventional Commits](https://www.conventionalcommits.org/):
   - `feat:` for new capabilities or archetypes
   - `fix:` for bug fixes
   - `docs:` for documentation and examples
   - `test:` for test coverage additions
   - `chore:` for CI, packaging, or maintenance
4. **Open a Pull Request:** Fill out `.github/PULL_REQUEST_TEMPLATE.md` and ensure all CI checks pass before requesting review.

## Engineering Constraints

- **Python 3.10+ Stdlib Only:** All production modules in `scripts/` MUST rely exclusively on the Python 3.10+ standard library. Do not add third-party runtime dependencies to `pyproject.toml`.
- **Test Coverage >= 80%:** Both `pytest-cov` and the stdlib coverage gate (`tests/check_coverage.py`) enforce at least 80% coverage across `scripts/`.
- **Explicit UTF-8 File I/O:** Always pass `encoding="utf-8"` when opening or writing files with `open()` or `pathlib.Path.read_text()` / `write_text()`.
- **Pure ASCII Punctuation:** Use only standard ASCII punctuation (`-`, `"`, `'`, `...`, `:`, `,`). Em-dashes, en-dashes, curly quotes, guillemets, Unicode ellipses, typographic bullets, NBSP, and ZWSP are rejected by `validate_skill_and_report.py` and CI checks.
- **No Secrets:** Never commit credentials, tokens, API keys, or `.env` files.

## Local Verification Commands

Run the full verification suite locally before pushing to your fork:

```bash
python -m pip install pytest pytest-cov
pytest --cov=scripts --cov-report=term-missing --cov-fail-under=80
python tests/check_coverage.py
python scripts/validate_skill_and_report.py --skill .
python scripts/validate_skill_and_report.py --report examples/sample-audit-report.md
```

## Documentation Synchronization

- Keep `README.md` (English) and `README.es.md` (Spanish) aligned whenever CLI flags, archetypes, or calibration modes change.
- Update `CHANGELOG.md` under `[Unreleased]` for user-visible changes using Keep a Changelog categories (`Added`, `Changed`, `Fixed`, `Removed`).
- Do not introduce parenthetical English glosses in Spanish documentation (`README.es.md`, `AGENTS.md`).
