# Stage 01 — Business discovery and diagnosis

Purpose: establish a trustworthy current-state baseline, identify the decision-critical unknowns and competing explanations, and hand off a scoped research brief for later feasibility work. Not a market sizing exercise or forecast.

## Inputs
- Reference: [company profile](../../../../company/profile.md), [service catalog](../../../../services/_index.md), [registration](../../../../registration/CONTEXT.md), [known conflicts and gaps](../../../../sources/conflicts-and-gaps.md), and [source register](../../../../sources/register.md). Load relevant records only.
- [Knowledge map](knowledge-map.md), [evidence protocol](evidence-protocol.md), and [pipeline scope](../../CONTEXT.md).
- Owner interview and authorized financial/operational evidence, collected using the templates. Real data is not currently available in this stage output. Keep sensitive originals outside Git.
- Selected skills in [skill lock](../../skills.lock.md).

## Process
| Step | Action | Output |
|---|---|---|
| 1 | Align decision, horizon, constraints, roles and scope | Charter draft |
| 2 | Reuse existing knowledge and map gaps | Evidence inventory |
| 3 | Request prioritized data; conduct authorized interviews | Request log and interview summary |
| 4 | Normalize period, units, entity, source type; reconcile | Evidence and conflict register |
| 5 | Build current-state analysis and competing hypotheses | Diagnosis with test plan |
| 6 | Review separately; correct material findings | QA report and bundle |
| 7 | Obtain owner gate decision; hand off scope and gaps | Decision record and next-stage brief |

If data is unavailable, generate only a gap inventory, provisional hypotheses and required tests. Never invent a baseline. Keep urgent liquidity/obligation questions separate from long-term market research. Do not recommend continuing or closing the business solely from missing evidence.

## Outputs
Use the [output policy](output/README.md). Draft the charter, prioritized data request, interview summary, evidence/conflicts, diagnosis, review, and gate record. Templates:
- [Charter](templates/charter.md)
- [Owner interview (Arabic)](templates/owner-interview.ar.md)
- [Data request](templates/data-request.md)
- [Diagnosis](templates/diagnosis.md)
- [Review](templates/review.md)
- [Bundle schema example](templates/discovery.example.json)

## Gate
- Draft: intake or diagnosis still in progress; no approval.
- Ready for review: deliverable version exists and evidence limitations are explicitly documented.
- Approved: separate reviewer passed; owner authorized the version; no blocking gaps remain; critical datasets D-01, D-02 and D-03 have inspected supporting records and are explicitly reconciled.
- Conditional: separate reviewer and owner accept explicit bounded non-P0 conditions and restrictions; no unresolved P0 or open blocking gap; the same critical dataset checks apply.
- Blocked: material missing/conflicting evidence or failed review. No substantive downstream investment decision may be represented as approved.

The deterministic check validates IDs, evidence links and gate conditions: run node on [validator](scripts/check-discovery.mjs) with --self-test or a sanitized bundle path. The [evaluation cases](evals/CASES.md) must separately be executed with the target agent before production use. Do not mark an evaluation complete until actual outputs are reviewed.
