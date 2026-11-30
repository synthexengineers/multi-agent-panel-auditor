# Memoria Tecnica y Gobernanza: Multi-Agent Panel Auditor (`multi-agent-panel-auditor/`)

## 1. Mision y Ambito del Proyecto
- **Ambito:** Regula exclusivamente el repositorio independiente `projects/multi-agent-panel-auditor/` dentro del monorepo de Synthex.
- **Mision:** Skill universal compatible con el estandar Agent Skills y herramientas deterministas en Python para orquestar paneles paralelos de subagentes escepticos en auditorias de producto, arquitectura, seguridad, experiencia de usuario, propuestas comerciales, revisiones de codigo y posicionamiento de mercado.
- **Jerarquia:** Subordinado directamente al archivo raiz [`../../AGENTS.md`](../../AGENTS.md) como Agente de Nivel 2.
- **Identidad Publica:** Repositorio oficial `synthexengineers/multi-agent-panel-auditor` bajo licencia MIT, publicado por **Synthex Engineers**.

---

## 2. Reglas de Oro y Restricciones Tecnicas

1. **Cero Dependencias Externas en Tiempo de Ejecucion:**
   - Todos los modulos en `scripts/` deben ejecutarse exclusivamente con la biblioteca estandar de Python 3.10 o superior (`dependencies = []` en `pyproject.toml`).
   - Las dependencias externas (`pytest`, `pytest-cov`, `ruff`) estan restringidas al entorno de desarrollo y pruebas.
2. **Desarrollo Guiado por Pruebas y Cobertura >= 80%:**
   - Toda modificacion en `scripts/` exige escribir primero una prueba unitaria o de interfaz de comandos que reproduzca el fallo o requisito en `tests/`.
   - La cobertura minima obligatoria es del 80%, verificada tanto con `pytest --cov=scripts --cov-fail-under=80` como con el verificador basado en biblioteca estandar `python tests/check_coverage.py`.
3. **Codificacion Explicita UTF-8 e Higiene ASCII Estricta:**
   - Toda lectura o escritura de archivos en Python debe especificar `encoding="utf-8"`.
   - Toda la documentacion, plantillas, informes de ejemplo, graficos SVG y salidas generadas deben usar exclusivamente puntuacion ASCII estandar (`-`, `"`, `'`, `...`, `:`, `,`), prohibiendo rayas tipograficas, comillas curvas, elipsis Unicode, vinetas especiales y espacios invisibles.
   - En documentacion en espanol (`README.es.md`, `AGENTS.md`) queda prohibido anadir traducciones al ingles entre parentesis.
4. **Protocolo Blind-First y Calculo Determinista:**
   - En auditorias con componente comercial, la Ronda 1 omite obligatoriamente cualquier documento de tarifas para capturar estimaciones ciegas de Van Westendorp antes de revelar el precio real en la Ronda 2.
   - Queda prohibido que un modelo calcule promedios, distribuciones de veredicto, agrupaciones de convergencia o intersecciones de precio de forma manual; debe delegarse siempre en `scripts/synthesize_panel.py` y `scripts/van_westendorp.py`.
5. **Soberania de Publicacion:**
   - Queda prohibido ejecutar `git push` o `git push --tags` desde el agente. El repositorio se gestiona con Git local independiente y etiquetas semanticas que solo el usuario publica al remoto.

---

## 3. Comandos de Verificacion y Flujo de Trabajo

```bash
# Ejecutar bateria completa de pruebas con umbral de cobertura >= 80%
pytest --cov=scripts --cov-report=term-missing --cov-fail-under=80

# Verificar cobertura usando unicamente la biblioteca estandar de Python
python tests/check_coverage.py

# Validar la estructura de la skill, metadatos y referencias internas
python scripts/validate_skill_and_report.py --skill .

# Validar el informe de auditoria de ejemplo
python scripts/validate_skill_and_report.py --report examples/sample-audit-report.md
```

---

## 4. Estructura Interna del Directorio

```text
multi-agent-panel-auditor/
|-- .github/                         # Plantillas de incidencias, PR y flujo CI en Python 3.10-3.13
|-- assets/
|   `-- banner.svg                   # Banner oficial con isotipo canonico de Synthex
|-- examples/
|   `-- sample-audit-report.md       # Informe completo validado por la puerta de calidad
|-- references/
|   |-- panel-archetypes.md          # 6 arquetipos de dominio y tablas de calibracion
|   |-- prompts-and-schemas.md       # Bloques anti-complacencia y contratos JSON/Markdown
|   `-- platform-adapters.md         # Adaptadores para multiples entornos de agentes
|-- scripts/
|   |-- van_westendorp.py            # Motor determinista Van Westendorp PSM
|   |-- synthesize_panel.py          # Agregador estadistico del panel y evidencias
|   `-- validate_skill_and_report.py # Linter de paquete de skill y puerta de calidad de informes
|-- tests/                           # Pruebas unitarias, pruebas CLI y verificador de cobertura
|-- AGENTS.md                        # Este documento de gobernanza de Nivel 2
|-- CHANGELOG.md                     # Historial de versiones bajo Keep a Changelog
|-- CODE_OF_CONDUCT.md               # Codigo de conducta Contributor Covenant v2.1
|-- CONTRIBUTING.md                  # Guia de contribucion y lista de verificacion
|-- LICENSE                          # Licencia MIT
|-- pyproject.toml                   # Configuracion del proyecto Python sin dependencias externas
|-- README.md                        # Documentacion publica principal en ingles
|-- README.es.md                     # Documentacion publica en espanol
|-- SECURITY.md                      # Politica de divulgacion responsable de vulnerabilidades
`-- SKILL.md                         # Especificacion normativa en 5 fases de la skill
```
