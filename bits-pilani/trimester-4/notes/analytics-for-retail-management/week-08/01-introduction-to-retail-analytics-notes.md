# Week 8: Introduction to Retail Analytics

## What you will learn
- Run the analytics **value pipeline** from raw transactions to floor action.
- Structure retail data on **five dimensions**, hierarchies, baskets, and time.
- Combine **sources** with known blind spots; govern data through ETL and RBAC.
- Summarise patterns in Excel: columns, stacks, pies, scatter, pivots, histograms.

## Module arc
**Simple idea:** Ask a sharp business question first, gather the right evidence, clean and link it, then show it so a manager can act — and measure again.

**Analogy:** Diagnosing a patient by ordering every lab test before hearing the symptom — expensive noise. The question picks the test.

```mermaid
flowchart LR
  Q[Sharp question] --> G[Gather sources]
  G --> P[Prepare and link]
  P --> S[Show in Excel]
  S --> A[Act and track]
  A --> Q
```

Three recurring ideas: **question before data**, **combine and clean**, **show it then act**.

---

## Four types of retail analytics

**Simple idea:** Each type answers a different verb; value appears only when insight becomes **action on the floor**.

**Analogy:** Weekend crowds up but tills quiet — gut says “hire cashiers”; diagnosis may say “premium browsers, weak conversion on layout.”

| Type | Question | Illustrative finding |
| --- | --- | --- |
| Descriptive | What happened? | Saturday revenue **+43%** |
| Diagnostic | Why? | Leisure shoppers buy premium, browse longer |
| Predictive | What is likely? | Forecast ~**$54k** next weekend (uncertain) |
| Prescriptive | What should we do? | Restock selected lines; staff seniors at peak |

**Pipeline stages:** Raw data (receipts) → information (patterns) → insight (drivers) → decision → **action**.

**Organisational depth:**

| Tier | Needs |
| --- | --- |
| Operational | Real-time restock |
| Tactical | Monthly promos, pricing |
| Strategic | Multi-year expansion |

**Traces:** Display/staffing fix after diagnosis → **8%** margin lift; loyalty **30%** silent 60 days → predictive scores → prescriptive offers → **22%** return in 30 days.

**Gotcha:** Collecting data first, searching for a question later.

---

## Retail data and five dimensions

**Simple idea:** One transaction record is an atom; intelligence lives in how you slice and roll up dimensions.

**Analogy:** A river of 50,000 daily receipts is mute until you group by store, SKU family, and comparable calendar week.

**Typical transaction fields:** ID, date/time, store, SKU, quantity, unit price, discount, optional customer ID.

| Dimension | Holds |
| --- | --- |
| Product | What (SKU) |
| Customer | Who over time |
| Transaction | Financial event detail |
| Store / channel | Where (physical or digital) |
| Time | When (hour, season, promo cycle) |

**Merchandise hierarchy (roll-up / drill-down):** SKU → subcategory → category → department → division (e.g. hard lines).

**Market basket:** Items bought together in one trip — cross-merchandise paint with brushes.

**Time discipline:** **10%** “growth” vs last week misleads if last week was a holiday; use comparable periods or rolling baselines.

**Worked drill-down:** Apparel **−8%** aggregate → formal coats only → northern stores → starts week three (warm spell) → targeted inventory/promo.

**Gotcha:** Week-over-week without calendar context.

---

## Sources of retail data

**Simple idea:** No single source proves *why* revenue fell; integrate through **customer and product keys**.

**Analogy:** Trail boots return while pages get views — POS says “sold”; reviews say “fit issue”; inventory says “wrong size mix.”

| Source | Strength | Blind spot |
| --- | --- | --- |
| Point of sale | Completed sales volume | No identity; **zero sales when out of stock** |
| Loyalty | Links purchases to people | Misses non-members |
| Digital logs | Carts, browse, abandon | Intent, not always purchase |
| Reviews / service | Sentiment, defects | Selection bias on social |

**Internal** (inside the firm) vs **external** (demographics, competitor prices, macro trends).

**Question-first framework:**
1. State the precise question.
2. List evidence needed.
3. Select only sources that supply it.

**20% revenue drop puzzle:** Overlay inventory on POS — high carts + empty shelf ⇒ stock-out, not vanished demand.

**Gotcha:** Reading zero sales as zero demand when the SKU was unavailable.

---

## Retail decisions and analytics

**Simple idea:** Six functions are pipes in one network; local fixes leak enterprise profit.

**Analogy:** Urban flagship starves while suburban store overflows — identical assortment ignores local families vs young professionals.

```mermaid
flowchart TB
  CU[Customer understanding] --> MO[Merchandise optimisation]
  MO --> SE[Store execution]
  SE --> SC[Supply chain]
  SC --> MK[Marketing]
  MK --> GS[Growth strategy]
  CU --> MO
```

**Decision impact chain (new line):** Customer demand, operations (shelf, stock), financial performance, experience — analytics weighs benefits vs carrying cost and stock-out risk.

**Store A case (six months decline):** Same assortment as growing store B; stock-outs on family packs; competitor opened nearby — **not** weak demand. Fix: shift **20%** floor space to bulk staples → **11%** sales lift in three months, stock-outs **< 2%**. Dashboard compares actual to forecast; deviation triggers diagnostic review.

**Failure modes:** Data silos (traffic campaign, empty warehouse) and reactive firefighting.

**Gotcha:** Cutting inventory investment because total sales trend down without checking assortment fit and availability.

---

## Managing retail data for analysis

**Simple idea:** Systematic collection, linked IDs, ETL to a **warehouse**, ongoing quality, and **role-based access**.

**Analogy:** 50,000 purchases with duplicate customers and missing SKUs — volume without trust breaks promotions and orders.

| Practice | Why |
| --- | --- |
| Systematic collection | Baseline for seasonality and early shifts |
| Record linking | Email / loyalty ID unifies cross-channel |
| ETL → warehouse | Heavy analytics off live tills |
| Quarterly cleansing | Duplicates, stale contacts, bad fields |
| RBAC | Managers see local stock; compliance sees PII |

**Data freshness:** $\frac{\text{recently validated records}}{\text{total records}}$ — track over time.

**Misconceptions:** More data ≠ better decisions; system data ≠ clean without checks; short windows ≠ ignoring multi-year seasonality (three-month “surge” may be annual peak).

**Gotcha:** One-time “big clean” instead of quarterly lifecycle.

---

## Excel: chart choices for retail storytelling

**Simple idea:** Pick the chart that matches the question; clean headers and select ranges **with** column titles.

**Analogy:** Showing share of wallet with a line chart of unrelated totals — right numbers, wrong grammar.

| Chart | Use when |
| --- | --- |
| Clustered column | Compare categories (regions, quarters) |
| Stacked column | Parts of a whole over time |
| Pie / pie of pie | Share of one total; explode a slice |
| Scatter / bubble | Two or three numeric relationships |
| Combo + secondary axis | Revenue vs margin % on different scales |
| Pivot chart | Slice thousands of rows by city, category, payment |
| Histogram / Pareto | Distribution of purchase values; biggest bins first |

**Clustered column workflow:** Structure table → select including headers → Insert → 2D Clustered Column → Chart Elements / Styles / Filters → title and label rotation (e.g. 270°) to avoid overlap. Cells update the chart live.

**Stacked vs 100% stacked:** First shows **amounts** stacked; second shows **shares** only (columns equal height).

**Pie of pie:** Second plot often **~60%** of first pie size; labels as **Percentage**, leader lines optional.

**Pivot example (illustrative):** Delhi electronics **6,499** + groceries **720** = **7,219** → row shares **90.03%** / **9.97%** via “% of row total”; slicers filter zone and payment mode together.

**Histogram vs bar:** Numerical **bins**, bars touch (distribution); bar chart = separate categories (comparison). Adjust bin width in Format Axis → Axis Options.

**Gotcha:** Secondary axis omitted when plotting dollars and percentages — flat useless line.

---

## Quick recall
**Q:** Four analytics types? **A:** Descriptive, diagnostic, predictive, prescriptive.
**Q:** Five dimensions? **A:** Product, customer, transaction, store/channel, time.
**Q:** POS blind spot? **A:** Unfulfilled demand when out of stock.
**Q:** ETL purpose? **A:** Extract, transform, load to warehouse; protect checkout speed.
**Q:** Delhi pivot row shares? **A:** **90.03%** electronics, **9.97%** groceries.
**Q:** Pipeline value created when? **A:** When managers **act** and track results.

## One-line summary
Retail analytics starts with a business question, structures transactions across five dimensions and integrated sources, governs data through ETL and quality cycles, and uses Excel charts and pivots to make patterns visible for cross-functional decisions monitored in a loop.


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **D-A-T-A** (Retail Analytics Core)
- **D**escriptive & **D**iagnostic — *What happened?* and *Why did it happen?* (looking backward)
- **A**ctionable **P**redictive & **P**rescriptive — *What will happen?* and *What should we do?* (looking forward)
- **T**rack **5** Dimensions — **S**tore, **P**roduct (SKU), **T**ime, **C**ustomer, **C**hannel (**S-P-T-C-C**)
- **A**ppropriate Charting — Match the visual to the question (trend = line, share = bar/pie, relationship = scatter)

### Catchy Acronyms & Visual Hooks

| Concept | Mnemonic / Hook | Quick Meaning |
|---|---|---|
| **4 Analytics Types** | **D-D-P-P** (*"Data Diagnoses, Predicts, Prescribes"*) | Descriptive $\rightarrow$ Diagnostic $\rightarrow$ Predictive $\rightarrow$ Prescriptive |
| **5 Data Dimensions** | **S-P-T-C-C** (*"Smart People Track Customers & Channels"*) | **S**tore, **P**roduct, **T**ime, **C**ustomer, **C**hannel |
| **Data Prep Rule** | **GIGO** (*Garbage In, Garbage Out*) | Clean missing values, duplicates, and outliers before modeling |
| **Chart Selection** | **T**ime = **L**ine, **C**ompare = **B**ar, **R**elation = **S**catter | Never use a pie chart for >5 categories or time trends |
