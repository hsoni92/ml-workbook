# Analytics for E-Commerce — Story-Based Learning
## From Stall Counter to Control Tower: The Complete Mental Model

---

> *"Every rupee on the dashboard walked the floors of the Riverside Emporium — through the receipt chute, the ledger room, the shop window, and the loyalty parlour — before a manager in the control tower decided what to do next."*

---

# PART 1: THE DEED AND THE RECEIPT CHUTE (Week 1)
*Who Owns the Customer, and How Clicks Become Rows*

---

## DTC vs Marketplace: Two Wings of the Same Emporium — Own Shop vs Mall Stall

**The Story:** The Emporium runs two entrances. The **DTC wing** is your own high-street shop: you keep the customer's phone number and most of the margin after payment fees.

**Key mechanics:**
- DTC nets ~Rs. 2,924 after ~2.5% payment fee; marketplace seller ~Rs. 2,474 after ~15% commission on the same SKU
- DTC yields email/SMS for repeat; marketplace cohort adds ~zero first-party repeat over 12 months
- **Effective CAC** on marketplace includes commission per order plus opportunity cost of uncaptured lifetime value
- Hybrid play: list higher on marketplace to fund discovery; farm loyalty on DTC where data compounds

| Pillar | DTC (own site) | Marketplace |
|--------|----------------|-------------|
| Customer identity | Email, phone at checkout | Platform shields buyer |
| Repeat marketing | Direct CRM | No first-party relationship |

**Exam Tip:** Judging channels on first-sale margin alone — marketplace wins discovery but often loses the relationship ledger

> **DTC vs Marketplace** = Own margin and customer record versus reach with commission and blind buyer

---

## Subscription Commerce: The Membership Stairmill — MRR on a Treadmill

**The Story:** The Emporium's subscription club sells monthly boxes. You can sign 1,000 new members every month while every original member quits — headline subscriber count still climbs.

**Key mechanics:**
- Monthly churn: $\text{churn} = \frac{\text{subscribers lost in period}}{\text{subscribers at period start}} \times 100$
- MRR: $\text{MRR} = \text{active subscribers} \times \text{average price}$
- Stacking cohorts inflates totals while older cohorts decay — growth masks haemorrhage
- Blended churn (e.g. 8%) hides timing: 20% in months 1–2 vs 2% after month 5 signals onboarding failure

| Metric | What it hides if misread |
|--------|--------------------------|
| Total subscribers | Decaying older cohorts under fresh sign-ups |
| MRR headline | Same stacking effect |

**Exam Tip:** Celebrating rising MRR while monthly churn stays at 15% — the stairmill adds new runners as old ones fall off

> **Subscription Commerce** = Transactional asks "did they buy?"; subscription asks "will they stay?" every renewal cycle

---

## India: FDI, Dark Stores, and ONDC — Local Rules Before Strategy Slides

**The Story:** Before painting the Emporium sign, Indian law picks your model. **Marketplace** fits commodities under FDI rules that bar foreign inventory-holding.

**Key mechanics:**
- FDI: foreign players operate marketplaces in India; inventory-heavy US playbooks fail compliance
- Quick commerce: dark stores (~Rs. 10–20 lakh setup); need enough daily orders per node
- ONDC: buyer on one app purchases from seller on another; measurement fragments across participants
- Model follows product physics: perishable cold chain vs phone-case rack velocity

| Model | Fit | Constraint |
|-------|-----|------------|
| Marketplace | Low-margin commodities | No foreign-held inventory |
| Inventory-led DTC | Differentiated premium | Capital, write-offs |

**Exam Tip:** Copying US inventory-heavy DTC in India without FDI and last-mile math — illegal or uneconomic before analytics starts

> **India Context** = Product physics and law choose the operating model before the dashboard design

---

## The Five-Stage Analytics Value Chain — The Receipt Chute

**The Story:** Every number on Monday's dashboard rode the **receipt chute**: created in the app, collected in the CDP, processed overnight, analysed in SQL, reported in BI. Crack the pipe at **collection** and the tap at **reported** still runs dry — fix stage five when stage two lost Android events wastes a week.

**Key mechanics:**
- Stages in order: **Created** → **Collected** → **Processed** → **Analysed** → **Reported**
- Three inlets: high-volume **events**, precise **transactions**, static **product catalogue** — different failure modes
- **Backward debug:** empty report → warehouse SQL → batch input → ingestion → instrumentation in app
- Typical path: app → Segment/mParticle → warehouse + dbt → SQL → Looker/Tableau/Power BI

```mermaid
flowchart LR
  Cr[Created] --> Co[Collected]
  Co --> Pr[Processed]
  Pr --> An[Analysed]
  An --> Re[Reported]
```

| Stage break | Symptom |
|-------------|---------|
| Created | Event never fires |
| Collected | Raw stream gap |

**Exam Tip:** Polishing the chart when Android events stopped arriving — always walk the chute backward

> **Analytics Value Chain** = Created → collected → processed → analysed → reported; debug backward from reported

---

## Insight to Action: The Prescription Counter — Notice to Measure

**The Story:** The Emporium doctor who diagnoses 30% cart abandon at the delivery calendar but never prescribes leaves customers sick. The loop is **notice → analyse → decide → act → measure**.

**Key mechanics:**
- Prioritise with **ICE**: impact $\times$ confidence / effort (or PIE variant)
- Handoffs lose context without documented hypothesis and metric
- Backlogs of "interesting findings" without owners become permanent shelfware
- Closed loop feeds the next notice with measured outcome

| Loop stage | Failure mode |
|------------|--------------|
| Notice | Alert without owner |
| Analyse | Endless exploration |

**Exam Tip:** Shipping dashboards without a named experiment owner — insight without action is decoration

> **Insight to Action** = Notice → analyse → decide → act → measure; ICE prioritises the prescription queue

---

## Events, Users, and Sessions: The Filing Cabinet — User → Session → Event

**The Story:** One tap becomes one structured row. A **user** holds folders; each visit is a **session** (default **30 minutes** idle, clock resets on each event); inside are **event** slips with **object_action** names (`cart_added`) and **properties**.

**Key mechanics:**
- Event = name + properties (key-value) at capture time
- **Tracking plan:** signed contract before code — event, trigger, properties; gate at code review
- Session conversion: $\frac{\text{sessions with purchase}}{\text{total sessions}} \times 100$ — breaks with bad identity
- Identity: deterministic (login) vs probabilistic (device signals)

| Piece | Rule |
|-------|------|
| Naming | object_action, lowercase, underscores |
| Session boundary | 30 min inactivity |

**Exam Tip:** Shipping instrumentation without a tracking plan — guarantees a rework sprint and untrusted rates

> **Events, Users, Sessions** = One user, many sessions, many events; taxonomy is the filing system under every chart

---

# PART 2: THE MAGNIFYING GLASS (Week 2)
*Tukey Before Trust, Stories Before Slides*

---

## Four-Step EDA: Reading the Ledger Before Averaging — Range to Relationships

**The Story:** Before declaring the Emporium "typically" spends Rs. 2,150 per basket, the accountant plots the **whole classroom**: median Rs.

**Key mechanics:**
- Five-number summary: min, Q1, median, Q3, max; IQR = middle 50%
- Right-skewed fashion AOV: mean Rs. 2,150, median Rs. 850 — separate retail vs bulk playbooks
- Box plot whiskers flag outliers for human review, not automatic deletion
- Categories: region, channel, product line — segments before global fixes

| Step | Question |
|------|----------|
| Range | Plausible min/max/mean/median? |
| Shape | Skew, multi-modal? |

**Exam Tip:** Presenting mean AOV as "typical customer" on a right-skewed distribution — ghost premium segment

> **Four-Step EDA** = Range → shape → categories → relationships before trusting any average

---

## IQR Outliers and Pipeline Guards — One Elephant on the Scale

**The Story:** A 160% AOV spike is often one test order or currency bug, not a heroic quarter. The **IQR rule** flags points below $Q1 - 1.5 \times \text{IQR}$ or above $Q3 + 1.5 \times \text{IQR}$.

**Key mechanics:**
- $\text{IQR} = Q3 - Q1$
- Root causes: test orders, duplicate events, currency mix, corporate POs, integration bugs
- Pre-analysis inspection is core work, not polish after the deck
- Histogram before aggregate presentation

| Signal | Likely cause |
|--------|--------------|
| Single extreme max | Test or duplicate row |
| Q4 cluster right | Bulk buyers |

**Exam Tip:** Executives act on dashboard averages you never histogrammed — inspect distribution first

> **IQR Outliers** = Flag beyond $Q1 - 1.5\,\text{IQR}$ and $Q3 + 1.5\,\text{IQR}$; verify before storytelling

---

## Structured vs Unstructured: Fever Chart vs Patient Interview — SQL and Reviews

**The Story:** Return rate jumps 5% → 18% in the ledger instantly; dropdown reasons fill with **other** because real complaints do not fit the form. **Structured** orders tell *what*; **unstructured** reviews and chats tell *why*.

**Key mechanics:**
- Structured: orders, inventory, catalogue — SQL, alerts, scale
- Unstructured: reviews, support, images — causal "why"
- Small urgent sets → manual sample; huge volume → NLP themes (e.g. 65% sizing)
- Consistent schema upfront powers automation (reorder when stock < threshold)

| Type | Best for |
|------|----------|
| Structured | Scale monitoring |
| Unstructured | Explaining spikes |

**Exam Tip:** SQL-only dashboards on return_rate — revenue leaks while you wait for the dropdown to lie

> **Structured vs Unstructured** = SQL shows that it moved; text often shows why it moved

---

## Affinity and Lift: Bundles From Receipts, Not Fame — Market Basket

**The Story:** Everyone buys milk; everyone buys bread — 85% co-purchase can be coincidence. **Lift** asks if $\frac{P(A \cap B)}{P(A) \times P(B)} > 1$ for real affinity.

**Key mechanics:**
- Co-purchase %: orders with A and B among orders with A
- Support: how often pair (A,B) appears globally
- Lift $>1$ affinity, $=1$ independent, $<1$ avoidance
- Merchandising "frequently bought together" should follow lift, not sales rank

| Metric | Misread risk |
|--------|--------------|
| Individual popularity | Irrelevant bundle |
| Co-purchase alone | Both items ubiquitous |

**Exam Tip:** Bundling by individual sales rank — recommends irrelevant accessories

> **Affinity and Lift** = Lift $> 1$ means bought together more than chance; use for bundles

---

## Anomaly Detection: Fire Alarm vs Cooking Smoke — Signal and Noise

**The Story:** Fixed threshold "orders > 3$\times$ daily average" ignores Saturday night. **Rolling z-score** flags when $|z| > 2$ or $3$ against recent mean and std — band widens on peak hours.

**Key mechanics:**
- **Signal:** needs response (outage, fraud, viral demand)
- **Noise:** harmless jitter within seasonal band
- Simple multiples blind to day-of-week; z-scores adapt locally
- Alert fatigue if every blip is an incident; disaster if all alerts ignored

| Approach | Weakness |
|----------|----------|
| Fixed 3$\times$ daily | Ignores weekly pattern |
| Rolling z-score | Needs stable window |

**Exam Tip:** Treating every anomaly as P1 — burns team; ignoring all — misses payment outages

> **Anomaly Detection** = Normal is a band; investigate unusual points; not every spike is a bug

---

## Data Storytelling: Three-Leg Stool — Data, Narrative, Visual

**The Story:** "68% cart abandonment" nods; "two of every three shoppers walk away after filling the cart" moves budgets. Arc for decisions: **context → insight → recommendation** (not the order you cleaned data).

**Key mechanics:**
- Three parts: accurate **data**, stakes **narrative**, memory **visual**
- Arc for decisions: context → insight → recommendation; pyramid for executives (recommendation first)
- Trend context: value + % change vs labelled baseline; line for trends, sorted bar for categories
- **2–3 metrics** per audience as stories; maximise data-ink; direct labels beat 3D pie hunts

| Element | Role |
|---------|------|
| Data | Defensible number |
| Narrative | Human stakes |

**Exam Tip:** Dense tables expecting leadership to synthesise — they will not; you must

> **Data Storytelling** = Context → insight → recommendation; data + narrative + visual

---

# PART 3: THE VITALS WALL (Week 3)
*Executive Physical vs ICU Tiles*

---

## Executive vs Operational Dashboards — Annual Physical vs Monitor Beep

**The Story:** The CEO's **vitals wall** needs five numbers and a trend in 90 seconds — daily refresh is enough. The dark-store manager's **ICU tiles** need red/green per rider and station with minute-level streaming.

**Key mechanics:**
- Executive: **5–8 KPIs** + North Star; CEO/investors; daily cadence; trend context on few numbers
- Operational: per-unit granularity; minutes/streaming; threshold → Slack/WhatsApp
- **5–8 rule:** working memory ~5–9 items; sacrifice coverage for clarity
- Operational needs engineering pipelines, not analyst-only batch overnight

| Dimension | Executive | Operational |
|-----------|-----------|-------------|
| Refresh | Daily / meeting cadence | Minutes / streaming |
| Metrics | Few, strategic | Many, actionable |

**Exam Tip:** Real-time refresh for a weekly CEO review — cost and noise without changed decisions

> **Executive vs Operational** = Cadence and granularity follow the viewer's decision clock

---

## KPI Trees: Multiply the Dials — Traffic, CR, AOV, Repeat

**The Story:** Revenue fell — which dial moved? Paint $\text{Revenue} \approx \text{Traffic} \times \text{CR} \times \text{AOV}$ on the whiteboard; circle the branch.

**Key mechanics:**
- KPI tree is **diagnostic map**, not scorecard where every branch must be green
- Trade-offs normal: higher price raises AOV, may lower CR
- Assign single definitions and owners per metric
- Test owned branch when top metric moves

| Branch owner | Typical lever |
|--------------|---------------|
| Traffic | Marketing |
| CR | Product / checkout |

**Exam Tip:** Averaging away 24% checkout collapse because traffic looks fine — fire is in conversion

> **KPI Trees** = Revenue decomposes into multiplicative drivers; circle what moved

---

## Leading vs Lagging Indicators — Windshield vs Rear-View

**The Story:** Churn at 18% (+3 pts) is rear-view damage. **Leading** signal: "too expensive" tickets tripled **21 days** earlier — steering window.

**Key mechanics:**
- Lagging: revenue, churn %, quarterly retention — audit outcomes
- Leading: ticket themes, NPS drops, funnel friction — weekly ops + thresholds
- Separate weekly leading dashboard with alert playbooks
- Leading symptoms often share cause with lagging outcomes

| Type | Example | Cadence |
|------|---------|---------|
| Leading | Support theme spike | Weekly ops |
| Lagging | Churn report | Monthly board |

**Exam Tip:** Monthly lagging-only reviews — post-mortems, not prevention

> **Leading vs Lagging** = Lagging confirms; leading steers before revenue or churn materialises

---

## Conversion Funnels: Find the Hole Ring — Step Conversion

**The Story:** 6.2% end-to-end sounds mediocre until step math shows **views-to-cart at 27%** is the bottleneck, not checkout at 82%. **Step conversion:** $\frac{\text{users at step } n+1}{\text{users at step } n} \times 100$.

**Key mechanics:**
- Example: 50k opens → 22k views → 6k cart → 3.8k checkout → 3.1k orders
- Fix checkout when view-to-cart leaks — wastes engineering
- Multi-entry paths (search, PDP, recs) merge at shared checkout
- Splitting is habit, not optional analysis

| Step pair | Diagnostic |
|-----------|------------|
| Open → view | Landing relevance |
| View → cart | PDP persuasion |

**Exam Tip:** One healthy segment averaging away broken mobile journey — always segment funnels

> **Conversion Funnels** = Step conversion finds the hole; blended rate hides device failures

---

## Cohort Tables and Heatmaps — Classes by Admission Year

**The Story:** Blended 24% month-2 retention hides January 18% vs March 35%. Rows = **cohort** (signup month); columns = **months since acquisition**; cell = active in month $m$ / original cohort size $\times 100$.

**Key mechanics:**
- Denominator fixed at cohort birth size — never calendar-month columns for lifecycle
- Channel cohorts: referrals 35% month-2 vs paid social 12% → budget toward quality acquisition
- Heatmap colour encodes retention — anomalies vs neighbours flag program changes
- Left-to-right fade is normal attrition

| Read direction | Question |
|----------------|----------|
| Along row | One cohort ageing |
| Down column | Same lifecycle age across cohorts |

**Exam Tip:** Calendar-month columns for retention — breaks fair lifecycle comparison

> **Cohort Heatmaps** = Rows = cohorts; columns = months since start; colour = retention %

---

## Dashboard Clutter: Strip the Fog — Z-Pattern Hierarchy

**The Story:** Ruthlessly cut 3D effects, rainbow legends, spurious decimals, duplicate charts, 47 metrics across 12 tabs. **Z-pattern:** North Star first; drill-down for detail.

**Key mechanics:**
- Pair with Week 2: few metrics, trend label, action path each
- Pretty dashboards that store data instead of protecting attention become wallpaper
- Operational contrast: many tiles vs executive minimalism

| Cut | Why |
|-----|-----|
| 3D / rainbow | Cognitive load |
| Duplicate charts | Same signal twice |

**Exam Tip:** Dashboard as data warehouse wallpaper — if no decision in one meeting, redesign

> **Dashboard Clutter** = Remove ink that does not answer the viewer's 90-second question

---

# PART 4: THE LEDGER ROOM (Week 4)
*Facts, Dimensions, and Trust Gates*

---

## Facts vs Dimensions: Receipts and Index Cards — What vs Who/What/When

**The Story:** **Fact** rows are receipt line items — amounts, quantities, foreign keys. **Dimension** cards hold product category, customer city, date attributes.

**Key mechanics:**
- Facts: measurable events + FKs to dimensions
- Dimensions: descriptive context; surrogate keys in warehouse
- Denormalised wide dims trade storage for simpler BI
- OLTP benefits from same separation — less redundancy

| Role | Holds |
|------|-------|
| Fact | Measures, keys |
| Dimension | Attributes, labels |

**Exam Tip:** Duplicating descriptive text on every fact row — silent conflicts when catalogue changes

> **Facts vs Dimensions** = Facts = what happened; dimensions = who/what/when context

---

## Star Schema: Bicycle Wheel Hub — One Orders Fact

**The Story:** Hub = `fact_orders`; spokes = `dim_product`, `dim_customer`, `dim_date`. Merchandising asks revenue by category; finance by city — same fact grain, different spokes.

**Key mechanics:**
- Lean fact: metrics + FKs; each dimension owns PK and attributes
- Prefer star over disconnected team marts
- Less ideal for deeply nested JSON-only sources without modelling

| Benefit | Risk if skipped |
|---------|-----------------|
| One revenue truth | Two filters, two totals |

**Exam Tip:** Two teams, two revenue numbers from slightly different joins — star prevents fork

> **Star Schema** = Central fact surrounded by dimension spokes via FK joins

---

## Core Commerce Entities: The Order Graph — Silent Join Failures

**The Story:** Dashboard says 200 sofas in stock; warehouse counts 150 — SKU string drift broke the graph edge. Entities: **customer**, **product**, **order**, **order_items** bridge, **inventory** by location.

**Key mechanics:**
- Silent corruption: catalogue refresh remaps `product_id` — inventory on old key → oversell
- Returns must not double-count revenue
- Bundle explosion needs documented mapping table
- No error thrown when join key drifts — dashboards lie quietly

| Entity | Role |
|--------|------|
| order_items | Many-to-many order ↔ product |
| inventory | Stock by variant/location |

**Exam Tip:** Assuming joins always work because SQL runs — key drift is silent

> **Commerce Entities** = Order is a graph of IDs; returns and bundles need explicit facts

---

## Event Schema and Tracking Contract — Camera Log, Not Blur

**The Story:** Behaviour needs contract per click: `event_name`, **properties**, **timestamp**, `user_id` / `session_id`, device context. Three engineers logging add-to-cart three ways breaks dinner-time queries.

**Key mechanics:**
- Aligns Week 1: object_action, lowercase underscores
- Tracking plan before code — business + analyst + developer sign
- "Clean in SQL later" multiplies cost and loses never-captured fields

| Component | Purpose |
|-----------|---------|
| properties | sku, price, category at click time |
| context | Isolate Android vs iOS |

**Exam Tip:** Deferring schema discipline to SQL — historical fields gone forever

> **Event Schema** = Name, properties, timestamp, identity — contract at source

---

## Schema Versioning: API v1 Labels on Boxes — Rupees vs Dollars

**The Story:** Launch USD alongside INR in one column without `schema_version` — revenue trends corrupt confidently. Tag every event with integer **schema_version**; reject invalid payloads at ingestion; document dual-write and backfill in dictionary.

**Key mechanics:**
- Concept: fields $f_1..f_n$ plus $\text{schema\_version} \in \mathbb{Z}$
- Compare pre/post launch only with version filters
- Breaking changes need registered definitions, not Slack archaeology

| Without version | Symptom |
|-----------------|--------|
| Mixed currency | False growth spike |
| New checkout fields | Averaged incompatible rows |

**Exam Tip:** Pre/post feature comparison without version filter — confident wrong conclusion

> **Schema Versioning** = Version tag saves analytics when field meaning changes

---

## Quality, RBAC, and Consent — Accurate Pills to Authorised Hands

**The Story:** Trust needs correct values **and** correct visibility. **Quality pass:** completeness **and** consistency **and** range — all must hold.

**Key mechanics:**
- Completeness: mandatory non-null
- Consistency: order_total ≈ sum(line_items)
- Range: quantity > 0, price within bounds
- Dictionary: column meaning, allowed values, current vs `_v2` tables

| Pillar | Example check |
|--------|---------------|
| Completeness | prescription_id on pharma |
| Consistency | Header vs lines |

**Exam Tip:** Quality without access control — accurate data shown to wrong role still harms

> **Quality and RBAC** = Completeness, consistency, range; plus who may see which rows

---

## Monolith, Headless, and ONDC Fragmentation — Furnished Flat vs Empty Shell

**The Story:** **Monolithic SaaS** bundles storefront — fast launch, limited custom events without apps. **Headless** decouples UI via APIs — engineering cost, measurement freedom.

**Key mechanics:**
- Speed to launch $\propto 1/\text{customisation}$
- Closed platforms centralise data for operator; open networks push integration to each brand
- Cross-app ONDC commerce fragments analytics warehouse design

| Architecture | Tracking implication |
|--------------|----------------------|
| Monolith | Few native custom events |
| Headless | Full UI instrumentation freedom |

**Exam Tip:** Choosing platform for storefront beauty only — you also choose telemetry rights

> **Platform and ONDC** = Architecture sets what you can measure and how hard reconciliation is

---

# PART 5: THE SHOP WINDOW (Week 5)
*One PDP, Three Numbers, One Quadrant*

---

## PDP Triad: Views, Bounce, Add-to-Cart — Footfall vs Persuasion

**The Story:** The **shop window** (PDP) needs three numbers together: **page views** (reach), **bounce rate** (landing fit), **add-to-cart rate** (persuasion). Two pages both reach 96 carts — one from 8,000 views at 1.2%, another from 2,000 at 4.5% — opposite fixes.

**Key mechanics:**
- Bounce: single-page exits / visitors $\times 100$
- ATC: unique add-to-cart / pageviews $\times 100$
- High views alone ≠ success
- Luxury pages may filter browsers — bounce >50% not always failure

| Metric | Failure mode if alone |
|--------|------------------------|
| Views | Vanity traffic |
| Bounce | Misread luxury filter |

**Exam Tip:** Celebrating views when ATC is 1.2% — exposure without persuasion diagnosis

> **PDP Triad** = Views, bounce, add-to-cart together diagnose the window

---

## PDP Quadrant: Stars and Hidden Gems — Traffic vs ATC Grid

**The Story:** Plot SKUs: high/low views vs high/low add-to-cart. **Star** protect and scale; **hidden gem** low views + high ATC → marketing and placement; **problem page** high views + low ATC → UX and traffic quality; **low priority** deprioritise or fix basics.

**Key mechanics:**
- 68% bounce + 1.1% ATC often ad-message mismatch, not only design
- Checklist: enough traffic? qualified audience? persuasion for stayers?
- Map finding to quadrant action

| Quadrant | Action |
|----------|--------|
| Hidden gem | Visibility |
| Problem page | Content / audience |

**Exam Tip:** Redesigning creative when quadrant says exposure failure — wrong prescription

> **PDP Quadrant** = Traffic × ATC grid assigns star, gem, problem, or low priority

---

## Exposure vs Persuasion Failure — Hidden Alley vs Bad Kitchen

**The Story:** Great chef in hidden alley = **exposure failure** (strong ATC, thin traffic). Flashy restaurant, bad food = **persuasion failure** (views without ATC).

**Key mechanics:**
- Marketing spend + weak ATC → on-page quality
- Strong conversion + thin traffic → placement and ads
- Missing photos, thin copy, no social proof → persuasion lane

| Symptom | Lane |
|---------|------|
| High views, low ATC | Persuasion |
| Low views, high ATC | Exposure |

**Exam Tip:** Buying more ads for a persuasion-broken PDP — pours traffic into a leaky window

> **Exposure vs Persuasion** = Low sales can mean unseen great page or seen weak page

---

## Engagement Score: Wishlist Homework — Leading Before Sales Lag

**The Story:** Sales lag; **wishlist**, repeat views, reviews lead — Zeigarnik bookmark effect. Weighted score example: $\text{Score} = (\text{wishlist} \times 1) + (\text{repeat visits} \times 2) + (\text{reviews} \times 3)$.

**Key mechanics:**
- Deeper actions get higher weights — predict conversion
- Revisit weights when behaviour or channel mix shifts
- Product B can beat A on score with fewer wishlists but more reviews

| Lifecycle | Weight toward |
|-----------|---------------|
| New launch | Intent signals |
| Mature | Sales + reviews |

**Exam Tip:** Set-and-forget weights after one quarter — behaviour shifts invalidate score

> **Engagement Score** = Weighted leading signals predict demand before sales catch up

---

## On-Site Search: Dictated Purchase Orders — Zero, Low, High Buckets

**The Story:** Searchers convert ~2$\times$ browsers — they state intent. **Zero results** = tagging or stock gap; **results but low conversion** = ranking or PDP mismatch; **high conversion** = protect rank.

**Key mechanics:**
- Operational loop: frequency → result count → conversion → fix tagging or PDP
- High-frequency zero-result queries are urgent procurement or synonym work

| Outcome | Fix |
|---------|-----|
| Zero results | Synonyms, stock |
| Low CVR with results | Ranking, thumbnails |

**Exam Tip:** Ignoring search logs — customers write your gap analysis for free

> **On-Site Search** = Intent channel; zero vs low-high conversion buckets drive fixes

---

## Sales, Conversion, Return Rate: Twin Dresses — Revenue vs Profit Hero

**The Story:** Two dresses, same revenue — one 10k views, 6% CR, 4% returns; another 50k views, 1.2% CR, 22% returns. Second is operational disaster.

**Key mechanics:**
- Pareto: ~8% SKUs → ~50% revenue — prioritise roster
- Plot sales vs quality ($1 - \text{return rate}$ or conversion)
- Re-segment quarterly; seasonality moves SKUs

| KPI | Blind spot |
|-----|------------|
| Revenue alone | Return sink "stars" |

**Exam Tip:** Promoting high-revenue SKU with 22% returns — profit hero ≠ revenue hero

> **Product Portfolio KPIs** = Sales, conversion, returns together for catalogue truth

---

# PART 6: THE FLOOR PLAN CREW (Week 6)
*Where the SKU Sits on the Digital Shelf*

---

## Merchandising Arc: Zoom Out Three Times — Slot, Shelf, Category, Portfolio

**The Story:** Week 5 fixed one menu item; Week 6 asks whether the **spotlight on the board** grew restaurant revenue or only stole the next dish's order. Arc: **placement CTR** → **incremental lift** → **digital shelf** → **category SPLY** → **portfolio heroes**.

**Key mechanics:**
- Module 5 = one SKU; Module 6 = placement, shelf face, category rhythm, portfolio budget
- Same chair: 500 vs 408 clicks meaningless without impressions denominator

| Zoom level | Question |
|------------|----------|
| Placement | Fair click rate? |
| Category | True growth? |

**Exam Tip:** Optimising one carousel tile without category cannibalisation math — shifted thirst, not grew it

> **Merchandising Arc** = Placement → attribution → shelf → category seasonality → portfolio

---

## Placement CTR: Fair Billboard Judging — Clicks per Hundred Impressions

**The Story:** Banner 500 clicks on 50,000 impressions vs sidebar 408 on 8,000 — banner may be weaker per viewer. $\text{CTR} = \frac{\text{clicks}}{\text{impressions}} \times 100$.

**Key mechanics:**
- Normalise every zone before reallocating space
- Raw click volume rewards high-traffic zones, not relevance

| Metric | Bias |
|--------|------|
| Raw clicks | Traffic zone size |
| CTR | Per-exposure strength |

**Exam Tip:** Reallocating to highest raw clicks — confounds traffic with creative quality

> **Placement CTR** = Clicks / impressions; fair compare before moving SKU slots

---

## Incremental Lift, Cannibalisation, Holdout — Soda Shift vs Cooler Growth

**The Story:** Featured watch +30% SKU sales sounds heroic until category grew only 1% — **cannibalisation**. **Holdout** 5–10% never see placements → continuous baseline.

**Key mechanics:**
- Before/after confounds seasonality and other changes
- Compare featured SKU + sibling category SKUs
- Celebrate only after category-flat math

| Pitfall | Fix |
|---------|-----|
| Before/after | Randomised A/B |
| SKU-only lift | Category total |

**Exam Tip:** Hero SKU up, category flat — redirection, not incremental demand

> **Merchandising Lift** = Holdout + category check; lift formula on randomised test

---

## Digital Shelf: Three-Second Product Card — Image, Title, Stars, Price

**The Story:** On marketplace search, the **product card** is the shelf — decide in ~3 seconds. Hero image clutter, vague title, thin reviews, unclear discount lose to neighbour with clear pack shot and stars.

**Key mechanics:**
- Quarterly benchmark: rank, share of search, review volume, price posture
- Authentic review growth beats copied competitor tricks
- Enterprise scrape-and-alert on broken images or price moves

| Asset | Failure |
|-------|---------|
| Hero image | SKU invisible in lifestyle clutter |
| Ratings | Low volume buries rank |

**Exam Tip:** Emotional title without specs — loses spec-search shoppers

> **Digital Shelf** = Card is one conversion unit: image, title, ratings, price/stock

---

## Category KPIs and SPLY: Rainwear MoM Panic — Same Month Last Year

**The Story:** Rainwear July $100k → September $30k looks like collapse until last September was ~$31k — **SPLY** not MoM panic. Category growth can mask dying core line hidden by one viral SKU — disaggregate revenue, CR, penetration, AOV.

**Key mechanics:**
- **Additive decomposition:** trend + seasonal cycle + noise
- Procure 4–6 months ahead of peaks; market high-conversion seasonal windows
- Two equal-revenue categories may need opposite investment

| Compare | When |
|---------|------|
| MoM | Non-seasonal |
| SPLY | Highly seasonal |

**Exam Tip:** Diagnosing predictable autumn trough as product crisis — seasonal not structural

> **SPLY Seasonality** = Same period last year separates weather from bankruptcy

---

## Portfolio Heroes and Long Tail — ER Staffing, Not Equal Slices

**The Story:** ~25 hero styles → ~55% revenue; ~300 SKUs → ~8%. Uniform budget across 800 SKUs starves bestsellers.

**Key mechanics:**
- Segments: hero, long tail, seasonal, discontinuation candidate
- Example shift: 60% heroes, 30% protect tail, 10% exploratory
- Chronic laggards after diagnosis → prune

| Segment | Stance |
|---------|--------|
| Hero | Prevent stock-outs |
| Long tail | Differentiation, lean ads |

**Exam Tip:** Equal ad slices — missed demand on bestsellers while funding zombies

> **Portfolio Segmentation** = Concentrate on heroes; long tail gets different playbook

---

# PART 7: THE FOOTPATH MAP (Week 7)
*Stitched Journeys Across Weeks and Channels*

---

## Beyond Single Session: Last Door vs Twelve-Day Path — Multi-Touch Reality

**The Story:** Module 3 followed one visit; Module 7 lines up ad day 1, recommendation, search browse, email click twelve days later, purchase. **Last-click** credits only the email and starves awareness — same Emporium customer, wrong budget story.

**Key mechanics:**
- Single-session dashboards hide 12-day decision cycles
- Value shared across touchpoints; attribution is a modelling choice (Week 12 deep dive)
- Stitch requires stable `user_id` across web, app, email, ads

| View | Blind spot |
|------|------------|
| Last touch | Early discovery |
| One session | Cross-week consideration |

**Exam Tip:** Cutting influencer spend because last-click is zero — path presence may still drive high-value buyers

> **Multi-Week Journeys** = Relationship paths span channels; last click mis-credits the story

---

## Journey Maps: Dispatch Log Tuple — Identity, Sort, Visualise

**The Story:** Formal journey = ordered **(timestamp, channel, event)** for one `user_id`. Train dispatch logs: gate scans matter lined up on a timeline.

**Key mechanics:**
- Step 1: identity stitch across surfaces
- Step 2: chronological sort exposes gaps
- Step 3: visual — time on x-axis, channels on y-axis
- Touchpoints concrete: impression, email click, PDP view

| Build step | Output |
|------------|--------|
| Stitch | One customer key |
| Sort | Stall vs progress gaps |

**Exam Tip:** Plotting sessions without identity merge — duplicate strangers, fractured paths

> **Journey Maps** = Timestamp-channel events for one stitched user_id

---

## Path Analysis: Airport Signage at Scale — Sankey, Clusters, PrefixSpan

**The Story:** One odd path is anecdote; ten thousand paths show highways. **Sankey** for step volumes; **clustering** collapses millions into archetypes; **PrefixSpan** mines frequent subsequences.

**Key mechanics:**
- Nonlinear navigation normal — cart → recipe → cart may be habit
- High revisit ≠ broken UX — can be comparison shopping
- Combine mining with qualitative context

| Technique | Use |
|-----------|-----|
| Flow diagram | Step-to-step volume |
| Clustering | Archetype paths |

**Exam Tip:** Rigid ideal funnel forbidding back-edges — mislabels habitual loops as bugs

> **Path Analysis** = Aggregate flows find stalls; cluster before one-off anecdotes

---

## Leakage vs Natural Drop-Off: Evaporation vs Crack — Baseline $\mu$

**The Story:** Payment step steady **30%** drop for 52 weeks = natural $\mu$. Jump to **55%** after release = **leakage** $x_{\text{current}} - \mu$.

**Key mechanics:**
- Natural drop-off: stable historical exit rate over clean window (e.g. 90 days)
- Leakage: meaningful deviation after ruling out promotions/outages
- 50% drop healthy on heavy signup step, alarming on one-click confirm — own baseline each step

| Signal | Response |
|--------|----------|
| Stable $\mu$ | Micro-optimise or accept |
| Spike vs $\mu$ | Incident investigation |

**Exam Tip:** Panic at 50% drop without historical baseline — may be normal for that step

> **Leakage vs Natural** = Compare current step rate to long-run $\mu$; spike is leak

---

## Behavioural Segments and Real-Time State — Gym by Attendance, Not Age

**The Story:** Segment by **cart_abandoner**, browse-heavy, repeat buyer — not age alone. Streaming: abandon event flips state → exit-intent within minutes → on purchase mark `recovered_via_reminder`.

**Key mechanics:**
- One broadcast underperforms segment triggers
- Demographics rarely explain abandon timing; recent actions do
- Module 7 diagnosis feeds Module 8 CRO tests

| Segment | Offer type |
|---------|------------|
| Abandoner | Shipping / reminder |
| Champion | Loyalty, not discount |

**Exam Tip:** Demographic-only CRM — misses hot intent window

> **Behavioural Segments** = Actions predict intent; real-time state enables timely rescue

---

# PART 8: THE CHECKOUT DESK (Week 8)
*Friction, Trust, Relevance, and ICE*

---

## CRO Loop and Conversion Definition — Fix the Pipe, Not the Pump

**The Story:** $\text{Conversion rate} = \frac{\text{conversions}}{\text{visitors}} \times 100$. CRO improves ratio without buying more traffic — fix leaks, not pump harder.

**Key mechanics:**
- Velocity: disciplined experiments per month beat one annual "perfect" test
- Dark patterns erode trust and CLV — optimise clarity, not deception

| Approach | Outcome |
|----------|---------|
| Iterative tests | Compounding learning |
| Big bang redesign | Often flat |

**Exam Tip:** Manipulative urgency banners — short CVR bump, long trust collapse

> **CRO Loop** = Diagnose → hypothesise → test → learn; same traffic, more output

---

## Three Levers: Friction, Trust, Relevance — Hospital Portal Parable

**The Story:** Mandatory account wall (**friction**), no compliance badges (**trust**), generic kits to ICU buyers (**relevance**) — checkout losses often need all three levers, not one hero button.

**Key mechanics:**
- Friction: long forms, surprise fees, forced registration
- Trust: reviews, guarantees, security badges, returns clarity
- Relevance: right SKU, segment layout, shipping logic

| Lever | Checkout example |
|-------|------------------|
| Friction | Extra OTP step |
| Trust | Missing return policy |

**Exam Tip:** A/B only button colour while trust and fees unchanged — leaves table stakes broken

> **Three Levers** = Friction, trust, relevance — sustainable CRO balances all

---

## Cart Abandonment Decomposition — Triage, Billing, Pharmacy

**The Story:** ~68% industry abandon is blurry until step funnel: 1000 carts → 650 shipping → 422 payment → 342 purchase. $\text{Abandonment} = 1 - \frac{\text{completed purchases}}{\text{carts created}}$.

**Key mechanics:**
- Impact matrix: high volume × high abandon = urgent cell
- Aggregate confirms leak somewhere, not where

| Filter | Why |
|--------|-----|
| Device | Mobile friction |
| Cart value | High-AOV steps differ |

**Exam Tip:** One blended abandon rate for executive — useless for engineering queue

> **Cart Abandonment** = Step-level funnel + segments; formula $1 - \text{completions}/\text{carts}$

---

## Recovery Lift and Holdout — Medicine Without Placebo

**The Story:** "12% recovered by email" overstates if 9% would return anyway. $\text{Incremental lift} = \text{recovery}_{\text{treatment}} - \text{recovery}_{\text{holdout}}$.

**Key mechanics:**
- Always holdout or control group
- Prune sequences with zero incremental conversion

| Metric | Trap |
|--------|------|
| Headline recovery | Ignores organic return |
| Incremental | True campaign value |

**Exam Tip:** Crediting email for shoppers who always come back Tuesday — inflate ROI

> **Recovery Lift** = Treatment recovery minus holdout recovery

---

## UX Analytics and Testable Hypotheses — Camera Plus Footfall

**The Story:** Heatmap shows clicks only above first photo — ingredients unseen → move trust into top ~85% viewport → A/B 12% → 14.2% ATC. Template: Because [data observation], if we [change], then [metric] will [direction].

**Key mechanics:**
- Click heatmap: attention clusters
- Scroll map: vertical reach
- Session recording: rage clicks, search-then-exit
- One recording = clue; 38% hit same hurdle = ticket

| Tool | Reveals |
|------|---------|
| Scroll map | Content never seen |
| Recording | Hesitation pattern |

**Exam Tip:** Post-hoc celebrating 0.5% noise — pre-registered threshold required

> **UX to Hypothesis** = Heatmaps/recordings become Because–If–Then tests

---

## ICE Prioritisation — ER Triage for Experiments

**The Story:** Score **Impact**, **Confidence**, **Ease** 1–10 each; $\text{ICE} = \text{Impact} + \text{Confidence} + \text{Ease}$. Rank backlog — ship quick high-ICE wins; park low-ease platform bets unless impact dominates.

**Key mechanics:**
- Limited sprint capacity demands triage
- Aligns Week 1 insight-to-action prioritisation

| Score part | Meaning |
|------------|---------|
| Impact | Revenue/CR upside |
| Confidence | Evidence strength |

**Exam Tip:** Multi-month rewrite ranked above one-day trust badge — mis-prioritised ICE

> **ICE Prioritisation** = Impact + confidence + ease ranks the experiment queue

---

# PART 9: THE LOYALTY PARLOUR (Week 9)
*Lifecycle Stages and the CLV Ledger*

---

## Lifecycle vs Funnel: Ward vs Ward Flow Chart — Months vs Hours

**The Story:** **Lifecycle** (months–years): acquisition → activation → retention → referral → revenue → repeat. **Funnel** (hours–days): steps inside one visit.

**Key mechanics:**
- Stage health: users progressing to next / users in stage $\times 100\%$
- Company B matched A on acquisition, quadrupled payers by fixing activation/retention only
- Flawless checkout ≠ six-month retention

| Lens | Horizon |
|------|---------|
| Lifecycle | Relationship months |
| Funnel | Session steps |

**Exam Tip:** Optimising checkout while activation stalls — leaky bucket at first value moment

> **Lifecycle vs Funnel** = Lifecycle picks stage; funnel diagnoses steps inside weak stage

---

## Acquisition Cohorts: Quality vs Volume — Easier Intakes Each Year

**The Story:** Revenue rose six months while each new monthly cohort's first-90-day spend fell ~8% vs prior — volume disguised intent decay. Read across row for ageing; down column for same-age quality across cohorts.

**Key mechanics:**
- Fair policy evaluation: age-aligned cohorts, weeks-since-signup columns
- Difference-in-differences when confounders exist
- Fit early decay (e.g. $\lambda$) to forecast year before elapsed

| Read | Detects |
|------|---------|
| Down column | Onboarding improving? |
| Across row | Cohort ageing curve |

**Exam Tip:** Blended retention after product change — legacy subs mask new signup weakness

> **Acquisition Cohorts** = Same-age groups reveal quality decay aggregate revenue hides

---

## CLV and CLV/CAC — Gym Member Over Three Years

**The Story:** Historic CLV: AOV $\times$ frequency $\times$ duration (gross/net of churn). First transaction Rs.

**Key mechanics:**
- Spend rational when CLV meaningfully exceeds CAC
- Positive acquisition revenue can destroy cash if CAC > CLV every signup
- Apply CLV to support tiers and retention caps

| Ratio | Interpretation |
|-------|----------------|
| CLV/CAC low | Channel unsustainable |
| CLV/CAC healthy | Room to scale (with cohort proof) |

**Exam Tip:** Scaling on week-one ROAS — celebrates bargain hunters who churn by month six

> **CLV and CLV/CAC** = Lifetime worth vs acquisition cost governs spend courage

---

## Repeat Purchase Rate and Channel Pipeline — Pulse Before Blood Panel

**The Story:** **RPR** in tight window (e.g. 90 days) moves before full CLV refresh.

**Key mechanics:**
- Drivers beyond price: convenience, personalisation, habit design
- Scale core budget after retention patterns clarify
- All-time RPR diluted by ancient history

| Metric | Timing |
|--------|--------|
| 90-day RPR | Early warning |
| Full CLV | Strategic allocation |

**Exam Tip:** Permanent budget from creative test week — wait for repeat proof

> **RPR and Channels** = Short-window repeat leads; judge channels on full spend-to-CLV pipe

---

## Activation and Referral: First Session Within 24 Hours — Membership vs Visit

**The Story:** Meditation app: ad acquisition useless without **first guided session within a day** (activation). Three weekly returns (retention); friend share (referral).

**Key mechanics:**
- Six-step repair: mark weak stage → nested funnel → fix bottleneck → re-measure health
- Download count optimisation with stalled activation reproduces leaky bucket at stage two

| Stage | Risk if ignored |
|-------|-----------------|
| Activation | Paid users never taste value |
| Referral | Trust promise mismatch |

**Exam Tip:** Viral referral program on broken onboarding — imports churn at discount

> **Activation and Referral** = First value moment and trusted invites close the lifecycle loop

---

# PART 10: THE STAMP BOOK (Week 10)
*RFM, Retention Math, and Profit Heroes*

---

## RFM Segmentation: Library Card Stamps — Recency, Frequency, Monetary

**The Story:** Three ledger numbers: **recency** (last order), **frequency** (orders in window), **monetary** (spend). Quintile scores 1–5 → cells: Champions, At Risk, Lost.

**Key mechanics:**
- Champions: loyalty perks, not blanket discounts
- At Risk: timed meaningful offers
- Lost: exclude from expensive blasts
- Monthly snapshot — diagnoses, does not prove causation

| Segment | Treatment |
|---------|-----------|
| At Risk | Win-back |
| Champion | Recognition |

**Exam Tip:** Blanket 20% off to everyone — wastes margin on who would buy anyway

> **RFM Segmentation** = Recency, frequency, monetary ranks who matters now

---

## Retention Rate: Subtract New Users — Fuller Bucket, Rotting Bottom

**The Story:** 1,000 Jan users, 1,100 active Feb with 300 new → retention $\frac{1100-300}{1000}=80\%$, not naive 10% "growth." $\text{Retention} = \frac{\text{active end} - \text{new}}{\text{active start}} \times 100\%$.

**Key mechanics:**
- Cohort retention for signup groups ageing together
- Rolling retention for monitoring — legacy can prop average while new cohorts weaken (meal-kit 55% rolling vs 45% new cohorts)

| Trap | Fix |
|------|-----|
| Gross active up | Subtract acquisitions |
| Blended average | Cohort curves |

**Exam Tip:** Celebrating 10% user growth with 20% true churn — arithmetic illusion

> **Retention Formula** = End active minus new, over start; then times 100%

---

## Churn Windows by Category — Mattress vs Grocery Clock

**The Story:** Churn = inactivity past threshold matching **purchase cycle**. Mattress buyer "lost" at 90 days on grocery app's rule — false alarm.

**Key mechanics:**
- Churn + retention = 100% for fixed cohort/window
- Wrong window: false alarms or false calm
- Seasonal B2B at 30 days flags everyone

| Category | Window mindset |
|----------|----------------|
| Grocery | Short |
| Mattress | Long |

**Exam Tip:** Single global 90-day churn rule — category nonsense

> **Churn Definition** = Inactivity threshold must match natural purchase cadence

---

## Propensity vs Uplift: Who to Save — Smoke vs Persuadable Middle

**The Story:** **Propensity:** who likely churns — monitoring. **Uplift:** who changes outcome if intervened — budget fit.

**Key mechanics:**
- Early signals: login drop, widening order gaps, stacked tickets
- Weighted risk score ranks finite retention spend
- Blanket renewal discounts frustrate champions who would renew

| Model | Budget |
|-------|--------|
| Propensity | Alerts |
| Uplift | Incentive spend |

**Exam Tip:** Retention budget on highest propensity only — pays customers already gone

> **Propensity vs Uplift** = Spend save offers on uplift, not highest churn score alone

---

## Cost-to-Serve: Revenue Rank ≠ Profit Rank — Sends Half the Dishes Back

**The Story:** Support tickets, returns logistics, shipping subsidies, handling — **cost-to-serve** collapses net profit while gross revenue looks dominant. Strategic retention on profit heroes, not revenue wallpaper alone.

**Key mechanics:**
- High-touch for high-margin low-friction; automate costly chronic accounts unless strategic
- Pair revenue rank with CTS before retention team assignment

| Account type | Service stance |
|--------------|----------------|
| High revenue, high CTS | Constrain intensity |
| Moderate revenue, low CTS | Protect |

**Exam Tip:** VIP team on top revenue account with 40% return rate — profit sink

> **Cost-to-Serve** = Margin reality after support, returns, and shipping subsidies

---

# PART 11: THE BACK SHED (Week 11)
*SLA Relay, Shelves, Returns, and Fraud Lanes*

---

## Order Stages and SLA Cascade — Missed Baggage, Perfect Truck

**The Story:** Relay: placed → confirmed → packed → shipped → delivered. One stage over SLA budget pushes customer promise — miss packing, plane leaves without bag even if last-mile was fine.

**Key mechanics:**
- Express delay cost: overdue shipments $\times$ cancel propensity $\times$ CLV → investment case
- Fix loudest stage without SLA map may miss true constraint downstream

| Diagnostic | First step |
|------------|------------|
| Late deliveries | Per-stage overrun map |

**Exam Tip:** Blaming carriers when packing overrun started the miss — cascade from upstream

> **SLA Cascade** = Sum of stage budgets sets promise; measure overrun per leg

---

## Sell-Through, Turnover, Fast vs Slow — Dusty Aisle Behind Headline 5.5×

**The Story:** $\text{Sell-through} = \frac{\text{units sold}}{\text{units available}}$; turnover = COGS or sales / average inventory. Blended 5.5× turnover hides decor 18× beside furniture <1×.

**Key mechanics:**
- Carrying cost on idle units is trapped working capital
- Category splits precede aggregate KPI reviews
- Fast movers: frequent small replenishment; slow: markdown triggers

| Class | Policy |
|-------|--------|
| Fast | Tight monitor |
| Slow | Capital recovery |

**Exam Tip:** Comfortable blended turnover while one aisle gathers dust 14 months — split categories

> **Inventory Velocity** = Sell-through and turnover by category, not blended comfort

---

## Stock-Outs, Reorder Point, Seasonality — Flu Week on Last Month's Calm

**The Story:** **Reorder point** = expected demand during lead time + **safety stock**. Static points overstock troughs, stock out peaks.

**Key mechanics:**
- Audit repeat stock-out SKUs
- Seasonal multipliers on baseline demand
- Automate POS → rolling average → reorder engine
- Flat historical averages fail front-loaded seasonal spikes

| Phase | Action |
|-------|--------|
| Audit | Repeat offenders |
| Seasonal | Demand multipliers |

**Exam Tip:** Reordering on last month's calm during Diwali ramp — predictable revenue loss

> **Replenishment** = Dynamic reorder point plus safety stock; timing equals magnitude

---

## Returns Analytics and Fraud Lanes — Readmission Reasons and Airport Security

**The Story:** Return rate by SKU/channel/**reason** (fit, quality, late delivery) — Pareto on reasons guides imagery and sizing charts. **Fraud scoring:** green auto-approve bulk, red block, yellow OTP/human review.

**Key mechanics:**
- Aggressive promos can lift returns when bargain buyers over-order expecting easy refund
- Fraud patterns adapt — periodic threshold review

| Score band | Lane |
|------------|------|
| Low | Green approve |
| Mid | Yellow challenge |

**Exam Tip:** Binary decline-all rules block good shoppers; for ops symptoms — SLA gap first, partner splits, return Pareto, category turnover

> **Returns and Fraud** = Reason Pareto fixes catalogue; tiered fraud lanes balance throughput

---

# PART 12: THE WEATHER VANE (Week 12)
*Forecast Bets, Attribution Lenses, and Recommendation Clerks*

---

## Demand Forecasting: Grounded Bets — Pack for Three Winters, Not Vibes

**The Story:** Every PO bets on future demand. Gut assumes flat 2× for four weeks when history shows 40% lift only first two weeks.

**Key mechanics:**
- Over-forecast → markdowns; under-forecast → lost share; wrong timing → trapped capital
- Accuracy alone insufficient if four-week moving average already passes tolerance

| Failure | Cost |
|---------|------|
| Over-forecast | Markdown capital |
| Under-forecast | Stock-out share |

**Exam Tip:** Neural forecast that barely beats moving average — negative FVA

> **Demand Forecasting** = Estimation with error bands; FVA justifies complexity

---

## MAPE, Bias, Simple Methods — Speedometer Average Before Gyroscope

**The Story:** Start simple moving average, weighted MA, exponential smoothing. **MAPE** = mean absolute percentage error vs actuals for cross-SKU compare.

**Key mechanics:**
- Four steps: set acceptable MAPE → simplest method → evaluate MAPE **and** bias together → complex models only if gain exceeds cost
- Intuition misjudges magnitude **and** timing of peaks

| Step | Question |
|------|----------|
| 1 | What MAPE is acceptable? |
| 2 | Simplest method first? |

**Exam Tip:** Complex model with better MAPE but worse bias and 10× ops cost — wrong trade

> **MAPE and Bias** = Percentage error plus signed drift; simple methods first

---

## Seasonality vs One-Off Events — Diwali Returns, Celebrity Tweet Might Not

**The Story:** **Seasonality** repeats across years — Diwali lights, rainwear curve. One-off viral spike is event to explain, not pattern to scale.

**Key mechanics:**
- Procure surge plus supplier delay in pre-peak months
- Graduated markdown ladder recovers value post-peak
- Post-mortem updates indices for next cycle

| Pattern | Planning |
|---------|----------|
| Multi-year peak | Seasonal index |
| Single spike | Do not annualise |

**Exam Tip:** Staffing only peak week without preseason inbound — repeat bottleneck next year

> **Seasonality** = Recurring cycles vs one-off events; plan ramp, peak, and clearance

---

## Marketing Attribution Lenses — Relay Credit Rules

**The Story:** Models are lenses, not ground truth. **Last click** credits final touch — blinds discovery.

**Key mechanics:**
- Document model version when executives track QoQ marketing ROI
- Parallel runs when journeys shift

| Model | Blind spot |
|-------|------------|
| Last click | Top of funnel |
| First click | Closing nurture |

**Exam Tip:** Cutting awareness spend because last-click dashboard is empty — lens illusion

> **Attribution Models** = Pick lens for the budget decision; document blind spots

---

## Recommenders and Cold Start — Clerk Knows "Readers Like You" or "Books Like This"

**The Story:** **Collaborative filtering:** interaction history, serendipity, weak on new user/SKU. **Content-based:** attributes, surfaces new items, limited novelty.

**Key mechanics:**
- AI automates same questions course taught — data quality still governs trust
- Consistent product master powers online and in-store ranking

| Approach | Cold start |
|----------|------------|
| Collaborative | Needs history |
| Content-based | Attribute neighbours |

**Exam Tip:** Pure collaborative on day-one new tent — no interactions, no ranking

> **Recommendation Systems** = Collaborative plus content hybrid handles cold start and scale

---

# PART 13: THE CONTROL TOWER (Week 13)
*Identity, North Star, Privacy, and Maturity*

---

## Omnichannel Identity and Cannibalisation — Two Hotel Names, One Traveler

**The Story:** App browse + store purchase must be **one profile** or channels double-count and mis-credit. Cosmetics pop-up: strong store sales, **flat citywide total** — redistribution not incremental demand.

**Key mechanics:**
- Unified ID joins web, POS, mobile for continuous journeys
- Cross-channel conversion: share of unique individuals purchasing anywhere
- Cannibalisation index needs identity-merged or geography-level totals

| Celebration trap | Fix |
|------------------|-----|
| Channel sales up | City/identity merged total |

**Exam Tip:** Pop-up "success" without holdout and city total — rewarded poaching own online customers

> **Omnichannel Identity** = One person one profile; cannibalisation needs merged truth

---

## North Star, KPI Governance, Guardrails — Steps Without Knee Injury

**The Story:** **North Star** aligns long-term outcome (quality revenue, retained active buyers) — not every tactical weekly number. Supporting KPIs split leading/lagging.

**Key mechanics:**
- Discount-fuelled revenue record with flat repeat = guardrail failure, not North Star win
- Quarterly governance retires obsolete KPIs

| Element | Purpose |
|---------|---------|
| North Star | Align company |
| Guardrails | Stop toxic optimisation |

**Exam Tip:** North Star = revenue only — discount spike wins while loyalty bleeds

> **North Star Governance** = One honest headline metric plus defined supporting tree

---

## DPDP and Granular Consent — Delivery Address ≠ Ad Address

**The Story:** India's **Digital Personal Data Protection Act** (2023; phased rollout through 2027) demands purpose limitation and **granular consent** — separate yes for delivery vs marketing. Bundled mandatory marketing risks penalties and trust erosion.

**Key mechanics:**
- Privacy and personalisation complementary when architecture enforces boundaries
- Consent metadata on events and profiles for erasure and lawful personalisation

| Practice | Risk if skipped |
|----------|-----------------|
| Bundled consent | Legal and trust |
| No minimisation | Over-collection |

**Exam Tip:** One checkbox for all purposes — illegal personalisation substrate

> **DPDP and Consent** = Purpose-specific consent enables trusted personalisation

---

## Maturity Roadmap: People, Process, Technology — Jet Cockpit Without Training

**The Story:** Skip reporting discipline → shiny ML on broken spreadsheets nobody acts on. Maturity ladder: **foundational** reporting → **diagnostic** segmentation/cohorts → **predictive** forecast/risk/recs → **prescriptive** workflows tied to actions.

**Key mechanics:**
- Embedded analysts with stakeholders plus central standards
- RACI on metric definition changes and experiment sign-off
- Socialise trade-off memos leaders can approve — trust from small accurate wins

| Stage | Capability |
|-------|------------|
| Foundational | Clean definitions |
| Predictive | Models on trusted data |

**Exam Tip:** Million-dollar platform without trained owners — zero operational value

> **Analytics Maturity** = People–process–technology ladder before flashy models

---

## Whole-Course Recap Map — Thirteen Floors, One Emporium

**The Story:** The **Riverside Emporium** runs from receipt chute (W1) through magnifying glass, vitals wall, ledger room, shop window, floor plan, footpath map, checkout desk, loyalty parlour, stamp book, back shed, and weather vane, to the control tower (W13). Habit chain: **collect → trust → diagnose → segment → test with holdouts → govern → act**.

**Key mechanics:**
- Symptom routes: broken metric → W1 backward chute; lying average → W2 EDA; two revenues → W4 star; banner lift → W6 holdout; funnel spike → W7 vs $\mu$; afford spend → W9 CLV/CAC; save offers → W10 uplift; stock → W11–W12 forecast + reorder; pop-up → W13 identity
- Metric anchors: CTR $= \text{clicks}/\text{impressions}$; ATC $= \text{add-to-cart}/\text{PDP views}$; CVR $= \text{orders}/\text{sessions}$ (fix numerator); MAPE $=$ mean abs % forecast error; CLV/CAC $>3$ often cited as healthy

```mermaid
flowchart TD
  W1[W1 Value chain events] --> W2[W2 EDA stories]
  W2 --> W3[W3 Dashboards funnels]
  W3 --> W4[W4 Data model governance]
  W4 --> W5[W5 PDP search]
  W5 --> W6[W6 Merchandising]
  W6 --> W7[W7 Journeys leakage]
  W7 --> W8[W8 CRO testing]
  W8 --> W9[W9 Lifecycle CLV]
  W9 --> W10[W10 RFM retention]
  W10 --> W11[W11 Ops inventory]
  W11 --> W12[W12 Forecast attribute recs]
  W12 --> W13[W13 Strategy recap]
```

**Exam Tip:** The course is an operating system, not a metric dictionary — every chart owes the value chain and a decision owner

> **Whole-Course Recap** = One metaphor, thirteen weeks: click → insight → governed action

---

*Last compiled: 2026-12-04 | BITS Pilani — Analytics for E-Commerce*

---
