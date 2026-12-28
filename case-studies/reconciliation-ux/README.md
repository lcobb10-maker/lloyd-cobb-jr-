# 02 / Make the discrepancy visible

Across California, seventeen field teams collected petition records. The work did not end when a record reached a database. Someone still had to decide whether the record matched the county information and resolve discrepancies.

At Plain Dan Solutions, I coordinated those teams and developed a Python camera/OCR signature-inspection workflow in 2023. The difficult part was not simply recognizing text; it was giving reviewers a useful way to inspect the evidence behind a result.

## The design decision

Keep the human decision visible. Preserve the original record, identify the questionable detail and provide a clear path for review rather than hiding uncertainty behind an automated verdict.

| State | What a reviewer needs |
|---|---|
| Ready | Source record, candidate match, and clear comparison |
| Needs review | The precise discrepancy, magnified inspection area and reason |
| Rejected | A clear explanation and retained original |
| Reconciled | The corrected record and traceable decision |

The same discipline shaped my Python financial-audit software after more than 200 manual tax audits: calculate exact totals, flag duplicates and invalid entries, and keep exceptions visible for review. A separate month-end reconciliation prototype recorded 32 checks; it was a prototype, not a deployed financial institution's system.

I also designed an AI-assisted financial-education and home-buying experience, focused on organizing research and explaining options.

These projects are described without real voter records, tax data, financial advice or customer identities. The focus is accurate data and understandable review.
