# Security Policy

## Supported Versions

Only the `2.x` release series receives active security patches and maintenance updates.

| Version | Supported |
| :--- | :--- |
| `2.x` | Yes |
| `1.x` | No |

## Reporting a Vulnerability

Please do NOT open public GitHub issues for suspected security vulnerabilities.

Report security issues privately through one of these channels:

1. **GitHub Security Advisories (preferred):** Open a private advisory at `https://github.com/synthexengineers/multi-agent-panel-auditor/security/advisories/new`.
2. **Email:** Send an encrypted or plain-text report to `synthexengineers@gmail.com` with the subject `[SECURITY] multi-agent-panel-auditor`.

Include the following details when possible:

- Description of the vulnerability and affected file paths or script entry points.
- Minimal steps to reproduce or proof-of-concept input.
- Potential impact (for example, path traversal, arbitrary file write, code execution, or prompt injection in skill templates).

## Response SLA

- **Acknowledgement:** Within **48 hours** of receipt.
- **Triage & Assessment:** Initial severity assessment and reproduction confirmation within **5 business days**.
- **Remediation & Disclosure:** Coordinated fix release and public advisory once a patch is verified.

## Security Design Constraints

- All scripts in `scripts/` use Python 3.10+ standard library only, with zero external runtime dependencies.
- File I/O explicitly enforces `encoding="utf-8"` and safe path handling.
- No secrets, API keys, or credentials are stored or processed by this repository.
