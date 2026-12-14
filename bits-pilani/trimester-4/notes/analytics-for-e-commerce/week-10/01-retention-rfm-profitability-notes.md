# Week 10: Retention, RFM, and Customer Profitability

## What you will learn
- How RFM scores segment customers without a heavy model.
- How to compute retention that subtracts new customers before you divide.
- How to define churn with a category-specific inactivity window.
- How early-warning signals, propensity, and uplift differ in where retention budget belongs.
- Why cost-to-serve separates revenue heroes from profit heroes.

## RFM segmentation
**Simple idea:** Three behavioural numbers from the ledger (recency, frequency, monetary) rank who matters most right now.

**Analogy:** A library card stamped with last visit, visit count, and total fines paid, enough to spot avid readers versus ghosts.

| Dimension | Measures | Marketing signal |
| --- | --- | --- |
| Recency | Time since last order | Short-term responsiveness |
| Frequency | Orders in a fixed window | Habit depth |
| Monetary | Spend in a fixed window | Revenue weight |

- Score each dimension 1–5 (often by quintiles), combine into an RFM cell (for example Champions, At Risk, Lost).
- RFMC adds a fourth tag (category, churn risk) to separate year-round buyers from sale-only shoppers.
- Champions: loyalty perks without unnecessary discounts. At Risk: timed, meaningful offers. Lost: exclude from expensive blasts.

```mermaid
flowchart TB
  T[Transaction logs] --> R[Recency rank]
  T --> F[Frequency rank]
  T --> M[Monetary rank]
  R --> S[RFM segment]
  F --> S
  M --> S
  S --> A[Targeted campaigns]
```

**Gotcha:** RFM is a monthly snapshot of past behaviour; it diagnoses, it does not explain causation or guarantee future action.

## Measuring retention
**Simple idea:** Net active user growth can hide catastrophic loss of the original base; retention isolates who stayed.

**Analogy:** A bucket that looks fuller because you pour faster while the bottom rots out.

$$\text{Retention rate} = \frac{\text{active at end} - \text{new acquisitions}}{\text{active at start}} \times 100\%$$

Example: 1,000 users in January, 1,100 active in February with 300 new signups implies $800/1{,}000 = 80\%$ retention and 200 churned, not healthy 10% growth.

| Method | Use when |
| --- | --- |
| Cohort retention | Same signup group ageing together |
| Rolling retention | Continuous monitoring; watch for staleness |

The meal-kit case: rolling 90-day retention sat near 55% while newer cohorts had fallen toward 45%; loyal legacy users propped up the average.

**Gotcha:** Always decompose ending active count into retained originals versus new arrivals before celebrating growth.

## Defining and measuring churn
**Simple idea:** Churn is deliberate inactivity past a threshold you choose to match how often people should naturally buy.

**Analogy:** Calling a mattress buyer "lost" after 90 days because a grocery app uses 90 days; almost everyone looks churned.

- Churn rate and retention rate sum to 100% for a fixed cohort and window.
- Set thresholds from category purchase-cycle logic or empirical gap distributions (for example high percentiles of inter-purchase time).
- Wrong window creates false alarms (seasonal B2B rentals flagged at 30 days) or false calm.

## Early warning and modelling for retention
**Simple idea:** Customers leave gradually; detect shrinking engagement weeks before the formal churn date.

**Analogy:** Smoke before fire; outreach at week three works; outreach at week ten after psychological exit does not.

| Signal type | Examples |
| --- | --- |
| Behavioural decay | Login drop, order gaps widening |
| Friction | Unresolved support tickets stacking |
| Composite risk | Weighted score updating continuously |

- Rule-based flags: transparent thresholds (for example two warning signs).
- Weighted risk score: ranks everyone for finite retention spend.

**Propensity versus uplift**

| Model | Question | Budget fit |
| --- | --- | --- |
| Propensity | Who is likely to churn? | Broad monitoring |
| Uplift | Who changes outcome if we intervene? | Incentive and save offers |

High churn-risk customers already committed to a competitor waste discounts; persuadable middle tiers return higher ROI.

**Gotcha:** Retention budget should target uplift, not the highest propensity score alone.

## Cost-to-serve and margin reality
**Simple idea:** Revenue leaderboard rank differs from profit rank once support, returns, and expedited shipping enter the ledger.

**Analogy:** A restaurant's biggest table that sends half the dishes back and demands free delivery.

- Cost-to-serve components: support tickets, returns logistics, shipping subsidies, handling complexity, payment fees where relevant.
- Net profit per account can collapse while gross revenue looks dominant.
- Strategic retention and account management should prioritise profitable relationships, not revenue alone.

**Balancing cost and margin:** High-touch service for high-margin, low-friction segments; automate or constrain service intensity for chronically costly accounts unless strategic.

## Benchmarking retention
**Simple idea:** A retention percentage means little until you know the natural purchase cadence and peer context for your model.

**Analogy:** Comparing fish monthly survival stats to mammal monthly survival stats.

- Subscription or high-frequency categories tolerate weekly or monthly retention views; low-frequency categories need longer observation windows aligned to repurchase cycles.
- Cohort curves compared quarter over quarter expose whether product changes lifted same-age retention or merely mixed cohorts.
- Pair retention with engagement proxies (session depth, feature use) when purchases are too sparse to update monthly.

## Balancing cost and margin (retention spend)
**Simple idea:** Retention incentives should respect margin after service cost, not gross revenue alone.

- High-touch save teams belong on high uplift, high margin accounts; automate low-value recoveries.
- Blanket renewal discounts frustrate champions and waste margin on customers who would renew anyway (electronics retailer module contrast).

```mermaid
flowchart TB
  R[Revenue rank] --> CTS[Cost-to-serve]
  CTS --> P[Profit rank]
  P --> B[Retention budget]
  U[Uplift score] --> B
```

## Week 10 cheat sheet
| Pitfall | Fix |
| --- | --- |
| Blanket discounts | RFM-targeted offers |
| Growth masking churn | Subtract new users in retention |
| 95% churn on mattresses | Category-specific inactivity window |
| Wasted save offers | Uplift, not propensity alone |
| Chasing top revenue accounts | Cost-to-serve before retention spend |
| Stale risk flags | Weighted scores with recency decay |


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **R-E-T-A-I-N** (Retention, RFM & Profitability)
- **R**ecency, **F**requency, **M**onetary (**RFM**): Score **1–5** on each; **Recency** is the strongest predictor of next purchase.
- **E**xclude new users in retention: Subtract new signups so **growth doesn't mask churn**.
- **T**une inactivity windows by **category**: Coffee = 30 days, Mattresses = years (avoid false 95% churn).
- **A**im for **uplift**, not just propensity: Don't waste save offers on **Sure Things** or **Lost Causes** — target **Persuadables**.
- **I**nclude **cost-to-serve**: High-revenue accounts with heavy returns/support can be **net-unprofitable**.
- **N**ormalize with **recency decay**: Weight recent behavior higher so risk flags don't go stale.

### Catchy Acronyms & Visual Hooks

| Hook | Stands For | Quick Memory Rule |
| :--- | :--- | :--- |
| **R-F-M** | **R**ecency, **F**requency, **M**onetary | *"Recently Bought, Often Bought, Big Spender"* — Recency rules. |
| **Uplift 2×2** | **P**ersuadables, **S**ure Things, **L**ost Causes, **S**leeping Dogs | *"Only pay to persuade the Persuadables"* — skip the rest. |
| **Net Margin** | Revenue − COGS − **Cost-to-Serve** | *"Top-line vanity, bottom-line sanity"* — subtract returns & support. |
| **Window Rule** | Category Purchase Cycle | *"Match the clock to the product"* — never use one churn window for all SKUs. |
