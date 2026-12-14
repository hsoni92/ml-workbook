# Week 10: Forecasting Sales

> BITS Pilani study notes. For enrolled learners' personal study only.

## What you will learn
- Why forecasts bridge order lead times and uncertain demand.
- How to read level, trend, seasonality and noise before choosing a method.
- How regression, moving averages and exponential smoothing differ.
- How signed errors, MAD, RMSE and MAPE judge models honestly.
- How training and test splits expose overfitting.

## Why forecasting exists
**Simple idea:** You commit inventory weeks or months before customers buy, so you need a calibrated estimate of demand, not a guess from last week's shelf photo.

**Analogy:** Packing for a monsoon trip using only yesterday's sunshine report.

| Failure mode | What happens |
| --- | --- |
| Under-forecast (positive error) | Stock-outs, lost sales, angry customers |
| Over-forecast (negative error) | Tied capital, holding cost, markdowns |

Corporate, category and store-SKU forecasts feed one cascade: forecast, assortment plan, safety stock, purchase orders, store allocation.

```mermaid
flowchart LR
  H[Historical sales] --> P[Pattern read]
  P --> M[Method choice]
  M --> F[Forecast]
  F --> D[Inventory and POs]
  D --> A[Actual sales]
  A --> E[Error diagnosis]
  E --> H
```

**Factor adjustment:** Start from a baseline (for example 5,000 units), multiply tailwinds and headwinds: $5{,}000 \times 1.08 \times 0.95 \times 1.10 \approx 5{,}643$. Never copy last year's number unchanged when promotions, competitors or trends shifted.

**Gotcha:** A forecast is not exact, not static and not a substitute for managerial judgement on cash and capacity.

## Six-stage process
**Simple idea:** Define the decision first, then let the data tell you which family of method fits.

1. Define product, location, horizon and the decision supported.
2. Audit data quality.
3. Decompose or plot: level, trend, seasonality, irregular.
4. Pick qualitative, time-series or causal methods (often hybrid).
5. Generate the estimate.
6. Act, then compare actuals.

Additive decomposition: $\text{sales} = \text{level} + \text{trend} + \text{seasonal} + \text{irregular}$.

## Regression-based forecasting
**Simple idea:** Sales respond to levers you control; regression estimates each lever's effect holding the others fixed.

Simple regression by hand: slope $b_1 = \text{cov}(x,y) / \text{var}(x)$, intercept $b_0 = \bar{y} - b_1 \bar{x}$.

Example: $\hat{y} = 145 - 2.5x$ means each \$1 price rise costs 2.5 units; at $x = 15$, $\hat{y} = 107.5$.

Multiple regression (36 months, price, advertising, promotion): $R^2 \approx 82.5\%$, coefficients price $-15.2$, advertising $+12.85$ per \$100, promotion $+114.7$ units.

**Gotcha:** Association is not causation; extrapolate outside the observed price band at your peril.

## Moving average
**Simple idea:** Average the last $n$ periods so one spike does not dictate the next order.

Three-month example: $(561 + 640 + 725) / 3 = 642$ for January. Slide the window: $(640 + 725 + 710) / 3 \approx 692$ for February; actual 680 gives error $680 - 692 = -12$ (over-forecast).

| Window | Behaviour |
| --- | --- |
| Short (3 months) | Reacts fast, noisier |
| Long (12 months) | Smooth, lags trends |

**Gotcha:** Equal weights cannot track trend or season; method suits fairly stable demand.

## Exponential smoothing
**Simple idea:** Blend the latest actual with the last forecast instead of dropping old months off a cliff.

$$F_{t+1} = \alpha \cdot A_t + (1-\alpha) \cdot F_t$$

With actual 700, prior forecast 650, $\alpha = 0.30$: $F = 665$. After a spike to 750: $\alpha = 0.30 \Rightarrow 691$; $\alpha = 0.70 \Rightarrow 725$.

Choose $\alpha$ by lowest MAPE on held-back validation months (video picks 0.30 among 0.10, 0.30, 0.50, 0.70).

**Analogy:** Bathtub fill: recent water weighs most, but the tub still remembers older levels through $(1-\alpha)$ powers.

## Trend and seasonality together
**Simple idea:** Many categories grow year on year and still spike every December; forecasting from last month alone misses both.

| Pattern | Meaning | Spot it |
| --- | --- | --- |
| Trend | Long-run direction | Multi-year plot, smoothed line |
| Seasonality | Repeats on a fixed calendar | Same month high across years |

Methods either decompose, use seasonal indicators in regression, or smooth trend and seasonal components jointly. Review when the market moves.

## Measuring forecast accuracy
**Simple idea:** Direction of error matters as much as size; raw errors cancel and lie to you.

$e_t = \text{actual}_t - \text{forecast}_t$ (positive = under-forecast).

Errors $-5, +10, -2, +7$: MAD $= 24/4 = 6$; MSE $= 178/4 = 44.5$; RMSE $\approx 6.67$. RMSE above MAD flags occasional large misses.

```mermaid
flowchart TB
  S[Signed errors] --> M[MAD / RMSE / MAPE]
  M --> R[Residual plot]
  R --> C[Pick model by operating cost]
```

Compare models on the same horizon; plot residuals. Summer under-forecast of 15 units can hide inside similar MAD averages.

## Improving accuracy
**Simple idea:** Fit on training data, judge on a hidden test window; investigate large errors before letting software refit blindly.

| Error pattern | Likely missing piece |
| --- | --- |
| Persistent bias | Level or driver omitted |
| Calendar cycle in residuals | Seasonality |
| Growing error variance | Unstable demand |

Four root causes for spikes: data error, one-time event, structural shift, omitted variable (add promotion dummies to regression for recurring promo weeks).

Governance: track weekly, re-estimate quarterly for patterns, immediate review when competitors open or close.

## Week 10 cheat sheet
| Pitfall | Fix |
| --- | --- |
| Last year as forecast | Baseline plus factor adjustment |
| One average error metric | Signed errors plus MAD, RMSE, MAPE and plots |
| Perfect in-sample fit | Test set and overfitting check |
| Moving average on seasonal SKU | Decomposition or seasonal method |
| Fixed $\alpha$ by gut | Validate with MAPE on held-back year |


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **F-O-R-E-C-A-S-T**
- **F**rame the **6** stages — Objective $\rightarrow$ Data $\rightarrow$ Explore $\rightarrow$ Model $\rightarrow$ Validate $\rightarrow$ Deploy
- **O**bserve **T**rend & **S**easonality — Decompose series before choosing a model
- **R**egression for **C**ausal **D**rivers — Use dummy variables for seasonality/promotions
- **E**xponential **S**moothing ($\alpha$) — High $\alpha$ reacts fast to recent shifts; low $\alpha$ smooths noise
- **C**ompare **M**oving **A**verage — Simple equal weights; lags behind strong trends
- **A**ccuracy **M**etrics — **MAE**, **MSE**, **RMSE**, **MAPE** (always check on *holdout/test* data)
- **S**easonal **H**olt-**W**inters — Level + Trend + Seasonality ($\alpha, \beta, \gamma$)
- **T**rack & **U**pdate — Forecasts are living numbers; re-calibrate as new actuals arrive

### Catchy Acronyms & Visual Hooks

| Concept | Mnemonic / Hook | Quick Meaning |
|---|---|---|
| **Smoothing $\alpha$** | **H**igh $\alpha$ = **H**yper, **L**ow $\alpha$ = **L**azy | $\alpha \to 1$ chases latest point; $\alpha \to 0$ remembers long history |
| **Error Metrics** | **M**AE (avg abs), **R**MSE (penalises big errors), **M**APE (%) | Use **MAPE** to compare across different SKU scales |
| **Holt-Winters** | **L-T-S** ($\alpha$-$\beta$-$\gamma$) | **L**evel ($\alpha$), **T**rend ($\beta$), **S**easonality ($\gamma$) |
| **Golden Rule** | *Never evaluate on training data alone* | Always test forecast accuracy on an out-of-sample holdout period |
