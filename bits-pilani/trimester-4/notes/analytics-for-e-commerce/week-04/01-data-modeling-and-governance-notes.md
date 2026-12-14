# Week 4: Data Modeling and Governance

## What you will learn
- Facts vs dimensions and the star schema hub-and-spoke warehouse pattern.
- Core commerce entities (customer, product, order, order items, inventory) and silent join failures.
- Event schemas, versioning, and why mixed formats break analytics.
- Data quality pillars, RBAC, dictionaries, and consent metadata.
- Platform choice (monolithic SaaS vs headless) and ONDC's fragmented analytics landscape.

## Facts vs dimensions
**Simple idea:** Separate **what happened** (numeric events) from **who/what/when context** (descriptive dimensions) so one orders fact feeds many reports.

**Analogy:** Receipt line items (facts) stapled to product and customer index cards (dimensions) instead of rewriting product names on every row.

| Role | Holds | Examples |
| --- | --- | --- |
| Fact | Measures, foreign keys | order_amount, quantity, order_id keys to dims |
| Dimension | Descriptive attributes | product category, customer city, date |

- Operational OLTP systems benefit from the same separation: events vs attributes reduces redundancy.
- Foreign keys in facts point to dimension primary keys -- enables consistent joins enterprise-wide.
- Denormalised dimensions (wide product dim) trade storage for simpler BI queries.

**Gotcha:** Duplicating descriptive text on every fact row creates conflicting "truths" when catalogue updates.

## Star schema
**Simple idea:** One central fact table surrounded by dimension tables -- many questions, one transactional hub.

**Analogy:** A bicycle wheel: hub = orders fact; spokes = product, customer, date, geography dimensions.

```mermaid
flowchart TD
  F[fact_orders]
  D1[dim_product]
  D2[dim_customer]
  D3[dim_date]
  F --> D1
  F --> D2
  F --> D3
```

- Merchandising wants revenue by category; sales wants revenue by city -- same fact grain, different dimension spokes.
- Fact table stays lean: metrics + FKs. Each dimension owns its surrogate key and attributes.
- Prefer star over disconnected custom marts duplicating millions of order rows.
- When star fits: repeatable BI on orders/events at known grain; less ideal for deeply nested JSON-only sources without modelling.

**Gotcha:** Two bespoke datasets for two teams invites diverging revenue totals from slightly different filters.

## Core e-commerce entities
**Simple idea:** An order is not one blob -- it is a graph of customers, products, line items, and inventory locations linked by IDs.

**Analogy:** Furniture store dashboard says 200 sofas in stock, warehouse counts 150 boxes -- same SKU string mismatch broke the graph edge.

| Entity | Role |
| --- | --- |
| Customer | Who bought |
| Product | Catalogue truth (SKU, variant) |
| Order | Financial header |
| Order_items | Many-to-many bridge order <-> product |
| Inventory | Stock by location/variant |

- Silent corruption: catalogue refresh changes product_id mapping -- inventory still tied to old key -> oversell or phantom stock.
- Real-world wrinkles: returns (separate fact/table), bundles (mapping table), variants (parent-child product hierarchy) -- flat order_line insufficient.
- Returns/refunds must not double-count revenue; bundle explosion needs defined rules in the model.

**Gotcha:** No error code is thrown when a join key drifts -- dashboards lie quietly.

## Event schema design
**Simple idea:** Behaviour analytics needs a contract per click: name, properties, timestamp, user/session ids, captured at source.

**Analogy:** Security camera log with time, camera ID, and labelled action -- not a blurry notebook page "something happened."

| Component | Purpose |
| --- | --- |
| event_name | Stable label (`cart_added`) |
| properties | Key-value context (sku, price, category) |
| timestamp | Ordering and latency analysis |
| user_id / session_id | Funnel and identity |
| device/app context | Isolate Android crashes vs iOS |

- Without schema, three engineers log add-to-cart three ways -> dinner-time popularity queries fail.
- Rich properties at capture time preserve context you cannot reconstruct later from warehouse joins alone.
- Aligns with Week 1 taxonomy (object_action, lowercase underscores) and tracking plans.

**Gotcha:** "We will clean it in SQL later" multiplies cost and loses historical fields never captured.

## Schema versioning
**Simple idea:** Business changes format (multi-currency, new checkout fields) -- tag every event with `schema_version` so analysts never average rupees and dollars.

**Analogy:** API v1 vs v2 labels on boxes in the warehouse; unlabeled boxes force guesswork.

- Event record conceptually: $\{\text{fields } f_1..f_n, \text{schema\_version} \in \mathbb{Z}\}$.
- Launch USD alongside INR in one column without version -> conversion and revenue trends corrupt silently.
- Versioning strategies: embed integer on each event; register definitions; reject invalid payloads at ingestion.
- Process breaking changes with dual-write or backfill rules -- document in dictionary, not slack archaeology.

**Gotcha:** Comparing pre/post feature launch without version filters produces confident wrong conclusions.

## Data quality and access control
**Simple idea:** Trust = correct values **and** correct visibility; governance owns both, not "engineering vs security" silos.

**Analogy:** Pharmacy dispensing accurate pills only to authorised roles -- wrong dose and wrong recipient both harm patients.

- **Quality pass** (all must hold): completeness **and** consistency **and** range.
  - Completeness: mandatory fields non-null (e.g. prescription_id on pharma orders).
  - Consistency: order_total = sum(line_items) within tolerance.
  - Range: quantity > 0, price within business bounds (flag -5 items or Rs. 500,000 typo).
- Run checks on every ingest batch (e.g. 2 a.m. job flags 300 null prescription rows before BI refresh).
- **RBAC:** permissions on roles; visible rows/columns = authorised for user's role; row-level security (regional manager sees only region).
- Two teams, two revenue numbers: team A hit quality bug; team B hit unauthorised pricing table access -- different fixes.

**Gotcha:** Manual month-end reconciliation is a symptom; automated gates belong in the pipeline.

## Documentation, metadata, consent
**Simple idea:** A searchable data dictionary turns five-day schema detective work into five-second lookups; consent flags tell you what you may analyse.

**Analogy:** Legend on a map plus posted house rules -- newcomers navigate without interrogating every resident.

- Dictionary documents: column meaning, allowed values, which table is current (`order_status` vs `order_status_v2`).
- Cost of missing docs: analyst hourly rate $\times$ days reverse-engineering git/slack -- pure waste.
- Consent/opt-out metadata on events and profiles -- required for lawful personalisation and erasure requests.
- Governance ties dictionary updates to schema version releases.

**Gotcha:** Undocumented duplicate columns (`status` vs `status_v2`) guarantee production queries using the wrong one.

## Platform architecture and ONDC
**Simple idea:** Monolithic SaaS bundles storefront + backend (fast launch, limited custom events); headless decouples UI via APIs (engineering cost, measurement freedom).

**Analogy:** Furnished apartment (monolith) vs empty shell you wire yourself (headless) -- same city, different renovation rights.

| Architecture | Tracking implication |
| --- | --- |
| Monolithic SaaS (e.g. standard Shopify) | Few custom events without apps/fees; platform owns storefront code |
| Headless | Custom storefront fires any event; backend via API; more data engineering |

- Trade-off continuum: speed to launch $\propto 1/\text{customisation}$; engineering effort $\propto$ customisation.
- **ONDC (India):** open network protocol (UPI-like), not a single app -- buyer app, seller app, logistics decoupled.
- Cross-app transactions simplify commerce but **fragment data**: reconcile order IDs, payment refs, logistics statuses across participants.
- Closed platforms (Amazon/Flipkart) centralise data for the operator; open networks push integration burden to each brand's warehouse.

**Gotcha:** Choosing a platform is choosing measurement agility -- migrating later is expensive at scale.

## Quick recall
**Q:** Fact vs dimension? **A:** Facts = measurable events + FKs; dimensions = descriptive context.
**Q:** Star schema shape? **A:** Central fact, surrounding dimension tables via FK/PK joins.
**Q:** Five core entities? **A:** Customer, product, order, order_items, inventory (plus returns/bundles as needed).
**Q:** Four event schema parts? **A:** Name, properties, timestamp, user/session identifiers (plus context).
**Q:** Why schema_version? **A:** Safe analytics when field meaning or currency changes over time.
**Q:** Three quality checks? **A:** Completeness, consistency, range.
**Q:** Monolithic vs headless for analytics? **A:** Monolith limits custom events; headless allows custom instrumentation at UI.
**Q:** ONDC analytics challenge? **A:** Distributed participants -> fragmented data needing cross-network reconciliation.

## One-line summary
Trustworthy commerce analytics sits on a star-shaped model of facts and dimensions, strict event contracts with versions, automated quality and access gates, documented metadata -- all shaped by whether you run a walled garden platform or India's open ONDC mesh.


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-T-A-R** (Star Schema Modeling)
- **S**urround — one central **Fact** table surrounded by **Dimension** tables
- **T**ransactions in Facts — numeric measures (`revenue`, `qty`, `events`)
- **A**ttributes in Dims — descriptive context (`who`, `what`, `where`, `when`)
- **R**ead-fast — fewer joins, clean BI queries

### Vertical Acrostic: **G-A-T-E** (Data Governance & Quality)
- **G**overned contracts — strict event schemas + **schema versioning**
- **A**utomated checks — null, freshness, and volume tests before dashboards
- **T**iered access — **RBAC** & PII masking by role
- **E**xplainable metadata — lineage, ownership, and consent flags

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Facts vs Dims** | **Verbs vs Nouns** | **Facts** = verbs/events (orders, clicks); **Dimensions** = nouns (users, products, dates). |
| **Monolith vs Headless** | **Locked vs Custom** | **Monolith** limits custom tracking; **Headless** lets you instrument any UI event. |
| **ONDC Challenge** | **Many Apps, One Order** | Distributed buyer/seller/logistics apps → fragmented logs needing cross-network reconciliation. |
