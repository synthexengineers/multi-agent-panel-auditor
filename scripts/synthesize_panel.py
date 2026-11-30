"""Deterministic synthesizer for multi-agent panel audit outputs."""

from __future__ import annotations

import argparse
import json
import math
import statistics
import sys
from pathlib import Path
from typing import Any

VALID_VERDICTS = ("go", "conditional", "no-go")


def _validate_score(value: Any, idx: int) -> float:
    """Validate that a panelist score is a finite number in [1.0, 7.0]."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"panel[{idx}].score must be numeric, got {type(value).__name__}.")
    score = float(value)
    if not math.isfinite(score) or score < 1.0 or score > 7.0:
        raise ValueError(f"panel[{idx}].score must be in [1.0, 7.0], got {score}.")
    return score


def _assign_tier(verdict: str, score: float) -> str:
    """Assign mutually exclusive readiness tier."""
    if verdict == "no-go" or score < 3.5:
        return "tier_3_deferred"
    if verdict == "go" and score >= 5.5:
        return "tier_1_ready"
    return "tier_2_conditional"


def synthesize_panel(data: dict[str, Any]) -> dict[str, Any]:
    """Validate panelist evaluations and synthesize quantitative metrics."""
    if not isinstance(data, dict):
        raise ValueError("Input payload must be a JSON object.")

    raw_panel = data.get("panel")
    if not isinstance(raw_panel, list) or len(raw_panel) < 1:
        raise ValueError("panel must be a non-empty list with at least 1 panelist.")

    subject = str(data.get("subject") or "Audit Subject")
    mode = str(data.get("mode") or "standard")

    scores: list[float] = []
    verdict_counts: dict[str, int] = {v: 0 for v in VALID_VERDICTS}
    tiers: dict[str, list[dict[str, Any]]] = {
        "tier_1_ready": [],
        "tier_2_conditional": [],
        "tier_3_deferred": [],
    }
    tag_buckets: dict[str, dict[str, Any]] = {}
    total_dealbreakers = 0
    evidenced_dealbreakers = 0

    for idx, raw_member in enumerate(raw_panel):
        if not isinstance(raw_member, dict):
            raise ValueError(f"panel[{idx}] must be an object.")

        role = str(raw_member.get("role") or f"panelist-{idx + 1}")
        score = _validate_score(raw_member.get("score"), idx)

        verdict_raw = raw_member.get("verdict")
        if not isinstance(verdict_raw, str) or verdict_raw not in VALID_VERDICTS:
            raise ValueError(
                f"panel[{idx}].verdict must be one of {VALID_VERDICTS}, got {verdict_raw!r}."
            )

        dealbreakers = raw_member.get("dealbreakers", [])
        if not isinstance(dealbreakers, list):
            raise ValueError(f"panel[{idx}].dealbreakers must be a list.")

        scores.append(score)
        verdict_counts[verdict_raw] += 1

        tier_key = _assign_tier(verdict_raw, score)
        tiers[tier_key].append(
            {
                "role": role,
                "archetype_group": str(raw_member.get("archetype_group", "")),
                "current_stack": str(raw_member.get("current_stack", "")),
                "score": round(score, 2),
                "verdict": verdict_raw,
                "top_value": str(raw_member.get("top_value", "")),
                "price_signal": str(raw_member.get("price_signal", "")),
            }
        )

        for db_idx, db in enumerate(dealbreakers):
            if not isinstance(db, dict):
                raise ValueError(f"panel[{idx}].dealbreakers[{db_idx}] must be an object.")
            raw_tag = str(db.get("tag", "")).strip().lower()
            if not raw_tag:
                raise ValueError(f"panel[{idx}].dealbreakers[{db_idx}].tag must be non-empty.")

            summary = str(db.get("summary", "")).strip()
            evidence = str(db.get("evidence", "")).strip()

            total_dealbreakers += 1
            if evidence:
                evidenced_dealbreakers += 1

            bucket = tag_buckets.setdefault(
                raw_tag,
                {
                    "tag": raw_tag,
                    "count": 0,
                    "summaries": [],
                    "evidence": [],
                    "roles": [],
                },
            )
            bucket["count"] += 1
            if summary:
                bucket["summaries"].append(summary)
            if evidence and evidence not in bucket["evidence"]:
                bucket["evidence"].append(evidence)
            if role not in bucket["roles"]:
                bucket["roles"].append(role)

    panel_size = len(scores)
    mean_val = statistics.mean(scores)
    median_val = statistics.median(scores)
    stdev_val = statistics.stdev(scores) if panel_size >= 2 else 0.0
    min_val = min(scores)
    max_val = max(scores)

    polarized = bool(stdev_val >= 1.75 or (min_val <= 2.0 and max_val >= 6.0))

    verdict_percentages = {
        k: round((v / panel_size) * 100.0, 2) for k, v in verdict_counts.items()
    }

    convergence: list[dict[str, Any]] = []
    for bucket in tag_buckets.values():
        count = bucket["count"]
        high_conv = bool(count >= 3 or (count / panel_size) >= 0.30)
        convergence.append(
            {
                "tag": bucket["tag"],
                "count": count,
                "pct_of_panel": round((count / panel_size) * 100.0, 2),
                "high_convergence": high_conv,
                "summaries": bucket["summaries"],
                "evidence": bucket["evidence"],
                "roles": bucket["roles"],
            }
        )
    convergence.sort(key=lambda item: (-item["count"], item["tag"]))

    evidence_coverage = (
        round((evidenced_dealbreakers / total_dealbreakers) * 100.0, 2)
        if total_dealbreakers > 0
        else 100.0
    )

    return {
        "subject": subject,
        "mode": mode,
        "panel_size": panel_size,
        "score_stats": {
            "mean": round(mean_val, 3),
            "median": round(median_val, 3),
            "stdev": round(stdev_val, 3),
            "min": round(min_val, 2),
            "max": round(max_val, 2),
        },
        "polarized": polarized,
        "verdict_counts": verdict_counts,
        "verdict_percentages": verdict_percentages,
        "total_dealbreakers": total_dealbreakers,
        "evidenced_dealbreakers": evidenced_dealbreakers,
        "evidence_coverage": evidence_coverage,
        "convergence": convergence,
        "tiers": tiers,
    }


def format_markdown(result: dict[str, Any]) -> str:
    """Render panel synthesis summary as Markdown."""
    stats = result["score_stats"]
    vc = result["verdict_counts"]
    vp = result["verdict_percentages"]

    lines = [
        f"# Panel Synthesis: {result['subject']} ({result['mode']})",
        "",
        f"- Panel size: {result['panel_size']}",
        (
            f"- Score stats: mean={stats['mean']}, median={stats['median']}, "
            f"stdev={stats['stdev']}, min={stats['min']}, max={stats['max']}"
        ),
        f"- Polarized panel: {'YES' if result['polarized'] else 'NO'}",
        (
            f"- Verdicts: go={vc['go']} ({vp['go']}%), "
            f"conditional={vc['conditional']} ({vp['conditional']}%), "
            f"no-go={vc['no-go']} ({vp['no-go']}%)"
        ),
        f"- Evidence coverage: {result['evidence_coverage']}%",
        "",
        "## Convergence Ranking",
        "",
        "| Tag | Count | % Panel | High Convergence | Evidence Refs |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]

    if result["convergence"]:
        for item in result["convergence"]:
            ev = ", ".join(item["evidence"]) if item["evidence"] else "NONE"
            flag = "YES" if item["high_convergence"] else "NO"
            lines.append(
                f"| `{item['tag']}` | {item['count']} | {item['pct_of_panel']}% | {flag} | {ev} |"
            )
    else:
        lines.append("| (none) | 0 | 0% | NO | - |")

    lines.extend(["", "## Readiness Tiers", ""])
    for tier_name, label in (
        ("tier_1_ready", "Tier 1 (Ready)"),
        ("tier_2_conditional", "Tier 2 (Conditional)"),
        ("tier_3_deferred", "Tier 3 (Deferred)"),
    ):
        members = result["tiers"][tier_name]
        roles = ", ".join(f"{m['role']} ({m['score']})" for m in members) if members else "None"
        lines.append(f"- **{label}**: {roles}")

    return "\n".join(lines) + "\n"


def _load_json_input(input_arg: str) -> dict[str, Any]:
    if input_arg == "-":
        raw = sys.stdin.read()
    else:
        raw = Path(input_arg).read_text(encoding="utf-8")
    return json.loads(raw)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for panel synthesis."""
    parser = argparse.ArgumentParser(
        description="Synthesize multi-agent panel JSON outputs into deterministic metrics."
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to JSON input file or '-' for stdin.",
    )
    parser.add_argument(
        "--format",
        choices=("json", "markdown"),
        default="markdown",
        help="Output format (default: markdown).",
    )
    args = parser.parse_args(argv)

    try:
        payload = _load_json_input(args.input)
        result = synthesize_panel(payload)
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(format_markdown(result), end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
