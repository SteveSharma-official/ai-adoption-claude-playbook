# Channel Decision Record (synthetic worked example)

## Context

Architecture review assistant for the engineering group of Wattlemere Group (fictional). The pilot needs a channel before any data is sent.

## Procurement Facts

Existing Azure enterprise enrolment; AWS used by one division; no Anthropic agreement.

## Security Facts

Microsoft Entra ID is primary; Sentinel is the SIEM; Defender for Cloud in use.

## Legal Facts

Architecture documents may contain customer system details; legal requires Australian processing unless a documented exception is approved.

## Channel Comparison

| Dimension | Direct | Amazon Bedrock | Google Cloud | Microsoft Foundry |
|---|---|---|---|---|
| Contract | New Anthropic agreement | Divisional AWS agreement | None | Existing enrolment (confirm SKU) |
| Data path | Anthropic | Customer AWS account | Not assessed in depth | Azure billing; inference location to verify |
| Identity | SSO to Entra | IAM, new federation | Not in use | Entra native |
| Logging | Export to Sentinel | CloudTrail, new connector | Not in use | Native to Sentinel |
| Residency | Workspace and inference geo settings | Australian inference profile | Region selection | Verify deployment type |
| Support | Anthropic | AWS | Google | Microsoft |

## Decision

Decision: Microsoft Foundry for the pilot, conditional on written confirmation of where inference runs; Amazon Bedrock with the Australian profile is the fallback.

## Rationale

Identity and logging are native, procurement is covered, and the residency condition is explicit rather than assumed.

## Positioning

One of several: Claude for deep-work review; Copilot remains the productivity default.

## Sign-off

Signed off by: Procurement Lead, CISO delegate and Head of Legal (synthetic)
