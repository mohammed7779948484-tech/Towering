---
type: register
description: "Citation keys, original file names and SHA-256 hashes, where to reopen the brochure, brochure page map."
last_verified: 2026-12-14
---

# Source register - citation keys and durable references

Every citation key used in this workspace, what it points to, and how to re-find or verify it. Originals are **not** in Git (see `.gitignore`); this file is their durable reference. Format rules: [../_meta/schema.md](../_meta/schema.md).

## Reference bundle (received 2026-12-14)

Delivered as an encrypted archive `Towering_Structure_ICM_References.zip.enc` (OpenSSL AES-256-CBC, PBKDF2, 250,000 iterations). The download link and passphrase were supplied by the owner in the session brief and are deliberately **not** recorded here; ask the owner for access. Decrypted and extracted outside the repository.

| Key | Original file (in bundle) | What it is | SHA-256 |
|---|---|---|---|
| (bundle) | `Towering_Structure_ICM_References.zip.enc` | encrypted archive, 46,320,272 bytes | `c643d87279076f90cc978162a182c0a2de87da0af07b4034db50afaa77c1c1bb` |
| (bundle) | `Towering_Structure_ICM_References.zip` | decrypted archive, 9 files | `f66cf83b8964e793a846b214e7461e7baa68046b16ea869ff42404ea49e50282` |
| `PDF p.N` | `Towering_Structure.pdf` | company profile brochure, 21 pages, 16:9 (1440 x 810 pt), bilingual English/Arabic, made in Canva, metadata dated 2026-10-22 | `2d02b8509accc154746c37f848f6027f1c964cd62b156e97d3577ce1073e02ad` |
| `LOGO` | `Towering_Structure_Logo.jpeg` | logo, 1000 x 1000 px | `4c907bc7f1723bda6389b3738f1e40e099f965eba4837d070de37229f1b4dc31` |
| `CR-1` | `Commercial_Registration/Activities_01.jpeg` | CR activities screenshot (scroll position 2) | `243912e279ce76e93dbed1da97f74203798e84e56562062a039e9fb828fd435f` |
| `CR-2` | `Commercial_Registration/Activities_02.jpeg` | CR activities screenshot (position 7, list end) | `d4aeacbbef880fdd9faf00452328d5f369e2badffc9c29c07883bc91d22c3ff9` |
| `CR-3` | `Commercial_Registration/Activities_03.jpeg` | CR activities screenshot (position 5) | `0eff9bd1e20f6513a079b0a8da55fb18075ac3067b8bd596525bf6bd9b2b9d24` |
| `CR-4` | `Commercial_Registration/Activities_04.jpeg` | CR activities screenshot (position 1) | `17e6d92b60dc93502df1e01f92c6281d84d8ea42a7b4a98d200f3ed830c8c8d2` |
| `CR-5` | `Commercial_Registration/Activities_05.jpeg` | CR activities screenshot (position 3) | `c0379979d9a108fb4dac49167ad0124daa1ec55330d1ee57865135d9010634c0` |
| `CR-6` | `Commercial_Registration/Activities_06.jpeg` | CR activities screenshot (position 4) | `58b0afdf2e438f38e963f1a1c69bbc7fd668944853f9738558d9a949c6f0a92d` |
| `CR-7` | `Commercial_Registration/Activities_07.jpeg` | CR activities screenshot (position 6) | `6af7f7f33ec7ff1b67b2d3bca4898ce0da17d339c486e92e859d871e2016751b` |

Verify a local copy with `sha256sum <file>` and compare. Reading order of the CR screenshots: [../registration/commercial-registration.md](../registration/commercial-registration.md).

## Reopening the brochure PDF

The PDF stays outside Git. Cloud sessions start from a fresh clone, so a future agent usually has no local copy.

| Item | Value |
|---|---|
| Permanent location | Private Google Drive link: **not yet supplied; the owner adds it here.** |
| Access needed | The link is private. Only Google accounts the owner has shared the file with can open it. An agent without that permission, or without a Google Drive connector signed in to such an account, cannot open it. Ask the owner for access; do not ask for the file to be made public. |
| File to expect | `Towering_Structure.pdf`, 21 pages; SHA-256 above. Check the hash after downloading; a different hash means a different version of the brochure. |
| Text kept in the workspace | [brochure-extract.md](brochure-extract.md): the brochure's text, page by page, under the same `PDF p.N` numbers. |

Rules for `PDF p.N` facts:

1. Keep citing `[PDF p.N]`. Page numbers are the PDF's own and match [brochure-extract.md](brochure-extract.md).
2. To check a brochure fact, read [brochure-extract.md](brochure-extract.md) first. Open the PDF only when wording, layout, images or Arabic detail matter.
3. If the PDF cannot be opened (no link, no permission, file moved), write in the record or the log that **the source could not be reopened for verification**, and leave `last_verified` unchanged for the facts that depend on it. Do not treat the extract as a fresh check of the PDF.
4. If the owner supplies a new brochure version, give it a new row in the table above with its own hash, and update the extract and the records from it.

## Brochure page map (`PDF p.N`)

| Page | Content |
|---|---|
| 1 | Cover: logo, Arabic descriptor, taglines, Riyadh |
| 2 | About us (EN/AR) |
| 3 | Vision |
| 4 | Mission |
| 5 | Values (six) |
| 6 | Services overview: 01 Maintenance, 02 Contracting |
| 7-12 | Maintenance 01-06 detail pages |
| 13-16 | General Contracting 01-04 detail pages |
| 17 | Maintenance packages |
| 18 | Why choose us |
| 19 | How we work (four steps) |
| 20 | Quality & safety |
| 21 | Contact page |

Text of every page: [brochure-extract.md](brochure-extract.md).

## Website (`WEB /path/`)

- Site: https://towering.sa/ (Arabic, WordPress + WooCommerce, Rank Math sitemap). Explored on **2026-12-14** in a headless Chromium browser through the navigation, footer, sitemap index and internal links, plus direct fetches; collapsed FAQ answers were read from the page DOM.
- Every page, its type and last-modified date: [website-inventory.md](website-inventory.md).
- Websites change: before relying on a `WEB` fact older than a few months, re-open the page and update `last_verified` in the record that cites it.

## Workspace-derived facts

- Brand colours were sampled from the `LOGO` JPEG and are approximate (see [../company/brand.md](../company/brand.md)).
- Working English translations of CR activity names are this workspace's own (see [../registration/activities.md](../registration/activities.md)).
