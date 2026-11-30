"""Tests for scripts.validate_skill_and_report."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.validate_skill_and_report import (  # noqa: E402
    FORBIDDEN_AI_CHARS,
    main,
    validate_report,
    validate_skill,
)


def _create_valid_skill(base: Path) -> Path:
    skill_dir = base / "sample-skill"
    (skill_dir / "references").mkdir(parents=True)
    (skill_dir / "scripts").mkdir(parents=True)
    (skill_dir / "references" / "protocol.md").write_text("# Protocol\n", encoding="utf-8")
    (skill_dir / "scripts" / "helper.py").write_text("print('ok')\n", encoding="utf-8")

    desc = (
        "Orchestrates independent skeptical subagent panels to audit software, UX, pricing, "
        "and architecture with empirical falsification and deterministic synthesis."
    )
    skill_md = (
        "---\n"
        "name: sample-skill\n"
        f"description: {desc}\n"
        "---\n\n"
        "# Sample Skill\n\n"
        "See `references/protocol.md` and `scripts/helper.py`.\n"
    )
    (skill_dir / "SKILL.md").write_text(skill_md, encoding="utf-8")
    return skill_dir


def _valid_english_report() -> str:
    return (
        "# Panel Audit Report\n\n"
        "## Executive Summary & Verdict\n"
        "Overall verdict: CONDITIONAL.\n\n"
        "## Methodological Disclaimer\n"
        "Synthetic agent feedback is a hypothesis requiring empirical validation.\n\n"
        "## Comparison Matrix\n"
        "| Role | Score | Verdict |\n"
        "| :--- | :--- | :--- |\n"
        "| CTO | 6.0 | Go |\n\n"
        "## Tier & Readiness Map\n"
        "Tier 1 ready profiles listed here.\n\n"
        "## Convergence & Cross-Cutting Analysis\n"
        "SSO gap observed in docs/auth.md:42.\n\n"
        "## Individual Role Cards\n"
        "> \"Without SAML we cannot pass procurement.\" - CTO\n\n"
        "## Empirical Falsification Plan\n"
        "Run 5 real customer interviews.\n\n"
        "## Prioritized Action Plan\n"
        "1. Implement OIDC.\n"
        "```text\n"
        "TODO inside fenced code block is ignored {{PLACEHOLDER}}\n"
        "```\n"
    )


def _valid_spanish_report() -> str:
    return (
        "# Informe de Auditoria Multi-Agente\n\n"
        "## Resumen Ejecutivo y Veredicto\n"
        "Veredicto global: CONDITIONAL.\n\n"
        "## Advertencia Metodológica\n"
        "Todo el panel simula hipotesis que requieren validacion real.\n\n"
        "## Matriz Comparativa\n"
        "| Perfil | Puntuacion | Veredicto |\n"
        "|---|---|---|\n"
        "| CTO | 6.0 | Go |\n\n"
        "## Mapa de Priorización\n"
        "Tier 1 y adecuacion por segmento.\n\n"
        "## Convergencia y Análisis Transversal\n"
        "Brecha detectada en backend/auth.go:19.\n\n"
        "## Fichas Individuales de Panelistas\n"
        "> \"Falta soporte SSO.\" - CTO\n\n"
        "## Plan de Validación Empírica y Falsación\n"
        "Entrevistar a 5 clientes reales.\n\n"
        "## Plan de Acción y Recomendaciones\n"
        "1. Priorizar SSO.\n"
    )


class TestValidateSkill:
    def test_valid_skill_passes(self, tmp_path: Path) -> None:
        skill_dir = _create_valid_skill(tmp_path)
        res = validate_skill(skill_dir)
        assert res["passed"] is True
        assert res["errors"] == []

    def test_missing_skill_md_fails(self, tmp_path: Path) -> None:
        res = validate_skill(tmp_path)
        assert res["passed"] is False
        assert any("SKILL.md" in e for e in res["errors"])

    def test_invalid_frontmatter_name_short_desc_and_missing_ref(self, tmp_path: Path) -> None:
        skill_dir = tmp_path / "bad-skill"
        skill_dir.mkdir()
        (skill_dir / "SKILL.md").write_text(
            "---\n"
            "name: Bad_Name\n"
            "description: Too short\n"
            "---\n"
            "See references/missing.md\n",
            encoding="utf-8",
        )
        res = validate_skill(skill_dir)
        assert res["passed"] is False
        joined = "\n".join(res["errors"])
        assert "kebab-case" in joined
        assert "100" in joined
        assert "references/missing.md" in joined

    def test_body_over_500_lines_and_forbidden_chars(self, tmp_path: Path) -> None:
        skill_dir = _create_valid_skill(tmp_path)
        body = "\n".join(f"Line {i}" for i in range(505))
        desc = "A" * 110
        (skill_dir / "SKILL.md").write_text(
            f"---\nname: sample-skill\ndescription: |\n  {desc}\n---\n{body}\u2014\n",
            encoding="utf-8",
        )
        res = validate_skill(skill_dir)
        assert res["passed"] is False
        joined = "\n".join(res["errors"])
        assert "500" in joined
        assert "typographic" in joined.lower() or "forbidden" in joined.lower()


class TestValidateReport:
    def test_valid_english_and_spanish_reports_pass(self, tmp_path: Path) -> None:
        en_file = tmp_path / "report_en.md"
        en_file.write_text(_valid_english_report(), encoding="utf-8")
        assert validate_report(en_file)["passed"] is True

        es_file = tmp_path / "report_es.md"
        es_file.write_text(_valid_spanish_report(), encoding="utf-8")
        res_es = validate_report(es_file)
        assert res_es["passed"] is True, res_es["errors"]

    def test_empty_or_missing_report_fails(self, tmp_path: Path) -> None:
        empty = tmp_path / "empty.md"
        empty.write_text("   \n", encoding="utf-8")
        assert validate_report(empty)["passed"] is False
        assert validate_report(tmp_path / "missing.md")["passed"] is False

    def test_missing_sections_table_evidence_placeholders_and_ai_chars(
        self, tmp_path: Path
    ) -> None:
        bad = tmp_path / "bad.md"
        bad.write_text(
            "# Report\n\n## Executive Summary\nTBD {{OWNER}} TODO \u201cquote\u201d\n",
            encoding="utf-8",
        )
        res = validate_report(bad)
        assert res["passed"] is False
        joined = "\n".join(res["errors"]).lower()
        assert "matrix" in joined or "table" in joined
        assert "evidence" in joined
        assert "placeholder" in joined
        assert "forbidden" in joined or "typographic" in joined

    def test_all_forbidden_chars_detected(self, tmp_path: Path) -> None:
        for ch in FORBIDDEN_AI_CHARS:
            report = tmp_path / "char_test.md"
            report.write_text(_valid_english_report() + f"\n{ch}\n", encoding="utf-8")
            res = validate_report(report)
            assert res["passed"] is False


class TestValidatorCLI:
    def test_cli_skill_and_report_json(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        skill_dir = _create_valid_skill(tmp_path)
        report_file = tmp_path / "report.md"
        report_file.write_text(_valid_english_report(), encoding="utf-8")

        exit_code = main(
            ["--skill", str(skill_dir), "--report", str(report_file), "--json"]
        )
        assert exit_code == 0
        payload = json.loads(capsys.readouterr().out)
        assert payload["passed"] is True
        assert payload["skill"]["passed"] is True
        assert payload["report"]["passed"] is True

    def test_cli_no_args_fails(self, capsys: pytest.CaptureFixture[str]) -> None:
        assert main([]) == 1
        assert capsys.readouterr().err

    def test_cli_text_output_failure(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        bad_report = tmp_path / "bad.md"
        bad_report.write_text("# Incomplete\n", encoding="utf-8")
        assert main(["--report", str(bad_report)]) == 1
        out = capsys.readouterr().out
        assert "FAIL" in out
