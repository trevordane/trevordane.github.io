# Cerbi: metrics report

**Covers:** documents received in October 2026 · **Author:** Trevor Dane Respress

Every figure here comes from [`metrics.py`](metrics.py) (output in
[`metrics.json`](metrics.json)), which holds aggregates from Cerbi's own
analytics report for the month. That report reads every document, load,
hold and correction in Cerbi's ledger. Money is left out on purpose: no
costs, invoice amounts or wages. Related: [design](design.md) ·
[case study](case-study.md).

---

## 1. Headline numbers

| Metric | October 2026 |
|---|---:|
| Documents received | **about 9,100** (about 380 a weekday) |
| Loads read from them | **about 13,700** |
| Loads filed | **about 13,300** (96.5%) |
| Filed without ever being held | **about 7,100** (51.9%) |
| Email in to filed or held, median | **21 hours** (90th percentile 7.5 days) |
| Documents that failed outright | **5** |
| Filed loads a person corrected | **2.0%** (a lower bound on errors) |

## 2. Where every load went

| Status | Loads | Share |
|---|---:|---:|
| Filed without ever being held | 7,100 | 51.9% |
| Filed after a hold or a person's action | 6,100 | 44.6% |
| Limbo (waiting for paperwork) | 210 | 1.5% |
| Rejected (not a load: duplicates, superseded copies) | 140 | 1.0% |
| Purgatory (a person decides) | 130 | 1.0% |
| **Total** | **13,700** | 100% |

**Two automation figures, and why both matter.** 96.5% of loads end up
filed. 51.9% get there without ever being held. Most of the rest were
held for a while and then cleared by Cerbi itself, usually because an
invoice and its bill of lading (BOL) arrive separately and the first one
waits for the second.

## 3. Holds

October's loads were held **about 10,700 times**. How those holds ended:

| Outcome | Holds | Share |
|---|---:|---:|
| Cleared by Cerbi (a later check let it go) | 4,600 | 43% |
| Replaced by a re-read | 4,600 | 43% |
| Cleared by a person | 1,100 | 10% |
| Still open | 350 | 3% |
| Discarded | 55 | 1% |

So most holds are waiting, not work: a person cleared about one hold in
ten. A load can be held more than once, so these are holds, not loads.

The biggest and slowest hold is **"no matching load in the ERP after a
re-read"**: about 3,100 holds, median 47 hours to clear, 90th percentile 161
hours. Cerbi cleared about 2,400 of them itself when the matching load was
entered in the ERP. It is the main reason a held document waits a median
**47.5 hours** in Purgatory, and shortening it is a question about when
loads reach the ERP, not about reading.

Holds that will not clear by themselves, still open at the end of the
month:

| Held because | Open |
|---|---:|
| Supporting paperwork whose BOL never arrived | 200 |
| No matching load in the ERP after a re-read | 66 |
| Missing BOL number | 34 |
| Matching load not confirmed | 17 |
| Other reasons | 32 |
| **Total** | **about 350** |

## 4. Volume and speed

| | October |
|---|---:|
| Documents a weekday | 380 |
| Documents a weekend day | 81 |
| From the fleet's telematics system | 3,700 (41%) |
| From saved email files | 3,000 (33%) |
| From the shared mailbox | 2,300 (26%) |
| From uploads | 81 (1%) |
| Email in to filed or held, median | 21 hours |
| Email in to filed or held, 90th percentile | 179 hours |

## 5. Where the model spend goes

Shares only. Telematics documents arrive already typed and cost nothing to
read. A document read twice (a re-read after a hold) counts twice, so reads
outnumber documents.

| Read path | Share of reads | Share of spend |
|---|---:|---:|
| Read one at a time | 31% | 37% |
| Batch read (half price) | 32% | 27% |
| Grouped packet, batch | 1% | 19% |
| Grouped packet | 1% | 17% |
| Telematics (already typed) | 35% | 0% |

About **2% of reads, the large grouped packets, take 36% of the
spend.** A cap on parts, or a cheaper first pass for them, is where cost
would move. A batch read costs about 28% less a document than a single
read.

## 6. Freight audit

| | Loads |
|---|---:|
| Duplicate invoices closed, not paid twice | 61 |
| BOL billed on another invoice, sent to a person to confirm | 37 |
| Resent with changes, waiting on which copy is owed | 76 |

Each duplicate was closed by a rule. Resent invoices are waiting on a
decision, so they are not counted as caught.

## 7. Quality and reliability

| | |
|---|---:|
| Documents that failed outright | 5 of about 9,100 |
| Filed loads a person corrected | 2.0% |
| Fields corrected | BOL number 220, load number 140, carrier 93, order number 13, delivery date 6 |

The correction rate is a **lower bound** on read errors: a wrong value
nobody changed is not counted. A true accuracy figure needs a randomly
picked, hand-checked sample, which is the next measurement to take. Until
then, no accuracy rate is claimed.

## 8. Engineering metrics (26 October)

| Metric | Value |
|---|---:|
| First commit | 15 Sep 2026 |
| Commits | 1,355 |
| Merged pull requests | 485 |
| Release tags | 193 |
| Application Python | ~82,000 lines |
| Test code | ~67,000 lines in 210 modules |
| Test functions | ~3,800 |
| Review app (single HTML file) | ~14,600 lines |
| Internal design documents | 31, about 220,000 words |
| Commits written by AI coding agents (reviewed and merged by me) | ~70% |

## 9. Method and sources

- Cerbi analytics report, run 10 Nov 2026 21:05 UTC, covering documents
  received 1–31 October 2026. Only aggregates are published; internal
  system names are generalised.
- Counts are rounded: to the nearest 100 from 1,000 and to the nearest 10
  from 100; smaller counts are exact. Percentages come from the exact
  counts, so a rounded count and its share may not match to the last digit.
- One month only. Earlier versions of this page used all-time totals with
  a stricter "never held" definition; they are retired rather than mixed
  with this month's figures.
- Repository metrics: counted from a clone of the private repository on
  26 Oct 2026.
