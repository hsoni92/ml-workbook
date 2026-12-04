# Module 12: Forecasting, Attribution and AI in Commerce

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Demand Forecasting Fundamentals
  - **1.** Why forecast demand?
  - **2.** Simple forecasting methods and accuracy
- **Part B.** Lesson 2 · Seasonality Analysis
  - **3.** Detecting seasonal patterns
  - **4.** Planning for seasonality
- **Part C.** Lesson 3 · Revenue Attribution Basics
  - **5.** Single-touch against multi-touch attribution
  - **6.** Choosing an attribution model
- **Part D.** Lesson 4 · Recommendation Systems and AI-Enabled E-Commerce Intelligence
  - **7.** How recommendation systems work
  - **8.** AI beyond recommendations
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK12 · F RO NT M ATTE R
This module covers forecasting demand, understanding attribution and how AI is applied in e-commerce. Learners
explore forecasting fundamentals, seasonality, attribution models and AI-enabled commerce intelligence, including
recommendation systems.
The module looks ahead in three ways. It predicts demand before it happens, works out which marketing touchpoint
deserves credit for a sale and asks what AI adds to everything earlier in the course. Forecasting is organised data and
grounded guessing, not fortune telling, and even a simple moving average of the last few weeks is often a good start
if it is judged honestly with an error metric such as MAPE. In the Introduction a regional manager at a stationery chain
insists that demand for a popular pen will obviously double next month, on a gut feeling about the back-to-school
season. Two years of actual data put the real seasonal bump nearer 40% than 100%, and that one testable number
avoided both an overstock and a costly stock-out. Seasonality needs at least two full cycles: a garden supplies retailer
sees a sharp fertiliser spike in March and plans a much bigger order for the next year, but the two earlier years show
the spike was a one-off tied to unusual weather. In attribution, a skincare brand's last-click view shows an influencer
partnership driving almost no direct sales, while a multi-touch view shows the same partnership early in the purchase
journeys (the Introduction says most of them, and Video 5 gives 40% of converting paths). The right model depends on
the business's own journey length, not on finding a perfect one. The module closes with recommendation systems
and AI, which are mostly an advanced and enhanced version of what the course has covered: they automate and
scale the same underlying questions without replacing the fundamentals.
Four ideas run through it. Operational decisions should rest on historical patterns and not on intuition, and a forecast is
a probability range whose value is judged against a simple baseline. Seasonal surges mislead unless they are verified
across multiple full cycles, and confirmed seasonality is worth a plan that covers preparation, peak and clearance. An
attribution model is a deliberate set of assumptions about credit, and the same data under different rules gives
different budgets, so the model should fit the journey and be kept consistent. And AI recognises historical patterns
very fast but lacks context in unprecedented events, so its success depends on data quality, question clarity and
human oversight together.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Explain demand forecasting fundamentals and evaluate forecast accuracy.
  - **2.** Detect seasonality and adjust business plans accordingly.
  - **3.** Explain attribution models and choose one appropriate for the business.
  - **4.** Explain how recommendation systems and AI are applied in e-commerce.
Three Ideas the Module Keeps Returning To
I DEA 1I DEA 2I DEA 3
Evidence O ver Intuitio n                       Mo dels Are Cho ices                   Keep a Perso n in Charge
A forecast grounded in history, stated as a   Attribution rules, simple methods and AI   Automation scales routine work; people
range, beats a gut feeling.            each carry assumptions: pick, test and     guard the cases the data never saw.
keep them on purpose.
WEEK12 · F RO NT M ATTE R
Topic Map
Topic        What it covers                                                                                  Lesson       Serves
  - **1.** Intuition against data; the four-stage pipeline; forecasts as ranges; decisions fed by a        1            LO 1
forecast; forecast value added
  - **2.** Moving, weighted and exponentially smoothed averages; MAPE; bias; a four-step                   1            LO 1
selection framework
  - **3.** Spikes against seasons; the two-year rule; time scales; three categories; autocorrelation       2            LO 2
  - **4.** Three phases and five pillars; lead times; working back from a peak; markdown calendar;         2            LO 2
post-mortem
  - **5.** Credit weights; last click, first click, linear and time decay; algorithmic models; a           3            LO 3
skincare example
  - **6.** Models give opposite budgets; decision rules; consistency; parallel testing; governance         3            LO 3
  - **7.** Sparsity and cold start; collaborative and content-based filtering; the hybrid score; limits    4            LO 4
  - **8.** Five AI applications; three pillars; a pricing failure; human-in-the-loop thresholds;           4            LO 4
feedback loops
Beyond the Videos
Activity                               What it involves                                                               Time
Practice quizzes                       One after each of the four lessons, based on the lesson content                —
Reference 1                            Judah Phillips, Ecommerce Analytics: Chapter 11 (Attribution) and Chapter      —
16 (The Future of Ecommerce Analytics)
Experiential lab                       Forecast demand and use GenAI-assisted recommendation workflows                60 mins
Live session                           Interpreting forecasts; discussion on attribution challenges and AI            60 mins
applications in e-commerce
WEEK12 · F RO NT M ATTE R
Key Terms and Formulas at a Glance
Dem and f o recast                                                          Fo recast value added
A probability range for future demand.                                      Accuracy gain over a simple baseline.
Mo ving average                                                             Expo nent ial sm o o t hing
Mean of the last n periods.                                                 Forecast updated by a share of the error.
MAPE                                                                        Fo recast bias
Mean absolute percentage error.                                             Systematic lean in signed errors.
Seaso nalit y                                                               Aut o co rrelat io n
Demand that recurs at calendar intervals.                                   A series' correlation with itself at a lag.
Last and f irst click                                                       Linear at t ribut io n
All credit to one end of the path.                                          Equal credit to every touch.
Tim e decay                                                                 Co llabo rat ive f ilt ering
More credit to touches near purchase.                                       Recommends from similar users' actions.
Co nt ent -based f ilt ering                                                Hum an in t he lo o p
Recommends from item attributes.                                            People review high-risk automated decisions.
The Formulas Worth Memorising
Result                            Formula                                                                 Worked instance
Moving average                    F(t+1) = (sum of the last n values) ÷ n                                 410 ÷ 4 = 102.5 units
Exponential smoothing             new forecast = old forecast + α × error, 0 < α < 1                      high α adapts fast
MAPE                              average of |error| ÷ actual, as a percentage                            12% against 10%
Demand model                      level and trend + seasonal effect + random noise                        spike in one cycle of three: noise
Credit weights                    Σ cᵢ = 1; linear cᵢ = 1 ÷ n                                             four touches: 25% each
Time decay                        wᵢ = e^(−λ Δtᵢ)                                                         day 8 weighs most
Hybrid score                      α × collaborative + β × content-based                                   new item: α = 0
AI effectiveness                  data quality × question clarity × human oversight                       any zero gives zero
102.5                                  2.5×                                $500,000                                  12%
units forecast for week 5 by a         electronics' December sales         influencer revenue under                  social media's credit under
four-week moving average               against the baseline: a             linear attribution, against               time decay, against 0.5%
genuine season                      $27,000 under last click                  under last click
WEEK12 · TO PI C1 · W HY FO RE CA ST DEMA ND
P AR T A · L ES S O N 1 · D EM AND FO R EC AS T I NG FU ND AM ENT AL S
Why Forecast Demand?
Topic 1 of 8 · Serves learning objective 1
IN ONE LINE
A demand forecast turns history into a range that balances stock-outs against excess stock, drives decisions
across the business and earns its place only if it beats a simple baseline.
Why T his Matters
A regional manager pushes to double the order of trail cameras on pure intuition, but the history says otherwise. Every
operational decision is a wager on future demand, and the manager assumes demand will double for the whole
month. Two years of data show a 40% lift concentrated strictly in the first two weeks, so double the stock piles up
unsold through weeks three and four. A data-driven competitor orders precise quantities, keeps stock flowing and
avoids tied-up working capital. The intuitive forecast was wrong in both magnitude and timing: the video puts the cost
at about $50,000 of excess inventory and a risk of heavy markdowns.
INTUITIONAGAINSTD ATA , THE PI PE LI NEANDWH AT A FO RE CAST FE EDS
Intuition against data: four weeks of back-to-school demand                                          One forecast feeds the whole business
gut feeling: demand doubles for four weeks
Staffing
2×                      2×                     2×                     2×              5,000 peak orders a day: hire 12 temporary workers
two years of history: a 40% lift in weeks 1 and 2 only
1×                     1×              Pricing
1.4×                    1.4×
planned week-3 markdown (25% off lifts sales 60%) beats a
panic 50% sale later
ordering for double leaves boxes unsold through weeks 3 and 4
the video: 60% excess stock and $50,000 of idle inventory
Bounded error
(the schematic 2× against 1.4× and 1× implies 40% unsold: see the QA note)
staff and safety stock sized to a 4,500 to 5,500 range
absorb volatility
magnitude and timing can both be wrong
Probabilistic                                                   Forecast value added (FVA)
Past data                  Patterns                 forecast                 Decision
machine learning error 8% against a simple baseline's 10%:
a 2-point gain; adopt it only if the gain pays for
maintaining the model
a forecast is a range, like a 60% chance of rain: demand of
900 to 1,100 units gives context for the safety buffers
Figure 1.1 The 40% lift, the 900 to 1,100 range, the 5,000 and 12 workers, the 25% and 60% and the 8% against 10% are the video's; the
60% excess does not recompute (see the QA note).
A Four-Stage Pipeline, and a Forecast Is a Range
Forecasting turns historical records into confident operational actions through four stages: raw past data, pattern
recognition, a probabilistic forecast and a firm decision. The structure replaces guesswork with data, so every order
and budget rests on evidence. Pattern recognition looks for repeating patterns such as seasonality, trends and
cyclical behaviour. By isolating them from random noise, we can model future behaviour much more accurately: the
pen demand did not double randomly, it followed a repeating two-week seasonal surge. A forecast is never a single
precise point. It is a range of uncertainty, just as a meteorologist forecasts a 60% chance of rain and not a particular
downpour. Demand forecast as a probability distribution (say, between 900 and 1,100 units) gives managers the
context for building safety buffers. The range allows dual optimisation of two costly failures. Overestimating demand
creates excess inventory and ties up capital; underestimating creates stock-outs, lost revenue and dissatisfied
customers. With a clear range, decision makers position inventory to minimise the combined cost of both.
WEEK12 · TO PI C1 · W HY FO RE CA ST DEMA ND
What a Forecast Feeds, and Forecast Value Added
Forecasts feed decisions across the enterprise: warehouse staffing, procurement schedules, promotion timing and
revenue planning. In a fulfilment centre, a forecast of 5,000 daily peak orders translates directly into hiring 12
temporary warehouse workers. Forecasting also turns pricing and markdowns from reactive panic into proactive
revenue management. For slow-moving jackets, elasticity models show that a 25% discount boosts sales by 60%; a
planned markdown in week three, based on forecast residual demand, clears stock at higher margins than a frantic
50% clearance later. Forecasts do not need to be perfect to be highly effective. Demand will fluctuate around expected
values, but because staffing and safety stock are sized to a bounded range (4,500 to 5,500 orders), the operation
absorbs volatility without emergency labour or shipping delays. Finally, organisations must evaluate forecast value
added (FVA) to make sure analytical complexity earns its keep. A machine learning model with 8% error against a
simple historical baseline with 10% error gains only 2 points of accuracy; if that gain does not offset the cost of
maintaining the model, the simpler model is the better business decision.
◈ KEYI DE A
Operational decisions must rest on historical patterns and not on intuition. Forecasts are probability ranges that
balance stock-out risk against carrying cost, and FVA must exceed the cost of maintaining the model.
⚠ CO MMO NPITF ALL
Getting the timing wrong as well as the size: ordering for a flat double demand across four weeks when the lift lasts
two.
◎ E XAM POI NT ER
Name the four stages, state a forecast as a range, show how it drives staffing, procurement and markdowns and test
a complex model against a simple baseline by FVA.
◍ INP RAC TICE
A planned week-three markdown on slow-moving jackets cleared stock at better margins than a 50% clearance sale
later.
QUICKREC AP · TOPIC1
A 40% lift in two weeks, not a double over four: history beat intuition.
Pipeline: past data, patterns, probabilistic forecast, decision; a forecast is a range such as 900 to 1,100.
5,000 peak orders a day means 12 temporary workers; a 25% markdown lifts sales 60%.
FVA: 8% error against a 10% baseline gains 2 points; keep it only if that pays for the model.
WEEK12 · TO PI C2 · SI M PLE ME THO DSA ND ACCU RA CY
  - **2.** Simple Forecasting Methods and Accuracy
PA RT A · TO PI C2OF8 · SE RV ES LE A RNI NG O BJ EC TI VE1
IN ONE LINE
Moving averages smooth noise into a usable forecast, MAPE and bias measure how good it is and a complex
model is justified only when its gain beats its cost.
Why T his Matters
Engineering wants weeks to deploy a complex predictive algorithm for reordering waterproof jackets across five hubs.
A quick check of the existing four-week moving average shows its error is already low. Spending large resources for a
tiny gain in accuracy is not always worth the operating cost, so we must compare forecasting methods and measure
their real accuracy. Every business faces the same challenge: how to predict future demand before orders arrive. A
retail bookstore that orders too few copies disappoints customers and loses revenue, while ordering too many locks
capital in idle stock. Look at four weeks of recorded demand, which bounces between 95 and 110 units. That
fluctuation is random noise. Apply a sliding window over the recent past and individual anomalies cancel out, exposing
the smooth underlying demand level.
MOVINGAVE RA GES , ACCU RA CYAND BI AS
Forecasting week 5 from weeks 1 to 4                                                     Accuracy, bias and when to stop
  - **110.** MAPE = average of |error| ÷ actual, as a percentage
  - **105.** scales error to volume: compares products and stores
  - **100.** 102.5                                         lower is better
95
Bias = average of signed errors
a 12% MAPE can still sit 5% below demand every week
wk 1               wk 2                wk 3                wk 4                                   and cause chronic stock-outs; fix it with a constant offset
simple moving average: F(t+1) = (sum of the last n values) ÷ n
4-week average                  Machine learning
(100 + 110 + 95 + 105) ÷ 4 = 410 ÷ 4 = 102.5 units
naive forecast: next week equals this week: 105 (it chases noise)            Annual MAPE             12%                             10%
weighted average: weights 0.5, 0.3 and 0.2 favour recent weeks
Cost                    negligible                      6 weeks of work
(0.5 ÷ 0.2 = 2.5 times, where the video says five)
exponential smoothing: new forecast = old forecast + α × error                     four steps: set the acceptable error; deploy the simplest method;
check MAPE and bias; test complex models only if MAPE
α between 0 and 1: high adapts fast, low keeps memory
exceeds the limit, and adopt them only if gains beat costs
weekly demand bounces between 95 and 110: that is random noise
moving averages were once computed by hand and still drive
automated supply chains
Figure 2.1 The four weeks (100, 110, 95, 105), the 102.5, the 105 and the 12% against 10% are the video's; the video's "five times" for the weights 0.5 and 0.2 is 2.5
(see the QA note).
T he Simple Methods
The simple moving average forecasts the next period, F(t+1), by summing the actual demand of the most recent n
periods and dividing by n; the window size n sets how much history counts, and every observation in it has equal
weight. For the bookstore, a four-week average of weeks 1 to 4 (100, 110, 95 and 105) sums to 410, so the week-5
forecast is 410 ÷ 4 = 102.5 units. The simplest benchmark is the naive forecast: next period equals this period, so
week 5 would be 105. It is instant to compute but reacts strongly to random noise, while the four-week average gives
a stable baseline. A drawback of the simple moving average is that it treats data from four weeks ago the same as
last week's, although recent observations usually carry fresher information. The weighted moving average assigns
chosen weights to past periods: weights of 0.5, 0.3 and 0.2, for example, give last week more importance than three
weeks ago. Exponential smoothing is an elegant alternative that needs no list of weights or long history: it updates the
previous forecast by adding a fraction of the latest forecast error, set by one smoothing constant α between 0 and 1. A
higher α adapts quickly to recent shifts; a lower α keeps a strong memory of history.
WEEK12 · TO PI C2 · SI M PLE ME THO DSA ND ACCU RA CY
Measuring Accuracy: MAPE and Bias
To decide which method works best we need a standard measure. Mean absolute percentage error (MAPE) is the
average forecast error as a percentage of actual demand. Because it scales error to volume, it allows direct
comparison across products, stores or time scales, and a lower value means higher accuracy. Take a bookstore
judging models over a year. A simple four-week moving average reaches a MAPE of 12%, which comfortably meets
reordering needs. A complex machine learning model tested on the same title cuts it to 10%, but those two points took
six weeks of custom engineering, infrastructure overhead and continuous retraining. Accuracy is not the whole story:
also check forecast bias, which shows whether errors lean in one direction. MAPE averages absolute sizes, while
bias averages signed errors. A forecast with a decent 12% MAPE might consistently run 5% below actual demand,
leading to chronic stock-outs. Unlike random noise, systematic bias is easily corrected with a constant offset.
Choosing a Method: Four Steps
Follow a four-step framework. First, define the acceptable error threshold for your operating context. Second, deploy
the simplest applicable method, such as a simple moving average. Third, evaluate both MAPE and forecast bias.
Fourth, only if MAPE exceeds the acceptable limit, evaluate complex models and adopt them only if the accuracy gain
outweighs the implementation cost. The lasting strength of simple forecasting lies in its balance of clarity, speed and
reliability: long before computers, weather forecasters and inventory planners calculated moving averages by hand,
and the same core idea drives automated supply chains today. Master simple methods first, track accuracy alongside
bias and add complexity only when business impact demands it.
◈ KEYI DE A
Averages reveal the stable trend under random noise, MAPE expresses error as a percentage of demand and simple
methods often meet inventory needs at low cost.
⚠ CO MMO NPITF ALL
Judging a model by MAPE alone. A forecast with a respectable error can still lean 5% low every week and starve the
shelf.
◎ E XAM POI NT ER
Sum the last n values and divide by n, state the weights or the α used, compute MAPE and bias, then apply the four
steps before recommending a complex model.
◍ INP RAC TICE
A bookstore kept its four-week average at 12% MAPE rather than spend six weeks of engineering to reach 10%.
QUICKREC AP · TOPIC2
Moving average: (100 + 110 + 95 + 105) ÷ 4 = 102.5; naive: 105; weighted and exponential versions favour recent
data.
MAPE is the average absolute error as a percentage of actual; bias averages signed errors and is fixed with an
offset.
Four steps: set a threshold, start simple, check MAPE and bias, add complexity only if it pays.
WEEK12 · TO PI C3 · SE A SO NA L PATTE RNS
P AR TB · L ES SON2 · S EAS O NAL ITY ANAL YSIS
Detecting Seasonal Patterns
Topic 3 of 8 · Serves learning objective 2
IN ONE LINE
A single spike is noise until it repeats: confirm seasonality across at least two full years, and with
autocorrelation, before you plan around it.
Why T his Matters
A surge in March sales looks like a new seasonal trend, but three years of transactions show it was a one-off warm-
weather event: earlier years had flat March demand. A garden supplies retailer sees fertiliser demand jump to 500
units against a baseline of 120 and is tempted to triple next March's order. Earlier Marches had only 120 and 110 units,
so the surge occurred in one cycle out of three, driven by an unusually early warm spring. Ordering 750 units would
have left nearly 400 unsold, tying up working capital and risking product degradation. The rule of demand planning is
that a single observation is noise until proven otherwise.
AS PI KE AGAINSTASEASON , ANDTH RE EC AT EGO RI ES
Is the March spike seasonal? Look at three Marches                                                      Three categories, three shapes
two Marches ago                             120 units                                                Electronics
strong annual season: December at 2.5 times the baseline
last March                                 110 units
Apparel
the spike year                                                                           500 units   spring and autumn peaks; irregular July surges are
promotional noise
one cycle in three: an unusually warm spring, not seasonality
Grocery staples
ordering 750 on the spike would leave stock unsold (the video: nearly 400)
no annual season, a strong weekly rhythm
demand = level and trend + seasonal effect + random noise
true seasonality repeats at the same calendar point across full cycles;
Autocorrelation at lag L
two years is the minimum: one year has one observation per period
a coefficient near 0.8 at a 12-month lag confirms strong
time scales: weekly (weekends), monthly (paydays), annual (weather,                                      annual seasonality and removes eyeballing bias
Diwali and Easter, whose dates move)
myths: a spike is a season; a high average proves one; the eye
act on it: pre-position stock, book logistics, set prices, time campaigns                               is enough; one category's season applies to another
review historical baselines every year
Figure 3.1 The 500, 120 and 110 units, the 2.5 times and the 0.8 are the video's; the video's "nearly 400 unsold" does not follow from 750
units (see the QA note).
What Seasonality Is, and the T wo-Year Rule
Seasonality is a structural component of a time series that recurs at regular calendar intervals because of cyclical
external drivers such as weather, holidays or business schedules. Observed demand is a baseline level and trend, a
recurring seasonal effect and random noise. True seasonality needs consistent repetition at the same calendar point
across several full cycles. Two years is the minimum: one year shows only one observation per calendar period, so
without a second year you cannot tell whether a December peak is an annual holiday cycle or a one-off promotional
flash. Seasonality works on several scales: weekly cycles follow weekend behaviour, monthly cycles follow paydays
and annual cycles follow weather and festivals such as Diwali or Easter, whose dates shift each year. Confirmed
seasonality drives execution: pre-positioning inventory ahead of peaks, securing logistics capacity, adjusting pricing
and timing marketing campaigns.
WEEK12 · TO PI C3 · SE A SO NA L PATTE RNS
T hree Categories, Autocorrelation and Misconceptions
Three contrasting categories show how detection works. Electronics has clear, strong annual seasonality, with
December sales surging to 2.5 times the baseline. Apparel has dual peaks in spring and autumn, but irregular July
surges are promotional noise. Grocery staples show virtually no annual seasonality but a strong weekly rhythm. Visual
inspection works for obvious surges; subtle or noisy patterns need autocorrelation, which measures how strongly a
demand series correlates with itself shifted by a fixed lag L. A coefficient close to 0.8 at the annual lag confirms strong
annual seasonality with high confidence and removes the bias of eyeballing. Four misconceptions to unlearn. First, a
single large spike is not seasonality; it is an anomaly until it repeats. Second, a high overall average can be skewed by
one outlier year, so consistency across cycles is mandatory. Third, visual inspection fails on weak signals, so verify
with autocorrelation. Fourth, never assume seasonality in one category applies to another. In practice: gather at least
two full years of clean history, plot it on an aligned calendar grid, isolate promotional anomalies, confirm subtle
patterns with autocorrelation, turn the verified timing into lead-time buffers and review the baselines every year.
◈ KEYI DE A
Isolated surges mislead planners. Verify patterns across multiple full cycles, separate trend, seasonal effect and
noise and confirm periodicity with autocorrelation before changing procurement.
⚠ CO MMO NPITF ALL
Reading one big month as a season, or assuming one category's calendar fits another's. One cycle in three is an
anomaly.
◎ E XAM POI NT ER
Gather two or more years, plot on an aligned calendar, strip promotional noise, confirm with autocorrelation, then
turn the verified timing into lead-time buffers.
◍ INP RAC TICE
A warm-spring surge to 500 units looked like a season; the two earlier Marches had 120 and 110, so a tripled order
would have been left on the shelf.
QUICKREC AP · TOPIC3
Demand = level and trend + seasonal effect + noise; a single observation is noise until proven otherwise.
Two years is the minimum; scales: weekly, monthly, annual (Diwali and Easter move).
Electronics: December 2.5 times the baseline; apparel: two peaks plus promotional noise; grocery: weekly only.
Autocorrelation near 0.8 at the annual lag confirms an annual season.
WEEK12 · TO PI C4 · PLA NNI NG FOR SE A SO NA LI TY
  - **4.** Planning for Seasonality
PA RT B · TO PI C4OF8 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
Plan every phase of the cycle, preparation, peak and clearance, by working backwards from the peak through
each pillar's lead time and learn from a post-mortem afterwards.
Why T his Matters
The winter peak ended three weeks ago, but hundreds of insulated coats still occupy the dispatch lines just as
summer tents arrive, so surplus collides with incoming high-margin stock. Without a calendar, off-season clearance
means guessing the depth and timing of markdowns, and every rushed decision traps capital in emergency
liquidation. A winter-wear brand whose peak goes perfectly can still find in March that unsold coats clog a third of the
warehouse and block the spring stock; forced into a desperate sale, it recovers far less than a planned strategy would
have.
WO RKI NG BA CK FRO MAJUNE PE AK
Working back from a June peak: three phases, five pillars
peak: June to August
mid-Feb                        1 Mar                       1 Apr                              1 Jun                                                         Sep
marketing launches            recruitment starts      inventory order deadline             peak season begins                                           markdown calendar
lead times: inventory 12 weeks, recruitment 8 weeks, marketing 6 weeks (general);
the example: a 10-week supplier lead time, 6 weeks to hire plus 2 to train
Summer outdoor retailer                                                               Planned markdown calendar after the peak
Item                                                               Units                               week 1                         15% off
Peak sales target                                                  120,000
week 2                                        30% off
Lead-time demand                                                   20,000
week 3                                                   40% off
Safety stock                                                       18,000
final                                                               50% off
Planned ending stock                                               − 10,000
a tiered markdown recovers more cash than one panic sale
Procurement need (derived)                                         148,000
ten days after the peak: a post-mortem on forecast variance,
inventory turns and stock-out logs
fulfilment headcount rises from 20 to 60 for three times the volume
Figure 4.1 The dates, the 120,000, 20,000, 18,000 and 10,000, the 20 to 60 headcount and the 15% to 50% markdowns are the video's; the 148,000 total is derived
and the dates do not match the stated lead times (see the QA note).
T hree Phases, Five Pillars and Lead T imes
Seasonality is predictable demand variation tied to time, weather or holidays. To manage the wave without costly
overstock or lost sales, structure operations into three phases: pre-season preparation, peak-season execution and
post-season clearance. A complete strategy also coordinates five pillars: inventory procurement, staffing ramp-up,
marketing spend, dynamic pricing and post-season clearance. If one fails, such as hiring staff too late, the whole
pipeline stalls under peak volume. Each pillar has its own lead time: inventory orders need about 12 weeks,
recruitment eight weeks and marketing campaigns six weeks to build momentum. Working backwards from peak
demand makes each decision take effect before the peak begins and turns lead times from hidden risks into
predictable milestones.
WEEK12 · TO PI C4 · PLA NNI NG FOR SE A SO NA LI TY
Worked Example: A Summer Outdoor Retailer
A summer outdoor retailer forecasts a 300% demand surge from June to August, targeting 120,000 peak sales, with a
ten-week supplier lead time. Lead-time demand is 20,000 units, safety stock 18,000 and planned ending stock 10,000,
so the procurement need is 120,000 + 20,000 + 18,000 − 10,000 = 148,000 units (derived from the video's
components). Working back from 1 June: the inventory order deadline is 1 April; recruitment begins on 1 March (six
weeks of hiring and two of training); marketing launches in mid-February. In the peak, execution centres on high-
velocity fulfilment: headcount rises from 20 to 60 to handle three times the normal volume, and pre-warmed marketing
traffic converts at full margin without emergency discounts. When demand falls in September, a planned four-week
markdown calendar starts: 15% off in week one, 30% in week two, 40% in week three and a final liquidation at 50%
off, which recovers more cash than a single reactive markdown.
A Cycle, Not an Event: Post-Mortem, Dynamic Saf ety Stock, Six Checks
A structured seasonal plan manages the product life cycle end to end: markdown tiers and inventory transitions are
scheduled so warehouse capacity stays clear, cash is released on time and incoming lines land without friction.
Seasonal planning is an iterative cycle. Ten days after the peak ends, leading retailers hold a formal seasonal post-
mortem, analysing weekly forecast variances, inventory turns and stock-out logs; the lessons feed next year's
demand models. Because seasonal patterns evolve, use dynamic safety stock that moves with seasonal forecast
confidence: a higher buffer protects uncertain peaks and a lower one after the peak releases working capital and cuts
off-season holding costs. Check any plan against six criteria: lead-time slack, forecast confidence alignment,
structured markdown calendars, early staffing ramps, pre-peak marketing momentum and mandatory post-mortem
reviews.
◈ KEYI DE A
Peak execution alone creates bottlenecks. Plan preparation, peak and clearance together, cover the surge and the
supplier delay in procurement, net off planned clearance stock, mark down in tiers and release capital with dynamic
buffers.
⚠ CO MMO NPITF ALL
Planning the peak and forgetting the clearance. Unsold seasonal stock blocks the next season's lines and is later
sold for far less.
◎ E XAM POI NT ER
Fix the peak date, subtract each pillar's lead time for its deadline, size procurement from demand, lead-time demand
and safety stock less planned ending stock and set the markdown tiers.
◍ INP RAC TICE
Unsold winter coats filled a third of a warehouse in March and blocked incoming spring stock: the cost of skipping
the third phase.
QUICKREC AP · TOPIC4
Three phases and five pillars; lead times of about 12, 8 and 6 weeks for inventory, hiring and marketing.
Example: 120,000 + 20,000 + 18,000 − 10,000 = 148,000 units; order by 1 April, hire from 1 March, market from
mid-February.
Markdowns: 15%, 30%, 40%, then 50% off; headcount 20 to 60.
Post-mortem ten days after the peak; dynamic safety stock; six checks.
WEEK12 · TO PI C5 · ATTRI BU TI ONMODE LS
P AR TC · L ES SON3 · R EVENU E AT TRIBUTIONB AS ICS
Single-Touch Against Multi-Touch Attribution
Topic 5 of 8 · Serves learning objective 3
IN ONE LINE
An attribution model is a rule for sharing the credit for a sale across the touches of a journey, and the rule you
choose decides which channels look valuable and so which get funded.
Why T his Matters
Marketing reports show influencer campaigns generating almost no direct conversions, tempting executives to cancel
the budget. But path data show the same posts at the start of 40% of high-value purchases, and cutting them on last-
click data would kill discovery at the top of the funnel. The central problem of attribution is that models are not
objective facts but structured frameworks that choose what to measure. Take a ten-day journey: day one, an
influencer post; day five, an organic search; day eight, a retargeting email; day ten, a $100 purchase. Four touchpoints
occur but only one purchase is recorded. Total conversion credit equals 1 (100% of revenue), and each touchpoint i
gets a weight ci so that the n weights sum to one. The function that assigns them matters because platforms auto-
optimise on credit: a model that gives early touches zero credit makes algorithms cut their spend, awareness shrinks
and the pool of future buyers dries up.
WHOGETSTHEC RE DIT FO RA $ 100 PU RC HASE ?
One journey, four touches, one $100 purchase: who gets the credit?
Day 1                                                Day 5                           Day 8                                              Day 10
influencer post                                      organic search                 retargeting email                                   purchase $100
A skincare brand's influencer channel
Model                     Day 1             Day 5             Day 8                  Day 10
last click
Last click                0%                0%                0%                     100%
$27,000
First click               100%              0%                0%                     0%
linear multi-touch
Linear                    25%               25%               25%                    25%
$500,000
Time decay                lowest            low               higher                 highest
return on ad spend: −82% under last click, +230% under linear
Day 1 is the influencer post, day 5 organic search, day 8 the                                       (both imply about $150,000 of spend: derived)
retargeting email and day 10 the purchase touch
influencers sit in 40% of converting paths
weights c₁ … cₙ must sum to 1 (100% of revenue)                                              cut them and top-of-funnel discovery collapses
last click: c ₙ = 1; first click: c₁ = 1; linear: cᵢ = 1 ÷ n;
algorithmic models (Shapley values, Markov chains) assign credit
time decay: wᵢ = e^(−λ Δtᵢ), Δt = time before conversion
by incremental lift: for long journeys and large data sets
Figure 5.1 The journey, the 25% each, the $27,000 and $500,000 and the −82% and +230% are the video's; the $150,000 of spend is
implied by them.
WEEK12 · TO PI C5 · ATTRI BU TI ONMODE LS
Single-T ouch and Multi-T ouch Models
Single-touch models give all the credit to one node. Last click sets cn = 1 and all earlier weights to zero, favouring
high-intent late channels such as paid search. First click sets c1 = 1, crediting top-of-funnel channels such as
influencers and ignoring the closing touches. Multi-touch models spread credit along the path. Linear (even-split)
attribution gives every touchpoint ci = 1 ÷ n, so each of the four nodes gets 25%. Because recency often goes with
purchase intent, time decay applies an exponential decay, wi = e−λ Δt i, where Δt is the time before conversion:
touches nearer the purchase get exponentially more credit while early visibility is kept. The trade-offs: last click
ignores awareness, first click ignores conversion, linear oversimplifies impact and time decay brings an arbitrary
decay assumption. No model is the absolute truth; each answers a different strategic question.
Worked Example: A Skincare Brand, and Algorithmic Models
A direct-to-consumer skincare brand reviews its influencer channel. Under last-click reporting, influencers drove under
2% of direct sales and management was ready to end the programme, yet path analysis showed influencer touches in
40% of all converting paths. Re-running the same journeys with a linear multi-touch model, attributed influencer
revenue jumps from $27,000 to over $500,000 and return on ad spend moves from −82% to +230%. Both returns imply
about $150,000 of spend (27,000 ÷ 150,000 − 1 = −82%; 495,000 ÷ 150,000 − 1 = +230%). Modern analytics adds data-
driven algorithmic attribution (Shapley values, Markov chains), which measures conditional conversion probabilities
and assigns credit by incremental lift. Fit the model to the business: short, high-intent sales cycles suit a last-click
baseline; longer multi-channel journeys suit multi-touch models; large data sets justify algorithmic ones. Attribution is
a decision-support tool, and knowing each model's blind spots lets teams allocate capital sensibly.
◈ KEYI DE A
Journeys involve many touches over time, and your attribution choice decides how budgets are spread. Linear
shares credit evenly, time decay favours recent touches and complex journeys with big data suit algorithmic models.
⚠ CO MMO NPITF ALL
Cutting a channel because last click credits it with nothing. The channel may open 40% of the journeys that end in a
sale.
◎ E XAM POI NT ER
List the touches, write the weights for each model so that they sum to 1 and state what each model favours and
ignores.
◍ INP RAC TICE
The same skincare journeys valued influencers at $27,000 under last click and over $500,000 under a linear model.
QUICKREC AP · TOPIC5
Credit weights sum to 1; last click cₙ = 1, first click c₁ = 1, linear 1 ÷ n (25% on four touches), time decay e^(−λΔt).
Last click favours late channels; first click, early ones; no model is the truth.
Influencers: 40% of paths, $27,000 against over $500,000, return −82% against +230%.
Algorithmic models (Shapley values, Markov chains) assign credit by incremental lift.
WEEK12 · TO PI C6 · C HO O SI NG AMODEL
  - **6.** Choosing an Attribution Model
PA RT C · TO PI C6OF8 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
Match the model to the journey and the tracking you have, apply it consistently and run a second model in
parallel to see where the choice matters.
Why T his Matters
Mobile app users rent emergency navigation beacons in a single five-minute session, so single-touch and algorithmic
multi-touch reports give nearly identical channel advice: over-engineering a short journey wastes effort. Now take a
buyer who sees a social ad (day 1), gets a nurture email (day 4), runs a brand search (day 5), clicks a retargeting ad
(day 8) and buys for $200 (day 14). A last-click model gives 100% to the retargeting ad, a first-click model 100% to the
social ad, a linear model 25% ($50) to each channel and a time-decay model weights touches more heavily as they
near conversion, day eight most and day one least. These differences dictate budgets: under last click the executive
team puts 70% into retargeting and defunds social media; under time decay social keeps 20% to sustain awareness.
Neither model is objectively correct: choosing one is a strategic decision, not a discovery of objective truth.
O PPO SITE BU DGETS , DECISION RU LE SANDGOVE RN ANCE
The same data, opposite budgets                                                                              Decision rules
last click                                                                                               Under one day and one touch
70% of the budget to retargeting; social defunded   last click: a food app, 85% of orders in one session
under ten minutes
time decay
Over one day and over three touches
20% of the budget keeps social awareness alive
multi-touch: enterprise software, three weeks and six
channels
a $200 purchase on day 14 after a social ad, an email, a brand search
and a retargeting ad on day 8: neither model is true; choosing is strategy
Tracking incomplete across channels
keep one model across periods                                           stay with a simpler model until the data matures
switching to time decay in April makes email revenue
appear to jump 40% overnight: an artefact of the rule
four governance steps
run two models side by side: when they disagree,
1 match model complexity to the journey
social media is 0.5% of credit (last click) but 12% (time decay):
2 check tracking quality before upgrading
it opens the journey on day 1 and search closes it on day 14
3 apply the model consistently
4 re-evaluate yearly with parallel tests
annual governance: re-test in parallel
Figure 6.1 The 70% and 20%, the 85% in under ten minutes, the 40% jump and the 0.5% against 12% are the video's.
Decision Rules
Single-touch models, last click and first click, put all the credit in one binary weight; multi-touch models, linear and
time decay, spread continuous weights across all n interactions, and each rule assumes something different about
how channels influence customers. On a mobile food delivery app, 85% of orders happen in a single session of under
ten minutes (a push notification, a quick browse, an immediate checkout), so a multi-touch model adds overhead
without changing credit and last click is genuinely optimal. An enterprise software product is the opposite: a three-
week journey over six channels (Google search, technical blog, email nurture, product demo, sales call and final sign-
up). Last click would give 100% to the final sales call and treat the early marketing as useless, while time decay
values the mid-funnel nurture and the top-of-funnel awareness. The decision framework: first, analyse the journey
duration and touchpoints. Under one day and one touchpoint, use last click. Over one day and more than three
touchpoints, use multi-touch. Finally, check tracking quality: if cross-channel tracking is incomplete, keep a simpler
model until the data infrastructure matures.
WEEK12 · TO PI C6 · C HO O SI NG AMODEL
Consistency and Parallel T esting
Once a model is chosen, consistency is essential. In a six-month report that uses last click from January to June, true
channel trends stay visible. If the team switches to time decay in April, revenue credited to email appears to surge
40% overnight: the jump is entirely artificial, caused by changing the counting rule and not by market behaviour. Rather
than changing models permanently, advanced teams run two models side by side for a trial period, for instance last
click beside time decay, and measure the variance. If both give similar channel rankings, the simple model is enough.
If they diverge, the disagreement is a valuable diagnostic signal. In the video's scenario, social media gets only 0.5%
of credit under last click and looks useless, but 12% under time decay. The journey data explain why: social media
dominates discovery on day one, while search closes the sale on day 14. The disagreement shows that social media
drives essential top-of-funnel awareness and justifies continued investment. The video ends on a four-step
governance framework: match model complexity to the journey; ensure tracking data quality before upgrading; apply
the chosen model consistently across reporting periods; and re-evaluate annually with parallel model testing.
◈ KEYI DE A
Attribution models distribute credit using deliberate assumptions, so identical data give different budgets. Short
journeys suit simple rules, complex ones need distributions across all touches and consistent rules protect your
baselines.
⚠ CO MMO NPITF ALL
Changing the model mid-year. Revenue can appear to jump 40% purely because the counting rule changed.
◎ E XAM POI NT ER
Measure journey length and touchpoints, check tracking quality, pick the model by the rules, keep it fixed and run a
parallel model to test where they disagree.
◍ INP RAC TICE
Social media got 0.5% of credit under last click and 12% under time decay: the gap showed it opened the journeys
that search closed.
QUICKREC AP · TOPIC6
Last click against time decay: 70% of budget to retargeting against 20% kept for social.
Under one day and one touch: last click; over one day and over three touches: multi-touch; weak tracking: stay
simple.
Switching models in April made email appear to surge 40%: keep one rule.
Four steps: match, check data, apply consistently, re-test yearly in parallel.
WEEK12 · TO PI C7 · RE COMME ND ATI ON SYSTE MS
P AR TD · L ES SON4 · R EC OMM END AT IONSYST EM S AND AI - ENAB L ED E- COMM ER CEI NT EL LIG ENC E
How Recommendation Systems Work
Topic 7 of 8 · Serves learning objective 4
IN ONE LINE
Recommenders predict the missing cells of a sparse user and item matrix with collaborative filtering and
content-based filtering, and a weighted hybrid solves the cold start problem.
Why T his Matters
A retailer launches an ultra-light tent, but the recommendation system suggests it to nobody, because collaborative
filtering needs buyer history: a classic cold start blackout. Adding content attributes such as weight and fabric
surfaces it at once. At scale the problem is data sparsity: plot users against items in an interaction matrix and over
99% of the cells are empty, so the system must predict missing interactions from a microscopic slice of known
history, and without an automated engine large parts of the catalogue stay invisible. New items and users with no
history are the cold start problem. Formally, the goal is to estimate a utility matrix R̂ from a highly sparse observed
matrix R, ranking unobserved user and item pairs by predicted preference.
S PA RS ITY , TWO FI LT E RS ANDTHEHY BRI DSCO RE
A sparse utility matrix: over 99% of cells are empty                                                                 The hybrid score
score = α × collaborative + β × content-based
Day 1 of a new release
no purchases: α = 0, β at its maximum: content only
Weeks later
predict the missing user-item scores (R̂ ) from the few known ones                       purchase edges form: α rises with interaction density
Collaborative filtering                               Content-based filtering               Mature item
crowd behaviour only: users with                        item attributes (genre, weight,       community signals dominate; content still helps coverage
shared purchases are neighbours;                      fabric) against a preference profile;
cosine similarity between users;                   score = preference weights · features;
vector embeddings map users and items into one latent space;
surprising finds, but fails on new items               solves new items, risks filter bubbles
closeness means similarity
limits: patterns, not understanding: a gift is not a preference,
cold start: a new item or user has no interaction history, so                                        and historical demographic bias can be amplified
collaborative filtering has nothing to match
Figure 7.1 The 99% sparsity, the two methods and the score = α × collaborative + β × content-based are the video's; the grid is
schematic.
Collaborative and Content-Based Filtering
Collaborative filtering ignores item attributes and relies on crowd behaviour: it finds neighbourhoods of users by
similarity across shared purchases (cosine similarity between user vectors), and if users A and B share a long history
it recommends to A what B bought, finding unexpected, serendipitous items. Content-based filtering uses item
attributes and user preference vectors: it takes metadata such as genre, author and tone from a customer's past
choices to build a preference profile, and a new item's feature tags are matched directly against it (a scalar product of
preference weights and feature values), so it can be recommended at once with no prior interactions. The key divide:
collaborative filtering depends on shared interaction vectors, content-based matching only on feature alignment.
Content-based systems solve the item cold start but risk narrow filter bubbles; collaborative systems find surprising
connections but fail on brand-new items and cold users. These complementary strengths are why production systems
never rely on one approach.
WEEK12 · TO PI C7 · RE COMME ND ATI ON SYSTE MS
Hybrid Systems, Embeddings and Limits
Hybrid engines move between the approaches over time. On day one of a new book no purchase history exists, so the
system runs on content-based matching; as readers buy it, collaborative edges form and the weight shifts towards
community signals. Production systems blend them: score = α × collaborative score + β × content-based score. For
cold items α is zero and β is at its maximum; as interaction density grows, α rises continuously, improving both
coverage and precision. Modern systems add vector embeddings, mapping users and items into a continuous latent
space in which closeness reflects similarity, so deep learning can find subtle, non-obvious relationships. Yet
recommenders remain statistical pattern matchers: they lack real-world context, such as telling a gift from a personal
preference, and can amplify historical demographic bias in the training data. Durable systems need continuous bias
mitigation and robust data pipelines.
◈ KEYI DE A
Massive catalogues leave most interactions unrecorded. Algorithms predict the missing links by completing the
sparse utility matrix, and blended scores resolve cold start while bias is monitored.
⚠ CO MMO NPITF ALL
Relying on collaborative filtering for a new product or user. With no interactions there is nothing to match, and the
item stays invisible.
◎ E XAM POI NT ER
Define sparsity and cold start, contrast the two filters by data used, strength and weakness and write the hybrid
score with α and β for a new and a mature item.
◍ INP RAC TICE
Weight and fabric attributes let a brand-new tent be recommended on day one, before a single buyer had interacted
with it.
QUICKREC AP · TOPIC7
Over 99% of the user and item matrix is empty; cold start means no history for a new item or user.
Collaborative: similar users (cosine similarity); content-based: item features against a profile.
Hybrid score = α × collaborative + β × content: α = 0 for a cold item, rising with interactions.
Embeddings help, but recommenders lack context and can amplify bias.
WEEK12 · TO PI C8 · AI BE YO ND RE COMME ND ATI O NS
  - **8.** AI Beyond Recommendations
PA RT D · TO PI C8OF8 · SE RV ES LE A RNI NG O BJ EC TI VE4
IN ONE LINE
AI automates five core commerce decisions at scale, but it works only with good data, a clear question and
human judgement, and it fails silently when conditions leave its training experience.
Why T his Matters
An automated dynamic pricing algorithm detects a sharp fall in sales of a GPS watch, and a manager catches a
runaway price drop before margins collapse: the model lacked supply chain context. An electronics retailer's AI pricing
tool tracks competitors and inventory velocity smoothly, relying entirely on historical demand and the implicit
assumption that past patterns will repeat. Then a global supply shock halts restocking. The model sees slow stock
and fewer purchases and reads them only as falling customer interest, so it slashes prices on scarce stock. Over two
weeks margins quietly erode, until an analyst's routine audit notices shrinking gross margin against soaring sales
velocity and applies a manual price guardrail. AI is very fast at pattern recognition on history but lacks reasoning and
external context; when reality leaves its training distribution, automation becomes self-destructive. Human judgement
is the safety net that keeps automated systems aligned with strategy.
FI VEA PPLI C AT IONS , TH RE E PI LLA RS ANDHUMANTH RE SHO LD S
Five AI applications, one safety net                                                  Human-in-the-loop thresholds
Demand forecasting                     Dynamic pricing                  Inventory optimisation                        Low risk: automatic
for example flagging a $10 suspicious transaction
routine, fast, no analyst needed
Fraud detection                     Search ranking
effectiveness = data quality × question clarity × human oversight                                  High risk: route to a human analyst
if any pillar is zero, the product is zero                                     a price cut of over 15%, or a $50,000 inventory order
absolute control over critical decisions
the pricing failure
1 a supply shock halts restocking
feedback loop: corrections are labelled, stored and fed into
2 the model reads slow stock as falling interest
monthly retraining
3 it slashes prices on scarce stock for two weeks
viral accessory: demand 300% above forecast; monitoring flags the
4 an analyst spots shrinking margin against soaring velocity                                                 variance and planners expedite factory reorders
5 a manual price guardrail stops the erosion                                                              before launch: check data recency, define the metrics,
set review thresholds, build monitoring alerts
models are static pattern matchers until retrained; outside their training data they fail
Figure 8.1 The five applications, the three pillars, the $10, 15% and $50,000 thresholds and the 300% spike are the video's.
Five Applications and T hree Pillars
Beyond product recommendations, modern e-commerce runs on five core AI applications. Demand forecasting
predicts unit volume by location. Dynamic pricing optimises margins in real time. Inventory optimisation balances
reorder points. Fraud detection blocks high-risk transactions. Search ranking orders results by likelihood of purchase.
Each automates a classic business question at scale: forecasting takes sales history, seasonal trends and promotion
calendars and outputs weekly SKU predictions; dynamic pricing adds live inventory and competitor data and computes
prices hourly across millions of SKUs, where people once used monthly spreadsheets; fraud detection compares
orders with billions of past transaction signatures for real-time risk scores; and inventory optimisation turns forecast
demand into automated purchase orders. All five depend on three pillars: high-quality data that is complete and
representative; clear business questions with bounded, measurable objectives; and human judgement to supervise
edge cases and enforce guardrails. Effectiveness is the product of all three, so if any one is zero, effectiveness is
zero.
WEEK12 · TO PI C8 · AI BE YO ND RE COMME ND ATI O NS
Worked Example, T hresholds and the Feedback Loop
Take a demand forecasting workflow for 50 laptop accessories over three years. The model learns that August back-
to-school searches lift demand by 40%. But when one accessory goes viral, demand spikes 300% above forecast; the
monitoring system flags the variance and planners expedite factory reorders. Organisations set human-in-the-loop
thresholds: low-risk actions, such as flagging a $10 suspicious transaction, run automatically, while high-risk
decisions, such as cutting a price by more than 15% or placing a $50,000 inventory order, are routed to a human
analyst. A common misconception is that AI is autonomous and self-correcting; in fact models are static pattern
matchers until retrained, and errors build up silently. Robust systems add an explicit feedback loop: human corrections
from flagged edge cases are labelled, stored and fed into monthly retraining. Before deploying any e-commerce AI
tool, check data recency, define the business metrics tightly, set review thresholds and build automated monitoring
alerts. AI gives speed and scale, but lasting value depends on human domain expertise guiding the system.
◈ KEYI DE A
AI recognises historical patterns fast but lacks causal context in unprecedented events. Success multiplies data
quality, question clarity and human oversight, and corrections refine retraining.
⚠ CO MMO NPITF ALL
Assuming AI is autonomous and self-correcting. Errors accumulate silently until someone reviews and retrains the
model.
◎ E XAM POI NT ER
Name the five applications and the three pillars, give the multiplicative rule, set the thresholds that route high-risk
actions to people and describe the feedback loop.
◍ INP RAC TICE
A price model read a supply shock as falling interest and cut prices on scarce stock until an analyst applied a
guardrail.
QUICKREC AP · TOPIC8
Five applications: forecasting, dynamic pricing, inventory optimisation, fraud detection, search ranking.
Effectiveness = data quality × question clarity × human oversight: any zero collapses it.
Automatic for a $10 flag; a human for a price cut over 15% or a $50,000 order.
Corrections feed monthly retraining; check data recency, metrics, thresholds and alerts before launch.
WEEK12 · CO NSO LI D ATI ON
Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO            What you should now be able to do                                                                                  Where it was covered
  - **1.** Explain demand forecasting fundamentals and evaluate forecast accuracy                                             Topics 1–2 · Figs 1.1, 2.1
  - **2.** Detect seasonality and adjust business plans accordingly                                                           Topics 3–4 · Figs 3.1, 4.1
  - **3.** Explain attribution models and choose one appropriate for the business                                             Topics 5–6 · Figs 5.1, 6.1
  - **4.** Explain how recommendation systems and AI are applied in e-commerce                                                Topics 7–8 · Figs 7.1, 8.1
The Module in Brief
Operational decisions must rest on historical patterns and not on intuition. A demand forecast is a probability range
that balances stock-out risk against the carrying cost of surplus, and forecast value added, the gain over a simple
baseline, has to exceed the cost of maintaining the model. Simple methods such as a moving average reveal the
stable trend under noise, MAPE expresses error as a percentage of actual demand and bias shows whether errors
lean one way. Isolated demand surges mislead planners, so patterns must be verified across multiple full cycles, split
into trend, seasonal and noise components and confirmed with autocorrelation; verified timing then goes into
procurement lead-time buffers, a three-phase plan and dynamic safety stock. Attribution models distribute channel
credit through deliberate assumptions: different rules on the same data give different budget decisions, short journeys
suit simple allocations, complex ones need distributions across all touches and consistent rules, tested in parallel,
protect the baselines. Recommenders predict missing interactions by completing a sparse matrix, with collaborative
and content-based scores blended to solve cold start. AI recognises historical patterns rapidly but lacks causal
context in unprecedented events: success multiplies data quality, question clarity and human oversight, routine low-
risk tasks are automated, high-stakes choices stay with analysts and their corrections refine retraining.
The closing video restates four points. Forecasting is organised data and grounded guessing, confident but honest
about what it does not know: a stationery chain's gut feeling that demand would double became a checked 40%. A
single spike, like the garden retailer's fertiliser jump, is an event and not a pattern. Neither attribution model is perfect,
so know your model's blind spot: the skincare influencer partnership looked worthless under one model and essential
under the other. Collaborative and content-based filtering cover each other's gaps, and AI mostly automates and
scales the questions the course has already covered.
THEMODU LE AT AG LA NCE
From history to decisions: four lenses
Forecast                                Seasonality                                   Attribution                         Recommenders and AI
a range from past                     confirm over two years,                        credit rules shape                      hybrid scores and human
patterns; simple methods                  then plan three phases                     budgets: choose, keep and                           guardrails
first; MAPE and bias                                                                           test
every operational decision is a wager on the future: ground it in data and keep a person in charge
Use the simplest model that meets the business need
Figure M1 Forecast, seasonality, attribution and recommenders with AI: four lenses for turning history into decisions.
WEEK12 · CO NSO LI D ATI ON
Glossary and Self-Check
Term                                   Definition                                                           Topic
Autocorrelation                        A series' correlation with itself shifted by a fixed lag             3
Cold start                             A new item or user with no interaction history                       7
Collaborative filtering                Recommending from the behaviour of similar users                     7
Content-based filtering                Recommending by matching item attributes to a preference profile     7
Demand forecast                        A probability range for future demand built from past patterns       1
Dynamic safety stock                   A buffer that follows seasonal forecast confidence                   4
Exponential smoothing                  Updating a forecast by a fraction α of the latest error              2
Term                                   Definition                                                           Topic
First click and last click             All credit to the first or the last touch                            5
Forecast bias                          The average of signed errors: a systematic lean                      2
Forecast value added                   The accuracy gain over a simple baseline                             1
Human in the loop                      Routing high-risk automated decisions to a person                    8
Hybrid recommender                     A weighted blend of collaborative and content-based scores           7
Linear attribution                     Equal credit, 1 ÷ n, to each of n touches                            5
MAPE                                   Average absolute error as a percentage of actual demand              2
Term                                   Definition                                                           Topic
Moving average                         The mean of the most recent n periods                                2
Post-mortem                            A review of forecast variance, turns and stock-outs after a season   4
Seasonality                            Demand variation that recurs at regular calendar intervals           3
Sparsity                               The share of empty cells in the user and item matrix                 7
Time decay                             Credit that falls exponentially with time before conversion          5
Utility matrix                         The scores of users for items, mostly unobserved                     7
Algorithmic attribution                Credit by incremental lift, using Shapley values or Markov chains    5
WEEK12 · CO NSO LI D ATI ON

### Self-Check
Ungraded practice. Answer from memory first, then check.
Q1 History shows a 40% lift in the first two weeks of back-to-school; a manager assumes a double for four weeks. What
goes wrong, and how should the forecast be stated?
Magnitude and timing are both wrong. Stock piles up unsold; state the forecast as a range (for example 900 to 1,100 units) so
buffers can be sized.
Q2 Weekly demand for weeks 1 to 4 was 100, 110, 95 and 105. Give the four-week moving average and the naive forecast
for week 5.
102.5 and 105. 410 ÷ 4 = 102.5; the naive forecast repeats the last week.
Q3 A model has a 12% MAPE but runs 5% below demand every week. What is the problem, and the fix?
Bias. MAPE averages absolute errors; add a constant offset to correct it.
Q4 A machine learning model has 8% error and a simple baseline 10%. When do you adopt it?
Only if the 2-point gain exceeds the cost of maintaining the model. That is forecast value added.
Q5 March demand was 120, 110 and then 500 units in three years. Is it seasonal, and what is the minimum evidence?
No: one cycle in three is an anomaly. Two full years at least, confirmed by autocorrelation (near 0.8 at the annual lag).
Q6 A summer peak starts on 1 June with a ten-week supplier lead time. Peak sales are 120,000, lead-time demand 20,000,
safety stock 18,000 and planned ending stock 10,000. What is the procurement need?
148,000 units. 120,000 + 20,000 + 18,000 − 10,000; the video sets the order deadline at 1 April.
Q7 A four-touch path ends in a $100 sale. What credit does each touch get under last click, first click and linear?
Last: 100% to the final touch; first: 100% to the first; linear: 25% ($25) each. Weights always sum to 1.
Q8 Influencers show under 2% of sales on last click but sit in 40% of paths. What do you do?
Do not cut them. A linear model moves their revenue from $27,000 to over $500,000; run models in parallel and keep one
consistently.
Q9 Why does a new product not appear in collaborative recommendations, and how does a hybrid fix it?
No interaction history (cold start). Set α = 0 and give β its maximum so content features drive the score; α rises as interactions
build.
Q10 A pricing model cuts prices after a supply shock. Which pillar failed, and what thresholds prevent it?
Human oversight (and context). Route price cuts over 15% and orders of $50,000 to an analyst; flagging a $10 transaction can stay
automatic.
