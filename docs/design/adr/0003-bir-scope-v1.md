# ADR-0003: v1 records BIR invoices but does not issue them

- Status: Proposed. **Confirm with a PH tax adviser or the RDO before the pilot.**
- Date: 2026-12-02

## Context

- Under the EOPT Act, the sales invoice is the only primary sales document (since April 2024). Issuing official receipts for sales has been penalised since January 2025.
- Software that issues invoices must be BIR-registered (POS/CRM vendor accreditation under RMO 24-2023, or CAS registration). It needs a non-resettable grand total, gapless series, X/Z readings, an e-journal and an audit log.
- E-invoicing (RMC 98-2026) is due 31 Dec 2026 for software-invoicing users. Micro taxpayers (under ₱3M) are exempt and POS users are deferred.
- RR 6-2026 adds a creditable withholding tax line on invoices.
- Most target shops are probably micro and non-VAT [validate].

## Decision

v1 is a job-order, quotation, payment-tracking and receivables tool:

- Printed outputs are titled "Job Order", "Quotation", "Acknowledgment" or "Claim Stub", with a footer stating they are not a sales invoice.
- The cashier still issues the shop's BIR-authorised booklet invoice and types its number into the job order (`invoice_ref`).
- A report flags jobs of ₱500 or more with no invoice reference.
- Invoicing sits behind an `InvoiceIssuer` port, so the accredited issuer (v2) and the EIS e-invoice adapter (v3) plug in later.

## Consequences

- Faster MVP with no accreditation gate. Shops keep their current legal process.
- Shops that want software-issued invoices must wait for v2. That is a sales objection for VAT-registered shops.
- The accreditation work (sworn statement, demo, required features) is planned as its own epic.
