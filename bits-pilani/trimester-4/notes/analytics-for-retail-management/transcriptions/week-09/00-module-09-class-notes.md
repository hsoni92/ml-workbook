# Module 9: Retail Analytics and Resource Allocation

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTING ORIENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Retail Data Analysis Using Excel
  - **1.** Market basket analysis and lift, with the Excel demonstration
  - **2.** Using lift to optimise store layout, with the Excel Solver demonstration
  - **3.** RFM analysis
  - **4.** Optimising direct mail campaigns
- **Part B.** Lesson 2 · Measuring Sales Effort
  - **5.** Identifying the sales to marketing effort relationship
  - **6.** Modelling marketing response to sales force effort
  - **7.** Optimising the allocation of sales effort
  - **8.** Allocating supermarket shelf space
CONSOLID AT ION
Module summary, by learning objective
Concept map, glossary and self-check
This module applies retail analytics to understand customer buying patterns and to optimise the allocation of
resources. It covers market basket analysis, RFM analysis, sales effort optimisation and supermarket shelf space
allocation.
The Introduction frames it as two analytical domains. The first is product and customer analytics: co-purchasing
patterns reveal which items belong together, which helps managers place products and arrange aisles, and RFM
analysis of recency, frequency and monetary value groups customers and sharpens direct mail campaigns. The
second is resource allocation: response models map how sales volume reacts to marketing effort, so that sales
force time and shelf space go where they earn most. The Introduction lists four learning objectives: to explain
how market basket analysis, lift and RFM show purchasing behaviour and customer value; to judge how such
insights drive actions such as store layout and direct mail; to analyse the relationship between sales effort and
market response with response models; and to assess how to allocate sales effort and shelf space for the best
expected response and return on investment. The three objectives below follow the course outline. The Module
Summary adds that data-driven decision making is a continuous cycle: pairing customer data analytics with
response modelling turns raw numbers into profitable retail strategies.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Apply retail analytics techniques to identify customer and product buying patterns.
  - **2.** Optimise the allocation of sales effort and supermarket shelf space.
  - **3.** Use analytical approaches to improve retail marketing and resource allocation decisions.
Three Ideas the Module Keeps Returning To
IDEA 1 IDEA 2 IDEA 3
Test Against Chance                               Judge by Return                         Equalise the Margin
Counts mislead: lift and scores compare         Volume is not the aim: ROI and net profit   Spend the next unit of effort or space
what happened with what chance                 decide which action is worth taking.        where it earns most, until returns
predicts.                                                                                   balance.
Topic Map
Topic        What it covers                                                                               Lesson       Serves
  - **1.** Market baskets; support, confidence and lift; filters and cautions; Excel build on 5,000     1            LO 1
transactions
  - **2.** Lift as a layout signal; zones and rules; the combinatorial problem; Excel Solver shelf      1            LO 1, 3
plan
  - **3.** Recency, frequency and monetary value; quintile scores and codes; the boundary cliff;        1            LO 1
exact RFM
  - **4.** Blanket against targeted mailing; response rate, conversion rate and ROI; tiers              1            LO 3
  - **5.** The effort-response chain; units of effort; the response curve and marginal response         2            LO 2
  - **6.** Power and ADBUDG curves; fitting and forecasting; the profit-maximising effort               2            LO 2
  - **7.** The three-layer profit model; marginal profit; equalising it across products; Solver         2            LO 2, 3
  - **8.** Shelf space response; the Gompertz curve; opportunity cost; marginal reallocation            2            LO 2, 3
Beyond the Videos
Activity                              What it involves                                                             Time
Practice quizzes                      Short quizzes after each lesson video                                        2–5 mins
each
Reading 1 (Lesson 1)                  Market Basket Analysis of a Health Food Store in Thailand                    10–15 mins
(ScienceDirect)
Reading 2 (Lesson 2)                  Retail shelf space planning problems: A comprehensive review and             15–20 mins
classification framework (ScienceDirect)
Excel demonstrations                  Supplementary videos for Lesson 1, Video 1 (market basket analysis and       —
lift in Excel) and Video 2 (Excel Solver for the store layout); both are
covered in Topics 1 and 2
Excel in class                        Worked examples discussed live for RFM analysis, direct mail campaigns       —
and the allocation of sales effort
Experiential learning lab             To be confirmed                                                              —
Discussion prompt                     Open-ended peer discussion                                                   10–15 mins
Graded quiz                           Covers Weeks 7 to 9                                                          30 mins
Live session                          Name to be confirmed                                                         60 mins
Key Terms and Formulas at a Glance
Market basket                                                              Support
Items bought in one visit.                                                 Share of baskets holding both items.
Confidence                                                                 Lift
Chance of B given A.                                                       Observed over expected together.
RFM code                                                                   Quintile scoring
Three quintile scores, such as 555.                                        Five equal groups scored 1 to 5.
Exact RFM                                                                  Response rate
Raw values, no bins.                                                       Responses over mailers sent.
Conversion rate                                                            ROI
Purchases over responses.                                                  Net profit over campaign cost.
Response function                                                          Diminishing returns
Sales as a function of effort.                                             Each unit adds less than the last.
Marginal profit                                                            Gompertz curve
Profit from one more unit of effort.                                       S-shaped space to profit response.
The Formulas Worth Memorising
Result                            Formula                                                      Worked instance
Support                           transactions with both items ÷ all transactions              200 ÷ 1,000 = 20%
Confidence, A to B                support of both ÷ support of A                               200 ÷ 300 = 66.7%
Lift                              P(A and B) ÷ (P(A) × P(B))                                   200 ÷ 120 = 1.67
Response rate                     responses ÷ mailers sent × 100                               200 ÷ 10,000 = 2%
Conversion rate                   purchases ÷ responses × 100                                  50 ÷ 200 = 25%
Return on investment              (revenue − campaign cost) ÷ campaign cost × 100              −500 ÷ 3,000 = −16.7%
Power curve                       y = a × x^b, with b between 0 and 1                          a = 222.53, b = 0.3632
ADBUDG curve                      y = A + (B − A) × x^C ÷ (D + x^C)                            four parameters
Net profit                        Σ quantity × unit margin − total calls × cost per call       maximise by allocation
Gompertz curve                    y = a × exp(−c × exp(−b × x))                                space to profit
1.67                                  555                                 +4,000                              $9,650
lift of meat and vegetables:          the RFM code of a                   net units from moving 100           category profit after
67% more often together               champion customer                   calls from product B to             reallocating 15 feet by
than chance                                                               product A                           marginal return

## Market Basket Analysis and Lift

### Part A: Lesson 1 · Retail Data Analysis Using Excel
*Topic 1 of 8 · Serves learning objective 1*
IN ONE LINE
Market basket analysis turns receipts into association rules; support and confidence describe how often items
meet, and lift tests the pairing against chance, so that only genuine affinities are acted on.

### Why This Matters
In a gourmet grocery aisle the category operations director watches evening shoppers fill their carts with
speciality pasta, and the merchandising lead notes strong sales of both pasta and imported olive oil. Yet he
cannot confirm whether shoppers buy them together on purpose or by coincidence. High sales volume alone does
not prove product affinity. Checking the baseline purchase percentages against the observed joint purchases
shows whether the pairing is statistically meaningful, and here the rate of buying both far exceeds what random
chance would predict, which signals a genuine customer preference. Take a grocery store with hundreds of
products. When a customer adds bread to the cart, do they pick vegetables at random, or are some items
systematically drawn together? Market basket analysis turns raw receipts into structured transaction grids by
looking at which items occur together in single trips, so chaotic shopping behaviour becomes usable data
patterns.
> *SUPPORT , CONFIDENCEANDLIFT , ANDTHEFI LT ERTH AT FOL LO WS*
Support, confidence and lift on 1,000 receipts                                                           From raw rules to actionable pairs
Measure                                        Working                                    Result
47 raw associations
Receipts with meat, vegetables, both           300, 400 and 200 of 1,000
lift above 1.5 removes random pairings
Support                                        200 ÷ 1,000                                20%
Confidence, meat to vegetables                 200 ÷ 300                                  66.7%
support above 2% removes rare noise
> *Expected together if independent               1,000 × 0.30 × 0.40                        120*
15 actionable opportunities
Lift                                           200 ÷ 120                                  1.67
lift above 1: meat and vegetables co-occur 67% more often                          Pair                                  Volume                              Lift
than chance predicts
Bread and milk                        high support                        1.17
high confidence can mislead if the second item is already popular:
lift compares actual co-occurrence with the independent baseline                     Meat and vegetables                   lower volume                        1.67
A market basket is the set of items bought in one visit                                             rank opportunities by lift, unit margin and transaction scale:
high lift alone does not guarantee high profit
ingest logs        frequent sets       candidate rules        score metrics               decide               lift shows co-occurrence, not cause: a hidden third variable such as
meal planning may drive both purchases
rules are written A implies B and drive recommendation widgets,                                      validate with AB tests and track each deployed rule for decay
shelf layouts and bundle promotions
*Figure 1.1 The 1,000, 300, 400 and 200, the 20%, 66.7%, 120 and 1.67, the 1.5 and 2% thresholds, the 47 and 15 and the 1.17 are the video's and*
recompute.

## Market Basket Analysis and Lift

### Baskets, Rules and Three Kinds of Analysis
A market basket is the set of items bought during one visit. From such baskets we build association rules, written
A implies B: a directional relationship that asks whether buying item A raises the likelihood of buying item B. Such
rules power personalised online recommendation widgets, shelf layouts and bundle promotions in physical and
digital stores. The analysis works in three ways. Descriptive analysis finds past co-occurrences, for example to
tune a store layout. Predictive analysis projects future purchases to feed real-time recommendation engines.
Differential analysis compares buying behaviour across customer segments or time frames, which isolates
seasonal shifts and changing habits so that strategies stay responsive. Turning receipts into revenue follows a
five-stage pipeline: ingest the transaction logs, extract frequent item combinations, generate candidate
association rules, evaluate their strength with statistical metrics and, finally, move the best rules into real
decisions that update store layouts, inventory targets and checkout recommendation algorithms.

### Support, Confidence and Lift: a Worked Example
Take a store with 1,000 transactions in its data set: 300 receipts contain meat, 400 contain vegetables and 200
contain both. Support measures how often the pair occurs overall: transactions with both items over all
transactions, so meat and vegetables have a support of 200 ÷ 1,000 = 20%. Confidence adds direction. Given that
a customer bought meat, what is the probability that they also buy vegetables? Divide the joint support by the
support of meat alone: 200 ÷ 300 = 66.7%. However, high confidence can mislead when the second item is
already popular. To isolate real affinity, work out the expected co-occurrence under complete independence: 1,000
transactions × 30% (meat) × 40% (vegetables) = 120. Lift compares the actual co-occurrence with that random
baseline: 200 ÷ 120 = 1.67. Because lift exceeds one, meat and vegetables show a positive association, occurring
together 67% more often than chance predicts. This one metric separates genuine product affinity from
coincidence, and so serves as the main filter for finding cross-selling opportunities.

### Filtering, Causation and Profit
In a large catalogue, mining the transactions produces thousands of candidate rules. To avoid wasted effort,
retailers apply a two-stage filter: a minimum lift above 1.5 removes random pairings, and a minimum support
above 2% removes rare noise. In the video this funnel narrows 47 raw associations to 15 actionable opportunities.
Two mistakes need avoiding. The first is to confuse high lift with causation: lift measures statistical co-
occurrence, not cause and effect. Buying meat does not cause vegetable purchases; both are often driven by a
hidden third variable such as meal planning, and ignoring this leads to flawed promotions and misplaced layout
changes. The second is to assume that high lift means high profit. Bread and milk have high support and volume
but a low lift of 1.17, while meat and vegetables have lower volume but a higher lift of 1.67, so opportunities must
be ranked by lift together with unit margins and transaction scale. Finally, filtered rules are checked against
business constraints and tested with targeted AB tests, and deployed rules are tracked for decay in performance
over time.
Excel Demonstration: Support, Confidence and Lift from 5,000 Transactions
Supplementary material for this video. The demonstration applies the same metrics in Excel to a data set of 5,000
transactions. The columns are the transaction ID and eight items: butter, bread, milk, chocolate, eggs, cheese,
onion and apple. A 1 means the item was bought in that transaction and a 0 means it was not. Transaction 1, for
example, holds bread, butter and milk; transaction 10 holds milk, chocolate, cheese and onion.

## Market Basket Analysis and Lift
THE EXCEL BUILD, STEP BY STEP
Excel demonstration: 5,000 transactions, eight items                                                          What the sheet shows
1 Data                                                                                        Quantity                                                     Value

### transaction ID and eight items: butter, bread, milk, chocolate, eggs,
Bread frequency                                              2,414
cheese, onion, apple; 1 = bought, 0 = not
Butter frequency                                             2,325
2 Table
Two items bought together                                    2,222
select, Insert, Table, name it sales (headers on): banded rows, filter
arrows, auto-expansion
Two-way lift, bread and butter                               1.98
3 Frequency and support                                                                       Lift, chocolate and milk                                     1.72

### INDIRECT counts the ones in each item's column; support = frequency ÷
Three items together                                         819 of 5,000
5,000
Three-way lift                                               1.77
4 Pair support
multiply two columns row by row, sum the ones, ÷ 5,000; zero if either                                         2,222 ÷ (5,000 × 0.4828 × 0.4650) = 1.98: the direct count method
item is absent
matches the support method (the 0.4828 and 0.4650 are derived)
5 Confidence and lift                                                                                           customers are 1.72 times more likely to buy chocolate and milk
pair support ÷ support of one item; ÷ support of the other; diagonal set                                 together than at random: keep them together; likewise bread and butter
to 1 by hand
three-way: 819 ÷ (5,000 × share of item 1 × share of item 2 × share
colour scales (Conditional Formatting) make high and low lifts easy to spot                     of item 3); item lists come from Data Validation, so it is dynamic
*Figure 1.2 The 5,000 transactions, the frequencies 2,414 and 2,325, the 2,222, 1.98, 1.72, 819 and 1.77 are the demonstration's; the 0.4828 and*
0.4650 shares are derived from the frequencies.
Step 1: make a table. Select all the data, choose Insert, then Table, name it (the demonstration calls it sales) and
confirm that the table has headers. The table gives banded rows that make rows easy to follow, filter and sort
arrows on each column and automatic expansion: add a column or row next to it and the table grows to include it.
Step 2: frequency and support. On a new sheet, list the eight items in column A. For each item, the INDIRECT
function points to the matching column of the sales table and counts the ones: bread appears 2,414 times and
butter 2,325 times. Support is each frequency divided by 5,000, the total number of transactions. Step 3: support
for pairs. Lay the items across rows and columns. For each pair, INDIRECT again reads the two columns,
multiplies them row by row (so a row counts only if both items were bought, because a zero in either gives zero),
sums the ones and divides by 5,000. Step 4: confidence. Divide a pair's support by the support of one item: for
example, the support of bread and butter divided by the support of butter, and the support of bread and milk
divided by the support of milk. Step 5: lift. Divide each confidence by the support of the other item, for example
the bread and butter confidence by the support of bread. The diagonal, an item against itself, is set to 1 by hand
because it has no meaning, and the table is symmetric: the lift of milk and bread appears twice.
Reading the matrix. Chocolate and milk have a lift of 1.72: customers are 1.72 times more likely to buy chocolate
and milk together than to buy them separately at random, so keeping milk and chocolate together is a sound idea.
Bread and butter, at 1.98, are likewise a good pair. In a big table it is hard to spot high and low values, so use
conditional formatting: select the data, choose Conditional Formatting, then Colour Scales and pick a scale (the
demonstration uses the topmost). Lift for three items. Lift is not limited to pairs. To make a three-item version
dynamic, build lists with Data Validation (Data, Data Tools, Data Validation, List), taking the source from the row of
item names and create separate lists for items 1, 2 and 3. Count the transactions (5,000) and the number
containing each item, and convert each to a fraction of all transactions. For two items, the number bought
together (2,222) divided by 5,000 × the fraction for item 1 × the fraction for item 2 gives the two-way lift, 1.98,
which matches the support method. For three items, 819 transactions out of 5,000 contain all three; dividing 819
by 5,000 × the three fractions gives a three-way lift of 1.77. Either method can be used for a two-way lift, and more
items can be added to see how purchases affect each other. (The two items in the two-way example are bread
and butter, since the result equals their lift; the third item is not named.)

## Market Basket Analysis and Lift
◈ KEY IDEA
Raw checkout receipts become structured matrices. Support and confidence track purchase probabilities, lift
divides the actual joint purchases by the expected ones and high lift must match healthy margins and be validated
in controlled store trials.
⚠ COMMON PITFALL
Reading high confidence or high volume as affinity, or reading high lift as cause. Popular items meet by chance, and
a hidden third variable may drive both.
◎ EXAM POINTER
Count the baskets, compute support, then confidence, then the expected count under independence and divide the
actual count by it; filter on lift above 1.5 and support above 2%.
◍ IN PRACTICE
Meat and vegetables at a lift of 1.67 beat bread and milk at 1.17 as a cross-selling target, even with lower volume.
QUICK RECAP · TOPIC 1
A market basket is the items in one visit; a rule A implies B asks whether A raises the chance of B.
Support 200 ÷ 1,000 = 20%; confidence 200 ÷ 300 = 66.7%; lift 200 ÷ 120 = 1.67.
Filter on lift above 1.5 and support above 2%: 47 raw associations fall to 15.
Lift shows co-occurrence, not cause; rank by lift together with margin and volume.
Excel: table, INDIRECT counts, pair supports, confidence, lift with the diagonal set to 1; bread and butter 1.98,
chocolate and milk 1.72, three-way 1.77.

### 2       Using Lift to Optimise Store Layout
*Topic 2 of 8 · Serves Learning Objectives 1, 3*
IN ONE LINE
Lift ranks which category pairs belong side by side; because aisles are fixed and the arrangements run into
billions, an Excel Solver model finds the shelf plan that maximises total lift.

### Why This Matters
Walking the busy edge of a hypermarket, the merchandising lead watches customers move from the artisanal
bakery to a distant refrigerated dairy case. Shoppers regularly buy fresh baguettes and speciality cheese, yet the
distance across aisles dampens impulse cross-buying. Laying out a hypermarket means balancing thousands of
product relationships in limited floor space.

## Lift and Store Layout
Consider two stores with identical products and prices. One quietly makes 40% more cross-category sales, and
the difference is not stock but physical arrangement. For decades managers placed departments by intuition and
rule of thumb, but spatial guesswork loses revenue by separating items that customers naturally buy together.
Modern retailers analyse point-of-sale logs instead: every scanned receipt records exactly which items occurred
together, and a transaction matrix aggregates thousands of baskets into counts. Those counts are the baseline
layer for judging relationships, but raw co-occurrence counts can deceive. High counts often reflect popularity:
two items that are each bought often will meet often by pure chance. To isolate genuine affinity we calculate the
expected co-occurrence under complete independence, which means multiplying each item's purchase probability
by the total volume.
LIFTASAL AY OUTSIGNAL
Lift: observed against expected                                                                           From lift to a store layout
Category pair                                               Lift

### lift = P(A and B) ÷ (P(A) × P(B))
Bread and butter                                            1.5
Bread and butter                    Working                                           Result               Cereal and milk                                             high lift (value not given)
Probabilities                       400 ÷ 1,000 and 300 ÷ 1,000                       0.40 and 0.30        Chips and soda                                              1.1
ranking pairs by lift gives a priority list, but aisles are fixed,
Expected together                   0.12 × 1,000                                      120
square footage is bounded and traffic must stay unblocked
Observed together                   from the receipts                                 180
layout combinations explode into billions: guesswork cannot weigh
Lift                                180 ÷ 120                                         1.5                                      them, so an analytical engine such as Excel Solver is used
below 1: separate                        1: flexible                       above 1: co-locate                                Three components of the layout model
objective: maximise total store lift; decisions: which category
below 1: negative association, items substitute or repel; 1: independent,                                  goes where; constraints: fixed aisles, bounded space, clear traffic
place by space efficiency; above 1: synergy, co-locate or share a traffic path                                            (the transcript names only the objective)
raw counts reflect popularity: two popular items meet by chance, so
result: high-lift pairs sit side by side; lower-lift categories go along
lift tests the pair against independence
the main traffic corridors
*Figure 2.1 The 400, 300, 1,000 and 180, the 0.40, 0.30, 0.12, 120 and 1.5, the zones and the 1.5 to 1.1 range are the video's and recompute.*

### The Lift Formula and Its Zones
Lift measures whether two products appear together more or less often than randomness predicts. The
numerator is the joint probability, the share of all transactions containing both items. The denominator is the
product of the individual probabilities, the co-occurrence rate expected if purchases were independent. Take 400
bread purchases and 300 butter purchases among 1,000 transactions. The independent probabilities are 0.40 and
0.30, so the expected co-occurrence is 0.12, or 120 transactions. Dividing the observed 180 transactions by 120
gives a lift of exactly 1.5. A standard scale splits lift into three zones. A lift of 1 means independence: the
purchases are unrelated. A lift below 1 is a negative association: the items substitute for each other or repel in
baskets. A lift above 1 is positive synergy, and 1.5 falls well inside it, confirming that bread and butter belong
together.

## Lift and Store Layout

### From Lift to Layout Rules
Three rules turn lift values into aisle arrangements. Positive-affinity items with lift above 1 should be co-located, or
placed along common traffic paths, to promote cross-selling. Neutral pairs with lift near 1 give flexibility, so they
can be placed purely by space efficiency. Negative-association pairs with lift below 1 should be separated, to
avoid wasting adjacent space on items that compete or cannibalise each other. In a real store dozens of
categories compete for a few highly visible spaces. Ranking category pairs by lift, from bread and butter at 1.5
down to chips and soda at 1.1, gives a clear priority list. But limited aisle space makes it impossible to put every
high-lift pair side by side: islands are fixed, department floor areas are bounded and traffic flows must stay clear.
Trying to balance competing high-lift adjacencies by hand across dozens of departments causes serious spatial
conflicts, and the number of possible layouts explodes into billions, so manual guesswork cannot weigh the trade-
offs. Retailers therefore use an analytical engine such as Excel Solver. The layout model sets an objective
function that maximises total store lift (the transcript names this first of three core components and breaks off,
and the notes add the decision variables and constraints from the demonstration). The solver tests thousands of
candidate layouts a second and returns the arrangement that maximises total lift within the physical limits: high-
lift pairs such as bread and butter, or cereal and milk, take adjacent shelf positions to drive cross-category
conversion, and lower-lift categories go along the main traffic corridors.

### Excel Demonstration: Solver Builds the Shelf Plan
Supplementary material for this video. The demonstration uses the lift data from the first demonstration to arrange
eight items on eight shelves. Copy the lift table into a new sheet and give each item a number from 1 to 8 so that
each number stands for one item. Imagine two rows, A and B, and four columns, 1 to 4: eight shelves, A1 to B4.
Start with the simple assumption that shelf A1 holds item 1, A2 holds item 2, and so on. The job is to arrange the
items so that the shelves next to each other add up to the largest possible lift.
> *THES TA RTINGL AY OUT , THESO LV ERL AY OUTANDTHEDIA LO GUE*
Excel demonstration: Solver sets the shelves                                                                              The Solver dialogue
Start: item k on shelf k                                               After Solver                Setting                                    Choice in the demo
Set objective                              the total lift cell (B12), Max
By changing cells                          the eight shelf cells
56787652 Constraint each item at most once (all different)
Unconstrained cells                        made non-negative
total lift of neighbours: 25.62                                  one row 4381, opposite it 7652
Method                                     Evolutionary
Item number (read from the demo's table order)

### three engines are offered: GRG nonlinear, Simplex LP and
1 bread, 2 butter, 3 milk, 4 chocolate                                                                                              Evolutionary; Evolutionary suits this arrangement problem
5 eggs, 6 cheese, 7 onion, 8 apple                                                                                              the computer takes a little time; click OK to keep the solution
so chocolate sits beside milk (lift 1.72) and bread faces butter (1.98);
the optimised total is not stated in the video                                                 Solver turns the lift table into a shelf plan: the same lift data
that ranked the pairs now arranges the store
the first sheet copies the lift table, numbers the items 1 to 8 and uses
INDEX to read each neighbour pair's lift (bread and eggs is 0.93)
if Solver is missing: File, More, Options, Add-ins, tick Solver Add-in
*Figure 2.2 The 25.62, the grid 4381 over 7652, the Solver settings and the three engines are the demonstration's; the item names against the*
numbers are read from the order of the demonstration's lift table.

## Lift and Store Layout
Step 1: the initial layout. Use the INDEX function to place items on shelves from the numbers. Step 2: the lift of
neighbours. For each shelf, add the lift between it and its neighbouring shelves, reading each pair's value from the
lift table with INDEX. For example, one formula adds the lift between the item on the first shelf and the item on the
shelf below it, which looks up row 1 and column 5 of the lift range (bread and eggs, 0.93), to the lift between the
first shelf's item and the item on the next shelf (row 1, column 2). The initial total lift of the neighbours comes to
25.62. Step 3: open Solver. It is on the Data tab. If it is not visible, go to File, More, Options and Add-ins, select the
Solver Add-in and click OK. Step 4: set it up. Set the objective to maximise the total lift cell (B12); choose Max,
since Min would minimise it and the value option aims for a target. The variable cells are the shelf cells running
from P3 to column S. The constraint is that each item must appear no more than once (the All Different option).
Tick the box that makes unconstrained variables non-negative. Step 5: choose the method. There are three: GRG
nonlinear, Simplex LP and Evolutionary. The explanation of each appears at the bottom of the dialogue, and for
this problem Evolutionary is best. Step 6: solve. The computer takes a little time; click OK to keep the solution.
The result puts items 4, 3, 8 and 1 in one row and, opposite them, 7, 6, 5 and 2. Reading the item numbers from
the order of the demonstration's lift table (1 bread, 2 butter, 3 milk, 4 chocolate, 5 eggs, 6 cheese, 7 onion, 8
apple), chocolate sits beside milk and bread faces butter, the two high-lift pairs. The total lift of the new layout is
not stated.
◈ KEY IDEA
Raw transaction counts can mislead merchandising decisions. Lift isolates genuine association by comparing
observed purchases with chance: above 1 justifies adjacent placement, near 1 allows flexibility and below 1 calls for
separation and solvers handle the strict space limits and combinatorial complexity.
⚠ COMMON PITFALL
Placing items by popularity, or trying to place every high-lift pair side by side by hand. Space is bounded and the
arrangements run into billions.
◎ EXAM POINTER
Compute lift for each pair, rank the pairs, then set the objective (total lift), the shelf cells and the one-item-once
constraint in Solver and choose the Evolutionary method.
◍ IN PRACTICE
Solver turned the lift table into a layout: chocolate beside milk, bread opposite butter.
QUICK RECAP · TOPIC 2
Lift = joint probability ÷ (product of the individual probabilities): 180 ÷ 120 = 1.5 for bread and butter.
Above 1: co-locate; near 1: place for space efficiency; below 1: separate.
Aisles are fixed and layouts run into billions: use Solver to maximise total lift.
Demonstration: 2 rows of 4 shelves, items 1 to 8, INDEX reads neighbour lifts, start 25.62, Evolutionary method.
Result: 4, 3, 8, 1 in one row and 7, 6, 5, 2 opposite.

## Rfm Analysis

### 3         RFM Analysis
*Topic 3 of 8 · Serves Learning Objective 1*
IN ONE LINE
RFM scores each customer from 1 to 5 on recency, frequency and monetary value, giving a three-digit code
that targets limited marketing spend, while exact RFM removes the artificial cliffs between score bands.

### Why This Matters
Beside the self-checkout base, the category operations director reviews loyalty reward transactions, and the
merchandising lead notices that a customer who bought commercial appliances eight months ago has exactly
the same loyalty ranking as a shopper who visits every week. Lumping different spending behaviours into broad
numerical buckets hides true customer loyalty and lifetime value. One buyer spent $5,000 on commercial kitchen
equipment eight months ago and never returned; the other visits twice a week and spends steadily on groceries.
The same tier-five ranking shows how a single score erases behavioural differences. Imagine a retail database of
10,000 active customers. The team has budget for a high-converting promotion, but money limits it to exactly 500
people this month. Contacting everyone equally is impossible, and choosing at random is inefficient: it wastes
money on disengaged shoppers and misses high-intent prospects ready to buy today. Sending one offer to all
10,000 makes response rates plummet and tires unengaged shoppers with message fatigue. Behavioural
segmentation replaces this blunt approach by grouping buyers by their transaction history, so that high-converting
groups can be isolated.
> *RECENCY , FREQUENCYANDMONE TA RY VA LUEASACODE*
Three behaviours, five scores, one code                                            Limits of scores and how exact RFM helps
Recency                                Frequency                          Monetary                                    The boundary cliff
days since the last order                  total number of orders                 total spend              two customers both score 5 for money: one spent $10,000,
the other $810, just inside the top group: treated as equals
customers are ranked on each metric separately and cut into five equal
groups of 20%: score 5 is the top group; the three scores form a code
exact RFM keeps the raw days, order counts and amounts and uses
Customer           History                                              Code                Budget       continuous scaling with three-dimensional distance methods such as

### K-means clustering to find natural groups without cut-off cliffs
A                  champion                                             555                 50%
C                  30 days, 8 orders, $2,500                            444                 30%        positions drift: a buyer who stops buying slides down on recency, and one
new purchase lifts recency and money at once
B                  120 days, 3 orders, $800                             222                 20%
monetary alone misleads: high spend 18 months ago is a high churn risk
A gets VIP rewards and premium upsells; C nurture campaigns; B low-cost
automated re-engagement offers: 50% + 30% + 20% = 100% of the spend
example: 10,000 customers, budget for 500 contacts: score and target
555 is a champion: recent, frequent and high spending; 111 is the
lowest, fully dormant, low-value account
(Customer B's $800 scores 2 while $810 is called top-group: see the QA note)
a $5,000 appliance buyer from eight months ago and a weekly shopper
can share one broad loyalty tier: only the three scores separate them
*Figure 3.1 The 10,000 and 500, the codes 555, 444 and 222, the 120 days, 3 orders and $800, the 30 days, 8 orders and $2,500, the 50%, 30%*
and 20% and the $10,000 and $810 are the video's.

## Rfm Analysis

### The Three Axes
Three independent measures are built directly from the transaction logs. Recency counts the days since a
customer's last order. A customer who bought two days ago has strong psychological momentum and responds
well to new offers. Frequency counts total orders over time and shows long-term habit, which separates genuine
loyalty from an accidental one-off purchase. Monetary value is the total spend, which identifies the accounts that
bring a disproportionate share of revenue. Taken alone it can mislead: a customer with high spend whose last
purchase was 18 months ago is a high churn risk, so true insight needs all three dimensions at once. Together
they form a space in which every buyer has a precise position. Because the logs update continuously, positions
move: a buyer with high recency today drifts down as time passes without a repeat purchase, and one new
transaction lifts both recency and monetary value at once. RFM analysis captures these paths and turns static
snapshots into proactive, automated marketing triggers.

### Quintile Scoring and the Three-Digit Code
To turn continuous measures into clear decision rules, a quintile scoring engine ranks all customers on each
metric separately and divides them into five equal groups of 20% of the population. Scores of 1 to 5 are assigned,
with 5 for the top quintile. This percentile approach puts different units, days, order counts and money, onto one
standard scale. Combining the three scores gives every customer a three-digit RFM code. A score of 555 is a
champion: recent, frequent and high spending. A code of 111 marks a fully dormant, low-value account. The code
condenses a complicated transaction history into a standard behavioural fingerprint.

### Worked Example: Three Customers and the Budget
Take three customers. Customer A is a champion with a code of 555 and receives 50% of the promotional spend,
with VIP loyalty rewards and premium upsells. Customer C bought 30 days ago, has ordered eight times and has
spent $2,500, which scores 4, 4, 4: a loyal customer who gets 30% for nurture campaigns. Customer B bought 120
days ago, has made three orders and has spent $800, which scores 2, 2, 2, and receives the remaining 20%,
reserved for automated, low-cost re-engagement incentives. These codes direct the targeting and the marketing
budget.

### The Limits of Binned Scores, and Exact RFM
For all its ease of use, traditional RFM draws artificial boundaries that lose detail. Take two customers who both
score 5 for monetary value. The first spent $10,000 and the second $810, just inside the top-quintile boundary.
Traditional scoring treats the two accounts as identical, which hides a huge difference in value and leads to
poorer marketing spend. To overcome the limits of binning, advanced analytics uses exact RFM: instead of
squeezing the metrics into integers from 1 to 5, it keeps the continuous raw variables, exact days, order counts
and money amounts. With continuous scaling and distance methods in three dimensions, such as K-means
clustering, businesses find natural customer groupings precisely, remove the boundary cliffs and raise the return
on marketing investment.
◈ KEY IDEA
Blanket outreach wastes finite capital on disengaged accounts. Behaviour reveals high-value patterns, ranked
percentiles divide buyers into five equal tiers, the three scores form a profile that guides spending and continuous
clustering removes artificial cut-offs between similar accounts.
⚠ COMMON PITFALL
Scoring on one measure, or treating customers in the same band as equals. High spend 18 months ago is a churn
risk, and $10,000 and $810 can both score 5.

## Rfm Analysis
◎ EXAM POINTER
Rank each metric, split into quintiles scored 1 to 5, combine the three scores into a code and allocate the budget by
code; move to exact RFM when band edges matter.
◍ IN PRACTICE
With budget for 500 of 10,000 customers, the code decides who is contacted and how much is spent on them.
QUICK RECAP · TOPIC 3
Recency (days since last order), frequency (orders) and monetary value (spend) together describe a buyer.
Quintiles give scores 1 to 5; the three scores form a code: 555 is a champion, 111 is dormant.
Example: A 555 gets 50%, C (444) 30% and B (222) 20% of the spend.
Binning hides differences: $10,000 and $810 both score 5.
Exact RFM keeps raw values and uses K-means style clustering to find natural groups.

### 4        Optimising Direct Mail Campaigns
*Topic 4 of 8 · Serves Learning Objective 3*
IN ONE LINE
Direct mail pays only when the right customers are mailed: segment by RFM, then judge each campaign by
response rate, conversion rate and above all return on investment.

### Why This Matters
In the staging area behind the registers the merchandising lead inspects heavy pallets of glossy promotional
catalogues. Cashiers scan the barcode vouchers, but the register data show that under 2% of the mailers sent
actually convert. Printing and postage quickly wipe out campaign profit when mail reaches uninterested
households, so untargeted mass mailings burn marketing capital without profitable conversions. Retailers send
millions of physical offers each year. Imagine mailing 100,000 customers at $0.50 a piece: a $50,000 campaign.
When only 2% respond, a great deal is wasted on recipients who simply bin the mailer. Now compare a targeted
strategy. A competitor mails only 20,000 carefully chosen customers, spending $10,000 at the same unit cost and
gets an 8% response rate. Smart selection gives higher efficiency at a fraction of the outlay. This contrast sets the
optimisation challenge: unfiltered volume raises print and postage costs faster than revenue. Campaign
optimisation uses data analytics to choose profitable customer subsets inside a fixed budget, and the aim moves
from maximising reach to maximising net return on the marketing spend.

## Direct Mail Campaigns
> *BLANKETAGAINST TA RGETED , ANDTHETHREECAM PA IGNMETRICS*
Blanket mailing against a targeted mailing                                                                Three linked metrics
Blanket                           Targeted         Metric                        Formula                                Example
Customers mailed                            100,000                           20,000           Response rate                 responses ÷ mailers × 100              200 ÷ 10,000 = 2%
Cost at $0.50 each                          $50,000                           $10,000          Conversion rate               purchases ÷ responses × 100            50 ÷ 200 = 25%
Response rate                               2%                                8%               ROI                           net profit ÷ cost × 100                −$500 ÷ $3,000 = −16.7%
Responses                                   2,000                             1,600                       net profit = revenue − campaign cost: $2,500 − $3,000 = −$500, so ROI is
negative (the −16.7% is derived; the video says only negative)
Cost per response                           $25                               $6.25
the targeted list has the higher rate, but fewer responses in total

### Campaign                         Mailed                           Result
(1,600 against 2,000) at one fifth of the cost; cost per response is derived
A                                100,000, 5% response             negative ROI
unfiltered volume raises print and postage cost faster than revenue:
the aim moves from raw reach to net return on spend                 B                                30,000 high RFM                  800% ROI
targeted quality beats raw volume: ROI is the decision metric
Top tier to bottom tier
(no costs or revenues are given for campaign B)
top: seasonal catalogues                                               the pipeline: collect logs, segment, isolate high-value groups, cost
against revenue, select recipients, evaluate performance
middle: targeted discount offers
bottom: win-back mailers, or excluded
*Figure 4.1 The 100,000, $0.50, $50,000 and 2%, the 20,000, $10,000 and 8%, the 200, 10,000, 50, $3,000 and $2,500 and campaigns A and B are*
the video's; the response counts, costs per response and −16.7% are derived.

### The Six-Stage Pipeline and RFM Tiers
A six-stage pipeline guides the work. Collect historical transaction logs, segment the buying behaviour and isolate
the high-value groups; then estimate campaign costs against expected revenue, select the best recipients and
evaluate performance. Customers do not behave alike: some shop weekly and spend heavily, others buy once and
never return. Customer segmentation divides the database into cohorts with shared behaviour, and plotting
purchase recency against total spending shows natural clusters. RFM analysis quantifies this on three measures:
recency (time since the last purchase), frequency (how often a customer buys over a fixed period) and monetary
value (total spending). Each customer gets a score from 1 to 5 on each, with 5 as the best. High scores, such as 5,
5, 5, mark highly engaged customers most likely to respond; low scores mark dormant or low-value accounts
where a mailing would waste budget. The scores arrange the customer base as a tiered pyramid: top-tier
accounts receive high-value seasonal catalogues, middle tiers get targeted discount incentives and bottom tiers
receive automated win-back mailers or are left out entirely. Segmenting allows messages tailored to each tier's
own profitability and response profile.

### Response Rate, Conversion Rate and Return on Investment
Judging a campaign needs three linked measures along the customer journey. The response rate is the
percentage of mailed customers who respond: responses ÷ mailers sent × 100. If 10,000 mailers produce 200
responses, the response rate is exactly 2%. The conversion rate shows how well responses become purchases:
purchases ÷ responses × 100. If 50 of those 200 respondents buy, the conversion rate is 25%, a measure that
separates the quality of the offer from the reach of the list. Return on investment (ROI) measures final
profitability: net profit ÷ campaign cost × 100, where net profit is total revenue minus campaign cost. If a
campaign costs $3,000 and brings $2,500 of revenue, net profit is −$500 and the ROI is negative (−16.7%,
derived). Comparing two campaigns shows why ROI is the final decision metric. Campaign A reaches 100,000
customers with a 5% response rate but has a negative ROI because of low conversion and high cost. Campaign B
mails 30,000 high-RFM customers and earns an 800% ROI. Targeted quality consistently beats raw mailing
volume.

## Direct Mail Campaigns
◈ KEY IDEA
Mass campaigns waste budget on unengaged recipients. Choosing responsive segments gives higher returns, RFM
quintile scores rank past behaviour and ROI sets net profit against total spend so that funding goes to responsive
segments.
⚠ COMMON PITFALL
Maximising reach or response rate. Campaign A had a 5% response rate and still lost money.
◎ EXAM POINTER
Compute response rate, then conversion rate, then net profit and ROI; mail the tiers whose expected revenue
exceeds cost.
◍ IN PRACTICE
Mailing 20,000 chosen customers at $10,000 beat mailing 100,000 at $50,000 on cost per response.
QUICK RECAP · TOPIC 4
Blanket mailing: 100,000 × $0.50 = $50,000 at a 2% response; targeted: 20,000 for $10,000 at 8%.
Response rate = responses ÷ mailers × 100; conversion rate = purchases ÷ responses × 100.
ROI = net profit ÷ cost × 100; $2,500 against $3,000 gives a loss of $500.
Top tiers get catalogues, middle tiers discounts, bottom tiers win-back mail or nothing.
Targeted quality beats volume: campaign B (30,000 high-RFM customers) earned 800%.

### Part B: Lesson 2 · Measuring Sales Effort
Identifying the Sales to Marketing Effort Relationship
*Topic 5 of 8 · Serves learning objective 2*
IN ONE LINE
Effort drives response, which drives sales and profit, but the link is a curve with diminishing returns; so
capacity should go where the next unit of effort earns most, not into equal shares.

### Why This Matters
At a flagship store the category operations director visits the organic snack section. The merchandising lead has
spent double the promotional budget on two competing snack lines, yet the checkout scanners show very
different results: one brand doubled its sales under heavy promotion, while the other stayed flat despite identical
display spend. The budget data show equal spending on both brands, but the sales yield tells a very different
story. An extra promotional push produces very uneven revenue across products. Imagine managing a retail
operations team with a total capacity of 1,000 customer interactions this quarter. If you split them equally, 500 on
product A and 500 on product B, are you maximising sales? Most managers guess that a balanced allocation is
fair, but allocation under a constraint is not about equal splits. It depends entirely on how strongly each product
responds to additional units of marketing effort.

## Effort and Response
> *THE CH AIN, THE UNITS OF EFFORT AND THE RESPONSE CURVE*
The effort-response chain                                                        Sales against effort: diminishing returns
Effort                               Response                                  Outcome                                                                                                890
the input you control                    how the market reacts                   sales and profit
796*
Channel                                            Unit of effort
Direct sales                                       sales calls
Digital advertising                                spend in dollars
Retailing                                          metres of shelf space

### Direct marketing                                   customer contacts
> *10                20                30                40                50*
effort units

### Why equal splits fail
1,000 interactions: A yields 50 more units per call, B only 10;                 Step                                 Gain                                Per unit
moving 100 calls from B to A gains 5,000 and loses 1,000:
0 to 10                              500                                 50
a net gain of 4,000 units
10 to 20                             180                                 18
the answer depends on how strongly each product responds to the next                    20 to 30                             116                                 11.6
unit of effort, not on equal shares
* derived (680 + 116); the last steps add 94 in all, ending near 4 per unit
beyond 30 units each unit returns under 10 sales: shift effort elsewhere
*Figure 5.1 The 50 and 10 units per call, the 5,000 and 1,000, the effort range 10 to 50, the 500 and 890 and the gains of 500, 180 and 116 are*
the video's; the 796 and the 94 are derived.

### The Effort-Response Chain
Every business intervention follows a causal chain: a controllable input, effort, triggers a market response, which
produces a strategic outcome in sales and profit. Effort is the resource we control, customer response is how the
market reacts and sales and profit are the downstream financial results. Managing performance means
quantifying the transfer rate between effort and response. First, effort must be measured in a standard way,
although its unit changes by channel: in direct sales we count sales calls, in digital advertising the dollars spent, in
retailing the metres of shelf space and in direct marketing the customer contacts. Standard, quantifiable units
allow marginal efficiency to be computed whatever the business context. Likewise the response must be
quantified by outcome measures such as sales volume, revenue or net profit.

### Worked Example: Moving Calls
In the opening scenario, product A yields 50 additional sales units per call while product B yields only 10. If 100
calls are moved from B to A, product A gains 5,000 units and product B loses only 1,000, a net gain of 4,000 sales
units. Comparing the response ratios decides the best distribution of resources.

## Effort and Response

### The Response Curve and Marginal Response
To analyse any effort-response relationship, map the data onto a coordinate system with marketing effort on the
horizontal axis as the independent variable and the sales response on the vertical axis as the dependent variable.
Take a data set in which effort rises from 10 to 50 units and sales response from 500 to 890. Plotting the points
and joining them gives a continuous curve, not a straight diagonal: it climbs steeply at low effort and gradually
flattens as effort rises. This curvature shows that the relationship is non-linear. The system has diminishing
returns: equal steps of input give smaller and smaller steps of output. The curvature can be analysed by working
out the marginal response for each ten-unit step. The first ten units of effort give 500 sales, or 50 per unit. Raising
effort from 10 to 20 adds 180, so the marginal rate falls to 18 per unit. The next step adds 116 (11.6 per unit), and
the final step gives only about 4 sales per unit (the transcript says "just for sales per unit"). Total sales at 30 units
are therefore about 796, and the last two steps together add 94 to reach 890; these figures are derived from the
stated steps. Marginal analysis shows how efficiency drops at higher effort. Effort beyond 30 units earns rapidly
diminishing returns, with marginal productivity below ten sales per unit of effort. If another product offers a higher
marginal return, resources should shift there at once. Managers should neither spread resources equally nor rely
on total sales volume: by tracking marginal effort-response curves, data-driven leaders allocate resources across
competing opportunities to maximise total return.
◈ KEY IDEA
Splitting resources equally is rarely effective, because products react differently to the same marketing input.
Response curves flatten as effort rises, each extra unit of input adds less and capacity should go to channels with
higher marginal yield.
⚠ COMMON PITFALL
Equal splits, or judging by total sales volume. A product with a high total may already be on the flat part of its curve.
◎ EXAM POINTER
Name the unit of effort, plot sales against effort, compute the gain per unit for each step and move effort to the
product with the larger marginal response.
◍ IN PRACTICE
Moving 100 calls from the 10-unit product to the 50-unit product netted 4,000 more units with no extra capacity.
QUICK RECAP · TOPIC 5
Effort (input) leads to response, which leads to sales and profit; units of effort depend on the channel.
A yields 50 units per call and B yields 10: moving 100 calls from B to A nets +4,000 units.
Sales rise from 500 (10 units) to 890 (50 units) along a curve that flattens: diminishing returns.
Marginal response: 50, then 18, then 11.6 per unit, then falling to about 4.
Beyond about 30 units each unit returns under 10 sales: shift effort to a product with a higher marginal return.

## Response Models

### 6            Modelling Marketing Response to Sales Force Effort
*Topic 6 of 8 · Serves Learning Objective 2*
IN ONE LINE
A power curve describes simple diminishing returns with two parameters, ADBUDG adds a slow start and a
ceiling with four and either lets you forecast sales and find the effort where marginal revenue equals marginal
cost.

### Why This Matters
In the central promenade of the store the merchandising lead oversees brand ambassadors giving live product
demonstrations of premium kitchenware. Even though the hours spent engaging shoppers have doubled, the
category operations director sees on her tablet that sales do not climb steadily in a straight line. Early effort
produces barely any response, then sales spike quickly and finally reach market saturation. The first ten hours of
demonstrations produced almost no rise in purchases, but after passing a critical exposure threshold sales
surged before levelling off as customer traffic peaked. Imagine doubling your sales team overnight and expecting
revenue to double. In reality, doubling effort rarely doubles response. When effort doubles from 10 to 20 units,
sales go from 500 to 680, not 1,000. A gap opens between linear expectation and commercial reality, and
response modelling gives the mathematical framework to close it. If response were linear, each extra call or dollar
would bring the same return and the slope would be constant. In real markets each call at low effort may convert
easily, while at high effort incremental gains shrink. Non-linear models capture this changing slope.
> *THE POWER CURVE WITH ITS FORECAST, AND THE ADBUDG CURVE*
The power curve: y = a x^b                                                                          ADBUDG: when response starts slowly
984 by the curve
y = A + (B − A) × x^C ÷ (D + x^C)
916 (video)
Parameter               Role
A                       base response with no effort
B                       saturation ceiling
C                       steepness
D                       where acceleration turns to diminishing returns
> *10              20             30              40               50                60*
awareness threshold: flat                growth: rapid                   saturation: capped
Effort            10              20             30              40               50                60
Curve             514             661            765             850              921               984                           power curve: two parameters, fast to fit, simple diminishing returns;
ADBUDG: four parameters and a solver, but it captures S-shapes and ceilings
a = 222.53 and b = 0.3632; b between 0 and 1 forces diminishing returns;
the curve values are derived from those two parameters                                                the profit-maximising effort is where marginal revenue equals marginal cost
(overlay a linear cost curve); beyond it, effort costs more than it earns
at 60 calls the stated parameters give about 984, not the 916 (and 2.9%
gain over 50) in the video: see the QA note
*Figure 6.1 The a of 222.53, the b of 0.3632, the 500, 680 and 890, the 916 and the ADBUDG formula and zones are the video's; the curve values*
and the 984 are derived from the stated parameters.

## Response Models

### Why Returns Diminish, and the Modelling Pipeline
Consider a sales team making calls. The first ten calls go to hot prospects and produce 180 new sales; the next
ten go to warm leads and give 110; by the fourth block of ten calls only 40 sales are gained (these blocks differ
slightly from the 180 and 116 in the previous topic). Market saturation, prospect fatigue and a limited supply of
high-intent leads make marginal returns decay, which is the basic law of resource allocation. To manage this, data
scientists follow a modelling pipeline (the video calls it eight steps and lists seven): collect historical effort and
response data; plot scatter diagrams; identify the shape of the underlying curve; select a mathematical function;
estimate its parameters; evaluate the quality of fit; and forecast future outcomes. The pipeline turns historical
logs into a quantitative decision framework, so that budgets can be allocated with predictive confidence and not
by intuition.

### The Power Curve
The simplest function for diminishing returns is the power curve, y = a × x^b. Here x is marketing effort and y is
expected sales. Parameter a sets the vertical scale of the response and parameter b controls the curvature. When
b lies strictly between 0 and 1 the model forces diminishing returns: the curve flattens naturally as effort rises. Fit
it to real history: five observed effort levels from 10 to 50 units are plotted against their sales. Non-linear
regression, or the trendline tool in standard software, estimates a and b, here a = 222.53 and b = 0.3632. The fitted
model can then forecast a new effort level of 60 calls. The video states about 916 sales, which is only a 2.9% gain
on 50 calls although effort rises by 20%, and says this shows how sharply returns diminish. (Substituting 60 into
the stated equation gives about 984, so the stated parameters and the stated forecast do not agree; the QA note
gives the working.) The power curve has one key limit: it assumes response grows from the very first unit of
effort. In many markets, low effort gives almost no response until a minimum level of awareness is passed, and
the power curve cannot show this early turning point.

### The ADBUDG Curve and Choosing a Model
For more complex market behaviour the video turns to the ADBUDG curve (the transcript spells it "AWG" and
"ladybug"): y = A + (B − A) × x^C ÷ (D + x^C). Parameter A is the base response with no effort, B is the maximum
saturation ceiling, C controls the steepness of the response and D sets the position of the inflection point where
acceleration turns into diminishing returns. ADBUDG describes three zones. At low effort the curve stays flat in an
awareness threshold zone. At medium effort the response enters a growth zone and accelerates fast as market
exposure builds. At high effort it enters a saturation zone where market capacity caps further gains. Depending on
the parameters, the curve can move smoothly between an S shape and a pure diminishing-returns pattern.
Choosing between models is a trade-off between simplicity and flexibility. The power curve has just two
parameters and is fast to fit for straightforward diminishing returns. ADBUDG needs four parameters and a
computational solver but models S-curves and upper limits accurately. The right choice prevents serious
forecasting errors and matches allocations to real commercial potential. Finally, modelling is not about
maximising sales volume at any cost but about maximising net economic profit. Laying a linear cost curve over
the estimated response model shows the profit-maximising effort, where marginal revenue equals marginal cost;
beyond it, extra budget brings in less revenue than the effort costs.
◈ KEY IDEA
Effort rarely produces equal sales gains. Diminishing returns open a gap between intuition and real results,
mathematical curves capture the changing response rate and peak profit occurs where marginal revenue balances
marginal cost.

## Response Models
⚠ COMMON PITFALL
Expecting double the effort to double the sales, or forecasting from a curve whose parameters do not reproduce the
data. Check the forecast against the fitted values.
◎ EXAM POINTER
Collect and plot the data, choose power (simple diminishing returns) or ADBUDG (slow start or ceiling), estimate the
parameters, check the fit, forecast, then overlay cost to find the profit-maximising effort.
◍ IN PRACTICE
The power curve shows why a 20% rise in effort from 50 to 60 calls buys far less than a 20% rise in sales.
QUICK RECAP · TOPIC 6
Doubling effort from 10 to 20 units takes sales from 500 to 680, not 1,000.
Power curve y = a × x^b with b between 0 and 1: a = 222.53, b = 0.3632 from five data points.
ADBUDG y = A + (B − A) × x^C ÷ (D + x^C): base, ceiling, steepness and inflection; three zones.
Power curve: two parameters, simple; ADBUDG: four parameters, handles S-shapes and ceilings.
Profit peaks where marginal revenue equals marginal cost.

### 7       Optimising the Allocation of Sales Effort
*Topic 7 of 8 · Serves Learning Objectives 2, 3*
IN ONE LINE
A profit model links effort to volume, margin and cost; total profit peaks when the marginal profit of the last
call is equal across products, and Solver finds the allocation that gets there.

### Why This Matters
In the store's floor operations hub the category operations director reviews specialist staffing hours across four
major retail categories. Merchandising demand has split the sales specialists equally between departments, yet
customer response and unit margins differ widely. Giving costly specialist hours to low-margin or saturated
products drains payroll, while responsive, profitable departments go short. Each representative costs the store
money, so allocation should follow marginal return and not equal shares. Imagine a sales force with a total
capacity of 1,000 customer calls this month and four products. The usual organisational default is equal
treatment: 250 calls to each. But does equal allocation give the maximum profit? Products behave very differently.
Product A converts leads easily, with a high response rate but a medium margin. Product B has a low conversion
rate but a high margin per sale. Product C combines medium response with a high margin, and product D
converts rapidly but has a low margin. With 250 calls through each product's own conversion funnel, outcomes
diverge sharply. Product A produces 25 sales worth $1,250 and product B produces six sales worth $1,200. All
four products together give a baseline profit of $4,600, but is $4,600 the maximum? The central question is not
how many calls to make in total but how the limited effort should be spread across products to maximise total
profit: where will the very next call earn the most?

## Allocating Sales Effort
> *THE PROFIT MODEL, AND EQUAL AGAINST OPTIMISED CALLS*
Three layers of the profit model                                                              Calls per product: equal against optimised
1 Response                             2 Gross profit                        3 Cost of effort        Product A                                                      250
effort gives units sold                 units × margin per unit                 calls × cost per call                                                  150
Product B                                                      250
net profit = Σ quantity × unit margin − total calls × cost per call:                                                                                          300
maximise this, not raw sales volume
Product C                                                      250
Equal split, 250 calls each                                                Sales              Profit

### Product D                                                      250
Product A: high response, medium margin                                    25                 $1,250                                                                 200
Product B: low response, high margin                                       6                  $1,200

### Solver, GRG nonlinear                                            Profit
All four products                                                                             $4,600
equal split (video, later)                                       $4,975
C (medium response, high margin) and D (rapid, low margin) must
optimised: 150, 300, 350, 200                                    $6,800
together earn $2,150 (derived); the optimisation tests this split
gain of $1,825 (37%) with no extra spend; the video also gives $4,600
marginal profit: 1,000 to 1,100 calls adding $3,000 is $30 a call;
for the equal split (a gain of $2,200): see the QA note
value is added only while marginal profit exceeds marginal cost
setup: objective (maximise net profit), decision variables (calls per
total profit peaks when the last call earns the same in every product
product), constraints (calls not negative, total 1,000), nonlinear method
review quarterly: update response functions and re-run Solver
*Figure 7.1 The 250 calls, the 25 sales and $1,250, the six sales and $1,200, the $4,600, the $30, the 150, 300, 350 and 200 calls and the $4,975*
and $6,800 are the video's; the $2,150 and the gains are derived.

### The Three-Layer Profit Model
A rigorous profit model has three layers. In layer one, the sales response model, a response function predicts how
many units sell at each level of sales effort; effort is the input and sales volume the output, and different products
have different response curves because of market demand and sales complexity. Layer two converts volume into
gross profit by multiplying units sold by the profit contribution per unit: if an effort level gives 10,000 units and
each contributes $5, gross profit is $50,000. Layer three counts the true cost of the calls, including salaries, travel,
customer time and administration, simplified here as a cost per call. In the video's example, 1,000 calls at $200 a
call cost $200,000. Together the layers give the net profit equation: net profit equals the sum of quantity sold
times unit margin, minus total calls times cost per call. The aim is to maximise this net figure, not raw sales
volume.

### Marginal Profit and Equalising It
To reallocate effort sensibly we analyse marginal profit, the extra profit from one more unit of effort. If raising the
calls on a product from 1,000 to 1,100 adds $3,000 of net profit, the marginal profit of those 100 calls is $30 a
call. Sales effort has diminishing returns: as more calls go into one product, the easiest high-probability prospects
are used up and later calls reach harder-to-convince customers, so total sales keep growing but each call adds
less and the marginal profit curve slopes downward. Marginal profit must be weighed against marginal cost. If
each call costs a constant $200, marginal cost is a flat horizontal line, and extra effort adds value only while
marginal profit exceeds marginal cost. For a single product the best effort level is where marginal profit falls to
equal marginal cost. When a limited number of calls is shared among several products, total profit is greatest
when the marginal profit of the last call is the same for every active product. If product A has a higher marginal
profit than product B, moving calls from B to A raises total profit, so keep moving until the marginal profits are
equal. (The video's $30 example sits below its $200 cost per call; the notes quote both and flag the gap.)

## Allocating Sales Effort

### Solver and the Result
To put optimal allocation into practice, the profit model is set up as a formal optimisation with four components
(the transcript names three and does not state the fourth): the objective cell, which maximises total net profit; the
decision variables, the calls given to each product; and the constraints, which keep calls non-negative and respect
the total capacity of 1,000 calls. Because response curves have diminishing returns, the profit model is non-linear,
so in Excel Solver we enter the objective, the changing cells and the constraints and select the GRG nonlinear
method. This generalised reduced gradient algorithm reads the slopes of the surface to find the best call
distribution. Solver gives the profit-maximising allocation: product A gets 150 calls, product B gets 300, product C
gets 350 and product D gets 200. Compared with the naive equal split, the profit rises from $4,975 to $6,800
without spending an extra dollar (the video gave $4,600 for the equal split earlier). Optimisation is not a one-time
calculation. Market conditions, competitor actions and unit margins change, so organisations keep a continuous
cycle: track sales data, update the response functions, run Solver to adjust allocations each quarter and check the
results in the field. This turns a static analysis into a lasting competitive advantage.
◈ KEY IDEA
Equal effort across products overlooks different conversion rates and margins. Allocation by mathematics aims
limited capacity at maximum profit, diminishing returns reduce incremental gains, profit peaks where marginal profit
matches across products and software finds the allocation under the capacity limit.
⚠ COMMON PITFALL
Splitting calls equally, or maximising sales volume. Products differ in conversion and margin, and calls cost money.
◎ EXAM POINTER
Write net profit, find each product's marginal profit, move calls from low to high until they are equal or set the
objective, calls and constraints in Solver (GRG nonlinear) and review each quarter.
◍ IN PRACTICE
Moving to 150, 300, 350 and 200 calls lifted profit from $4,975 to $6,800 with the same 1,000 calls.
QUICK RECAP · TOPIC 7
Equal split of 1,000 calls (250 each): A gives 25 sales for $1,250, B gives 6 for $1,200; four products $4,600.
Net profit = Σ quantity × unit margin − total calls × cost per call.
Marginal profit falls with effort; profit peaks where it equals marginal cost and is equal across products.
Solver (GRG nonlinear): A 150, B 300, C 350, D 200 calls; profit $4,975 to $6,800.
Review each quarter: update the response functions and re-run Solver.

## Shelf Space

### 8       Allocating Supermarket Shelf Space
*Topic 8 of 8 · Serves Learning Objectives 2, 3*
IN ONE LINE
Shelf space follows an S-shaped response with diminishing returns, so each foot should go where its marginal
gain is highest, stopping where marginal response equals marginal cost and moving space until returns
balance.

### Why This Matters
In the breakfast aisle the merchandising lead moves modular shelf dividers and widens the artisanal granola
section by four feet, while stockers load fresh boxes onto the new space. The first expansion lifted revenue, but
widening the display further brings almost no extra sales. Every inch of shelf carries an opportunity cost: space
given to one category is taken from another. The granola section now has ten feet and sells strongly, yet the extra
four feet beyond the first six added only a small increase in volume. Imagine a store with a fixed amount of shelf
space, where three product categories compete for it. A naive manager might split the 15 feet of display space
equally, five feet to each of products A, B and C. But does equal space guarantee equal economic value? With
equal five-foot allocations product A yields $3,400 in profit, product B $3,500 and product C $2,500, a total of
$9,400. Equal space clearly gives unequal profit. Also, every foot given to product C cannot go to product A: this
trade-off is the opportunity cost, the return lost from the best alternative use of the shelf space.
> *PROFITAGAINSTS PA CE , THEGOMPERTZCURVEANDTHESTOPPINGRULE*
Profit rises with shelf space, at a falling rate                                                         The Gompertz curve and the stopping rule
+500                                                     y = a × exp(−c × exp(−b × x))
+900                            $9,400
$8,900*
x is space; y is profit; a is the saturation limit, b the growth rate,
+1,500
$8,000*                                                                                 c the position of the curve
$6,500
+2,500
early: low visibility                     growth: steep                  mature: saturated
$4,000                                                                                Stage                       Gain per foot                  Cost per foot            Verdict
2 ft                   4 ft               6 ft                8 ft              10 ft        Growth                      $800                           $400                     expand
* derived from the stated gains; the response is not linear:                      Mature                      $200                           $400                     do not expand
doubling space does not double profit
stop expanding exactly where marginal response equals marginal cost
the video also puts product A at 5 ft at $3,400, below its $6,500 at 4 ft:
the two readings cannot both hold (see the QA note)
first find which stage each product occupies on its own curve
opportunity cost: every foot given to C is a foot A cannot have
*Figure 8.1 The $4,000, $6,500 and $9,400, the gains of $2,500, $1,500, $900 and $500, the $400 cost and the $800 and $200 gains are the*
video's; the $8,000 and $8,900 are derived.

## Shelf Space

### Why Equal and Proportional Allocation Fail
One fix is to allocate space in proportion to current profit. Look at how a product responds as space grows: two
feet yield $4,000, four feet $6,500 and ten feet $9,400. Profit rises, but not in a straight line, and doubling the
space does not double the profit. Proportional allocation fails because it assumes static returns, instead of
measuring what each extra foot adds. (The video also gives product A $3,400 at five feet, which is below its
$6,500 at four feet; the two statements cannot both describe the same product, and the QA note records this.) If
equal and proportional methods are flawed, shifting space dynamically can raise performance: an allocation of six
feet to product A, six to product B and three to product C raises total profit to $9,650, a net gain of $250.

### The Gompertz Curve and Its Three Stages
To model the response, first plot space against profit and look at the incremental gains. Going from 2 to 4 feet
adds $2,500 of profit, from 4 to 6 feet $1,500, from 6 to 8 feet $900 and from 8 to 10 feet only $500. As a product
takes more space each extra foot adds less: diminishing returns. To capture this, fit an S-shaped Gompertz curve
to the data: response y = a × exp(−c × exp(−b × x)), where x is the space allocated and y the resulting profit.
Parameter a is the maximum saturation limit, b controls the growth rate and c sets the position of the curve. This
non-linear function predicts profit at any space level. The curve divides the customer response into three stages.
In the early stage, small allocations give little visibility and low profit. In the middle growth stage, space passes a
critical threshold where awareness accelerates and profit climbs steeply. In the mature stage the shelf is
saturated, the slope flattens and marginal returns collapse. Rational allocation means identifying which stage
each product is in.

### Costs and the Stopping Rule
Now add operating costs. Suppose each extra foot costs $400 to maintain in the growth stage. A marginal gain of
$800 easily exceeds the $400 cost, which justifies expansion. In the mature stage, where a foot adds only $200 of
profit, expansion destroys value. Optimal allocation therefore stops expanding space exactly where marginal
response equals marginal cost, a rigorous rule for investing a resource.
> *THREEW AY STOSHARE15FEET , ANDTHEBEVERAGECASE*
Three ways to share 15 feet                                                                    The beverage case: marginal reallocation

### Next foot to                                            Marginal profit
Equal: 5, 5, 5 feet                                                                   $9,400
Energy drink                                            $500
Proportional to profit                                                                           $9,500            Juice                                                   $450
Water                                                   $200
Marginal response: 6, 6, 3                                                                                $9,650
optimised plan adds $250 (2.7%) without extra store space                              1 take a foot from water (lowest, $200) and give it to energy drink
(the bars start at $9,000 to show the gap)
2 recalculate; move a foot from water to juice
Equal 5 feet ABC
3 stop when marginal returns are equal: 6, 6 and 3 feet
Profit                                $3,400                       $3,500                   $2,500
equal space brings unequal profit: $3,400 + $3,500 + $2,500 = $9,400                                       the video says the space is 1,000 square feet in one place and 15 feet
proportional allocation assumes static returns, not each extra foot's gain                                      of display in another; the 15-foot reading is used throughout
the method extends to e-commerce recommendation slots, sales call                                      categories peak when marginal returns balance: move resources from
time across accounts and advertising spend across channels                                                              low to high marginal return items
*Figure 8.2 The $9,400, $9,500 and $9,650, the marginal profits $500, $450 and $200 and the 6, 6 and 3 feet are the video's; the 2.7% is derived.*

## Shelf Space

### Worked Example: a Beverage Category
Apply marginal analysis to a three-product beverage category with 15 feet of space. The starting point is equal
five-foot allocations, which give $9,400 of total profit. One more foot for energy drink adds $500 of marginal profit,
one more foot for juice adds $450 and one more foot for water adds only $200. Energy drink has the highest
marginal response, so it deserves more space. The algorithm reallocates step by step. First, take one foot from
water, which has the lowest marginal return of $200, and give it to energy drink, which returns $500; total profit
rises at once. Recalculate the marginal returns and take a second step, moving one foot from water to juice. Stop
when marginal returns are equal across all products. The final allocation of six, six and three feet yields $9,650.
Comparing the three strategies shows the advantage. Equal allocation yields $9,400, allocation proportional to
sales reaches $9,500 and marginal response optimisation reaches $9,650 by moving resources from low-
marginal-return items to high-marginal-return items until they balance. This guarantees the highest category profit
without enlarging the store.

### Beyond the Shelf
The framework applies well beyond physical shelves. In e-commerce, digital recommendation slots follow the
same non-linear response curves. In business-to-business sales management, rep call time spread over client
accounts shows the same diminishing returns. In marketing, advertising spend across digital channels must
match marginal return to channel capacity. Master the marginal response function and you master resource
allocation across the modern enterprise.
◈ KEY IDEA
Equal space ignores diminishing returns and gives unequal profit because response is non-linear. S-shaped curves
show falling gains at maturity, expand space only while marginal gains exceed marginal costs and category profit
peaks when marginal returns are balanced.
⚠ COMMON PITFALL
Splitting space equally or in proportion to current profit. Both treat returns as static.
◎ EXAM POINTER
Estimate each product's marginal gain per foot, compare it with the cost per foot, move a foot from the lowest
marginal return to the highest and repeat until the returns are equal.
◍ IN PRACTICE
Moving to six, six and three feet raised the beverage category from $9,400 to $9,650 without extra space.
QUICK RECAP · TOPIC 8
Equal 5-foot split: $3,400 + $3,500 + $2,500 = $9,400; the profits are unequal.
Product A: gains of $2,500, $1,500, $900 and $500 as space goes from 2 to 10 feet: diminishing returns.
Gompertz y = a × exp(−c × exp(−b × x)): early, growth and mature stages.
Expand while marginal gain exceeds marginal cost ($800 against $400 yes; $200 against $400 no).
Marginal reallocation: 6, 6, 3 feet gives $9,650 against $9,500 proportional and $9,400 equal.
WEEK 9 · CONSOLIDATION

### Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO           What you should now be able to do                                           Where it was covered
1          Apply retail analytics techniques to identify customer and product buying   Topics 1–3 · Figs 1.1 to 3.1
patterns
2          Optimise the allocation of sales effort and supermarket shelf space         Topics 5–8 · Figs 5.1 to 8.2
3          Use analytical approaches to improve retail marketing and resource          Topics 2, 4, 7, 8 · Figs 2.1 to 2.2,
allocation decisions                                                        4.1, 7.1 to 8.2

### The Module in Brief
Raw transaction counts can mislead merchandising decisions. Market basket analysis finds the products
customers often buy together, and lift separates genuine association from chance by comparing observed
purchases with the number expected under independence: values above one justify adjacent placement, neutral
values allow flexibility and values below one call for separation. Store layouts face strict boundaries and
combinatorial complexity, so computational solvers find the arrangement. Blanket outreach wastes finite capital
on disengaged accounts. RFM scores rank buyers on recency, frequency and monetary value into five equal tiers,
the three scores form a profile that guides promotional spending and continuous clustering removes artificial cut-
offs between similar accounts. Mass mailing wastes budget, selecting responsive segments raises returns and
ROI sets net profit against total spend so that funding goes to responsive segments. Splitting resources equally is
rarely effective, because products react differently to the same marketing input and response curves flatten as
effort rises, so capacity belongs with channels of higher marginal yield. Effort rarely produces equal sales gains:
mathematical curves capture the changing response rate before saturation, and peak profit occurs where
marginal revenue balances marginal cost. Equal effort across products overlooks different conversion rates and
margins, and profit peaks when marginal profit is matched across products, with software calculating the
allocation under the capacity limit and regular quarterly reviews adapting it to the market. Equal space allocation
overlooks diminishing returns, S-shaped curves show falling gains at maturity, space should expand only while
marginal gains exceed marginal costs and category profit peaks when marginal returns balance.
The Module Summary groups the module into two pillars. In the first, retail data analysis, market basket analysis
finds products frequently bought together in one transaction, lift measures the statistical strength of those
relationships to guide product placement and layouts, and RFM analysis scores the three numbers of recency,
frequency and monetary value so that high-value targets can be found for direct mail, which raises conversion and
cuts wasted promotional spending. In the second, resource allocation, the relationship between sales effort and
market response is modelled from historical effort and revenue data. Response models forecast how revenue
changes when sales force activity changes, and different response curves show whether adding sales force will
be profitable, so team hours can be shared across products by expected financial contribution and not by
guesswork. The same response principles applied to supermarket shelf space make each square metre of shelf
earn the most sales. In practice: use product associations and lift values to decide which items to place side by
side on shelves or in online recommendations; use RFM codes to define direct mail targeting and promotional
budgets; evaluate effort response curves before committing budget, to be sure extra effort gives a positive net
return; prioritise sales force allocation toward products with higher profit contributions; and keep reviewing the
shelf layout to maximise total sales and the return on retail space. Data-driven decision making is a continuous
cycle, and pairing customer data analytics with response modelling turns raw numbers into profitable retail
strategies.
WEEK 9 · CONSOLIDATION
THEMODULE AT AGLANCE
From transaction data to resource allocation
Products                          Customers                                    Response                         Allocation
market basket analysis             RFM scores and direct                       effort-response curves:         equalise marginal returns
and lift: what goes with            mail: who to contact,                       power, ADBUDG and                 for sales effort and
what, and where to place                judged by ROI                                 Gompertz                        shelf space
it
data-driven decision making is a continuous cycle: model, decide, measure, update
Turn raw numbers into smart, profitable retail strategies
Figure M1 Products, customers, response and allocation: four steps from transaction data to resource allocation.
Glossary and Self-Check
Term                                   Definition                                                                                                      Topic
ADBUDG curve                           A four-parameter response curve with a base, a ceiling, a steepness and an                                      6
inflection point
Association rule                       A directional rule, A implies B, on whether buying A raises the chance of                                       1
buying B
Confidence                             The probability of buying B given A: joint support divided by the support of A                                  1
Conversion rate                        Purchases divided by responses, times 100                                                                       4
Diminishing returns                    Each extra unit of input adds less response than the one before                                                 5
Effort-response chain                  Effort leads to market response, which leads to sales and profit                                                5
Exact RFM                              RFM on raw days, counts and amounts, grouped by clustering, with no score                                       3
bands
Term                                   Definition                                                                                                      Topic
Frequency                              The total number of orders a customer has placed over time                                                      3
Gompertz curve                         An S-shaped response, y = a × exp(−c × exp(−b × x)), with early, growth and                                     8
mature stages
Lift                                   Observed joint purchases divided by those expected if independent                                               1
Marginal profit                        The extra profit from one more unit of effort or space                                                          7
Market basket                          The collection of items bought during one visit                                                                 1
Monetary value                         A customer's total spend                                                                                        3
Opportunity cost                       The return lost from the best alternative use of a resource                                                     8
WEEK 9 · CONSOLIDATION
Term                                   Definition                                                                           Topic
Power curve                            y = a × x^b with b between 0 and 1: simple diminishing returns                       6
Quintile scoring                       Ranking customers on a metric and cutting them into five equal groups                3
scored 1 to 5
Recency                                The days since a customer's last order                                               3
Response function                      A formula giving sales volume for each level of effort                               6
Response rate                          Responses divided by mailers sent, times 100                                         4
Return on investment                   Net profit divided by campaign cost, times 100                                       4
Support                                Transactions containing both items divided by all transactions                       1

### Self-Check
Ungraded practice. Answer from memory first, then check.
**Q1.** Of 1,000 receipts, 300 contain meat, 400 contain vegetables and 200 contain both. Find support, confidence (meat to
> vegetables) and lift.
> 20%, 66.7% and 1.67. Expected together = 1,000 × 0.30 × 0.40 = 120; 200 ÷ 120.
**Q2.** Bread is bought 400 times, butter 300 times and both 180 times in 1,000 transactions. Find the lift and the layout action.
> 1.5. Above 1, so co-locate or place on a shared traffic path.
**Q3.** State the layout action for lift above 1, near 1 and below 1, and say why Solver is used.
> Co-locate; place for space efficiency; separate. Fixed aisles and billions of arrangements defeat manual planning.
**Q4.** In the Excel demonstration, how is lift built, and what does 1.72 for chocolate and milk mean?
> Pair support ÷ support of one item gives confidence; ÷ support of the other gives lift; the diagonal is set to 1. The pair is bought
> together 1.72 times as often as chance predicts.
**Q5.** A customer bought 30 days ago, has eight orders and has spent $2,500. What is the RFM code, and how is the spend
> shared across the three example customers?
> 4, 4, 4. Champion 555: 50%; 444: 30%; 222: 20%.
> WEEK 9 · CONSOLIDATION
**Q6.** Why does binned RFM mislead for a $10,000 and an $810 customer, and what replaces it?
> Both score 5 for money. Exact RFM with continuous values and clustering.
**Q7.** 10,000 mailers bring 200 responses and 50 purchases; the campaign costs $3,000 and earns $2,500. Find the three
> metrics.
> Response 2%; conversion 25%; ROI −16.7%. Net profit = −$500.
**Q8.** Product A gives 50 units per call and B gives 10. What follows from moving 100 calls from B to A?
> A gains 5,000 and B loses 1,000: net +4,000 units. Equal splits ignore marginal response.
**Q9.** Why does a power curve with b between 0 and 1 suit diminishing returns, and when is ADBUDG needed?
> It flattens as effort rises. ADBUDG is needed for a slow start (awareness threshold) or a ceiling.
**Q10.** When do you stop adding shelf space, and what did moving to 6, 6 and 3 feet earn?
> When marginal response equals marginal cost (a $200 foot at a $400 cost is not worth it). $9,650 against $9,400.
