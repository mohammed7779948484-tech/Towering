# Business consulting pipeline — Towering Structure

Status: foundation and Stage 01 only; no business findings or approvals yet.
Purpose: evaluate an existing maintenance and contracting business, not prove a predetermined growth thesis. Study findings must be validated before resources are committed.

## Route
| Stage | Scope | Status |
|---|---|---|
| 01 | [Business discovery and diagnosis](stages/01_discovery/CONTEXT.md) | Prepared for testing and owner intake |
| 02 | Market feasibility | Not implemented |
| 03 | Technical feasibility | Not implemented |
| 04 | Operational feasibility | Not implemented |
| 05 | Financial feasibility | Not implemented |
| 06 | Legal and regulatory feasibility | Not implemented |
| 07 | Risk and sensitivity | Not implemented |
| 08 | Commercial validation | Not implemented |
| 09 | Execution and performance | Not implemented |

Begin with [repository instructions](../../AGENTS.md). Read [skill routing and provenance](skills.lock.md), then the active stage contract. Do not load every skill or knowledge record. For Claude Code use the skill directories under the repository's .claude/skills/. Other agents, including Codex, may read the same instructions explicitly via this contract; native auto-discovery on other hosts has not been configured or tested.

## Governance
- Stage contracts define inputs, evidence, process, outputs and gate. Keep the company knowledge shelves as the home of durable company facts. Do not silently revise them during a study.
- Keep source records, claims, assumptions, hypotheses, conflicts and approvals separate. A published offering or registered activity is not proof of operational capacity. No inferred VAT treatment, staffing, sales, liquidity, portfolio or performance.
- No customer/employee contact, purchase, publication, ad changes, external data transfer or new commitment without separate authorization. The owner approves decisions, not the agent.
- Keep raw accounts, payroll, customer lists, personal details, contracts and source documents in authorized restricted storage outside Git (or local ignored _private/). Only redacted aggregates and explicitly approved sanitized artifacts enter Git. Do not place credentials or sensitive information in prompts or logs.
- On a resumed run, read its stage state, open gaps and review log; use stable IDs; append new evidence and record superseded claims. Do not regenerate approved outputs or remove conflicts without recorded resolution.
- Later-stage drafts can be prepared when authorized, but cannot be treated as established results. A blocked discovery stage requires a decision on its material data gaps.

## Verification
The deterministic bundle validator checks record integrity and approval conditions, not factual truth. The [model evaluation protocol](stages/01_discovery/evals/CASES.md) is a separate acceptance activity; do not mark it passed merely because structural checks passed.

Record phase decisions and redacted deliverables in the active stage output folder; follow its [output policy](stages/01_discovery/output/README.md).
