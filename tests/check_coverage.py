"""Stdlib trace-based statement coverage gate for scripts/."""

from __future__ import annotations

import dis
import os
import sys
import trace
import types
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
TESTS_DIR = PROJECT_ROOT / "tests"
TARGET_FILES = (
    "van_westendorp.py",
    "synthesize_panel.py",
    "validate_skill_and_report.py",
)
MIN_COVERAGE_PCT = 80.0


def _collect_executable_lines(file_path: Path) -> set[int]:
    """Return executable bytecode line numbers for a Python source file."""
    source = file_path.read_text(encoding="utf-8")
    code = compile(source, str(file_path), "exec")
    lines: set[int] = set()

    def _walk_code(code_obj: types.CodeType) -> None:
        for _, lineno in dis.findlinestarts(code_obj):
            if lineno is not None and lineno > 0:
                lines.add(lineno)
        for const in code_obj.co_consts:
            if isinstance(const, types.CodeType):
                _walk_code(const)

    _walk_code(code)
    return lines


def _normalize_path(path: str | Path) -> str:
    return os.path.normcase(os.path.abspath(str(path)))


def main() -> int:
    """Run pytest under trace.Trace and enforce >= 80.0% statement coverage."""
    if str(PROJECT_ROOT) not in sys.path:
        sys.path.insert(0, str(PROJECT_ROOT))

    # Remove previously imported scripts modules so module top-level lines are traced.
    for mod_name in list(sys.modules):
        if mod_name == "scripts" or mod_name.startswith("scripts."):
            del sys.modules[mod_name]

    tracer = trace.Trace(count=1, trace=0)
    exit_code = tracer.runfunc(pytest.main, [str(TESTS_DIR), "-q"])
    if exit_code != 0:
        print(f"pytest failed with exit code {exit_code}.", file=sys.stderr)
        return int(exit_code)

    results = tracer.results()
    executed_by_file: dict[str, set[int]] = {}
    for (filename, lineno), count in results.counts.items():
        if count > 0:
            norm = _normalize_path(filename)
            executed_by_file.setdefault(norm, set()).add(lineno)

    total_exec = 0
    total_hit = 0
    failed = False

    print("\nCoverage Summary (stdlib trace):")
    print(f"{'File':<38} {'Stmts':>7} {'Hit':>7} {'Cover':>8}")
    print("-" * 64)

    for rel_name in TARGET_FILES:
        file_path = SCRIPTS_DIR / rel_name
        exec_lines = _collect_executable_lines(file_path)
        hit_lines = exec_lines & executed_by_file.get(_normalize_path(file_path), set())

        stmt_count = len(exec_lines)
        hit_count = len(hit_lines)
        pct = (hit_count / stmt_count * 100.0) if stmt_count > 0 else 100.0

        total_exec += stmt_count
        total_hit += hit_count
        if pct < MIN_COVERAGE_PCT:
            failed = True

        print(f"{'scripts/' + rel_name:<38} {stmt_count:>7} {hit_count:>7} {pct:>7.2f}%")

    total_pct = (total_hit / total_exec * 100.0) if total_exec > 0 else 100.0
    if total_pct < MIN_COVERAGE_PCT:
        failed = True

    print("-" * 64)
    print(f"{'TOTAL':<38} {total_exec:>7} {total_hit:>7} {total_pct:>7.2f}%")

    if failed:
        print(
            f"\nCoverage check FAILED: minimum required is {MIN_COVERAGE_PCT:.1f}%.",
            file=sys.stderr,
        )
        return 1

    print(f"\nCoverage check PASSED (>= {MIN_COVERAGE_PCT:.1f}%).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
