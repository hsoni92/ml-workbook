# Week 9: Retail Analytics and Resource Allocation

## What you will learn
- Build **association rules** with support, confidence, and **lift** (test against chance).
- Turn lift into **store layout** with Solver when space is bounded.
- Segment customers with **RFM** and judge direct mail by **ROI**, not reach.
- Allocate **sales effort** and **shelf space** where **marginal** return is highest.

## Module arc
**Simple idea:** Counts lie without chance baselines; customers differ; effort and space have diminishing returns — put the next dollar or foot where marginal profit is still worth it.

**Analogy:** Splitting pizza slices equally among four friends when one is still hungry and one is full — fairness wastes food; marginal appetite decides.

```mermaid
flowchart TB
  MB[Market basket and lift] --> L[Layout optimisation]
  RFM[RFM segmentation] --> DM[Direct mail ROI]
  ER[Effort-response curves] --> SA[Sales effort Solver]
  ER --> SS[Shelf space Gompertz]
  SA --> C[Continuous model-measure-update]
  SS --> C
```

Three recurring ideas: **test against chance**, **judge by return**, **equalise the margin**.

---

## Market basket analysis and lift

**Simple idea:** Rules “A implies B” describe co-purchase; **lift** divides observed joint buys by independence expectation.

**Analogy:** Pasta and olive oil both sell well — lift asks whether they appear in the **same basket** more than random pairing predicts.

From **1,000** receipts: meat **300**, vegetables **400**, both **200**:

| Metric | Formula | Result |
| --- | --- | --- |
| Support | both / all | $200/1000 = 20\%$ |
| Confidence (meat → veg) | both / meat | $200/300 \approx 66.7\%$ |
| Expected if independent | $N \times P(A) \times P(B)$ | $1000 \times 0.3 \times 0.4 = 120$ |
| Lift | observed / expected | $200/120 \approx 1.67$ |

**Filter funnel (illustrative):** Lift **> 1.5**, support **> 2%** → **47** raw rules → **15** actionable.

| Lift zone | Layout inference |
| --- | --- |
| $> 1$ | Co-locate or shared traffic path |
| $\approx 1$ | Place for space efficiency |
| $< 1$ | Separate substitutable items |

**Pipeline:** Ingest logs → frequent sets → candidate rules → score → A/B test → monitor decay.

**Excel pattern (5,000 transactions):** Table `sales` → INDIRECT counts → pair support matrix → confidence = pair support / marginal support → lift = confidence / other marginal; diagonal = 1. Bread–butter lift **1.98**; chocolate–milk **1.72**; three-way **1.77**.

**Gotcha:** High confidence when B is universally popular; high lift ≠ causation (meal planning drives both); high lift ≠ high margin (bread–milk **1.17** vs meat–veg **1.67**).

---

## Store layout with Solver

**Simple idea:** Rank pairs by lift, but aisles are finite — **Evolutionary** Solver maximises total adjacent lift on an $2 \times 4$ shelf grid.

**Analogy:** Seating wedding guests — you cannot honour every “must sit together” pair; optimise total happiness under one table plan.

**Bread–butter worked lift:** $P_{\text{joint}} = 180/1000$; independent $0.4 \times 0.3 \times 1000 = 120$ → lift **1.5**.

**Demonstration sketch:** Eight items numbered 1–8; INDEX sums lift to neighbours; initial total **25.62**; constraints **All Different**; maximise objective cell → layout places chocolate beside milk, bread opposite butter.

**Gotcha:** Manual placement of every high-lift pair — combinatorial explosion.

---

## RFM analysis

**Simple idea:** Rank each customer on **recency** (days since order), **frequency** (order count), **monetary** (spend); quintile scores **1–5** form a code.

**Analogy:** VIP lounge passes — you have budget for **500** of **10,000** members; codes decide who gets the catalogue vs win-back postcard.

| Customer (example) | Code | Budget share |
| --- | --- | --- |
| Champion A | 555 | **50%** |
| Loyal C (30d, 8 orders, $2,500) | 444 | **30%** |
| Drifting B (120d, 3 orders, $800) | 222 | **20%** |

**555** = recent, frequent, high spend; **111** = dormant, low value.

**Boundary cliff:** $10,000 spender vs **$810** both score monetary **5** under bins.

**Exact RFM:** Keep raw days, counts, dollars; cluster (e.g. k-means) without artificial quintile cliffs.

**Gotcha:** Monetary-only scoring — high spend **18 months** ago is churn risk.

---

## Direct mail optimisation

**Simple idea:** Mail tiers that repay postage; **ROI** beats raw response rate.

**Analogy:** 100k mailers at \$0.50 = \$50k with **2%** response vs 20k targeted at **8%** — smaller list, better economics.

| Metric | Formula |
| --- | --- |
| Response rate | responses / mailers $\times 100$ |
| Conversion rate | purchases / responses $\times 100$ |
| ROI | (revenue − cost) / cost $\times 100$ |

**Worked loss:** 10,000 mailers, 200 responses (**2%**), 50 purchases (**25%** conversion); cost **\$3,000**, revenue **\$2,500** → net **−\$500**, ROI **−16.7%**.

**Tier pyramid:** Top — seasonal catalogues; middle — targeted discounts; bottom — win-back or exclude.

**Campaign contrast:** A — 100k, 5% response, negative ROI; B — 30k high-RFM, **800%** ROI.

**Gotcha:** Maximising pieces mailed or response rate while losing money.

---

## Sales effort and response curves

**Simple idea:** Effort → response → sales/profit; marginal gain per unit falls along the curve.

**Analogy:** First sales calls hit hot leads; call #40 reaches skeptics — same hour, thinner pickings.

**Units of effort by channel:** Calls, ad dollars, shelf metres, contacts.

**Moved calls example:** Product A **+50** units/call, B **+10**; shift **100** calls B→A → **+5,000** − **1,000** = **+4,000** net units.

**Diminishing returns sketch (effort 10→50):** Sales 500→890; marginal per 10-unit step: **50**, **18**, **11.6**, then ~**4** near top — beyond ~30 units, shift effort elsewhere.

**Gotcha:** Equal split of 1,000 interactions because it feels fair.

---

## Response models: power and ADBUDG

**Simple idea:** Fit curves to history; forecast; overlay cost to find profit-maximising effort.

**Power curve:** $y = a x^b$ with $0 < b < 1$ → diminishing returns. Fitted example: $a = 222.53$, $b = 0.3632$. Doubling effort 10→20 moves sales 500→680, not 1,000.

**ADBUDG:** $y = A + (B-A)\frac{x^C}{D+x^C}$ — base **A**, ceiling **B**, steepness **C**, inflection **D**; models slow start (awareness) and saturation.

| Model | When |
| --- | --- |
| Power | Simple diminishing returns, two parameters |
| ADBUDG | S-curve, threshold, or hard ceiling |

**Profit rule:** Expand effort while marginal revenue **>** marginal cost; stop at equality.

**Gotcha:** Assuming linear doubling of sales when doubling calls.

---

## Optimising sales effort (Solver)

**Simple idea:** Net profit = $\sum (\text{quantity} \times \text{unit margin}) - (\text{total calls} \times \text{cost per call})$; equalise **marginal profit** of the last call across products.

**Analogy:** Four crops, one water tank — pour where the next litre grows the most bushels until marginal yield evens out.

**Equal 250 calls each (illustrative four-product baseline):** total profit about **\$4,600**; naive equal split later **\$4,975**.

**Solver (GRG Nonlinear):** 1,000 call cap; optimised **150 / 300 / 350 / 200** → profit **\$6,800** (same capacity).

**Marginal profit example:** +100 calls add **\$3,000** → **\$30**/call (compare to **\$200** cost/call in video — spend only while marginal profit exceeds cost).

**Gotcha:** Maximising unit sales volume, ignoring margin and call cost.

---

## Supermarket shelf space

**Simple idea:** Profit vs space is S-shaped; **Gompertz** $y = a \exp(-c \exp(-b x))$ — early flat, growth, mature flat.

**Analogy:** First extra feet of granola facing put product in view; feet 9–10 add almost no scans — opportunity cost steals from another category.

**Equal 5 ft × 3 products:** profits **\$3,400 + \$3,500 + \$2,500 = \$9,400** (unequal returns).

**Incremental gains (product A illustration):** 2→4 ft **+\$2,500**; 4→6 **+\$1,500**; 6→8 **+\$900**; 8→10 **+\$500**.

**Stopping rule:** Expand while marginal gain **>** marginal cost (e.g. **\$800** gain vs **\$400** foot cost ✓; **\$200** gain vs **\$400** ✗).

**Marginal reallocation on 15 ft:** Move feet from water (**\$200** marginal) to energy drink (**\$500**) and juice (**\$450**) → **6 / 6 / 3** ft → **\$9,650** vs **\$9,400** equal and **\$9,500** proportional.

```mermaid
flowchart LR
  E[Equal space] --> P[Proportional to sales]
  P --> M[Marginal balancing]
  M --> R[Highest category profit]
```

**Beyond shelf:** Recommendation slots, B2B call time, ad spend across channels — same marginal logic.

**Gotcha:** Proportional allocation ignoring diminishing incremental feet.

---

## Quick recall
**Q:** Meat–veg lift from Q1 numbers? **A:** **1.67**; filter lift **> 1.5**, support **> 2%**.
**Q:** RFM 555 vs 111? **A:** Champion vs dormant; allocate spend by tier.
**Q:** ROI with \$2,500 revenue, \$3,000 cost? **A:** **−16.7%**.
**Q:** Shift 100 calls A50 vs B10? **A:** **+4,000** net units.
**Q:** Solver call split and profit jump? **A:** 150/300/350/200; **\$4,975 → \$6,800**.
**Q:** Shelf stop rule? **A:** Marginal response = marginal cost; **6-6-3** ft → **\$9,650**.

## One-line summary
Week 9 pairs basket lift and RFM targeting with response curves and marginal optimisation so sales calls and shelf feet flow to the highest incremental profit until returns balance across products and categories.


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-O-L-V-E-R** (Resource Allocation)
- **S**upport, Confidence, **L**ift — Market Basket rules (**L**ift > 1 means true affinity, not coincidence)
- **O**ptimise **S**helf & **L**ayout — Put high-margin / impulse items at eye level; high-affinity pairs adjacent
- **L**everage **R-F-M** — **R**ecency, **F**requency, **M**onetary value to target direct mail
- **V**alidate **R**esponse **C**urves — **P**ower model (diminishing returns) vs **ADBUDG** (S-shaped threshold + saturation)
- **E**qualise **M**arginal **R**eturns — Allocate budget/space until the last rupee/cm gives equal return everywhere
- **R**espect **C**onstraints — Budget caps, minimum facings, and capacity limits in Excel Solver

### Catchy Acronyms & Visual Hooks

| Concept | Mnemonic / Hook | Quick Meaning |
|---|---|---|
| **Market Basket** | **S-C-L** (*"See Combo Lift"*) | **S**upport (how often), **C**onfidence ($P(B\|A)$), **L**ift (>1 = real boost) |
| **Customer Scoring** | **R-F-M** (*"Recent, Frequent, Money"*) | **R**ecency (best predictor), **F**requency, **M**onetary |
| **Response Curves** | **P**ower = **P**arabola-like, **ADBUDG** = **S**-curve | Power has immediate diminishing returns; ADBUDG needs a threshold |
| **Solver Trio** | **O-V-C** (*"Objective, Variables, Constraints"*) | What to max/min, what cells change, what limits apply |
