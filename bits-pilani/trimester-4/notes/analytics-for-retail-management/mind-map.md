# Analytics for Retail Management: Revision Mind Map

> **How to use this page:** Scan the three visual mind maps for the big picture, memorize the **Mnemonics** and **Formula Cheat Sheet**, then test yourself with **"When You See X → Use Y"** and **Top Exam Traps**.
>
> **Jump to:** [Master Map](#master-mind-map) · [Management (W1–W7)](#management-half-weeks-1-7) · [Analytics (W8–W13)](#analytics-half-weeks-8-13) · [Week Summary](#week-at-a-glance) · [Formula Cheat Sheet](#formula-cheat-sheet) · [Mnemonics](#mnemonics--sequences) · [Exam Decision Guide](#when-the-exam-asks-x--use-y) · [Common Traps](#top-exam-traps)

---

## Master Mind Map

```mermaid
mindmap
  root((Analytics for<br/>Retail Management))
    Management Half W1-W7
      W1 Foundations
        Retailing & S-I-T
        Ownership & Channels
        Buyer Behaviour & Vroom
      W2 Strategy
        PESTLE & SWOT
        DuPont & Unit Economics
        Location & Loyalty Ladder
      W3 Merchandise
        Buying Cycle & OTB
        Turnover & GMROI
        ROP & EOQ
      W4 People
        Org Design E-D-G-C-C
        Structures & Span
        HR Cycle R-S-T-C-S
      W5 Store Ops
        Space & ABC Control
        Loss Prevention & Shrink
        Category, Vendor & Returns
      W6 Communication
        Positioning vs Image
        4 Promotion Tools
        O-B-M-I-R & Selling
      W7 Control
        Loop P-A-M-A-A-I
        Gaps & Productivity
        Scenarios & Audit
    Analytics Half W8-W13
      W8 Data & Excel
        D-D-P-P Types
        5 Transaction Dimensions
        ETL, Quality & Charts
      W9 Allocation
        Market Basket Lift
        RFM Scoring
        Marginal Response Curves
      W10 Forecasting
        Level, Trend, Seasonal
        Regression, MA, Exp Smooth
        MAD, MSE, RMSE, MAPE
      W11 Pricing
        Linear & Power Demand
        Elasticity & Solver
        Bundles, Skimming, Markdowns
      W12 Customers
        Conjoint & K-Means
        CLV Multiplier
        Monte Carlo, Markov, Churn
      W13 Valuation
        Cash Flow vs Profit
        Customer Base Dynamics
        PV, NPV & Spend Split
```

---

## Management Half (Weeks 1–7)

*Explains **how a retailer works** — from choosing a format and strategy to running the store and closing the control loop.*

```mermaid
mindmap
  root((Management<br/>W1–W7))
    W1 Intro to Retailing
      Special traits S-I-T
        Small avg transactions
        Impulse purchases
        Traffic generation
      Ownership
        Independent vs Chain vs Franchise
      Store Mix L-O-G-P-A-P
        Location, Ops, Goods
        Pricing, Atmosphere, Promo
      Channels
        Store, Non-store, Electronic
        Omnichannel / Unified
      Buyer & Motivation
        Need to Want to Demand
        Fishbein A = sum b x e
        Vroom M = E x I x V
    W2 Strategy
      Diagnosis
        PESTLE external
        SWOT internal + external
      Finance
        DuPont ROE = Margin x Turn x EM
        Profit != Cash / Working Capital
        Contribution & LTV:CAC
      Location
        Primary, Secondary, Fringe
        Location vs Site
        Effective Traffic
      Tech & Loyalty
        Unified commerce
        Ladder P-C-C-S-A-P
    W3 Merchandise
      Plan F-I-A-B-T-A
        Forecast, Innovativeness, Assortment
        Brand mix, Timing, Allocation
      Buying Cycle G-S-E-N-C-R-R-R
        Central vs Hybrid vs Decentral
      Valuation
        FIFO, LIFO, Weighted Avg
        Retail Method & Cost Complement
      Budget & Control
        OTB & IMU%
        Turnover & GMROI
        ROP when vs EOQ how much
    W4 People & Org
      Org Design E-D-G-C-C
        Establish, Decide, Group
        Classify, Chart
      Structures
        Owner, Functional, Dept
        Chain, Diversified
      Make-or-Buy
        Core in-house vs Outsource
        Accountability stays internal
      HR Cycle R-S-T-C-S
        Recruit, Select, Train
        Compensate, Supervise
      Motivation
        Herzberg Hygiene vs Motivators
        Vroom E x I x V
    W5 Store Ops
      Space & Upkeep
        Layout, energy, maintenance
      Inventory Control
        ABC by annual usage value
        Cycle counts & accuracy
      Loss Prevention
        Shrink: theft, error, damage
        Layered controls
      Categories & Vendors
        Category = mini-SBU
        Vendor fill rate & OTD
      Logistics
        Forward: supplier to shelf
        Reverse: restock, refurbish, recycle
    W6 Communication
      Image Gap
        Positioning intended
        Image perceived
      Atmosphere
        Store & website touchpoints
      4 Promo Tools
        Advertising: paid reach
        PR: credibility / Publicity unpaid
        Personal selling G-N-S-D-O-C-F
        Sales promo: short-term action
      Planning O-B-M-I-R
        Objectives, Budget, Mix
        Implement, Review
    W7 Control
      Loop P-A-M-A-A-I
        Plan, Allocate, Measure
        Adapt, Audit, Improve
      Measures
        Sales/sq ft, GM, Turnover
        Gap = Expected - Actual
      Productivity
        Right resources, not lowest cost
      Risk & Review
        Scenarios: plausible futures
        Audit: horizontal then vertical
```

---

## Analytics Half (Weeks 8–13)

*Supplies the **numbers and models** to measure, allocate, forecast, price, and value the retailer.*

```mermaid
mindmap
  root((Analytics<br/>W8–W13))
    W8 Data & Excel
      4 Types D-D-P-P
        Descriptive: what happened
        Diagnostic: why
        Predictive: what next
        Prescriptive: what to do
      5 Dimensions
        Product, Customer, Store
        Time, Payment/Promo
      Pipeline
        ETL + Data Quality
        6 checks: Complete, Accurate, Consistent, Valid, Unique, Timely
      Visuals
        Bar: compare / Line: trend
        Scatter: rel / Bubble: 3 vars
        Histogram: dist / Pareto: top drivers
        Pivot: slice & drill
    W9 Allocation
      Market Basket
        Support = both / total
        Confidence = both / A
        Lift = Conf / Supp B
      RFM Scoring
        Recency: lower days = better
        Frequency & Monetary
      Campaigns
        Response, Conversion, ROI
      Response Curves
        Diminishing returns / S-curve
        Equalize marginal return
    W10 Forecasting
      Decomposition
        Level + Trend + Seasonal + Irregular
      Methods
        Factor adj: compound %
        Regression: causal drivers
        Moving Avg: lags trend
        Exp Smooth: alpha weights recent
      Errors Actual - Forecast
        Positive = under-forecast
        Negative = over-forecast
        MAD, MSE, RMSE, MAPE
    W11 Pricing
      Demand & Elasticity
        Linear Q = a - bP
        Power Q = A x P^E
        Elastic abs E > 1
      Profit Max
        pi = P - C x Q
        Linear P* = a + bC / 2b
        Solver: max profit + constraints
      Beyond 1 Price
        Bundles: watch cannibalisation
        Skimming: high then cut
        Protection limits & Markdowns
    W12 Customers
      Profile vs Segment
        Describe vs Group for action
      Conjoint
        Part-worth utilities
        Relative importance = range / sum
      K-Means
        Scale first, Euclidean dist
        Assign -> Update -> Repeat
      CLV & Uncertainty
        CLV = m x 1+d / 1+d-r
        Monte Carlo: range/dist
        Markov: state transitions
        Churn = 1 - Retention
    W13 Valuation
      Cash != Profit
        Working capital ties up cash
        CF ~ Profit + Depr - dWC
      Customer Base
        End = Start + New - Lost
        Lost = Start x 1 - r
      Discounting
        PV = CF / 1+d^t
        NPV = sum PV - Init Inv
      Budget Split
        Marginal acq value = Marginal ret value
        Retention is most sensitive lever
```

---

## Week at a Glance

| Week | Core Question | Key Concepts / Frameworks | Key Formula | Notes |
| --- | --- | --- | --- | --- |
| **1** | What is retailing & who buys? | `S-I-T`, `L-O-G-P-A-P`, Ownership, Channels, Fishbein, Vroom | $M = E \times I \times V$ | [Notes](week-01/01-introduction-to-retailing-notes.md) · [Exam](week-01/exam-notes.md) |
| **2** | How do we choose a strategy? | `PESTLE`, `SWOT`, DuPont, Trading Areas, Unified Commerce, `P-C-C-S-A-P` | $ROE = \text{Margin} \times \text{Turn} \times \text{EM}$ | [Notes](week-02/01-retailing-strategy-notes.md) · [Exam](week-02/exam-notes.md) |
| **3** | What goes on the shelf & at what price? | `F-I-A-B-T-A`, `G-S-E-N-C-R-R-R`, FIFO/LIFO/Retail Method, OTB, IMU | $GMROI = \frac{GM\$}{\text{Avg Inv}_{cost}}$, $EOQ = \sqrt{\frac{2DS}{iC}}$ | [Notes](week-03/01-merchandise-and-inventory-notes.md) · [Exam](week-03/exam-notes.md) |
| **4** | Who does the work? | `E-D-G-C-C`, Structures, Make-or-buy, `R-S-T-C-S`, Herzberg | $\text{Span} = \frac{\text{Direct Reports}}{\text{Managers}}$ | [Notes](week-04/01-human-resources-and-managing-the-store-notes.md) · [Exam](week-04/exam-notes.md) |
| **5** | How is the store run daily? | Space, ABC, Loss Prevention/Shrink, Category Mgmt, Vendors, Reverse Logistics | $\text{AUV} = \text{Demand} \times \text{Unit Cost}$ | [Notes](week-05/01-store-management-notes.md) · [Exam](week-05/exam-notes.md) |
| **6** | What do customers see? | Positioning vs Image, Atmosphere, 4 Promo Tools, `G-N-S-D-O-C-F`, `O-B-M-I-R` | $\text{Campaign ROI} = \frac{\text{Incr Contrib} - \text{Cost}}{\text{Cost}}$ | [Notes](week-06/01-communicating-with-the-customer-notes.md) · [Exam](week-06/exam-notes.md) |
| **7** | Is it all working together? | `P-A-M-A-A-I`, Productivity, Balanced KPIs, Scenarios, Audit | $\text{Gap} = \text{Expected} - \text{Actual}$ | [Notes](week-07/01-integrating-and-controlling-retail-strategy-notes.md) · [Exam](week-07/exam-notes.md) |
| **8** | How do we get reliable evidence? | `D-D-P-P`, 5 Dimensions, `ETL`, Data Quality, Excel Visuals/Pivots | $\%\Delta = \frac{\text{New} - \text{Old}}{\text{Old}} \times 100\%$ | [Notes](week-08/01-introduction-to-retail-analytics-notes.md) · [Exam](week-08/exam-notes.md) |
| **9** | Where do limited effort & space go? | Market Basket, RFM, Direct Mail, Response Curves / Diminishing Returns | $\text{Lift} = \frac{\text{Conf}(A \to B)}{\text{Supp}(B)}$ | [Notes](week-09/01-retail-analytics-and-resource-allocation-notes.md) · [Exam](week-09/exam-notes.md) |
| **10** | How much will sell? | Level/Trend/Seasonal/Irregular, Regression, MA, Exp Smoothing, Errors | $F_{t+1} = \alpha A_t + (1-\alpha)F_t$ | [Notes](week-10/01-forecasting-sales-notes.md) · [Exam](week-10/exam-notes.md) |
| **11** | Which price earns most profit? | Linear/Power Demand, Elasticity, Solver, Bundles, Skimming, Markdowns | $P^* = \frac{a + bC}{2b}$ | [Notes](week-11/01-retail-pricing-analytics-notes.md) · [Exam](week-11/exam-notes.md) |
| **12** | What is each customer worth? | Profiling vs Segmentation, Conjoint, K-Means, CLV, Monte Carlo, Markov | $CLV = m \times \frac{1+d}{1+d-r}$ | [Notes](week-12/01-managing-customer-base-and-customer-value-notes.md) · [Exam](week-12/exam-notes.md) |
| **13** | What is the retailer worth? | Cash vs Profit, Working Capital, Customer Base, PV/NPV, Acq vs Ret Split | $NPV = \sum \frac{CF_t}{(1+d)^t} - I_0$ | [Notes](week-13/01-retail-valuation-notes.md) · [Exam](week-13/exam-notes.md) |

---

## Formula Cheat Sheet

### Strategy, Finance & Location (W1–W2)
| Measure | Formula | Quick Note |
| --- | --- | --- |
| Fishbein attitude | $A = \sum_i b_i e_i$ | belief × evaluation |
| Vroom motivation | $M = E \times I \times V$ | multiplicative: any 0 collapses $M$ |
| DuPont ROE | $\frac{NI}{\text{Sales}} \times \frac{\text{Sales}}{\text{Assets}} \times \frac{\text{Assets}}{\text{Equity}}$ | Margin × Turnover × Equity Multiplier |
| Working Capital | $\text{Current Assets} - \text{Current Liabilities}$ | inventory ties up cash |
| CAC | $\frac{\text{Acquisition Spend}}{\text{New Customers Acquired}}$ | pair with profit-based LTV |
| Effective Traffic | $\text{Total Traffic} \times \text{Target Share} \times \text{Entry Rate}$ | beats raw footfall |

### Merchandise, Inventory & Store Ops (W3–W7)
| Measure | Formula | Quick Note |
| --- | --- | --- |
| Open-to-Buy (OTB) | $\text{Planned Purchases} - \text{Committed Purchases}$ | remaining budget |
| Initial Markup % | $\frac{\text{Exp} + \text{Target Profit} + \text{Reductions}}{\text{Net Sales} + \text{Reductions}}$ | use course convention |
| Cost Complement | $\frac{\text{Goods Avail at Cost}}{\text{Goods Avail at Retail}}$ | Retail Method ending inv |
| Inventory Turnover | $\frac{\text{Annual COGS}}{\text{Average Inventory at Cost}}$ | speed only, not profit |
| GMROI | $\frac{\text{Gross Margin \$}}{\text{Average Inventory at Cost}} = \text{GM\%} \times \text{Turn}$ | margin × speed |
| Reorder Point (ROP) | $\text{Daily Demand} \times \text{Lead Time} + \text{Safety Stock}$ | **when** to order |
| EOQ | $\sqrt{\frac{2DS}{iC}}$ | **how much** to order |
| Employee Turnover % | $\frac{\text{Leavers}}{\text{Avg Employees}} \times 100\%$ | — |
| Shrink Rate | $\frac{\text{Book Inv} - \text{Physical Inv}}{\text{Sales}}$ | confirm denominator |
| Sales / sq ft | $\frac{\text{Total Sales}}{\text{Selling Area}}$ | space productivity |
| Performance Gap | $\text{Expected} - \text{Actual}$ | positive = shortfall |

### Analytics, Basket & Campaign (W8–W9)
| Measure | Formula | Quick Note |
| --- | --- | --- |
| Support$(A,B)$ | $\frac{\text{Baskets with } A \text{ and } B}{\text{Total Baskets}}$ | popularity of pair |
| Confidence$(A \to B)$ | $\frac{\text{Baskets with } A \text{ and } B}{\text{Baskets with } A}$ | ignores base rate of $B$ |
| Lift$(A \to B)$ | $\frac{\text{Confidence}(A \to B)}{\text{Support}(B)}$ | $>1$ pos, $=1$ indep, $<1$ neg |
| Response / Conv % | $\frac{\text{Responses}}{\text{Contacts}}$ / $\frac{\text{Purchases}}{\text{Responses}}$ | — |
| Campaign ROI % | $\frac{\text{Incr Contribution} - \text{Cost}}{\text{Cost}} \times 100\%$ | check incrementality |

### Forecasting (W10)
| Measure | Formula | Quick Note |
| --- | --- | --- |
| Factor Adjustment | $\text{Baseline} \times (1+f_1)(1+f_2)\cdots$ | sequential % compounds |
| Moving Average | $F_{t+1} = \frac{1}{n}\sum_{i=0}^{n-1} A_{t-i}$ | lags trends |
| Exp Smoothing | $F_{t+1} = \alpha A_t + (1-\alpha)F_t$ | higher $\alpha$ reacts faster |
| Error | $e_t = \text{Actual} - \text{Forecast}$ | $+$ under, $-$ over |
| MAD / RMSE / MAPE | $\frac{\sum \lvert e\rvert}{n}$ / $\sqrt{\frac{\sum e^2}{n}}$ / $\frac{1}{n}\sum \left\lvert \frac{e}{A}\right\rvert \times 100\%$ | MAPE breaks if $A \approx 0$ |

### Pricing, Customers & Valuation (W11–W13)
| Measure | Formula | Quick Note |
| --- | --- | --- |
| Linear Demand | $Q = a - bP$ | $\lvert E\rvert = b\frac{P}{Q}$ varies along line |
| Power Demand | $Q = AP^E$ | constant elasticity $E$ |
| Linear Profit-Max $P^*$ | $P^* = \frac{a + bC}{2b}$ | unconstrained; check bounds |
| Conjoint Importance | $\frac{\text{Utility Range}_i}{\sum_j \text{Utility Range}_j} \times 100$ | — |
| CLV (course) | $m \times \frac{1+d}{1+d-r}$ | $m$ = contrib, $r$ = retention, $d$ = discount |
| Churn / Retention | $\text{Churn} = 1 - \text{Retention}$ | same opening cohort |
| Cash Flow Bridge | $\text{AT Profit} + \text{Depr} - \Delta\text{WC}$ | simplified |
| Ending Customers | $\text{Start} + \text{New} - \text{Start}(1-r)$ | separate churn & new |
| PV / NPV | $PV_t = \frac{CF_t}{(1+d)^t}$, $NPV = \sum PV_t - I_0$ | discount before adding |

---

## Mnemonics & Sequences

| Acronym | Week | Meaning |
| --- | --- | --- |
| **S-I-T** | W1 | **S**mall transactions · **I**mpulse purchases · **T**raffic generation |
| **L-O-G-P-A-P** | W1 | **L**ocation · **O**perating procedures · **G**oods/services · **P**ricing · **A**tmosphere · **P**romotion |
| **P-C-C-S-A-P** | W2 | **P**rospect → **C**ustomer → **C**lient → **S**upporter → **A**dvocate → **P**artner |
| **F-I-A-B-T-A** | W3 | **F**orecast · **I**nnovativeness · **A**ssortment · **B**rand mix · **T**iming · **A**llocation |
| **G-S-E-N-C-R-R-R** | W3 | **G**oal → **S**elect → **E**valuate → **N**egotiate → **C**ommit → **R**eceive → **R**eorder → **R**eview |
| **E-D-G-C-C** | W4 | **E**stablish tasks → **D**ecide who → **G**roup → **C**lassify → **C**hart |
| **R-S-T-C-S** | W4 | **R**ecruit → **S**elect → **T**rain → **C**ompensate → **S**upervise |
| **G-N-S-D-O-C-F** | W6 | **G**reet → **N**eeds → **S**uggest → **D**emonstrate → **O**vercome → **C**lose → **F**ollow up |
| **O-B-M-I-R** | W6 | **O**bjectives → **B**udget → **M**ix → **I**mplement → **R**eview |
| **P-A-M-A-A-I** | W7 | **P**lan → **A**llocate → **M**easure → **A**dapt → **A**udit → **I**mprove |
| **D-D-P-P** | W8 | **D**escriptive → **D**iagnostic → **P**redictive → **P**rescriptive |

---

## When the Exam Asks X → Use Y

| If the scenario says… | Reach for… |
| --- | --- |
| "Enter a new market / region" | **PESTLE** (external) → **SWOT** (diagnosis) → capabilities & action (W2) |
| "Compare premium vs discount retailer with same ROA" | **DuPont**: margin × asset turnover; highlight risk differences (W2) |
| "Pick between two store sites" | **Primary/Secondary/Fringe** + **Effective Traffic** + rent-to-sales (W2) |
| "Stock sells fast but profit is weak" | **GMROI** (combines margin & turnover), not turnover alone (W3) |
| "Centralised vs local buying" | **Hybrid**: centralise core/terms, allow local exceptions with data (W3) |
| "Shrink / missing stock" | Investigate process/POS/errors **before** blaming theft; layered controls (W5) |
| "Ads ran but customers still dislike the store" | **Image gap** (perceived ≠ intended positioning); fix ops first (W6) |
| "Sales dropped vs target" | **Performance gap** (`Expected − Actual`), then drill down into drivers (W7) |
| "What chart should I use?" | Compare → **Bar**; Trend → **Line**; Dist → **Histogram**; Rel → **Scatter**; Top drivers → **Pareto** (W8) |
| "What sells together / cross-merchandising?" | **Market Basket** (`Lift > 1` + support + margin + test) (W9) |
| "High-spend customer hasn't visited lately" | **RFM** at-risk/lapsed → personalised win-back, not blanket discount (W9) |
| "How to split budget / sales calls / shelf space?" | **Marginal return** on response curves (equalize next unit's return) (W9, W13) |
| "Which price maximizes profit?" | $\pi = (P-C)Q$, **Solver** or $P^* = \frac{a+bC}{2b}$ — **not** revenue max (W11) |
| "Group customers by behaviour / features" | **K-Means** (normalise first!) or **Conjoint** for attribute trade-offs (W12) |
| "Two retailers with same revenue, different value" | **Cash conversion, working capital, retention/CLV, NPV** (W13) |

---

## Top Exam Traps

1. **Positioning ≠ Image** — positioning is intended; image is perceived (W1, W6).
2. **SWOT is diagnosis, not strategy** — always translate into actions/capabilities (W2).
3. **Profit ≠ Revenue ≠ Cash** — inventory ties up cash; price for profit, value on cash (W2, W11, W13).
4. **Raw footfall lies** — always use **effective traffic** (W2).
5. **ROP = when, EOQ = how much** — and never mix cost & retail values in GMROI/turnover (W3).
6. **Productivity ≠ lowest cost** — cutting staff can destroy conversion (W7).
7. **Correlation ≠ Causation** — and high **lift** is not proof of profit or causation (W8, W9).
8. **RFM recency direction** — *fewer* days since last purchase = *higher* score (W9).
9. **Average ≠ Marginal return** — allocate the *next* unit where incremental return is highest (W9, W13).
10. **MAPE fails at zero actuals** — and moving average lags trends (W10).
11. **Bundle cannibalisation** — discounts given to buyers who would have bought both anyway shrink profit (W11).
12. **K-means needs scaling** — otherwise rupee spend dominates visit count (W12).

---

## Cross-Course Threads

- **Gap → Diagnose → Fix:** Expected vs Actual (W7), data quality & drill-down (W8), forecast error bias (W10).
- **Diminishing Returns:** Promotion (W6), shelf space & sales calls (W9), acquisition vs retention spend (W13).
- **Customer at the Centre:** Buyer (W1) → Loyalty ladder (W2) → Image (W6) → RFM (W9) → CLV (W12) → Firm Valuation (W13).
