# Skill selection and source lock — stage 01

The following upstream skills are pinned to exact public commits, copied with their licenses; no remote code is installed or executed. Source versions and adaptations are recorded here. Use only the skill needed for the decision.

| Skill | Upstream source at pinned revision | Use | Local change |
|---|---|---|---|
| engagement-setup | [Anot](https://github.com/anotb/management-consulting-plugin/tree/91a21cf5cfbc16afe5d909359b59910bcfa9c8c5/skills/engagement-setup) | kickoff, evidence plan, interviews | none |
| strategic-analysis | [Anot](https://github.com/anotb/management-consulting-plugin/tree/91a21cf5cfbc16afe5d909359b59910bcfa9c8c5/skills/strategic-analysis) | issue trees and competing hypotheses | none |
| due-diligence | [Anot](https://github.com/anotb/management-consulting-plugin/tree/91a21cf5cfbc16afe5d909359b59910bcfa9c8c5/skills/due-diligence) | commercial, operational and financial evidence challenge; adapt away from M&A | none |
| validate-data | [Anthropic](https://github.com/anthropics/knowledge-work-plugins/tree/8c4d3998a134409430a7596fff7167de6260ed16/data/skills/validate-data) | methodology, data and calculation QA | replace connector link with local scope note; modification notice in SKILL.md |

Anot MIT license is included in each selected skill. Anthropic data plugin license is included in validate-data. Upstream updates are explicit change requests: inspect diff, license and references; rerun relevant evaluations. No automatic updates. These files are instructions, not permission to use unrelated tools or access external systems.

## Local skills
- [towering-consulting-orchestrator](../../.claude/skills/towering-consulting-orchestrator/SKILL.md): scope, phase routing, evidence, approval boundaries.
- [towering-business-discovery](../../.claude/skills/towering-business-discovery/SKILL.md): owner intake, internal data, diagnosis, handoff.
- [consulting-independent-review](../../.claude/skills/consulting-independent-review/SKILL.md): challenge, reproduce, assess gate; reviewer independence must be disclosed.

## Deferred candidates
Market Researcher (tronghieu/agent-skills), Industry Research (lu90/industry-research-skill), Anthropic financial modeling/operations, GTM Skills, quantitative research and Spreadsheet Auditor are reserved for the stages they serve. They are not installed by this change. Custom maintenance-contract economics, field-service feasibility, Saudi compliance and commercial validation will be developed against later-stage contracts. The previous evaluation was static and not a runtime certification.
