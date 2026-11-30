[English](README.md) | [Espanol](README.es.md)

![Multi-Agent Panel Auditor by Synthex](assets/banner.svg)

[![CI](https://github.com/synthexengineers/multi-agent-panel-auditor/actions/workflows/ci.yml/badge.svg)](https://github.com/synthexengineers/multi-agent-panel-auditor/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-E0F9B5.svg)](LICENSE)
[![Agent Skills Standard](https://img.shields.io/badge/Agent_Skills-2.0.0-1A1A1A.svg)](SKILL.md)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](pyproject.toml)
[![Built by Synthex](https://img.shields.io/badge/Built_by-Synthex_Engineers-111111.svg)](https://synthex-engineers.netlify.app)

**Auditoria adversarial multi-perspectiva para productos, arquitecturas, codigo, experiencia de usuario y precios.**

---

## Por Que las Revisiones con un Solo Agente Generan Falsa Confianza

Pedir a un unico asistente de inteligencia artificial que revise la especificacion de un producto minimo viable, una pagina de precios, una solicitud de cambios o una arquitectura suele producir elogios complacientes y criticas superficiales. Una unica ventana de contexto mezcla roles opuestos, se ancla de inmediato en tu tarifa propuesta y pasa por alto los costes reales de migracion.

**Multi-Agent Panel Auditor** sustituye la revision optimista desde un solo punto de vista por un panel estructurado y cognitivamente aislado de **4 a 12+ perfiles escepticos**:

- **Cero Complacencia:** Aplica las reglas anti-complacencia de *The Mom Test* para que cada revisor busque bloqueos operativos reales, friccion de cambio y limites de presupuesto.
- **Evaluacion Ciega Anti-Anclaje:** Los evaluadores estiman la disposicion a pagar mediante el medidor de sensibilidad al precio de **Van Westendorp** *antes* de conocer tus tarifas propuestas.
- **Anclaje Obligatorio en Evidencias:** Cada bloqueo critico reportado debe citar una referencia exacta `archivo:linea` o la etiqueta `MISSING_ARTIFACT:<ruta>`.
- **Calculo Determinista:** Scripts exclusivos en biblioteca estandar de Python 3.10+ calculan promedios del panel, agrupaciones de convergencia, polarizacion e intersecciones Van Westendorp sin depender de aritmetica probabilistica.
- **Puerta de Falsacion Empirica:** Cada auditoria concluye con experimentos minimos verificables ante usuarios o sistemas reales antes de construir o lanzar.

---

## Arquitectura Blind-First en 5 Fases

```mermaid
flowchart TD
    P1["Fase 1: Alcance, Modo y Panel Heterogeneo"] --> P2["Fase 2: Aislamiento Cognitivo y Protocolo Ciego"]
    P2 --> P3["Fase 3: Despacho Paralelo Multiplataforma"]
    P3 -->|"Ronda 1 Fichas + JSON"| P4["Fase 4: Sintesis Determinista y Van Westendorp"]
    P2 -.->|"Ronda 2 Opcional: Revelacion de Precio o Debate"| P3
    P4 --> P5["Fase 5: Informe Consolidado, Falsacion y Puerta de Calidad"]
```

1. **Alcance y Diseno del Panel:** Delimita los artefactos objetivo, selecciona uno de los 6 arquetipos y equilibra los 5 grupos canonicos `archetype_group` (`decision_maker`, `operator`, `incumbent`, `manual`, `edge_case`).
2. **Aislamiento Cognitivo y Evaluacion Ciega:** Ejecuta la Ronda 1 sin visibilidad entre pares y omitiendo documentos de tarifas para evitar sesgo de anclaje.
3. **Despacho Paralelo Multiplataforma:** Lanza subagentes aislados en un unico turno sobre Antigravity, Claude Code, Codex, OpenCode, Cursor, Windsurf o Gemini CLI.
4. **Agregacion Determinista:** Ejecuta `synthesize_panel.py` y `van_westendorp.py` sobre los resultados JSON para obtener metricas exactas.
5. **Informe Consolidado y Puerta de Calidad:** Redacta el informe de 9 secciones, define la matriz de falsacion empirica y valida la salida con `validate_skill_and_report.py`.

---

## Modos de Calibracion

| Modo | Tamano del Panel | Rondas | Uso Recomendado |
| :--- | :--- | :--- | :--- |
| **Quick** | 4 perfiles | 1 ronda | Validacion rapida de cambios acotados, textos principales o propuestas tecnicas breves |
| **Standard** | 6-8 perfiles | 1 ronda (+ revelacion de precio si aplica) | Modo por defecto para productos minimos viables, auditorias de API/seguridad, flujos de conversion y ofertas B2B |
| **Deep** | 10-12+ perfiles | 1 primaria + Ronda 2 opcional de debate adversarial | Lanzamientos criticos, tarifas empresariales, reescrituras de arquitectura y pivotes comerciales |

---

## Catalogo de 6 Arquetipos por Dominio

| Codigo | Arquetipo | Artefactos Principales Auditados | Modo Por Defecto |
| :--- | :--- | :--- | :--- |
| **A** | **Producto, MVP y Precios** | Especificaciones, prototipos y tarifas bajo evaluacion ciega | Standard (8) |
| **B** | **Arquitectura de Software, APIs y Seguridad** | Disenos tecnicos, OpenAPI, esquemas de datos, infraestructura y servicios | Standard (6-8) |
| **C** | **Experiencia de Usuario y Conversion** | Paginas de aterrizaje, flujos de alta, prototipos y textos comerciales | Standard (6) |
| **D** | **Propuestas Comerciales y Documentos Tecnicos** | Presupuestos, alcances de proyecto, desgloses de horas y memorias tecnicas | Standard (6) |
| **E** | **Revision Adversarial de Codigo y Cambios** | Diferencias de codigo, descripciones de cambios, pruebas y migraciones | Quick (4) |
| **F** | **Salida a Mercado y Posicionamiento** | Propuesta de valor, perfil de cliente ideal, argumentarios y mensajeria | Standard (6-8) |

Consulta [references/panel-archetypes.md](references/panel-archetypes.md) para ver las tablas de calibracion y las parejas de debate profundo.

---

## Instalacion

### Instalacion Rapida mediante CLI

```bash
npx skills add synthexengineers/multi-agent-panel-auditor
```

### Instalacion Manual por Plataforma

Copia o clona este repositorio en el directorio de skills de tu entorno (consulta [references/platform-adapters.md](references/platform-adapters.md) para ver las plantillas de ejecucion):

- **Antigravity:**
  Copia la carpeta a `.agents/skills/multi-agent-panel-auditor/` en tu espacio de trabajo o a `~/.gemini/config/skills/multi-agent-panel-auditor/` de forma global. Utiliza llamadas paralelas `invoke_subagent` en un unico turno con `TypeName: "research"` y `Model: "inherit"`.
- **Claude Code:**
  Copia la carpeta a `.claude/skills/multi-agent-panel-auditor/` en el proyecto o a `~/.claude/skills/multi-agent-panel-auditor/` a nivel global. Utiliza llamadas paralelas `Agent` o `Task` en el mismo turno.
- **Codex / OpenCode:**
  Copia la carpeta a `.agents/skills/multi-agent-panel-auditor/` o `~/.codex/skills/multi-agent-panel-auditor/`. Admite trabajadores paralelos nativos o ejecucion aislada mediante `codex exec --sandbox read-only`.
- **Cursor / Windsurf / Gemini CLI:**
  Ubica la skill en `.cursor/skills/`, `.windsurf/skills/` o `.gemini/skills/multi-agent-panel-auditor/`. Admite subagentes paralelos, sesiones aisladas con `@file` o procesos `gemini -p` en paralelo.

---

## Scripts Deterministas por Linea de Comandos

Todos los scripts en `scripts/` utilizan **exclusivamente la biblioteca estandar de Python 3.10+**, sin dependencias externas en ejecucion.

### 1. Calculo Van Westendorp (`van_westendorp.py`)

```bash
# Calcular PMC, OPP, IDP, PME y APR en formato JSON
python scripts/van_westendorp.py --input pricing_input.json --format json

# Generar tabla resumen de precios en Markdown
python scripts/van_westendorp.py --input pricing_input.json --format markdown
```

### 2. Motor de Sintesis del Panel (`synthesize_panel.py`)

```bash
# Calcular estadisticas de puntuacion, veredictos, convergencia y cobertura de evidencias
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

# Emitir resultado de validacion en formato JSON
python scripts/validate_skill_and_report.py --skill . --report examples/sample-audit-report.md --json
```

---

## Informe de Ejemplo

Revisa un informe completo generado de principio a fin con este flujo en [examples/sample-audit-report.md](examples/sample-audit-report.md).

---

## Estructura del Repositorio

```text
multi-agent-panel-auditor/
|-- SKILL.md                         # Especificacion principal de 5 fases
|-- references/
|   |-- panel-archetypes.md          # 6 arquetipos, tablas de calibracion y parejas de debate
|   |-- prompts-and-schemas.md       # Prompts anti-complacencia y contratos JSON/Markdown
|   `-- platform-adapters.md         # Adaptadores de orquestacion paralela multiplataforma
|-- scripts/
|   |-- van_westendorp.py            # Motor determinista Van Westendorp PSM
|   |-- synthesize_panel.py          # Agregacion del panel, convergencia y evidencias
|   `-- validate_skill_and_report.py # Puerta de calidad de skill e informes
|-- examples/
|   `-- sample-audit-report.md       # Informe de referencia completo
|-- tests/                           # Bateria pytest y cobertura estandar (>= 80% obligatorio)
|-- assets/banner.svg                # Banner oficial bajo identidad Synthex Refined Tech
|-- AGENTS.md                        # Memoria de gobernanza del repositorio
`-- .github/workflows/ci.yml         # Integracion continua en Python 3.10-3.13
```

---

## Contribuciones y Gobernanza

- Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para conocer los requisitos de desarrollo guiado por pruebas con cobertura minima del 80%, convencion de commits y comandos de verificacion local.
- Revisa [SECURITY.md](SECURITY.md) para reportar vulnerabilidades de forma privada con compromiso de respuesta inicial en 48 horas.
- La participacion se rige por [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
- Distribuido bajo [Licencia MIT](LICENSE).

---

<div align="center">
  <strong>Desarrollado por <a href="https://synthex-engineers.netlify.app">Synthex Engineers</a></strong><br/>
  Autor: <a href="https://github.com/mininh1206">Daniel Marchena Jimenez</a> |
  <a href="https://github.com/synthexengineers">GitHub</a> |
  <a href="https://www.linkedin.com/company/synthex-engineers/">LinkedIn</a> |
  <a href="mailto:synthexengineers@gmail.com">synthexengineers@gmail.com</a>
</div>
