# Week 10: Forecasting Sales

> BITS Pilani study notes. For enrolled learners' personal study only.

## Where this fits

A retailer has to commit money to stock weeks or months before a single customer walks in. Week 9 (retail analytics and resource allocation) dealt with how to spread limited money, space and effort across products and stores. That raises a question it could not answer: how much demand should each allocation be built for? This week answers it. A **sales forecast** is a reasoned estimate of how much will sell over a chosen period, and the whole week is about producing one, choosing a method that suits the data, and then checking honestly how wrong it was.

The running thread is a drone retailer that must decide what to order for the coming quarter. The same business appears in each part: first it decides what question the forecast must answer (Part 1), then it builds the forecast with three methods (Part 2), then it asks how good the forecast really is and how to improve it (Part 3). Week 11 (retail pricing analytics) builds on this: once you can estimate demand, you can study how demand responds to price and pick the most profitable price.

## What you will learn

- Explain why retailers need forecasts and set out the six-stage forecasting process.
- Read a sales history in terms of level, trend, seasonality and irregular movement before choosing a method.
- Apply regression, a moving average and exponential smoothing to small numerical problems.
- Judge forecasts with signed error, MAD, MSE, RMSE and MAPE, and read a residual plot.
- Use a training/test split to detect overfitting and trace large errors to their cause.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Sales forecast | Estimate of demand over a stated period | Units of thermal drones to sell next quarter |
| Lead time | Delay between ordering goods and having them on the shelf | Weeks or months to make and ship |
| Level | Baseline volume that sales hover around | About 640 units a month |
| Trend | Long-term direction of sales (up, down, flat) | Business adoption climbing year after year |
| Seasonality | A pattern that repeats at a fixed calendar interval | Spring spike every 12 months |
| Irregular | Unpredictable one-off movement | A viral social media mention |
| Time series method | Projects past sales forward | Moving average |
| Causal method | Explains sales through drivers such as price | Regression on price and advertising |
| Qualitative method | Forecast from judgement, not data | Expert opinion, Delphi method (experts answer in rounds), surveys |
| Forecast error | Actual minus forecast | 680 - 692 = -12 |
| MAD | Mean absolute deviation: average size of a miss | 6 units |
| MAPE | Mean absolute percentage error | Average of (error / actual) as a percentage |
| Training / test set | Data used to fit a model / data held back to judge it | Fit on 2023-2025, test on 2026 |
| Overfitting | Model fits the past closely but fails on new data | Low training error, high test error |

## Part 1: What a forecast is and how to start one

### Why the retailer needs one

Suppose the drone retailer's showroom has agricultural survey drones sold out just as harvest begins, while heavy cinematic models sit unsold. Its own purchase logs already showed the pattern: agricultural demand spikes at harvest and cinematic demand stays flat all year. Nobody turned that history into an estimate of coming demand, so the orders were wrong.

The cause is the gap between ordering and selling. Goods take weeks or months to make and ship, so capital is committed today for sales that happen later. The two ways of getting it wrong are different:

| Failure | Sign of error | What happens |
| --- | --- | --- |
| Order too little (under-forecast) | Actual is above forecast | Stock-outs, missed revenue, unhappy customers |
| Order too much (over-forecast) | Actual is below forecast | Capital tied up, holding cost, markdowns |

### Levels of forecast and the decision cascade

The level of the forecast should match the decision. A corporate forecast (total revenue) guides how capital is allocated. A department or category forecast sets merchandise buying budgets. A product-at-a-store forecast drives weekly replenishment. Choosing the level trades computing effort against how directly the forecast supports a local decision.

A forecast also sets off a chain of decisions, and an error at the top travels down the whole chain:

```mermaid
flowchart LR
  F[Category forecast] --> A[Assortment plan]
  A --> S[Target inventory and safety stock]
  S --> P[Purchase orders]
  P --> L[Allocation across stores]
```

### Four demand patterns and the factor adjustment

Before forecasting, look at what the history is doing. Demand is usually one of: stable (steady around a constant mean), trending (continuous growth or decline), seasonal (predictable calendar spikes such as winter apparel), or changing (a structural shift as consumer preferences move). Spotting the pattern picks a sensible baseline model.

The tempting shortcut is to assume next period equals last year. That repeats conditions that may no longer exist. History is a baseline, not a forecast. The **factor adjustment** method moves the baseline up or down for forces you can put numbers on. Internal factors are in the retailer's control (price, promotions, assortment, store expansion). External factors are not (competitors, the economy, consumer trends, weather). Add tailwinds, subtract headwinds, and keep an explicit buffer for uncertainty.

Worked example (a fashion retailer forecasting first-quarter dress sales). The three-year average gives a baseline of 5,000 units. Three drivers are expected: a 15% discount promotion lifts sales 8%, a new local competitor cuts 5%, and a mini-dress trend adds 10%. Compounding them:

1. After the promotion: $5{,}000 \times 1.08 = 5{,}400$
2. After the competitor: $5{,}400 \times 0.95 = 5{,}130$
3. After the trend: $5{,}130 \times 1.10 = 5{,}643$

So the forecast is about 5,643 units. (The lecture states 5,588; the multiplication gives 5,643. Adding the three percentages instead gives $5{,}000 \times 1.13 = 5{,}650$, which is not the compounding method.)

Three misconceptions to drop: a forecast is not exact (it is a risk-calibrated estimate), not static (update it as point-of-sale data arrive), and not a replacement for managerial judgement about cash and capacity.

That covers what a forecast is. The next question is how to build one in an orderly way.

### The six-stage process

Forecasting starts with a precisely stated problem, not a request for "a sales number". The six stages are:

1. Define the business problem.
2. Examine data quality and completeness.
3. Recognise patterns.
4. Select a technique.
5. Generate the numerical estimate.
6. Execute the retail decision (and later compare actual sales).

A problem definition names four things: the product or stock keeping unit (SKU), the store or channel, the horizon (daily, weekly, monthly) and the decision it supports. Weekly replenishment for an established store needs a different lens from an annual category budget. A concrete decision might be: order 500 units of a seasonal product, or play safe with 200? Too much traps capital in markdowns; too little loses goodwill and sales.

### Reading the history: four components

A 24-month record can look noisy, but it usually has distinct parts. In the **additive model** they combine as:

$$\text{sales} = \text{level} + \text{trend} + \text{seasonal} + \text{irregular}$$

Level is the baseline, trend the long-term direction, seasonality a pattern repeating at regular intervals (every 12 months in the example), and irregular the unpredictable remainder. When sales show clear trend and seasonality, a plain average cannot capture them, so **decomposition** examines the components separately before the forecast is built.

### Choosing a method family

Methods split into qualitative (judgement) and quantitative (numbers). Qualitative methods, such as expert judgement, a jury of executive opinion, surveys or the Delphi method, become essential when a product is new or the market is disrupted, because history is missing or unreliable. Quantitative methods rely on data and are strongest when history is abundant and stable. They divide further:

| Family | Assumes | Methods |
| --- | --- | --- |
| Time series | Future follows past sales patterns | Moving average, exponential smoothing, decomposition |
| Causal | Sales follow external drivers | Single and multiple regression |

A time series method carries past momentum forward; a causal model measures how levers you control change demand. Hybrids that mix statistics with judgement often reach the best accuracy. General guidelines (not rules):

| Situation | Technique to consider |
| --- | --- |
| Limited history, new product, disruption | Expert judgement, Delphi method |
| Stable demand | Moving average or exponential smoothing |
| Clear trend | Trend projection |
| Trend and seasonality | Decomposition methods |
| Price or advertising data available | Regression |

The drone retailer's thermal-camera line shows why. Its 24-month history shows low demand, yet field reports describe a surge of enterprise enquiries and stock is running down. Numbers alone would understate demand, so judgement has to sit alongside them.

With the problem framed and the method family chosen, Part 2 looks at three methods in turn.

## Part 2: Three ways to build the forecast

### Regression: sales explained by price, advertising and promotion

Sometimes sales swing because of things the retailer controls. The drone retailer's sensor sales spike after digital advertising pushes and bundle price cuts, which past totals alone cannot show. **Regression** estimates how a dependent variable (monthly sales) moves with one or more explanatory variables. With one it is simple linear regression, with two or more, multiple regression. Ordinary least squares picks the straight line that minimises the sum of squared gaps between observed sales and the line.

Simple example. Five months of price $x$ and sales $y$: (12, 115), (14, 110), (16, 105), (18, 100), (20, 95). The lecture's text misaligns the pairs, but the stated means and slope fit these.

1. Mean price: $(12+14+16+18+20)/5 = 16$. Mean sales: $(115+110+105+100+95)/5 = 105$.
2. Price deviations: -4, -2, 0, 2, 4. Sales deviations: 10, 5, 0, -5, -10.
3. Covariance numerator: $(-4)(10) + (-2)(5) + 0 + (2)(-5) + (4)(-10) = -100$. Variance numerator: $16 + 4 + 0 + 4 + 16 = 40$.
4. Slope: $b_1 = \text{cov}(x,y)/\text{var}(x) = -100/40 = -2.5$.
5. Intercept: $b_0 = \bar{y} - b_1\bar{x} = 105 - (-2.5)(16) = 145$.

So $\hat{y} = 145 - 2.5x$. The slope is the useful number: each \$1 price rise lowers sales by 2.5 units, other things equal. The intercept 145 is predicted sales at a price of zero, outside any real range, so it only anchors the line. A planned price of \$15 gives $145 - 2.5 \times 15 = 107.5$ units. (All five points lie exactly on the line, which is a teaching simplification; real data scatter.)

Multiple regression is done in Excel with the Data Analysis ToolPak (Regression): Input Y range is the sales column, Input X range is the price, advertising and promotion columns together, tick Labels and choose an output location. The example uses 36 months (January 2023 to December 2025) for a household essentials category, with advertising in hundreds of dollars and promotion coded 1 or 0.

| Output | Value | Reading |
| --- | --- | --- |
| R square | 82.5% | Share of sales variation the three factors explain together |
| Adjusted R square | 80.8% | Same, penalised for the number of variables |
| Price | -15.2 | Units lost per \$1 rise, other factors held constant |
| Advertising | +12.85 | Units gained per \$100 of advertising |
| Promotion | +114.7 | Extra units in a promotion month |
| p values | All well below 0.05 | Relationships are statistically reliable |

Check on adjusted R square with 36 observations and 3 variables: $1 - (1 - 0.825) \times \frac{35}{32} = 1 - 0.175 \times 1.09375 = 0.8086$, which matches 80.8%.

To forecast, substitute planned values. For next month with price \$14, advertising \$1,500 (15 hundreds) and a promotion, the three terms contribute $-15.2 \times 14 + 12.85 \times 15 + 114.7 = -212.8 + 192.75 + 114.7 = 94.65$ units to the intercept. The intercept is not given, so the total is not quoted.

Care is needed. A regression shows association, not guaranteed cause. If prices in the data ran from \$11 to \$17, a forecast at \$25 is an extrapolation and may be unreliable. Competitors, tastes and the economy can shift the relationships, so track errors and re-estimate.

Regression needs drivers. When only the sales history is available, smoothing methods come next.

### Moving average: averaging out the noise

Suppose a line of propellers sold 561, 640 and 725 units in October, November and December. A big bulk order may have caused the December peak, so forecasting January from December alone risks over-stocking on a temporary surge. A **simple moving average** is the mean of the last $n$ periods, each weighted $1/n$.

January forecast (three-month window):

$$\frac{561 + 640 + 725}{3} = \frac{1{,}926}{3} = 642$$

January actual turns out to be 710. The window slides forward: October drops out and January comes in. February forecast:

$$\frac{640 + 725 + 710}{3} = \frac{2{,}075}{3} \approx 692$$

(The lecture prints January as 710 and, once, as 720; 710 matches the stated sum of 2,075.) February actual is 680, so the error is $680 - 692 = -12$ units. A negative error means the forecast was above demand, a slight over-forecast. In Excel, `AVERAGE(C2:C4)` copied down becomes `C3:C5`, and so on, which keeps a three-month window.

The window size is a trade-off between responsiveness and smoothness:

| Window | Behaviour |
| --- | --- |
| Short (3 months) | Reacts fast to change, but noisier |
| Long (12 months) | Smoother, but slow to react to sudden change |

Because every month in the window has equal weight, the method cannot capture a trend or a November-December seasonal spike, it lags recurring patterns, and it ignores drivers such as price or campaigns. It suits fairly stable demand, such as routine replenishment of mature products.

The fixed window has a flaw: it treats three-month-old data exactly like last week's and then forgets month one completely. Exponential smoothing fixes that.

### Exponential smoothing: memory that fades

For the rising rapid-charger stations, a three-month average lags the surge. **Exponential smoothing** blends the latest actual with the previous forecast, using a smoothing constant $\alpha$ between 0 and 1:

$$F_{t+1} = \alpha \cdot A_t + (1-\alpha) \cdot F_t$$

The two weights add to 100%. A higher $\alpha$ makes the forecast react fast to recent sales; a lower $\alpha$ smooths and leans on the earlier forecast.

Worked example. Actual 700, previous forecast 650, $\alpha = 0.30$:

$$0.30 \times 700 + 0.70 \times 650 = 210 + 455 = 665$$

Next, sales spike to 750. With the forecast now 665:

- $\alpha = 0.30$: $0.30 \times 750 + 0.70 \times 665 = 225 + 465.5 = 690.5 \approx 691$
- $\alpha = 0.70$: $0.70 \times 750 + 0.30 \times 665 = 525 + 199.5 = 724.5 \approx 725$

A common belief is that smoothing forgets the distant past. It does not. Unrolling the equation, an actual from $k$ periods back carries weight $\alpha(1-\alpha)^k$. With $\alpha = 0.30$ the weights run 0.30, 0.21, 0.147 and so on: they fade but never reach zero.

How to choose $\alpha$: in a spreadsheet, fit on 2023-2025 data and hold 2026 back. Set the first forecast equal to the first actual and apply the formula period by period. Score each candidate on the held-back months with MAPE (absolute error divided by actual, for each month, averaged over the year). The lecture compared 0.10, 0.30, 0.50 and 0.70 and found 0.30 gave the lowest validation MAPE (the individual MAPE values are not given).

| | Moving average | Exponential smoothing |
| --- | --- | --- |
| Memory | Fixed window, then drops data | All history, fading weights |
| Weights | Equal inside window | Highest on the newest |
| Forecast path | Step-like jumps | Smooth and continuous |

Both suit data without a strong explicit trend. For data with both trend and season, see the next section.

### Trend and seasonality together

The planner who forecasts only from last month's sales misses two things at once. Commercial drone sales soar every spring as infrastructure inspections begin (seasonality), and business adoption is also climbing steadily (trend). Seasonal peaks need surges of stock, and long-term growth needs structural replenishment.

A **trend** is the longer-term direction of sales, not the change between two months, and it need not be a straight line. **Seasonality** recurs at a regular, known interval (within a year, quarter or week), driven by weather, holidays or routines. Unlike a trend, it repeats over a fixed horizon.

How to spot them: plot several years of sales; if each December beats its neighbours year after year, that is seasonality. Moving averages make the trend visible, and comparing the same period across years shows the season. Seasonality can be additive (adds a fixed amount) or proportional (scales sales by a percentage); decide which suits the category. Methods carry both forward in different ways: estimate trend and seasonal factors separately and combine them, use a regression with period indicators, or use smoothing that updates both components. The results set inventory targets, staffing and peak preparation, and need review as the market changes.

With forecasts in hand, Part 3 asks how far to trust them.

## Part 3: Measuring and improving accuracy

### Error has a sign and a size

Consider two forecasts of 100 units. Retailer A sells 85 (15 unsold), retailer B sells 115 (15 sales missed). Both missed by 15, but the damage differs. Forecast error in period $t$ is:

$$e_t = A_t - F_t$$

Positive error (under-forecast) depletes safety stock and causes stock-outs, back orders and lost revenue. Negative error (over-forecast) causes pile-ups, holding costs and markdowns. Raw errors also cancel: an under-forecast of 10 followed by an over-forecast of 10 sums to zero though the store had both a stock-out and excess stock. So errors are made absolute, squared or expressed as percentages before averaging.

### The four metrics, step by step

Four weekly errors: -5, +10, -2, +7.

| Week | Error | Absolute | Squared |
| --- | --- | --- | --- |
| 1 | -5 | 5 | 25 |
| 2 | +10 | 10 | 100 |
| 3 | -2 | 2 | 4 |
| 4 | +7 | 7 | 49 |
| Total | +10 | 24 | 178 |

(The lecture prints one square as 104; it recomputes to 100.)

- **MAD** (mean absolute deviation): $24/4 = 6$ units. Direct, in original units.
- **MSE** (mean squared error): $178/4 = 44.5$. Squaring heavily penalises large misses (the 10 dominates) but the units are squared.
- **RMSE** (root mean squared error): $\sqrt{44.5} \approx 6.67$ units. Restores the units and keeps the outlier sensitivity.
- **MAPE**: each absolute error divided by actual demand, averaged, as a percentage. The lecture quotes 5.7% for its example without the actuals. A small case from Part 2: the moving-average miss was 12 on actual 680, so $12/680 = 1.76\%$ for that month.

RMSE (6.67) is above MAD (6) whenever error sizes vary, so a gap between them signals occasional large misses. MAPE is a percentage, so it compares products of different scale, where a 10-unit miss on a high-volume item is not like one on a niche item.

### Comparing two models, and why plots matter

Over 12 validation weeks:

| Model | MAD | RMSE | MAPE |
| --- | --- | --- | --- |
| A: simple moving average | 8 units | 11.2 units | 6.5% |
| B: exponential smoothing | 7 units | 9.8 units | 5.8% |

B wins on every number. But the **residual plot** (errors over time) showed model A under-forecast by more than 15 units in the summer peak weeks, a seasonal bias the averages hid, while B's errors were random and tight around zero. Errors should look like random noise, not a structural pattern.

If metrics disagree, let the cost structure decide: where stock-outs bring severe penalties or lost loyalty, RMSE (which punishes big misses) should decide; where holding cost dominates and small errors are harmless, MAD can guide.

```mermaid
flowchart TB
  S[Signed errors by period] --> M[MAD, RMSE, MAPE]
  M --> R[Residual plot over time]
  R --> C[Choose by operating cost]
```

### Testing on unseen data

A model that fits past sales almost perfectly can still fail next quarter. Fitting the past only proves the model learned the past. So split the data: the **training set** estimates the parameters, and the **test set** is held back. Forecast only the test window; the out-of-sample error (actual minus forecast) is the honest measure. Very low training error with high test error means **overfitting**: the model memorised noise and not the real drivers. Aim to shrink the gap, not to maximise historical fit.

### Reading error patterns and finding root causes

| Error pattern | What it signals |
| --- | --- |
| Random around zero | Unavoidable uncertainty |
| Persistent bias (one side of zero) | Constant over- or under-prediction; a level or driver missing |
| Cycle that follows the calendar | Missed seasonality |
| Errors growing in size | Variance expansion, unstable demand |

A large error should be investigated, not discarded or refitted automatically. There are four root causes, each with a different response:

| Root cause | Response |
| --- | --- |
| Data recording error | Correct the data |
| Exceptional one-time event | Document it; do not distort the model |
| Structural market shift | Keep the statistical baseline, add managerial judgement |
| Omitted explanatory variable | Re-estimate the model with the driver |

Example: in week 15 actual sales were 2,000 against a forecast of 800, an error of $2{,}000 - 800 = +1{,}200$. If it came from an unplanned social media mention, it is a one-off, documented without changing the core parameters. If promotion weeks keep causing under-prediction, add a promotion indicator to the regression, which captures the driver and removes the bias. If a competitor opens or closes nearby (the drone store's sales soared after a rival closed), history loses relevance, and expert judgement adjusts the baseline.

Governance keeps this going. Compare exponential smoothing, causal regression and machine learning on the same test horizon with the same metrics and choose on out-of-sample consistency and lower error variance. Track errors weekly against thresholds, re-estimate quarterly for recurring patterns, and review isolated shifts immediately.

## How the pieces connect

Part 1 defines the decision and reads the pattern in the history. Part 2 picks a method to match that pattern: regression when drivers are known, moving average for stable demand, exponential smoothing when recent sales matter more, and a trend-and-season method when both patterns are present. Part 3 measures the result on unseen data, diagnoses the errors, and feeds what it learns back into Part 1. The loop never ends because markets change. Week 11 takes the demand estimate and asks what price to charge.

## Common mistakes

- Using last year's sales unchanged as the forecast; use a baseline plus factor adjustment.
- Treating a forecast as exact or fixed, or as a replacement for judgement.
- Using a moving average on a trending or seasonal product.
- Reading regression as proof of cause, or forecasting outside the observed range.
- Picking $\alpha$ by gut; validate it on held-back data with MAPE.
- Summing raw errors or trusting one average metric; use signed errors, MAD, RMSE, MAPE and a residual plot.
- Judging a model by its fit to the past; use a test set.
- Letting software discard or refit after a large error before finding the cause.

## Quick recall

**Q1.** Baseline 5,000; promotion +8%, competitor -5%, trend +10%. Forecast?
**A.** $5{,}000 \times 1.08 \times 0.95 \times 1.10 = 5{,}643$ units.

**Q2.** With $\hat{y} = 145 - 2.5x$, forecast at \$15 and explain the slope.
**A.** 107.5 units. Each \$1 rise in price lowers sales by 2.5 units, other things unchanged.

**Q3.** Sales 561, 640, 725, then 710. Forecasts for January and February?
**A.** 642 and about 692.

**Q4.** Actual 700, forecast 650, $\alpha = 0.30$. Next forecast?
**A.** 665 units.

**Q5.** Errors -5, +10, -2, +7. MAD and RMSE?
**A.** 6 and about 6.67; the gap shows large misses.

**Q6.** A model fits the past almost perfectly but misses next quarter. Why, and what is the safeguard?
**A.** Overfitting; evaluate on a hidden test set.

## One-line summary

Define the decision, read level, trend and seasonality, match the method to the data, then test the forecast on unseen data and keep reviewing its errors, because no single technique fits every product and judgement stays part of the process.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **F-O-R-E-C-A-S-T**
- **F**rame the 6 stages: problem, data check, patterns, technique, estimate, decision
- **O**bserve level, trend, seasonality and irregular before choosing a model
- **R**egression for causal drivers (price, advertising, promotion indicator)
- **E**xponential smoothing: high $\alpha$ reacts fast, low $\alpha$ smooths
- **C**ompare moving average: equal weights, lags trends
- **A**ccuracy metrics: signed error, MAD, MSE, RMSE, MAPE, checked on test data
- **S**plit training from test data to catch overfitting
- **T**rack and update: weekly tracking, quarterly re-estimation, immediate review of shifts

### Catchy hooks

| Concept | Hook | Quick meaning |
| --- | --- | --- |
| Smoothing $\alpha$ | High $\alpha$ = Hyper, Low $\alpha$ = Lazy | $\alpha \to 1$ chases the latest point; $\alpha \to 0$ remembers history |
| Error sign | Actual minus forecast; positive = Under (stock-out) | Negative = Over (excess stock) |
| Metrics | MAD = average miss, RMSE = punishes big misses, MAPE = percentage | Use MAPE to compare across scales |
| Four root causes | D-E-S-O: Data, Event, Shift, Omitted variable | Each has its own fix |
| Golden rule | Never judge a model on training data alone | Always test out of sample |
