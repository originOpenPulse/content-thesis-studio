# Security Policy

## Reporting Issues

If you find a security or safety issue, please open a private report if the hosting platform supports it, or contact the maintainers directly.

Do not publicly post exploit details involving:

- Credential leakage.
- Platform account automation abuse.
- Prompt injection that causes unsafe publishing behavior.
- Instructions that bypass human review for sensitive content.

## Scope

This repository currently contains Markdown-based skill instructions and templates. It does not include production account integrations or credential handling.

Future integrations should follow these rules:

- Never commit API keys, cookies, tokens, or session files.
- Use environment variables or secret managers.
- Keep final publishing actions behind explicit human confirmation.
- Log sources and generated content, but avoid logging private account credentials.

## Safety-Sensitive Content

Generated commentary may involve finance, employment, companies, policy, or public events. Treat these as high-risk content areas:

- Require source links.
- Mark uncertainty clearly.
- Avoid claims that cannot be verified.
- Avoid legal, medical, financial, or investment advice unless reviewed by qualified professionals.

