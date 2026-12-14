# Security Policy

Thank you for helping keep **one-chat-api** and its users safe.

> [!NOTE]
> **one-chat-api** is an **unofficial**, community-maintained library and is not affiliated with OneChat or INET. This security policy applies only to this Python client library, not to the OneChat platform or its API services.

---

## Supported Versions

We actively provide security updates for the latest minor release on PyPI:

| Version | Supported |
| ------- | --------- |
| 0.5.x   | ✅ Yes    |
| < 0.5.0 | ❌ No     |

---

## Reporting a Vulnerability

If you discover a security vulnerability in **one-chat-api**, **please do not open a public GitHub issue**.

Instead, report it privately through one of the following channels:

1. **GitHub Security Advisories (Preferred):** Use the [Report a vulnerability](https://github.com/xnewz/one-chat-api/security/advisories/new) form on GitHub.
2. **Email:** Send details to `contact@pargorn.com`.

### What to Include

To help us investigate and resolve the issue quickly, please include:

- A clear description of the vulnerability and its potential impact.
- Steps to reproduce or a minimal proof-of-concept.
- The affected version(s) of `one-chat-api` and Python.
- Any suggested fix or mitigation, if you have one.

### Response Timeline

- **Acknowledgment:** We will acknowledge receipt of your report within **72 hours**.
- **Assessment & Fix:** We will investigate the issue, keep you updated on progress, and prepare a patch.
- **Disclosure:** Once a fix is released, we will coordinate public disclosure and credit you (if you wish).

---

## Security Best Practices for Users

- **Protect your tokens:** Never hardcode your OneChat Bearer token (`authorization_token`) in source code or commit it to version control. Use environment variables or a secret manager instead.
- **Keep dependencies updated:** Regularly update `one-chat-api` and `requests` to receive the latest security fixes.
