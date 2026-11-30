"""Tests for scripts.van_westendorp."""

from __future__ import annotations

import io
import json
import math
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.van_westendorp import (  # noqa: E402
    _find_intersection,
    analyze_van_westendorp,
    format_markdown,
    main,
)


def _sample_payload(proposed_price: float | None = 79.0) -> dict:
    payload: dict = {
        "currency": "EUR",
        "period": "month",
        "responses": [
            {
                "role": "Boutique Gym Owner",
                "too_cheap": 20,
                "bargain": 45,
                "expensive": 90,
                "too_expensive": 140,
            },
            {
                "role": "CrossFit Box Operator",
                "too_cheap": 30,
                "bargain": 60,
                "expensive": 110,
                "too_expensive": 160,
            },
            {
                "role": "Multi-Site Director",
                "too_cheap": 40,
                "bargain": 75,
                "expensive": 130,
                "too_expensive": 200,
            },
            {
                "role": "Solo Studio Coach",
                "too_cheap": 15,
                "bargain": 35,
                "expensive": 70,
                "too_expensive": 100,
            },
        ],
    }
    if proposed_price is not None:
        payload["proposed_price"] = proposed_price
    return payload


class TestFindIntersection:
    def test_exact_hit(self) -> None:
        grid = [10.0, 20.0, 30.0]
        desc_vals = [1.0, 0.5, 0.0]
        asc_vals = [0.0, 0.5, 1.0]
        assert _find_intersection(grid, desc_vals, asc_vals) == pytest.approx(20.0)

    def test_linear_sign_flip(self) -> None:
        grid = [10.0, 20.0]
        desc_vals = [1.0, 0.0]
        asc_vals = [0.0, 1.0]
        assert _find_intersection(grid, desc_vals, asc_vals) == pytest.approx(15.0)

    def test_flat_zero_plateau(self) -> None:
        grid = [10.0, 20.0, 40.0, 50.0]
        desc_vals = [1.0, 0.5, 0.5, 0.0]
        asc_vals = [0.0, 0.5, 0.5, 1.0]
        assert _find_intersection(grid, desc_vals, asc_vals) == pytest.approx(30.0)

    def test_degenerate_bounds_no_division_by_zero(self) -> None:
        grid = [10.0, 20.0, 30.0]
        assert _find_intersection(grid, [1.0, 0.8, 0.6], [0.0, 0.1, 0.2]) == pytest.approx(30.0)
        assert _find_intersection(grid, [0.2, 0.1, 0.0], [0.5, 0.8, 1.0]) == pytest.approx(10.0)

    def test_single_point_grid(self) -> None:
        assert _find_intersection([42.0], [1.0], [1.0]) == pytest.approx(42.0)

    def test_empty_or_mismatched_raises(self) -> None:
        with pytest.raises(ValueError):
            _find_intersection([], [], [])
        with pytest.raises(ValueError):
            _find_intersection([10.0, 20.0], [1.0], [0.0, 1.0])


class TestAnalyzeVanWestendorp:
    def test_canonical_points_and_monotonicity(self) -> None:
        result = analyze_van_westendorp(_sample_payload(proposed_price=79.0))
        assert result["currency"] == "EUR"
        assert result["period"] == "month"
        assert result["response_count"] == 4

        points = result["points"]
        pmc = points["pmc"]
        opp = points["opp"]
        idp = points["idp"]
        pme = points["pme"]

        assert pmc <= opp <= pme
        assert pmc <= idp <= pme
        assert result["acceptable_range"] == [round(pmc, 2), round(pme, 2)]
        assert len(result["grid"]) > 0
        assert len(result["curves"]["too_cheap_pct"]) == len(result["grid"])

    def test_defaults_when_optional_fields_omitted(self) -> None:
        payload = {
            "responses": [
                {"too_cheap": 10, "bargain": 20, "expensive": 40, "too_expensive": 60},
                {"too_cheap": 15, "bargain": 25, "expensive": 50, "too_expensive": 70},
            ]
        }
        result = analyze_van_westendorp(payload)
        assert result["currency"] == "USD"
        assert result["period"] == "month"
        assert result["proposed_evaluation"] is None

    def test_proposed_price_classifications(self) -> None:
        base = _sample_payload(proposed_price=None)
        baseline = analyze_van_westendorp(base)
        pmc = baseline["points"]["pmc"]
        opp = baseline["points"]["opp"]
        idp = baseline["points"]["idp"]
        pme = baseline["points"]["pme"]

        low = analyze_van_westendorp({**base, "proposed_price": max(0.0, pmc - 10.0)})
        assert low["proposed_evaluation"]["classification"] == "below_pmc"
        assert "quality" in low["proposed_evaluation"]["risk"].lower()

        mid_price = (pmc + pme) / 2.0
        opt = analyze_van_westendorp({**base, "proposed_price": mid_price})
        assert opt["proposed_evaluation"]["classification"] == "optimal_band"
        assert "opp" in opt["proposed_evaluation"]["sub_note"].lower()
        assert "idp" in opt["proposed_evaluation"]["sub_note"].lower()

        at_opp = analyze_van_westendorp({**base, "proposed_price": opp})
        assert at_opp["proposed_evaluation"]["classification"] == "optimal_band"

        between_test_price = (opp + idp) / 2.0
        between = analyze_van_westendorp({**base, "proposed_price": between_test_price})
        assert between["proposed_evaluation"]["classification"] == "optimal_band"

        high = analyze_van_westendorp({**base, "proposed_price": pme + 25.0})
        assert high["proposed_evaluation"]["classification"] == "above_pme"
        assert "prohibitive" in high["proposed_evaluation"]["risk"].lower()

    def test_identical_responses_and_zero_prices(self) -> None:
        payload = {
            "responses": [
                {"too_cheap": 0, "bargain": 0, "expensive": 10, "too_expensive": 20},
                {"too_cheap": 0, "bargain": 0, "expensive": 10, "too_expensive": 20},
            ]
        }
        result = analyze_van_westendorp(payload)
        pts = result["points"]
        assert pts["pmc"] <= pts["opp"] <= pts["pme"]
        assert pts["pmc"] <= pts["idp"] <= pts["pme"]

    @pytest.mark.parametrize(
        "bad_payload",
        [
            "not-a-dict",
            {"responses": []},
            {
                "responses": [
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40}
                ]
            },
            {
                "responses": [
                    {"too_cheap": -1, "bargain": 20, "expensive": 30, "too_expensive": 40},
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40},
                ]
            },
            {
                "responses": [
                    {"too_cheap": 30, "bargain": 20, "expensive": 30, "too_expensive": 40},
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40},
                ]
            },
            {
                "responses": [
                    {"too_cheap": 10, "bargain": 35, "expensive": 30, "too_expensive": 40},
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40},
                ]
            },
            {
                "responses": [
                    {"too_cheap": 10, "bargain": 20, "expensive": 50, "too_expensive": 40},
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40},
                ]
            },
            {
                "responses": [
                    {"too_cheap": True, "bargain": 20, "expensive": 30, "too_expensive": 40},
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40},
                ]
            },
            {
                "responses": [
                    {"too_cheap": "10", "bargain": 20, "expensive": 30, "too_expensive": 40},
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40},
                ]
            },
            {
                "responses": [
                    {"too_cheap": 10, "bargain": 20, "expensive": 30},
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40},
                ]
            },
            {
                "proposed_price": -5,
                "responses": [
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40},
                    {"too_cheap": 15, "bargain": 25, "expensive": 35, "too_expensive": 45},
                ],
            },
            {
                "proposed_price": math.nan,
                "responses": [
                    {"too_cheap": 10, "bargain": 20, "expensive": 30, "too_expensive": 40},
                    {"too_cheap": 15, "bargain": 25, "expensive": 35, "too_expensive": 45},
                ],
            },
        ],
    )
    def test_validation_errors(self, bad_payload: object) -> None:
        with pytest.raises(ValueError):
            analyze_van_westendorp(bad_payload)  # type: ignore[arg-type]


class TestVanWestendorpCLI:
    def test_cli_json_and_markdown_file(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        input_file = tmp_path / "vw.json"
        input_file.write_text(json.dumps(_sample_payload(79.0)), encoding="utf-8")

        exit_json = main(["--input", str(input_file), "--format", "json"])
        assert exit_json == 0
        captured = capsys.readouterr()
        parsed = json.loads(captured.out)
        assert parsed["proposed_evaluation"]["classification"] == "optimal_band"

        exit_md = main(["--input", str(input_file), "--format", "markdown"])
        assert exit_md == 0
        md_out = capsys.readouterr().out
        assert "Van Westendorp" in md_out
        assert "PMC" in md_out
        assert "PME" in md_out
        assert "79" in md_out

    def test_cli_stdin_and_error_exit(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(_sample_payload(None))))
        assert main(["--input", "-", "--format", "json"]) == 0
        out = json.loads(capsys.readouterr().out)
        assert out["response_count"] == 4
        assert format_markdown(out).startswith("# ")

        monkeypatch.setattr(sys, "stdin", io.StringIO("{bad json"))
        assert main(["--input", "-"]) == 1
        assert capsys.readouterr().err

        assert main(["--input", str(Path("does_not_exist_12345.json"))]) == 1
