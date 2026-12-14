# Week 1: E-Commerce Analytics Value Chain

## What you will learn
- How DTC, marketplace, and subscription models change what data you own and which metrics matter.
- Why India forces different operating models (FDI, inventory-led vs marketplace, quick commerce, ONDC).
- The five-stage analytics value chain and how to debug a broken dashboard backward.
- Events, users, and sessions as the vocabulary under every chart.
- How to close the insight-to-action loop and govern tracking before code ships.

## DTC vs marketplace
**Simple idea:** Same headphone sale, two different economic stories: who keeps the rupees and who owns the customer record.

**Analogy:** DTC is owning a shop on the high street; a marketplace is renting a stall in a mall that forbids you from collecting customer phone numbers.

| Pillar | DTC (own site) | Marketplace (Flipkart, Amazon seller) |
| --- | --- | --- |
| Net on Rs. 2,999 sale | ~Rs. 2,924 after ~2.5% payment fee | ~Rs. 2,474 after ~15% commission + fees |
| Customer identity | Email, phone at checkout | Platform shields buyer; seller gets shipping label only |
| Repeat marketing | Direct email/SMS | No first-party relationship |

- Blended view: 100 customers per channel on day one -- DTC nets ~Rs. 292,400; marketplace ~Rs. 247,400 on the same SKU.
- If 12% of DTC buyers return within 30 days (you have email), repeat revenue compounds; marketplace cohort adds ~zero repeat over 12 months.
- **Effective CAC:** On DTC, CAC is ad spend / new customers. On marketplace, commission per order plus opportunity cost of repeat revenue you cannot capture.
- Hybrid play: List slightly higher on marketplace (e.g. 8-10%) to offset 20% commission; use marketplace for discovery, DTC for loyalty and margin.

**Gotcha:** Comparing channels on first-transaction margin alone ignores data ownership and lifetime value.

## Subscription commerce
**Simple idea:** Transactional commerce asks "Did they buy?"; subscription asks "Will they stay?" every renewal cycle.

**Analogy:** A gym membership treadmill -- you can add 1,000 new sign-ups every month while every original member quits; headline "subscribers" still looks like growth.

| Metric | Definition |
| --- | --- |
| Monthly churn | $\text{churn} = \frac{\text{subscribers lost in period}}{\text{subscribers at period start}} \times 100$ |
| Retention | $100\% - \text{churn}$, or remaining / start $\times 100$ |
| MRR | $\text{MRR} = \text{active subscribers} \times \text{average price}$ |

- Example: 1,000 subs at Rs. 999, 15% monthly churn -- July MRR drops from Rs. 999,000 to 850 $\times$ 999; cohort decays toward zero in ~7 months if churn persists.
- Stacking cohorts (same 15% churn, +1,000 new each month) inflates total subscribers and MRR while older cohorts keep decaying -- growth can mask haemorrhage.
- Blended churn (e.g. 8% overall) hides timing: 20% churn in months 1-2 vs 2% after month 5 implies onboarding failure, not a generic "loyalty" fix.
- Early churn (months 1-2): fix onboarding and time-to-value. Late churn (month 6+): pricing, fatigue, competitors, product utility.

**Gotcha:** Total subscriber count and MRR can rise while unit economics deteriorate.

## India: models, regulation, ONDC
**Simple idea:** Product physics (perishable, margin, velocity) and law (FDI) pick your model before strategy slides do.

**Analogy:** Licious needs a cold chain like a vaccine network; a phone-case seller rides standard marketplace racks.

| Model | Fit | Constraint |
| --- | --- | --- |
| Marketplace | Low-margin, non-perishable commodities | FDI: foreign players cannot hold inventory; Amazon/Flipkart India are marketplaces by law |
| Inventory-led DTC | Premium differentiated brands, quality control | Capital, warehouses, write-offs; own data for personalisation flywheel |
| Quick commerce | High-velocity essentials in dense metros | Dark stores (~Rs. 10-20 lakh setup); need enough daily orders per store |

- ONDC: open protocol (like UPI for payments), not an app -- buyer on one app can buy from seller on another; decouples buyer app, seller app, and logistics.
- Model choice examples: commodity phone case -> marketplace; Mama Earth-style premium beauty -> inventory-led DTC for data and repeat.

**Gotcha:** Copying a US inventory-heavy playbook in India ignores FDI rules and last-mile economics.

## Analytics value chain (five stages)
**Simple idea:** Every dashboard number walked an assembly line; one broken link blanks everything downstream.

**Analogy:** A waterfall -- if the pipe cracks at the collection tank, the tap at the end still runs dry.

```mermaid
flowchart LR
  C[Created] --> Col[Collected]
  Col --> P[Processed]
  P --> A[Analysed]
  A --> R[Reported]
```

| Stage | What happens | Example (Myntra search) |
| --- | --- | --- |
| Created | Instrumentation fires in app/web | User searches "wireless earbuds" on Android |
| Collected | CDP/ingestion stores raw JSON + metadata | OS, timestamp, user_id, scroll/hover events |
| Processed | Dedupe, drop test traffic, join catalogue | Clean tables overnight |
| Analysed | SQL/grouping finds pattern | Android search-to-purchase 40% below iOS |
| Reported | BI pushes alert | Monday dashboard red flag |

- Three inlets: high-volume events, low-volume precise transactions, relatively static product catalogue -- different failure modes.
- **Backward debug:** Report empty? -> run warehouse SQL -> check batch job input -> query ingestion -> verify app fires event.
- Tool map (typical): app code -> Segment/mParticle -> warehouse + dbt -> SQL -> Looker/Tableau/Power BI.

**Gotcha:** Fixing stage five (chart) when stage two stopped receiving Android events wastes days.

## From insight to action
**Simple idea:** An insight without deploy-and-measure is decoration; the loop is notice -> analyse -> decide -> act -> measure.

**Analogy:** A doctor who diagnoses but never prescribes -- the patient stays sick at 30% cart abandon at delivery-date picker.

- Mobile checkout: 30% abandon at calendar widget -> hypothesis (too fiddly) -> three large preset delivery buttons -> abandon fell to 11% after two weeks -- loop closed.
- Handoffs lose context: analysts own notice/analyse; PMs decide; engineers act -- document hypothesis and success metrics; one owner for the full loop.
- Prioritise experiments with ICE (impact $\times$ confidence / effort) or PIE (potential $\times$ importance / ease).

**Gotcha:** A backlog of "interesting findings" without owners becomes permanent shelfware.

## Events, users, sessions
**Simple idea:** One tap becomes one structured row; users contain sessions; sessions contain events.

**Analogy:** A filing cabinet: person (user) -> visit folder (session) -> individual receipt slips (events).

- Event = action + **name** + **properties** (key-value). Example: `cart_added` with product_id, price Rs. 649, category makeup.
- Naming chaos (`add_to_cart` vs `cart_added` vs `item_added`) silently breaks rates -- use **object_action**, lowercase, underscores (`cart_added`).
- **Idempotency key:** duplicate retries on bad mobile networks must not double-count; server dedupes on same key.
- User -> session -> event hierarchy. Session timeout: default **30 minutes idle** (GA4-style); each new event resets the clock.
- Session conversion: $\frac{\text{sessions with purchase}}{\text{total sessions}} \times 100$. Broken identity can halve or inflate rates.
- Identity: deterministic (login/email, accurate but misses anonymous) vs probabilistic (device/IP signals, broader but fuzzy).
- Sessions-per-user ratio: healthy e-commerce often **2-5**; below 1.5 suggests broken linking; above 10 suggests bots or bad implementation.
- **Tracking plan:** signed contract before code -- event name, trigger, properties; business + analyst + developer.
- Taxonomy = schema for analytics; enforce at code review / release gate.

**Gotcha:** Shipping tracking without a tracking plan guarantees a rework sprint and untrusted dashboards.

## Quick recall
**Q:** Why can DTC beat marketplace on same SKU cohort? **A:** Higher net per sale plus owned data driving repeat without re-acquiring.
**Q:** Churn formula and MRR? **A:** Lost over start $\times$ 100; MRR = active subs $\times$ price.
**Q:** Five value-chain stages in order? **A:** Created, collected, processed, analysed, reported.
**Q:** Where to start if a metric is zero? **A:** Reported stage, walk backward to creation.
**Q:** Three data inlets? **A:** Events, transactions, product catalogue.
**Q:** Event naming pattern? **A:** object_action with lowercase and underscores.
**Q:** Default session boundary? **A:** 30 minutes of inactivity, reset on each event.
**Q:** Action loop four stages? **A:** Notice, analyse, decide, act (then feed back to notice).

## One-line summary
E-commerce analytics starts with who owns the customer and the metric math (conversion vs retention), moves clicks through a five-link pipeline you debug backward, and depends on governed events, sessions, and closed action loops.


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C-H-A-I-N** (Five-Stage Analytics Value Chain)
- **C**ollect — raw clicks, views, and events from apps/web
- **H**armonize (Store) — clean, govern, and model into tables
- **A**nalyze — query patterns, funnels, and cohorts
- **I**nsight (Visualize) — surface the "so what?" on dashboards
- **N**udge (Act) — trigger experiments, alerts, or personalization

### Vertical Acrostic: **N-A-D-A** (Action Loop)
- **N**otice — spot the metric shift
- **A**nalyze — isolate the root cause
- **D**ecide — pick the intervention
- **A**ct — ship the change and feed back to **N**otice

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Session Boundary** | **30-Min Reset** | **30 minutes** of inactivity ends a session; every new event resets the clock. |
| **Debug Direction** | **Walk Backward** | Broken dashboard? Debug **Action ← Insight ← Analysis ← Storage ← Collection**. |
| **DTC vs Marketplace** | **Own vs Rent** | **DTC** = you own customer & data (retention focus); **Marketplace** = you rent traffic (conversion focus). |
| **India / ONDC** | **Open Mesh** | **ONDC** unbundles buyer & seller apps—no single walled garden owns the full journey. |
