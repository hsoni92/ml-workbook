# Week 3: Dashboards, KPIs, and Funnels

## What you will learn
- Executive vs operational dashboards: audience, refresh rate, and metric granularity.
- KPI trees decomposing revenue into multiplicative drivers (and when to add repeat rate).
- Leading vs lagging indicators and separate review cadences.
- Building and segmenting conversion funnels; cohort tables and heatmaps for retention.
- Decluttering dashboards so decisions happen in seconds, not meetings lost in grids.

## Executive vs operational dashboards
**Simple idea:** Same company, two jobs -- the CEO needs "are we healthy?" once a week; the dark-store manager needs "which tile is red right now?"

**Analogy:** Annual physical (executive) vs ICU vitals monitor (operational) -- both medical, not interchangeable.

| Dimension | Executive | Operational |
| --- | --- | --- |
| Audience | CEO, investors, leadership | Warehouse, delivery, support leads |
| Metrics | 5-8 top-line KPIs + North Star | Granular per unit (store, rider, station) |
| Refresh | Daily often enough; match meeting cadence | Minutes; streaming pipelines |
| Goal | Strategic clarity in <30-90s | Fix bottleneck before cascade of failures |
| Alerts | Trend context on few numbers | Threshold breach -> Slack/WhatsApp |

- **5-8 metric rule:** working memory handles ~5-9 items; more metrics slow decisions -- sacrifice coverage for clarity.
- North Star (e.g. repeat purchase rate) resists discount-fuelled revenue spikes; place prominently with trends.
- **Trend context formula:** current value + % change vs labelled baseline turns ambiguous Rs. 500,000 into triumph or alarm.
- Operational tile anatomy: unit ID, big current value, green/red background vs target, secondary context (pending orders, active riders).
- Operational dashboards need engineers (streaming), not only analysts; batch nightly jobs are too slow for SLA breaches.
- Operational is not "executive with more columns" -- it is a live control panel.

**Gotcha:** Real-time refresh for a weekly executive review adds cost and noise without changing decisions.

## KPI trees and decomposition
**Simple idea:** When revenue drops, multiply which dial moved -- traffic, conversion, basket size, repeat -- instead of blaming a department at random.

**Analogy:** A revenue equation painted on a whiteboard; circle the branch that moved.

```mermaid
flowchart TD
  Rev[Revenue] --> T[Traffic]
  Rev --> CR[Conversion rate]
  Rev --> AOV[Average order value]
  Rev --> RPR[Repeat purchase rate]
```

- Classic multiplicative model: $\text{Revenue} \approx \text{Traffic} \times \text{CR} \times \text{AOV}$ (extend with repeat purchase rate for compounding health).
- Two businesses with identical traffic, CR, AOV but 20% vs 60% repeat diverge in long-run economics -- three-factor tree can miss this.
- Diagnostic habit: top metric moves -> test each owned branch (marketing traffic, product conversion, pricing AOV, CRM repeat).
- Trade-offs are normal: higher price raises AOV, may lower CR -- not automatic "failure."
- KPI tree is a **diagnostic map**, not a scorecard where every branch must be green.
- Assign owners and single definitions per metric to prevent alignment arguments.

**Gotcha:** Averaging away a 24% conversion collapse because traffic and pricing look fine hides the real fire in checkout.

## Leading vs lagging indicators
**Simple idea:** Lagging confirms the past; leading gives a steering window before revenue or churn materialises.

**Analogy:** Rear-view mirror (churn report) vs windshield (support tickets mentioning "too expensive" three weeks earlier).

| Type | Examples | Use |
| --- | --- | --- |
| Lagging | Revenue, churn %, quarterly retention | Audit outcomes, board reporting |
| Leading | Ticket volume themes, NPS drops, funnel step friction | Weekly ops dashboard + thresholds |

- Churn spiked to 18% (+3 pts) -- damage done. Leading signal: "too expensive" tickets tripled **21 days** before cancellations -- intervention window.
- Leading indicators are often early symptoms of the same cause as lagging outcomes (dissatisfaction -> tickets then churn).
- Model: lagging outcome $\approx f(\text{leading signals}, \text{time lag})$ -- treat reliable leading metrics as proxies.
- **Organisational discipline:** separate weekly leading dashboard with alert playbooks; otherwise leading metrics become ignored wallpaper.

**Gotcha:** Monthly lagging-only reviews guarantee post-mortems, not prevention.

## Conversion funnels
**Simple idea:** Overall conversion hides where the bucket leaks; map sequential steps and compute step-to-step rates.

**Analogy:** Water narrowing through a funnel with a hole at one ring -- fix the hole, not the spout if the spout is fine.

- Example counts: 50,000 app opens -> 22,000 product views -> 6,000 add-to-cart -> 3,800 checkout -> 3,100 orders (6.2% end-to-end sounds mediocre; leaks are elsewhere).
- **Step conversion:** $\frac{\text{users at step } n+1}{\text{users at step } n} \times 100$.
  - Opens to views: 44%; views to cart: 27% (**bottleneck**); cart to checkout: 63%; checkout to order: 82%.
- Fixing checkout when cart-to-view is 27% wastes engineering; highest impact is view-to-cart friction.
- **Blended funnel lie:** pharmacy 72% overall can be 88% desktop and 45% mobile -- aggregate hides mobile failure.
- Segment by device, channel, new vs returning, campaign -- make splitting a habit.
- Advanced: multi-entry paths (search, PDP, recommendations) merging into shared checkout steps.

**Gotcha:** One healthy high-volume segment can average away a broken mobile journey.

## Cohort tables and heatmaps
**Simple idea:** Blended 24% month-2 retention can hide January 18% vs March 35% -- cohorts align customers by shared start event.

**Analogy:** School classes by admission year -- compare how each class performs in "year 2," not mixed alumni averages.

| Structure | Meaning |
| --- | --- |
| Rows | Cohort (signup month, or acquisition channel) |
| Columns | Months since acquisition (0, 1, 2, ...) not calendar months |
| Cell value | Retention % = active in month m / original cohort size $\times 100$ |

- January cohort 100 customers: month 2 retention = 18 active / 100 = 18%. Denominator fixed at cohort birth size.
- Read **horizontal** along a row: decay curve for one cohort. Read **vertical** down a column: compare cohorts at same lifecycle age (Jan 18%, Feb 20%, Mar 24% -> onboarding improving).
- Channel cohorts: referrals 35% month-2 vs paid social 12% -> budget toward high-LTV acquisition.
- Heatmap: colour encode retention -- instant pattern vs scanning numbers; darker = better retention.
- Baseline: left-to-right fade is normal attrition; darker/lighter **anomalies** vs neighbours flag program changes (e.g. loyalty launch lifting April-June rows).

**Gotcha:** Calendar-month columns break comparability -- always use months-since-signup for fair lifecycle comparison.

## Dashboard design and clutter
**Simple idea:** Remove ink that does not answer the executive's 90-second question.

**Analogy:** Stripping a fogged windshield -- same road, suddenly you can drive.

- Ruthless cuts: 3D effects, rainbow legends, spurious decimals, duplicate charts, 47 metrics across 12 tabs.
- **Z-pattern / visual hierarchy:** North Star and status first; supporting detail only on drill-down.
- Operational contrast: many tiles OK when each drives immediate action; executive view stays sparse.
- Pair with Week 2 storytelling: few metrics, each with trend label and recommended action path.

**Gotcha:** Pretty dashboards that store data instead of protecting attention become wallpaper.

## Quick recall
**Q:** Executive vs operational refresh? **A:** Executive daily (or meeting cadence); operational minutes/streaming.
**Q:** How many executive KPIs? **A:** Roughly 5-8 key metrics plus North Star.
**Q:** Three-factor revenue tree? **A:** Traffic $\times$ conversion $\times$ AOV (optionally $\times$ repeat).
**Q:** Leading vs lagging example? **A:** Ticket themes lead; churn % lags.
**Q:** Step funnel conversion formula? **A:** Users at $n+1$ / users at $n$ $\times 100$.
**Q:** Cohort retention denominator? **A:** Original cohort size at acquisition.
**Q:** Why segment funnels? **A:** Blended rates hide device/channel failures.
**Q:** Heatmap read? **A:** Rows = cohorts, columns = months since start; colour = retention.

## One-line summary
Build dashboards for the decision cadence of the viewer, decompose revenue with KPI trees, steer on leading signals, diagnose funnels step-by-step and retention by cohort colour -- not by one blended average.


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **T-R-E-E** (KPI Decomposition)
- **T**op-line — start with the North Star (e.g., Revenue)
- **R**atio / Driver split — break into `Traffic × Conversion × AOV`
- **E**xpose levers — isolate which branch actually moved
- **E**xecute — assign each branch to an owner

### Vertical Acrostic: **F-U-N-N-E-L** (Diagnosing Drop-Offs)
- **F**ilter by segment — never trust a blended conversion rate
- **U**npack step-by-step — view → cart → checkout → purchase
- **N**ame the biggest leak — fix the widest drop first
- **N**avigate device/channel — mobile vs desktop often tells the story
- **E**valuate leading signals — add-to-cart rate moves before revenue
- **L**oop back — re-measure after shipping the fix

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Dashboard Types** | **Exec = Weekly, Ops = Daily** | **Executive** = strategic trends & health; **Operational** = real-time alerts & queues. |
| **Leading vs Lagging** | **Steering vs Scoreboard** | **Leading** (CTR, ATC) steers the car; **Lagging** (Revenue, Churn) reads the final score. |
| **Cohort Heatmap** | **Row = When, Col = Age** | **Rows** = signup month; **Columns** = months since start; **Color** = retention %. |
