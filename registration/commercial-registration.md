---
type: knowledge
description: "What the CR evidence shows, its reading order and its gaps."
last_verified: 2026-12-14
---

# Commercial registration - what the CR evidence shows and does not show

What is known about Towering Structure's commercial registration (السجل التجاري), how the activity list was read, and its limits. The activity rows themselves live in [activities.md](activities.md).

## The evidence

- Seven iPhone screenshots (736 x 1600 px), all timed 11:06, of a sheet titled "قائمة أنشطة السجل التجاري" (commercial registration activities list) on `qr.saudibusiness.gov.sa`, the Saudi Business Center QR verification site. The status bar shows the page was opened from the Camera app, i.e. by scanning a CR QR code. [CR-1]..[CR-7]
- The originals are kept outside Git; file names and SHA-256 hashes are in [../sources/register.md](../sources/register.md).

## Reading order

The file numbers do not follow the scroll order. Reconstructed from overlapping and continuing rows:

| Scroll position | Screenshot | First code | Last code |
|---|---|---|---|
| 1 | CR-4 (`Activities_04.jpeg`) | 251141 | 410040 |
| 2 | CR-1 (`Activities_01.jpeg`) | 421010 | 432121 |
| 3 | CR-5 (`Activities_05.jpeg`) | 432131 | 433022 |
| 4 | CR-6 (`Activities_06.jpeg`) | 433023 | 433062 |
| 5 | CR-3 (`Activities_03.jpeg`) | 433071 | 811002 |
| 6 | CR-7 (`Activities_07.jpeg`) | 811003 | 813014 |
| 7 | CR-2 (`Activities_02.jpeg`) | 813013 | 433030 (end of list) |

- CR-7 and CR-2 overlap on 813013 and 813014 (counted once).
- CR-2 ends with blank space below 433030, so the list ends there.
- The list is in ascending code order up to 813014, then continues out of order (813020, 813030, 932912, 331233, 331251, 433030), which suggests later additions appended to the list.

Result: **68 unique activity codes**.

## What the evidence does NOT show (gaps)

- CR number, unified national number, legal entity name and form, issue/expiry dates, registration status, capital, owners or managers, registered address, main vs secondary activity. None appear in any screenshot. The website shows no CR or VAT number either [WEB /]. See [../sources/conflicts-and-gaps.md](../sources/conflicts-and-gaps.md) (G-01).
- Whether CR-4's first row (251141) is the top of the list. Every screenshot starts its first row at the same height, so earlier rows cannot be ruled out (G-02).
- Whether rows hidden between consecutive screenshots exist. Each screenshot's partly visible bottom card matches the next screenshot's first row where text is legible, so no gap was detected, but this is inferred (G-02).
- Licences or classifications beyond the CR (e.g. contractor classification, municipal or civil-defence permits). Not in evidence.

## How to use it

- To answer "may the company do X?": search [activities.md](activities.md) by code or Arabic keyword.
- To answer "does the company offer X?": use [../services/_index.md](../services/_index.md). A code alone never confirms an offering.
- Registered-only codes (no service offers them) are listed in [_activity-coverage.md](_activity-coverage.md).
