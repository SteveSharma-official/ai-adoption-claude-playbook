# Security Policy

## Synthetic data only
This repository must never contain real tenant exports, personal information, credentials, tokens or customer, contract, clinical or code data. Wattlemere Group is fictional. Never commit an Anthropic API key or cloud credential.

## Intentionally insecure material
Files under `lab-changes/` marked INTENTIONALLY INSECURE exist to be detected by the lab. The datasets also include `shared/datasets/wattlemere/adversarial_contract.md` (a hidden prompt injection) and `pull_requests/PR-101.diff`, `PR-102.diff` and `PR-104.diff` (unsafe code, an injection comment and a fake, non-working key string). Do not copy any of this material into a real environment.

## Optional live probes
Labs 5.1, 6.1, 12.1 and 16.1 include an optional live probe. Use a sandbox account with a spend limit, follow docs/live-mode-and-cost.md, and keep keys in environment variables or a secrets manager.

## Reporting a vulnerability
Report suspected vulnerabilities in the lab code privately through GitHub's private vulnerability reporting for this repository. Do not open a public issue for a vulnerability.
