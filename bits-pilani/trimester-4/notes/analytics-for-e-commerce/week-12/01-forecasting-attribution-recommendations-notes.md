# Week 12: Forecasting, Attribution, and Recommendations

## What you will learn
- Why demand forecasting is grounded estimation, not executive gut feel.
- How simple methods, MAPE, bias, and forecast value added decide model complexity.
- How to separate genuine seasonality from one-off events when planning peaks.
- How single-touch and multi-touch attribution change budget stories.
- How collaborative and content-based recommenders complement each other, including cold start.

## Demand forecasting foundations
**Simple idea:** Every purchase order bets on future demand; data shrinks the bet to a range you can afford to be wrong within.

**Analogy:** Packing for a trip using last three winters' weather instead of "it felt cold recently."

- Intuition often misjudges both magnitude and timing (for example assuming flat 2x demand for four weeks when history shows 40% lift in the first two weeks only).
- Forecasts behave as distributions: point estimate plus plausible band balances stock-out risk against carrying cost.
- Forecast Value Added (FVA): a complex model must beat a simple baseline by more than it costs to build, run, and retrain.

| Failure mode | Consequence |
| --- | --- |
| Over-forecast | Excess inventory, markdowns |
| Under-forecast | Stock-outs, lost share |
| Wrong timing | Capital trapped in wrong weeks |

**Gotcha:** Accuracy alone does not justify complexity if a four-week moving average already meets the operational tolerance.

## Simple methods and accuracy
**Simple idea:** Smooth noisy weekly demand, measure error as a percentage of reality, then add sophistication only when needed.

**Analogy:** A speedometer average over five seconds before buying a laser gyroscope.

- Methods: simple moving average, weighted moving average, exponential smoothing.
- MAPE: mean absolute percentage error versus actuals; enables cross-SKU comparison.
- Bias: signed average error; chronic under-forecast bias is fixable with a constant offset unlike random noise.

**Four-step selection framework**

| Step | Decision |
| --- | --- |
| 1 | Set acceptable MAPE for the business context |
| 2 | Start with simplest applicable method |
| 3 | Evaluate MAPE and bias together |
| 4 | Adopt complex models only if gain exceeds cost |

## Seasonality and peak planning
**Simple idea:** Seasonality repeats across multiple cycles; a one-off spike is an event to explain, not a pattern to scale next year.

**Analogy:** Diwali lights sales recur; a celebrity tweet spike might not.

- Detect recurring peaks with multi-year history; separate preseason, peak, and post-season plays.
- Planning checklist themes from the module: procurement covers surge plus supplier delay; planned clearance avoids post-peak overstock; graduated markdowns recover value; buffers release capital in quiet months.

```mermaid
flowchart LR
  Pre[Pre-season ramp] --> Peak[Peak execution]
  Peak --> Post[Post-season markdown]
  Post --> Quiet[Buffer release]
```

**Gotcha:** Executing only the peak week without preseason staffing and post-mortem guarantees repeat bottlenecks.

## Marketing attribution
**Simple idea:** Attribution models are lenses, not ground truth; each lens has a deliberate blind spot.

**Analogy:** Giving the last runner all credit in a relay; the opener never looks valuable.

| Model family | Credits | Blind spot |
| --- | --- | --- |
| Last click | Final touch | Top-of-funnel discovery |
| First click | Opening touch | Closing nurture |
| Linear / position-based / time-decay | Shared path | Still a modelling choice |

Influencer posts showing zero last-click revenue while appearing on 40% of high-value paths illustrates the gap. Choose the model to match the commercial question (awareness spend versus conversion spend).

**Gotcha:** Switch models with documentation; parallel runs reveal when buyer journeys shift.

## Recommendation systems
**Simple idea:** Match people to catalogue items at scale by similarity of users or similarity of product attributes.

**Analogy:** A bookstore clerk who either knows "readers like you" or "books like this one."

| Approach | Needs | Strength | Weakness |
| --- | --- | --- | --- |
| Collaborative filtering | Interaction history | Serendipity from crowd | Cold start on new SKU or user |
| Content-based filtering | Product attributes | Immediate new item surfacing | Limited novelty |
| Hybrid | Both | Covers gaps | More engineering |

- Interaction matrix is sparse; graphs link customers to products through clicks, views, purchases.
- Cold start: no history for new tent or new user until content features or popularity priors bootstrap exposure.

**AI beyond recommendations:** Automates the same questions the course already taught (forecasting, segmentation, anomaly flags); fundamentals of data quality and metric definition still govern trust.

## Planning for seasonality (operations)
**Simple idea:** Peak week performance is earned in the months before and after, not only in the surge itself.

- Pre-peak: staffing ramps, inbound inventory timing, marketing momentum before demand spikes.
- Post-peak: graduated markdown ladder, clearance of planned seasonal stock, capital release into quiet months.
- Post-mortem reviews update indices and supplier assumptions for the next cycle.

## Choosing an attribution model
**Simple idea:** Match the model to the budget decision you are about to make.

| If you are funding... | Favour lens that... |
| --- | --- |
| Brand awareness | Credits early touches |
| Performance conversion | Credits closers, cautiously |
| Full-funnel mix | Multi-touch with documented weights |

- Skincare influencer partnership appearing worthless under last-click and essential under linear or position-based paths is the canonical cautionary comparison.
- Document model version when executives track quarter-over-quarter marketing ROI.

## Hybrid recommenders in practice
**Simple idea:** Use content features to boot new SKUs, collaborative signals to refine ranking as interactions accumulate.

- Attribute graphs (weight, fabric, use case) place a new tent beside credible neighbours before sales history exists.
- In-store displays and online feeds share the same ranking logic when product master data is consistent.

## Week 12 cheat sheet
| Decision | Guiding question |
| --- | --- |
| Forecast method | Does simple MAPE already pass threshold? |
| Seasonal stock | Repeated across years or one-off event? |
| Attribution change | What blind spot are we willing to accept? |
| Recommender design | Where is cold start blocking revenue? |
| AI investment | Does it scale an existing analytic question? |
| Peak staffing | Did preseason plan cover supplier delay? |


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **F-A-R-M** (Forecasting, Attribution & Recommendations)
- **F**orecasting foundations: Separate **Level, Trend, Seasonality, Noise**; check **MAPE/MAE** and plan for supplier lead times.
- **A**ttribution models: **First-touch, Last-touch, Linear, Time-decay, Data-driven** — every model has a **blind spot**; validate with incrementality.
- **R**ecommendation systems: **Collaborative filtering** (user/item behavior), **Content-based** (item attributes), **Hybrid** (solves **cold start**).
- **M**anage peak seasonality: Distinguish **repeated annual cycles** from **one-off events** before locking in inventory & staffing.

### Catchy Acronyms & Visual Hooks

| Hook | Stands For | Quick Memory Rule |
| :--- | :--- | :--- |
| **L-T-S-N** | **L**evel, **T**rend, **S**easonality, **N**oise | *"Decompose before you forecast"* — never confuse a spike with a trend. |
| **CF vs. CB** | **C**ollaborative vs. **C**ontent-**B**ased | *"People like you"* (CF) vs. *"Items like this"* (CB) — **Hybrid** beats cold start. |
| **F-L-T-D** | **F**irst, **L**ast, **T**ime-decay, **D**ata-driven | *"Pick your blind spot"* — last-touch undervalues top-of-funnel awareness. |
| **Cold Start** | New User / New Item | *"No history = no CF"* — fall back to content attributes or popularity. |
