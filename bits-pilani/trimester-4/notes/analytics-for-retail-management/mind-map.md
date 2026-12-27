# Analytics for Retail Management: Revision Mind Map

> Weeks 1–13 on one page. Weeks 1–7 explain how a retailer works; weeks 8–13 supply the numbers to check and improve it. Read the blocks in order as a single story — detail lives in the weekly notes.

## The big picture

```mermaid
flowchart TD
    subgraph M["Management half (Weeks 1–7)"]
        W1["W1 Introduction<br/>ownership, format, channel, buyer"] -->|how to choose a position| W2["W2 Strategy<br/>PESTLE, SWOT, DuPont, location, loyalty"]
        W2 -->|turn strategy into goods| W3["W3 Merchandise<br/>buying cycle, OTB, GMROI, ROP, EOQ"]
        W3 -->|who runs the store| W4["W4 People<br/>org design, structures, HR cycle"]
        W4 -->|what they manage inside| W5["W5 Store ops<br/>space, ABC, shrink, categories, returns"]
        W5 -->|how it speaks to shoppers| W6["W6 Communication<br/>image gap, atmosphere, 4 promo tools"]
        W6 -->|do all pieces fit| W7["W7 Control<br/>plan-measure-audit loop"]
    end
    subgraph A["Analytics half (Weeks 8–13)"]
        W8["W8 Data and Excel<br/>D-D-P-P, ETL, quality, charts"] -->|prescribe where effort goes| W9["W9 Allocation<br/>baskets, RFM, response curves"]
        W9 -->|needs a demand estimate| W10["W10 Forecasting<br/>patterns, methods, errors"]
        W10 -->|tie demand to price| W11["W11 Pricing<br/>elasticity, Solver, bundles, markdowns"]
        W11 -->|from product to buyer value| W12["W12 Customers<br/>conjoint, K-means, CLV, churn"]
        W12 -->|add up for the whole firm| W13["W13 Valuation<br/>cash flow, PV/NPV, spend split"]
    end
    W7 -->|measure step needs real data| W8
```

| Week | Topic | Core sentence |
| --- | --- | --- |
| 1 | Introduction to retailing | Ownership, format, channel and the 6-dimension store mix shape the business; buyer models explain the choice |
| 2 | Retailing strategy | Diagnose externally and internally, test the money with DuPont, pick a site with effective traffic, and build loyalty |
| 3 | Merchandise and inventory | Plan the assortment, buy in a disciplined cycle, budget with OTB, control stock with GMROI/ROP/EOQ |
| 4 | Human resources | Design tasks and jobs first, pick a structure that fits scale, then run the HR cycle to cope with turnover |
| 5 | Store management | Protect the store: space, ABC stock control, layered loss prevention, categories, vendors and returns |
| 6 | Communicating with the customer | Close the gap between intended positioning and actual image using atmosphere and four promotion tools |
| 7 | Integrating and controlling | Run one continuous loop: plan, allocate, measure, adapt, audit, improve |
| 8 | Introduction to retail analytics | Start with the business question, validate transaction data through ETL, and match the Excel visual to the question |
| 9 | Resource allocation | Put limited effort and space where lift, RFM value and marginal returns are highest |
| 10 | Forecasting sales | Read the demand pattern, choose the right method, and check both error size and bias |
| 11 | Retail pricing analytics | Price for profit (not revenue) using demand curves and Solver, then capture more value with bundles and markdowns |
| 12 | Customer base and value | Profile and segment customers, measure trade-offs, and value each customer with discounted, retention-adjusted CLV |
| 13 | Retail valuation | A retailer is worth the present value of its future customer cash flows; balance acquisition and retention at the margin |

---

## Week 1: Introduction to retailing

*Question: what is retailing and who is the buyer?*

- **Retailing** sells goods/services to the final consumer by:
  - Breaking bulk
  - Assembling assortments
  - Holding stock and providing service
- **S-I-T traits:**
  - **S**mall average transactions
  - **I**mpulse purchases
  - **T**raffic generation (constant need to attract visitors)
- **Ownership:**
  - Independent — flexible, low scale
  - Chain/corporate — scale, standardised
  - Franchise — proven brand, fees/rules
- **Store strategy mix (L-O-G-P-A-P)** — all six must reinforce one positioning:
  1. Location
  2. Operating procedures
  3. Goods/services
  4. Pricing
  5. Atmosphere/service
  6. Promotion
- **Channels:**
  - Store-based
  - Non-store
  - Electronic (web/app)
  - Omnichannel / unified commerce
- **Buyer & motivation:**
  - Progression: need → want → demand
  - Influences: cultural, social, personal, psychological
  - Decision models: economic, passive, cognitive, emotional
  - Fishbein attitude model
  - **Vroom** motivation: expectancy × instrumentality × valence (if any factor is zero, motivation collapses)
- **Left open:** how to choose a disciplined position among these options.

## Week 2: Retailing strategy

*Question: how does a retailer decide where to stand and where to trade?*

- **Diagnosis** (must turn into capability and action):
  - **PESTLE** — scans external forces
  - **SWOT** — maps internal strengths/weaknesses and external opportunities/threats
- **Finance:**
  - **DuPont** — splits ROE into margin × asset turnover × equity multiplier (high-margin/low-turn boutiques vs low-margin/high-turn discounters can share the same ROA with different risks)
  - **Profit is not cash** — inventory ties up working capital
  - **Unit economics** — contribution margin and LTV:CAC
- **Location:**
  - Trading area catchments: primary (core), secondary (wider), fringe (distant)
  - **Location** = broad area; **site** = exact property
  - Judge by **effective traffic**, not raw footfall
- **Technology & loyalty:**
  - Unified commerce shares stock, orders and customer data across channels
  - Repeat buying is not true loyalty
  - **Loyalty ladder (P-C-C-S-A-P):**
    1. Prospect
    2. Customer
    3. Client
    4. Supporter
    5. Advocate
    6. Partner
- **Left open:** turning the strategy into goods on the shelf.

## Week 3: Merchandise and inventory

*Question: what to buy, how much, and at what price?*

- **Merchandise plan (F-I-A-B-T-A):**
  1. Forecast
  2. Innovativeness
  3. Assortment (width vs depth)
  4. Brand mix (national vs private label)
  5. Timing
  6. Allocation
- **Buying cycle (G-S-E-N-C-R-R-R):**
  1. Goal
  2. Select suppliers
  3. Evaluate suppliers
  4. Negotiate
  5. Commit / order
  6. Receive / inspect
  7. Reorder
  8. Review performance
- **Buying structure:**
  - Centralised — volume discounts, consistency
  - Decentralised — reacts faster locally
  - **Hybrid** — central core/terms, local exceptions
- **Inventory valuation:**
  - FIFO
  - LIFO (where allowed)
  - Weighted average
  - Retail method (uses cost complement)
- **Budget & control:**
  - **OTB** (open-to-buy) — remaining purchase budget
  - **IMU%** — sets initial markup
  - **Turnover** — measures speed only
  - **GMROI** — combines margin and speed
  - **ROP** — answers *when* to order
  - **EOQ** — answers *how much* to order
- **Left open:** who runs the store and executes the buying plan.

## Week 4: Human resources and managing the store

*Question: how are work and people organised so the strategy happens?*

- **Organisation design (E-D-G-C-C):**
  1. Establish tasks
  2. Decide who performs them
  3. Group into jobs
  4. Classify authority/reporting
  5. Chart the structure
- **Structures by scale:**
  1. Owner-manager
  2. Functional
  3. Department
  4. Chain (central standards, local execution)
  5. Diversified group
- **Span of control:** balances management layers against manager overload.
- **Make-or-buy:**
  - Outsource non-core work when total cost/quality improves
  - Keep accountability and customer-critical data internal
- **HR cycle (R-S-T-C-S)** — built to cope with high turnover via predictable shifts, coaching, recognition and progression (not pay alone):
  1. Recruit
  2. Select
  3. Train
  4. Compensate
  5. Supervise
- **Motivation (Herzberg):**
  - Hygiene factors — prevent dissatisfaction
  - Motivators — create satisfaction
- **Left open:** what those people manage once the doors open.

## Week 5: Store management

*Question: what is actually managed inside the store day to day?*

- **Physical store:** space, layout, lighting, energy, safety and maintenance protect the shopping mission and asset value.
- **Inventory & ABC** (ranked by annual usage value; kept visible via scanning and cycle counts):
  - **A items** — high value, tight control
  - **B items** — medium value, routine control
  - **C items** — low value, simple control
- **Loss prevention:**
  - **Shrink** comes from theft, error, fraud or damage
  - Use layered controls
  - Investigate process errors before blaming theft
- **Categories & vendors:**
  - Treat each category as a mini-business: destination, routine, seasonal, convenience
  - Score vendors on quality, fill rate, on-time delivery and total landed cost — not lowest price alone
- **Logistics:**
  - **Forward flow** — gets stock to the shelf
  - **Reverse logistics** — recovers value from returns (restock, refurbish, return to vendor, recycle, dispose) and feeds reason data back
- **Left open:** how the store communicates its promise to customers.

## Week 6: Communicating with the customer

*Question: how does a retailer shape the impression customers form?*

- **Positioning vs image:**
  - Positioning — what the retailer *intends*
  - Retail image — what customers *perceive*
  - **Image gap** — cannot be fixed by advertising alone; fix the experience first
- **Atmosphere:** store layout, lighting, music, signage and website usability reinforce positioning across touchpoints.
- **Four promotion tools:**
  - Advertising — paid, controlled reach
  - Public relations — credibility (publicity is unpaid coverage)
  - Personal selling (**G-N-S-D-O-C-F**): greet → needs → suggest → demonstrate → overcome → close → follow up
  - Sales promotion — short-term action (watch discount training)
- **Promotional planning (O-B-M-I-R):**
  1. Objectives
  2. Budget
  3. Mix
  4. Implement
  5. Review against a baseline or control
- **Left open:** checking whether all of these decisions actually fit together.

## Week 7: Integrating and controlling retail strategy

*Question: do all decisions work together, and how do we know?*

- **Planning loop (P-A-M-A-A-I):**
  1. Plan
  2. Allocate
  3. Measure
  4. Adapt
  5. Audit
  6. Improve
- **Opportunity screening:** check strategic fit, economics, capability and cannibalisation.
- **Productivity:** right resources for the chosen positioning — **not** simply lowest cost (cutting expert staff can hurt conversion and profit).
- **Balanced measures & gaps:**
  - Combine sales/sq ft, gross margin, turnover, availability and cash
  - **Performance gap** (`expected − actual`) shows *how much* is missing; diagnosis explains *why*
- **Scenario analysis & audit:**
  - Scenarios — build readiness with triggers (not predictions)
  - Retail audit — scan horizontally across functions, then vertically into problem areas, ending with owners and deadlines
- **Left open:** the "measure" step now needs trustworthy data and analytical tools.

---

## Week 8: Introduction to retail analytics

*Question: how do we get reliable evidence from daily records?*

- **Four analytics types (D-D-P-P)** — always start with the business question, not the chart:
  1. **D**escriptive — what happened?
  2. **D**iagnostic — why did it happen?
  3. **P**redictive — what is likely to happen?
  4. **P**rescriptive — what should we do?
- **5 transaction dimensions** (join internal POS/inventory/loyalty with external data carefully):
  1. Product / SKU
  2. Customer
  3. Store / channel
  4. Time / date
  5. Payment / promo context
- **ETL & data quality:**
  - Extract, transform, load into one clean store
  - Check completeness, accuracy, consistency, validity, uniqueness and timeliness
  - Protect privacy with RBAC and minimal identifiers
- **Excel visuals:**
  - Bar / column — compare categories
  - Line — trend over time
  - Stacked / pie — parts of a whole (few categories)
  - Scatter / bubble — relationships (2 or 3 variables)
  - Histogram — numeric distribution
  - Pareto — top contributors
  - Pivot tables / slicers — multi-dimensional drill-down
- **Left open:** using that evidence to allocate limited resources.

## Week 9: Retail analytics and resource allocation

*Question: where should limited effort, budget and space go?*

- **Market basket analysis** (association, not causation or profit):
  - **Support** — how common the pair is
  - **Confidence** — if A is bought, how often B is bought
  - **Lift** — observed vs chance (`> 1` positive, `= 1` independent, `< 1` negative)
- **RFM scoring:**
  - **R**ecency — *fewer* days since last purchase = better
  - **F**requency — number of purchases
  - **M**onetary — spend or contribution
  - Segments: champions, loyal, new, at-risk, lapsed
- **Campaign response:**
  - Response rate
  - Conversion rate
  - Incremental campaign ROI (positive sales can still mean negative ROI)
- **Response curves:**
  - Extra effort, calls or shelf space face **diminishing returns** (often S-curve)
  - Allocate until **marginal returns** are equal across options — not equal shares
- **Left open:** allocation needs a reliable estimate of future demand.

## Week 10: Forecasting sales

*Question: how much will sell?*

- **Process & level:** define SKU, store, horizon and decision first
  - Category forecasts guide budgets
  - SKU-store forecasts guide replenishment
- **Demand components:**
  - Level (baseline)
  - Trend (long-run direction)
  - Seasonality (repeating calendar pattern)
  - Irregular (noise)
- **Methods:**
  - Factor adjustment — compound sequential percentages
  - Regression — causal drivers (avoid extrapolation)
  - Moving average — smooths noise, lags trend
  - Exponential smoothing — weights recent actuals by α
- **Errors (`Actual − Forecast`):**
  - Positive = under-forecast; negative = over-forecast
  - Metrics: **MAD**, **MSE**, **RMSE** and **MAPE** (fails at zero actuals)
  - Always check bias on unseen / holdout data
- **Left open:** demand can now be linked directly to price.

## Week 11: Retail pricing analytics

*Question: which price earns the most profit?*

- **Demand curves & elasticity:**
  - Linear (`Q = a − bP`) — elasticity varies along the line
  - Power (`Q = AP^E`) — constant elasticity
  - Elastic: `|E| > 1`; inelastic: `|E| < 1`
- **Profit maximisation:**
  - Optimise contribution `(P − C) × Q`, **not** revenue `P × Q`
  - Use **Excel Solver** with realistic constraints (floor, cap, margin, demand ≥ 0)
- **Value beyond one price:**
  - Bundles — watch cannibalisation of separate sales
  - Price skimming — launch high, cut later
  - Visual displays — raise perceived value / attention
- **Uncertainty & ageing stock:**
  - Protection limits — reserve scarce stock for later high-paying demand
  - Staged markdowns — clear ageing inventory while protecting early margin
- **Left open:** shifting focus from the value of a product to the value of the buyer.

## Week 12: Managing customer base and customer value

*Question: who are the customers and what is each worth?*

- **Profiling vs segmentation:**
  - Profiling — describes customers (demographic, psychographic, behavioural, preference, response)
  - Segmentation — groups similar customers for targeted action
- **Conjoint analysis:**
  - Measures trade-offs among attribute levels
  - Uses part-worth utilities and relative importance (stated preference, not always actual buying)
- **K-means clustering:**
  1. Normalise features first (so spend doesn't dominate visits)
  2. Assign to nearest centroid
  3. Update means and repeat
  4. Interpret clusters for business action
- **CLV:** discounted future contribution adjusted for retention — higher loyalty raises value non-linearly.
- **Uncertainty & churn:**
  - Monte Carlo — distribution / range of CLV
  - Markov chains — transitions between active, at-risk and lapsed states
  - Activity probability — avoids crude yes/no churn labels
- **Left open:** adding individual customer values up to value the whole retailer.

## Week 13: Retail valuation

*Question: what is the retailer worth, and how should it spend to grow?*

- **Profit is not cash:**
  - Inventory and working capital absorb cash
  - Faster turnover frees cash, but risks stock-outs
- **Customer base dynamics:**
  - Ending customers = beginning + new − lost
  - Apply churn rate to the opening base
- **Discounted value:** future cash is worth less today — discount each period to get **PV** and **NPV**.
- **Loyalty & spend split:**
  - Retention compounds value and cuts replacement cost (though programmes cost money)
  - Split budget between acquisition and retention until their **marginal returns** are equal

---

## When to use what

| Question | First choice |
| --- | --- |
| Enter a new market / region | PESTLE → SWOT → capabilities and action (W2) |
| Compare boutique vs discount retailer | DuPont: margin vs asset turnover + risk (W2) |
| Pick between two store sites | Catchments + effective traffic + rent-to-sales (W2) |
| Stock sells fast but profit is weak | GMROI, not turnover alone (W3) |
| Central vs local buying | Hybrid: central core/terms, local exceptions (W3) |
| Shrink / missing stock | Investigate process/POS errors before theft (W5) |
| Ads ran, customers still unhappy | Image gap — fix operations before spending more (W6) |
| Missed sales target | Performance gap (`Expected − Actual`) + drill-down (W7) |
| Pick an Excel chart | Bar (compare), line (trend), histogram (dist), scatter (rel), Pareto (top drivers) (W8) |
| Cross-merchandising / bundles | Market basket lift + support + margin + test (W9) |
| High-spend customer went quiet | RFM at-risk → personalised win-back (W9) |
| Split budget / space / calls | Marginal return on response curves (W9, W13) |
| Best price to charge | Profit-max via Solver or linear `P*` — not revenue max (W11) |
| Group customers / feature value | K-means (scaled) / Conjoint analysis (W12) |
| Same revenue, different firm value | Cash conversion, working capital, retention/CLV, NPV (W13) |

## Formula sheet (short form)

Only the core formulas to know cold; worked examples and edge cases are in each week's `exam-notes.md`.

| Item | Formula |
| --- | --- |
| Vroom motivation | $M = E \times I \times V$ |
| DuPont ROE | $\text{Margin} \times \text{Asset Turnover} \times \text{Equity Multiplier}$ |
| Effective traffic | $\text{Traffic} \times \text{Target Share} \times \text{Entry Rate}$ |
| OTB | $\text{Planned Purchases} - \text{Committed Purchases}$ |
| GMROI | $\text{Gross Margin \$} / \text{Average Inventory at Cost}$ |
| ROP / EOQ | $d \times L + SS$ / $\sqrt{2DS / iC}$ |
| Performance gap | $\text{Expected} - \text{Actual}$ |
| Basket Lift | $\text{Confidence}(A \to B) / \text{Support}(B)$ |
| Exponential smoothing | $F_{t+1} = \alpha A_t + (1 - \alpha) F_t$ |
| Optimal linear price | $P^* = (a + bC) / 2b$ |
| CLV (course) | $m \times (1 + d) / (1 + d - r)$ |
| NPV | $\sum CF_t / (1 + d)^t - I_0$ |
