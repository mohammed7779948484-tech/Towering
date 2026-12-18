---
name: towering-consulting-orchestrator
description: Coordinate Towering Structure's feasibility and strategic development engagement, route discovery work, manage evidence, review gates and resume state. Use when asked to start, continue, scope, review or execute a phase of the Towering business feasibility study.
---
# Towering consulting orchestrator

Read [AGENTS](../../../AGENTS.md), then [pipeline contract](../../../pipelines/01_business-consulting/CONTEXT.md). Start from the user's current phase. Do not reopen approved decisions without material new evidence. Stage 01 is the only implemented stage.

1. Identify the decision, scope, sponsor and constraints. State what can be done now; separate draft from approval.
2. Read the stage contract and its output state if present. Use the relevant company shelf and existing conflict IDs; don't recreate company knowledge.
3. For intake and diagnosis load the local [discovery skill](../towering-business-discovery/SKILL.md), then use only the upstream specialist needed (see the [lock](../../../pipelines/01_business-consulting/skills.lock.md)). Do not launch a market study or a financial forecast before the required discovery evidence.
4. Separate evidence collection, causal hypotheses, and recommendations. Keep uncertainties visible. Check scope, authorization and data sensitivity before external actions.
5. Require a separate review step using [independent review](../consulting-independent-review/SKILL.md). If a separate reviewer is unavailable, explicitly label a same-agent review as self-review; it cannot certify independence.
6. Record a proposed gate outcome and required evidence, then obtain the real decision owner's approval. Do not manufacture approvals, dates, results or signatures.
7. Hand off only approved, sanitized outputs or clearly labeled drafts. Preserve state for resumption.

The user can work in Arabic; use Arabic for management-facing deliverables and stable English IDs/field names for structured records. Do not introduce extra reporting for its own sake.
