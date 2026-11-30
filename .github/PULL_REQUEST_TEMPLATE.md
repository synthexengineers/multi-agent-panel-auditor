## Summary

Describe what this pull request changes and why.

## Type of Change

- [ ] Bug fix (non-breaking change fixing an issue)
- [ ] New feature (non-breaking change adding capability)
- [ ] Breaking change (fix or feature changing existing contracts or CLI flags)
- [ ] Documentation or example update
- [ ] CI or governance maintenance

## Verification Checklist

- [ ] Followed strict TDD (failing test written before implementation)
- [ ] Ran `pytest --cov=scripts --cov-report=term-missing --cov-fail-under=80`
- [ ] Ran `python tests/check_coverage.py`
- [ ] Ran `python scripts/validate_skill_and_report.py --skill .`
- [ ] Ran `python scripts/validate_skill_and_report.py --report examples/sample-audit-report.md`
- [ ] Confirmed zero external runtime dependencies in `scripts/` (Python 3.10+ stdlib only)
- [ ] Confirmed explicit `encoding="utf-8"` on all file I/O
- [ ] Confirmed pure ASCII punctuation across all modified files
- [ ] Updated `CHANGELOG.md` and bilingual documentation (`README.md` / `README.es.md`) if applicable

## Related Issues

Closes #
