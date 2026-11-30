[English](README.md) | [Español](README.es.md)

![Multi-Agent Panel Auditor by Synthex](assets/banner.svg)

[![CI](https://github.com/synthexengineers/multi-agent-panel-auditor/actions/workflows/ci.yml/badge.svg)](https://github.com/synthexengineers/multi-agent-panel-auditor/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-E0F9B5.svg)](LICENSE)
[![Agent Skills Standard](https://img.shields.io/badge/Agent_Skills-2.0.0-1A1A1A.svg)](SKILL.md)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Built by Synthex](https://img.shields.io/badge/Built_by-Synthex_Engineers-111111.svg)](https://synthex-engineers.netlify.app)

**Auditoría adversarial multi-perspectiva para productos, arquitecturas, código, experiencia de usuario y precios.**

---

## ¿Por qué las revisiones con un solo agente generan falsa confianza?

Pedir a un único asistente de inteligencia artificial que revise la especificación de un producto mínimo viable, una página de precios, una solicitud de cambios o una arquitectura suele producir elogios complacientes y críticas superficiales. Una única ventana de contexto mezcla roles opuestos, se ancla de inmediato en tu tarifa propuesta y pasa por alto los costes reales de migración.

**Multi-Agent Panel Auditor** sustituye la revisión optimista desde un solo punto de vista por un panel estructurado y cognitivamente aislado de **4 a 12+ perfiles escépticos**:

- **Cero Complacencia:** Aplica las reglas anti-complacencia de *The Mom Test* para que cada revisor busque bloqueos operativos reales, fricción de cambio y límites de presupuesto.
- **Evaluación Ciega Anti-Anclaje:** Los evaluadores estiman la disposición a pagar mediante el medidor de sensibilidad al precio de **Van Westendorp** *antes* de conocer tus tarifas propuestas.
- **Anclaje Obligatorio en Evidencias:** Cada bloqueo crítico reportado debe citar una referencia exacta `archivo:línea` o la etiqueta `MISSING_ARTIFACT:<ruta>`.
- **Cálculo Determinista:** Scripts exclusivos en biblioteca estándar de Python 3.10+ calculan promedios del panel, agrupaciones de convergencia, polarización e intersecciones Van Westendorp sin depender de aritmética probabilística.
- **Puerta de Falsación Empírica:** Cada auditoría concluye con experimentos mínimos verificables ante usuarios o sistemas reales antes de construir o lanzar.

---

## Arquitectura Blind-First en 5 Fases

```mermaid
flowchart TD
    P1["Fase 1: Alcance, Modo y Panel Heterogéneo"] --> P2["Fase 2: Aislamiento Cognitivo y Protocolo Ciego"]
    P2 --> P3["Fase 3: Despacho Paralelo Multiplataforma"]
    P3 -->|"Ronda 1 Fichas + JSON"| P4["Fase 4: Síntesis Determinista y Van Westendorp"]
    P2 -.->|"Ronda 2 Opcional: Revelación de Precio o Debate"| P3
    P4 --> P5["Fase 5: Informe Consolidado, Falsación y Puerta de Calidad"]
```

1. **Alcance y Diseño del Panel:** Delimita los artefactos objetivo, selecciona uno de los 6 arquetipos y equilibra los 5 grupos canónicos `archetype_group` (`decision_maker`, `operator`, `incumbent`, `manual`, `edge_case`).
2. **Aislamiento Cognitivo y Evaluación Ciega:** Ejecuta la Ronda 1 sin visibilidad entre pares y omitiendo documentos de tarifas para evitar sesgo de anclaje.
3. **Despacho Paralelo Multiplataforma:** Lanza subagentes aislados en un único turno sobre Antigravity, Claude Code, Codex, OpenCode, Cursor, Windsurf o Gemini CLI.
4. **Agregación Determinista:** Ejecuta `synthesize_panel.py` y `van_westendorp.py` sobre los resultados JSON para obtener métricas exactas.
5. **Informe Consolidado y Puerta de Calidad:** Redacta el informe de 9 secciones, define la matriz de falsación empírica y valida la salida con `validate_skill_and_report.py`.

---

## Modos de Calibración

| Modo | Tamaño del Panel | Rondas | Uso Recomendado |
| :--- | :--- | :--- | :--- |
| **Quick** | 4 perfiles | 1 ronda | Validación rápida de cambios acotados, textos principales o propuestas técnicas breves |
| **Standard** | 6-8 perfiles | 1 ronda (+ revelación de precio si aplica) | Modo por defecto para productos mínimos viables, auditorías de API/seguridad, flujos de conversión y ofertas B2B |
| **Deep** | 10-12+ perfiles | 1 primaria + Ronda 2 opcional de debate adversarial | Lanzamientos críticos, tarifas empresariales, reescrituras de arquitectura y pivotes comerciales |

---

## Catálogo de 6 Arquetipos por Dominio

| Código | Arquetipo | Artefactos Principales Auditados | Modo Por Defecto |
| :--- | :--- | :--- | :--- |
| **A** | **Producto, MVP y Precios** | Especificaciones, prototipos y tarifas bajo evaluación ciega | Standard (8) |
| **B** | **Arquitectura de Software, APIs y Seguridad** | Diseños técnicos, OpenAPI, esquemas de datos, infraestructura y servicios | Standard (6-8) |
| **C** | **Experiencia de Usuario y Conversión** | Páginas de aterrizaje, flujos de alta, prototipos y textos comerciales | Standard (6) |
| **D** | **Propuestas Comerciales y Documentos Técnicos** | Presupuestos, alcances de proyecto, desgloses de horas y memorias técnicas | Standard (6) |
| **E** | **Revisión Adversarial de Código y Cambios** | Diferencias de código, descripciones de cambios, pruebas y migraciones | Quick (4) |
| **F** | **Salida a Mercado y Posicionamiento** | Propuesta de valor, perfil de cliente ideal, argumentarios y mensajería | Standard (6-8) |

Consulta [references/panel-archetypes.md](references/panel-archetypes.md) para ver las tablas de calibración y las parejas de debate profundo.

---

## Instalación

### Instalación Rápida mediante CLI

```bash
npx skills add synthexengineers/multi-agent-panel-auditor
```

### Instalación Manual por Plataforma

Copia o clona este repositorio en el directorio de skills de tu entorno (consulta [references/platform-adapters.md](references/platform-adapters.md) para ver las plantillas de ejecución):

- **Antigravity:**
  Copia la carpeta a `.agents/skills/multi-agent-panel-auditor/` en tu espacio de trabajo o a `~/.gemini/config/skills/multi-agent-panel-auditor/` de forma global. Utiliza llamadas paralelas `invoke_subagent` en un único turno con `TypeName: "research"` y `Model: "inherit"`.
- **Claude Code:**
  Copia la carpeta a `.claude/skills/multi-agent-panel-auditor/` en el proyecto o a `~/.claude/skills/multi-agent-panel-auditor/` a nivel global. Utiliza llamadas paralelas `Agent` o `Task` en el mismo turno.
- **Codex / OpenCode:**
  Copia la carpeta a `.agents/skills/multi-agent-panel-auditor/` o `~/.codex/skills/multi-agent-panel-auditor/`. Admite trabajadores paralelos nativos o ejecución aislada mediante `codex exec --sandbox read-only`.
- **Cursor / Windsurf / Gemini CLI:**
  Ubica la skill en `.cursor/skills/`, `.windsurf/skills/` o `.gemini/skills/multi-agent-panel-auditor/`. Admite subagentes paralelos, sesiones aisladas con `@file` o procesos `gemini -p` en paralelo.

---

## Scripts Deterministas por Línea de Comandos

Todos los scripts en `scripts/` utilizan **exclusivamente la biblioteca estándar de Python 3.10+**, sin dependencias externas en ejecución.

### 1. Cálculo Van Westendorp (`van_westendorp.py`)

```bash
# Calcular PMC, OPP, IDP, PME y APR en formato JSON
python scripts/van_westendorp.py --input pricing_input.json --format json

# Generar tabla resumen de precios en Markdown
python scripts/van_westendorp.py --input pricing_input.json --format markdown
```

### 2. Motor de Síntesis del Panel (`synthesize_panel.py`)

```bash
# Calcular estadísticas de puntuación, veredictos, convergencia y cobertura de evidencias
python scripts/synthesize_panel.py --input panel_input.json --format json

# Generar resumen consolidado en formato Markdown
python scripts/synthesize_panel.py --input panel_input.json --format markdown
```

### 3. Validador de Skill e Informes (`validate_skill_and_report.py`)

```bash
# Verificar estructura del paquete, metadatos y enlaces internos de la skill
python scripts/validate_skill_and_report.py --skill .

# Validar secciones obligatorias, marcadores pendientes e higiene ASCII de un informe
python scripts/validate_skill_and_report.py --report examples/sample-audit-report.md

# Emitir resultado de validación en formato JSON
python scripts/validate_skill_and_report.py --skill . --report examples/sample-audit-report.md --json
```

---

## Informe de Ejemplo

Revisa un informe completo generado de principio a fin con este flujo en [examples/sample-audit-report.md](examples/sample-audit-report.md).

---

## Estructura del Repositorio

```text
multi-agent-panel-auditor/
|-- SKILL.md                         # Especificación principal de 5 fases
|-- references/
|   |-- panel-archetypes.md          # 6 arquetipos, tablas de calibración y parejas de debate
|   |-- prompts-and-schemas.md       # Prompts anti-complacencia y contratos JSON/Markdown
|   `-- platform-adapters.md         # Adaptadores de orquestación paralela multiplataforma
|-- scripts/
|   |-- van_westendorp.py            # Motor determinista Van Westendorp PSM
|   |-- synthesize_panel.py          # Agregación del panel, convergencia y evidencias
|   `-- validate_skill_and_report.py # Puerta de calidad de skill e informes
|-- examples/
|   `-- sample-audit-report.md       # Informe de referencia completo
|-- tests/                           # Batería pytest y cobertura estándar (>= 80% obligatorio)
|-- assets/banner.svg                # Banner oficial bajo identidad Synthex Refined Tech
|-- AGENTS.md                        # Memoria de gobernanza del repositorio
`-- .github/workflows/ci.yml         # Integración continua en Python 3.10-3.13
```

---

## Contribuciones y Gobernanza

- Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para conocer los requisitos de desarrollo guiado por pruebas con cobertura mínima del 80%, convención de commits y comandos de verificación local.
- Revisa [SECURITY.md](SECURITY.md) para reportar vulnerabilidades de forma privada con compromiso de respuesta inicial en 48 horas.
- La participación se rige por [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Distribuido bajo [Licencia MIT](LICENSE).

---

<div align="center">
  <strong>Desarrollado por <a href="https://synthex-engineers.netlify.app">Synthex Engineers</a></strong><br/>
  Autor: <a href="https://github.com/mininh1206">Daniel Marchena Jiménez</a> |
  <a href="https://github.com/synthexengineers">GitHub</a> |
  <a href="https://www.linkedin.com/company/synthex-engineers/">LinkedIn</a> |
  <a href="mailto:synthexengineers@gmail.com">synthexengineers@gmail.com</a>
</div>