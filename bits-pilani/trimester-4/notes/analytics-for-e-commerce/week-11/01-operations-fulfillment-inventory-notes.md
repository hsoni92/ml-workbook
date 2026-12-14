# Week 11: Operations, Fulfillment, and Inventory

## What you will learn
- How five order stages and SLAs chain delays into broken delivery promises.
- How sell-through and turnover expose slow capital traps hidden in blended averages.
- How stock-outs, dynamic reorder points, and seasonality protect revenue and cash.
- How return analytics and payment fraud scoring protect margin at scale.

## Order stages and SLA metrics
**Simple idea:** Fulfillment is a relay race; one stage over its time budget pushes every later stage past the customer promise.

**Analogy:** A flight departure window missed by baggage loading, the plane leaves without your bag even if trucking was perfect.

| Stage | Typical SLA role |
| --- | --- |
| Placed | Clock starts |
| Confirmed | Payment and inventory check |
| Packed | Warehouse processing |
| Shipped | Carrier handoff |
| Delivered | Customer receipt |

- Stage SLA: guaranteed completion time per leg; summed SLAs set the customer-facing window (for example five days total).
- Key metrics: order-to-ship, ship-to-delivery, on-time delivery percentage.
- Bottleneck time: actual duration minus SLA target at the offending stage, not just total elapsed time.

```mermaid
flowchart LR
  P[Placed] --> C[Confirmed]
  C --> K[Packed]
  K --> S[Shipped]
  S --> D[Delivered]
  K -.->|missed SLA| S
```

Express delay cost in money: overdue shipments times cancellation propensity times CLV turns a packing gap into an executive investment case.

**Gotcha:** Fixing the loudest stage without measuring SLA overrun can leave the true constraint downstream.

## Inventory velocity
**Simple idea:** Blended turnover flatters a business when fast movers subsidise dead stock on the shelf.

**Analogy:** A shop's average "busy-ness" hides one aisle collecting dust for fourteen months.

$$\text{Sell-through} = \frac{\text{units sold}}{\text{units available}} \quad\quad \text{Turnover} = \frac{\text{COGS or sales}}{\text{average inventory}}$$

- High turnover on seasonal decor (for example 18x) beside low turnover on heavy furniture (under 1x) inside a comfortable 5.5x headline.
- Fast versus slow movers drive replenishment priority and markdown timing.
- Carrying cost on idle units is working capital you cannot deploy elsewhere.

**Gotcha:** Category-level splits precede aggregate KPI reviews.

## Stock-outs and replenishment
**Simple idea:** Lost sales happen when demand exceeds available stock; prevention pairs forecast with buffers tuned to supplier lead time.

**Analogy:** Running out of medicine because you reordered on last month's calm week during flu season.

- Measure stock-out rate and estimate lost sales where demand was observable.
- Reorder point covers expected demand during lead time plus safety stock.
- Static reorder points overstock in troughs and stock out in peaks; dynamic points follow seasonal indices and rolling demand.
- Total cost curve: holding cost rises with safety stock; stock-out cost falls; the minimum sum locates practical safety stock.

| Phase | Action |
| --- | --- |
| Audit past stock-outs | Find repeat offenders |
| Seasonal pattern | Multipliers on baseline demand |
| Automate triggers | POS to rolling average to reorder engine |
| Recalibrate | Shift parameters as mix changes |

**Gotcha:** Historical flat averages fail on front-loaded seasonal spikes; timing of demand matters as much as magnitude.

## Returns analytics
**Simple idea:** Return rate is a product and operations signal; reason codes turn refunds into fixable defects.

**Analogy:** A high hospital readmission rate means nothing until you know whether infection or paperwork caused it.

- Track return rate by SKU, channel, and reason (fit, quality, late delivery, buyer remorse).
- Pareto on reasons guides catalog, imagery, sizing charts, and carrier SLAs.
- Reducing returns with data: fix top reason clusters, tighten listing accuracy, route fragile SKUs to better packaging.

**Gotcha:** Aggressive promotions can lift returns when bargain buyers over-order knowing refunds are easy.

## Payments and fraud risk
**Simple idea:** Binary approve-or-decline rules either leak fraud or block good customers; risk scores route traffic to the right lane.

**Analogy:** Airport security with only "everyone through" or "everyone searched"; tiered lanes balance safety and throughput.

| Score band | Lane | Typical action |
| --- | --- | --- |
| Low | Green | Auto approve bulk volume |
| High | Red | Block or escalate |
| Middle | Yellow | OTP or human review |

- Features: account age, velocity, basket size, device consistency, history with merchant.
- Tune weights to cut false positives (blocked genuine holiday shoppers) without reopening fraud loss.
- Fraud patterns adapt; thresholds need periodic review.

## Fulfillment bottleneck identification
**Simple idea:** Measure overrun per partner and per stage before rewriting the entire logistics network.

**Analogy:** Finding which relay runner consistently misses the handoff window, not blaming the whole team for slow total time.

- Compare actual stage duration to SLA target; the largest positive gap is the primary bottleneck.
- Resolving packing may expose shipping or last-mile as the next constraint; iterate rather than one-shot overhaul.
- Partner-level splits catch a single underperforming courier region masked by network averages.

## Fast versus slow movers
**Simple idea:** Replenishment cadence should follow velocity class, not one global reorder calendar.

| Class | Replenishment stance |
| --- | --- |
| Fast movers | Frequent small replenishment, tight monitoring |
| Slow movers | Reduced batch size, markdown triggers, capital recovery |

- Sell-through spikes on cables versus stagnant industrial motors illustrate why blended warehouse health misleads capital allocation.

## Week 11 cheat sheet
| Symptom | First diagnostic |
| --- | --- |
| Late deliveries | Stage SLA overrun map |
| Cash tied in warehouse | Category turnover split |
| Peak-season stock-outs | Seasonal reorder points |
| Margin erosion | Return reason Pareto |
| Chargebacks rising | Fraud score lane mix |
| Pop-up inventory surprise | Fast versus slow SKU policy |


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-T-O-C-K** (Operations, Fulfillment & Inventory)
- **S**afety stock & **Reorder Point (ROP)**: $\text{ROP} = (\text{Daily Demand} \times \text{Lead Time}) + \text{Safety Stock}$ — buffer peak-season delays.
- **T**urnover by category: Split **fast-moving** vs. **slow-moving** SKUs so cash isn't trapped in dead warehouse stock.
- **O**n-Time In-Full (**OTIF**): Measures whether the **promise** made at checkout was actually kept at the doorstep.
- **C**hargebacks & **fraud lanes**: Balance **false declines** (lost good orders) against **fraud losses** using risk-score lanes.
- **K**ill margin leaks with **Return Pareto**: Fix the **top 20% of return reasons** (sizing, damage, misdescription) causing 80% of erosion.

### Catchy Acronyms & Visual Hooks

| Hook | Stands For | Quick Memory Rule |
| :--- | :--- | :--- |
| **O-T-I-F** | **O**n-**T**ime **I**n-**F**ull | *"Right box, right time, right count"* — the gold standard of fulfillment. |
| **R-O-P** | **R**eorder **P**oint | *"Lead-time demand + Safety cushion"* — trigger POs before stock hits zero. |
| **80/20 Returns** | Return Reason Pareto | *"Fix the vital few"* — sizing & damage usually drive most margin loss. |
| **3-Lane Fraud** | **A**pprove, **R**eview, **B**lock | *"Green, Yellow, Red"* — don't block good customers with blunt rules. |
