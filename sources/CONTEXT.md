---
type: contract
description: "Contract for the evidence shelf."
last_verified: 2026-12-14
---

# sources - evidence shelf

One job: say where every fact comes from, how to re-find it, and what the sources disagree on.

## Inputs
- Reference (every run): `register.md` (citation keys, original file names, SHA-256 hashes, where to reopen the brochure PDF, brochure page map)
- Reference (to check a `PDF p.N` fact): `brochure-extract.md` (the brochure's text, page by page; use it when the PDF is not available)
- Reference (every run): `website-inventory.md` (every towering.sa page, nav label, last-modified date, record that uses it)
- Reference (every run): `conflicts-and-gaps.md` (C-NN conflicts, G-NN gaps, owner questions)

Do NOT load: the original PDF, images or ZIP into Git, or the decryption passphrase into any file.

## Process (when a new source arrives or a source changes)
1. Give it a key in `register.md` (file name, what it is, date, SHA-256, permanent private location; for web pages the path and read date). Keep the original outside the repository. For a document, keep its text in Markdown in this folder, as `brochure-extract.md` does for the brochure.
2. Re-check the records that cite the changed source; update their facts, citations and `last_verified`.
3. Add or resolve items in `conflicts-and-gaps.md`; never delete an item, mark it Resolved with date and reason.
4. For a website re-crawl, update `website-inventory.md` (new, removed or redirected pages).
5. Log it in `../_meta/log.md`.

## Outputs
- Updated `register.md`, `brochure-extract.md`, `website-inventory.md`, `conflicts-and-gaps.md`.

## Check
A person picks three citations at random from changed records and confirms each one against the original page, screenshot or URL. If an original cannot be opened, the record or the log says the source could not be reopened for verification.
