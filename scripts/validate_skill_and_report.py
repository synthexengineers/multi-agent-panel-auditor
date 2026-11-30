"""Validator for multi-agent-panel-auditor skills and audit reports."""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any

FORBIDDEN_AI_CHARS: tuple[str, ...] = (
    "\u2014",
    "\u2013",
    "\u201c",
    "\u201d",
    "\u2018",
    "\u2019",
    "\u00ab",
    "\u00bb",
    "\u2026",
    "\u2022",
    "\u00a0",
    "\u200b",
)

KEBAB_CASE_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.MULTILINE)
TABLE_SEP_RE = re.compile(
    r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$",
    re.MULTILINE,
)
EVIDENCE_FILE_LINE_RE = re.compile(r"[A-Za-z0-9_./-]+\.[A-Za-z0-9]+:\d+")
BLOCKQUOTE_RE = re.compile(r"^\s*>\s+\S", re.MULTILINE)
PLACEHOLDER_RE = re.compile(r"\b(?:TODO|TBD)\b|\{\{[^}]*\}\}")
LOCAL_REF_RE = re.compile(
    r"(?:references|scripts|evals|examples)/[A-Za-z0-9_./-]+"
)

MANDATORY_REPORT_SECTIONS: tuple[tuple[str, tuple[str, ...]], ...] = (
    (
        "Executive summary / verdict",
        ("executive summary", "resumen ejecutivo", "verdict", "veredicto"),
    ),
    (
        "Methodological disclaimer",
        ("disclaimer", "advertencia metodol", "empirical", "empiric", "hipotesis"),
    ),
    (
        "Comparison matrix",
        ("matrix", "matriz"),
    ),
    (
        "Tier / readiness map",
        ("tier", "mapa de priorizacion", "readiness", "adecuacion"),
    ),
    (
        "Convergence / cross-cutting analysis",
        ("convergence", "convergencia", "transversal", "cross-cutting"),
    ),
    (
        "Individual role cards",
        ("role cards", "fichas individuales", "perfiles", "panelist"),
    ),
    (
        "Empirical falsification / validation plan",
        ("falsification", "falsacion", "empirical", "validacion empirica", "experiment"),
    ),
    (
        "Prioritized action plan / recommendations",
        ("action plan", "recommendations", "recomendaciones", "plan de accion"),
    ),
)


def _strip_accents_lower(text: str) -> str:
    normalized = unicodedata.normalize("NFKD", text)
    stripped = "".join(ch for ch in normalized if not unicodedata.combining(ch))
    return stripped.lower()


def _find_forbidden_chars(text: str) -> list[str]:
    found: list[str] = []
    for ch in FORBIDDEN_AI_CHARS:
        if ch in text:
            found.append(f"U+{ord(ch):04X}")
    return found


def _strip_fenced_code_blocks(text: str) -> str:
    lines = text.splitlines()
    kept: list[str] = []
    in_fence = False
    fence_marker = ""
    for line in lines:
        stripped = line.lstrip()
        if not in_fence:
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = True
                fence_marker = stripped[:3]
                continue
            kept.append(line)
        else:
            if stripped.startswith(fence_marker):
                in_fence = False
                fence_marker = ""
    return "\n".join(kept)


def _parse_frontmatter(text: str) -> tuple[dict[str, str], str, list[str]]:
    """Parse minimal YAML frontmatter delimited by '---' lines."""
    errors: list[str] = []
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, ["SKILL.md must start with YAML frontmatter delimiter '---'."]

    closing_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            closing_idx = idx
            break

    if closing_idx is None:
        return {}, text, ["SKILL.md is missing closing YAML frontmatter delimiter '---'."]

    fm_lines = lines[1:closing_idx]
    body = "\n".join(lines[closing_idx + 1 :])

    meta: dict[str, str] = {}
    i = 0
    while i < len(fm_lines):
        raw_line = fm_lines[i]
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            i += 1
            continue
        if ":" not in raw_line or raw_line.startswith(" "):
            i += 1
            continue

        key, rest = raw_line.split(":", 1)
        key = key.strip()
        val = rest.strip()

        if val in ("|", ">", "|-", ">-"):
            block_lines: list[str] = []
            i += 1
            while i < len(fm_lines) and (fm_lines[i].startswith(" ") or fm_lines[i].strip() == ""):
                block_lines.append(fm_lines[i].strip())
                i += 1
            meta[key] = " ".join(part for part in block_lines if part).strip()
            continue

        if (val.startswith('"') and val.endswith('"')) or (
            val.startswith("'") and val.endswith("'")
        ):
            val = val[1:-1]
        meta[key] = val
        i += 1

    return meta, body, errors


def validate_skill(skill_dir: str | Path) -> dict[str, Any]:
    """Validate a skill directory containing SKILL.md and referenced files."""
    root = Path(skill_dir)
    errors: list[str] = []

    if not root.exists() or not root.is_dir():
        return {
            "passed": False,
            "path": str(root),
            "errors": [f"Skill directory does not exist: {root}"],
        }

    skill_md = root / "SKILL.md"
    if not skill_md.is_file():
        return {
            "passed": False,
            "path": str(root),
            "errors": [f"Missing required SKILL.md in {root}"],
        }

    content = skill_md.read_text(encoding="utf-8")
    meta, body, fm_errors = _parse_frontmatter(content)
    errors.extend(fm_errors)

    name = meta.get("name", "").strip()
    if not name:
        errors.append("Frontmatter missing required 'name' field.")
    elif not KEBAB_CASE_RE.match(name):
        errors.append(f"Frontmatter 'name' must be kebab-case, got '{name}'.")

    description = meta.get("description", "").strip()
    if len(description) < 100:
        errors.append(
            f"Frontmatter 'description' must be >= 100 characters, got {len(description)}."
        )

    body_lines = body.splitlines()
    if len(body_lines) > 500:
        errors.append(f"SKILL.md body line count must be <= 500, got {len(body_lines)}.")

    seen_paths: set[str] = set()
    for match in LOCAL_REF_RE.finditer(content):
        rel = match.group(0).rstrip(".,;:)'\"")
        if rel in seen_paths or any(ch in rel for ch in ("*", "<", ">", "{", "}")):
            continue
        seen_paths.add(rel)
        if not (root / rel).exists():
            errors.append(f"Referenced local path does not exist: {rel}")

    forbidden = _find_forbidden_chars(content)
    if forbidden:
        errors.append(
            f"Forbidden AI typographic characters detected: {', '.join(forbidden)}."
        )

    return {
        "passed": len(errors) == 0,
        "path": str(root),
        "body_lines": len(body_lines),
        "checked_refs": sorted(seen_paths),
        "errors": errors,
    }


def validate_report(report_file: str | Path) -> dict[str, Any]:
    """Validate a Markdown panel audit report."""
    path = Path(report_file)
    errors: list[str] = []

    if not path.is_file():
        return {
            "passed": False,
            "path": str(path),
            "errors": [f"Report file does not exist: {path}"],
        }

    content = path.read_text(encoding="utf-8")
    if not content.strip():
        return {
            "passed": False,
            "path": str(path),
            "errors": ["Report file is empty."],
        }

    raw_headings = HEADING_RE.findall(content)
    normalized_headings = [_strip_accents_lower(h) for h in raw_headings]

    for section_label, keywords in MANDATORY_REPORT_SECTIONS:
        matched = any(
            any(kw in heading for kw in keywords)
            for heading in normalized_headings
        )
        if not matched:
            errors.append(f"Missing mandatory section: {section_label}.")

    if not TABLE_SEP_RE.search(content):
        errors.append("Comparison matrix requires a valid Markdown table (e.g. |---|---|).")

    has_file_line = bool(EVIDENCE_FILE_LINE_RE.search(content))
    has_blockquote = bool(BLOCKQUOTE_RE.search(content))
    if not (has_file_line or has_blockquote):
        errors.append(
            "Report must include at least 1 evidence reference (file:line or blockquote '> ...')."
        )

    uncode = _strip_fenced_code_blocks(content)
    placeholders = PLACEHOLDER_RE.findall(uncode)
    if placeholders:
        unique = sorted(set(placeholders))
        errors.append(f"Unresolved placeholders detected: {', '.join(unique)}.")

    forbidden = _find_forbidden_chars(content)
    if forbidden:
        errors.append(
            f"Forbidden AI typographic characters detected: {', '.join(forbidden)}."
        )

    return {
        "passed": len(errors) == 0,
        "path": str(path),
        "headings_found": len(raw_headings),
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for validating skills and/or audit reports."""
    parser = argparse.ArgumentParser(
        description="Validate multi-agent-panel-auditor SKILL.md and/or audit reports."
    )
    parser.add_argument("--skill", help="Path to skill directory containing SKILL.md.")
    parser.add_argument("--report", help="Path to Markdown panel audit report.")
    parser.add_argument("--json", action="store_true", help="Emit validation results as JSON.")
    args = parser.parse_args(argv)

    if not args.skill and not args.report:
        print("Error: provide at least one of --skill or --report.", file=sys.stderr)
        return 1

    output: dict[str, Any] = {"passed": True}
    if args.skill:
        skill_res = validate_skill(args.skill)
        output["skill"] = skill_res
        if not skill_res["passed"]:
            output["passed"] = False

    if args.report:
        report_res = validate_report(args.report)
        output["report"] = report_res
        if not report_res["passed"]:
            output["passed"] = False

    if args.json:
        print(json.dumps(output, indent=2))
    else:
        for key in ("skill", "report"):
            if key in output:
                res = output[key]
                status = "PASS" if res["passed"] else "FAIL"
                print(f"[{status}] {key}: {res['path']}")
                for err in res["errors"]:
                    print(f"  - {err}")

    return 0 if output["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
