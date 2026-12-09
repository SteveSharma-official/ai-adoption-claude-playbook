# Security Policy

## Synthetic data only
This repository must never contain real tenant exports, personal information, credentials, tokens or customer, contract, clinical or code data. Wattlemere Group is fictional. Never commit an Anthropic API key, cloud credential or admin key.

## Intentionally insecure material
These files exist to be detected by the labs and must never be copied into a real environment:
- `labs/04-secure/ch07-tool-use-agent/fixtures/adversarial_contract.md` (hidden prompt injection)
- `labs/04-secure/ch16-secure-code-review/fixtures/pull_requests/PR-101.diff`, `PR-102.diff` and `PR-104.diff` (unsafe code, an injection comment and a fake, non-working key string)

## Optional live paths
Live mode sends synthetic inputs to the channel you configure. Use a sandbox account with a spend limit and follow docs/live-mode-and-cost.md.

## Reporting a vulnerability
Report suspected vulnerabilities in the lab code privately through GitHub's private vulnerability reporting for this repository. Do not open a public issue for a vulnerability.
