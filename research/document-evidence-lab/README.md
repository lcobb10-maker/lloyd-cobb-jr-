# Scientific case study — document capture and evidence reconciliation

**Experiment date:** December 24, 2026.  
**Research question:** Can a lightweight fixed-grid bitmap OCR pipeline extract text and map known-grid coordinates while a deterministic benchmark oracle rejects invalid captures?

This is an original, synthetic research case study, not tax advice, an IRS product, or a deployed tax-filing system.

## Method and observed baseline

We used 16 original fictional document images with a known uppercase 5×7 bitmap font and supplied page grid, four conditions, and three repeats per image. Expected text and rectangles were frozen before execution. The local recognizer decoded the actual image pixels; a separate benchmark oracle compared exact text and grid-derived rectangles. Accepted rectangles were mapped through an existing local editable-coordinate interface. The 48 executions are repeated runs of 16 unique documents, not 48 independent documents.

| Condition | Exact outputs / runs | Rejected |
|---|---:|---:|
| Clean | 12/12 | 0 |
| One-pixel horizontal shift | 12/12 | 0 |
| Low contrast | 0/12 | 12 |
| One corrupted glyph | 0/12 | 12 |

**Results:** 24/48 exact outputs; the known-ground-truth oracle rejected 24/24 invalid outputs. Low contrast yielded blank output without unknown flags; glyph corruption produced one unknown per run. All 384 accepted word rectangles were mapped.

| Measured metric | Result |
|---|---:|
| OCR + oracle median | 9.548 ms |
| OCR + oracle p95 | 12.828 ms |
| Observed processing rate | 98.106 runs/s |
| Batch coordinate mapping | 64.227 ms |
| Python peak RSS | 22,524 KiB |
| Child peak RSS | 49,748 KiB |
| Measured fixture/result disk | 165,250 bytes |
| Partial wall time through static evidence readback | 1.226 s |

The above uses a **supplied grid and known font**, not general text detection, native camera capture, or production deployment. No comparative model or SDK performance is claimed. The four newly acquired SDK source packages are unqualified; no third-party SDK or weights are included in this repository.

## Falsifiable follow-up

Hypothesis: a qualified general detector + compact recognizer, with deterministic evidence checks, increases correctly reconciled records per minute by at least 25% compared with a qualified compatible general baseline; p95 at most 90% of baseline; exact-field accuracy non-inferior within 2 percentage points by a grouped one-sided interval; eligible coverage within 2 percentage points; zero critical false accepts on a predeclared holdout. Proposed independent evaluation: 120 fictional document groups × 4 capture variants (480 inputs), distinct from 30 development groups. Stop on resource-limit or critical-acceptance violation. This is a proposed experiment, not a completed comparison.

## Why this matters for tax-document review

The same method can organize original fictional invoice/receipt evidence (payee, date, amount, payment evidence and description) and compare it with supplied ledger records. It does not decide deduction entitlement or submit returns. Official guidance must be retrieved for the applicable tax year. Old rulings, drafts, FAQs and training examples have different authority.

Primary references: [IRS recordkeeping](https://www.irs.gov/businesses/small-businesses-self-employed/what-kind-of-records-should-i-keep), [Publication 583](https://www.irs.gov/publications/p583), [Internal Revenue Bulletins](https://www.irs.gov/internal-revenue-bulletins), [IRS Form 990 data and schemas](https://www.irs.gov/charities-non-profits/form-990-series-downloads). Public workflow examples: [Kaggle IRS 990 EDA](https://www.kaggle.com/code/katyali/irs-990-forms-eda/notebook) and [receipt segmentation](https://www.kaggle.com/code/dmitryyemelyanov/receipt-ocr-part-1-image-segmentation-by-opencv); the latter's private dataset is not used.

Document automation predates modern language models: [USPS 1985 annual report](https://www.govinfo.gov/content/pkg/GOVPUB-P-67b3d40a0bdb0c25d745ce0c6a17e0d1/html/GOVPUB-P-67b3d40a0bdb0c25d745ce0c6a17e0d1.htm) and [Boston Fed March 1986 report](https://fraser.stlouisfed.org/files/docs/publications/frbbos_ledger/frbbos_ledger_19860301.pdf) are historical context for machine-readable routing and cheque processing. These sources do not endorse this experiment.

## Reproducible public demo

Run `python3 reconciliation_demo.py` to execute six original, fictional input-validation cases. This intentionally small pure-Python demonstration illustrates the acceptance rule; it is not the private recognizer or a reproduction of the 48-run timing benchmark.

A separate original editable visualization was rendered privately from 46 distinct PhotoCraft camera poses. Those renders illustrate the proposed lab; they are not OCR measurements of the scene's images and are not included here.

## Scope

No real taxpayer records, signatures, private infrastructure details, third-party source or model binaries are included. Evaluation results are scoped observations. The general OCR comparative experiment and real native integration remain pending.
