<!-- exam-notes-nav -->
[← Previous: Week 09](../week-09/exam-notes.md) | [Course Home](../README.md) | [Next: Week 11 →](../week-11/exam-notes.md)

---

# Week 10 — Forecasting Sales (Exam Notes)

> **Exam lens:** define the forecast decision, recognise the demand pattern, choose a suitable method, calculate and interpret error.

---

## 🎯 What you must be able to do
- Explain why forecasts are needed and match forecast level to decision.
- Distinguish level, trend, seasonality and irregular variation.
- Calculate regression, moving-average and exponential-smoothing forecasts.
- Calculate and interpret MAD, MSE, RMSE and MAPE.

---

## 🧠 Core concepts

### Forecasting process
1. Define product/SKU, store/channel, horizon and decision.
2. Collect and validate relevant history.
3. Plot and identify demand pattern.
4. Select method and assumptions.
5. Generate forecast and uncertainty range.
6. Compare with actuals, diagnose errors and update.

Forecast level should match the decision: corporate/category forecasts guide budgets; SKU-store forecasts guide replenishment.

### Demand components
- **Level:** baseline.
- **Trend:** persistent upward/downward movement.
- **Seasonality:** repeating calendar pattern.
- **Irregular:** unpredictable noise/events.

$$
Sales = Level + Trend + Seasonal + Irregular
$$

(Use multiplicative decomposition if the course/question specifies percentage seasonal effects.)

### Methods
**Factor adjustment:** start with baseline and apply quantified drivers (promotion, competitor, trend, weather). Compound sequential percentages when effects are sequential:

$$
Forecast = Baseline\times(1+f_1)\times(1+f_2)\times...
$$

**Regression:** explain sales using predictors such as price, advertising and promotion:

$$
\hat{Y}=b_0+b_1X_1+...+b_kX_k
$$

Interpret each coefficient holding other included variables constant. Association does not guarantee causation; avoid extrapolating far beyond observed data.

**Moving average:**

$$
F_{t+1}=\frac{A_t+A_{t-1}+...+A_{t-n+1}}{n}
$$

Smooths noise but lags when trend changes.

**Exponential smoothing:**

$$
F_{t+1}=\alpha A_t+(1-\alpha)F_t,\quad 0<\alpha<1
$$

Higher alpha reacts faster; lower alpha smooths more.

### Forecast errors
Define error as **Actual − Forecast** (unless the question states another convention). Positive = under-forecast; negative = over-forecast.

| Metric | Formula | Meaning |
|---|---|---|
| MAD | $\frac{\sum \lvert\text{Actual}-\text{Forecast}\rvert}{n}$ | Average absolute miss in units |
| MSE | $\frac{\sum (\text{Actual}-\text{Forecast})^2}{n}$ | Penalises large errors |
| RMSE | $\sqrt{\frac{\sum (\text{Actual}-\text{Forecast})^2}{n}}$ | Error in original units |
| MAPE | $\frac{1}{n}\sum\left\lvert\frac{\text{Actual}-\text{Forecast}}{\text{Actual}}\right\rvert\times100\%$ | Average percentage miss |

MAPE is undefined/unstable when actuals are zero or near zero. Always inspect bias/sign as well as error size.

---

## 🧮 Worked calculations

**Moving average:** last three months = 561, 640, 725. Forecast = (561+640+725)/3 = 642 units.

**Exponential smoothing:** actual=700, previous forecast=650, α=0.30:
(F_{next}=0.30(700)+0.70(650)=665).

**Factor adjustment:** baseline 5,000; promotion +8%, competitor −5%, trend +10%:
5,000×1.08×0.95×1.10 = 5,643 (approximately). Explain that sequential effects compound.

---

## 📝 Practice prompts

*Try each scenario from memory before checking the model answers.*
1. Select a forecast method for stable, trending and seasonal demand.
2. Calculate a moving average or exponential smoothing forecast.
3. Explain the meaning of negative forecast error.
4. Compare two models using MAD/MAPE and residual patterns.

---

## ✅ Model answers

1. **Method choice:** moving average for relatively stable/noisy demand; exponential smoothing when recent observations should receive more weight; trend/seasonal decomposition for repeating patterns; regression when causal/explanatory drivers are available. Match method to data and decision.
2. **Calculation:** show the window or alpha and substitute values. State units and horizon; explain whether the method smooths or reacts to recent change.
3. **Negative error:** under Actual−Forecast, a negative error means forecast exceeded actual demand (over-forecast), risking excess stock and markdowns.
4. **Model comparison:** compare error on the same holdout periods and scale; lower MAD/RMSE/MAPE may indicate better accuracy, but inspect bias and residual plots. A model that systematically under-forecasts can still create stock-outs despite a moderate average error.

---

## ⚠️ Common traps
- Forecast is an estimate, not a guarantee.
- A moving average lags rapid changes.
- Do not compare error metrics across different units/time windows.
- MAPE can fail with zero actuals.
- Regression outside the observed range is risky.

---

## 🔁 Quick recall

*Cover the answers and retrieve the key idea or formula first.*
- Demand = level + trend + seasonality + irregular.
- Moving average = mean of last n actuals.
- Smoothing = α×actual + (1−α)×old forecast.
- Error convention here = actual − forecast.

---

[← Previous: Week 09](../week-09/exam-notes.md) | [Course Home](../README.md) | [Next: Week 11 →](../week-11/exam-notes.md)
<!-- /exam-notes-nav -->
