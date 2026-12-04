# Module 11: Order and Inventory Analytics

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Order Lif ecycle Analytics
  - **1.** Order stages and SLA metrics
  - **2.** Identifying fulfilment bottlenecks
- **Part B.** Lesson 2 · Inventory Velocity Metrics
  - **3.** Sell-through and turnover
  - **4.** Fast against slow movers and replenishment
- **Part C.** Lesson 3 · Stock-out Analysis
  - **5.** Measuring stock-outs and lost sales
  - **6.** Causes and forecasting to prevent stock-outs
- **Part D.** Lesson 4 · Return and Ref und Analytics
  - **7.** Return rate and reasons analysis
  - **8.** Reducing returns with data
E    Lesson 5 · Payment and Fraud Analytics in Indian E-Commerce
  - **9.** Analysing digital payment data
  - **10.** Fraud and risk analytics basics
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK11 · F RO NT M ATTE R
This module covers analysing the order lifecycle and inventory health, plus the payment and fraud analytics that sit
alongside order data in the Indian e-commerce context. Learners analyse order fulfilment, inventory velocity, stock-
outs, returns, digital payment performance and basic fraud-risk signals.
This is the unglamorous side of e-commerce, the part customers never see, but often where the biggest and most
fixable problems are quietly hiding. The order lifecycle is a chain (placed, confirmed, packed, shipped, delivered) and a
delay at one stage compounds down every stage after it: one staffing gap at packing turned a five-day promise into a
seven-day delivery. Sell-through and turnover reveal which inventory is genuinely earning its shelf space: a blended 5.5
turnover hid festive stock moving 18 times a year next to furniture barely moving at 0.8. A stock-out's real cost is best
measured in lost sales, not only the days a product sat unavailable. Return reason codes point to specific fixes (a size
guide, better photos, sturdier packaging) and not to one generic response, which is how a footwear brand took its
return rate from 18% to 12%. And payment success and fraud prevention both need balance: catching real problems
without blocking a genuine customer at checkout.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Analyse the order lifecycle and identify fulfilment bottlenecks.
  - **2.** Measure inventory velocity and link it to replenishment.
  - **3.** Analyse stock-outs and use forecasting to prevent them.
  - **4.** Analyse returns and refunds and reduce their business impact.
  - **5.** Analyse digital payment performance and apply basic fraud-analytics concepts in an Indian e-commerce
context.
Three Ideas the Module Keeps Returning To
I DEA 1I DEA 2I DEA 3
Co m pare With the T arget                  Averages Hide the Pro blem                  Fix the Cause, T hen T est
A stage, a stock level or a rate means    Split by stage, category, SKU or payment    Match each fix to its cause and prove it
something only against its SLA, demand       method to find where the loss really is.         works against a control.
or benchmark.
WEEK11 · F RO NT M ATTE R
Topic Map
Topic        What it covers                                                                                 Lesson       Serves
  - **1.** Five order stages; SLAs; OTS, STD and OTD; adherence; traffic-light dashboards; how            1            LO 1
delays cascade
  - **2.** The SLA gap; the bottleneck; dynamic bottlenecks; granular carrier data; pricing a delay       1            LO 1
  - **3.** Sell-through; turnover and days in stock; GMROI; segmenting a blended average                  2            LO 2
  - **4.** Fast and slow movers; ABC analysis; reorder point; safety stock; economic order quantity       2            LO 2
  - **5.** The stock-out rate; lost units and revenue; demand-weighted priorities; heatmaps               3            LO 3
  - **6.** Root causes; a seasonal forecast; reorder points; safety stock cost; dynamic points            3            LO 3
  - **7.** Return rate; category benchmarks; SKU anomalies; reason codes; fixes by reason                 4            LO 4
  - **8.** Impact scores; the intervention pipeline; treatment and control; matched fixes                 4            LO 4
  - **9.** Success rate by method; the volume breakdown; failure causes; region; smart routing            5            LO 5
  - **10.** Attack types; warning signals; risk scores and lanes; false positives                          5            LO 5
Beyond the Videos
Activity                               What it involves                                                              Time
Practice quizzes                       One after each of the five lessons, based on the lesson content               —
Reference 1                            Judah Phillips, Ecommerce Analytics: Chapter 10 (Analysing Products and       —
Orders); P. T. Joseph, E-Commerce: An Indian Perspective: the chapters on
e-payment systems and e-security
Experiential lab                       Analyse inventory health and return behaviour                                 60 mins
Live session                           Inventory decision-making using analytics; managing stock-outs and            60 mins
returns
WEEK11 · F RO NT M ATTE R
Key Terms and Formulas at a Glance
SLA                                                                     SLA gap
A guaranteed time limit for one stage.                                  Actual average time minus SLA target.
Bo t t leneck                                                           Sell-t hro ugh
The stage with the largest positive gap.                                Share of available stock sold in a window.
Turno ver                                                               GMROI
Cost of goods sold ÷ average inventory.                                 Turnover times gross margin.
ABC analysis                                                            Reo rder po int
Items ranked by cumulative sales value.                                 Stock level that triggers an order.
Saf et y st o ck                                                        St o ck-o ut rat e
Buffer against unexpected demand.                                       Days out ÷ days observed.
Ret urn rat e                                                           Reaso n co de
Units returned ÷ units sold.                                            The recorded cause of a return.
Paym ent success rat e                                                  Risk sco re
Successful ÷ attempted, per method.                                     A 0 to 100 estimate of fraud likelihood.
The Formulas Worth Memorising
Result                          Formula                                                         Worked instance
SLA adherence                   orders meeting the stage SLA ÷ orders processed ×               900 ÷ 1,000 = 90%
100%
SLA gap                         actual average time − SLA target                                8 − 5 = +3 hours
Turnover                        cost of goods sold ÷ average inventory value                    50 lakh ÷ 10 lakh = 5 times
GMROI                           turnover × gross margin                                         4 × 45% = 1.8
Reorder point                   daily demand × supplier lead time (plus safety stock)           25 × 7 = 175 units
Lost sales                      typical daily demand × days out of stock × unit price           20 × 3 = 60 units; $2,700
Return rate                     units returned ÷ units sold × 100%                              2,400 ÷ 10,000 = 24%
Payment success rate            successful ÷ attempted × 100%, per method                       38,400 ÷ 40,000 = 96%
$2,500                                73 days                         33%                                  1,350
a day of lost revenue from a          average time in stock at five   fewer returns (18% to 12%) in        orders a month recovered
two-hour delivery overrun on          times turnover (365 ÷ 5)        the treatment group, with the        when net banking success
1,000 orders                                                          control flat                         rose from 78% to 87%
WEEK11 · TO PI C1 · O RD ER STA GESA ND SLA S
P AR TA · L ES SON1 · ORD ER LI FEC YCLE ANAL YTICS
Order Stages and SLA Metrics
Topic 1 of 10 · Serves learning objective 1
IN ONE LINE
An order passes through five stages that each have a service level agreement, so a delay at one stage
cascades down the chain and has to be caught by tracking stage adherence early.
Why T his Matters
High-performance EV battery packs pass through five strict milestones before reaching regional assembly hubs.
When one four-hour assembly check stretches to 14 hours, the delay ripples downstream and the dispatch transport
leaves without the shipment. Missed targets compound across the supply chain. The courier runs scheduled truck
departures every 48 hours. Because packing finished late, at 2:30 a.m., the package misses the Tuesday 8 a.m.
departure. Defining the order stages and their SLAs is what keeps logistics on schedule. Every e-commerce purchase
follows a continuous five-stage journey. A customer orders a refrigerator online. The transaction starts at order
placement. System confirmation then verifies payment and inventory. The order moves to the warehouse floor for
packing, is transferred to a courier for shipment and is finally handed to the customer at delivery. Measuring time
across this sequential pipeline is the bedrock of operational control.
S TA GES , S LA SANDTHECASCADE
Five stages, each with an SLA, and how a small delay cascades
Order placed                            Confirmed                                  Packed                               Shipped                                    Delivered
customer orders                      payment and stock                    warehouse packing: 4                      courier hand-off: 24                         transit: 96 hours
check: 30 min                             hours                                     hours
0.5 + 4 + 24 + 96 = 124.5 hours: the video's "five days" window
Three metrics
Monday: packing takes 14 hours against a 4-hour SLA (a 10-hour delay)
sealed after midnight: the 8 a.m. truck (every 48 hours) is missed
OTS     order to ship time: order placement to warehouse shipment
a 10-hour warehouse delay becomes a 48-hour transit delay
a five-day promise becomes a seven-day delivery                                      STD     ship to delivery time: transit managed by the courier
isolated delays in linked systems rarely stay isolated
OTD     on-time delivery percentage: orders on or before the promise
adherence = orders meeting the stage SLA ÷ orders processed × 100
900 of 1,000 packed on time = 90%; below 95%, bottlenecks appear                                    green                              amber                              red
within SLA                downward trend: early warning            active breach
trace a late delivery backwards: did a warehouse delay use up the courier buffer?
packing at 88% triggers an alert; emergency staff lift it to 94%
Figure 1.1 The SLAs, the 900 of 1,000, the 88% and 94% and the 10-hour and 48-hour delays are the video's; the 124.5-hour total is added.
T he SLA and the Cascade
A service level agreement (SLA) is a guaranteed time boundary for completing one stage. For the refrigerator,
confirmation needs 30 minutes, packing four hours, shipping hand-off 24 hours and transit 96 hours. Together the
stage commitments set a total delivery window of about five days (0.5 + 4 + 24 + 96 = 124.5 hours). Tracking each
time budget lets teams judge performance before final delivery. Problems start when one stage breaches its SLA.
Suppose a warehouse staffing shortage on Monday slows packing, which had a four-hour target, so the package is
sealed at 2:30 a.m. on Tuesday: a ten-hour delay. On a five-day schedule that may look manageable, but isolated
delays in linked physical systems rarely stay isolated. The courier's trucks leave every 48 hours, so the package
misses the Tuesday 8 a.m. slot and sits in the hub until Wednesday morning. A ten-hour warehouse delay becomes a
48-hour transit delay and pushes delivery past the promised date.
WEEK11 · TO PI C1 · O RD ER STA GESA ND SLA S
T hree Metrics, Adherence and the Dashboard
Operations teams judge lifecycle health with three metrics. Order to ship time (OTS) is the cumulative hours from
order placement to warehouse shipment. Ship to delivery time (STD) is the transit time managed by the courier. On-
time delivery percentage (OTD) is the share of orders delivered on or before the promised date. Together they
separate internal warehouse performance from external transit and help prevent systemic cascades. For each stage,
the SLA adherence rate = orders meeting the stage SLA ÷ total processed orders × 100%. If a warehouse packs 900
of 1,000 orders within target, packing adherence is 90%. When adherence falls below a 95% threshold, bottlenecks
emerge long before delivery failures show. Fulfilment centres watch these in real time on traffic-light dashboards:
green means performance fully within SLA limits; amber signals a downward adherence trend, an early warning; red
marks an active breach. When packing adherence fell to 88%, managers were alerted at once and reallocated
emergency staff to the manual packing lines on Monday, which restored performance to 94% before customer
promises broke.
T racing Failures Backwards
When a delivery fails, work backwards through the stages instead of assuming the courier is to blame. Tracing the
order's history shows whether warehouse delays used up the courier's buffer. Operations teams can then adjust SLA
boundaries and treat SLAs as interconnected time budgets for the whole system, which turns reactive complaint
handling into proactive, predictable delivery control, for instance by adding buffer so that a fixed courier hand-off is
protected.
◈ KEYI DE A
Orders move through a linked SLA pipeline, so a minor early delay cascades into a late delivery. Tracking adherence
by stage warns teams before the customer promise fails.
⚠ CO MMO NPITF ALL
Blaming the courier for a late delivery. The delay may have started in the warehouse and eaten the courier's buffer.
◎ E XAM POI NT ER
List the five stages with their SLAs, compute adherence per stage, say what amber and red mean and trace a late
order back to the stage where the delay began.
◍ INP RAC TICE
A home appliance retailer's packing stage, set at four hours, took 14: that single delay pushed the whole delivery
outside the five-day promise.
QUICKREC AP · TOPIC1
Five stages: placed, confirmed, packed, shipped, delivered; SLAs of 30 minutes, 4 hours, 24 hours and 96 hours.
OTS, STD and OTD separate warehouse time from transit and the promise kept.
Adherence = on-time orders ÷ processed × 100%: 900 ÷ 1,000 = 90%; below 95% is a warning.
A 10-hour packing delay became a 48-hour transit delay because of a 48-hour truck cycle.
WEEK11 · TO PI C2 · FU LF I LM E NT BO TTLE NE C KS
  - **2.** Identifying Fulfilment Bottlenecks
PA RT A · TO PI C2OF10 · SE RV ES LE A RNI NG O BJ EC TI VE1
IN ONE LINE
The bottleneck is the stage with the largest positive gap between actual time and its SLA target, not the stage
that takes longest, and it shifts as soon as it is fixed.
Why T his Matters
Shipment queues build on the distribution centre floor while technicians wait for motor components, though transit
routes run on time. Unit testing in one bay runs at double its expected duration: stage-by-stage SLA data show it
exceeds target by over six hours, and it is the only stage with a positive SLA gap. An e-commerce brand sends 1,000
orders a day through five sequential operations (order processing, picking, packing, shipping and delivery). Delivery
tracking shows widespread complaints, but the team cannot tell where time is being lost. Optimising operations at
random, without evidence, risks spending time and capital on stages that already work. Absolute duration is
misleading. A 48-hour delivery phase may look like the culprit because it is the longest block, but if its SLA is 48 hours
it is performing perfectly. A packing stage that takes eight hours against a five-hour SLA creates a severe backup.
Performance is relative to target, not raw duration.
THES LA GA P, AMOVING BO TT LE NECKANDTHECOSTOFADE LAY
SLA gap = actual average time − SLA target                                     Drill down, then put a price on it
Stage                          SLA                 Actual              Gap                                Granular view of delivery
four regional carriers are within target; one carrier in one
Order processing               on target           on target           0h
zone averages 56 h against 48: fix that, not the network
Picking                        on target           on target           0h
Packing                        5h                  8h                  +3 h (60%)           Cost of a 2-hour overrun on 1,000 orders a day
2 ÷ 24 × 1,000 = about 83 delayed shipments a day
Dispatch                       on target           on target           0h
15% of them cancel repeat purchases: 83 × 15% × $200
= about $2,500 a day of lost revenue
Delivery                       48 h                48 h                0h
flash sale: the longest block (48 h delivery) is not the bottleneck;
the largest positive gap is: packing                           express the delay in money and a logistics complaint
becomes an executive investment case
three months after adding packing staff:
packing 5 h (gap 0); delivery 50 h against 48 (gap +2 h)
performance is judged against target, never raw duration
bottlenecks are dynamic: fixing one reveals the next
toll-booth picture: four booths on a 2-minute target, one at 5 minutes:
traffic piles up behind that single node
Figure 2.1 The 8 h against 5 h, the 50 h against 48, the 56 h carrier and the $2,500 are the video's and recompute (2 ÷ 24 × 1,000 = 83; 83
× 15% × $200).
T he SLA Gap
Picture a five-lane highway running into five sequential toll booths, each with a two-minute target. Four booths process
cars on schedule, but the third takes five minutes, so traffic piles up behind that one node. That point is the bottleneck.
In fulfilment, the bottleneck is the single stage that exceeds its target by the largest margin and so constrains total
throughput; optimising upstream or downstream stages will not cure the backup until it is resolved. To find it, compute
the SLA gap = actual average time − SLA target time for every stage. A value of zero or less means healthy operation,
on or ahead of target. A positive value is an overrun. The stage with the largest positive gap is the primary bottleneck.
This single metric turns subjective impressions into an objective, data-driven priority.
WEEK11 · TO PI C2 · FU LF I LM E NT BO TTLE NE C KS
Worked Example: A Flash Sale, and the Next Bottleneck
A fashion retailer reviews March data from a flash sale. Order processing, picking, dispatch and delivery all hit their
SLA targets, giving zero gaps. Packing averages eight hours against a five-hour target: an SLA gap of three hours, a
60% overrun, even though delivery takes 48 hours in total. Packing is the true bottleneck, so temporary staff are
allocated to it. Three months later, packing is back to five hours with a zero gap. But delivery has crept to 50 hours
against 48: a new gap of plus two hours. Resolving the packing bottleneck exposed a regional courier constraint.
Bottlenecks are dynamic: fixing one constraint reveals the next, so monitoring must be continuous. Rather than
replacing the whole logistics network, the team drills into delivery data by carrier. Four regional carriers are within
target, and a single partner serving one zone averages 56 hours against 48. The business avoids an expensive
overhaul and instead renegotiates SLA terms and moves delivery volume within that one failing territory.
Putting a Price on the Delay
To win executive approval for a fix, translate the delay into money. A two-hour delivery overrun across 1,000 daily
orders delays about 83 shipments a day (2 ÷ 24 × 1,000). If history shows 15% of delayed customers cancel repeat
purchases, and the average lifetime value is $200, the bottleneck costs about $2,500 a day of lost revenue (83 × 15%
× $200). Expressing operational friction in financial terms turns a minor logistics complaint into an urgent investment
proposal.
◈ KEYI DE A
True bottlenecks are target overruns, not total clock duration. Subtracting the target from actual time isolates the
constraint, resolving it reveals the next and a financial figure secures the investment.
⚠ CO MMO NPITF ALL
Fixing the stage with the longest duration. A 48-hour delivery on a 48-hour SLA is healthy; the real problem may be
an eight-hour packing stage.
◎ E XAM POI NT ER
Compute the gap for each stage, name the largest positive gap, drill into the data below that stage, re-measure after
the fix and price the delay.
◍ INP RAC TICE
One carrier in one zone, at 56 hours against 48, was the whole problem: renegotiating there avoided a network-wide
overhaul.
QUICKREC AP · TOPIC2
SLA gap = actual average time − SLA target; the largest positive gap is the bottleneck.
Packing at 8 hours against 5: +3 hours, a 60% overrun, while delivery at 48 on 48 is fine.
After the fix, delivery at 50 against 48 became the new bottleneck: bottlenecks are dynamic.
A 2-hour overrun on 1,000 orders costs about $2,500 a day.
WEEK11 · TO PI C3 · SE LL-THRO UGHA ND TU RNO VE R
P AR TB · L ES SON2 · I NVENT ORY VEL OCITYM ET RICS
Sell-Through and Turnover
Topic 3 of 10 · Serves learning objective 2
IN ONE LINE
Sell-through shows demand capture and turnover shows capital velocity, but a blended average hides what each
category earns, so segment it and add margin through GMROI.
Why T his Matters
A parts warehouse's overall metrics show strong inventory movement: fast-charging cables fly off the shelves 18
times a year. Yet heavy-duty commercial drive units sit untouched on high racks for over 14 months. Blended metrics
obscure tied-up working capital, and carrying costs on the stagnant motors keep accumulating. A retailer reports an
overall annual turnover of 5.5 times, which looks healthy. Broken down by category, there are two different realities:
seasonal decorative items turn over 18 times a year, flying off the rack, while heavy furniture turns over just 0.8 times,
sitting still for over a year. A single blended metric masks severe inefficiency.
SE LL- TH RO UGH , TU RN OVERANDGM RO I
Sell-through, turnover and what they hide                                               GMROI combines velocity and margin
sell-through = units sold ÷ units available (a snapshot)                                                                  Product A         Product B
500 chargers, 375 sold: 75%
Turnover                                       10 times          4 times
turnover = cost of goods sold ÷ average inventory value
Gross margin                                   10%               45%
50 lakh ÷ 10 lakh = 5 times; 365 ÷ 5 = 73 days in stock
GMROI (turnover × margin)                      1.0               1.8
an apparel seller's blended turnover is 11 times a year:
B earns 80% more profit per rupee invested (1.8 ÷ 1.0):
T-shirts                                                                       24 times
margin can offset slower velocity
dresses                                  8 times
workflow
winter coats             1.2 times
1 monthly sell-through: immediate demand capture
24 times risks stock-outs; 1.2 times traps working capital                    2 annual turnover, split by category
3 GMROI: velocity with profitability
very high turnover cuts holding cost but risks stock-outs and lost sales;
low turnover traps cash and builds obsolescence; balance velocity with availability       4 move capital from low to high GMROI lines
the home decor retailer: blended 5.5, but 18 times for seasonal lines
and 0.8 for heavy furniture
Figure 3.1 Every figure is the video's and recomputes (375 ÷ 500; 50 ÷ 10; 365 ÷ 5 = 73; 10 × 10% and 4 × 45%).
T he T wo Metrics
Sell-through is the proportion of available stock sold in a given window: stock 500 phone chargers at the start of a
month and sell 375, and sell-through is 375 ÷ 500 = 75%. It is a snapshot of immediate demand capture and shows
whether the initial purchase matched real demand. Inventory turnover measures annual capital velocity: how many
times the whole inventory is sold and replaced in a year. Turnover = cost of goods sold ÷ average inventory value.
Turning inventory 12 times a year means stock refreshes monthly and keeps capital active. Low turnover means cash
is trapped on warehouse shelves, with holding costs and the risk of obsolescence. Context sets the right velocity: very
high turnover cuts storage cost and boosts cash flow, but may risk stock-outs and missed revenue, while low turnover
signals stagnation and carrying cost, though moderate turnover can suit high-value or seasonal goods. Health means
balancing velocity against availability, so capital cycles without starving demand or overstocking inactive lines.
WEEK11 · TO PI C3 · SE LL-THRO UGHA ND TU RNO VE R
Worked Examples: Days in Stock and GMROI
A furniture retailer has annual cost of goods sold of 50 lakh rupees and an average inventory value of ten lakh.
Turnover is 50 ÷ 10 = 5 times. To turn the ratio into time, divide 365 days by five: the average sofa stays in stock 73
days, a sustainable capital cycle for large furniture. Turnover alone does not show profitability, so add gross margin
return on inventory investment (GMROI). Product A turns ten times a year with a 10% gross margin, giving a GMROI of
10 × 10% = 1.0. Product B turns only four times but earns a 45% margin, so its GMROI is 4 × 45% = 1.8: 80% more profit
per rupee invested. Margin can offset lower velocity. An apparel seller's blended turnover of 11 times hides risk: T-
shirts turn 24 times a year (a risk of stock-outs and lost sales), dresses eight times and winter coats just 1.2 times,
which locks up working capital. Aggregates hide category divergence, so segment to protect gross margin and capital
efficiency.
T he Decision Workf low
First, calculate monthly sell-through to gauge immediate demand capture. Next, compute annual turnover and
segment it by category to expose hidden variance. Then calculate GMROI to combine velocity with gross profitability.
Finally, move capital away from low-GMROI categories towards high-return ones. Segmenting by category turns
trapped warehouse inventory into a high-performing capital asset.
◈ KEYI DE A
A single average turnover figure hides extreme differences. GMROI combines velocity and profitability, and
segmenting the catalogue exposes stagnant lines and stock-out risks.
⚠ CO MMO NPITF ALL
Judging health by one blended turnover, or by turnover alone. A slower line with a strong margin can earn more per
rupee invested.
◎ E XAM POI NT ER
Compute sell-through, turnover and days in stock (365 ÷ turnover), segment by category, then rank lines by GMROI
and say where capital should move.
◍ INP RAC TICE
A blended 5.5 turnover hid festive stock at 18 times a year next to furniture at 0.8.
QUICKREC AP · TOPIC3
Sell-through 375 ÷ 500 = 75%; turnover = COGS ÷ average inventory: 5 times, 73 days in stock.
GMROI = turnover × margin: product A 1.0, product B 1.8 (80% more).
Apparel blended 11: T-shirts 24, dresses 8, winter coats 1.2.
WEEK11 · TO PI C4 · MO VE RS A ND RE PLE NI SHM E NT
  - **4.** Fast Against Slow Movers and Replenishment
PA RT B · TO PI C4OF10 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
Classify products by sales velocity and predictability, then set a different reorder point, safety stock and order
quantity for each, because one schedule cannot fit every product.
Why T his Matters
High-demand charging harnesses drain from the floor every fortnight, while specialised diagnostic adaptors sit idle for
months. Ordering both on the same cycle risks costly stock-outs on the essentials and wasted space on niche items.
Imagine one rigid rule: restock every product every two weeks. For phone chargers selling 50 units a day, that leads to
stock-outs within a week, leaving shelves bare and forfeiting revenue. For speciality adaptor cables selling three units
a month, the same schedule floods the store room with frozen capital. Uniform replenishment fails because it ignores
demand velocity.
VE LO CITYTIE RS , A BC ANDTWOSETSOF PA RA METE RS
One schedule cannot fit every product                                                    14-day lead time: the two sets of parameters
Fast movers                                                  Slow movers                                                      Chargers                   Adaptors
high volume, low variability                                  low volume, high variability
chargers: 50 a day                                           adaptors: 3 a month         Order quantity                         955 units                  42 units
Order cycle                            every 19 days              about once a year
a uniform two-week reorder starves chargers within a week and
Reorder point                          731 units                  4 units
floods the store room with adaptors: cadence and batch size must
match the drain rate
chargers: 50 × 14 days = 700 units of lead-time demand,
so 731 leaves about 31 units of safety stock (derived)
Class A
80% of revenue, 20% of items
Economic order quantity
Class B                                                            big batches cut shipping cost per unit but raise storage and
moderate turnover: periodic review                                           tie up capital; the best size is the minimum of the total cost curve
Class C
low-volume slow movers: lightweight controls                                     dynamic quantities: if the last three weeks show demand rising,
scale up the next order; if it cools, shrink it
ABC ranks items by cumulative sales value (Pareto)
protect slow movers that complete a line or carry high margin
Figure 4.1 The 955 and 42 units, the 19 days and 731 and 4 units are the video's; the 700-unit lead-time demand and 31 units of safety
stock are derived.
Velocity T iers and ABC Analysis
Map average weekly sales against demand variability and inventory separates into velocity tiers. Fast movers sit in the
high-volume, low-variability zone, with steady, rapid turnover. Slow movers occupy the low-volume, high-variability
region, with sporadic bursts of sales. Think of inventory as a water basin: for fast movers the drain is wide open and
the tap must open often with a strong, predictable flow; for slow movers the drain is a trickle, and opening the tap fully
overflows the basin and traps capital. Cadence and batch size must match the drainage rate. This logic underlies ABC
Pareto analysis: rank products by cumulative sales value into tiers. Class A items generate 80% of revenue from 20%
of inventory and need tight tracking and automated reordering; Class B items have moderate turnover and periodic
review; Class C items are low-volume slow movers with lightweight controls. ABC puts analytical effort where revenue
impact is highest while keeping holding overhead low.
WEEK11 · TO PI C4 · MO VE RS A ND RE PLE NI SHM E NT
Reorder Point, Saf ety Stock and Order Quantity
Two calculations turn demand data into action: the reorder point and safety stock. The reorder point is the inventory
threshold that triggers a purchase order during the supplier's lead time. For fast movers with steady daily use, lead-
time demand is large, so the reorder point is high with a compact safety buffer. For slow movers with sporadic
demand, expected lead-time use is near zero but demand variance is high, so the safety buffer is sized in proportion.
How much to order comes from the economic order quantity model, which balances fixed ordering costs against
annual holding costs. Ordering in large batches lowers shipping overhead per unit but inflates storage cost and ties up
working capital; tiny batches minimise holding but raise transaction costs. The best size sits at the minimum of the
total cost curve.
Worked Example: Chargers Against Adaptors
Take a 14-day supplier lead time. High-velocity chargers need an order quantity of 955 units, ordered about every 19
days (955 ÷ 50) whenever stock reaches 731 units: 14 days of demand at 50 a day is 700 units, so the rest is a safety
buffer of about 31. Low-velocity adaptors need an order quantity of just 42 units, ordered roughly once a year at a
threshold of four units. Different parameters protect charger availability while keeping adaptor holding costs low.
Modern systems improve on static calculations with dynamic order quantities: when the last three weeks of sales
show demand accelerating, the system raises the next order ahead of historical averages, and if demand cools it
shrinks the order automatically. And not every slow mover should be dropped: speciality items that complete a product
line or keep high-margin sales deserve strategic protection. Good control balances dynamic response with portfolio
completeness.
◈ KEYI DE A
One order schedule cannot serve every product. Segment by sales speed and demand stability, protect stock with
reorder thresholds, size batches at the cost minimum and let quantities follow demand.
⚠ CO MMO NPITF ALL
Applying one reorder cycle to fast and slow movers. It starves the first and buries the second in idle stock.
◎ E XAM POI NT ER
Place each item in a velocity tier, assign an ABC class, then give its reorder point, safety stock and order quantity,
with a reason for the difference.
◍ INP RAC TICE
Chargers were reordered in 955-unit batches every 19 days, adaptors in batches of 42 about once a year: the same
rule would have failed both.
QUICKREC AP · TOPIC4
Fast movers: high volume, low variability. Slow movers: low volume, high variability.
ABC: class A is 80% of revenue from 20% of items; B periodic; C lightweight.
Chargers: 955 units, every 19 days, at 731. Adaptors: 42 units, about yearly, at 4.
Order quantity at the minimum of the total cost curve; adjust dynamically; protect strategic slow movers.
WEEK11 · TO PI C5 · STO C K-O U TS A ND LO ST SA LE S
P AR TC · L ES SON3 · STOCK - OUT ANAL YSIS
Measuring Stock-outs and Lost Sales
Topic 5 of 10 · Serves learning objective 3
IN ONE LINE
The stock-out rate counts days, but lost sales weigh those days by demand, so the outage that costs most is
often the shorter one on the faster-selling item.
Why T his Matters
During a nationwide fleet maintenance rush, a main distribution depot runs out of thermal battery sensors. Hundreds
of maintenance bays have to pause repairs and fleet operators turn to other suppliers. Four days of scarcity cost
millions in lost operational velocity, and each day cascades into delays, lost customers and revenue leakage hidden
beneath generic alerts. Treating all out-of-stock alerts equally hides the financial impact. Imagine two shelf items
running empty. A best-selling moisturiser is out for three consecutive days in peak season, while a slow-moving
speciality cream is out for ten days. By duration the ten-day outage looks worse. But which really does more financial
damage? To answer, look beyond time and examine each product's demand profile. A stock-out occurs when available
inventory falls to zero and the product cannot be bought: the fulfilment chain breaks while customer intent continues,
shelves are bare, digital carts throw errors and point-of-sale terminals record no sales.
DU RAT IONAGAINST RE VENUE LO ST
Days out of stock against revenue lost                                                                The lost-sales formula
best seller: 3 days, 20 a day                                                                                  lost units = typical daily demand × days out of stock
3 days out                                                                                                lost revenue = lost units × unit price
$2,700 lost
demand from recent point-of-sale history: 4 to 8 weeks before the outage
slow mover: 10 days, 1.5 a day                                                                                          Best seller           Slow mover            Promo weekend
10 days out
Daily demand              20                    1.5
$450 lost
Days out                  3                     10                    4
the shorter outage costs six times more ($2,700 ÷ $450):                     Lost units                60                    15                    100
demand rate turns duration into money
Lost revenue              $2,700                $450                  $4,500
stock-out rate = days out ÷ days in the period × 100%
unit prices of $45 and $30 are implied (2,700 ÷ 60; 450 ÷ 15)
10 days out of 100 = 10%
a heatmap of daily stock-out status against demand ranks alerts:
the same 5% rate is trivial on 1 unit a day and heavy on 20 a day
best-seller outages flash red; slow-mover ones stay low priority
Figure 5.1 The units and revenue ($2,700, $450, $4,500) are the video's and recompute; the $45 and $30 prices are implied by them.
T he Stock-out Rate and Its Limit
Operations teams express unavailability as the stock-out rate = total days out of stock ÷ total days in the observed
period × 100%. A product that is unavailable for ten days in a 100-day window has a stock-out rate of 10%. The metric
standardises how often supply fails, but it treats every day and every product as identical, which is its fundamental
limit. A 5% stock-out rate on a slow item selling one unit a day causes minimal harm; the same 5% on a best seller
selling 20 units a day is a massive loss. Duration only becomes meaningful when weighted by purchasing velocity.
Demand rate is the multiplier that turns a duration metric into lost revenue and an operational priority.
WEEK11 · TO PI C5 · STO C K-O U TS A ND LO ST SA LE S
Worked Example: Estimating Lost Sales
Estimated lost units = typical daily demand × days out of stock, and lost revenue = lost units × unit price. Typical daily
demand comes from recent point-of-sale history, usually the four to eight weeks before the outage. This turns
subjective inventory alerts into concrete figures. The best seller sells 20 units a day: 20 × 3 days = 60 lost units, or
$2,700 of revenue. The slow mover sells 1.5 units a day: 1.5 × 10 days = 15 lost units, or $450. Although it lasted less
than a third as long, the best seller's outage costs six times as much (2,700 ÷ 450). Demand spikes magnify the cost.
In a promotional weekend the best seller's demand rises to 25 units a day, so a four-day outage forfeits 100 units, or
$4,500. Retail research adds that stock-outs on a best seller trigger permanent brand switching: customers do not
wait, they buy from a competitor, which turns one missed sale into lasting erosion of customer lifetime value.
Heatmaps and Demand-Weighted Priorities
To put this into practice, enterprise systems use catalogue-wide stock-out heatmaps: they plot each day's stock-out
status against baseline daily demand across all stock keeping units, and turn dozens of isolated alerts into one
prioritised action matrix. Outages on high-demand items flash red and need immediate restocking, while slow-moving
outages stay low priority. Demand-weighted prioritisation protects the most revenue and customer loyalty.
◈ KEYI DE A
Outage duration alone overlooks purchasing speed. Daily demand times outage days gives lost units, price gives lost
revenue and heatmaps rank alerts by potential financial loss.
⚠ CO MMO NPITF ALL
Treating all out-of-stock alerts alike, or ranking them by days. A short outage on a best seller can cost many times
more than a long one on a slow item.
◎ E XAM POI NT ER
State the stock-out rate, take typical demand from the 4 to 8 weeks before the outage, multiply by days out and price
and rank the outages by revenue lost.
◍ INP RAC TICE
Three days without the best seller cost $2,700; ten days without the slow mover cost $450.
QUICKREC AP · TOPIC5
Stock-out rate = days out ÷ days observed × 100%: 10 ÷ 100 = 10%.
Lost units = daily demand × days out; lost revenue = units × price.
20 × 3 = 60 units ($2,700) against 1.5 × 10 = 15 units ($450): six times more.
Heatmaps rank alerts by demand: red for high-demand outages.
WEEK11 · TO PI C6 · FO RE CA STI NG
  - **6.** Causes and Forecasting to Prevent Stock-outs
PA RT C · TO PI C6OF10 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
Combine recent sales with a seasonal factor to forecast demand, link the forecast to supplier lead time for a
reorder point, add safety stock for randomness and let the points move with the season.
Why T his Matters
When seasonal fleet maintenance triggers a surge in spare part orders, a manager watches the live demand
dashboard. Standard reorder points trigger orders to the supplier, but the lead time stays at seven days, leaving
regional hubs with empty bins at peak demand. Static ordering rules fail when patterns shift quickly, and regional hubs
face cascading shortfalls as monsoon demand outpaces the old replenishment system. Stock-outs devastate
revenue and alienate customers. Four root causes drive them: demand spikes, supplier delays, poor replenishment
timing and forecast errors. Supplier delays and timing are operational issues, but unpredictable demand spikes cause
the sudden collapses, especially when a retailer relies on static historical averages: a sudden influx of shoppers
drains the shelf before an order can even be placed.
FO RE CAST , RE O RD ER PO INTANDTHESA FE TYSTOCKT RA DE - O FF
Forecast, then reorder point, then safety stock                                        Safety stock: the U-shaped total cost
forecast = baseline × seasonal factor                                                                                    holding cost rises in a line
stock-out cost falls
15 notebooks a day × 1.67 = about 25 a day (back to school)
Lead time 7 days                                         Baseline             Peak season
Daily demand                                             15
Reorder point (demand × lead time)                       105 units            175 units
total (dark): the minimum is the optimum
a fixed point of 105 in peak season: stock falls steeply, the 7-day
delivery lag runs it to zero and the store loses two full days                      demand follows a bell curve: the forecast covers the centre,
safety stock absorbs the upper tail
Why a static point fails all year
four root causes: demand spikes, supplier delays,
static line over-orders in quiet months                                                                  poor replenishment timing and forecast errors
pipeline: sales feed a rolling average and a seasonal index,
which feed an automated reorder-point calculator
and under-orders at peaks: dynamic points track the forecast                                    recalibrate continuously as trends shift
Figure 6.1 The 15, 1.67, 25, 105 and 175 are the video's and recompute; the cost curves are schematic.
A T wo-Factor Forecast and the Reorder Point
To anticipate spikes, build a two-factor forecast that combines recent sales trends with seasonal multipliers. A
stationery retailer's baseline is 15 notebooks a day, but history shows the back-to-school season has a seasonal
factor of 1.67. Multiplying 15 by 1.67 gives an updated forecast of about 25 units a day, which turns static history into
a forward-looking projection. A forecast alone cannot trigger replenishment; it has to be linked to supplier lead time.
The reorder point is the stock threshold that triggers a new order. With a seven-day supplier lead time, baseline
demand of 15 a day needs a reorder point of 15 × 7 = 105 units. At peak season, demand of 25 a day needs 25 × 7 =
175 units.
WEEK11 · TO PI C6 · FO RE CA STI NG
Why a Static T hreshold Fails, and Saf ety Stock
In the video's stock trace, the retailer keeps a fixed reorder point of 105. When back-to-school demand surges to 25 a
day, the stock line plunges, because the order triggers at 105 instead of 175. The seven-day delivery lag drives
inventory to zero, and the store suffers two full days of stock-outs. Even accurate forecasts cannot remove random
fluctuation, so unpredictable behaviour needs a safety stock buffer. Daily demand follows a bell curve around the
expected 25 units: the forecast covers the central expectation, while rare spikes fall in the upper tail. Safety stock is a
protective cushion above the baseline reorder point that absorbs variation so surges do not cause stock-outs. Setting
it is a financial trade-off. Too much raises warehouse holding costs, capital lock-up and obsolescence risk; too little
causes frequent stock-outs and lost revenue. Plotted together, stock-out costs fall as safety stock rises while holding
costs rise in a line, so the total cost is U-shaped. Its minimum identifies the optimal safety stock.
Dynamic Reorder Points and the Checklist
A static threshold creates two inefficiencies. In quiet summer months a fixed line over-orders, producing overstock
zones that waste capital. At the peak of the winter holidays it under-orders, producing stock-out zones. Dynamic
reorder points track seasonal forecasts, rising in peaks and falling in troughs to minimise both risks. Modern supply
chains automate this: point-of-sale transactions flow into a rolling-average engine, are combined with a seasonal
index database and feed an automated reorder-point calculator. The video gives a checklist for the audit: review past
stock-outs; identify seasonal patterns; calculate baseline reorder points; adjust for seasonal factors; add optimal
safety stock; automate the triggers; and keep recalibrating as market trends shift.
◈ KEYI DE A
Fixed historical averages cannot absorb sudden surges. Dynamic forecasts scale the baseline by seasonal factors,
reorder points cover lead-time demand and safety stock absorbs the unexpected.
⚠ CO MMO NPITF ALL
Keeping one reorder point all year. It over-orders in troughs and under-orders in peaks, and ignores the supplier's lead
time at the new demand rate.
◎ E XAM POI NT ER
Multiply baseline demand by the seasonal factor, multiply by lead time for the reorder point, add safety stock at the
cost minimum and recalibrate as trends shift.
◍ INP RAC TICE
A fixed point of 105 units instead of 175 left a stationery retailer with two full days of stock-outs at the start of back-
to-school season.
QUICKREC AP · TOPIC6
Four causes: demand spikes, supplier delays, poor timing, forecast errors.
Forecast = 15 × 1.67 = about 25 a day; reorder point = 25 × 7 = 175 (baseline 105).
Safety stock sits at the minimum of the U-shaped total cost curve.
Dynamic points follow the seasonal forecast and are automated.
W E E K 1 1 · TO PI C 7 · RE TU RN RATE A ND RE A SO NS
P AR TD · L ES SON4 · R ET URN AND R EFU ND ANAL YTICS
Return Rate and Reasons Analysis
Topic 7 of 10 · Serves learning objective 4
IN ONE LINE
A return rate needs a category benchmark to mean anything, and drilling to SKU level and to reason codes turns
an average into a specific, fixable cause.
Why T his Matters
A wave of returned diagnostic cables hits a return centre and ties up handling staff and floor space. Categorising the
return logs shows that 40% of issues come from outdated online pin-compatibility specifications, not defective
hardware: over three weeks the intake team logged 218 returns, and 87 cited incompatibility, yet the online
specifications had been published three years earlier. Blindly accepting returns hides fixable root causes. Imagine an
e-commerce dashboard flashing a 24% return rate to an executive. It looks like a catastrophe needing company-wide
action, but is 24% bad without context? Compare it with the industry benchmark for activewear, between 20% and
28%, and the crisis evaporates: the company is within normal limits. Context turns a raw metric from a panic into
intelligence.
BE NCHMA RKS , ANOUT LI ERAND RE ASONCODES
Is a 24% return rate bad? Context decides                                                             Reason codes: 2,400 returns
return rate = units returned ÷ units sold × 100%: 2,400 ÷ 10,000 = 24%
50%                                 25%                 17%   8%
electronics                                           8% to 12%
50% × 24% = 12% of all sales lost to size and fit alone
home goods                                                     12% to 16%
wrong size
apparel and activewear                                                                   20% to 28%   better size guides: measurements, models, fit notes
not as described
24%: normal for apparel
update photography and colour descriptions
but one SKU, a unisex hoodie, returns at 45%: a local defect                        shipping damage
85% of its returns are wrong size: the size chart has no body measurements                    reinforce the packaging
fix: exact chest and length measurements, body-model photos, fit notes                             free-text comments (natural language processing) add detail:
return rate 38% to 24% in eight weeks                                                   'looks mustard, not gold' calls for an undertone guide
bracketing: ordering several sizes to return the rest,
an information design failure, not a manufacturing defect
which seamless exchanges can serve
(the video gives 45% for the hoodie and 38% as its before-fix rate)
opening case: 87 of 218 returns cited incompatibility (40%)
Figure 7.1 The benchmarks, the 45% hoodie, the reason shares and the 38% to 24% are the video's; the 12% (50% × 24%) is the video's
own link.
T he Rate, the Benchmark and the Outlier
The standard calculation is return rate = units returned ÷ units sold × 100%: a merchant that sells 10,000 units and
receives 2,400 returns has a rate of 24%. It is simple, but it puts every item into one denominator and treats flawless
products like defective ones. Category context matters because customer behaviour and fit differ. Electronics, where
customers buy specific technical specifications, typically return 8% to 12%. Home goods sit between 12% and 16%.
Apparel and activewear naturally hover between 20% and 28% because of sizing and fit variability. Judging an
activewear brand against an electronics benchmark creates false alarms and wastes executive attention. An
aggregate can also hide a local fault. With an overall 24% that looks healthy, drilling into product lines reveals a severe
anomaly: a unisex hoodie returns at 45%, nearly double the category benchmark, while other items average under 20%.
Segmenting by individual stock keeping unit removes the apparent stability and exposes a local defect that needs a
targeted fix, not broad organisational change.
W E E K 1 1 · TO PI C 7 · RE TU RN RATE A ND RE A SO NS
Reason Codes and Matched Fixes
Once an anomaly is found, categorise returns by customer reason code. In a data set of 2,400 returns, 50% are wrong
size or fit (12% of total sales: 50% of the 24% rate), 25% say the item was not as described, 17% report shipping
damage and 8% changed their mind. Segmenting by reason turns an opaque metric into four distinct signals, each
pointing to a different remedy. Combine product segmentation with reason analysis to find the root cause. For the 45%
hoodie, 85% of returns are coded wrong size. The product page's size chart has no body measurements or fit
descriptors, so customers cannot tell whether a unisex item runs small or large: an information design failure and not
a manufacturing defect. Every reason maps to a remedy. For size errors, upgrade the size guide with exact chest and
length measurements, body-model photos and clear fit instructions. For description issues, update photography and
colour descriptions. For damage, reinforce the packaging. After the hoodie's size guide was updated, its return rate fell
from 38% to 24% over eight weeks, saving hundreds of unnecessary returns.
Beyond the Dropdown
Advanced analytics go beyond rigid dropdown codes by mining free-text comments with natural language processing:
returns coded "not as described" may repeatedly mention that a shirt looks mustard in person and not gold. Data can
also reveal bracketing, where customers order several sizes at once intending to return the rest. Understanding text
patterns and bracketing avoids misreading customer behaviour and lets operations apply targeted fixes, such as
precise undertone guides or seamless exchange workflows.
◈ KEYI DE A
Contextualised return rates avoid false alarms, aggregates conceal single-item anomalies and reason codes reveal
the true breakdown that links to a practical fix.
⚠ CO MMO NPITF ALL
Judging a return rate against the wrong category, or reading an aggregate as healthy. Both let a local defect run on.
◎ E XAM POI NT ER
Compute the rate, set it against the category benchmark, drill to the SKU outlier, split by reason code and name the
fix that matches the leading reason.
◍ INP RAC TICE
A hoodie at 45% returns was not a defect: its size chart lacked measurements, and fixing it cut the rate from 38% to
24%.
QUICKREC AP · TOPIC7
Rate = returned ÷ sold: 2,400 ÷ 10,000 = 24%; benchmarks 8% to 12%, 12% to 16%, 20% to 28%.
Reason codes: 50% size or fit, 25% not as described, 17% damage, 8% changed mind.
Hoodie 45%: 85% wrong size; size guide upgrade cut returns from 38% to 24%.
WEEK11 · TO PI C8 · RE DUCI NG RE TU RNS
  - **8.** Reducing Returns with Data
PA RT D · TO PI C8OF10 · SE RV ES LE A RNI NG O BJ EC TI VE4
IN ONE LINE
Rank return causes by impact, match a fix to the top cause and prove it with a control group before scaling, then
move on to the next cause.
Why T his Matters
A parts business deploys a digital fitment tool to curb component returns across its regional hubs, and tracks returns
against an unequipped control group. The tool cuts part returns by 30% within two months. Pre- and post-
implementation data confirm the change across both hub types: the control group stayed flat while treated hubs
declined steadily, which shows the tool itself drove the result. Online retailers often treat returns as an unavoidable
cost, but returned items are diagnostic signals packed with information. When an online footwear brand noticed an
18% return rate, it did not simply accept the loss. Instead of blanket policies such as restocking fees, it logged every
return with a specific reason code. Treating returns as data, and not as defective inventory, shifts a company from
passive cost absorption to targeted root cause elimination.
FRO M RE ASONCODESTOATESTED FI X
A footwear brand with an 18% return rate                                                          Match each fix to its cause
wrong size 60%                         fit 15%     damage 15%    mind 10%   1 collect and code every return
impact score = frequency × cost per return: wrong size is the biggest lever                 2 rank causes by impact score
treatment: a fit-prediction tool on the top 20 best-selling styles;                  3 design a fix matched to the cause
control: 20 comparable styles; a two-month trial
4 deploy to a treatment group
baseline, both groups                                                                   18%
5 compare with a control group; scale up
control after two months                                                                18%
other matched fixes
treatment after two months                                               12%                                          augmented-reality try-on for scale and shape;
real customer photos on diverse bodies cut 'not as described' by 20%;
better packaging for damage
reduction = (18 − 12) ÷ 18 = 33%; the control stayed flat,
so the tool, not seasonal noise, caused the fall                                        once one cause is fixed, the next becomes the priority:
a continuous loop, not a one-off project
without a control group, seasons or marketing can distort the numbers
opening: a fitment tool cut part returns 30% in two months
Figure 8.1 The reason shares, the 18%, 12% and 33% and the 20 and 20 styles are the video's and recompute ((18 − 12) ÷ 18).
Impact Scores and the Pipeline
Categorising returns turns raw logs into a distribution. For the footwear brand, the 18% rate breaks down into 60%
wrong size, 15% fit issues, 15% damage and 10% changed mind. Calculating an impact score = frequency × cost per
return isolated size mismatch as the highest-leverage problem. To fix it, follow the return reason analysis pipeline.
First, collect raw return data and categorise it with precise reason codes. Next, prioritise the highest-impact drivers
and design an intervention matched to that cause. Then deploy the fix to a treatment group, measure the reduction in
return rate and validate it against a control group before scaling company-wide. Without a control group an
intervention creates uncertainty, because seasonal trends or marketing shifts can distort return numbers. To prove
causation, split products into a treatment group that receives the new tool and a control group that keeps the status
quo, and measure the percentage reduction in return rate against the baseline. If only the treatment group improves,
the fix caused it.
WEEK11 · TO PI C8 · RE DUCI NG RE TU RNS
Worked Example: A Fit Prediction T ool
The footwear brand faces an 18% baseline return rate, with wrong size at 60% of returns. It builds a fit prediction tool
using customers' purchase histories across other shoe brands, through secure data integration; the tool predicts the
right size before checkout. The team deploys it on its top 20 best-selling styles and keeps a comparable 20 styles as
the control set over a two-month trial. In the treatment group, wrong-size returns fall sharply and the overall return rate
drops from 18% to 12%: a 33% reduction ((18 − 12) ÷ 18). The control group stays flat at 18%. The gap between
treatment and control confirms that the tool, not seasonal noise, caused the improvement and justifies a full rollout.
The principle is to match the intervention to the return reason. For apparel and home goods hit by "not as expected"
returns, augmented-reality virtual try-on lets customers preview scale and shape before buying, and replacing model-
only photos with real customer images on diverse bodies cuts "not as described" returns by 20%. Simple fixes such as
better packaging solve shipping damage. Different causes always need different solutions.
A Continuous Loop
Reducing returns is not a one-time project but a continuous loop. Once an intervention removes the main cause, the
next highest reason becomes the new priority. By capturing reason codes, designing cause-matched interventions and
validating the results with control groups, e-commerce brands turn return logistics into an ongoing driver of profitability
and customer trust.
◈ KEYI DE A
Returned items carry diagnostic information. Frequency times cost isolates the key priorities, and comparing
treatment with control confirms true causation.
⚠ CO MMO NPITF ALL
Rolling out a fix and crediting it for the fall in returns without a control group. Seasons and marketing can move the
numbers on their own.
◎ E XAM POI NT ER
Code the reasons, rank by frequency × cost, match a fix to the top cause, run treatment and control, compute the
percentage reduction and name the next priority.
◍ INP RAC TICE
The fit tool cut returns from 18% to 12% in 20 styles while the 20 control styles stayed at 18%.
QUICKREC AP · TOPIC8
Footwear returns: 60% wrong size, 15% fit, 15% damage, 10% changed mind.
Impact score = frequency × cost per return; size mismatch ranked first.
Treatment 18% to 12% (a 33% cut); control flat at 18%: the tool caused it.
Match fixes to causes; repeat the loop with the next cause.
WEEK11 · TO PI C9 · DIGI TA L PAYM E NTS
P AR TE · L ES SON5 · P AY M ENT AND FR AU D ANAL YTICSINI ND I AN E- COMM ER CE
Analysing Digital Payment Data
Topic 9 of 10 · Serves learning objective 5
IN ONE LINE
An overall checkout rate hides which payment lane is leaking, so compute success rates per method, find the
dominant failure cause and fix that cause.
Why T his Matters
High transaction drop-off on net banking redirects is stalling urgent spare-part dispatches across a regional hub
network, while cash on delivery orders face high refusal rates at the doorstep and tie up inventory in transit. Payment
friction can be tuned only with granular insight into each digital channel. Consider a grocery delivery app with an overall
checkout conversion rate of 75% on paper: three of four customers complete their purchase, which seems healthy.
But one aggregate figure hides a critical divide. UPI (Unified Payments Interface) transactions complete at 96%, while
net banking attempts stall at just 78%. Relying only on top-level metrics leaves product teams blind to checkout
friction that quietly drains revenue every day. Picture checkout as a multi-lane highway: each customer picks a
payment channel and each lane runs on its own infrastructure. In Indian e-commerce five methods dominate: UPI,
credit and debit cards, net banking, digital wallets and cash on delivery. Each relies on different authentication
protocols, third-party bank gateways and network rails, so each has its own throughput and failure mechanisms.
SUCCESS BY METHODANDTHE FA I LU RE CAUSES
75% overall hides a 96% lane and a 78% lane                                              Inside the 22% net banking failure
Method                           Attempts                 Success              Completed                        60%                                  20%             15%
UPI                              40,000                   96%                  38,400          red: timeouts 60% · amber: declines 20% · blue: network 15% · grey: other 5%
timeouts mean a clunky bank redirect, not fraud or balances
Cards                            30,000                   —                    —
Net banking                      15,000                   78%                  11,700                         In-app OTP flow replaces the redirect
timeouts fall from 60% to 20% of failures; net banking
Wallets                          10,000                   —                    —
success rises from 78% to 87% on 15,000 attempts:
9% × 15,000 = 1,350 orders a month
Cash on delivery                 5,000                    —                    —
success rate = successful ÷ attempted × 100%, per method, to remove                                             Smart routing
volume bias; net banking loses 15,000 − 11,700 = 3,300 orders a month                       a router reads live success data across bank gateways and
diverts traffic from a failing one in milliseconds
five methods, each on its own rails: UPI, cards, net banking,
wallets and cash on delivery
segment by method before optimising: overall metrics hide the leak
region: tier one cities are mobile-first, UPI over 60% of volume;
tier three: cash on delivery is 63%; net banking stays at 78 to 88% everywhere
Figure 9.1 The volumes, 96% and 78%, 38,400 and 11,700, the failure shares and the 78% to 87% are the video's and recompute; the cards, wallet and cash rates are
not given.
T he Success Rate and a Worked Example
For any method X, the payment success rate = successful transactions ÷ attempted transactions × 100%. Evaluating
each channel on its own removes volume bias: a low-volume channel with severe failure can destroy customer trust,
while a high-volume channel can hide platform degradation. Take a month with 100,000 checkout attempts: 40,000 on
UPI, 30,000 on cards, 15,000 on net banking, 10,000 on wallets and 5,000 on cash on delivery. Applying the channel
success rates gives 38,400 UPI successes (96%) but only 11,700 net banking completions (78%). Net banking alone
accounts for 3,300 lost transactions (15,000 − 11,700): a primary revenue leak that needs an immediate root cause
diagnosis.
WEEK11 · TO PI C9 · DIGI TA L PAYM E NTS
Failure Causes, Region and Smart Routing
Look inside net banking's 22% failure rate. Categorising failures by log signature gives four causes: 60% are portal
timeouts, where users stick on external bank redirect pages; 20% are bank declines; 15% are network connection
errors; and 5% are miscellaneous. Because 60% are timeouts, the root cause is a clunky redirect experience, not
customer fraud or account balances. Payment mix varies by region and device. In urban tier-one cities, mobile-first
users lean on UPI, which drives over 60% of checkout volume with high success. In rural tier-three areas, cash on
delivery accounts for 63% of transactions because of trust, and mobile infrastructure limits network reliability. Net
banking success stays low, between 78% and 88%, across all regions and devices: so while payment mix depends on
location, net banking failure is a structural platform problem everywhere. On the back end, smart routing engines read
real-time success data across all processing paths: if one bank gateway shows high latency or failure spikes, the
router sends traffic to gateway B or C in milliseconds, lifting overall completion without any change for the customer.
T he Fix, in Numbers
To tackle the 60% timeouts directly, the product team builds an in-app OTP aggregation flow that replaces the external
bank redirect with native authentication. Portal timeouts fall from 60% to 20% of failures, and net banking success
rises from 78% to 87% on the 15,000 monthly attempts. Recovering 9% means 1,350 orders back every month (15,000
× 9%). Segmenting by payment method directly drives targeted engineering and measurable revenue recovery.
◈ KEYI DE A
Overall metrics hide friction in individual channels. Each method runs on distinct technical rails with its own failure
mechanisms, and per-channel success rates isolate bottlenecks without volume bias.
⚠ CO MMO NPITF ALL
Reading a 75% overall conversion as healthy, or blaming fraud and balances for a failure that is really a redirect
timeout.
◎ E XAM POI NT ER
Segment attempts by method, compute each success rate, count the lost transactions, break the failures down by
cause and size the recovery from the fix.
◍ INP RAC TICE
Replacing the bank redirect with in-app OTP authentication brought back about 1,350 net banking orders a month.
QUICKREC AP · TOPIC9
Five methods: UPI, cards, net banking, wallets, cash on delivery; success = successful ÷ attempted.
UPI 38,400 of 40,000 (96%); net banking 11,700 of 15,000 (78%): 3,300 lost.
Net banking failures: 60% timeouts, 20% declines, 15% network, 5% other.
In-app OTP lifts success to 87%: 1,350 orders a month; smart routing diverts from failing gateways.
WEEK11 · TO PI C10 · F RA UDA NA LYTI CS
  - **10.** Fraud and Risk Analytics Basics
PA RT E · TO PI C10OF10 · SE RV ES LE A RNI NG O BJ EC TI VE5
IN ONE LINE
Weight several warning signals, in context, into a 0 to 100 risk score that routes each order to approve, verify or
block, so fraud is stopped without turning away honest customers.
Why T his Matters
Overnight, automated security rules block fraudulent stolen-card transactions, but the rigid filter also rejects major
bulk orders from verified fleet clients preparing for seasonal demand. Over-blocking legitimate purchases damages
trust and burns real revenue: every legitimate customer blocked is a future sale lost to a competitor, not fraud
prevented. A hidden crisis often emerges. On one side, an established repeat customer tries to buy gifts, but a rigid
filter flags the order as suspicious and blocks it. On the other, a fraudster using a stolen card passes basic checks
and is approved. Blocking fraud is essential, but over-blocking genuine shoppers destroys trust and sacrifices
revenue. How do we protect revenue without alienating the most valuable customers?
THE RI SKSCO RE ANDITSTH RE E LA NES
A risk score from 0 to 100 routes every order to one of three lanes
green: under 30                                                       yellow: 30 to 70                                           red: over 70
15: legitimate                                                                                                              85: probable fraud
35: repeat buyer, ₹45,000                                                                88: new account, 5 orders in 1 hour
Green lane                                                             Yellow lane                                                   Red lane
instant approval: 95% of volume, minimal                                soft verification (a one-time password)                       automatic block: catches 98% of fraud
friction                                               or human review: the 35 is approved                            attempts, with no human needed
after an SMS check
An electronics retailer
weighted signals: address match, order size ratio, account age,
card velocity and location                                                                           Fraud loss            Genuine shoppers blocked
context decides: the same ₹80,000 order with mismatched addresses is                                Before strict rules      2.5%                  —
high risk on a two-hour-old account, far lower on a two-year-old one
at festival time                                                     Strict rules             1.2%                  2%
attack types: stolen card, chargebacks, friendly fraud, cash-on-delivery abuse                      Account age weighted     low                   0.3%
Figure 10.1 The scores, the 30 and 70 thresholds, 95% and 98% and the retailer's 2.5%, 1.2%, 2% and 0.3% are the video's.
Attack T ypes and Warning Signals
Four common attack vectors. Stolen card fraud uses compromised credentials for unauthorised purchases.
Chargebacks occur when stolen cards lead to forced bank refunds and merchant penalties. Friendly fraud is when
legitimate buyers falsely claim they never received an order to keep the product. Cash on delivery abuse is fake
orders refused on arrival. Each leaves distinct digital footprints, found through observable warning signals. Analysts
rely on three: billing and shipping mismatch (delivery location differs from the card's registered address); unusual
order patterns (sudden jumps in order size or rapid checkout speed); and account age risk (brand-new accounts
making high-value purchases within minutes of creation). Treating any one flag as proof creates large numbers of
false positives, so every signal must be read in its customer context. Take two identical orders that both trigger a
billing mismatch. A new account created two hours ago orders ₹80,000 of electronics with mismatched addresses
and no history: the mismatch carries maximum weight and signals severe risk. A two-year-old account places the
same order in festival season: its tenure and normal velocity act as a context filter that heavily discounts the
mismatch.
WEEK11 · TO PI C10 · F RA UDA NA LYTI CS
T he Risk Score and T hree Lanes
Instead of rigid binary rules, modern platforms compute a probabilistic risk score from 0 to 100. Several signals
(address match, order size ratio, account age, card velocity and geographic location) are weighted and combined in a
scoring function. Rather than asking whether an order is fraud, the model quantifies how likely it is: a score of 15
means high confidence that it is legitimate, while 85 means probable fraud. The score drives a three-tier decision.
Orders scoring under 30 enter the green lane and are approved at once: this covers 95% of volume with minimal
friction. Orders scoring over 70 enter the red lane and are blocked automatically, catching 98% of fraud attempts. The
middle zone, 30 to 70, is the yellow lane: ambiguous orders trigger soft verification, such as a one-time password, or
human review, balancing security with conversion.
Worked Examples and Continuous T uning
A repeat customer orders ₹45,000 of goods before Diwali. Account age, velocity and order size give a moderate score
of 35. The order goes to the yellow lane, an instant SMS check confirms the buyer and the order is approved smoothly.
A new account that attempts five transactions in an hour scores 88, goes to the red lane and is blocked at once,
preventing chargeback losses with no human step. Fraud analytics needs continuous monitoring and refinement. An
electronics retailer first cut fraud from 2.5% to 1.2% with strict rules, but accidentally blocked 2% of genuine holiday
shoppers. After it adjusted the rules to weight account age, false positives fell to 0.3% while fraud losses stayed low.
Fraud patterns keep evolving as bad actors adapt, so lasting profitability depends on balancing fraud prevention, false-
positive reduction and ongoing model tuning.
◈ KEYI DE A
Rigid rules decline genuine shoppers. Customer history adds context, weighted signals give one score, and the score
routes each order to approve, verify or block.
⚠ CO MMO NPITF ALL
Treating one warning signal as proof of fraud. A billing mismatch on a two-year-old account in festival season is not
the same as one on a two-hour-old account.
◎ E XAM POI NT ER
List the attack types and the three warning signals, explain why context matters, give the 30 and 70 thresholds with
the action for each lane and track false positives.
◍ INP RAC TICE
A ₹45,000 pre-Diwali order scored 35, passed an SMS check and was approved, while a new account's five orders in
an hour scored 88 and were blocked.
QUICKREC AP · TOPIC10
Attacks: stolen card, chargebacks, friendly fraud, cash on delivery abuse.
Signals: billing and shipping mismatch, unusual order patterns, account age risk; read them in context.
Score 0 to 100: under 30 green (95% of volume), 30 to 70 yellow (verify), over 70 red (blocks 98% of fraud).
Weighting account age cut false positives from 2% to 0.3% with fraud kept low.
WEEK11 · CO NSO LI D ATI ON
Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO             What you should now be able to do                                                                                  Where it was covered
  - **1.** Analyse the order lifecycle and identify fulfilment bottlenecks                                                    Topics 1–2 · Figs 1.1, 2.1
  - **2.** Measure inventory velocity and link it to replenishment                                                            Topics 3–4 · Figs 3.1, 4.1
  - **3.** Analyse stock-outs and use forecasting to prevent them                                                             Topics 5–6 · Figs 5.1, 6.1
  - **4.** Analyse returns and refunds and reduce their business impact                                                       Topics 7–8 · Figs 7.1, 8.1
  - **5.** Analyse digital payment performance and apply basic fraud-analytics                                                Topics 9–10 · Figs 9.1, 10.1
concepts in an Indian e-commerce context
The Module in Brief
This is the operational side. The order lifecycle is a chain (placed, confirmed, packed, shipped, delivered), and a delay
at one stage compounds down every stage after it: one staffing gap at packing turned a five-day promise into a seven-
day delivery. Sell-through and turnover reveal which inventory is genuinely earning its shelf space. That blended 5.5
figure was hiding festive stock moving 18 times a year next to furniture barely moving at 0.8. A stock-out's real cost is
best measured in lost sales, not just the number of days a product was unavailable. Return reason codes point to
specific fixes (a size guide, better photos, sturdier packaging) and not to one generic response, which is how the
footwear brand took its return rate from 18% down to 12%. And payment success and fraud prevention both need
balance: catching real problems without blocking a genuine customer at checkout.
THEMODU LE AT AG LA NCE
The unglamorous side of e-commerce: five operating lenses
Orders                    Inventory                         Stock-outs                            Returns                        Payments
five stages, stage            sell-through,                     lost sales from                 reason codes point to               success rate by
SLAs; a delay          turnover and GMROI by               demand rate; forecast                  specific fixes,               method; fraud scores
compounds downstream          category; reorder by                and safety stock                  tested with a control              balance risk and
velocity                                                                                                sales
after the customer clicks to buy: the part they never see, where the biggest fixable problems hide
Segment, find the real cause, then fix that cause
Figure M1 Orders, inventory, stock-outs, returns and payments: five operating lenses on the part of e-commerce customers never see.
WEEK11 · CO NSO LI D ATI ON
Glossary and Self-Check
Term                                   Definition                                                                       Topic
ABC analysis                           Ranking items by cumulative sales value into classes A, B and C                  4
Bracketing                             Ordering several sizes at once intending to return most of them                  7
Bottleneck                             The stage with the largest positive SLA gap                                      2
Chargeback                             A forced bank refund, with merchant penalties, after a fraudulent purchase
Control group                          Items or users kept on the status quo to prove an intervention caused a change   8
Economic order quantity                The order size at the minimum of the total cost curve                            4
GMROI                                  Gross margin return on inventory investment: turnover × gross margin             3
Term                                   Definition                                                                       Topic
Impact score                           Frequency of a return reason times its cost per return                           8
Inventory turnover                     Cost of goods sold divided by average inventory value                            3
Lost sales                             Typical daily demand × days out of stock × unit price                            5
OTS, STD, OTD                          Order to ship time, ship to delivery time and on-time delivery percentage        1
Payment success rate                   Successful transactions divided by attempted, per method                         9
Reason code                            The recorded cause of a return                                                   7
Reorder point                          The stock level that triggers an order: demand × lead time                       4, 6
Term                                   Definition                                                                       Topic
Return rate                            Units returned divided by units sold, times 100%                                 7
Risk score                             A 0 to 100 estimate of fraud likelihood from weighted signals
Safety stock                           A buffer above the reorder point that absorbs demand variation                   4, 6
Sell-through                           Units sold divided by units available in a window                                3
SLA and SLA gap                        A guaranteed stage time limit, and actual time minus that target                 1, 2
Smart routing                          Sending payments to the best-performing gateway in real time                     9
Stock-out rate                         Days out of stock divided by days observed, times 100%                           5
WEEK11 · CO NSO LI D ATI ON

### Self-Check
Ungraded practice. Answer from memory first, then check.
Q1 Packing has a 4-hour SLA and takes 14. The courier's trucks leave every 48 hours. What happens to delivery, and what
do you check first?
A 10-hour delay becomes a 48-hour one. The package misses its slot; trace the order back to the packing stage and its adherence,
not the courier alone.
Q2 Packing averages 8 hours on a 5-hour SLA; delivery takes 48 hours on a 48-hour SLA. Which is the bottleneck, and
what happens after the fix?
Packing (+3 hours, a 60% overrun). Delivery at 50 against 48 then becomes the next bottleneck: bottlenecks are dynamic.
Q3 A 2-hour overrun affects 1,000 orders a day; 15% of delayed customers cancel repeat purchases at a lifetime value of
$200. What is the daily cost?
About $2,500. 2 ÷ 24 × 1,000 = 83 shipments; 83 × 15% × $200.
Q4 Cost of goods sold is 50 lakh and average inventory 10 lakh. Find turnover and days in stock. Product A turns 10 times
at 10% margin; B turns 4 times at 45%. Which earns more per rupee?
5 times and 73 days; B. GMROI is 1.0 for A and 1.8 for B: 80% more.
Q5 Why do chargers and adaptors need different replenishment rules?
Different velocity and variability. Chargers: 955 units every 19 days at 731; adaptors: 42 units about yearly at 4; classify with ABC
and size the order at the cost minimum.
Q6 A best seller sells 20 a day and is out for 3 days; a slow item sells 1.5 a day and is out for 10. Compare the losses at
$45 and $30.
$2,700 against $450. 60 units against 15; six times more for the shorter outage.
Q7 Baseline demand is 15 a day, the seasonal factor 1.67 and the lead time 7 days. Find the forecast and the reorder
points.
About 25 a day; 105 and 175 units. A fixed point of 105 leaves two days of stock-outs at the peak.
Q8 A 24% return rate in activewear and a hoodie at 45%, of which 85% is wrong size. What do you conclude and what is
the fix?
The 24% is normal (20% to 28%); the hoodie has a local defect. The size chart lacks body measurements: better guides cut the
rate from 38% to 24%.
Q9 A fit tool takes treated styles from 18% to 12% while the control stays at 18%. What is the reduction and why is the
control needed?
33%. (18 − 12) ÷ 18; the flat control shows the tool, not seasons or marketing, caused it.
Q10 Net banking has 15,000 attempts at 78%, and 60% of failures are timeouts. What does an in-app OTP flow achieve?
And what do scores of 35 and 88 do?
Success to 87%: 1,350 orders a month. A 35 goes to the yellow lane for verification; an 88 goes to the red lane and is blocked.
