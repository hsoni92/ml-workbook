# Week 9: Customer Lifecycle and Lifetime Value

## What you will learn
- How the five lifecycle stages frame every customer relationship over months and years.
- When to use a lifecycle view versus a funnel view, and how to nest funnels inside weak stages.
- How acquisition cohorts expose quality decay that aggregate revenue hides.
- How historic and predictive CLV, repeat purchase rate, and CAC jointly govern spend decisions.

## Lifecycle versus funnel
**Simple idea:** A funnel measures steps inside one journey; the lifecycle tells you which stage of the relationship needs that zoom lens.

**Analogy:** A hospital chart says which ward is overloaded; a funnel is the flow chart inside that ward.

| Lens | Time horizon | Answers |
| --- | --- | --- |
| Lifecycle | Months to years | Which relationship stage is unhealthy |
| Funnel | Hours to days | Which operational step leaks users |

Five stages: acquisition, activation, retention, referral, revenue, then the cycle repeats.

- Stage health: users progressing to next stage divided by users in current stage, times 100%.
- Funnel step conversion: users at step B divided by users at step A, times 100%.
- Fixing one stage in isolation fails when upstream acquisition fills a leaky bucket; Company B in the module matched Company A on acquisition but quadrupled paying customers by improving activation and retention only.

```mermaid
flowchart LR
  A[Acquisition] --> B[Activation]
  B --> C[Retention]
  C --> D[Referral]
  D --> E[Revenue]
  E --> A
  C -.->|weak stage| F[Nested funnel]
```

**Six-step repair loop:** mark underperforming lifecycle stage; deploy a dedicated funnel inside it; read step conversion and timing; fix the bottleneck; re-measure stage health.

**Gotcha:** A flawless checkout completion rate does not guarantee six-month retention; transaction metrics and relationship metrics answer different questions.

## Cohort analysis
**Simple idea:** Group customers by when they started, then watch each group age side by side so new arrivals cannot mask declining quality.

**Analogy:** Checking class exam averages while secretly adding easier intakes each year; cohort tables reveal whether each new batch is actually weaker.

- Acquisition cohort: everyone who first purchased or registered in the same calendar window.
- Read across a row: how one cohort behaves as it ages.
- Read down a column: whether newer cohorts start weaker than older ones at the same life age.

The skincare example: total revenue rose six months straight while each new monthly group's first-90-day spend fell about 8% versus the prior group. Volume growth disguised intent decay.

- Fit early retention decay (for example an exponential parameter $\lambda$) to forecast full-year behaviour before twelve months elapse.

**Evaluating changes fairly**

| Step | Action |
| --- | --- |
| 1 | Fix change date; split strict age-aligned cohorts |
| 2 | Plot retention by weeks since signup, not calendar month |
| 3 | Flag concurrent external shocks (competitor closures, campaigns) |
| 4 | Use difference-in-differences when confounders exist |

**Gotcha:** Top-line retention or revenue after a product change blends legacy subscribers with new signups; only same-age cohorts support causal claims.

## Customer lifetime value
**Simple idea:** One purchase can look unprofitable while the whole relationship is a strong investment; CLV models cumulative worth.

**Analogy:** Judging a gym member after one visit instead of over a three-year membership.

Historic CLV summarises past cash flows per customer or cohort. A simple structural view multiplies:

- Average order value (magnitude)
- Purchase frequency or rate
- Relationship duration (gross or net of churn)

Predictive CLV forecasts remaining value for active customers using purchase timing and churn probability (for example BG/NBD-style models).

- CLV/CAC ratio: spend is rational when lifetime value meaningfully exceeds acquisition cost; the course cites benchmarks such as a 1:3 minimum for sustainable channels.
- Apply CLV to operations: support priority tiers, retention budget caps, and guardrails when CLV is treated as certainty rather than an estimate.

**Gotcha:** Record acquisition with positive revenue can still destroy cash if CAC exceeds CLV on every signup.

## Repeat behaviour and channels
**Simple idea:** Repeat purchase rate (RPR) moves weeks before a full CLV update; use it as an early engagement dial.

**Analogy:** Checking pulse before waiting for a full blood panel.

| Metric | What it catches |
| --- | --- |
| RPR (tight window, e.g. 90 days) | Recent repeat intent |
| Purchase frequency | Depth among repeaters |
| Purchase interval | Habits widening or tightening |
| All-time RPR | Diluted by ancient history |

Drivers of repeat behaviour often exceed price: convenience (reservations), personalisation (battery health insights), and habit-friendly product design.

**Marketing channel performance**

- $\text{CAC} = \frac{\text{total channel spend}}{\text{new customers acquired}}$
- Cheap CAC with low CLV loses to higher CAC with strong repeat and margin.
- Connect ad spend through a full pipeline: spend $\rightarrow$ clicks $\rightarrow$ customers $\rightarrow$ week-one revenue $\rightarrow$ repeat $\rightarrow$ CLV. Judging only week-one ROAS celebrates bargain hunters who churn by month six.

**Gotcha:** Scale core budget after retention patterns clarify; use early returns for creative tests, not permanent allocation.

## Activation and referral (lifecycle detail)
**Simple idea:** Acquisition fills the top; activation proves the first meaningful value moment actually landed.

**Analogy:** Selling gym memberships versus counting members who attend a first coached session within 24 hours.

- Meditation app narrative: social ad acquisition, first guided session within a day (activation), three weekly returns (retention), friend share (referral).
- Referral and revenue stages close the loop: referred users often carry lower CAC and higher trust, but only if activation quality matches the referrer promise.
- Optimising download count while activation stalls reproduces the leaky bucket at the very first downstream stage.

## Historic CLV worked example (logic)
**Simple idea:** Multiply typical ticket, how often they buy, and how long they stay; compare that stack to what you paid to acquire them.

- Enterprise fleet charging: modest first-month fees compound when vehicles charge twice daily for years; high upfront sales cost can still clear a strong CLV/CAC.
- First transaction of Rs 1,200 against Rs 3,000 acquisition looks like a loss until cumulative relationship cash flows are modelled (course illustration: positive return multiples on acquisition spend once lifetime totals included).

## Week 9 cheat sheet
| Question | Reach for |
| --- | --- |
| Where is the relationship weak? | Lifecycle stage health |
| Why do users leave this stage? | Nested funnel |
| Is growth quality or volume? | Acquisition cohorts |
| Can we afford this customer? | CLV versus CAC |
| Is loyalty slipping now? | Short-window RPR |
| Which channel truly profits? | Full spend-to-CLV pipeline |
| Did a policy change work? | Age-aligned cohorts plus DiD |


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C-O-H-O-R-T** (Lifecycle & CLV)
- **C**ohort analysis: Group by **acquisition date/channel** and align by **age** (Month 0, 1, 2) to expose hidden churn.
- **O**wn the full **Lifecycle**: **Acquisition → Activation → Retention → Revenue → Referral** (loops, not a one-way funnel).
- **H**istoric vs. Predictive **CLV**: Historic sums past gross margin; predictive projects future margin discounted by retention/churn.
- **O**utpace **CAC**: Healthy unit economics require **CLV : CAC ≥ 3:1** (and fast payback).
- **R**epeat Purchase Rate (**RPR**): Short-window RPR catches loyalty slippage **months** before annual churn shows up.
- **T**est policy changes with **DiD**: Pair **age-aligned cohorts** with **Difference-in-Differences** to isolate true impact.

### Catchy Acronyms & Visual Hooks

| Hook | Stands For | Quick Memory Rule |
| :--- | :--- | :--- |
| **AARRR** | **A**cquisition, **A**ctivation, **R**etention, **R**evenue, **R**eferral | *"Pirate Metrics"* — lifecycle is a loop, not a leaky pipe. |
| **3:1 Rule** | **CLV ≥ 3 × CAC** | *"Three to thrive"* — below 3:1, growth burns cash. |
| **Age-Align** | Cohort Age ($t_0, t_1, t_2$) | *"Compare apples by age, not calendar"* — avoids seasonality distortion. |
| **RPR** | **R**epeat **P**urchase **R**ate | *"Early warning radar"* — drops before headline revenue notices. |
