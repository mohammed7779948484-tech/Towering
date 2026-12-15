# Reusable findings from closed campaigns

## Inputs

- Working: `../campaigns/{slug}/closure.md` and the selected private cycle's `../campaigns/{slug}/post-launch/closures/{cycle}/lesson.md`.
- Reference: [lesson template](../_templates/lesson.md) and [approved findings](_index.md).

## Process

1. Review the final audit and sales outcomes. Keep one focused lesson per cycle. Skip publication if evidence is inadequate. Write a short finding, scope, evidence summary and proposed test in the private lesson.md. Use one topic from the template. Keep conflicting evidence and limitations visible.
2. Remove IDs, customer information, amounts, names, raw queries with personal details, URLs and confidential operational data. A human reads all four fields and sets approved_for_sharing to true. Pattern checks cannot replace that review.
3. Run `python pipelines/google-ads/_tools/ads.py learn SLUG c001` with the actual cycle ID. This creates a repository-ready local file. It does not contact a platform. Review the Git diff before sharing. Correct an existing lesson via a reviewed edit. For a withdrawn lesson remove the public file through review and rerun `ads.py index`.
4. For a new brief, research or optimization, filter the index by service and topic. Open just the relevant findings, verify geography, timing, intent and offer, then cite the record and propose a test. Never transfer a prior bid, claim or exclusion automatically.

## Outputs

One sanitized `{slug}-{cycle}.md` per accepted lesson, linked to the source record and listed in [_index.md](_index.md). A restored campaign keeps its lessons.

## Check

Check that the index resolves the service, campaign and cycle. Verify redaction and recency before reuse. If no finding applies, continue with current service evidence.
