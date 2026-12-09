# AI Adoption Playbook: Claude Enterprise Labs

Companion labs for *The Claude Enterprise Playbook* (Book 4 of the AI Adoption Playbook Series) by Steve Sharma.

The book explains why, what, when, where, who and how. These labs let you show it, build it, test it and validate it, using a fictional organisation (Wattlemere Group, an Australian enterprise putting Claude on deep, document-heavy work) and synthetic data only. **No lab needs an Anthropic account or API key on its default path.** Every lab ends in an evidence pack you could hand to a reviewer.

> Repository: github.com/SteveSharma-official/ai-adoption-claude-playbook
> Part of the AI Adoption Playbooks series: github.com/SteveSharma-official/ai-adoption-playbooks

## The learning loop
READ > UNDERSTAND > DESIGN > BUILD > TEST > SECURE > VALIDATE > APPLY > SCALE

Hands-on labs follow the proof sequence: run it, **break it safely**, watch the validator catch the failure, restore it, prove it passes again.

## Quick start
```
python3 -m pip install -r requirements-dev.txt      # pytest only; the labs themselves use the standard library
cd labs/00-start-here/ch00-starting-assessment
python3 src/start.py                                 # copy the templates into lab-output/
python3 tools/validate_lab_output.py --output-dir example/   # see what a passing pack looks like
```
Run every lab's proof sequence from the repository root:
```
python3 -m pytest -q
```

## Execution paths
| Path | What it needs | Status |
|---|---|---|
| Mock (default, every lab) | Python 3.8 or later. No API key, no cloud account, nothing sent anywhere. | Locally validated (9 December 2026): 40 checks passed |
| Live (optional: Labs 05, 06, 07, 08, 12, 16) | `requirements-live.txt`, `CLAUDE_CHANNEL`, `CLAUDE_MODEL` and a credential for the direct API, Amazon Bedrock or Google Cloud | Validation required (no live log committed yet) |

Mock mode uses synthetic fixtures. It proves the pipeline runs and the controls work. It is never evidence of model quality. Read [docs/live-mode-and-cost.md](docs/live-mode-and-cost.md) before any live run, and never point a lab at production data.

## Lab index
| Lab | Title | Chapter | Type | Time | Local sequence (9 Dec 2026) |
|---|---|---|---|---|---|
| Lab 00 | [Deep-Work Starting Assessment](labs/00-start-here/ch00-starting-assessment/) | 0 | HYBRID | 90 minutes | Passed |
| Lab 01 | [Multi-Channel Procurement worksheet](labs/01-explore/ch01-channel-procurement/) | 1 | CONCEPT | 60 minutes | Passed |
| Lab 02 | [Workload portfolio map](labs/01-explore/ch02-portfolio-map/) | 2 | CONCEPT | 45 minutes | Passed |
| Lab 03 | [Value baseline worksheet](labs/01-explore/ch03-value-baseline/) | 3 | HYBRID | 45 minutes | Passed |
| Lab 04 | [Reasoning Workload Classification and Decision Ladder](labs/01-explore/ch04-workload-classification/) | 4 | HYBRID | 45 minutes | Passed |
| Lab 05 | [Architecture review assistant](labs/02-build/ch05-architecture-review-assistant/) | 5 | HANDS-ON | 60 minutes (mock) / 90 minutes (live) | Passed |
| Lab 06 | [Access-controlled knowledge retrieval](labs/03-integrate/ch06-access-control/) | 6 | HANDS-ON | 60 minutes (mock) / 90 minutes (live) | Passed |
| Lab 07 | [Tool-use agent with MCP](labs/04-secure/ch07-tool-use-agent/) | 7 | HYBRID | 90 minutes (mock) | Passed |
| Lab 08 | [Security assessment assistant](labs/04-secure/ch08-security-assessment/) | 8 | HYBRID | 90 minutes (mock) | Passed |
| Lab 09 | [Process discovery](labs/01-explore/ch09-process-discovery/) | 9 | HYBRID | 60 minutes | Passed |
| Lab 10 | [Design for the wrong answer](labs/06-govern/ch10-design-wrong-answer/) | 10 | HANDS-ON | 75 minutes | Passed |
| Lab 11 | [90-Day Pilot Planner](labs/05-evaluate/ch11-90-day-pilot/) | 11 | HYBRID | 45 minutes | Passed |
| Lab 12 | [Production gate](labs/05-evaluate/ch12-production-gate/) | 12 | HANDS-ON | 90 minutes | Passed |
| Lab 13 | [Regulator Gate](sector-labs/financial-services/ch13-regulator-gate/) | 13 | CONCEPT | 60 minutes | Passed |
| Lab 14 | [Clinical Authority](sector-labs/healthcare/ch14-clinical-authority/) | 14 | CONCEPT | 60 minutes | Passed |
| Lab 15 | [Government Citizen-Impact and Transparency Decision](sector-labs/government/ch15-citizen-impact-transparency/) | 15 | CONCEPT | 45 minutes | Passed |
| Lab 16 | [Secure code review pipeline](labs/04-secure/ch16-secure-code-review/) | 16 | HANDS-ON | 60 minutes | Passed |
| Lab 17 | [Operating Model Tabletop](labs/06-govern/ch17-operating-model/) | 17 | HYBRID | 45 minutes | Passed |
| Lab 18 | [Portfolio Prioritisation and Dashboard](labs/08-scale/ch18-portfolio/) | 18 | HYBRID | 60 minutes | Passed |
| Closing | [Decision brief self-check](assessments/closing-brief/) | Closing Brief | CONCEPT | 30 minutes | Passed |

Lab types: **CONCEPT** produces a decision artefact from a template; **HYBRID** adds a calculator, simulation or optional live step; **HANDS-ON** runs a working pipeline in mock or live mode.

## How a lab is built
```
labs/04-secure/ch07-tool-use-agent/
  README.md          what it proves, how to run it, how to break it safely
  lab.json           what the evidence pack must contain (read by the validator)
  fixtures/          synthetic inputs and clearly labelled mock responses
  src/               the pipeline, calculator or template starter
  templates/         (concept labs) the artefacts you complete
  example/           (concept labs) one fictional worked example that passes validation
  tools/validate_lab_output.py
  lab-output/        your evidence pack (git-ignored)
```
The shared engine in `shared/claude_playbook/` holds the validator and the mock/live model client. Model identifiers are read from the environment, never hard-coded, so the labs survive model changes.

## What the validator does and does not prove
It checks required files and headings, minimum content rules, named reviewers on signed decisions, and that no placeholder text, secret pattern or em dash is present. It does not judge whether your decision is right. A named human does that. Status vocabulary: [docs/status-vocabulary.md](docs/status-vocabulary.md).

## Governance templates
[governance/](governance/) holds reusable templates that match the book's appendices: authority matrix, agent register, MCP server register, threshold table, transparency note and Day 90 gate.

## Safety
Synthetic data only. Never commit keys, tenant exports or real customer, contract, clinical or code data. Files that are intentionally insecure (the adversarial contract, the injection pull request, the fake key string) exist to be detected. See [SECURITY.md](SECURITY.md).

## About
Created by Steve Sharma, Founder and Principal Cybersecurity Architect, Cybersecurity Link (the trading name of SS Network Solutions Pty Ltd), Melbourne, Australia. cybersecuritylink.com.au

This repository is independent and is not sponsored or endorsed by Anthropic, Amazon, Google or Microsoft. Claude is a trademark of Anthropic.

Licence: MIT. See [LICENSE](LICENSE).
