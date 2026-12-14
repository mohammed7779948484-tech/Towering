---
type: schema
description: "Fields, IDs, statuses, citation keys and naming rules for every file."
last_verified: 2026-12-14
---

# Schema - fields, IDs, statuses, citations, naming

The rules every file in this workspace follows. The service template itself is [../_templates/service.md](../_templates/service.md); this file explains its fields.

## Service record frontmatter

| Field | Values | Meaning |
|---|---|---|
| `id` | `MNT-NN` or `GC-NN` | Stable ID. Never reused, never renumbered. See "IDs" below. |
| `title` / `title_ar` | text | English working name; Arabic name exactly as the company writes it. |
| `service_line` | `maintenance` \| `contracting` | Must match the folder the record sits in. |
| `status` | `active` \| `needs-review` \| `retired` | Lifecycle of the offering as the company presents it now. |
| `evidence` | `brochure+website` \| `brochure` \| `website` | Which company-published sources present it as an offering. CR registration never counts here. |
| `pdf_page` | page number or `none` | Brochure detail page. |
| `website` | URL or `none` | Canonical (English-slug) service page. |
| `activities` | list of 6-digit codes, or `[]` | CR activity codes that plausibly cover the work. Match strength is stated in the body. |
| `customers` | list | `homes`, `businesses`, `facilities`, `hotels`, `hospitals`, `compounds`, `property-managers`, `government`. |
| `delivery` | list | `one-time`, `package`, `contract`, `project`. |
| `last_verified` | `YYYY-MM-DD` | Date the record was last checked against its sources. |
| `description` | one line | Shown in `services/_index.md`. |

## Knowledge file frontmatter

Every non-record file in `company/`, `registration/`, `sources/` and `_meta/` starts with:

| Field | Values | Meaning |
|---|---|---|
| `type` | `knowledge` \| `register` \| `contract` \| `schema` \| `guide` \| `log` | what kind of file it is |
| `description` | one line | what it holds |
| `last_verified` | `YYYY-MM-DD` | last checked against sources |

Exempt: entry files (`AGENTS.md`, `CLAUDE.md`, `README.md`, root `CONTEXT.md`) and generated files (leading `_`).

## YAML values

Frontmatter must parse as YAML. Write every `description` in double quotes, since descriptions often contain a colon. Quote any other value that contains `: ` or ` #`, or starts with a character YAML treats specially. `services.py check` fails on unquoted values of that kind.

## IDs

- `MNT-01`..`MNT-06` and `GC-01`..`GC-04` follow the brochure's own numbering [PDF p.7-16].
- IDs above those (`MNT-07`, `GC-05`, ...) are assigned by this workspace in order of addition; the next free number in the line is the next ID.
- Website card codes (`HVAC-01`, `PLB-02`, ...) are aliases, recorded under "Names, aliases and URLs", never used as IDs.
- File name: kebab-case English slug of the title (`ac-maintenance.md`). Renaming a file means updating every link to it.

## Status vs evidence vs registration

- **Registered activity**: a code + name in the commercial registration. Says what the company may do, not what it sells. Home: `registration/activities.md`.
- **Confirmed offering**: presented as a service in the brochure or on a website service, package or home page. Only these get service records.
- **Needs confirmation**: a detail stated only in a blog post (the `/category/blog/` articles listed in [../sources/website-inventory.md](../sources/website-inventory.md)). Blog posts are marketing articles, not service definitions. Such details go under the record's "Needs confirmation" heading, never under "Included scope", until the owner or a service page confirms them; `services.py check` enforces this.
- `status: needs-review` when the offering evidence conflicts or is thin; the reason goes in the record's "Conflicts and gaps".

## Citations

Inline keys in square brackets, defined in [../sources/register.md](../sources/register.md):

- `[PDF p.N]`: company brochure, page N (1-21). The PDF is not in Git; its text is in [../sources/brochure-extract.md](../sources/brochure-extract.md) and its private location in [../sources/register.md](../sources/register.md#reopening-the-brochure-pdf).
- `[CR-N]`: commercial-registration screenshot N (1-7).
- `[LOGO]`: logo file.
- `[WEB /path/]`: towering.sa page at that path, read 2026-12-14. Arabic slugs redirect to English slugs; always cite the English slug.

Cite every fact a reader might act on: scope, prices, policies, claims, codes. A paraphrase of Arabic website text is still cited. Quote Arabic verbatim only for names and codes.

## Naming

- kebab-case for every content file; `CONTEXT.md` for shelf contracts; leading underscore for generated files (`_index.md`, `_activity-coverage.md`).
- First heading names the file and its job, so `grep -rm1 '^# ' .` lists the tree.
