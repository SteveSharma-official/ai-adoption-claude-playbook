# AI Adoption Playbook: Claude Enterprise Labs

Hands-on labs for *The Claude Enterprise Playbook* (Book 4 of the AI Adoption Playbook Series) by Steve Sharma.

The book explains why, what, when, where, who and how. These labs let you show it, build it, test it and validate it, using a fictional organisation (Wattlemere Group, an Australian enterprise putting Claude on deep, document-heavy work across legal, engineering, health and public-sector divisions) and synthetic data only. No lab needs an Anthropic account or API key on its default path. Every lab ends in an evidence pack you could hand to a reviewer.

> Repository: github.com/SteveSharma-official/ai-adoption-claude-playbook
> Part of the AI Adoption Playbooks series: github.com/SteveSharma-official/ai-adoption-playbooks (series standards, and every book's lab repository as a submodule).

## The learning journey
READ (the chapter) > UNDERSTAND (the concept) > DESIGN > BUILD > TEST > SECURE > GOVERN > VALIDATE > APPLY > SCALE

Every lab follows the same proof sequence: build it, **break it safely**, observe the failure, remediate, **prove the fix**, clean up.

## Quick start
```
python -m pip install -r requirements.txt
python shared/scripts/start-lab.py 0.1
cd workspace/lab-0.1 && python run.py
```
Run every lab's proof sequence from the repository root:
```
python -m pytest -q
```

## Execution paths
| Path | What it needs | Status |
|---|---|---|
| Local (default, every lab) | Python 3.11+, PyYAML, pytest. No API key, no cloud account. | LOCALLY VALIDATED (2026-12-09) |
| Live probe (optional: Labs 5.1, 6.1, 12.1, 16.1) | `requirements-live.txt`, `CLAUDE_CHANNEL` (direct, bedrock or vertex), `CLAUDE_MODEL` and the channel credential | CLOUD VALIDATION REQUIRED |

Never point a probe at production data or a production account. See docs/live-mode-and-cost.md and docs/cost-and-cleanup.md.

## Lab index
| Lab | Title | Chapter | Difficulty | Platform | Local sequence (2026-12-09) |
|---|---|---|---|---|---|
| 0.1 | [Deep-Work Starting Assessment](chapter-00/lab-01-deep-work-starting-assessment/) | 0 | 1 (Explore) | Local | Passed |
| 1.1 | [Multi-Channel Procurement Decision](chapter-01/lab-01-channel-procurement-decision/) | 1 | 1 (Explore) | Local | Passed |
| 2.1 | [Workload Portfolio Map](chapter-02/lab-01-workload-portfolio-map/) | 2 | 3 (Integrate) | Local | Passed |
| 3.1 | [Value Hypothesis and Baseline](chapter-03/lab-01-value-hypothesis-and-baseline/) | 3 | 5 (Evaluate) | Local | Passed |
| 4.1 | [Reasoning Workload Classification and Decision Ladder](chapter-04/lab-01-workload-classification-and-decision-ladder/) | 4 | 2 (Build) | Local | Passed |
| 5.1 | [Architecture Review Assistant](chapter-05/lab-01-architecture-review-assistant/) | 5 | 2 (Build) | Local + optional live probe | Passed |
| 6.1 | [Access-Controlled Knowledge Retrieval](chapter-06/lab-01-access-controlled-retrieval/) | 6 | 4 (Secure) | Local + optional live probe | Passed |
| 7.1 | [Tool-Use Agent and the Authority Gate](chapter-07/lab-01-tool-use-authority-gate/) | 7 | 4 (Secure) | Local | Passed |
| 8.1 | [Security Control Catalogue and Kill Switch](chapter-08/lab-01-security-control-catalogue-and-kill-switch/) | 8 | 4 (Secure) | Local | Passed |
| 9.1 | [Process Discovery](chapter-09/lab-01-process-discovery/) | 9 | 1 (Explore) | Local | Passed |
| 10.1 | [Design for the Wrong Answer](chapter-10/lab-01-design-for-the-wrong-answer/) | 10 | 6 (Govern) | Local | Passed |
| 11.1 | [Pilot Charter and the Day 90 Gate](chapter-11/lab-01-pilot-charter-and-day-90-gate/) | 11 | 6 (Govern) | Local | Passed |
| 12.1 | [Evaluation Harness and Production Gate](chapter-12/lab-01-evaluation-harness-and-production-gate/) | 12 | 5 (Evaluate) | Local + optional live probe | Passed |
| 13.1 | [Financial Services Regulator Gate](chapter-13/lab-01-fs-regulator-gate/) | 13 | 6 (Govern) | Local | Passed |
| 14.1 | [Clinical Authority Line](chapter-14/lab-01-clinical-authority-line/) | 14 | 6 (Govern) | Local | Passed |
| 15.1 | [Citizen Impact and Transparency Record](chapter-15/lab-01-citizen-impact-and-transparency-record/) | 15 | 6 (Govern) | Local | Passed |
| 16.1 | [Secure Code Merge Gate](chapter-16/lab-01-secure-code-merge-gate/) | 16 | 4 (Secure) | Local + optional live probe | Passed |
| 17.1 | [Operating Model Tabletop](chapter-17/lab-01-operating-model-tabletop/) | 17 | 7 (Deploy) | Local | Passed |
| 18.1 | [Portfolio Prioritisation and Executive Dashboard](chapter-18/lab-01-portfolio-prioritisation-and-dashboard/) | 18 | 8 (Scale) | Local | Passed |
| Capstone | [Claude Adoption Decision Brief](capstone/claude-adoption-decision-brief/) | 1 to 18 | 8 (Scale) | Local | Passed |

## How a lab is built
```
chapter-07/lab-01-tool-use-authority-gate/
  README.md        the lab, in the series' standard sections
  lab.json         id, title, expected starter status
  starter/         config.yaml + run.py (your working copy)
  solution/        patch-10-solution.yaml (the reference fix) + REMOVE.txt (removes the break patch)
  lab-changes/     patch-20-break.yaml (break it safely, INTENTIONALLY INSECURE)
```
Patches are merged over `config.yaml` in name order, so every change in the proof sequence is a small file you can read.

## Repository map
| Folder | Purpose |
|---|---|
| `chapter-NN/` | Labs for each chapter (Lab N.N in the book is `chapter-NN/lab-NN-*`) |
| `capstone/claude-adoption-decision-brief/` | The board-ready decision brief that brings the labs together |
| `shared/playbook/` | The engine: `core.py` (config, patches, runner), `labs_a.py` (Chapters 0 to 8), `labs_b.py` (9 to 18 and capstone), `common.py` (series evidence format), `live.py` (optional live client) |
| `shared/datasets/wattlemere/` | Synthetic Wattlemere Group documents, fixtures, gold set and pull requests |
| `shared/scripts/` | `start-lab.py` (workspace and overlays), `live_probe.py` (optional live runs) |
| `governance/` | Templates used in the book: authority matrix, agent register, RACI, threshold table, transparency note |
| `docs/` | Getting started, live mode and cost, cost and cleanup, terminology, validation status, troubleshooting |
| `tests/` | The proof sequence test for every lab, plus a check that each break fails for its named reason |

## Validation status
Local proof sequence: **20 of 20 labs passed** on 2026-12-09 (Linux container, Python 3.13.18, pytest 8.4.2, PyYAML 6.0.3), and every break-it-safely overlay failed for the rule its README names. The optional live probes and the GitHub Actions workflow have not been executed.
See docs/validation-status.md. A status is never raised without a recorded run.

## Licence and safety
MIT licence. Synthetic data only. Wattlemere Group and every person, file and identity in the datasets are fictional.
Product names change: Appendix N of the book and docs/terminology.md record the names current at 2026-12-09. This repository is independent and is not sponsored or endorsed by Anthropic, Amazon, Google or Microsoft.
