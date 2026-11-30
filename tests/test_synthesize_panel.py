"""Tests for scripts.synthesize_panel."""

from __future__ import annotations

import io
import json
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.synthesize_panel import (  # noqa: E402
    format_markdown,
    main,
    synthesize_panel,
)


def _sample_panel_payload() -> dict:
    return {
        "subject": "Synthex Gym ERP v2",
        "mode": "standard",
        "panel": [
            {
                "role": "Multi-Site CTO",
                "archetype_group": "decision_maker",
                "current_stack": "Mindbody + Excel",
                "score": 6.0,
                "verdict": "go",
                "dealbreakers": [
                    {
                        "tag": " Missing-SSO ",
                        "summary": "Requires SAML/OIDC for corporate rollout",
                        "evidence": "docs/auth.md:42",
                    }
                ],
                "top_value": "Command K counter automation",
                "price_signal": "99 EUR/month",
            },
            {
                "role": "Front-Desk Operator",
                "archetype_group": "operator",
                "current_stack": "Paper + WhatsApp",
                "score": 5.5,
                "verdict": "go",
                "dealbreakers": [
                    {
                        "tag": "offline-sync",
                        "summary": "Needs resilient local queue",
                        "evidence": "edge/README.md:18",
                    }
                ],
                "top_value": "Sub-second check-in",
                "price_signal": "49 EUR/month",
            },
            {
                "role": "Incumbent Franchise Ops",
                "archetype_group": "incumbent",
                "current_stack": "Virtuagym",
                "score": 4.0,
                "verdict": "conditional",
                "dealbreakers": [
                    {
                        "tag": "missing-sso",
                        "summary": "Active Directory sync missing",
                        "evidence": "",
                    },
                    {
                        "tag": "migration-csv",
                        "summary": "Unclear SEPA mandate migration",
                        "evidence": "billing/sepa.md:10",
                    },
                ],
                "top_value": "Cleaner UI",
                "price_signal": "79 EUR/month",
            },
            {
                "role": "Privacy Skeptic",
                "archetype_group": "edge_case",
                "current_stack": "Self-hosted",
                "score": 2.0,
                "verdict": "no-go",
                "dealbreakers": [
                    {
                        "tag": "missing-sso",
                        "summary": "No self-hosted IdP support",
                        "evidence": "docs/security.md:5",
                    }
                ],
                "top_value": "Audit trail",
                "price_signal": "25 EUR/month",
            },
        ],
    }


class TestSynthesizePanel:
    def test_full_synthesis_metrics_and_convergence(self) -> None:
        result = synthesize_panel(_sample_panel_payload())
        assert result["subject"] == "Synthex Gym ERP v2"
        assert result["mode"] == "standard"
        assert result["panel_size"] == 4

        stats = result["score_stats"]
        assert stats["min"] == pytest.approx(2.0)
        assert stats["max"] == pytest.approx(6.0)
        assert stats["mean"] == pytest.approx(4.375)
        assert stats["median"] == pytest.approx(4.75)
        assert stats["stdev"] > 1.75

        assert result["polarized"] is True

        assert result["verdict_counts"] == {"go": 2, "conditional": 1, "no-go": 1}
        assert result["verdict_percentages"]["go"] == pytest.approx(50.0)
        assert result["verdict_percentages"]["conditional"] == pytest.approx(25.0)
        assert result["verdict_percentages"]["no-go"] == pytest.approx(25.0)

        # Total dealbreakers: 5; 4 have non-empty evidence -> 80.0%
        assert result["evidence_coverage"] == pytest.approx(80.0)

        # Convergence sorted by count desc then tag asc
        conv = result["convergence"]
        assert conv[0]["tag"] == "missing-sso"
        assert conv[0]["count"] == 3
        assert conv[0]["high_convergence"] is True
        assert len(conv[0]["summaries"]) == 3
        assert conv[0]["evidence"] == ["docs/auth.md:42", "docs/security.md:5"]
        assert conv[0]["roles"] == [
            "Multi-Site CTO",
            "Incumbent Franchise Ops",
            "Privacy Skeptic",
        ]

        # Remaining tags: migration-csv (1), offline-sync (1), sorted asc
        assert [c["tag"] for c in conv[1:]] == ["migration-csv", "offline-sync"]
        assert conv[1]["high_convergence"] is False

        tiers = result["tiers"]
        assert [p["role"] for p in tiers["tier_1_ready"]] == [
            "Multi-Site CTO",
            "Front-Desk Operator",
        ]
        assert [p["role"] for p in tiers["tier_2_conditional"]] == ["Incumbent Franchise Ops"]
        assert [p["role"] for p in tiers["tier_3_deferred"]] == ["Privacy Skeptic"]

    def test_tier_exclusivity_rules(self) -> None:
        payload = {
            "panel": [
                # verdict == go, score == 3.0 (< 3.5) -> Tier 3
                {"role": "LowScoreGo", "score": 3.0, "verdict": "go", "dealbreakers": []},
                # verdict == no-go, score == 6.5 -> Tier 3
                {"role": "HighScoreNoGo", "score": 6.5, "verdict": "no-go", "dealbreakers": []},
                # verdict == go, score == 5.4 -> Tier 2
                {"role": "MidGo", "score": 5.4, "verdict": "go", "dealbreakers": []},
                # verdict == conditional, score == 6.5 -> Tier 2
                {
                    "role": "HighConditional",
                    "score": 6.5,
                    "verdict": "conditional",
                    "dealbreakers": [],
                },
                # verdict == go, score == 5.5 -> Tier 1
                {"role": "ExactTier1", "score": 5.5, "verdict": "go", "dealbreakers": []},
            ]
        }
        result = synthesize_panel(payload)
        tiers = result["tiers"]
        assert [p["role"] for p in tiers["tier_1_ready"]] == ["ExactTier1"]
        assert [p["role"] for p in tiers["tier_2_conditional"]] == ["MidGo", "HighConditional"]
        assert [p["role"] for p in tiers["tier_3_deferred"]] == ["LowScoreGo", "HighScoreNoGo"]

    def test_single_panelist_non_polarized_and_zero_dealbreakers(self) -> None:
        payload = {
            "panel": [
                {"role": "Solo Reviewer", "score": 5.0, "verdict": "conditional", "dealbreakers": []}
            ]
        }
        result = synthesize_panel(payload)
        assert result["panel_size"] == 1
        assert result["score_stats"]["stdev"] == 0.0
        assert result["polarized"] is False
        assert result["evidence_coverage"] == 100.0
        assert result["convergence"] == []

    def test_high_convergence_via_percentage_on_small_panel(self) -> None:
        payload = {
            "panel": [
                {
                    "role": "A",
                    "score": 5.0,
                    "verdict": "conditional",
                    "dealbreakers": [{"tag": "api-limit", "summary": "Low rate limit", "evidence": "a.py:1"}],
                },
                {"role": "B", "score": 5.0, "verdict": "conditional", "dealbreakers": []},
                {"role": "C", "score": 5.0, "verdict": "conditional", "dealbreakers": []},
            ]
        }
        result = synthesize_panel(payload)
        # 1 / 3 = 0.333 >= 0.30
        assert result["convergence"][0]["high_convergence"] is True
        assert result["polarized"] is False

    @pytest.mark.parametrize(
        "bad_payload",
        [
            "not-a-dict",
            {"panel": []},
            {"panel": [{"role": "X", "score": 0.5, "verdict": "go"}]},
            {"panel": [{"role": "X", "score": 7.5, "verdict": "go"}]},
            {"panel": [{"role": "X", "score": True, "verdict": "go"}]},
            {"panel": [{"role": "X", "score": 5.0, "verdict": "maybe"}]},
            {"panel": [{"role": "X", "score": 5.0, "verdict": "go", "dealbreakers": "bad"}]},
        ],
    )
    def test_validation_errors(self, bad_payload: object) -> None:
        with pytest.raises(ValueError):
            synthesize_panel(bad_payload)  # type: ignore[arg-type]


class TestSynthesizePanelCLI:
    def test_cli_json_and_markdown(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        input_file = tmp_path / "panel.json"
        input_file.write_text(json.dumps(_sample_panel_payload()), encoding="utf-8")

        assert main(["--input", str(input_file), "--format", "json"]) == 0
        data = json.loads(capsys.readouterr().out)
        assert data["panel_size"] == 4

        assert main(["--input", str(input_file)]) == 0
        md = capsys.readouterr().out
        assert "Synthex Gym ERP v2" in md
        assert "missing-sso" in md
        assert format_markdown(data).startswith("# ")

    def test_cli_stdin_and_errors(
        self, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        monkeypatch.setattr(sys, "stdin", io.StringIO(json.dumps(_sample_panel_payload())))
        assert main(["--input", "-", "--format", "json"]) == 0
        assert json.loads(capsys.readouterr().out)["panel_size"] == 4

        monkeypatch.setattr(sys, "stdin", io.StringIO("not json"))
        assert main(["--input", "-"]) == 1
        assert capsys.readouterr().err

        assert main(["--input", "nonexistent_panel_999.json"]) == 1
