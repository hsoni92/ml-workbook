# Week 6: Merchandising Analytics

## What you will learn
- Compare placements fairly with CTR, not raw clicks.
- Prove incremental merchandising impact with A/B tests, category checks, and holdout groups.
- Audit and benchmark the digital shelf (search result product cards).
- Read category KPIs and seasonality with same-period-last-year (SPLY) logic.
- Segment the portfolio into heroes, long tail, seasonal, and discontinuation candidates.

## Module arc
**Simple idea:** Module 5 zoomed into one SKU. Module 6 zooms out three times: where the product sits, how it looks on the shelf, how the category behaves, then the whole portfolio.

**Analogy:** First you fix one menu item, then you ask whether the spotlight on the board actually grew restaurant revenue or only stole orders from the next dish.

```mermaid
flowchart TB
  P[Placement CTR] --> A[Attribution and cannibalisation]
  D[Digital shelf quality] --> B[Competitive benchmark]
  C[Category KPIs] --> S[Seasonality SPLY]
  S --> F[Portfolio segmentation]
```

## Placement performance
**Simple idea:** The same chair in three slots can show 500 vs 408 clicks — but if the banner had 50,000 impressions and the sidebar 8,000, the banner may be weaker per viewer.

**Analogy:** Judging two billboards by total cars that honked, without counting how many people drove past.

$$\text{CTR} = \frac{\text{clicks}}{\text{impressions}} \times 100$$

Out of every 100 exposures, how many clicked? Normalise every placement (homepage banner, category tile, recommendation carousel) before reallocating space.

**Decision lens:** Pair CTR with conversion and inventory — high clicks on a stock-out SKU waste attention.

**Gotcha:** Raw click volume rewards high-traffic zones, not better creative or relevance.

## Attributing sales to merchandising
**Simple idea:** A 30% lift on the featured smartwatch is not proof the banner caused new demand until you inspect the whole category.

**Analogy:** Promoting one soda flavor and seeing it spike while total cooler sales stay flat — you shifted choices, you did not grow thirst.

| Pitfall | What to do |
| --- | --- |
| Before/after | Confounds seasonality and other changes |
| A/B test | Randomise exposure; compare sales lift |
| Cannibalisation | Compare featured SKU + sibling SKUs in category |
| Holdout group | 5–10% never see placements → continuous baseline |

**Incremental lift (featured SKU):**

$$\text{Lift} = \frac{\text{sales}_A - \text{sales}_B}{\text{sales}_B}$$

Example: 200 vs 195 units/day ≈ 2.56% — but if category grew only 1%, much of the gain cannibalised other coffee appliances; only ~40% may be true incremental growth.

**Gotcha:** Celebrate category-flat “wins” only after cannibalisation math.

## Digital shelf
**Simple idea:** On marketplaces and search, the product card — image, title, star rating, price, stock — is the shelf. Shoppers decide in about three seconds.

**Analogy:** Two identical chargers side by side; the one with a clear pack shot and visible stars wins clicks before anyone reads specs.

| Asset | Failure mode |
| --- | --- |
| Hero image | Lifestyle clutter hides the SKU |
| Title | Emotional but vague vs spec-rich |
| Ratings / review count | Low volume buries rank |
| Price / discount | Unclear offer vs competitors |

**Benchmark cycle (quarterly):** Rank position, share of search, review volume, price posture → fix → monitor. Enterprise teams use automated scrape-and-alert for broken images or competitor price moves.

**Gotcha:** Copying competitor tricks blindly; prioritise authentic review growth and clarity.

## Category-level KPIs
**Simple idea:** Healthy category growth can mask a dying core line hidden by one viral SKU.

**Analogy:** A gym chain’s revenue up because one celebrity class packed rooms while memberships on the main floor fell.

Track at category grain:
- Revenue and growth rate
- Conversion rate
- Penetration / average order value (depth per buyer)

Disaggregate before strategic bets — two categories with equal revenue may need opposite investment.

## Seasonality and SPLY
**Simple idea:** Rainwear from July ($100k) to September ($30k) looks like collapse until last September was also ~$31k.

**Analogy:** Ice-cream sales dropping in November is weather, not bankruptcy.

- **Month-over-month (MoM):** Triggers false alarms on seasonal categories.
- **Same period last year (SPLY):** September this year vs September last year.
- **Additive decomposition:** Separate trend, seasonal cycle, and noise.

**Operations:** Map procurement 4–6 months ahead of peaks; concentrate marketing on high-conversion seasonal windows.

**Gotcha:** Never diagnose a predictable annual trough as a product crisis without SPLY overlay.

## Portfolio segmentation
**Simple idea:** ~25 hero styles can drive ~55% of revenue while ~300 SKUs contribute ~8% — uniform budget across 800 SKUs starves winners.

**Analogy:** A hospital spreading surgeons evenly across every department instead of staffing the ER for trauma volume.

| Segment | Strategy sketch |
| --- | --- |
| Hero (~top few %) | Majority of budget; prevent stock-outs |
| Long tail | Lean ops; differentiation, not equal ads |
| Seasonal | Calendar-aligned inventory and campaigns |
| Discontinuation candidate | Chronic laggards after diagnosis |

**Cumulative revenue curve:** Rank SKUs by revenue contribution; find inflection where extra SKUs add little — guides pruning vs expansion.

Example allocation shift: 60% budget to heroes, 30% to protect long tail, 10% exploratory — vs equal slices that cause missed demand on bestsellers.

**Gotcha:** Long-tail SKUs can be 40–60% of SKU count but tiny revenue share — they need different playbooks, not hero treatment.

## Quick recall
**Q:** Fair placement metric? **A:** CTR = clicks / impressions.
**Q:** Cannibalisation check? **A:** Featured SKU up but category nearly flat → redirection not growth.
**Q:** Holdout purpose? **A:** Permanent no-placement visitors estimate natural demand.
**Q:** Digital shelf components? **A:** Image, title, ratings, price/stock as one conversion unit.
**Q:** When use SPLY? **A:** Highly seasonal categories; avoid MoM panic.
**Q:** Hero vs uniform budget? **A:** Concentrate on SKUs that drive majority revenue.

## One-line summary
Merchandising analytics normalises placement CTR, proves incremental lift with tests and holdouts, keeps the digital shelf competitive, interprets categories with SPLY seasonality, and concentrates spend on hero SKUs instead of spreading it uniformly.


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-H-E-L-F** (Digital Shelf & Merchandising)
- **S**lot & Placement — normalize **CTR** by position (slot 1 always beats slot 10)
- **H**oldout & Incrementality — prove lift with **A/B tests or holdouts**, not raw attribution
- **E**lasticity & Price — track competitor price index and stockouts
- **L**ook-back with **SPLY** — compare **Same Period Last Year** for seasonal categories
- **F**ocus on Heroes — concentrate budget on top-performing SKUs, not uniform spread

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Placement CTR** | **Position Bias Tax** | Always normalize CTR by slot position before declaring a banner "winner." |
| **Attribution** | **Lift > Last-Click** | Merchandising gets over-credited by last-click; use **holdout groups** to measure true incremental sales. |
| **Seasonality** | **SPLY > MoM** | In seasonal categories (festive, winter), **Same Period Last Year** prevents false MoM panic. |
| **Portfolio Split** | **Feed the Heroes** | Concentrate promo & ad spend on **Hero SKUs**; cut or bundle the tail. |
