# PBMS agile delivery plan

This plan covers the build of PBMS, from customer interviews through to the web version. It builds on the research in [`../research/ph-print-shop-operations.md`](../research/ph-print-shop-operations.md) and the design in [`../design/system-design.md`](../design/system-design.md).

**How we work:** Scrum-style 2-week sprints. Each sprint has planning, a short daily standup, a review with a pilot shop owner whenever possible, and a retro. The backlog is ordered by value over effort. The research left gaps, so the first sprint is discovery, and every release ends with a pilot-feedback loop.

Status: draft v0.1, 2 Dec 2026. Dates assume a team of 2–3 developers plus a part-time designer/PM, starting 5 Jan 2027.

---

## 1. Release roadmap

| Release | Target | What ships | Deployment |
|---|---|---|---|
| **R0: Discovery** | Sprint 0 (Jan 2027) | 20–30 owner interviews, clickable prototype, validated MVP scope, pricing test | n/a |
| **R1: MVP local** | End of Sprint 6 (~Apr 2027) | Quote → job order → proof → payment → release, job board, basic inventory, daily cash close, reports, installer and backups | Windows LAN install, 3–5 pilot shops |
| **R1.1: Pilot hardening** | Sprints 7–8 (~May 2027) | Pilot fixes, per-roll tarp inventory, AR aging and Form 2307 tracking, SMS "ready for pickup", Filipino labels | 10–20 paying shops |
| **R2: Hybrid cloud** | Sprints 9–12 (~Jul 2027) | Cloud account and licensing, encrypted cloud backup, owner remote dashboard (read-only), update feed, multi-branch | Local plus cloud companion |
| **R3: Multi-tenant web** | Sprints 13–17 (~Sep 2027) | Same app hosted with `TENANCY=multi`, sign-up, subscription billing, local-to-cloud migration tool | Web SaaS plus the local edition |
| **R4: Compliance & payments** | Sprints 18+ (Q4 2027 onward) | BIR-accredited invoicing (POS/CRM), CWT line, EIS e-invoicing adapter, QR Ph gateway, customer portal | Both editions |

R4 can move earlier if most pilot shops turn out to be VAT-registered (see the risks in section 6).

## 2. Epics

| # | Epic | Release | Value |
|---|---|---|---|
| E0 | Discovery and validation | R0 | De-risks the whole plan |
| E1 | Platform foundation (monorepo, CI, DB, tenancy, auth, audit) | R1 | Enables everything; makes the web port cheap |
| E2 | Customers | R1 | Repeat B2B clients, fast lookup |
| E3 | Catalog and pricing engine | R1 | Core differentiator: correct quotes in seconds |
| E4 | Quotes | R1 | Messenger-ready quotes |
| E5 | Job orders and claim stubs | R1 | Never lose an order |
| E6 | Production board and proofs | R1 | Run the floor, fewer reprints |
| E7 | Payments, cash sessions and receivables | R1 / R1.1 | Track every peso, reduce leakage |
| E8 | Inventory | R1 (basic) / R1.1 (rolls) | Know materials, fewer stock-outs |
| E9 | Reports and dashboard | R1 | Owner visibility |
| E10 | Installer, updates, backup and support | R1 | Local install that just works |
| E11 | Notifications (SMS / Messenger) | R1.1 / R2 | Fewer unclaimed jobs |
| E12 | Cloud companion and licensing | R2 | Remote owner view, off-site backup, revenue control |
| E13 | Multi-tenant web and billing | R3 | Scale without installs |
| E14 | BIR invoicing and e-invoicing | R4 | Serve VAT and larger shops |
| E15 | Online payments and customer portal | R4 | Automatic reconciliation, web-to-print path |

## 3. MVP scope (R1)

**In:**

- Customers with types (walk-in, school, company, LGU, campaign, reseller) and terms.
- Product templates with four pricing strategies: AREA, MATRIX, QTY_TIER and UNIT. Add-ons (layout, eyelets, rush %) and minimums.
- Quote calculator, saved quotes, and quote → JO in one click. Share the quote as an image or PDF.
- Job orders with gapless numbers, channel, due date and time, rush flag, attachments, and a printed claim stub (80 mm and A4).
- Job board (Kanban) with configurable stages per product type and live updates.
- Proof versions, approved or revise decisions, and a revision count.
- Payments: downpayment, partial and full, with method (cash, GCash, Maya, bank, QR Ph), reference number and screenshot. Balance tracking and a release gate.
- Cash session open and close with expected-versus-counted and a per-method summary.
- Inventory basics: materials, receive, usage per JO, waste or adjust with a reason, low-stock list.
- Reports: daily sales, unpaid balances, unclaimed jobs, sales by product and customer type.
- Users, multi-role, PIN switch, owner-approval actions, audit log.
- Tax profile setting, an `invoice_ref` field, and a "missing invoice ref ≥ ₱500" report.
- Windows installer, auto-start service, `pbms.local`, nightly backup plus copy-to-USB, signed update.

**Out of MVP:** customer login or portal, Messenger API, payment gateway, BIR invoice issuance, multi-branch, payroll, accounting ledger, delivery and rider app, Shopee and Lazada sync.

## 4. Sprint plan

Velocity assumption: about 30 points per sprint for 2–3 developers. Point totals are indicative, and the plan is re-cut after Sprint 0.

### Sprint 0: Discovery and setup (2 weeks)

- **Interviews:** 20–30 owners and staff across tarp, document and shirt shops, in NCR, CALABARZON and one province. Interview script themes:
  - how orders are logged
  - lost and unclaimed orders
  - leakage
  - payment methods
  - VAT status
  - devices
  - willingness to pay
- **Clickable prototype:** quote → JO → board → payment, tested with 5 owners.
- **Pricing test:** three price points (₱499, ₱999 and ₱1,499 a month, plus a one-time license option).
- **Tech setup:**
  - monorepo
  - CI on GitHub Actions
  - Postgres with Drizzle
  - lint and test harness
  - an ADR review
- **Tax check:** a PH tax adviser confirms the ADR-0003 approach.
- **Exit criteria:**
  - a validated MVP backlog
  - 3–5 shops committed to the pilot
  - the decision on the LAN app versus a desktop app confirmed

### Sprint 1: Foundation and customers

- Tenancy context, UUIDv7, base entity, migrations, and RLS policies tested in CI (E1).
- Users, roles, PIN and password auth, sessions, permission guard, audit log (E1).
- Customer CRUD and fast search by phone or name (E2).
- App shell, PWA, layout and navigation (E1).
- **Demo:** log in at the counter, add a school customer, and see the audit trail.

### Sprint 2: Pricing engine and catalog

- Pricing engine with AREA, MATRIX, QTY_TIER and UNIT, plus add-ons and minimums. Property-based tests (E3).
- Material and product template admin, and a starter price list seeded for tarp, documents, shirts, IDs and stickers (E3).
- Quote calculator UI with a live breakdown (E4).
- **Demo:** quote a 3×6 ft 13 oz tarp with eyelets and rush, 120 pages Long B/W, and 40 sublimation shirts.

### Sprint 3: Quotes and job orders

- Saved quotes, quote image or PDF for Messenger, and quote → JO (E4).
- Job orders: gapless numbering, channel, due date, rush, attachments (E5).
- Claim stub print in 80 mm and A4 (E5).
- **Demo:** a Messenger order becomes a JO with a printed stub in under a minute.

### Sprint 4: Production board and proofs

- Stage workflows per product type and the status machine (E6).
- Kanban board with SSE live updates, rush and overdue highlights, assignment (E6).
- Proof upload, versions, and the approve or revise loop (E6).
- **Demo:** the layout artist uploads proof v2, the customer approves, and the job moves to Printing on every screen.

### Sprint 5: Payments, cash and inventory

- Payments (DP, partial, full), methods and reference numbers, screenshot upload, balance, and release gate with owner override (E7).
- Cash session open and close, and the daily summary by method (E7).
- Inventory basics: materials, receive, usage per JO, waste or adjust, low-stock list (E8).
- **Demo:** a 50% GCash DP, the balance collected in cash at release, and the cash count matching.

### Sprint 6: Reports, installer and pilot readiness

- Reports: daily sales, unpaid balances, unclaimed jobs, sales by product or customer type, and the missing invoice-ref report (E9).
- Windows installer (Inno Setup, bundled Node SEA and Postgres, WinSW service, firewall, mDNS), nightly backup, copy-to-USB, restore (E10).
- Signed update mechanism, support bundle, onboarding wizard (shop info, tax profile, users, price list) (E10).
- Bug bash and performance pass on low-end Android (E1).
- **Release R1:** install at 3–5 pilot shops, with on-site onboarding.

### Sprints 7–8: Pilot hardening (R1.1)

- Fixes from pilot feedback (reserve about 40% capacity).
- Per-roll tarp inventory (width and remaining length) with auto-suggested usage from job area (E8).
- AR aging, PO numbers, Form 2307 tracking, statement of account (E7).
- SMS "ready for pickup" and "balance due" through an SMS gateway via the outbox (E11).
- Filipino and Taglish UI labels.

### Sprints 9–12: Hybrid cloud (R2)

- Cloud account, license key activation and online check (E12).
- Outbox → cloud event sync and an owner mobile dashboard (read-only) (E12).
- Encrypted cloud backup and restore (E12).
- Multi-branch: branches, per-branch sequences, stock transfer, consolidated reports (E1/E8/E9).

### Sprints 13–17: Multi-tenant web (R3)

- Cloud adapters: S3 file storage, OIDC login, tenant resolution by subdomain (E13).
- Self sign-up, trial, subscription billing through PayMongo or Xendit (E13).
- Migration tool from the local edition to the cloud (tenant dump → load, files → S3) (E13).
- Security review, load test (2,000 simulated tenants), observability, SLOs (E13).

### Sprints 18+: Compliance and payments (R4)

- BIR POS/CRM accreditation: required features, sworn statement, demo (E14).
- CWT line (RR 6-2026), then an EIS e-invoicing adapter, or a partner with an accredited provider (E14).
- QR Ph and GCash payment links with automatic reconciliation, and a customer status and payment portal (E15).

## 5. Definition of Done

- Code reviewed, with tests (unit for the domain, API tests, E2E for the main flows). CI is green, including the multi-tenant RLS suite.
- Money and stock writes are idempotent and audited.
- Works on a 1366×768 counter PC and a 2 GB Android phone.
- Migrations are forward-only and tested against a copy of pilot data.
- User-facing text is reviewed for clarity, and docs and the changelog are updated.
- Demoed in sprint review, ideally to a pilot owner.

## 6. Risks and mitigations

| Risk | Likelihood | Mitigation |
|---|---|---|
| Pain points assumed from desk research are wrong (no owner-voice data found) | Medium | Sprint 0 interviews. Re-order the backlog before Sprint 1 |
| Shops won't keep a PC on as a server | Medium | Validate in Sprint 0. Fall back to cloud-first (R3 sooner) for PC-less shops |
| Many pilots are VAT-registered and need software-issued invoices | Medium | Pull E14 forward. Partner with an accredited POS or e-invoicing provider |
| BIR rules change (e-invoice scope, CWT line) | High | Invoicing behind a port. Track BIR issuances monthly |
| Installer and support burden | Medium | Self-healing service, support bundle, remote assist, onboarding checklist |
| Low willingness to pay | Medium | Pricing test in Sprint 0. Free tier for 1 user. Value metrics (balances collected, reprints avoided) |
| Peak-season load (elections, graduation) at pilot shops | Low | Performance test at 500 JOs a day. Don't release during known peaks |

## 7. Metrics

- **Activation:** a shop creates 20+ JOs in its first week.
- **Retention:** weekly active shops, and JOs per shop per week.
- **Value:**
  - unpaid balance reduced
  - unclaimed jobs reduced
  - quote time (target under 30 s)
  - reprints per 100 JOs
- **Business:** pilot to paid conversion, and monthly revenue per shop.

## 8. Open questions for the product owner

1. Is the first target segment tarp-led general print shops, or shirt shops? The research suggests shirts are the highest income line and tarp is the highest volume.
2. Pricing model for the local edition: a monthly subscription, or a one-time license plus a yearly update fee?
3. Are 2–3 developers starting January 2027 realistic? The sprint dates scale with team size.

Decided: v1 is a LAN web app on the counter PC (ADR-0001, accepted 2 Dec 2026).
