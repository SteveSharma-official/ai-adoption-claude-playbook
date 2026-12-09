# Classification (synthetic worked example)

## Tasks

| ID | Task | Reasoning | Context | Cost of error | Rung |
|---|---|---|---|---|---|
| T01 | Supplier contract clause extraction | Extraction | Long | High | Configure |
| T02 | Meeting minutes summary | Synthesis | Short | Low | Buy |
| T03 | Code review against secure coding standard | Analysis | Very long | High | Configure |
| T04 | Policy analysis and briefing | Synthesis | Long | Medium | Configure |
| T05 | Architecture document review pipeline | Analysis | Long | Medium | Integrate |
| T06 | Contract record update after review | Extraction | Medium | Medium | Build |
| T07 | Sign or negotiate recommendation | Judgement | Long | High | Human (AI may prepare inputs only) |
| T08 | Email drafting for internal updates | Synthesis | Short | Low | Buy |
| T09 | Regulatory change impact analysis | Analysis | Very long | High | Configure |
| T10 | Incident ticket triage and routing | Extraction | Short | Medium | Build |

## Decision Tree

1. Judgement stays human; AI may prepare inputs.
2. Needs to take actions through tools: Build.
3. Needs enterprise systems or volume pipelines: Integrate.
4. Long context or a knowledge base: Configure.
5. Otherwise: Buy.
Host does not apply to Claude in this book.

## First Use Case

T01 (Supplier contract clause extraction): Configure. Reason: extraction work over long documents with a checkable output; the rung is the lowest that safely meets the need.
