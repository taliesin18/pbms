# PBMS system design

**PBMS (Print Business Management System)** is shop-management software for Philippine print shops: tarpaulin and large format, document printing, shirt printing, stickers, IDs and signage.

This design is based on the research in [`docs/research/ph-print-shop-operations.md`](../research/ph-print-shop-operations.md). The delivery plan is in [`docs/plan/agile-plan.md`](../plan/agile-plan.md). Key decisions are recorded as ADRs in [`docs/design/adr/`](adr/).

Status: draft v0.1 (2 Dec 2026). The assumptions marked **[validate]** must be confirmed in Sprint 0 owner interviews.

---

## 1. Problem and product thesis

PH print shops run on chat apps, a per-square-foot formula, GCash downpayments and a notebook or job-order pad. The two kinds of software available to them both miss:

| Option | Why it fails PH print shops |
|---|---|
| Global print MIS (shopVOX, Printavo, YoPrint, DecoNetwork) | $79–249/mo plus per-user fees, billed in USD, no GCash/Maya, no BIR invoicing, apparel or US sign-shop focus |
| PH retail POS (StoreHub, UTAK, Loyverse) | Built for fixed-price items. Has no job orders, no area pricing, no proofs, no downpayment and balance tracking |

**Thesis:** a PH-priced (₱500–1,500/mo) job-order system that does five things well:

1. **Quote correctly in seconds.** Price by area for tarps, by matrix for documents and by quantity tier for shirts, with layout and rush add-ons.
2. **Never lose an order.** Every Messenger, Viber or walk-in order becomes a numbered job order with a claim stub.
3. **Track every peso.** Record the downpayment, the balance and each payment by rail (cash, GCash, Maya, bank, QR Ph), with a daily cash count.
4. **Run the floor.** A job board shows each job's stage (layout, proof, print, finish, ready, released) and flags rush jobs.
5. **Know the materials.** Tarp is tracked by roll and length, ink by litre, and blanks by size and colour, with low-stock alerts.

BIR-accredited invoicing and e-invoicing come in a later phase (see [ADR-0003](adr/0003-bir-scope-v1.md)).

## 2. Users and roles

One person often holds several roles, so a user account can hold multiple roles.

| Role | Main jobs |
|---|---|
| Owner | Sets prices, sees all money and reports, manages users, approves voids and discounts |
| Front desk / cashier | Takes orders, quotes, collects payments, releases jobs, closes the daily cash count |
| Layout artist | Picks up layout jobs, uploads proofs, records customer approval |
| Operator / finisher | Moves jobs through print and finishing, logs material usage and waste |
| Rider (later) | Sees delivery jobs, marks them delivered, records COD collected |

Customers do not log in during v1. They get a claim stub with a job number, plus status messages (from v1.1).

## 3. Requirements

### Functional (MVP)

- **Customers:** individual, school, company, LGU or government, politician or campaign, reseller. Stores contact, TIN (optional), default terms and notes. Fast lookup by phone number or Messenger name.
- **Catalog and pricing engine:** product templates with a pricing strategy (see 5.3). Material grades (10/13/15 oz tarp, sticker vinyl and so on), add-ons (eyelets, frame, lamination, layout fee, rush) and minimums.
- **Quotes:** created from the calculator, convertible to a job order in one click, printable or shareable as an image or PDF for Messenger.
- **Job orders (JO):** gapless JO numbers per branch, line items, due date and time, rush flag, attached files, channel (walk-in, Messenger, Viber, phone, Lazada/Shopee, email), and a printed claim stub.
- **Production board:** a Kanban by stage with a configurable workflow per product type. Shows overdue and rush highlights and who is assigned.
- **Proofs:** upload a proof image or PDF, mark it sent, record approval or a revision request (who, when, note). Revision count is tracked.
- **Payments:** multiple payments per JO (downpayment, partial, full), each with a method and reference number and an optional proof screenshot. Balance due is computed. Refunds and voids need owner approval.
- **Receivables:** AR aging for terms customers (schools, LGUs, corporates), PO number captured, Form 2307 received flag.
- **Inventory:** materials with units, rolls with width and remaining length, auto-deduction from job usage (a suggestion the operator confirms), manual adjustments with a reason (waste, damage, count), reorder level.
- **Cash management:** daily cash count, Z-style end-of-day summary by method, petty cash out.
- **Reports:** daily sales, sales by product and customer type, unpaid balances, unclaimed jobs, material usage versus sales.
- **Admin:** users, roles, PIN login for fast switching at the counter, branch and shop settings, tax profile (VAT or non-VAT), audit log.

### Non-functional

| Concern | Target |
|---|---|
| Works without internet | 100% of core flows (quote → JO → payment → release) on LAN only |
| Power loss | No data loss beyond the in-flight request. The DB uses WAL and fsync, and a UPS is recommended. Automatic recovery on reboot |
| Devices | Windows 10/11 counter PC as the server. Any modern browser, Android phones of 2 GB RAM or more, 1366×768 screens |
| Speed | Quote calculation under 100 ms. Page load under 1 s on LAN |
| Scale (local) | 1 shop, 1–3 branches later, 2–15 concurrent users, about 50–500 JOs a day, 5 years of data (2–3 GB with files) |
| Scale (web, phase 3) | 1,000–10,000 tenants. Designed to run as one Postgres cluster plus object storage |
| Backup | Automatic nightly local backup plus USB copy. Optional encrypted cloud backup from v1.1 |
| Security | Per-user accounts, hashed PINs and passwords, role-based permissions, an append-only audit log for money and inventory changes |
| Privacy | Data Privacy Act: minimal personal data, export and delete per customer, DPA template, 72-hour breach procedure |
| Localization | English UI first, with Filipino labels later. PHP currency, Short (8.5×11) and Long (8.5×13) paper sizes, feet and inch units |
| Supportability | Remote support bundle (logs plus DB stats, no customer data) and a one-click update |

### Constraints

- Small team, fast MVP. One language across the stack.
- Shops have low IT skill, so installs must be one click and self-healing.
- Internet is unreliable (brownouts, prepaid mobile data).
- The v1 local codebase must become multi-tenant web without a rewrite ([ADR-0002](adr/0002-postgres-and-tenant-id-from-day-one.md)).

## 4. High-level architecture

### 4.1 Phase 1: local LAN install

```
             Shop LAN / Wi-Fi (no internet required)
 ┌────────────────────────────────────────────────────────────────┐
 │                                                                │
 │  Counter PC (Windows) = "PBMS Server"                          │
 │  ┌──────────────────────────────────────────────────────────┐  │
 │  │ PBMS Service (Windows service, auto-start)               │  │
 │  │  ┌────────────┐  ┌──────────────┐  ┌──────────────────┐  │  │
 │  │  │ Web UI     │  │ API (Fastify)│  │ Background jobs  │  │  │
 │  │  │ (static    │  │ /api/v1/*    │  │ backups, outbox, │  │  │
 │  │  │  PWA)      │  │ + realtime   │  │ alerts           │  │  │
 │  │  └────────────┘  │ (SSE)        │  └──────────────────┘  │  │
 │  │                  └──────┬───────┘                        │  │
 │  │          ┌──────────────┴──────────┐                     │  │
 │  │          │ PostgreSQL 16 (bundled) │  files/ (proofs,    │  │
 │  │          │ localhost only          │  attachments)       │  │
 │  │          └─────────────────────────┘                     │  │
 │  └──────────────────────────────────────────────────────────┘  │
 │        ▲ http://pbms.local:8080 (mDNS) or http://192.168.x.x   │
 │        │                                                       │
 │  Layout PC (browser)   Owner phone (PWA)   Floor tablet (board)│
 │  Thermal/receipt printer (claim stubs) via counter PC browser  │
 └────────────────────────────────────────────────────────────────┘
        │ (optional, when internet exists; v1.1+)
        ▼
  PBMS Cloud: license check, encrypted backup, update feed, SMS/Messenger relay
```

**Why a LAN web app rather than a desktop app:** most shops have a counter PC, a layout PC and phones, and a single-PC desktop app cannot serve them all. A browser UI served from the shop is also exactly the UI the web version will use. See [ADR-0001](adr/0001-local-first-lan-web-app.md).

### 4.2 Phase 3: multi-tenant web, same code

```
 Browser / PWA ──► CDN (static UI) ──► API pods (same Fastify app, TENANCY=multi)
                                           │
                       ┌───────────────────┼───────────────────────┐
                       ▼                   ▼                       ▼
            Managed PostgreSQL     Object storage (S3/R2)   Queue/worker (same
            (RLS on tenant_id)     (files, proofs)          job code, pg-boss)
```

What changes between phase 1 and phase 3 is **configuration plus adapters**. The domain code does not change:

| Concern | Local adapter (phase 1) | Cloud adapter (phase 3) |
|---|---|---|
| Tenancy | `TENANCY=single`: one fixed tenant row | `TENANCY=multi`: tenant from subdomain or JWT, Postgres RLS |
| Auth | Local users, PIN and password, session cookie | Same plus email login, OIDC (Google), invites |
| Files | `LocalDiskStorage` (`files/`) | `S3Storage` (R2/S3), signed URLs |
| Jobs and queue | pg-boss on local Postgres | pg-boss on managed Postgres (same code) |
| Notifications | Outbox table, sent when online | Same outbox, sent immediately |
| Licensing and billing | Offline license key, periodic online check | Subscription billing (PayMongo/Xendit) |
| Updates | Signed installer downloaded by the updater | CI/CD deploy |
| Backups | pg_dump to local disk and USB, optional cloud | Managed PITR |

### 4.3 Phase 2 bridge: hybrid (optional cloud companion)

Before full web, a **one-way sync** pushes an event outbox from each local server to the cloud. It gives the owner a remote phone dashboard (today's sales, unpaid balances, job board read-only) and off-site backup. Because every row has a UUIDv7 ID and a `tenant_id`, the same rows can later be **migrated into the multi-tenant cloud DB with no ID remapping**. That is how existing local customers move to web.

## 5. Deep dive

### 5.1 Tech stack

| Layer | Choice | Reason |
|---|---|---|
| Language | TypeScript everywhere | One language for UI, API and shared domain. Large hiring pool in PH |
| Monorepo | pnpm workspaces + Turborepo | `apps/server`, `apps/web`, `packages/domain`, `packages/db`, `packages/ui` |
| API | Node 22 LTS + Fastify + Zod | Fast, typed, small. Runs identically as a Windows service and in a container |
| DB access | Drizzle ORM + SQL migrations | Typed SQL, Postgres-native, migrations committed to the repo |
| DB | PostgreSQL 16 everywhere | Same engine local and cloud, RLS for tenancy, robust under power loss ([ADR-0002](adr/0002-postgres-and-tenant-id-from-day-one.md)) |
| Background jobs | pg-boss | Queue on Postgres, so there is no Redis to install locally |
| Realtime | Server-Sent Events | Job board live updates. Simpler than WebSockets, works through proxies |
| UI | React + Vite + TanStack Router/Query + Tailwind, PWA | Fast on low-end Android, installable, caches the shell |
| Printing | Browser print with CSS for 58/80 mm thermal and A4/Short | No driver integration needed for v1 |
| Packaging | Node SEA binary + bundled Postgres + WinSW service + Inno Setup installer | One `.exe` installer, auto-starts, survives reboot |
| Tests | Vitest (domain/API), Playwright (E2E) | Pricing engine gets property-based tests |
| CI | GitHub Actions: lint, test, build installer artifact, Docker image | The same build feeds local and cloud |

### 5.2 Module boundaries (modular monolith)

```
packages/domain/
  customers/      Customer, contact, segment, terms
  catalog/        ProductTemplate, Material, AddOn, PriceRule
  pricing/        Pure functions: quote(lineSpec, rules) -> PriceBreakdown
  quotes/         Quote, QuoteLine -> converts to JobOrder
  orders/         JobOrder, JobLine, status machine, claim stub
  production/     Stage workflow per product type, assignments
  proofs/         ProofVersion, approval record
  payments/       Payment, Refund, balance, AR aging, 2307 tracking
  inventory/      StockItem, Roll, StockMovement, reorder rules
  cash/           CashSession (open/close), CashMovement
  invoicing/      InvoiceRef (v1: manual booklet number) -> BIR invoicing (v2)
  reporting/      Read models / SQL views
  identity/       Tenant, Branch, User, Role, Permission, Session
  audit/          AuditEvent (append-only)
  platform/       ports: Clock, IdGen, FileStorage, Notifier, TenantContext
```

The rules:

- The domain has no imports from Fastify, the DB or the filesystem. It talks only through ports.
- Modules call each other through exported service interfaces, never through each other's tables.
- Each module can become a service later, but nothing gets split before there is a reason to.

### 5.3 Pricing engine

This is the product's core differentiator. It is pure, deterministic and fully unit-tested. Each product template has one strategy:

| Strategy | Formula | Example |
|---|---|---|
| `AREA` | `max(w×h, minArea) × rate[material]`, with sizes rounded up to the increment (e.g. 0.5 ft) | 3×6 ft 13 oz tarp at ₱18 = ₱324 |
| `MATRIX` | `rate[paperSize][colorMode][coverage] × pages × copies`, volume tier override | Long B/W 120 pages → bulk ₱1.50 |
| `QTY_TIER` | `tierPrice(qty) + Σ printLocations × locRate` | 40 sublimation shirts → ₱280 each + back print ₱50 |
| `UNIT` | `unitPrice × qty` | PVC ID ₱75 double side |
| `CUSTOM` | Manual price with mandatory reason | One-off signage |

Add-ons can be flat (layout ₱300), per-unit (eyelets every 2 ft of perimeter, computed), or a percentage (rush +40%). Customer-type discounts are applied last. Totals are rounded to the peso by default (configurable).

The output is a **`PriceBreakdown`** (line items plus the rules applied) stored on the quote and JO. Every price is explainable and reproducible even after the price list changes. Each breakdown also stores a **material cost estimate**, which lets the owner see margin per job.

All money is stored as **integer centavos** (`bigint`). There are no floats anywhere.

### 5.4 Job order lifecycle

```
DRAFT ─► CONFIRMED ─► LAYOUT ─► PROOF_SENT ─► APPROVED ─► PRINTING ─► FINISHING ─► READY ─► RELEASED
             │           ▲           │                                               │
             │           └─REVISION──┘                                               └─► UNCLAIMED (after N days)
             └─► CANCELLED (owner approval if payments exist → refund/forfeit record)
```

- The stages are configurable per product type. A walk-in photocopy goes straight from CONFIRMED to READY.
- The release gate: a JO cannot go to RELEASED with a balance due unless the customer is on terms or the owner overrides (audited).
- A **claim stub** (JO number, customer, due date, balance) prints on confirm. Release requires the stub or a lookup by phone number.

### 5.5 Core data model (abridged)

Every table carries `id uuid (v7)`, `tenant_id uuid not null`, `created_at`, `updated_at`, `created_by`, and `version int` for optimistic locking.

```
tenant(id, name, tax_profile{vat|non_vat|8pct}, tin, size_class)
branch(id, tenant_id, code, name, address, jo_prefix)
user(id, tenant_id, name, pin_hash, password_hash, active)
user_role(user_id, role)                       -- many roles per user
customer(id, tenant_id, type, name, phone, messenger_name, email, tin, terms_days, notes)
material(id, tenant_id, kind{roll|liquid|piece|sheet}, name, unit, cost_per_unit, reorder_level)
roll(id, tenant_id, material_id, width_ft, length_ft_initial, length_ft_remaining, status)
product_template(id, tenant_id, name, category, strategy, config jsonb, stage_flow jsonb)
price_rule(id, tenant_id, product_template_id, material_id?, kind, params jsonb, effective_from)
quote(id, tenant_id, branch_id, customer_id, status, total_centavos, valid_until)
quote_line(id, quote_id, product_template_id, spec jsonb, breakdown jsonb, amount_centavos)
job_order(id, tenant_id, branch_id, jo_no, customer_id, quote_id?, channel, status,
          due_at, is_rush, total_centavos, paid_centavos, balance_centavos, po_no, invoice_ref)
job_line(id, job_order_id, product_template_id, spec jsonb, breakdown jsonb, qty, amount_centavos)
job_event(id, job_order_id, from_status, to_status, user_id, note, at)
proof(id, job_order_id, version, file_id, sent_at, decision{approved|revise}, decided_at, note)
file(id, tenant_id, storage_key, mime, bytes, sha256)
payment(id, tenant_id, job_order_id, kind{dp|partial|full|refund}, method{cash|gcash|maya|bank|qrph|card|check},
        amount_centavos, reference_no, proof_file_id?, cash_session_id, received_by, voided_by?)
cash_session(id, tenant_id, branch_id, opened_by, opened_at, opening_float, closed_by, closed_at, counted, expected)
stock_movement(id, tenant_id, material_id, roll_id?, job_order_id?, qty, reason{usage|waste|adjust|receive}, user_id)
withholding_cert(id, tenant_id, job_order_id, form{2307}, amount_centavos, received_at)
outbox(id, tenant_id, topic, payload jsonb, status, attempts, next_attempt_at)
audit_event(id, tenant_id, actor_id, entity, entity_id, action, before jsonb, after jsonb, at)
sequence(tenant_id, branch_id, name, next_value)          -- gapless JO numbers
```

Two denormalized fields, `paid_centavos` and `balance_centavos`, sit on `job_order`. They are updated in the same transaction as the payment insert, and a nightly check reconciles them.

### 5.6 API design

- REST, JSON, versioned at `/api/v1`. Zod schemas in `packages/domain` are shared by server and client, and an OpenAPI spec is generated from them.
- Resource examples:
  - `POST /quotes/calculate` (stateless pricing)
  - `POST /quotes`, `POST /quotes/:id/convert`
  - `POST /job-orders/:id/transition` with `{to, note}`
  - `POST /job-orders/:id/payments`
  - `POST /job-orders/:id/proofs`, `POST /proofs/:id/decision`
  - `GET /board?branch=…` (SSE stream at `/board/stream`)
  - `POST /inventory/movements`
  - `POST /cash-sessions/:id/close`
  - `GET /reports/daily?date=`
- **Idempotency key header** on every money and stock write. Retries from flaky Wi-Fi then cannot double-post a payment.
- The tenant is resolved by middleware into `TenantContext`. It is the fixed tenant locally and comes from the subdomain or token in the cloud. Every repository query is scoped by it. In the cloud, RLS adds a second, independent guard.

### 5.7 Offline, power loss and reliability

- **Clients to server:** the LAN does not need internet. The PWA caches the app shell, so if the server PC is briefly off, the UI shows "server offline". Clients do not queue writes in v1 because conflicts are not worth it. [validate: whether shops need phone-only operation when the counter PC is off]
- **Server to internet:** every external effect (SMS, Messenger notice, cloud backup, license ping) goes through the **outbox** and is retried with backoff.
- **Power loss:** Postgres with `synchronous_commit=on` and a Windows service set to auto-restart, plus a startup integrity check. Recommend a small UPS in onboarding.
- **Backups:** a nightly `pg_dump`, plus the files directory, compressed to `backups/`, 14 kept. "Copy to USB" button. From v1.1, an optional encrypted upload to the cloud. Restore is tested in CI.
- **Updates:** a signed installer. Migrations are forward-only and run on service start after an automatic pre-update backup.

### 5.8 Security and audit

- PIN (4–6 digits) for fast user switching at the counter. A password is needed for owner and admin actions. Lockout after failed attempts.
- Permission checks happen server-side per action. Voids, discounts above a threshold, release with balance and price overrides need the owner role or an owner PIN.
- `audit_event` is append-only for payments, voids, price changes, stock adjustments and status overrides. This targets the leakage pain point (unrecorded cash jobs and material pilferage) [validate].
- The local server binds to the LAN only. HTTPS on LAN is optional, using a self-signed certificate. The cloud is HTTPS only.

### 5.9 BIR and tax handling (v1)

See [ADR-0003](adr/0003-bir-scope-v1.md). v1 is a **job-order, quotation and receivables system**, not a sales-invoicing system:

- Printed documents are labelled "Job Order / Acknowledgment", never "Invoice" or "Official Receipt", and carry a "not valid as a sales invoice" footer.
- `job_order.invoice_ref` records the BIR-registered booklet invoice number the cashier issued. A report lists jobs over ₱500 with no invoice reference.
- The tenant tax profile (VAT, non-VAT or 8%) drives how prices are displayed (VAT-inclusive breakdown). The system warns when 12-month gross sales approach ₱3M.
- The `invoicing` module is a port. v2 implements a BIR-accredited CRM/POS-style invoicing adapter, and v3 adds an EIS e-invoicing adapter. Both need the non-resettable grand total, gapless series, X/Z readings, e-journal and the CWT line under RR 6-2026.

## 6. Capacity and cost estimates

- **Local:** 500 JOs/day × ~5 KB of rows ≈ 1 GB per year with indexes. Files (proof JPEGs ~300 KB) ≈ 150 MB/day at the high end. Retention is configurable and proofs older than 1 year are archived. Any 2018+ PC with 8 GB RAM and an SSD is enough.
- **Cloud (phase 3, 2,000 tenants):** about 1M JOs a month, peak about 50 requests a second. That fits one mid-size managed Postgres (4 vCPU, 16 GB) plus 2–3 small API containers. Infrastructure is estimated at ₱25–40k a month, under ₱20 per tenant, against ₱500–1,500 of revenue per tenant.

## 7. Trade-offs

| Decision | Upside | Cost / risk | Revisit when |
|---|---|---|---|
| LAN web app instead of desktop app | Multi-device, same UI as the future web version | Needs a server PC to stay on, plus mDNS and firewall setup in the installer | Many shops have only one PC and phones (then offer a cloud-first plan sooner) |
| Postgres locally instead of SQLite | Same engine as the cloud, RLS, robust | Bigger installer (~80 MB), a Windows service to manage | Installer support burden is high (fallback: PGlite/SQLite with a dialect layer) |
| Modular monolith | Simple to deploy locally and to reason about | Must keep module discipline by convention | A module needs independent scaling in the cloud (likely files or notifications first) |
| No client-side offline writes | No sync conflicts | The UI is unusable if the server PC is off | Interviews show phone-only operation is common |
| No BIR invoicing in v1 | Ships months sooner, avoids an accreditation gate | Shops above ₱3M still need their booklet or another POS | Pilot shops are VAT-registered, or the e-invoice mandate reaches micro taxpayers |
| UUIDv7 IDs everywhere | Local data merges into the cloud with no remapping | Slightly larger indexes | Not expected to change |

## 8. What to revisit as the system grows

- A customer self-service portal (order status, upload files, pay a balance through QR Ph). This is the start of web-to-print.
- Messenger integration (a Page inbox turning messages into draft JOs) once the cloud relay exists.
- Multi-branch consolidated reporting and stock transfers.
- Payment gateway integration (PayMongo/Xendit QR Ph) for automatic reconciliation in place of screenshots.
- BIR accreditation (CRM/POS) and EIS e-invoicing, possibly through an accredited partner.
- Splitting notifications and file processing (proof thumbnails, PDF render) into workers in the cloud.
