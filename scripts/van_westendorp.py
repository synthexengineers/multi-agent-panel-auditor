"""Van Westendorp Price Sensitivity Meter calculator and CLI."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

REQUIRED_PRICE_FIELDS = ("too_cheap", "bargain", "expensive", "too_expensive")


def _validate_non_negative_number(value: Any, label: str) -> float:
    """Validate that a value is a finite non-negative number (excluding booleans)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{label} must be a number, got {type(value).__name__}.")
    num = float(value)
    if not math.isfinite(num):
        raise ValueError(f"{label} must be finite.")
    if num < 0.0:
        raise ValueError(f"{label} must be >= 0, got {num}.")
    return num


def _find_intersection(
    grid: list[float],
    desc_vals: list[float],
    asc_vals: list[float],
) -> float:
    """Find intersection between descending and ascending empirical curves.

    Handles exact hits, sign flips via linear interpolation, flat/collinear
    zero segments, and degenerate bounds without division by zero.
    """
    if not grid:
        raise ValueError("grid must not be empty.")
    if not (len(grid) == len(desc_vals) == len(asc_vals)):
        raise ValueError("grid, desc_vals, and asc_vals must have equal length.")

    diffs = [float(d) - float(a) for d, a in zip(desc_vals, asc_vals)]
    if len(grid) == 1:
        return float(grid[0])

    tol = 1e-12
    n = len(grid)
    for i in range(n):
        if abs(diffs[i]) <= tol:
            end = i
            while end + 1 < n and abs(diffs[end + 1]) <= tol:
                end += 1
            return (float(grid[i]) + float(grid[end])) / 2.0

        if i + 1 < n:
            d0 = diffs[i]
            d1 = diffs[i + 1]
            if (d0 > 0.0 and d1 < 0.0) or (d0 < 0.0 and d1 > 0.0):
                denom = d0 - d1
                t = d0 / denom
                return float(grid[i]) + t * (float(grid[i + 1]) - float(grid[i]))

    if diffs[0] < 0.0:
        return float(grid[0])
    return float(grid[-1])


def _evaluate_proposed_price(
    price: float,
    pmc: float,
    opp: float,
    idp: float,
    pme: float,
) -> dict[str, Any]:
    """Classify proposed price relative to Van Westendorp thresholds."""
    if price < pmc:
        return {
            "proposed_price": round(price, 2),
            "classification": "below_pmc",
            "risk": "Quality suspicion and under-monetization risk (below PMC).",
            "sub_note": f"Price is {round(pmc - price, 2)} below PMC ({round(pmc, 2)}).",
        }
    if price > pme:
        return {
            "proposed_price": round(price, 2),
            "classification": "above_pme",
            "risk": "Prohibitive price and high buyer friction risk (above PME).",
            "sub_note": f"Price is {round(price - pme, 2)} above PME ({round(pme, 2)}).",
        }

    low_ref = min(opp, idp)
    high_ref = max(opp, idp)
    if price < low_ref:
        sub_note = (
            f"Below both OPP ({round(opp, 2)}) and IDP ({round(idp, 2)}); "
            "high conversion potential with margin headroom."
        )
    elif price > high_ref:
        sub_note = (
            f"Above both OPP ({round(opp, 2)}) and IDP ({round(idp, 2)}); "
            "premium positioning approaching PME."
        )
    else:
        sub_note = (
            f"Centered between OPP ({round(opp, 2)}) and IDP ({round(idp, 2)}); "
            "balanced resistance and perceived value."
        )

    return {
        "proposed_price": round(price, 2),
        "classification": "optimal_band",
        "risk": "Within acceptable price band [PMC, PME].",
        "sub_note": sub_note,
    }


def analyze_van_westendorp(data: dict[str, Any]) -> dict[str, Any]:
    """Validate survey responses and compute canonical Van Westendorp metrics."""
    if not isinstance(data, dict):
        raise ValueError("Input payload must be a JSON object.")

    currency = data.get("currency") or "USD"
    period = data.get("period") or "month"
    if not isinstance(currency, str) or not isinstance(period, str):
        raise ValueError("currency and period must be strings.")

    raw_responses = data.get("responses")
    if not isinstance(raw_responses, list) or len(raw_responses) < 2:
        raise ValueError("responses must be a list with at least 2 entries.")

    parsed: list[dict[str, Any]] = []
    for idx, item in enumerate(raw_responses):
        if not isinstance(item, dict):
            raise ValueError(f"Response at index {idx} must be an object.")
        for field in REQUIRED_PRICE_FIELDS:
            if field not in item:
                raise ValueError(f"Response at index {idx} is missing required field '{field}'.")

        tc = _validate_non_negative_number(item["too_cheap"], f"responses[{idx}].too_cheap")
        bg = _validate_non_negative_number(item["bargain"], f"responses[{idx}].bargain")
        ex = _validate_non_negative_number(item["expensive"], f"responses[{idx}].expensive")
        te = _validate_non_negative_number(item["too_expensive"], f"responses[{idx}].too_expensive")

        if not (tc <= bg <= ex <= te):
            raise ValueError(
                f"Response at index {idx} violates monotonic order "
                f"0 <= too_cheap <= bargain <= expensive <= too_expensive: "
                f"({tc}, {bg}, {ex}, {te})."
            )

        parsed.append(
            {
                "role": str(item.get("role", f"respondent-{idx + 1}")),
                "too_cheap": tc,
                "bargain": bg,
                "expensive": ex,
                "too_expensive": te,
            }
        )

    proposed_raw = data.get("proposed_price")
    proposed_price: float | None = None
    if proposed_raw is not None:
        proposed_price = _validate_non_negative_number(proposed_raw, "proposed_price")

    grid = sorted(
        {
            r[field]
            for r in parsed
            for field in REQUIRED_PRICE_FIELDS
        }
    )

    n = len(parsed)
    too_cheap_pct = [sum(1 for r in parsed if r["too_cheap"] >= p) / n for p in grid]
    bargain_pct = [sum(1 for r in parsed if r["bargain"] >= p) / n for p in grid]
    expensive_pct = [sum(1 for r in parsed if r["expensive"] <= p) / n for p in grid]
    too_expensive_pct = [sum(1 for r in parsed if r["too_expensive"] <= p) / n for p in grid]

    pmc = _find_intersection(grid, too_cheap_pct, expensive_pct)
    opp = _find_intersection(grid, too_cheap_pct, too_expensive_pct)
    idp = _find_intersection(grid, bargain_pct, expensive_pct)
    pme = _find_intersection(grid, bargain_pct, too_expensive_pct)

    proposed_eval = (
        _evaluate_proposed_price(proposed_price, pmc, opp, idp, pme)
        if proposed_price is not None
        else None
    )

    return {
        "currency": currency,
        "period": period,
        "response_count": n,
        "grid": [round(g, 4) for g in grid],
        "curves": {
            "too_cheap_pct": [round(v, 4) for v in too_cheap_pct],
            "bargain_pct": [round(v, 4) for v in bargain_pct],
            "expensive_pct": [round(v, 4) for v in expensive_pct],
            "too_expensive_pct": [round(v, 4) for v in too_expensive_pct],
        },
        "points": {
            "pmc": round(pmc, 2),
            "opp": round(opp, 2),
            "idp": round(idp, 2),
            "pme": round(pme, 2),
        },
        "acceptable_range": [round(pmc, 2), round(pme, 2)],
        "proposed_evaluation": proposed_eval,
    }


def format_markdown(result: dict[str, Any]) -> str:
    """Render Van Westendorp analysis results as Markdown."""
    cur = result["currency"]
    per = result["period"]
    pts = result["points"]
    rng = result["acceptable_range"]

    lines = [
        f"# Van Westendorp Price Sensitivity Analysis ({cur}/{per})",
        "",
        f"- Responses analyzed: {result['response_count']}",
        f"- Acceptable price range: {rng[0]} - {rng[1]} {cur}/{per}",
        "",
        "| Threshold | Meaning | Value |",
        "| :--- | :--- | :--- |",
        f"| PMC (Point of Marginal Cheapness) | Lower quality-suspicion bound | {pts['pmc']} {cur}/{per} |",
        f"| OPP (Optimal Price Point) | Minimal price resistance | {pts['opp']} {cur}/{per} |",
        f"| IDP (Indifference Price Point) | Median perceived fair value | {pts['idp']} {cur}/{per} |",
        f"| PME (Point of Marginal Expensiveness) | Upper prohibitive bound | {pts['pme']} {cur}/{per} |",
    ]

    prop = result.get("proposed_evaluation")
    if prop is not None:
        lines.extend(
            [
                "",
                "## Proposed Price Evaluation",
                "",
                f"- Proposed price: {prop['proposed_price']} {cur}/{per}",
                f"- Classification: `{prop['classification']}`",
                f"- Assessment: {prop['risk']}",
                f"- Detail: {prop['sub_note']}",
            ]
        )

    return "\n".join(lines) + "\n"


def _load_json_input(input_arg: str) -> dict[str, Any]:
    if input_arg == "-":
        raw = sys.stdin.read()
    else:
        raw = Path(input_arg).read_text(encoding="utf-8")
    return json.loads(raw)


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for Van Westendorp analysis."""
    parser = argparse.ArgumentParser(
        description="Compute Van Westendorp Price Sensitivity thresholds from JSON input."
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
        result = analyze_van_westendorp(payload)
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
