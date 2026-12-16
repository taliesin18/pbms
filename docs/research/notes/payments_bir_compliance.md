# Payments and BIR / Tax-Receipt Compliance for Philippine Print Shops and SMEs (current to 2 Dec 2026)

Scope: what a POS or business-management software vendor must support for payments, BIR invoicing, VAT and non-VAT treatment, data privacy and government procurement. Items marked **[RECENT]** changed in 2025–2026. Items marked **[DEADLINE]** have a date that is coming up.

---

## 1. Payments: methods, rails, merchant APIs and fees; downpayments, terms and COD

### Takeaway
QR Ph (the interoperable national QR standard) is the cheapest digital acceptance method. Through gateways it costs about 1–1.4%, against about 1.8% for Maya, about 2.2–2.3% for GCash and about 3.1–3.2% + a fixed fee for local cards, all excluding 12% VAT on the fee. **[RECENT]** In July 2026 the BSP launched "InstaPay for Business", which raises real-time B2B transfers to ₱500,000 per transaction, and "Direct Debit PH". Both matter for corporate and school clients paying larger print orders. I found no authoritative source on downpayment, credit-term or COD practices specific to print shops.

### Cited Findings
**PayMongo (published rates, excluding VAT)**
- QR Ph 1.34%. QR Ph with Instant Settlement 2.23%. GCash 2.23%. Maya 1.79%. GrabPay 1.96%. ShopeePay 1.70%. Local cards 3.125% + ₱13.39. International cards 4.02% + ₱13.39. Direct online banking 0.71% or ₱13.39. BillEase BNPL 1.34% — [PayMongo pricing](https://www.paymongo.com/pricing)
- Transfers and payouts via InstaPay or PESONet cost ₱10 per transaction. Standard settlement takes 2–7 days; instant settlement goes to the PayMongo Wallet at 2.23% (bundled with QR Ph). No setup or monthly fee on the standard plan; one-time KYC ₱30; optional Storefront ₱349/month. Fees exclude VAT, and the calculator adds 12% VAT on the fee — [PayMongo pricing](https://www.paymongo.com/pricing)

**Xendit**
- QR Ph ₱15 or 1.4%, whichever is higher. GCash 2.3%. Maya 1.8%. GrabPay 2.0%. ShopeePay 2.0%. Local cards 3.2% + ₱10. International cards in PHP 4.2% + ₱10.
- Direct debit: BPI, UnionBank, RCBC and Chinabank ₱15 or 1%, whichever is higher; BDO ₱25 or 1%.
- Bank and e-wallet disbursements ₱10 each. All fees exclude 12% VAT, and API integration costs nothing extra — [Xendit PH pricing](https://www.xendit.co/en-ph/pricing/)

**HitPay and Maya Terminal (competitor-compiled, checked 11 Nov 2026)**
- HitPay: QR Ph 1% or ₱20 (higher of the two), GCash 2.3%, local cards 3% + ₱15. Non-card payouts settle T+1; card payouts T+7. No monthly fee. Card terminal ₱10,500.
- Maya Terminal in-store "from" rates: QR Ph from 1.0%, GCash from 2%, cards from 3.50%.
- The source could not match Xendit's rates to each method and did not list GCash for Business separately — [HitPay fee comparison](https://hitpayapp.com/ph/payment-gateway-fees-philippines). This is a competitor-authored page; treat it as indicative.

**BSP rails [RECENT]**
- InstaPay for Business launched 29 July 2026: real-time transfers up to ₱500,000 per transaction, available 24/7, for payroll and payments to suppliers and other businesses.
- Initial participants were PNB, Wise Pilipinas, DCPay, GoTyme and RCBC, with 12 more signalling intent and almost all PPMI members expected by 2027. Person-to-person InstaPay keeps its ₱50,000 limit.
- Direct Debit PH lets customers authorise recurring auto-collection from bank or e-money accounts. It is free for consumers; the biller pays. Pilot banks: BDO, BPI, Chinabank, RCBC.
- BSP targets 60–70% of retail transactions to be digital by 2028 — [Philstar, 30 Jul 2026](https://www.philstar.com/business/2026/07/30/2545627/bsp-rolls-out-new-payment-tools)

**Tax interaction**
- **[RECENT]** Under RR 6-2026, invoices must show creditable withholding tax (CWT) as a separate line. The stated purpose is to help sellers track which customers owe them BIR Form 2307 (see section 2). This is directly relevant to corporate and government clients, who withhold CWT from payments to suppliers — [Grant Thornton PH](https://www.grantthornton.com.ph/insights/articles-and-updates1/lets-talk-tax/a-new-bir-invoice-requirement-for-business-compliance/)

### Inferences
- Payment features the software should support:
  - Multiple tenders per order: cash, QR Ph, GCash, Maya, card, bank transfer/InstaPay, cheque.
  - Split and partial payments recorded against one job/order.
  - A receivables ledger for term clients.
  - Fields for CWT withheld and 2307 tracking.
  - Fee-aware reconciliation: gateway fees plus 12% VAT on the fee, and T+1 to T+7 settlement lag.
- QR Ph via an aggregator (PayMongo, Xendit, HitPay) is the most cost-effective default for over-the-counter print jobs. A static GCash or Maya personal QR is common informally, but it does not reconcile automatically.
- Downpayments interact with invoicing. Under EOPT, a sale of services is invoiced at the time of sale/transaction, not on collection (see section 2). The software therefore has to handle whether a deposit gets an invoice or an acknowledgment/supplementary receipt. Verify the treatment of advance payments with a tax adviser.

### Gaps
- No authoritative source found for typical print-shop downpayment practice (for example 50% DP for custom jobs), credit/terms (30-day PO terms) or COD prevalence. This is anecdotal industry practice only and needs primary research such as owner interviews.
- GCash for Business and Maya Business direct merchant rates and API terms were not confirmed from official pages. Only aggregator rates are cited above.
- No source confirmed QR Ph per-transaction limits or BSP QR Ph P2M (person-to-merchant) fee rules.

---

## 2. BIR: EOPT invoicing (RR 7-2024, RR 11-2024), CAS/CRM/POS registration, e-invoicing (RR 11-2025, RR 26-2025, RMC 98-2026), RR 6-2026 CWT

### Takeaway
**Single document since 2024.** Under the EOPT Act (RA 11976), the **Sales Invoice** has been the single primary document for both goods and services since 27 Apr 2024. Official Receipts (ORs) are now only supplementary documents. Since 1 Jan 2025, an OR issued for a sale counts as failure to issue an invoice.

**Software that issues invoices must be registered with BIR.**
- CAS/CBA software is registered by the taxpayer-user and gets an Acknowledgment Certificate (AC).
- POS/CRM software needs supplier **accreditation** (Certificate of Accreditation) plus a taxpayer **Permit to Use (PTU)**, under RMO 24-2023.
- Required functions include a non-resettable accumulated grand total, sequential numbering, sales readings (X/Z), an e-journal, backend reports and an audit log.

**E-invoicing deadline [DEADLINE].** Mandatory e-invoicing applies by **31 Dec 2026** to e-commerce sellers (small and up), large taxpayers, and CAS/CBA/invoicing-software users. It requires a Permit to Issue (PTI) and EIS Certification within 6 months.
- POS users are deferred.
- Micro taxpayers (under ₱3M gross sales) are exempt.

**New CWT field [RECENT] [DEADLINE].** RR 6-2026 requires a separate CWT line on invoices.
- CAS and e-invoicing systems must implement it by 31 Dec 2026.
- CRM and POS systems must implement it by 31 Mar 2027.

### Cited Findings
**EOPT invoicing and transition (RR 7-2024, as amended by RR 11-2024)**
- Under EOPT the invoice is the single document for sales of goods and services. The OR is no longer the primary document for services.
- Old ORs may be used as supplementary documents stamped "THIS DOCUMENT IS NOT VALID FOR CLAIM OF INPUT TAX". Alternatively they may be converted to invoices by striking out "Official Receipt" and stamping "Invoice", with no RDO approval needed — [Forvis Mazars](https://forvismazars.com/ph/en/insights/tax-alerts/ease-of-paying-taxes-act/vat-invoicing-requirements-eopt-act)
- RR 7-2024 took effect 27 Apr 2024 — [PwC PH](https://www.pwc.com/ph/en/tax/tax-publications/taxwise-or-otherwise/2024/compliance-change-on-invoicing-under-eopt.html)
- For CRM, POS, e-receipting and e-invoicing software, changing "Official Receipt" to "Invoice" is a minor enhancement. It needs no reaccreditation and no new PTU. A notice of the starting serial number goes to the RDO, and numbering continues the last approved OR series.
- For CAS/CBA the change is a major enhancement requiring re-registration — [PwC PH](https://www.pwc.com/ph/en/tax/tax-publications/taxwise-or-otherwise/2024/compliance-change-on-invoicing-under-eopt.html); [Forvis Mazars](https://forvismazars.com/ph/en/insights/tax-alerts/ease-of-paying-taxes-act/vat-invoicing-requirements-eopt-act)
- RR 11-2024 (effective 13 Jun 2024) set **31 Dec 2024** as the deadline for CRM/POS reconfiguration and CAS/CBA enhancements, with extensions capped at 6 months.
- After 31 Dec 2024, ORs from these systems, struck through or not, are not evidence of sale, and issuing them is treated as failure to issue an invoice — [Grant Thornton PH](https://www.grantthornton.com.ph/insights/articles-and-updates1/tax-notes/amendments-and-extension-of-deadlines-for-compliance-with-the-invoicing-requirements-under-eopt-act/)
- Minimum invoice data for the buyer's input-VAT claim: amount of sales, amount of VAT, names and TINs of buyer and seller, description of goods or nature of service, and transaction date — [Grant Thornton PH](https://www.grantthornton.com.ph/insights/articles-and-updates1/tax-notes/amendments-and-extension-of-deadlines-for-compliance-with-the-invoicing-requirements-under-eopt-act/); [Rappler](https://www.rappler.com/business/personal-finance/things-to-know-ease-of-paying-taxes-law-invoicing-requirements/)
- "Business style" is no longer required for input-tax claims.
- An invoice is required for transactions of **₱500 or more**, and for any amount if the buyer asks — [Rappler](https://www.rappler.com/business/personal-finance/things-to-know-ease-of-paying-taxes-law-invoicing-requirements/)
- Penalty for failure to issue an invoice (Tax Code Sec. 264(a)): ₱1,000–₱50,000 plus 2–4 years' imprisonment — [Grant Thornton PH](https://www.grantthornton.com.ph/insights/articles-and-updates1/tax-notes/amendments-and-extension-of-deadlines-for-compliance-with-the-invoicing-requirements-under-eopt-act/)

**Sales-machine and software registration (RMO 24-2023, issued 26 Jun 2023)**
- Covers CRMs, POS (bundled hardware and software, or POS software alone), subscription-based e-invoicing/e-receipting systems, and handheld or mobile devices linked to a server.
- Suppliers, vendors and developers, as well as taxpayer-users who intend to distribute or use these systems, enroll in the Enhanced eAccReg System through a Sworn Declaration. They then apply for accreditation and submit a **notarized Sworn Statement** that the software has the required features. Misrepresentation is a ground for revoking accreditation.
- The result is a Certificate of Accreditation with an Accreditation Number for each brand, model or software version. Accreditation is free.
- Processing times: reseller accreditation in 7 working days; standard accreditation in 20 working days after a system demonstration (demo scheduled within 3 working days); registration by the LT Office or RDO within 2 days — [BIR RMO 24-2023 digest](https://bir-cdn.bir.gov.ph/local/pdf/RMO%20No.%2024-2023%20Digest%20FINAL.pdf)
- Mandatory features to declare:
  - Accumulated grand total sales
  - Tamper-free design
  - Activity/transaction log
  - Non-volatile memory
  - E-journal/audit journal (CRM/POS)
  - Sales readings
  - Backend reports
  - Sequential series of accountable documents (invoice number of at least 6 digits)
  - Reprint functionality
  - "Push" functionality
  - Verification/validation seal
  - Data retention
  - Sales data transmission
- Invoices must also carry the seller's registered name, address, TIN with branch code, Machine Identification Number and serial numbers, and handle VAT/non-VAT and senior citizen/PWD discount presentation — [BIR RMO 24-2023 digest](https://bir-cdn.bir.gov.ph/local/pdf/RMO%20No.%2024-2023%20Digest%20FINAL.pdf)
- RMC 5-2021 / RMO 9-2021 removed the PTU for CAS, replacing it with an **Acknowledgment Certificate** (issued within 3 working days, largely self-declared, subject to post-audit). The source also says these issuances removed the PTU for CRM/POS. **This conflicts with RMO 24-2023**, which still refers to PTUs for machines; verify with the RDO.
- RMO 9-2021 standard functions: gapless sequential numbering, a non-resettable grand total of at least 10 digits, a reset counter, and a daily Z-reading per terminal.
- RR 6-2022 removed the "valid for five years from PTU" phrase, with reconfiguration due by 31 Dec 2022 — [Orkids (vendor guide)](https://orkids.ph/guides/bir-accredited-pos). This is a secondary source; check it against BIR texts.
- Records retention: one secondary source cites RR 17-2013 (10 years: first 5 in hard copy, the rest electronic) — [Orkids](https://orkids.ph/guides/bir-accredited-pos). Not verified against EOPT amendments.
- Web platforms that generate invoices register as CAS or "middleware" under RMC 10-2020 — [Respicio commentary](https://www.respicio.ph/commentaries/bir-registration-requirements-for-pos-systems-and-web-based-sales-platforms). This is a secondary commentary of uncertain reliability.

**E-invoicing (Sec. 237 / 237-A as amended by CREATE MORE, RA 12066) [RECENT] [DEADLINE]**
- RR 11-2025 was issued 27 Feb 2025.
- **Covered now:** e-commerce/internet sellers, Large Taxpayers Service, large taxpayers under EOPT/RR 8-2024, and taxpayers using CAS, CBA with e-invoicing, or other invoicing software. Coverage extends to the head office and all branches.
- **Deferred until BIR systems are ready:** exporters, registered business enterprises (RBEs) and **POS users**.
- Paper invoices printed from CAS, CBA, CRM, POS or other software are treated as manual invoices unless the system can electronically report sales data.
- Micro taxpayers are exempt; they may use manual invoices, CAS, CRM or POS, or opt in voluntarily.
- Setup costs get an additional deduction: 100% for micro and small taxpayers, 50% for medium and large — [BIR RR 11-2025 digest](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2025%20Digest.pdf)
- RR 26-2025 (5 Sep 2025) moved the deadline from 14 Mar 2026 to **31 Dec 2026** and lets the Commissioner extend it further — [Taxumo](https://www.taxumo.com/blog/eis-ready-what-the-birs-new-e-invoicing-rules-actually-require/); [Hemos PH](https://hemosph.com/bir-e-invoicing-philippines-deadline-moved)
- Technical: structured JSON signed with JWS and sent to BIR by API, with transmission due within 3 calendar days. Electronic Sales Reporting System (ESRS) obligations wait for a separate regulation — [Hemos PH](https://hemosph.com/bir-e-invoicing-philippines-deadline-moved); [Taxumo](https://www.taxumo.com/blog/eis-ready-what-the-birs-new-e-invoicing-rules-actually-require/)
- Penalties: Tax Code Secs. 264/264-A, with daily accumulating fines for non-transmission and possible suspension or closure if violations exceed 180 days — [Taxumo](https://www.taxumo.com/blog/eis-ready-what-the-birs-new-e-invoicing-rules-actually-require/)
- **RMC 98-2026 (22 Sep 2026, effective immediately)** — [Aureada Law](https://www.aureadalaw.com/post/bir-electronic-invoicing-rules-under-rmc-no-98-2026-what-philippine-businesses-need-to-know-before):
  - **What counts as an e-invoice (all three required):** (1) generated by a registered, approved or accredited system in structured format; (2) sent to the buyer electronically (email, portal, QR code, app); (3) its data can be extracted and sent to BIR in JSON.
  - **Permit to Issue (PTI) Electronic Invoice:** apply with the RDO before the first e-invoice. BIR evaluates within 20 working days. The PTI is separate from the CAS PTU/AC. Each system needs its own PTI, and changing or migrating software needs a new or amended PTI.
  - **EIS Certification:** must be obtained within 6 months of the PTI, or the PTI can be revoked.
  - **No provider accreditation yet:** a BIR advisory of 14 Sep 2026 says no e-invoicing provider has been accredited or endorsed; provider rules will come separately.
  - **Not valid e-invoices:** invoices made in Word, Excel or Google Sheets.
  - **Downtime:** use BIR-authorized manual invoices, then replace each with an e-invoice that references it.
  - **Corrections:** issued e-invoices can never be altered. Reductions go through a credit note/memo; increases through a new e-invoice.
  - **POS and micro:** POS/CAS that only prints is non-electronic. Micro taxpayers are exempt but may opt in with a PTI.
- As of 25 Nov 2026 the 31 Dec 2026 deadline stands with no reported extension — [Daily Tribune, 25 Nov 2026](https://tribune.net.ph/2026/11/25/businesses-urged-to-prepare-for-bir-e-invoicing-deadline)

**CWT on invoices (RR 6-2026, RMC 112-2026) [RECENT] [DEADLINE]**
- RR 6-2026 was issued 6 Oct 2026, published 1 Oct and effective 16 Oct 2026.
- The CWT amount, where applicable, must appear as a separate line on every invoice. On manual invoices, "Less: Withholding Tax" must be stamped. The stated purpose is to help sellers track Form 2307 and reduce CWT mismatches — [Grant Thornton PH](https://www.grantthornton.com.ph/insights/articles-and-updates1/lets-talk-tax/a-new-bir-invoice-requirement-for-business-compliance/)
- RMC 112-2026 (22 Oct 2026) sets the system deadlines:
  - **31 Dec 2026:** CAS, CBA and e-invoicing systems covered by mandatory e-invoicing.
  - **31 Mar 2027:** CRM, POS and other systems not yet covered.
- Until then, the CWT phrase and amount may be stamped or handwritten.
- The CWT change is a "Limited System Change" that needs no new registration or accreditation, though notification rules still apply. Where no CWT applies, the field can be blank, "N/A" or "0.00" — [Daily Tribune, 23 Oct 2026](https://tribune.net.ph/2026/10/23/bir-extends-deadlines-for-new-cwt-invoicing-rules)

### Inferences
- **Can software issue invoices without BIR registration?** No, not as the taxpayer's official invoicing system. CRM/POS software needs vendor accreditation plus taxpayer registration (PTU/eAccReg). CAS-type invoicing software needs an AC. E-invoices additionally need a PTI and EIS Certification.
- **The unregistered route.** A vendor can ship unregistered software only as an internal job-order, quotation or tracking tool. The shop would then issue BIR-registered manual or loose-leaf invoices (with an Authority to Print) as the legal document. This is a common pragmatic route for micro print shops.
- **If the vendor's product issues the invoice.** Under the strict letter of RR 11-2025 and RMC 98-2026, a print shop that is Small or above and uses CAS or invoicing software (rather than POS) is in the 31 Dec 2026 e-invoicing group. That makes EIS/JSON/JWS transmission and PTI support near-mandatory product features in 2027. A product registered as POS/CRM is currently deferred.
- **Must-have features for a BIR-registrable product:**
  - Non-resettable grand total; gapless invoice series per terminal/branch
  - X-reading and Z-reading; e-journal; audit log; backend sales reports and sales book
  - Reprint marking
  - VAT, VAT-exempt and zero-rated breakdown; senior citizen/PWD discounts
  - CWT line (RR 6-2026)
  - Credit/debit memos instead of editing invoices
  - Manual-invoice fallback reconciliation
  - Multi-branch TIN branch codes; machine identification number (MIN) and serial number fields

### Gaps
- The full RR 7-2024 Sec. 6(B) itemised list of invoice fields (for example the buyer address/TIN rules for non-VAT buyers, and the ₱1,000 threshold sometimes cited) was not obtained from the primary text.
- It is unclear whether CRM/POS still needs a PTU after RMC 5-2021 / RMO 9-2021 versus RMO 24-2023. The sources conflict, and the current ORUS-based process was not confirmed.
- There is no official BIR EIS API specification URL in these notes, and no list of EIS-certified providers exists (BIR says none are accredited).
- RR 26-2025 lets the Commissioner extend the 31 Dec 2026 deadline again. A late-December extension is possible but has not been reported.
- The EOPT change to the books/records retention period (5 vs 10 years) was not verified.

---

## 3. VAT vs non-VAT, 3% percentage tax, 8% option, taxpayer size, BMBE

### Takeaway
The VAT registration threshold is ₱3,000,000 in annual gross sales. Non-VAT sellers pay percentage tax (Sec. 116) or elect the 8% gross income tax (individuals only, above a ₱250,000 exemption), which replaces both graduated income tax and percentage tax.

Since 2024, EOPT taxpayer size classes drive which obligations apply:
- **Micro** (under ₱3M): exempt from e-invoicing; reduced penalties.
- **Small** (₱3M to under ₱20M), **Medium** (₱20M to under ₱1B), **Large** (₱1B and above).

BMBE (assets of ₱3M or less) gives an income-tax exemption via a free DTI Certificate of Authority.

### Cited Findings
- **8% option:**
  - Available to self-employed individuals whose gross sales/receipts do not exceed the **₱3,000,000 VAT threshold** and who are not VAT-registered.
  - Replaces graduated rates and Sec. 116 percentage tax (3% of gross quarterly sales); applies to gross above ₱250,000.
  - Elected in the Q1 return and irrevocable for the year; not available to taxpayers subject to other percentage taxes.
  - Source is dated 2018 — [PwC PH "Making a choice — for good"](https://www.pwc.com/ph/en/tax/tax-publications/taxwise-or-otherwise/past-issues/making-a-choice-for-good.html)
- **EOPT classification** (gross sales net of VAT, business income only): Micro under ₱3M; Small ₱3M to under ₱20M; Medium ₱20M to under ₱1B; Large ₱1B and above. Micro and small taxpayers get a 2-page ITR, 10% civil penalty and reduced interest and fines — [PwC PH](https://www.pwc.com/ph/en/tax/tax-publications/taxwise-or-otherwise/2024/new-taxpayer-classifications-under-the-eopt-law.html)
- **Micro taxpayers** (under ₱3M under RR 8-2024) are exempt from mandatory e-invoicing — [Aureada Law on RMC 98-2026](https://www.aureadalaw.com/post/bir-electronic-invoicing-rules-under-rmc-no-98-2026-what-philippine-businesses-need-to-know-before)
- **BMBE (RA 9178 as amended by RA 10644):**
  - Eligibility: total assets of ₱3M or less (loans included, land excluded); covers production, manufacturing, trading or services.
  - Benefits: income tax exemption on operations income; exemption from the Minimum Wage Law (social security and health benefits still apply); credit-window priority; LGUs encouraged to reduce local taxes.
  - Registration: free at the Negosyo Center/DTI. The Certificate of Authority is valid for 2 years and renewable — [DTI BMBE flyer](https://esigaw.dti.gov.ph/wp-content/uploads/2024/07/Updates-BMBE-Flyer.pdf)

### Inferences
- Tax settings the software needs:
  - Per-tenant tax profile: VAT (12% shown separately) or non-VAT. Non-VAT invoices need different wording and no VAT line.
  - Taxpayer size class.
  - 8% versus percentage-tax regime, for reports only.
  - A BMBE flag. BMBE affects income tax, not invoicing obligations.
- A running gross-sales tracker that warns when a tenant nears ₱3M is useful. Crossing it triggers mandatory VAT registration and reclassification from Micro to Small, which can bring the shop into the e-invoicing scope if it uses invoicing software.

### Gaps
- The current percentage tax rate was not confirmed from a 2025–2026 primary source. CREATE's temporary 1% ran from Jul 2020 to Jun 2023, after which the rate reverted to 3%; this is from background knowledge, not sourced here.
- I found no primary source stating that the BMBE income-tax exemption still applies after later tax reforms. It is assumed still in force per DTI's 2024 flyer.

---

## 4. Data Privacy Act (RA 10173) obligations

### Takeaway
A print shop is a personal information controller (PIC), and a SaaS vendor is a personal information processor (PIP).
- **Registration with the NPC** is mandatory only at 250 or more employees, when processing sensitive personal information of 1,000 or more individuals, or for high-risk processing or automated decision-making.
- **Smaller entities** file a Sworn Declaration and Undertaking (SDAU) instead.
- **Applies to all:** breach notification within 72 hours and reasonable security measures. Customer TINs and IDs on invoices count as sensitive personal information.

### Cited Findings
- NPC Circular 2022-04: PICs/PIPs with 250 or more employees, those processing sensitive personal information of 1,000 or more individuals, or those doing high-risk processing must register their data processing systems. Automated decision-making is registered in all instances. Those below the thresholds submit a notarized SDAU via the NPCRS, which does not exempt them from the Act — [Respicio commentary](https://www.respicio.ph/commentaries/does-a-small-business-need-to-register-with-the-national-privacy-commission); primary text: [NPC Circular 2022-04](https://privacy.gov.ph/wp-content/uploads/2023/05/Circular-2022-04.pdf)
- Sensitive personal information includes government ID numbers, tax returns, age, marital status, health, education and licenses — [Respicio](https://www.respicio.ph/commentaries/does-a-small-business-need-to-register-with-the-national-privacy-commission)
- Breach notification is due within 72 hours of knowledge or reasonable belief of a breach. The organization needs an incident management policy — [Respicio](https://www.respicio.ph/commentaries/does-a-small-business-need-to-register-with-the-national-privacy-commission)
- Failure to register carries a fine of ₱50,000–₱200,000 under NPC Circular 2022-01, with a cap of ₱5M per act, plus possible cease-and-desist orders — [Respicio](https://www.respicio.ph/commentaries/does-a-small-business-need-to-register-with-the-national-privacy-commission)
- Organizations need written retention periods, access controls, staff training and written contracts with vendors that process data — [Respicio](https://www.respicio.ph/commentaries/does-a-small-business-need-to-register-with-the-national-privacy-commission)

### Inferences
- The vendor should supply:
  - A data processing agreement (outsourcing contract) template
  - Role-based access, encryption and audit logs
  - Configurable retention that respects the longer BIR records-retention periods
  - Export and deletion tools for data-subject requests
  - A breach-notification runbook
- Print-specific risk: customer-uploaded artwork can contain personal data, for example IDs, school IDs and wedding invitations.

### Gaps
- Respicio is a secondary commentary. The NPC Circular 2022-04 PDF was not fetched directly in this session, and no 2025–2026 NPC updates were checked.

---

## 5. Government and school procurement (PhilGEPS, RA 12009)

### Takeaway
Government agencies, SUCs and LGUs buy printing under the New Government Procurement Act (RA 12009, July 2024; IRR 2025). Small Value Procurement goes up to about ₱2M for national agencies and larger LGUs, with lower limits for smaller LGUs and barangays. It needs price quotations, PhilGEPS registration, a mayor's permit and BIR documents. Payments arrive net of withholding taxes, so CWT/2307 tracking and PO/receivables support matter.

### Cited Findings
- RA 12009 (20 Jul 2024) and its IRR (Feb 2025) strengthen PhilGEPS and integrate e-procurement end to end, from planning through payment. New modalities include Competitive Dialogue, Direct Acquisition, Direct Sales and Framework Agreements — [GPPB NGPA Primer](https://www.gppb.gov.ph/wp-content/uploads/2025/07/NGPA-Primer.pdf); [IRR (lawphil)](https://www.lawphil.net/statutes/repacts/ra2025/irr_12009_2025.html)
- SVP ceiling is up to ₱2,000,000 for national agencies, GOCCs, SUCs and larger LGUs, lower for smaller LGUs, and about ₱100,000 for barangays. Direct Acquisition goes up to about ₱200,000.
- SVP requires at least 3 quotations, PhilGEPS registration, a mayor's permit and BIR documents. A pre-bid conference is mandatory at an approved budget for the contract (ABC) of ₱3M or more — [Respicio commentary](https://www.respicio.ph/commentaries/minimum-amount-for-competitive-bidding-in-government-procurement). This is a secondary source; it advises confirming with GPPB issuances.
- GPPB Resolution No. 10-2026 on documentary requirements exists — [GPPB](https://www.gppb.gov.ph/wp-content/uploads/2026/06/Approved_GPPB-Resolution-No.-10-2026-Documentary-Requirements.pdf). Its contents were not reviewed.

### Inferences
- Features for government and school clients:
  - Quotation/RFQ generation
  - PO capture with PO numbers on invoices
  - Delivery receipts and acceptance (inspection) tracking
  - Receivables aging for payments that typically come after inspection and acceptance
  - CWT and VAT-withholding deductions on collections; Form 2307 tracking
- Private schools and corporates commonly issue POs with credit terms, but this is not sourced here.

### Gaps
- Government payment timelines (for example days from acceptance to payment), the government's final VAT withholding rate on purchases, and current exact SVP thresholds from the IRR annex were not confirmed from primary text.
- No source found on DepEd or school-specific printing procurement practice.
