# Memoria Técnica y Gobernanza: Multi-Agent Panel Auditor (`multi-agent-panel-auditor/`)

## 1. Misión y Ámbito del Proyecto
- **Ámbito:** Regula exclusivamente el repositorio independiente `projects/multi-agent-panel-auditor/` dentro del monorepo de Synthex.
- **Misión:** Skill universal compatible con el estándar Agent Skills y herramientas deterministas en Python para orquestar paneles paralelos de subagentes escépticos en auditorías de producto, arquitectura, seguridad, experiencia de usuario, propuestas comerciales, revisiones de código y posicionamiento de mercado.
- **Jerarquía:** Subordinado directamente al archivo raíz [`../../AGENTS.md`](../../AGENTS.md) como Agente de Nivel 2.
- **Identidad Pública:** Repositorio oficial `synthexengineers/multi-agent-panel-auditor` bajo licencia MIT, publicado por **Synthex Engineers**.

---

## 2. Reglas de Oro y Restricciones Técnicas

1. **Cero Dependencias Externas en Tiempo de Ejecución:**
   - Todos los módulos en `scripts/` deben ejecutarse exclusivamente con la biblioteca estándar de Python 3.10 o superior (`dependencies = []` en `pyproject.toml`).
   - Las dependencias externas (`pytest`, `pytest-cov`, `ruff`) están restringidas al entorno de desarrollo y pruebas.
2. **Desarrollo Guiado por Pruebas y Cobertura >= 80%:**
   - Toda modificación en `scripts/` exige escribir primero una prueba unitaria o de interfaz de comandos que reproduzca el fallo o requisito en `tests/`.
   - La cobertura mínima obligatoria es del 80%, verificada tanto con `pytest --cov=scripts --cov-fail-under=80` como con el verificador basado en biblioteca estándar `python tests/check_coverage.py`.
3. **Codificación Explícita UTF-8 e Higiene ASCII Estricta:**
   - Toda lectura o escritura de archivos en Python debe especificar `encoding="utf-8"`.
   - Toda la documentación, plantillas, informes de ejemplo, gráficos SVG y salidas generadas deben usar exclusivamente puntuación ASCII estándar (`-`, `"`, `'`, `...`, `:`, `,`), prohibiendo rayas tipográficas, comillas curvas, elipsis Unicode, viñetas especiales y espacios invisibles.
   - En documentación en español (`README.es.md`, `AGENTS.md`) queda prohibido añadir traducciones al inglés entre paréntesis.
4. **Protocolo Blind-First y Cálculo Determinista:**
   - En auditorías con componente comercial, la Ronda 1 omite obligatoriamente cualquier documento de tarifas para capturar estimaciones ciegas de Van Westendorp antes de revelar el precio real en la Ronda 2.
   - Queda prohibido que un modelo calcule promedios, distribuciones de veredicto, agrupaciones de convergencia o intersecciones de precio de forma manual; debe delegarse siempre en `scripts/synthesize_panel.py` y `scripts/van_westendorp.py`.
5. **Soberanía de Publicación:**
   - Queda prohibido ejecutar `git push` o `git push --tags` desde el agente. El repositorio se gestiona con Git local independiente y etiquetas semánticas que solo el usuario publica al remoto.

---

## 3. Comandos de Verificación y Flujo de Trabajo

```bash
# Ejecutar batería completa de pruebas con umbral de cobertura >= 80%
pytest --cov=scripts --cov-report=term-missing --cov-fail-under=80

# Verificar cobertura usando únicamente la biblioteca estándar de Python
python tests/check_coverage.py

# Validar la estructura de la skill, metadatos y referencias internas
python scripts/validate_skill_and_report.py --skill .

# Validar el informe de auditoría de ejemplo
python scripts/validate_skill_and_report.py --report examples/sample-audit-report.md
```

---

## 4. Estructura Interna del Directorio

```text
multi-agent-panel-auditor/
|-- .github/                         # Plantillas de incidencias, PR y flujo CI en Python 3.10-3.13
|-- assets/
|   `-- banner.svg                   # Banner oficial con isotipo canónico de Synthex
|-- examples/
|   `-- sample-audit-report.md       # Informe completo validado por la puerta de calidad
|-- references/
|   |-- panel-archetypes.md          # 6 arquetipos de dominio y tablas de calibración
|   |-- prompts-and-schemas.md       # Bloques anti-complacencia y contratos JSON/Markdown
|   `-- platform-adapters.md         # Adaptadores para múltiples entornos de agentes
|-- scripts/
|   |-- van_westendorp.py            # Motor determinista Van Westendorp PSM
|   |-- synthesize_panel.py          # Agregador estadístico del panel y evidencias
|   `-- validate_skill_and_report.py # Linter de paquete de skill y puerta de calidad de informes
|-- tests/                           # Pruebas unitarias, pruebas CLI y verificador de cobertura
|-- AGENTS.md                        # Este documento de gobernanza de Nivel 2
|-- CHANGELOG.md                     # Historial de versiones bajo Keep a Changelog
|-- CODE_OF_CONDUCT.md               # Código de conducta Contributor Covenant v2.1
|-- CONTRIBUTING.md                  # Guía de contribución y lista de verificación
|-- LICENSE                          # Licencia MIT
|-- pyproject.toml                   # Configuración del proyecto Python sin dependencias externas
|-- README.md                        # Documentación pública principal en inglés
|-- README.es.md                     # Documentación pública en español
|-- SECURITY.md                      # Política de divulgación responsable de vulnerabilidades
`-- SKILL.md                         # Especificación normativa en 5 fases de la skill
```