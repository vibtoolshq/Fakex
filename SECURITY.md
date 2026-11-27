# Security Policy

At **[Vib Tools](https://vib.tools/)**, we take the security, integrity, and privacy of our open-source software seriously.

---

## Supported Versions

We actively support and release security fixes for the current stable minor and patch versions of **Fakex**:

| Version | Supported | Notes |
| :--- | :---: | :--- |
| `0.2.x` | ✅ Yes | Current Stable Production Release |
| `0.1.x` | ⚠️ Limited | Critical Security Backports Only |
| `< 0.1.0` | ❌ No | End of Life |

---

## 🔒 Synthetic Data & Privacy Guarantee

Fakex is designed strictly as a test-data generator for software development, QA testing, and database seeding. 
- All generated names, telephone series, street addresses, and biographical texts are **100% synthetically constructed mock fixtures**.
- Fakex does not scrape, store, or redistribute real individuals' personal identifiable information (PII).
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
