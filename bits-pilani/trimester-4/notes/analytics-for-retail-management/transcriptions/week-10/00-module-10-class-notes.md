# Module 10: Forecasting Sales

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTING ORIENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Introduction to Sales Forecasting
  - **1.** Introduction to sales forecasting
  - **2.** The sales forecasting process and techniques
- **Part B.** Lesson 2 · Forecasting Techniques
  - **3.** Regression-based sales forecasting
  - **4.** Moving average forecasting
  - **5.** Exponential smoothing forecasting
  - **6.** Trend and seasonality forecasting
- **Part C.** Lesson 3 · Improving Forecast Accuracy
  - **7.** Measuring and evaluating forecast accuracy
  - **8.** Improving forecast accuracy
CONSOLID AT ION
Module summary, by learning objective
Concept map, glossary and self-check
This module introduces sales forecasting and its role in retail decision-making. It covers key forecasting
techniques, sales patterns and methods for evaluating and improving forecast accuracy.
The Introduction names four things to understand about sales behaviour: how sales volume changes over time,
which patterns such as trends and seasonal spikes can be found in historical data, how to choose the right
forecasting method for a given business scenario and what forecast errors teach us about refining a model. No
one can predict the future with certainty, but historical sales give valuable clues. The Module Summary adds that
a forecasting model is only as good as its ongoing performance in production: forecasts must be benchmarked
against realised sales, large or unexpected errors investigated at once and the models reassessed as markets,
consumers and competitors change. Accurate and robust forecasts then let retail leaders make better-informed,
more profitable decisions.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Explain the sales forecasting process and identify patterns in sales data.
  - **2.** Apply key forecasting techniques to retail sales data.
  - **3.** Evaluate and improve forecast accuracy.
Three Ideas the Module Keeps Returning To
IDEA 1 IDEA 2 IDEA 3
Know the Pattern First                        Match Method to Data                           Keep Testing the Forecast
Level, trend, seasonality and noise         No single technique fits every product:       Measure errors, test on unseen data and
decide which method can work.              use the data and the drivers you have.            review as the market moves.
Topic Map
Topic            What it covers                                                                                 Lesson       Serves
  - **1.** The ordering dilemma; levels of forecast; the decision cascade; demand patterns; the           1            LO 1
factor adjustment example
  - **2.** The six-stage process; problem definition; level, trend, seasonality and irregular;            1            LO 1
qualitative and quantitative methods
  - **3.** Simple regression by hand; multiple regression in Excel; reading the output; limits            2            LO 2
  - **4.** The simple moving average; the sliding window; window size; limits and uses                    2            LO 2
  - **5.** The smoothing equation; the constant alpha; choosing alpha by MAPE; against moving             2            LO 2
averages
  - **6.** Trend and seasonality; spotting them; decomposition; how methods carry them                    2            LO 1, 2
forward
  - **7.** Signed error; MAD, MSE, RMSE and MAPE; comparing models; residual plots                        3            LO 3
  - **8.** Training and test sets; overfitting; error patterns; root causes; continuous review            3            LO 3
Beyond the Videos
Activity                              What it involves                                                             Time
Practice quizzes                      Short quizzes after each lesson video                                        2–5 mins
each
Reading 1 (Lesson 1)                  What is sales forecasting? (IBM)                                             5–6 mins
Reading 2 (Lesson 2)                  How to Get Started with Time-Series Forecasting (Analytics Magazine)         5–6 mins
Reading 3 (Lesson 3)                  Retail forecasting: Research and practice (ScienceDirect)                    5–6 mins
Excel in class                        Worked examples discussed live for regression-based forecasting,             —
moving averages and exponential smoothing
Experiential learning lab             To be confirmed                                                              —
Discussion prompt                     Open-ended peer discussion                                                   10–15 mins
Live session                          Name to be confirmed                                                         60 mins
Key Terms and Formulas at a Glance
Sales forecast                                                          Factor adjustment
Estimate of demand over a horizon.                                      Baseline moved by quantified drivers.
Level                                                                   Trend
The underlying baseline of sales.                                       Long-term direction of sales.
Seasonality                                                             Qualitative method
Pattern repeating at regular intervals.                                 Judgement, Delphi, surveys.
Time series method                                                      Causal method
Future from past sales patterns.                                        Sales from drivers such as price.
Moving average                                                          Smoothing constant
Mean of the last n periods.                                             Alpha: weight on the latest sales.
Forecast error                                                          MAPE
Actual minus forecast.                                                  Average absolute error as a percentage.
Overfitting                                                             Residual plot
Fits the past, fails on new data.                                       Errors over time, to spot bias.
The Formulas Worth Memorising
Result                           Formula                                                      Worked instance
Forecast error                   e = actual − forecast                                        680 − 692 = −12 (over-forecast)
Simple moving average            mean of the last n periods                                   (561 + 640 + 725) ÷ 3 = 642
Exponential smoothing            F = α × actual + (1 − α) × previous forecast                 0.30 × 700 + 0.70 × 650 = 665
Simple regression                ŷ = b0 + b1 x; b1 = covariance ÷ variance                    ŷ = 145 − 2.5 x
Multiple regression              sales on price, advertising and promotion                    −15.2, +12.85 and +114.7
Additive model                   sales = level + trend + seasonal + irregular                 four components
MAD                              mean of the absolute errors                                  24 ÷ 4 = 6 units
MSE and RMSE                     mean of squared errors; its square root                      178 ÷ 4 = 44.5; √44.5 = 6.67
MAPE                             mean of |actual − forecast| ÷ actual × 100                   5.7% in the video's example
−2.5                                 692                                α = 0.30                           6.67
units of sales lost for every        units: the moving average          the smoothing constant             units of RMSE against a
$1 rise in price in the              forecast for February              with the lowest validation         MAD of 6 in the four-week
simple regression                                                       MAPE                               example
PART A · LESSON 1 · INTRODUCTION TO SALES FORECASTING
Introduction to Sales Forecasting
Topic 1 of 8 · Serves learning objective 1
IN ONE LINE
Because retailers must order long before customers buy, a forecast bridges history and future planning: it
starts from a historical baseline, adjusts it for internal and external drivers and is checked against actual sales
in a continuous loop.
Why This Matters
In a drone retailer's flagship showroom, farmers are asking for agricultural survey drones just before harvest
season, but the shelves are full of unsold heavy cinematic models, because no one has an accurate estimate of
coming category demand. Agricultural stock is empty while cinematic stock swells unchecked. The purchase logs
show a stark seasonal pattern: agricultural demand spikes at harvest while cinematic demand stays flat all year.
Forecasting is not optional; it is the bridge between historical patterns and future inventory. In retail planning,
managers must commit purchasing capital long before customer demand unfolds. Supply chains need weeks or
months of lead time to make and ship goods. If a retailer orders too conservatively, stock-outs follow, with missed
revenue and dissatisfied customers; if it over-orders, capital is tied up and costly markdowns follow. This gap
between ordering today and selling tomorrow is an unavoidable dilemma that calls for an informed estimate of
future demand.

## Introduction to Sales Forecasting
> *THE ORDERING DILEMMA, LEVELS OF FORECAST AND THE CASCADE*
Order today, sell tomorrow                                                                   Levels and the decision cascade

### Level of forecast                          Guides
Order now                               Lead time                                Sell later
commit purchasing capital           weeks or months to make and ship                demand unfolds   Corporate: total revenue                   high-level capital allocation
Department or category                     merchandise buying budgets
Order too little                                            Order too much              Product at a store                         weekly replenishment
stock-outs, missed revenue,                                capital tied up, higher holding
dissatisfied customers                                      costs, costly markdowns
category forecast
a forecast is a mathematically grounded estimate of expected demand over a                                                   merchandise assortment plan
defined horizon: it turns past sales, store conditions and market signals into input
target inventory and safety stock
it is the bridge between historical evidence and future planning,
replacing guesswork and narrowing the uncertainty
purchase orders
the video's opening: a drone showroom whose agricultural models sell out
at harvest while unsold cinematic models pile up                                                              allocation across stores
every step depends on the one before: an error at the top
spreads through the whole supply chain
*Figure 1.1 The lead time, the two failure modes, the three levels and the five-step cascade are the video's.*

### What a Forecast Is and Where It Sits
A sales forecast gives a mathematically grounded estimate of expected demand over a defined time horizon. It
turns raw historical transactions, current store conditions and market indicators into usable input, reduces
uncertainty and lets managers match purchasing and inventory investment to expected demand before the sales
happen. Forecasting works at several levels, and the level should match the decision. A corporate forecast
estimates total enterprise revenue to guide high-level allocation of capital. A department or category forecast
directs merchandise buying budgets. A product-level forecast at a particular store governs weekly inventory
replenishment. Choosing the right level balances computational complexity against local decision support. A
forecast also does not stand alone: it triggers a continuing cascade of retail decisions. Once a category forecast
exists, it dictates the merchandise assortment plan, which sets target inventory levels and safety stock; purchase
orders are then placed and stock is allocated across individual stores. Because every step depends on the first,
errors made at the top spread through the whole supply chain.

## Introduction to Sales Forecasting
> *DEMAND PAT TERNS , FA CTORADJUSTMENTANDAWORKEDEXAMPLE*
Four demand patterns                                                           The factor adjustment example
Stable                                                                                        Step                                       Change                    Result
consistent demand around a constant mean
Baseline: three-year average                                         5,000 units
Trend                                                                                         15% discount promotion                     +8%                       5,400
continuous long-term growth or decline
New local competitor                       −5%                       5,130
Seasonal                                                                                      Mini-dress consumer trend                  +10%                      5,643
predictable spikes tied to calendar periods, such as winter apparel
5,000 × 1.08 × 0.95 × 1.10 = 5,643; adding the three changes instead
Changing
gives 5,000 × 1.13 = 5,650; the video states 5,588 (see the QA note)
structural shifts from evolving consumer preferences
internal factors are within the retailer's control (price, promotions,
identifying the pattern comes first: it picks a suitable baseline model
assortment, store expansion); external ones are not (competitors, the
and keeps the forecast from copying the past blindly
economy, consumer trends, weather)
tailwinds are added, headwinds subtracted, and an explicit uncertainty
The naive repetition mistake                                                     buffer is included to cushion unforeseen variance
assuming next period will equal last year's sales ignores conditions that
have changed: unexpected stock-outs or excess inventory follow.                      three misconceptions: a forecast is not exact, not static (update with
History is a baseline, not an unadjusted forecast                             point-of-sale data) and not a replacement for managerial judgement
after execution, compare actual sales with the forecast: systematic error
means the assumptions or the baseline model need adjusting
*Figure 1.2 The four patterns, the 5,000 baseline, the +8%, −5% and +10% drivers and the 5,588 are the video's; the 5,400, 5,130, 5,643 and 5,650 are*
recomputed.

### Reading Past Sales: Four Patterns
Before building a forecast, historical sales must be analysed for their underlying pattern. Demand falls into four
types. Stable sales are consistent around a constant mean. Trend patterns show continuous long-term growth or
decline. Seasonal patterns have predictable recurring spikes tied to calendar periods, such as winter apparel.
Changing demand reflects structural shifts caused by changing consumer preferences. Spotting these features
selects a suitable mathematical baseline model. A common mistake is naive repetition: assuming that next
period's demand will exactly equal last year's sales. Past sales are a starting point, but past volume reflects
conditions that may no longer exist; copying last year's numbers without allowing for structural shifts brings
unexpected stock-outs or excess inventory. Historical data must serve as a baseline starting point, not as an
unadjusted forecast.

### The Factor Adjustment Framework
To go beyond a static baseline, retailers weigh the forces that change future demand. Internal factors are
decisions inside the retailer's control: price changes, promotional campaigns, assortment changes and store
expansion. External factors are forces outside its control: competitor entry, macroeconomic shifts, consumer
trends and weather anomalies. Quantifying them lets planners move baseline demand up or down on concrete
market evidence. The factor adjustment framework starts from the historical baseline value, adds internal
tailwinds such as planned promotions, subtracts external headwinds such as new competitors and finally builds
in an explicit uncertainty buffer to cushion unforeseen variance. The result turns raw history into a calibrated, risk-
aware forecast.

### Worked Example: a Fashion Retailer
A fashion retailer forecasts first-quarter dress sales to set purchase quantities. History gives a three-year average
baseline of 5,000 units. The planner identifies three drivers for the coming quarter: a planned 15% discount
promotion expected to lift sales by 8%, a new local competitor expected to cut market share by 5% and a
consumer trend towards mini dresses that raises demand by 10%. Compounding the three factors multiplicatively
gives 5,000 × 1.08 × 0.95 × 1.10 = 5,643 units. (The video states 5,588; the multiplicative product recomputes to
5,643, and adding the three percentages gives 5,650.)

## Introduction to Sales Forecasting

### Three Misconceptions and the Feedback Loop
Three misconceptions need overcoming. First, forecasts are not exact predictions: they are risk-calibrated
estimates that support decisions under uncertainty. Second, a forecast is not static: it must be updated
continuously as point-of-sale data and market shifts arrive. Third, a forecast does not automate or replace
managerial judgement: planners weigh model outputs against strategic priorities, cash flow limits and operating
capacity before committing to purchases. Forecasting matures through continuous learning in a closed feedback
loop. After execution, actual sales are collected and compared with the original forecast to calculate forecast
error; if a systematic error such as consistent over-estimation appears, analysts check whether the assumptions
or the baseline model need adjusting. The loop lets the system learn from operating variance and improve
accuracy and decision quality in later planning cycles.
◈ KEY IDEA
Long supply lead times force retailers to commit inventory early, and an analytical forecast bridges the gap and
reduces uncertainty. Historical sales set the baseline, adjustments for promotions and market forces give a
calibrated projection and comparing actual sales with the projection reveals systematic planning errors.
⚠ COMMON PITFALL
Repeating last year's sales unchanged, or treating a forecast as an exact prediction. Conditions change, and the
forecast must be updated and judged.
◎ EXAM POINTER
Start from the historical baseline, add internal tailwinds, subtract external headwinds, add an uncertainty buffer,
then compare results with actual sales.
◍ IN PRACTICE
Agricultural drones sold out at harvest while cinematic models piled up: a seasonal pattern that history already
showed.
QUICK RECAP · TOPIC 1
Ordering today for tomorrow's sales creates a dilemma: too little means stock-outs, too much means tied capital and
markdowns.
A forecast estimates demand over a horizon; corporate, category and product-at-store forecasts guide different
decisions.
The cascade: category forecast, assortment plan, inventory and safety stock, purchase orders, store allocation.
Four patterns: stable, trend, seasonal and changing; never repeat last year blindly.
Factor adjustment: baseline plus internal tailwinds, less external headwinds, plus an uncertainty buffer; 5,000
becomes about 5,643.

## The Forecasting Process

### 2         The Sales Forecasting Process and Techniques
*Topic 2 of 8 · Serves Learning Objective 1*
IN ONE LINE
Forecasting follows a six-stage process that starts with a precisely defined problem, reads the level, trend,
seasonality and irregular parts of past sales and then picks a qualitative or quantitative technique to fit the
data and the decision.

### Why This Matters
The planning team at a drone retailer faces a hard choice this quarter. One analyst reviews 24 months of thermal
camera sales history, while another arrives with contradictory field intelligence. Her diagnostic scanner shows
consistently low historical demand for thermal units, but on the showroom floor sales representatives report a
sudden surge of enterprise enquiries. Compiled opinion notes from regional managers confirm the high enquiry
rates, and current thermal stock is running down fast, with lead times stretching beyond the normal replenishment
windows. How do retailers choose between quantitative data and qualitative judgement? Imagine a critical
inventory decision for next month: order 500 units of a seasonal product, or play safe with 200? Order too much
and capital is trapped in discounted markdowns and warehousing costs; order too little and stock-outs lose
customer goodwill and immediate revenue. Sales forecasting is not crystal-ball gazing. It is a systematic method
for resolving this uncertainty and turning historical data into reliable, usable decisions.
> *THESIXS TA GESANDTHECOMPONENTSOFASALESSERIES*
A six-stage forecasting process                                                               Four components of a sales series
1 define the business problem                                                                        Component                   Meaning
Level                       the underlying baseline sales volume
2 examine data quality and completeness
Trend                       the long-term direction of sales
3 recognise patterns
Seasonality                 patterns repeating at regular intervals
4 select a technique                                                                                 Irregular                   unpredictable fluctuations and one-off anomalies
5 generate the numerical estimate
additive model: sales = level + trend + seasonal + irregular
6 execute the retail decision
a plain average cannot capture a clear trend and seasonality, so decomposition
each stage filters the next, so analytical rigour supports operating                                examines the components separately before a forecast is built
performance; the process always starts with a precise problem
A problem definition names four things                                                           Why the decision shapes the forecast
order 500 units of a seasonal product, or play safe with 200?
which product or SKU                                which store, location or channel
too much traps capital in markdowns; too little means stock-outs.
Weekly replenishment and annual category budgets need different lenses
which horizon: daily, weekly, monthly                        which decision it supports
*Figure 2.1 The six stages, the four parameters of a problem, the four components and the 500 and 200 units are the video's.*

### A Six-Stage Process
Retailers use a structured six-stage architecture. We begin by defining the business problem, then examine the
quality and completeness of the data. Next, pattern recognition uncovers the underlying signals. We then choose
a forecasting technique suited to those patterns, produce the numerical estimate and finally carry out the retail
decision. Each stage filters the next, so analytical rigour supports operating performance. The process must
always start with a precise problem definition. A retailer cannot simply ask for a generic sales number: it must
specify the product or stock keeping unit, the store, location or channel, the time horizon (daily, weekly or monthly)
and, crucially, the decision the forecast supports. Forecasting weekly replenishment for an established store
needs a very different lens from projecting annual category growth for corporate budgeting.

## The Forecasting Process

### Reading the History: Four Components
Once the problem is framed, historical sales are examined. A 24-month record can look noisy, but systematic
visual analysis shows distinct structural parts: the level, the underlying baseline volume around which demand
fluctuates; an upward trend over time; regular seasonal spikes recurring every 12 months; and an isolated
anomaly. In a time series decomposition these become four components. The level is the underlying baseline of
sales. The trend is the long-term direction. Seasonality is a pattern that repeats at regular intervals. The irregular
component captures unpredictable fluctuations. In the additive model shown in the video the four combine to
explain the observed sales in each period. When sales show clear trends and seasonal patterns, simple averaging
may not capture the variation, and decomposition lets us examine the components separately and use them to
build better-informed forecasts. Recognising these structures decides which statistical models are viable.
CHOOSING A TECHNIQUE
Matching the technique to the situation                                                         Qualitative against quantitative
Situation                                                Technique to consider
Qualitative
limited history, new product, disruption                 expert judgement, Delphi method                              expert judgement, jury of executive opinion, market surveys:
essential for unprecedented new products or market disruptions,
stable demand                                            moving average or exponential smoothing
when history is absent or unreliable
clear trend                                              trend projection
trend and seasonality                                    decomposition methods                                                               Quantitative
numerical data and statistical algorithms: strongest when history
price or advertising available                           regression-based forecasting
is abundant and stable
these are general guidelines, not fixed rules: the choice depends on the
data available, the objective and the business context
the transcript says "quantitative techniques such as expert judgement" for      Family              Assumes                               Methods
limited data; expert judgement and Delphi are qualitative (see the QA note)
Time series         future follows past sales             averages, smoothing
Causal              sales follow external drivers         regression
Often best: a hybrid
hybrid frameworks that combine statistical models with judgement                            time series carries past momentum forward; causal models measure
often reach the highest accuracy                                     how controllable levers such as discounts, advertising and price change demand
*Figure 2.2 The qualitative and quantitative families, the time series and causal split and the selection guidelines are the video's.*

### Qualitative and Quantitative Approaches
With the patterns identified, the main methods can be assessed. Quantitative methods rely entirely on numerical
data and statistical algorithms and are strongest when historical sales are abundant and stable. Qualitative
methods rely on expert judgement, a jury of executive opinion or market surveys. They become essential when a
new product has no precedent or the market is disrupted, because then historical data is either missing or wholly
unreliable. Hybrid frameworks often give the highest accuracy. Quantitative techniques divide into time series and
causal models. Time series methods, such as moving averages, exponential smoothing and decomposition,
assume that future sales are a direct function of past sales patterns. Causal methods, including single and
multiple linear regression, express sales as a mathematical function of external drivers such as promotional
discounts, advertising spend or price changes. A time series carries past momentum forward, while a causal
model measures how controllable business levers change customer demand.

## The Forecasting Process

### Selection Guidelines
Some general guidelines help retailers choose. Start with data availability: when historical data is limited,
judgement-based techniques such as expert judgement or the Delphi method may be useful (the transcript calls
them quantitative, but they are qualitative), and when sufficient history exists, examine its patterns. Relatively
stable demand can be forecast with moving averages or exponential smoothing. A clear trend suggests trend
projection, and data with both trend and seasonality may benefit from decomposition methods. When relevant
external factors such as price or advertising spend are available, regression-based forecasting can be considered.
These are general guidelines, not fixed rules: the right technique depends on the available data, the forecasting
objective and the business context.
◈ KEY IDEA
Retail planning needs a structured forecasting pipeline and not guesswork. Decomposition splits sales into level,
trend and seasonal parts, isolating them guides the choice of model and technique selection lines up data
availability, observed patterns and causal drivers.
⚠ COMMON PITFALL
Asking for a generic sales number, or choosing a method before looking at the data. The decision, the horizon and
the pattern must come first.
◎ EXAM POINTER
Define the SKU, location, horizon and decision, check data quality, decompose the series, then choose qualitative or
quantitative and time series or causal methods.
◍ IN PRACTICE
Thermal drone sales: low history but rising enquiries and falling stock called for judgement alongside the numbers.
QUICK RECAP · TOPIC 2
Six stages: define the problem, check the data, recognise patterns, select a technique, estimate, decide.
A problem definition names the product, the store or channel, the horizon and the decision.
Four components: level, trend, seasonality (every 12 months here) and irregular; the additive model sums them.
Qualitative methods (judgement, executive opinion, surveys, Delphi) suit new products and disruptions; quantitative
suits ample stable history.
Time series methods project past patterns; causal methods (regression) measure the effect of drivers.

## Regression Forecasting

### Part B: Lesson 2 · Forecasting Techniques
Regression-Based Sales Forecasting
*Topic 3 of 8 · Serves learning objective 2*
IN ONE LINE
Regression estimates how sales respond to price, advertising and promotion from history: a slope is the effect
of one factor with the others held constant, and the fitted equation produces conditional forecasts.

### Why This Matters
On the drone retailer's showroom floor, enterprise sensor sales swing unpredictably from week to week. The
merchandising lead notices that recent order spikes follow digital advertising pushes and bundle price cuts and
not simple historical trends. Relying on past sales alone ignores the marketing levers that drive purchases: history
cannot show how price cuts and advertising budgets reshape demand in the same period. A mathematical model
must isolate each factor's own effect: what happens to sales when price changes while advertising stays steady,
and the other way round. Consider a retailer planning monthly sales for a household essentials category. Sales
change from month to month, but past sales totals alone may not say why. The retailer also records selling prices,
advertising expenditure and whether a promotion took place, and these may be linked to sales. The practical
question is whether the relationships can be estimated from history and then used to prepare a forecast.
A REGRESSION LINE BY H AND
Five months of price and sales                                                             Reading the line
115                                                                                                ŷ = 145 − 2.5 x
ordinary least squares picks the straight line that minimises the sum of
105                                                squared gaps between observed sales and the line
100                        slope −2.5: each $1 rise in price lowers sales by 2.5 units, other things
unchanged; this is the actionable number
intercept 145: predicted sales at a price of zero, outside any realistic
range: it only anchors the line
$12        $14              $16             $18             $20
price                                        the transcript reads the pairs as "115 units at $14, 110 at $16...": the means
of 16 and 105 and the slope fit prices of $12 to $20 with 115 down to 95
Quantity                            Working                                  Value
Mean price, mean sales                                                       $16; 105 units          each of the five points lies exactly on the line (derived), so this is a
teaching example: real data scatter around the line
Slope b1                            covariance ÷ variance of price           −2.5
Intercept b0                        105 − (−2.5 × 16)                        145
Forecast at $15                     145 − 2.5 × 15                           107.5 units
*Figure 3.1 The means of 16 and 105, the slope of −2.5, the intercept of 145 and the forecast of 107.5 at $15 are the video's and recompute; the five*
price and sales pairs are read from garbled text.

### What Regression Is
Regression is a statistical method for estimating the relationship between a dependent variable, here monthly
sales, and one or more explanatory variables such as price or advertising. With one explanatory variable it is
simple linear regression; with two or more used together it is multiple linear regression. The logic is the same:
historical observations are used to estimate coefficients that describe how sales vary with each factor.

## Regression Forecasting

### Worked Example: Simple Regression
Take five illustrative monthly observations of price, the explanatory variable x, and sales in units, the dependent
variable y. At $12 sales are 115 units, at $14 they are 110, at $16 they are 105, at $18 they are 100 and at $20 they
are 95 (the transcript's wording misaligns these pairs, but the stated means of 16 and 105 and the slope fit them).
Even from five points a clear pattern appears: higher prices go with lower unit sales. Ordinary least squares finds
the straight line that minimises the sum of squared differences between observed sales and the line. The slope b1
is the covariance of x and y divided by the variance of x. With a mean price of 16 and a mean sales volume of 105,
the slope is −2.5. The intercept b0 is 105 − (−2.5 × 16) = 145, so the estimated equation is ŷ = 145 − 2.5 x. The
intercept of 145 is the predicted baseline sales at a price of zero; zero is outside any realistic price range, so the
intercept simply anchors the line. The slope is the actionable figure: for every $1 increase in price, sales fall by an
estimated 2.5 units, assuming other factors stay unchanged. If the retailer plans a price of $15 next month, the
forecast is 145 − 2.5 × 15 = 107.5 units.
> *MU LT IPLEREGRESSIONINEXCELANDITSOUTPUT*
Multiple regression in Excel                                                                            The Excel output
Data                                                                                                 Result                                             Value

### 36 months, January 2023 to December 2025: sales, price, advertising in
R square                                           82.5%
hundreds of dollars, promotion (1 or 0)
Adjusted R square                                  80.8%

### Data Analysis

### Price coefficient                                  −15.2 units per $1
ToolPak: Regression; Input Y range = sales; Input X range = price,
advertising and promotion together
Advertising coefficient                            +12.85 per $100
Options                                                                                              Promotion coefficient                              +114.7 units
tick Labels; choose an output destination; Excel returns the full set of
p values                                           all well below 0.05
results
adjusted R square allows for the number of variables: 1 − (1 − 0.825)
Use with care                                                                           × 35 ÷ 32 = 0.8086 (derived check)
a model shows association, not guaranteed causation; prices in the data                         a forecast for next month: price $14, advertising $1,500 (15 hundreds),
ran from $11 to $17, so $25 is an extrapolation; competitors, tastes and the                    promotion scheduled: −15.2 × 14 + 12.85 × 15 + 114.7 adds 94.65 to the
economy can shift the relationships: track errors and re-estimate                                 intercept (the intercept is not given, so the total is not quoted)
each coefficient is the effect of that factor with the others held constant
forecasts inform order quantities, warehouse space and promotional budgets;
margins, lead times and practical limits still need managerial judgement
*Figure 3.2 The 36 months, the R square of 82.5%, the adjusted 80.8%, the coefficients −15.2, +12.85 and +114.7, the p values and the $11 to $17*
range are the video's; the 0.8086 check and the 94.65 are derived.

### Multiple Regression in Excel
In retail practice sales depend on more than price. Take a 36-month data set from January 2023 to December
2025 for the household essentials category. As well as unit sales and price, the retailer tracks advertising
expenditure in hundreds of dollars and a binary indicator for whether a major promotion took place in the month.
A multiple regression model is specified in which predicted sales depend on price, advertising and promotion at
the same time. Estimating such a model by hand is cumbersome, but spreadsheet software does it in seconds.
The Data Analysis ToolPak in Microsoft Excel includes a regression tool. The user gives the sales column as the
Input Y range and the price, advertising and promotion columns together as the Input X range, ticks the Labels box
and chooses an output destination and Excel returns the full regression results.

## Regression Forecasting

### Reading the Output and Forecasting
The output carries several key diagnostics. R square measures how much of the variation in monthly sales the
three factors explain together, here 82.5%. Adjusted R square allows for the number of explanatory variables and
stays close, at 80.8%. In the coefficients, price is −15.2: higher prices go with lower sales when advertising and
promotion are held constant. Advertising is +12.85, and a promotion adds an estimated 114.7 units. The p values
for all three variables are well below 0.05, which indicates statistically reliable relationships. The estimated
equation lets the retailer produce conditional forecasts. If next month's planned price is $14, advertising is $1,500
and a promotion is scheduled, these values are substituted into the equation to give a specific estimate (the video
does not state the intercept or the result; the three terms contribute −15.2 × 14 + 12.85 × 15 + 114.7 = 94.65 units
to it, since advertising is entered in hundreds of dollars). Such forecasts inform order quantities, warehouse space
and promotional budgets, but the model gives information, not automatic decisions: retailers must combine its
outputs with margins, vendor lead times and practical limits.

### Using Regression with Care
Regression is powerful, but it needs careful use. A model reflects statistical association, not guaranteed
causation. If price in the data ranged only from $11 to $17, predicting sales at $25 is an extrapolation that may be
unreliable. Competitors may change their behaviour, consumer preferences may shift and macro conditions may
alter the historical relationships. Retailers should keep tracking forecast errors and re-estimate models as new
sales data become available.
◈ KEY IDEA
Regression uses historical observations to estimate the relationships between sales and explanatory variables. A
small regression can be done by hand to understand the slope and intercept, Excel estimates multiple coefficients
from larger data sets and the equation supports forecasting but must be checked against actual sales and read
cautiously.
⚠ COMMON PITFALL
Reading association as proof of cause, or forecasting far outside the range of the data. A price of $25 from data
between $11 and $17 is an extrapolation.
◎ EXAM POINTER
Find the means, then the slope (covariance ÷ variance), then the intercept, then substitute the planned values; in
Excel use Data Analysis, Regression with the Y range and all X columns.
◍ IN PRACTICE
Digital advertising pushes and bundle price cuts explained order spikes that the sales history alone could not.
QUICK RECAP · TOPIC 3
Simple regression: ŷ = 145 − 2.5 x from means of 16 and 105; each $1 rise in price lowers sales by 2.5 units.
A price of $15 gives 145 − 37.5 = 107.5 units.
Multiple regression on 36 months of price, advertising and promotion: R square 82.5%, adjusted 80.8%.
Coefficients: price −15.2, advertising +12.85 (per hundred dollars), promotion +114.7 units; p values below 0.05.
Association is not causation; avoid extrapolating (the data covered $11 to $17) and re-estimate as data arrive.

## Moving Averages

### 4           Moving Average Forecasting
*Topic 4 of 8 · Serves Learning Objective 2*
IN ONE LINE
A simple moving average smooths out spikes by averaging the last few periods with equal weights and slides
forward as new sales arrive; it suits stable demand and lags trends and seasons.

### Why This Matters
In the drone retailer's parts fulfilment zone a sudden bulk purchase of carbon fibre propellers triggers an
automatic emergency reorder. The store operations lead realises that day-to-day purchasing noise is hiding the
real, steady replenishment need from the inventory team. Historical data show steady average consumption
despite weekly blips, and the team needs a smooth historical baseline to stabilise routine restocking. A retailer
tracking monthly sales sees 561 units in October, 640 in November and 725 in December. Sales bounce around
because of temporary shifts in weather, competitor pricing or promotions. Taking December's peak to predict
January risks over-stocking on a temporary surge. Instead of relying on one volatile data point, we extract the
underlying signal by averaging.
> *ATHREE - MONTHMOVING AV ERAGE , ITSERRORANDITSLIMITS*
A three-month moving average                                                                    Window size, limits and uses
Window                                        Working                               Forecast           Window                         Behaviour
Oct, Nov, Dec: 561, 640, 725                  1,926 ÷ 3                             642 for January    short: 3 months                responds quickly to recent change
January actual                                                                      710                long: 12 months                smoother, slower to react
Nov, Dec, Jan: 640, 725, 710                  2,075 ÷ 3                             692 for February                         a trade-off between responsiveness and smoothness
when choosing the order of the average
February actual                                                                     680
Forecast error                                680 − 692                             −12 units                                              Boundary conditions
each of the three months carries a weight of one third: no single month                          equal weights inside the window; it cannot capture upward trends or
dominates, which gives an unbiased baseline for the near term                                    November and December spikes, so it lags recurring patterns and
ignores drivers such as price changes or campaigns
a negative error means the forecast was above actual demand: here a slight
over-forecast (error = actual − forecast)
best when demand is fairly stable and recent sales indicate near-term
in Excel, AVERAGE of C2 to C4 for the first forecast month; copied down it
demand: routine replenishment of mature products
becomes C3 to C5, and so on: a sliding window
with strong trends, seasonality or external drivers, use other methods
the transcript lists January as 710 and as "720"; 640 + 725 + 710 = 2,075
matches the stated sum, so 710 is used
*Figure 4.1 The 561, 640 and 725, the sum 1,926 and 642, the 2,075 and 692, the February actual of 680 and the error of −12 are the video's and*
recompute.

### The Calculation
Averaging the three months gives 561 + 640 + 725 = 1,926, and dividing by three gives an expected demand of
642 units, which smooths away the noise. Formally, a simple moving average is the arithmetic mean of n
consecutive historical periods. In a three-month window each observation has the same weight of one third, so no
single month dominates, which gives an unbiased baseline for the immediate future.

## Moving Averages

### Worked Example: the Sliding Window
Now see how the average updates as new sales arrive. When January ends, actual sales are 710 units. The
window moves forward, dropping October's 561 and taking in January, so the window for the February forecast
covers November, December and January: 640 + 725 + 710 = 2,075, and 2,075 ÷ 3 is about 692 units. This
forecast reflects the latest sales information and shows how the average adapts as the window slides. In Excel
the sliding is automatic: apply the average formula to cells C2 to C4 for the first forecast month, and copying it
down shifts the references to C3 to C5, so a continuous three-month window is kept. When actual February sales
arrive at 680 units, accuracy is checked by subtracting the forecast of 692 from actual sales, an error of −12 units.
A negative value means the moving average slightly over-predicted demand for that period. (The transcript prints
January as 710 and, in a garbled list, as 720; 710 matches the stated sum of 2,075.)

### Window Size, Boundaries and Uses
An important choice is the window size, or order. A short window such as three months responds quickly to
recent changes; a long window such as 12 months smooths short-term fluctuations but reacts slowly to sudden
changes. This is a trade-off between responsiveness and smoothness. For all its simplicity, the simple moving
average has clear boundaries, because all observations in the window carry equal weight. It cannot capture
upward trends or seasonal spikes in November and December, it perpetually lags recurring patterns and it does
not model drivers such as price changes or marketing campaigns. It is most useful when demand is fairly stable
and recent sales are a reasonable guide to near-term demand: it supports routine inventory replenishment and
forecasting for mature products with predictable patterns. When sales show strong trends or seasonality, or
depend on external factors, retailers should consider techniques better suited to those patterns.
◈ KEY IDEA
Single sales spikes often mislead inventory planning. Averaging past periods extracts a reliable baseline, the
calculation moves forward as fresh numbers arrive with the oldest values dropping off and the method suits steady
replenishment while rapid trends or seasonal spikes need other models.
⚠ COMMON PITFALL
Using one peak month as the forecast, or using a moving average on a trending or seasonal product. It lags and
cannot see drivers.
◎ EXAM POINTER
Sum the last n periods, divide by n, slide the window each period, then compute error = actual − forecast and check
its sign.
◍ IN PRACTICE
Averaging October to December gave 642 units for January and not the December peak of 725.
QUICK RECAP · TOPIC 4
Simple moving average: the mean of n periods, each weighted 1 ÷ n: (561 + 640 + 725) ÷ 3 = 642.
The window slides: November to January gives 2,075 ÷ 3 = about 692 for February.
Actual 680 less forecast 692 is −12: an over-forecast; in Excel, copy AVERAGE of C2 to C4 downwards.
Short windows react faster; long windows smooth more.
Use for stable demand; it lags trends and seasons and ignores drivers.

## Exponential Smoothing

### 5          Exponential Smoothing Forecasting
*Topic 5 of 8 · Serves Learning Objective 2*
IN ONE LINE
Exponential smoothing blends the latest actual sales with the previous forecast using a constant alpha: a high
alpha reacts fast, a low alpha smooths and alpha is chosen by testing candidate values on unseen data with
MAPE.

### Why This Matters
At the technical staging bench, customer reservations for new rapid-charging drone stations are rising faster than
the store's three-month rolling forecast can follow. The supply chain director notices that a simple moving
average treats three-month-old data exactly like yesterday's sales surge, which causes chronic stock-outs, and
opens the inventory parameter settings to adjust the weighting constant so that recent sales velocity carries more
influence. Exponential smoothing replaces the rigid window with continuous memory, giving the newest sales
observation the greatest weight, while older observations decay exponentially: they keep some influence, but it
keeps diminishing as demand moves on. Imagine a popular item with a sudden jump in sales in month four. A
three-month moving average makes the data drop out abruptly, so the forecast moves in artificial steps: the rigid
window treats the recent months alike and then forgets month one completely. A smoother approach is needed
that balances stability with sudden changes in demand.
> *THESMO OT HINGEQU AT ION , THECONS TA NTALPHAANDITSSELECTION*
Exponential smoothing                                                                      Choosing between methods
next forecast = α × latest actual + (1 − α) × previous forecast                                       Moving average                        Exponential smoothing
the two weights add to 100%
Memory            fixed window, then drops data         all history, fading weights
α = 0.30                                  Working                                         Forecast
Weights           equal inside the window               highest on the newest
actual 700, forecast 650                  0.30 × 700 + 0.70 × 650                         665
Forecast path     step-like jumps                       smooth and continuous
then actual 750                           0.30 × 750 + 0.70 × 665                         691
candidate α values 0.10, 0.30, 0.50 and 0.70 were compared on the same 2026
> *same, with α = 0.70                       0.70 × 750 + 0.30 × 665                         725                           validation months; α = 0.30 had the lowest MAPE in the illustration*
a higher α reacts faster to sales jumps; a lower α smooths fluctuations
and leans on the previous forecast (the 691 and 725 recompute)                                   MAPE: absolute error ÷ actual for each month, averaged over the year
(the individual MAPE values are not given)
unrolled, past actuals are weighted by powers of (1 − α): the influence
decays exponentially but never reaches zero, so all history still counts                             suited to data without a strong explicit trend: a real-time planning
tool that balances stability with responsiveness
Choosing α in a spreadsheet
fit on 2023 to 2025                                   start: forecast 1 = actual 1
test on 2026 with MAPE                                    keep the lowest-MAPE α
*Figure 5.1 The equation, the 700, 650, 0.30 and 665, the 750, 691 and 725, the alphas 0.10, 0.30, 0.50 and 0.70 and the choice of 0.30 are the video's;*
the 691 and 725 recompute.

## Exponential Smoothing

### The Equation and the Constant Alpha
Instead of equal weights on an arbitrary window and zero on everything else, the method uses a parameter alpha,
the smoothing constant, which lies between 0 and 1. The forecast for the next period is a weighted combination
of the most recent actual sales and the previous forecast: alpha is the weight on the latest actual and one minus
alpha is the weight on the previous forecast. The two weights add to 100%, so the updated forecast blends recent
information with the existing forecast. Moving alpha towards one makes the forecast highly responsive to recent
spikes; moving it towards zero grounds the forecast in long-term history. A higher alpha gives more importance to
recent sales, and a lower alpha puts more weight on the previous forecast. The method keeps valid history
without overreacting to temporary noise, unless we choose to.

### Worked Example
Suppose actual sales for the current period are 700 units and the previous forecast was 650. With alpha at 0.30,
30% weight on actual sales gives 210 units and 70% weight on the previous forecast gives 455; the forecast for
the next period is 665 units. What if sales then spike to 750 units? With alpha at 0.30 the new forecast moves
moderately, to 691 (0.30 × 750 + 0.70 × 665); with alpha raised to 0.70 it jumps to 725 (0.70 × 750 + 0.30 × 665). A
higher alpha amplifies responsiveness, a lower alpha smooths fluctuations. A common misconception is that
exponential smoothing ignores the distant past. Unrolling the equation recursively shows the earlier forecast
embedded in the later one, and distant actuals are weighted by powers of one minus alpha. The influence decays
exponentially but never reaches zero, so all past observations still contribute.

### Choosing Alpha in a Spreadsheet
In a spreadsheet the method is applied to historical retail sales. In the example, sales from 2023 to 2025 are used
to build the model, while 2026 data are held back to evaluate and compare smoothing parameters. The initial
forecast is set equal to the first observed sales value, and the forecasting formula is then applied in sequence,
updating the forecasts as actual sales arrive. Accuracy on the validation data is measured with the mean absolute
percentage error (MAPE): work out the absolute error divided by actual sales for each month, add these
percentage errors across the year and take the average. This measures the average forecast deviation on unseen
data. Several alpha values, 0.10, 0.30, 0.50 and 0.70, are compared by computing the errors over the same
validation period. Lower alphas give smoother forecasts but may respond slowly to change, while higher alphas
react faster but may also follow random fluctuations. In the illustration, alpha of 0.30 gives the lowest validation
MAPE of the values tested, so it is chosen as the preferred smoothing parameter (the individual MAPE values are
not stated).
Moving Average or Exponential Smoothing?
The choice depends on the operating context. Simple moving averages discard history abruptly, whereas
exponential smoothing keeps all past observations with very little storage, for data without a strong explicit trend.
It is a real-time demand planning solution that balances historical stability with responsiveness to recent market
changes.
◈ KEY IDEA
Fixed windows discard past data abruptly, while exponential smoothing keeps all history by reducing older weights
smoothly. The smoothing constant distributes weight between the latest observation and historical momentum,
and testing candidate values against MAPE minimises deviation.
⚠ COMMON PITFALL
Believing smoothing forgets the distant past, or picking alpha without testing. Weights never reach zero, and alpha
should be chosen on validation data.

## Exponential Smoothing
◎ EXAM POINTER
Set the first forecast equal to the first actual, apply the formula period by period, score each alpha on held-back data
with MAPE and keep the lowest.
◍ IN PRACTICE
Raising alpha from 0.30 to 0.70 moved the forecast after a spike from 691 to 725.
QUICK RECAP · TOPIC 5
F(next) = α × latest actual + (1 − α) × previous forecast; the weights sum to 100%.
Actual 700 and forecast 650 with α = 0.30 give 665.
After a spike to 750: α = 0.30 gives 691 and α = 0.70 gives 725.
Weights fade as powers of (1 − α) but never reach zero.
Choose α on a held-back year with MAPE: 0.30 won among 0.10, 0.30, 0.50 and 0.70.

### 6       Trend and Seasonality Forecasting
*Topic 6 of 8 · Serves Learning Objectives 1, 2*
IN ONE LINE
Trend is the longer-term direction of sales and seasonality is a repeating pattern at a known interval; both
usually act together, so recognising them comes before choosing how to forecast.

### Why This Matters
Every spring, commercial drone sales at the retailer soar as infrastructure inspections begin. This year overall
business adoption is also climbing steadily month after month. If the planner forecasts demand from last month's
figures alone, she will miss the combined surge of seasonal spikes and long-term growth. Without allowing for
both patterns at once, inventory forecasts collapse into serious misalignment: seasonal spikes call for surges in
stock, while long-term growth needs structural replenishment and missing either causes stock-outs or overstock
waste. Consider a retailer planning inventory for the months ahead. Sales are not always stable. They may rise
gradually as the business grows and also rise in certain recurring shopping periods. A forecast based only on the
latest sales may miss one or both patterns, so the first step is to understand the structure of historical demand
before choosing how to forecast it.

## Trend and Seasonality
> *TRENDANDSEASONALITYTOGETHER , ANDHOWTOTELLTHEMA PA RT*
Trend and seasonality together (illustrative)                                                             Telling them apart, and using them
Pattern                    Meaning
sales
Trend                      longer-term direction; not always linear
trend
Seasonality                recurs at a regular known interval
identify them: plot several years of sales; a December above its
neighbours year after year points to seasonality; moving averages
reveal the trend; compare similar periods across years
decomposition: level, trend, seasonal pattern and irregular remainder;
year 1 year 2 year 3
seasonality may add a fixed amount or scale sales by a percentage:
decide which fits the category
a made-up series to show the idea: a steady rise (trend) with a peak at the
same time every year (seasonality); real data also carry irregular events
methods differ: separate trend and seasonal factors combined, regression
with period indicators, or smoothing that updates both components
a forecast from last month alone misses both: seasonal peaks need stock
surges and long-term growth needs structural replenishment
use the results for inventory targets, staffing and peak periods; review as
data arrive, since patterns and rivals change and judgement still matters
the first step is to understand the structure of past demand
before choosing how to forecast it
*Figure 6.1 The definitions and the identification and use steps are the video's; the chart is a made-up series for illustration.*

### The Two Patterns
A trend is the broader, longer-term direction of a sales series. A retailer may see sustained growth, sustained
decline or little overall movement, and short-term rises and falls can happen within any of these. A trend therefore
describes the underlying direction and not the change between two single months, and it need not be perfectly
linear: growth can slow, accelerate or change direction. Seasonality is movement that recurs at a regular, known
interval, such as within a year, a quarter or a week. These patterns are often driven by weather, holidays or
predictable shopping routines; back-to-school demand, summer promotions and festive shopping periods are
typical. Unlike a trend, which can continue up or down for several years, seasonality is cyclical and repeats over a
known fixed horizon. In many retail categories the two operate together: a business may grow steadily every year
and still have pronounced demand peaks in certain months. What we see in the data is the combined effect of
both, with occasional unpredictable events, so retailers need ways to separate the influences and not treat sales
as one uniform number.

### Spotting Them in the Data
Retailers usually begin by plotting historical sales on a time series chart. Looking at demand over several years
helps tell a real trend from short-term noise. If each December is higher than the surrounding months in several
consecutive years, that points to seasonality. Smoothing methods such as moving averages can make the
underlying trend visible by averaging out short-term fluctuations, and comparing similar periods across years
shows the seasonal pattern. Time series decomposition gives a structured way to split historical sales into a
baseline level, a trend, a seasonal pattern and an irregular remainder. Depending on the product category,
seasonality may add a fixed dollar amount to sales or scale sales up by a percentage, and deciding which
relationship fits the business is an important conceptual step even before any numbers are estimated.

## Trend and Seasonality

### Carrying Both Forward
Forecasting methods build these patterns in differently. Some techniques estimate trend and seasonal factors
separately and combine them into a forecast. Others use regression models with indicators for different periods,
or smooth the historical data while explicitly updating the trend and seasonal components. Whatever the method,
the objective is the same: to carry both the overall direction and the recurring pattern into future planning.
Understanding them helps retailers set appropriate inventory targets, schedule staffing and prepare for recurring
high-demand periods. But historical patterns are not permanent: consumer preferences, competitors' pricing
decisions or unexpected events may change the pattern. A model should therefore be reviewed as new sales data
arrive, and its forecasting performance should be evaluated and not assumed. These methods inform retail
decisions; they do not replace managerial judgement.
◈ KEY IDEA
Trend describes the longer-term direction of sales and seasonality describes recurring changes at regular known
intervals. Retailers identify them with historical charts, smoothing and comparison of similar periods across years,
and forecasting methods can then include both; the central lesson is to recognise the patterns before choosing how
to forecast.
⚠ COMMON PITFALL
Forecasting from last month alone, which misses both the trend and the season, or assuming a past pattern is
permanent.
◎ EXAM POINTER
Plot several years, smooth to see the trend, compare the same months across years, decide whether seasonality is
additive or proportional and choose a method that updates both.
◍ IN PRACTICE
Spring inspection demand and steady business adoption together call for both stock surges and structural
replenishment.
QUICK RECAP · TOPIC 6
Trend: the longer-term direction of sales; not necessarily linear, and not the change between two months.
Seasonality: movement recurring at a regular known interval, driven by weather, holidays or routines.
Both usually act together: the data show their combined effect plus irregular events.
Identify them with multi-year charts, moving averages and decomposition into level, trend, seasonal and irregular.
Seasonality may add a fixed amount or scale by a percentage; review the model as new data arrive.

## Forecast Accuracy

### Part C: Lesson 3 · Improving Forecast Accuracy
Measuring and Evaluating Forecast Accuracy
*Topic 7 of 8 · Serves learning objective 3*
IN ONE LINE
Forecast error has a sign and a size: signed errors show which failure occurred, MAD, RMSE and MAPE
measure the size in different ways and residual plots reveal what a single average hides.

### Why This Matters
At the drone retailer's operating centre, two forecasting models reported identical average error rates last quarter,
yet one left shelves empty of essential batteries while the other flooded the warehouse with unwanted
accessories. A single average concealed serious operating failures. Weekly deviation graphs show how positive
and negative errors cancel: the negative peaks of one model lined up with the positive surges of the other, which
created an illusion of balanced performance. Imagine two retailers predicting demand for 100 units. Retailer A
sells 85 units, leaving 15 unsold. Retailer B sells 115 units, missing 15 potential sales. Both missed by exactly 15
units, but are the errors equally bad? In retail, direction decides the operating impact: a flat number hides whether
you ended with excess inventory or suffered a stock-out. To optimise supply chains we must measure both size
and direction.
SIGNED ERROR AND THE FOUR METRICS
Forecast error has a sign                                                  MAD, MSE, RMSE and MAPE on four weeks
Week                     Error                    Absolute                   Squared
error in period t = actual − forecast
1                        −5                       5                          25
2                        +10                      10                         100
Positive error                                              Negative error
under-forecast: safety stock                                   over-forecast: inventory   3                        −2                       2                          4
depleted, stock-outs, back                                    pile-ups, holding costs,
4                        +7                       7                          49
orders, lost revenue                                         severe markdowns
Total                    +10                      24                         178
predicting 100 units: retailer A sells 85 (error −15) and retailer B sells

### Metric                   Working                           Value
115 (error +15): equal size, opposite operating damage
MAD                      24 ÷ 4                            6 units
raw errors cancel: an under-forecast of 10 followed by an over-forecast of 10
sums to zero although the store had both stock-outs and excess stock                MSE                      178 ÷ 4                           44.5
> *RMSE                     √44.5                             6.67 units*
so errors are converted to absolute values or squares before averaging
(a total of zero can hide both failure modes)                        MAPE                     needs actual demand               5.7% (stated)
MAD is in original units; squaring punishes large misses (the 10 dominates);
RMSE brings units back and exceeds MAD when errors vary; MAPE is a
percentage, so it compares products of different scale
the video prints the squares as "25, 104 and 49": 25, 100, 4 and 49 recompute
*Figure 7.1 The sign convention, the errors −5, +10, −2 and +7, the sum of absolute values 24, MAD of 6, MSE of 44.5, RMSE of 6.67 and the MAPE of*
5.7% are the video's; the squares 25, 100, 4 and 49 and the sum 178 recompute.

## Forecast Accuracy

### Forecast Error and Why Direction Matters
At the core of all evaluation is the single-period forecast error, defined as e(t) = A(t) − F(t), where A(t) is actual
observed demand and F(t) the forecast for period t. When actual demand exceeds the forecast, the error is
positive and signals an under-forecast; when demand falls short, the error is negative and signals an over-
forecast. Following this signed figure over time shows the raw divergence before any aggregation. Direction
matters because the two signs cause different failures. A positive error, an under-forecast, depletes safety stock
and leads to stock-outs, back orders and lost revenue. A negative error, an over-forecast, causes inventory pile-
ups, rising holding costs and severe markdowns. Both erode margins in different ways, so supply chain managers
cannot judge forecasts by raw totals. Indeed, if raw errors are simply summed over a four-week period, an under-
forecast of ten units followed by an over-forecast of ten units gives a cumulative sum of zero, which suggests
perfect forecasting although the store suffered both stock-outs and excess inventory. Raw errors cancel, and this
is why aggregate measures based on absolute values or squares are needed.

### Worked Example: MAD, MSE, RMSE and MAPE
To stop errors cancelling, each miss is converted to an absolute value. The mean absolute deviation (MAD)
averages these absolute differences over n periods. In a four-week data set, errors of −5, +10, −2 and +7 become
5, 10, 2 and 7; their sum is 24, which gives a MAD of 6 units. MAD is direct and intuitive and is in the original
physical units. It treats all errors in proportion, but business risk often grows faster than the size of the error. The
mean squared error (MSE) squares each error before averaging: squaring makes negatives positive and heavily
penalises large misses. The squared errors are 25, 100, 4 and 49 (the transcript prints "104"), giving an MSE of
178 ÷ 4 = 44.5, in which the ten-unit miss dominates; the units, however, are squared and hard to interpret. Taking
the square root gives the root mean squared error (RMSE), which restores the units while keeping the sensitivity
to outliers: √44.5 is about 6.67 units. RMSE is higher than the MAD of 6, an inequality that holds whenever error
sizes vary, so a gap between them signals significant outlier errors. When forecasts are compared across
products of different scale, absolute unit metrics fail, because a ten-unit error on a high-volume item is not like
one on a niche item. The mean absolute percentage error (MAPE) divides each absolute error by actual demand
and expresses inaccuracy as a percentage; the video's example gives a MAPE of 5.7% (the actual demands
behind it are not given), and MAPE allows clean, scale-independent comparison across categories.
> *COM PA RINGTWOMODELSANDAFRAMEWORKFORE VA LU AT ION*
Two models over 12 weeks                                                                A four-step evaluation framework
> *Model                                                  MAD                  RMSE             MAPE*
1 signed errors, period by period
A: simple moving average                               8 units              11.2 units       6.5%   to see directional bias
B: exponential smoothing                               7 units              9.8 units        5.8%
2 aggregate metrics
B is better on every summary number, but summary numbers are dangerous:
MAD for baseline accuracy, RMSE for outliers, MAPE for scale
plot the residuals over time before choosing
What the residual plot showed
3 residual plots across time
model A: a severe spike in the summer peak weeks, under-forecasting
to detect seasonal bias or structural shifts
actual demand by over 15 units: a seasonal bias
model B: tightly bounded random residuals around zero
4 choose by operating impact
aggregate metrics hid A's seasonal flaw: errors should look like random             the model that minimises total operating damage
noise, not a structural pattern
when metrics disagree, let the cost structure decide: severe stock-out                         the video's "made" and "Mat" are MAD and MAPE as the context shows
penalties or lost loyalty make RMSE decisive; if holding costs dominate and
small errors are harmless, MAD can guide
*Figure 7.2 The MAD, RMSE and MAPE of both models, the residual findings and the four-step framework are the video's.*

## Forecast Accuracy

### Comparing Two Models
Apply the metrics to two forecasting algorithms over a 12-week validation horizon. Model A, a simple moving
average, has a MAD of 8 units, an RMSE of 11.2 units and a MAPE of 6.5%. Model B, exponential smoothing, has a
MAD of 7, an RMSE of 9.8 and a MAPE of 5.8%. Model B outperforms model A on every metric. But relying on
aggregate summary numbers alone is dangerous, and the time series residual plot shows more. Model A has a
severe spike in the summer peak weeks, consistently under-forecasting actual demand by over 15 units, while
model B has tightly bounded random residuals around zero. The aggregate metrics hid model A's serious
seasonal bias, so always plot the residuals to confirm that errors are random noise and not structural flaws. What
if the metrics conflict, for instance model A has the lower MAD but model B the lower RMSE? The choice depends
on the cost structure. If stock-outs bring severe contractual penalties or lost customer lifetime value, large errors
are unacceptable and RMSE should decide. If holding costs dominate and small errors are harmless, MAD can
guide the choice. Matching the metric to the business risk gives the best supply chain performance.

### A Four-Step Framework
To evaluate forecasts well, follow four steps. First, compute the period-by-period signed errors to track directional
bias. Second, calculate the aggregate metrics: MAD for baseline accuracy, RMSE for sensitivity to outliers and
MAPE for comparison across categories. Third, inspect the residual plots over time to detect seasonal bias or
structural shifts. Finally, choose the model that minimises total operating impact. Structured evaluation turns raw
sales data into sound supply chain decisions.
◈ KEY IDEA
Positive and negative errors cause different operating failures, and low error totals can cancel and hide real
inventory risk. MAD measures the average size of a miss, RMSE penalises larger errors and residual plots uncover
hidden seasonal patterns over time; choosing by operating cost minimises business risk.
⚠ COMMON PITFALL
Trusting one average or summing raw errors. Two models with the same average can have opposite failures.
◎ EXAM POINTER
Compute signed errors, then MAD, RMSE and MAPE, plot the residuals and pick the model with the lowest operating
impact.
◍ IN PRACTICE
Model A's lower-looking summary hid a summer under-forecast of over 15 units a week.
QUICK RECAP · TOPIC 7
Error = actual − forecast; positive means under-forecast (stock-outs), negative means over-forecast (excess stock).
Raw errors cancel, so use absolute values (MAD) or squares (MSE, RMSE) or percentages (MAPE).
Example errors −5, +10, −2, +7: MAD 6, MSE 44.5, RMSE 6.67; RMSE above MAD signals outliers.
MAPE is scale-independent, so it compares categories; model B beat model A on MAD, RMSE and MAPE.
Always plot residuals; when metrics conflict, let the cost of stock-outs or of holding stock decide.

## Improving Accuracy

### 8           Improving Forecast Accuracy
*Topic 8 of 8 · Serves Learning Objective 3*
IN ONE LINE
Test a model on data it has not seen, read the pattern of its errors, trace large errors to one of four root causes
and fix the model or the forecast accordingly, as part of a continuing review.

### Why This Matters
Actual sales at the drone retailer's flagship hub are shattering expectations after a neighbouring competitor
unexpectedly closed its store. Models that rely on history alone now cause large stock-outs, because past
patterns no longer reflect present conditions. Comparing actual results with historical averages shows the size of
the spike, and its size signals a systematic market displacement and not routine statistical noise. Consider a
retailer whose model fits past sales almost perfectly, reproducing every past peak with statistical precision. Yet
when used to forecast next quarter, the predictions depart sharply from actual demand. Why does historical
accuracy fail in production? Fitting past data well only proves the model learned the past, not that it can foresee
the future.
> *TRAININGANDTESTD ATA , ERROR PAT TERNSANDRO OT CAUSES*
A good fit to the past is not a forecast                                                                   Four root causes, four responses
Training set                                                    Test set        data recording error
estimates the parameters                                          held back, unseen   correct the data
exceptional one-time event
forecast the test window only; out-of-sample error = actual − forecast
document it; do not distort the model
gives an honest picture of real forecasting capability
structural market shift
Overfitting                                                   quantitative baseline plus managerial judgement
training error very low, test error high: the model memorised the noise
of the past and learned no real demand drivers; aim to shrink the                       omitted explanatory variable
generalisation gap, not to maximise historical fit
re-estimate the model with the missing driver
Reading the error sequence                                                                  do not let an algorithm discard outliers or refit automatically:
investigate each large error with a decision tree first
Error pattern                                          Signals
random around zero                                     unavoidable uncertainty                                                      the transcript says "re-activate the model": read as re-estimate
persistent bias                                        constant over or under prediction
cyclic by calendar                                     missed seasonality
growing in size                                        variance expansion
*Figure 8.1 The training and test sets, overfitting, the error patterns and the four root causes and their responses are the video's.*

### Testing on Unseen Data
To judge real predictive power, historical data is separated into two parts. The training set is used only to estimate
the model parameters. The test set is held back and kept hidden from the model during estimation. Evaluating
forecasts on this unseen window gives an honest, realistic baseline of real-world forecasting capability. With the
split made, the model forecasts only the test horizon, and the forecast error for each period is the actual
observation minus the prediction. This out-of-sample error sequence exposes true performance and is the raw
signal for systematic error diagnosis. Comparing training error with test error shows the model's structural health.
When training error is very low but test error is high, the model has overfitted: it memorised the noise of the past
and did not learn the underlying demand drivers. Real forecasting ability needs a smaller generalisation gap and
not a better historical fit.

## Improving Accuracy

### Reading the Pattern of Errors
Forecast errors carry diagnostic signals, so they are not at once collapsed into one summary number; instead the
direction and size of the sequence are inspected. A run of errors clustering on one side of zero shows a
systematic flaw, while random fluctuations around zero reflect unavoidable uncertainty. Systematic errors take
recognisable forms. Persistent bias is constant over- or under-prediction. Missed seasonality shows as cyclic
error patterns that follow calendar periods. Variance expansion is error size growing over time. Naming the
pattern shows which analytical component the model lacks.

### Diagnosing the Root Cause
When a large error occurs, automatic adjustment can be dangerous. A root cause investigation uses a diagnostic
decision tree, because large errors come from four sources: data recording errors, exceptional one-time events,
structural market shifts and omitted explanatory variables. Each needs a different correction. Take a large spike
in week 15: actual sales reached 2,000 units against a forecast of 800, an error of 1,200. Naive algorithms discard
the outlier or refit the parameters automatically; the professional protocol is to investigate. If the spike came from
an unplanned social media mention, it is an unrepeatable exception that is documented without distorting the
core model parameters. When errors show systematic patterns because drivers are missing, the model itself
must be re-estimated (the transcript says "re-activate") and not patched by hand. For example, if promotional
weeks consistently cause under-prediction, the regression equation is extended: adding explicit indicator terms
for promotional activity captures the causal driver directly and permanently removes the systematic bias.
Historical models rely on past relationships, so when structural changes occur, such as a competitor opening
nearby, history loses relevance. The statistical model then supplies a rigorous baseline while expert judgement
adds structured adjustments for forward-looking market shifts that the data have not yet captured.
> *THE WEEK 15 SPIKE AND THE GOVERNANCE CYCLE*
A spike and what to do with it                                             Competing models and the governance cycle
Week 15                                                                        Units                  compare exponential smoothing, causal regression and machine learning on the
same test horizon with identical metrics; pick on out-of-sample consistency
Actual sales                                                                   2,000                                              and lower error variance
Forecast                                                                       800
Error                                                                          +1,200
weekly: track errors against threshold baselines
an unplanned social media mention: an unrepeatable exception, documented
without changing the core model parameters
recurring pattern: quarterly model re-estimation
if promotional weeks keep causing under-prediction, add a promotion
indicator to the regression: it captures the driver and removes the bias
isolated shift: immediate domain review
when a competitor opens or closes nearby, history loses relevance: the
model gives the baseline, expert judgement adds structured adjustments         back to tracking: a closed loop
The opening case                                              forecasting accuracy is not a one-off project: market conditions, consumer
a rival's closure sent sales far above historical averages: a systematic             behaviour and competitors change, so models are reassessed continuously
market displacement, not routine noise, so models built on past
patterns caused stock-outs
*Figure 8.2 The 2,000 and 800 units, the three responses, the model comparison and the weekly, quarterly and immediate review cycle are the video's;*
the error of 1,200 is derived.

## Improving Accuracy

### Competing Models and Continuous Governance
Model improvement needs continuous competition. Alternative methods are evaluated on the same test horizon
with the same accuracy metrics, and comparing exponential smoothing, causal regression and machine learning
models exposes their trade-offs. The better model is chosen on out-of-sample consistency and lower error
variance, so that the selection rests on objective evidence. Forecasting accuracy is not a one-off project but a
continuing governance cycle. As new sales data stream in each week, forecast errors are tracked against
threshold baselines. Recurring patterns trigger quarterly re-estimation of the model, while isolated shifts prompt
an immediate domain review. This closed-loop design keeps forecasting models adapting as retail environments
evolve.
◈ KEY IDEA
A strong historical fit often conceals overfitting, and testing on separated data gives an honest baseline of future
performance. Random errors fluctuate around zero, persistent directional patterns show the model omits causal
drivers and pairing quantitative tracking with documented expert judgement keeps forecasts reliable as markets
change.
⚠ COMMON PITFALL
Judging a model by how well it fits the past, or letting an algorithm discard or refit after a large error without finding
the cause.
◎ EXAM POINTER
Split into training and test data, forecast the test window, read the error pattern, classify the root cause and correct
the data, the event record, the judgement or the model.
◍ IN PRACTICE
A week-15 spike from 800 to 2,000 units was documented as a one-off and left the model alone.
QUICK RECAP · TOPIC 8
Estimate on the training set, evaluate on a hidden test set: out-of-sample error is the honest measure.
Low training error with high test error means overfitting: the model memorised noise.
Systematic patterns: persistent bias, missed seasonality, expanding variance; random scatter around zero is normal.
Four root causes: data error, one-time event, structural shift, omitted variable, each with its own response.
Track errors weekly; re-estimate quarterly for recurring patterns; review isolated shifts at once.
WEEK 10 · CONSOLIDATION

### Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO           What you should now be able to do                                           Where it was covered
1          Explain the sales forecasting process and identify patterns in sales data   Topics 1, 2 and 6 · Figs 1.1 to 2.2,
6.1
2          Apply key forecasting techniques to retail sales data                       Topics 3, 4, 5 and 6 · Figs 3.1 to
6.1
3          Evaluate and improve forecast accuracy                                      Topics 7 and 8 · Figs 7.1 to 8.2

### The Module in Brief
Long supply lead times force retailers to commit inventory early, and an analytical forecast bridges the gap by
reducing demand uncertainty. Historical sales set the baseline, adjustments for promotions and market forces
give a calibrated projection and a comparison of actual sales with the projection exposes systematic planning
errors that refine later replenishment and purchasing. Retail planning needs a structured forecasting pipeline, not
guesswork: decomposition splits sales into level, trend and seasonal components, and isolating these patterns
guides the choice of model. Regression uses historical observations to estimate how sales relate to explanatory
variables; a small simple regression can be done by hand to understand slope and intercept, while Excel estimates
multiple regression coefficients from larger data sets and the equation supports forecasting but must be checked
against actual sales and read with care. Single sales spikes mislead inventory planning, so averaging past periods
extracts a reliable baseline that moves forward as fresh numbers arrive and suits steady replenishment, whereas
rapid trends or seasonal spikes need other models. Fixed windows discard past data abruptly; exponential
smoothing keeps all history by reducing older weights smoothly, a smoothing parameter shares the weight
between the latest observation and historical momentum and testing candidate values against MAPE minimises
deviation. Trend describes the longer-term direction of sales and seasonality describes recurring changes at
regular known intervals, so the patterns must be recognised before choosing how to forecast them. Positive and
negative errors cause different operating failures, low error totals can cancel and hide real inventory risk, MAD
measures the average size of a miss, RMSE penalises larger errors and residual plots uncover hidden seasonal
patterns. A strong historical fit often conceals overfitting, testing on separated data gives an honest baseline,
random errors fluctuate around zero while persistent directional patterns show omitted causal drivers and pairing
quantitative tracking with documented expert judgement keeps forecasts reliable as markets change.
The Module Summary adds the practical capabilities: formulating a formal forecasting problem tailored to the
retail decision to be supported, auditing sales data for trends, seasonal fluctuations and structural patterns and
selecting and applying suitable quantitative models to estimate future volume. After estimation, learners compare
predicted figures with actual outcomes, read error metrics to find the root causes of poor performance and bring
qualitative business intelligence and managerial judgement into purely statistical outputs. Four principles guide
the work. Forecasts give the baseline estimates that align supply chain, inventory and marketing resources with
future demand. The right technique depends on the sales pattern and on how rich the data are. Moving averages
give a clean baseline by smoothing short-term noise, and exponential smoothing refines this by giving more
weight to recent sales. No single technique fits every retail scenario or product category.
WEEK 10 · CONSOLIDATION
THEMODULE AT AGLANCE
From sales history to a forecast you can trust
Process                             Methods                                      Accuracy                     Improvement
define the problem, check               regression, moving                        signed error, MAD, RMSE,          test on unseen data,
the data, recognise                 average, exponential                       MAPE and residual plots           diagnose root causes,
level, trend, seasonality             smoothing, trend and                                                          review continuously
seasonality
no single technique fits every product: match the method to the pattern and the data
Forecasts support decisions: they do not replace managerial judgement
Figure M1 Process, methods, accuracy and improvement: four steps from sales history to a forecast you can trust.
Glossary and Self-Check
Term                                     Definition                                                                                                    Topic
Alpha (smoothing constant)               The weight, between 0 and 1, on the latest actual in exponential smoothing                                    5
Causal method                            A forecast built from external drivers such as price or advertising                                           2, 3
Decomposition                            Splitting sales into level, trend, seasonal and irregular components                                          2, 6
Factor adjustment                        Moving a historical baseline for quantified internal and external drivers                                     1
Forecast error                           Actual minus forecast; positive is an under-forecast, negative an over-forecast                               7
Level                                    The underlying baseline volume around which sales move                                                        2
MAD                                      Mean absolute deviation: the average size of a miss in original units                                         7
Term                                     Definition                                                                                                    Topic
MAPE                                     Mean absolute percentage error: the average of absolute error divided by                                      5, 7
actual demand
Moving average                           The equal-weight mean of the last n periods, slid forward each period                                         4
Multiple regression                      Regression of sales on two or more explanatory variables at once                                              3
Overfitting                              A model that fits training data closely but fails on unseen data                                              8
Qualitative method                       A forecast from judgement: expert opinion, surveys, the Delphi method                                         2
Residual plot                            Errors plotted over time to reveal bias or seasonal patterns                                                  7
RMSE                                     Root mean squared error: penalises large misses, in original units                                            7
WEEK 10 · CONSOLIDATION
Term                                   Definition                                                                         Topic
Seasonality                            Movement that recurs at a regular known interval                                   2, 6
Simple regression                      Regression of sales on one explanatory variable: a fitted line                     3
Test set                               Data held back from estimation to judge real forecasting ability                   8
Time series method                     A forecast that projects past sales patterns forward                               2
Training set                           Data used only to estimate the model parameters                                    8
Trend                                  The longer-term direction of sales                                                 2, 6
Under-forecast                         A forecast below actual demand, leading to stock-outs                              7

### Self-Check
Ungraded practice. Answer from memory first, then check.
**Q1.** Starting from a baseline of 5,000 units, a promotion adds 8%, a competitor takes 5% and a trend adds 10%. Find the
> multiplicative forecast.
> 5,643 units. 5,000 × 1.08 × 0.95 × 1.10.
**Q2.** Name the six stages of the forecasting process and the four parts of a problem definition.
> Define the problem, check the data, recognise patterns, select a technique, estimate, decide. A definition gives the product, store
> or channel, horizon and decision.
**Q3.** With ŷ = 145 − 2.5 x, forecast sales at a price of $15 and explain the slope.
> 107.5 units. Each $1 price rise lowers sales by 2.5 units, other factors unchanged.
**Q4.** Why is a regression forecast at $25 unreliable if prices in the data ran from $11 to $17?
> It is an extrapolation outside the observed range; relationships may not hold there.
**Q5.** Sales are 561, 640 and 725, then January is 710. Find the forecasts for January and February.
> 642 and about 692. 1,926 ÷ 3; (640 + 725 + 710) ÷ 3.
> WEEK 10 · CONSOLIDATION
**Q6.** Actual sales are 700, the previous forecast is 650 and alpha is 0.30. Find the next forecast.
> 665 units. 0.30 × 700 + 0.70 × 650.
**Q7.** How is alpha chosen, and what happens as it rises?
> By testing candidates on held-back data with MAPE. A higher alpha reacts faster to recent sales; a lower alpha smooths more.
**Q8.** Distinguish trend from seasonality and say how each is spotted.
> Trend is the longer-term direction; seasonality repeats at a known interval. Plot several years, smooth to see the trend and
> compare the same periods across years.
**Q9.** Errors of −5, +10, −2 and +7: find MAD and RMSE and say what the gap means.
> MAD 6 and RMSE about 6.67. The gap shows that large errors are present.
**Q10.** A model fits the past almost perfectly but misses next quarter. Name the problem and the safeguard.
> Overfitting. Evaluate on a hidden test set and compare training with test error.
