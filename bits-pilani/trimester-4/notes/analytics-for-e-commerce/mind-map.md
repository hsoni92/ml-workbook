# Analytics for E-Commerce: Revision Mind Map

> One page for Weeks 1 to 13. The course turns a customer's click into a decision: collect it, trust it, read it, fix what leaks, value the customer, run the operations, look ahead, then run it all as an organisation. Each week below says what the previous week left open and how this week answers it. Full detail is in the weekly notes.

## Course arc

```mermaid
flowchart TD
    subgraph A["Build the base"]
        W1["W1 Value chain<br/>who owns the data, events"] --> W2["W2 EDA and stories<br/>is the data true?"]
        W2 --> W3["W3 Dashboards and funnels<br/>standing reports"]
        W3 --> W4["W4 Data models and governance<br/>can the numbers be trusted?"]
    end
    subgraph B["Fix the store"]
        W5["W5 Product page and search"] --> W6["W6 Merchandising"]
        W6 --> W7["W7 Journeys and leakage"]
        W7 --> W8["W8 CRO and tests"]
    end
    subgraph C["Value the customer"]
        W9["W9 Lifecycle and CLV"] --> W10["W10 RFM, retention, profit"]
    end
    subgraph D["Run and plan the business"]
        W11["W11 Operations and inventory"] --> W12["W12 Forecast, attribution, recommendations"]
    end
    W13["W13 Strategy: identity, North Star, consent, maturity"]
    W4 --> W5
    W8 --> W9
    W10 --> W11
    W12 --> W13
```

## The story, week by week

### Part A: Build the base (Weeks 1 to 4)

**Week 1: Value chain.** Starting point: the headphone brand that sells on its own site or on a marketplace.
- Who sells decides what data you own. **D2C** (direct to consumer) keeps margin and data; a **marketplace** gives reach but charges commission and hides the buyer. India adds dark stores (small fulfilment centres closed to shoppers) and **ONDC** (Open Network for Digital Commerce, an open network of buyers and sellers).
- A tap travels five stages: collect, store, process, analyse, act. When a number looks wrong, debug backward from the dashboard.
- The raw material is the **event** (one recorded action, such as add to cart), grouped into **sessions** (one visit) and tied to a user. Teams agree names in a **tracking plan** so events mean the same thing everywhere.
- Left open: the data now flows, but is it telling the truth?

**Week 2: EDA and stories.** Answers it with exploratory data analysis (EDA: look at the data before trusting it).
- Check shape and averages, flag outliers with the **IQR rule** (values far outside the middle half of the data), and investigate before deleting them.
- Numbers say what and how much; text such as reviews says why. **Lift** (how much more often two items sell together than chance predicts) finds bundles. A **Z-score** (distance from the recent mean in standard deviations) flags anomalies.
- Present findings as context, insight, recommendation.
- Left open: these checks are one-off; the business needs them on screen every day.

**Week 3: Dashboards and funnels.** Turns the checks into standing reports.
- Executives get few KPIs (key performance indicators) reviewed daily; operations get fast, alert-driven views.
- A **KPI tree** splits revenue into parts to find a cause. **Leading** indicators move before **lagging** ones (revenue).
- A **funnel** shows where customers leave, always cut by segment. A **cohort** table (customers grouped by start month) shows who stays.
- Left open: every dashboard assumes the data underneath is correct and easy to query.

**Week 4: Data models and governance.** Looks underneath the dashboard.
- A **star schema** puts events in narrow fact tables joined by keys to wide dimension tables (products, customers, dates).
- Events carry a `schema_version` so old and new records can be read together.
- Trust breaks through bad data (completeness, consistency, range checks) and wrong access (**RBAC**, role-based access control). A data dictionary and consent records keep data documented and lawful.
- The platform (monolithic, headless, custom, or ONDC network) limits what you can measure.
- Left open: with trusted data, apply it to the smallest unit of the store, one product.

### Part B: Fix the store (Weeks 5 to 8)

**Week 5: Product page and search.**
- A **PDP** (product detail page) needs three numbers, not one: views, bounce (leaving after one page) and add-to-cart rate. Their combination puts a page in a performance quadrant; compare with peers to find the cause.
- Engagement is a leading signal of sales. Search shows demand: zero-result and low-conversion queries reveal gaps between shopper words and catalogue words.
- Pareto (a few products carry the store) and four segments decide where effort pays.
- Left open: this judges products one by one; what about where and how they are shown?

**Week 6: Merchandising.**
- **Merchandising** is deciding where and how products are shown. Compare each placement's CTR (clicks / impressions) with its own baseline, because raw clicks reward exposure. A **holdout** (a small group that never sees the placement) proves **incremental lift**, the sales the placement caused.
- The product card on the digital shelf is benchmarked against competitors. Category results are disaggregated and compared with the same period last year (SPLY) so seasons are not mistaken for trends.
- Portfolio: concentrate spend on heroes, prune and expand on a schedule.
- Left open: all of this treats a shopper as a visitor at one place and moment.

**Week 7: Journeys and leakage.**
- Join events into a **journey** across sessions and channels; touchpoints share credit. Read paths and loops with context (confusion or comparison?).
- Some drop-off is natural. **Leakage** is drop-off above its own baseline; a two-sigma alert flags it, then root-cause analysis finds why.
- Segment by behaviour, ideally in real time, rather than by demographics.
- Left open: leaks are found but not fixed.

**Week 8: CRO and tests.**
- **CRO** (conversion rate optimisation) converts more of the visitors you already have, through many small tested changes aimed at friction, trust or relevance.
- Cart abandonment is the biggest leak: measure it by step and segment, and credit recovery only against a holdout ("no holdout, no credit").
- Session recordings and similar tools explain why users leave. Hypotheses are ranked with **ICE** (impact x confidence / effort).
- Left open: the visit is fixed, but the value of the customer after the order is unknown.

### Part C: Value the customer (Weeks 9 and 10)

**Week 9: Lifecycle and CLV.** Starting point: is spending Rs. 3,000 to win a customer with a Rs. 1,200 first order a loss?
- Lifecycle stages show where the relationship is weak. Cohorts separate customer quality from volume.
- **CLV** (customer lifetime value) puts a rupee figure on the relationship and acts as a ceiling on **CAC** (customer acquisition cost). Repeat rate is the early warning that moves before CLV.
- Judge channels by CAC against CLV and payback, not first-order returns.
- Left open: CLV averages customers; limited loyalty budget needs to know which ones.

**Week 10: RFM, retention, profit.**
- **RFM** segments by recency, frequency and monetary value (RFMC adds category or churn risk). Retention and churn need a defined window that fits the category.
- **Propensity** (likely to buy or leave) is not **uplift** (can be changed by an offer); target those who can be saved.
- True profit subtracts cost to serve and acquisition cost, so revenue alone misleads.
- Left open: marketing effort is wasted if the order itself goes wrong.

### Part D: Run and plan the business (Weeks 11 and 12)

**Week 11: Operations.**
- Follow one order: fulfilment stages with time budgets, where one small delay cascades against the **SLA** (service level agreement, the promised delivery time).
- Stock: sell-through (share of stock sold), reorder point (demand x lead time) and safety stock (buffer), with different rules for fast and slow movers. Count the real cost of stock-outs.
- Returns are diagnostic data: code the reasons and fix the biggest cause. Payments use a 0 to 100 fraud risk score to route orders to approve, verify or block.
- Left open: stock decisions need demand estimates for the future.

**Week 12: Forecast, attribution, recommendations.** Weeks 1 to 11 looked back; this looks ahead.
- Forecast demand as a range with the simplest adequate method. **MAPE** (mean absolute percentage error) measures size of error, **bias** a consistent lean, **FVA** (forecast value added) whether a fancy model beats a simple baseline. Confirm a season before planning a peak.
- **Attribution** shares credit for a sale across marketing touches; last-click hides earlier ones, and models are assumptions to test.
- **Recommenders** (collaborative, content-based) must handle cold start (no history). Keep a person in charge of what automation cannot see.
- Left open: how does an organisation keep all this trustworthy for years?

### Part E: Run it as an organisation (Week 13)

**Week 13: Strategy.**
- One customer, one record: identity resolution links app, web and store. One number, one meaning: a **North Star metric** (the single indicator of sustainable health) with governed definitions.
- The **DPDP Act** (India's Digital Personal Data Protection Act) requires consent; personalisation can coexist with privacy.
- Build capability in order across people, process and technology after an honest maturity assessment, and structure teams so analysis gets acted on.

---

## Metric cheat sheet

| Metric | Meaning |
| --- | --- |
| CTR | Clicks / impressions |
| ATC rate | Add-to-cart / PDP views |
| Bounce | Single-page session exit |
| CVR | Orders / sessions (define numerator carefully) |
| AOV | Revenue / orders |
| Churn | Lost subscribers or customers / base |
| CAC | Cost to acquire a customer |
| CLV | Lifetime value of a customer; compare with CAC and payback |
| Sell-through | Share of available stock sold in a window |
| Reorder point | Demand per day x lead time in days |
| MAPE | Mean absolute % forecast error |
| ICE | Impact x confidence / effort |

## When to use what

| Question | Tool |
| --- | --- |
| Which channel should we fund? | CAC against CLV and payback by channel |
| Where do users drop off? | Funnel, then leakage against baseline |
| Which SKU to promote? | PDP quadrant and search gaps |
| Will we stock out? | Forecast, reorder point, safety stock |
| Did the campaign or placement work? | Holdout and incremental lift, not last click |
| Whom should we spend loyalty budget on? | RFM, then uplift, then profit after cost to serve |
