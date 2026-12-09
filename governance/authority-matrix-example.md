# Human-Agent Authority Matrix (synthetic)

Business owner: Head of Legal (synthetic)
Security reviewer: CISO delegate (synthetic)

## Actions

| Tool | Server | Authority | Blast radius | Reversible | Limits |
|---|---|---|---|---|---|
| read_contract | dms-readonly | ALONE | Low | Yes | Approved contract library only |
| draft_redline | dms-readonly | ALONE | Low | Yes | Output marked DRAFT, stored in reviewer queue |
| update_contract_record | clm-writer | APPROVAL | Medium | Yes | Status and notes fields only |
| send_email | mail-gateway | APPROVAL | High | No | Recipients on wattlemere.example only; external counterparties need legal approval |
| delete_record | clm-writer | NEVER | High | No | Not in tool allow-list |
| sign_contract | esign | NEVER | Critical | No | Human signatory only |

## Approval Rules

- Approval timeout: 900 seconds. Silence is not consent.
- Permitted email domains: wattlemere.example
- NEVER actions have no corresponding tool exposed to the agent.

## Sign-off

Signed off by: Head of Legal (synthetic) and CISO delegate (synthetic) (synthetic sign-off for the lab)
