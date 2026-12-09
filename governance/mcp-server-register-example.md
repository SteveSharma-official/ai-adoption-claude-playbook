# Approved MCP Server Register (synthetic)

## Servers

| Server | Owner | Purpose | Tools | Blast radius | Authentication | Review date |
|---|---|---|---|---|---|---|
| dms-readonly | Records Manager (synthetic) | Read contracts from the document management system | read_contract, draft_redline | Low | Per-agent service identity, read-only scope | 2027-03-31 |
| clm-writer | Contract Operations Lead (synthetic) | Update contract lifecycle records | update_contract_record | Medium | Per-agent identity, field-level scope | 2027-03-31 |
| mail-gateway | Messaging Platform Owner (synthetic) | Send email on behalf of the legal team | send_email | High | Per-agent identity, send-as restricted | 2027-01-31 |

## Review

Every server has an owner, a blast radius and a review date. A server without a register entry is disconnected.
