# Philippine Print Shop Operations: Order-to-Delivery Workflow

Research date: 2026-12-02. Most sources are 2026 PH business blogs from print suppliers (UniPrint, Winnerjet, Printixels). These are marketing content, so treat their figures as indicative ranges. Older data is flagged inline. Several key questions, especially channel shares, staff pay and logging practices, had **no reliable citable source** within the research budget. See the Gaps sections.

## 1. Order intake (channels, file receipt, order logging)

### Takeaway
The sources show proofs and orders handled over chat apps (Viber, WhatsApp, Messenger), Facebook/TikTok used for promotion, and online orders taken with a 50% downpayment. I found no quantitative split of orders by channel and no source on how shops log orders (notebook, Excel or Sheets).

### Cited Findings
- A 2026 tarpaulin/print shop startup guide gives a 5-step flow: consultation (about 5 min), then design/layout (15–45 min) with "proofs sent via Viber or WhatsApp for approval", then printing, then finishing, then QC/packaging and delivery or pickup — [Pinoy Negosyo, Apr 12 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)
- A QC "piso print" document shop takes orders via a Messenger "Message us" link, WhatsApp, Facebook, email and phone. Online transactions need a **50% downpayment**. Payment is COD, BPI, BDO, GCash or PayMaya — [Piso Print QC pricing page](https://www.pisoprintqc.com/pricing)
- A study of 39 DTI-registered advertising print shops in Capiz found they used Facebook and TikTok for promotion and Shopee/Lazada for advertising and customer engagement. "Social media promotion" made up 12.82% of marketing-strategy responses. The paper does not say how orders are actually received — [UniversePG journal (Capiz study), 2025](https://www.universepg.com/public/img/storage/journal-pdf/1747590691_Production_and_marketing_of_advertising_printing_shops_challenges,_strategies,_and_opportunities.pdf)
- In the same study, order units were pieces (38%), volumes (36%), dozens (23%) and other (3%) — [Capiz study](https://www.universepg.com/public/img/storage/journal-pdf/1747590691_Production_and_marketing_of_advertising_printing_shops_challenges,_strategies,_and_opportunities.pdf)
- "Software, file, and data transfer failures" was rated a challenge that happens "Sometimes" (mean 2.38) — [Capiz study](https://www.universepg.com/public/img/storage/journal-pdf/1747590691_Production_and_marketing_of_advertising_printing_shops_challenges,_strategies,_and_opportunities.pdf)
- Tarpaulins sell on Lazada as fixed-price listings ("Tarpaulin Banner, free layout, free eyelet" ₱118.20; "RUSH!! Tarpaulin Printing" ₱26). This shows marketplace channels are used, often as variation-priced placeholder listings — [Lazada stationery guide, Jun 2026](https://stationery.lazada.com.ph/best-tarpaulin-materials-for-printing-frontlit-backlit-and-mesh-guide-20260802/)
- B2B and bulk channels include event organizers, schools and local officials. Some supplier-shops also run online stores and branches — [UniPrint tarpaulin business 2026](https://uniprint.ph/blog/tarpaulin-printing-business-philippines-2026)
- An online tarp product page takes custom dimensions in feet and has a "Request a Quote" button: "Final production will be based on the dimensions submitted" — [OPS Digital Printing](https://opsdigitalprinting.ph/product/tarpaulin-printing/)

### Inferences
- Chat apps (Messenger, Viber) are the de facto intake and proofing channel. Software should treat a chat thread as the source of order data, with file attachments, dimension text and proof screenshots. A "paste from Messenger" or link-the-conversation feature fits how shops already work.
- The 50% downpayment for remote orders, together with GCash/PayMaya/bank transfer/COD, means the software needs to track partial payments and store proof-of-payment screenshots.
- Marketplace listings that are just a price per unit (₱26 "rush") suggest shops use Shopee/Lazada variations as payment vehicles. Orders would need manual reconciliation against the real job.

### Gaps
- No source gave the share of orders by channel (FB/Messenger vs Viber vs walk-in vs email vs Shopee/Lazada). The r/phinvest and r/Philippines searches returned nothing usable.
- No source documented how orders are logged (notebook, triplicate job-order pads, Excel or Google Sheets). No source covered file receipt through Google Drive vs Messenger attachments, or file-size problems.

## 2. Quoting and pricing

### Takeaway
Tarpaulin is quoted as width ft × height ft × a per-sq-ft rate, usually **₱12–₱25/sq ft** at shop level (₱12 in Cebu in 2018; ₱12–18 typical in 2026 per a supplier blog; ₱25 at Manila online/Makati shops). Shops often set a minimum billable size of 2×3 ft. Layout fees run ₱100–₱500. Rush adds a flat fee or +30–50%. Document printing is ₱1.50–₱3 B/W and ₱3.50–₱9 color per page. Sublimation shirts are tiered from about ₱450–650 (1–5 pcs) down to ₱180–240 (100+ pcs).

### Cited Findings
**Tarpaulin**
- ₱25/sq ft, computed as width × height × ₱25 (e.g., 3×5 ft = ₱375) — [OPS Digital Printing](https://opsdigitalprinting.ph/product/tarpaulin-printing/)
- Typical charge ₱12–₱18 per sq ft "depende sa lugar at kalidad" (depending on area and quality). A standard 2×3 ft tarp costs ₱30–50 in materials and sells for ₱80–110. Large event backdrops are ₱500–₱2,000+. Material markup is 2–3× — [UniPrint, 2026](https://uniprint.ph/blog/tarpaulin-printing-business-philippines-2026)
- Example retail prices: 3×6 ft ₱250–350; 6×10 ft ₱600–850 — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)
- Range ₱25–₱50/sq ft (national generic estimate) — [Printixels, May 2026](https://www.printixels.com/2026/05/estimated-costs-of-printing-in-philippines.html). This conflicts with UniPrint's ₱12–18. The difference likely reflects provincial/high-volume shops vs Metro Manila/online retail.
- **OLDER (2018)**, Sanciangko St., Cebu City during the election campaign: tarps ₱12/sq ft; 2×3 ft ₱72; 3×8 ft ₱288; 18×24 in ₱36; 12×18 in ₱18; layout ₱100 per design; 500 risograph leaflets ₱230 (Sub 20) or ₱190 (Sub 16) — [SunStar Cebu, May 5 2018](https://www.sunstar.com.ph/cebu/local-news/tarp-shops-enjoy-spike-in-orders-ahead-of-may-14)
- **OLDER (2011)**, Makati: ₱25/sq ft. "Minimum size would be 2x3ft, smaller than that will be same price of it." Rush is +₱150 (ready in 2–3 hours) vs 3 days standard. Tarp layout design from ₱300 — [Creative Design Makati rates page, last modified 2011](https://creativedesignmakati.wordpress.com/rates-and-prices/)
- Material weights: 280–340 gsm (about 8–10 oz) for short-term (1–3 months); 440 gsm (about 13 oz) for 3–6 months; 510–610 gsm (about 15–18 oz) for 6+ months. Eyelets go about every 1.5–2 ft on standard outdoor banners and every 12–18 in on mesh. Marketplace listings advertise "10oz", "10oz makapal" (thick), "free layout, free eyelet" — [Lazada stationery guide, Jun 2026](https://stationery.lazada.com.ph/best-tarpaulin-materials-for-printing-frontlit-backlit-and-mesh-guide-20260802/)

**Fees and add-ons**
- Design/layout fee ₱200–₱500 per layout. Same-day rush fee +30% to +50% — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)
- Packages: election bundle (10 tarps + 1,000 flyers, 10% off); store-opening package ₱2,500 vs ₱3,000 separately; free delivery within 5 km for orders of ₱1,000+; event-planner partners paid 10–15% commission — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)

**Document printing / photocopy (QC piso-print shop, current site)**
- Per page (Short / A4 / Long / A3): B/W ₱2.00 / 2.50 / 3.00 / 7.00. Color text ₱3.50 / 4.50 / 5.00 / 15.00. Color full image ₱7 / 8 / 9 / 20. Photocopy ₱1.50 / 2.00 / 2.00 / 7.00. "Piso Print" bulk rate (min 100 pages) ₱1.00 / 1.75 / 2.00, with extra discounts above 5,000 pages — [Piso Print QC](https://www.pisoprintqc.com/pricing)
- Same shop: lamination ₱60–70. **PVC ID ₱50 one side / ₱75 double side.** Ring binding ₱50–70, coil ₱80–100, soft bind ₱100–120 (+₱20 per 100 pages). Photo 4R ₱8, A4 ₱25. ID pictures ₱30/set. Waybill A6 sticker print ₱2 — [Piso Print QC](https://www.pisoprintqc.com/pricing)
- National generic ranges: print shop A4 B/W ₱1.50–3.00; color ₱5–10; 4R photo ₱5–15; 100 business cards ₱300–500; flyers ₱3–10/pc for 100–500 pcs — [Printixels, May 2026](https://www.printixels.com/2026/05/estimated-costs-of-printing-in-philippines.html)
- ID cards (CR80) ₱35–55 each. Stickers ₱50–80 per A4 sheet. DL flyers ₱1.50–2.50 each — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)

**T-shirts / sublimation (2026)**
- Full sublimation shirts: 1–5 pcs ₱450–650 (incl. shirt, basic design, shipping); 6–30 pcs ₱350–400; 31–100 pcs ₱250–320; 101–500+ pcs ₱180–240. Spot sublimation: A4 ₱35–60, A3 ₱60–100, chest logo ₱20–35 per location (blank not included). Print-only transfer: ₱28–45/meter on rolls, ₱15–25 per A3 sheet — [Winnerjet, Apr/Sep 2026](https://www.winnerjet.com/sublimation-t-shirt-printing-price-philippines/). The page also gives an inconsistent ₱150–500 range, so treat it as indicative.
- Mug example: about ₱53–70 in materials, sold at ₱150–250 — [UniPrint cost guide 2026](https://uniprint.ph/blog/printing-business-cost-philippines-guide)

### Inferences
- The core quote engine is **area (ft × ft, rounded, with a minimum billable area of about 6 sq ft) × rate per material grade**. Add-ons are layout (flat), eyelets (often "free"/included), rush (flat or %), and frames/stands. Document printing needs a matrix of paper size (Short/A4/Long/A3) × color mode × coverage (text/small image/full image), plus volume tiers.
- "Long" (8.5×13 in, legal-folio) and "Short" (letter) paper sizes are PH-specific and must be first-class options.
- Shirt pricing needs quantity-tier breaks (around 1–5, 6–30, 31–100, 100+) and per-print-location charges.

### Gaps
- No current source gave explicit price differences between 10oz, 13oz and 15oz tarps. No source priced eyelets/grommets as a separate add-on, wood/PVC frames, or X-banner/roll-up stands.
- Not found: DTF, silkscreen and HTV per-shirt prices with screen/setup fees and MOQs (milehighofficial.com, a PH guide, could not be fetched). Sticker pricing per sq ft or per die-cut piece was also not found.

## 3. Production workflow and turnaround

### Takeaway
The flow is consult, then layout and proof by chat, then print, then finish (trim, laminate, eyelets), then QC, then pickup or delivery. Small tarps are done while the customer waits, or in 2–3 hours on rush. Peak season stretches this to 1–2 days, and standard non-rush is about 3 days (older data). Most shirt/print jobs in a provincial study were completed within a week.

### Cited Findings
- Step timings: consultation about 5 min; layout 15–45 min with Viber/WhatsApp proof; finishing 10–30 min (trimming, laminating, eyelets/grommets for tarps); then QC, packaging and delivery/pickup. Daily capacity is about 50–100 sqm of tarp plus 500–1,000 small prints — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)
- Normally, customers can wait while tarps print. During the 2018 campaign period, orders took "one or two days" — [SunStar Cebu 2018](https://www.sunstar.com.ph/cebu/local-news/tarp-shops-enjoy-spike-in-orders-ahead-of-may-14)
- Rush in 2–3 hours vs 3 days standard (2011 data) — [Creative Design Makati](https://creativedesignmakati.wordpress.com/rates-and-prices/)
- Capiz shops: 74% of orders were completed within one week and 3% took two months. Processes were heat press (manual or digital) 41%, sublimation 31% and silkscreen 28%. "Design changes requested by customers causing delays" was rated "Sometimes" (mean 3.38). "Maintaining quality digital printing" was the top challenge (3.72, "Often") — [Capiz study](https://www.universepg.com/public/img/storage/journal-pdf/1747590691_Production_and_marketing_of_advertising_printing_shops_challenges,_strategies,_and_opportunities.pdf)
- Peak seasons are elections, graduation, fiesta and Christmas — [UniPrint 2026](https://uniprint.ph/blog/tarpaulin-printing-business-philippines-2026)
- Rejects run 5–15% of the first batch for new shops — [UniPrint cost guide](https://uniprint.ph/blog/printing-business-cost-philippines-guide)

### Inferences
- The software should support a proof/revision loop with a revision count, since customer design changes are a recognized cause of delay. It also needs status stages (Received, Layout, For Approval, Approved/Paid DP, Printing, Finishing, Ready for Pickup, Released) and a release/claim-stub check.
- Seasonal surges (elections, graduation in March–April, December) call for queue prioritization and promised-date tracking.

### Gaps
- No source documented physical job-order slips or claim stubs, QC checklists, or sewing/hemming practices specifically.

## 4. Inventory and materials

### Takeaway
Shops stock tarp rolls (for example 3.2 m × 50 m at about ₱20–30k), eco-solvent ink (about ₱573/L for one brand), vinyl/sticker media, sublimation and DTF inks and papers, and blanks. Most restock weekly or monthly from local wholesalers. I found no source on how they track stock or wastage.

### Cited Findings
- Tarpaulin rolls 3.2 m × 50 m (white/black) ₱20,000–30,000. Initial ink set (4–6 colors) ₱25,000–40,000. Vinyl sticker and transfer paper ₱15–25k. ID/sticker/flyer paper ₱10–20k. Equipment: 3.2 m large-format printer ₱350–750k (Epson SureColor/Mimaki); laminator ₱80–150k; vinyl cutter ₱35–60k; guillotine ₱15–25k. Annual printer maintenance contract ₱15–25k — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)
- Starter 1.6 m eco-solvent printer ₱60–120k; 1.8 m mid-scale ₱150–300k; industrial ₱400k+ — [UniPrint 2026](https://uniprint.ph/blog/tarpaulin-printing-business-philippines-2026)
- Consumable prices: eco-solvent ink (Signstar X2) ₱573/L; DTF ink ₱1,300–1,320/L; sublimation ink ₱160–247 per 100 ml; pigment ink ₱87–100 per 100 ml; DTF bundle (A3) from ₱35,000; A3 heat press ₱13,635; 40×60 cm press ₱16,810; mini cutter plotter ₱16,500; 24-in plotter ₱16,930; cold laminator 63 in ₱21,333; coated mug ₱33 — [UniPrint cost guide 2026](https://uniprint.ph/blog/printing-business-cost-philippines-guide)
- Capiz shops buy from local wholesalers (59%), factories (18%), retailers (15%) and other local establishments (8%). They order materials weekly (51%) or monthly (38%). Shortages of paper and ink happen "Sometimes" (mean 2.56) — [Capiz study](https://www.universepg.com/public/img/storage/journal-pdf/1747590691_Production_and_marketing_of_advertising_printing_shops_challenges,_strategies,_and_opportunities.pdf)

### Inferences
- Tarp inventory is best tracked by roll (width × remaining length) with sq-ft consumption per job. Printers are 1.6/1.8/3.2 m wide, so roll widths map to about 5 ft, 6 ft and 10 ft. Matching the job to the narrowest roll that fits drives wastage.
- Weekly restocking from wholesalers suggests the software needs simple reorder alerts, not full procurement.

### Gaps
- No source covered stock or wastage tracking practices, or blank-shirt inventory by size and color.

## 5. Staffing

### Takeaway
There is little citable data. A 2018 news story shows one person acting as both layout designer and machine operator, typical of small shops. The Capiz study cites family-run operations and occasional shortages of skilled staff.

### Cited Findings
- Named Cebu worker JC Abellar: "layout designer and machine operator" (one person, two roles) — [SunStar Cebu 2018](https://www.sunstar.com.ph/cebu/local-news/tarp-shops-enjoy-spike-in-orders-ahead-of-may-14)
- Capiz: "insufficient skilled personnel" rated "Sometimes" (2.67). Family-run operations and flexible scheduling each made up 7.69% of employee-strategy responses. No headcount reported — [Capiz study](https://www.universepg.com/public/img/storage/journal-pdf/1747590691_Production_and_marketing_of_advertising_printing_shops_challenges,_strategies,_and_opportunities.pdf)
- Shop footprint suggested for startups: 15–25 sqm air-conditioned space, two design PCs — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)

### Inferences
- Two design PCs and combined layout/operator roles suggest a typical small shop has about 2–5 people. This is an inference, not sourced. Role-based permissions should allow one user to hold several roles.

### Gaps
- No sourced salaries for layout artists, operators, cashiers or riders (Indeed PH and Glassdoor pages failed to load or were generic). No data on headcount distribution.

## 6. Delivery / pickup

### Takeaway
Walk-in pickup dominates the sourced material. Some shops offer delivery with free-delivery thresholds and accept COD and e-wallets. I found no source naming Lalamove, Grab, J&T or LBC usage by print shops.

### Cited Findings
- Free delivery within 5 km for orders of ₱1,000+ (suggested practice) — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)
- UniPrint: free delivery on orders of ₱10,000+ in Metro Manila and selected Cebu City barangays — [UniPrint 2026](https://uniprint.ph/blog/tarpaulin-printing-business-philippines-2026)
- COD, GCash, PayMaya, BPI and BDO accepted, with 50% DP for online orders — [Piso Print QC](https://www.pisoprintqc.com/pricing)
- The piso-print shop also prints "waybill" A6 stickers at ₱2. This suggests online sellers using J&T/Flash/Shopee are a customer segment — [Piso Print QC](https://www.pisoprintqc.com/pricing)

### Gaps
- No source quantified Lalamove, Grab, J&T or LBC use, own-rider practices, or delivery fees charged.

## 7. Shop sizes, owner profile, demand seasonality

### Takeaway
Shops are mostly micro and small, often family-run, clustered in print districts (e.g., Sanciangko St., Cebu). Startup capital ranges from about ₱120k (tarp-only) to ₱0.5–1.2M (full shop). Election season is the biggest tarp demand spike.

### Cited Findings
- Full print/tarp shop capital ₱500k–1.2M, with 0% equipment leases over 12–24 months available from suppliers. Required permits: DTI, barangay clearance, mayor's permit, BIR, fire and electrical inspections, and environmental clearance for eco-solvent — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)
- Tarpaulin setup from ₱120,000+. Sublimation setup ₱32–50k. DTF ₱35–130k — [UniPrint cost guide](https://uniprint.ph/blog/printing-business-cost-philippines-guide)
- Capiz monthly income by product line: t-shirt printing ₱55,001+; tarpaulin ₱20,001–25,000; signage ₱15,001–20,000; banners ₱10,001–15,000; stickers ₱5,001–10,000. Some DTI-listed owners held multiple registered business names — [Capiz study](https://www.universepg.com/public/img/storage/journal-pdf/1747590691_Production_and_marketing_of_advertising_printing_shops_challenges,_strategies,_and_opportunities.pdf)
- Anecdotes (marketing blog, unverified): a Cagayan de Oro shop made ₱200k/month during election peaks; a Bulacan shop earned ₱50k from 2,000 school IDs (₱25 profit each); a Pampanga shop has weekly menu-tarp contracts with 12 carinderias at ₱300 each — [Pinoy Negosyo, 2026](https://pinoynegosyo.net/printing-tarpaulin-shop-3812.html)
- Election campaign periods bring customers to Cebu's Sanciangko St. print shops from various towns (2018) — [SunStar Cebu 2018](https://www.sunstar.com.ph/cebu/local-news/tarp-shops-enjoy-spike-in-orders-ahead-of-may-14)

### Inferences
- Recurring B2B contracts (schools, carinderias, LGUs/officials) and seasonal bulk orders suggest the software needs customer accounts with repeat-order templates and statement-of-account billing.
- Owners holding multiple DTI names and branches suggests a need for multi-branch or multi-business support.

### Gaps
- No data on branch counts, Divisoria/Recto cluster operations, or owner demographics. No 2025 midterm-election tarp-demand news was found. COMELEC poster size limits (2×3 ft) were not verified in this session.
