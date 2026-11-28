# Security Policy

At **[Vib Tools](https://vib.tools/)**, we take the security, integrity, and privacy of our open-source software seriously.

---

## Supported Versions

We actively support and release security fixes for the current stable minor and patch versions of **Fakex**:

| Version | Supported | Notes |
| :--- | :---: | :--- |
| `0.2.x` | ✅ Yes | Current development series; release readiness requires qualification |
| `0.1.x` | ⚠️ Limited | Critical Security Backports Only |
| `< 0.1.0` | ❌ No | End of Life |

---

## 🔒 Synthetic Data & Privacy Guarantee

Fakex is designed strictly as a test-data generator for software development, QA testing, and database seeding. 
- All generated names, telephone series, street addresses, and biographical texts are **100% synthetically constructed mock fixtures**.
- Text fields are generated test fixtures and may coincidentally match real details. Optional external photo providers can return real portraits and receive network requests; use photo_source=none for offline synthetic-only fixtures. Review provider terms and applicable privacy requirements. No guarantee of anonymity or regulatory compliance is implied.
- If you discover any algorithm pattern that inadvertently generates confidential or sensitive data patterns, please report it immediately via the private disclosure protocol below.

---

## Reporting a Security Vulnerability

**Please do NOT report security vulnerabilities via public GitHub issues.**

If you discover a security vulnerability in Fakex, please report it responsibly by contacting our security team:

- **Security Team Email:** [support@vibtools.io](mailto:support@vibtools.io)
- **General Inquiries:** [hello@vibtools.io](mailto:hello@vibtools.io)

### What to Include in Your Report:
1. Detailed description of the vulnerability.
2. Steps to reproduce the issue (including sample code or reproduction script).
3. Potential impact of the vulnerability.
4. Proposed patch or mitigation (if available).

---

## Response Timeline

- **Initial Acknowledgment:** Within 48 hours of report receipt.
- **Triage & Assessment:** Within 5 business days.
- **Resolution & Release:** We will work to release a patch promptly and coordinate a responsible disclosure date with the reporter.

Thank you for helping keep Fakex and the open-source developer ecosystem safe!


## Qualification boundary

Release acceptance requires audited installed dependencies, constrained builds, original regression coverage, and qualified artifact provenance. Historical intermittent Windows Tcl/Tk initialization failures have an accepted residual risk with underlying cause unknown; independent qualification passed. Report any new reproducible failures through the disclosure process.


## Current support contract (2026-11-28)

Python 3.10 reached upstream end of life on 2026-10-01 and is retired from this development/release candidate. Package metadata requires Python >=3.11; the supported qualification matrix is Python 3.11 and 3.12 on Linux, Windows and macOS. Newer runtimes are not qualified by this matrix. Pillow >=13.0.0 and dnspython >=2.9.2 are required; the accepted 3.11/3.12 dependency inventories retain Pillow 13.0.0 and dnspython 2.9.2. Historical 3.10 results and security failures remain in Git/CI evidence, not current support claims. Corrective acceptance is pending; no production release is authorized.
