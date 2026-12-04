# Module 11: Retail Pricing Analytics

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTING ORIENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Pricing Techniques
  - **1.** Estimating demand curves
  - **2.** Using Excel Solver to optimise price
  - **3.** Using SolverTable to price multiple products
  - **4.** Finding the optimal bundle price
  - **5.** Price skimming
  - **6.** Visual merchandising
- **Part B.** Lesson 2 · Revenue Management
  - **7.** Handling uncertainty
  - **8.** Markdown pricing
CONSOLID AT ION
Module summary, by learning objective
Concept map, glossary and self-check
This module describes some of the pricing techniques and the use of Excel to arrive at them. It explains how a
retail business can manage revenue in times of uncertainty and volatility.
The Introduction adds why this matters. Consumers do not share one willingness to pay, so a single fixed price
leaves value on the table, and limited stock calls for cross-product bundling, dynamic price changes and planned
markdowns. Retail analytics supplies the quantitative framework to turn raw price and demand data into confident
strategies, including simulating pricing moves against expected revenue and profit. The Introduction lists six
themes: revenue optimisation under uncertain scenarios, bundle pricing, price skimming, visual merchandising,
markdowns and the balance between revenue and profit. It also lists seven outcomes: to name the main operating
challenges of retail pricing, to build models that judge pricing decisions across demand scenarios, to judge
bundling by projected volume and profit, to explain how skimming captures value across segments, to see how
visual merchandising shapes perceived value, to model markdowns against holding costs, remaining stock and
demand speed and to use Excel to build and test pricing decisions. The COD gives three module objectives, used
below. The Module Summary closes with four rules: demand curves are the foundation; judge demand, revenue,
unit cost and profit together; use tools such as Solver to find the best price for a chosen goal; and tailor pricing to
each product category.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Describe various pricing techniques adopted by retail businesses.
  - **2.** Use Excel to arrive at a pricing strategy for the business.
  - **3.** Implement pricing in times of uncertainty and volatility.
Three Ideas the Module Keeps Returning To
IDEA 1 IDEA 2 IDEA 3
Profit, Not Revenue                         Match the Tactic                    Plan for Uncertainty
The best price balances margin against          Bundles, skimming, displays and   Weigh scenarios by probability, protect
volume, and it is rarely the highest or the     markdowns each suit particular     stock for later buyers and adjust as
lowest.                          products and customers.                     sales unfold.
Topic Map
Topic        What it covers                                                                                 Lesson       Serves
  - **1.** Demand curves; linear and power forms; elasticity; estimating from data; correlation           1            LO 1, 2
and causation
  - **2.** Profit as contribution times demand; the inverted-U profit curve; Solver with                  1            LO 2
constraints; the Excel demonstration
  - **3.** Portfolio profit; quadratic demand for each product; SolverTable; fixed mark-up against        1            LO 2
optimised prices
  - **4.** Separate, pure and mixed bundles; purchase probability; cannibalisation; five checks           1            LO 1, 2
  - **5.** Willingness to pay; the descending price schedule; conditions; alternatives and risks          1            LO 1
  - **6.** Attention, placement, zones and anchors; the coffee example; the seven-step pipeline           1            LO 1
and metrics
  - **7.** Probabilistic scenarios; expected demand; protection and booking limits; expected              2            LO 3
profit
  - **8.** Why markdowns exist; carrying cost and obsolescence; sequencing; sector practice;              2            LO 1, 3
the framework
Beyond the Videos
Activity                              What it involves                                                               Time
Practice quizzes                      A short quiz after each lesson video                                           2–5 mins
each
Reading 1 (Lesson 1)                  Pricing strategy: A review of 22 years of marketing research                   10–15 mins
Reading 2 (Lesson 2)                  High price or low price? An experimental study on a markdown pricing           15–20 mins
policy
Excel in class                        A demand curve example discussed live to show the use of Excel                 —
Supplementary                         Using Excel Solver to Optimise Price (covered in Topic 2); the SolverTable     —
demonstrations                        demonstration is still to be shared
Experiential learning lab             To be confirmed                                                                —
Discussion prompt                     Open-ended peer discussion                                                     10–15 mins
Live session                          Name to be confirmed                                                           60 mins
Key Terms and Formulas at a Glance
Demand curve                                                            Price elasticity
Quantity sold at each price.                                            % change in volume per % change in price.
Power demand curve                                                      Contribution margin
Constant elasticity at any price.                                       (Price − unit cost) × units sold.
Solver                                                                  SolverTable
Excel tool that finds the best input.                                   Repeats Solver for many products.
Pure bundling                                                           Mixed bundling
Sold only as a package.                                                 Sold alone or as a package.
Cannibalisation                                                         Price skimming
New offer eats existing sales.                                          High launch price, planned cuts.
Anchor price                                                            Protection limit
A reference that frames other prices.                                   Stock kept for later buyers.
Booking limit                                                           Markdown
Stock open to early buyers.                                             Planned price cut to clear stock.
The Formulas Worth Memorising
Result                          Formula                                                     Worked instance
Linear demand                   Q=a−bP                                                      Q = 1,000 − 4 P from two points
Power demand                    Q = A × P^E                                                 A = 500 × 100² = 5,000,000
Elasticity                      % change in Q ÷ % change in P                               above 1 elastic; below 1 inelastic
Profit                          (P − C) × Q                                                 (105 − 50) × 825 = 45,375
Profit-maximising price         P* = (a + b C) ÷ 2 b                                        3,150 ÷ 30 = ₹105
Portfolio profit                sum of (P i − C i) × Q i(P i)                               ₹10,500 for three products
Bundle profit                   margin × customers × purchase probability                   (1,800 − 950) × 5,000 = ₹4.25 million
Expected demand                 sum of probability × demand                                 0.3 × 500 + 0.5 × 800 + 0.2 × 1,200 =
790
Total expected value of         early revenue + expected late revenue                       10,000 + 3,200 = 13,200
a policy
₹105                                +26%                               +50%                                 790
the profit-maximising price         profit gain over the starting      revenue from skimming                units of expected demand
in the Excel demonstration          price of ₹80                       against the best single              across three scenarios
price

## Demand Curves

### Part A: Lesson 1 · Pricing Techniques
Estimating Demand Curves
*Topic 1 of 8 · Serves learning objectives 1, 2*
IN ONE LINE
A demand curve turns the price decision into a forecast of volume: linear curves suit small moves near today's
price, power curves keep elasticity constant over wide ranges and either must be estimated with care.

### Why This Matters
At an electronics retailer's digital imaging counter, sales of an upgraded 4K action camera are swinging
unpredictably across two locations. A staff member watching the checkouts sees that small price rises have
caused sharp falls in unit sales, yet no one knows the exact price elasticity of demand. Any price change risks
crushing volume or giving up revenue. A scatter plot of price points against monthly volumes is on the terminal,
and the colleague says that before changing prices again they must establish an exact mathematical link between
price and purchase volume. Imagine running a retail business and deciding whether to charge ₹50 or ₹80 for a
core product. Raise the price and you earn more on each unit but risk losing customers; lower it and volume rises
but unit margins shrink. Without a prediction of customer response, pricing is pure guesswork. A demand curve
settles this by turning intuition into a mathematical model that forecasts how many units sell at any price.
> *A DEMAND CURVE AND THE IDEA OF ELASTICITY*
A linear demand curve: Q = 1,000 − 20 P                                                Elasticity: how sensitive is demand?
elasticity = % change in quantity ÷ % change in price
₹40: 200
Elastic: more than 1
₹30: 400
customers are very sensitive: a price cut raises total revenue
price                                                                                                       because the volume gained outweighs the lower price
₹20: 600
₹10: 800
Inelastic: less than 1
volume barely falls: a price rise lifts total revenue
quantity demanded (units)
each ₹10 rise in price loses 200 units: the curve slopes down because
higher prices reduce the incentive to buy and lower prices widen demand                  in the linear form Q = a − b P, a is demand at a price of zero and b is the
units lost per ₹1; elasticity changes along the line, so it suits local
Q = D(P): price is the decision variable; the function returns the volume                       decisions near the current price and is risky far from it
expected at that price, which turns pricing strategy into a forecast
on this curve elasticity runs from 0.25 at ₹10 to 4 at ₹40 (derived)
the transcript prints the equation as "1000 − 0.20"; the four points fit 20 per ₹1
(1,000 − 20 × 10 = 800), so 20 is used (see the QA note)
*Figure 1.1 The four price and quantity pairs, the downward slope, the elasticity definition and the elastic and inelastic rules are the video's; the*
elasticities of 0.25 and 4 are derived.

## Demand Curves

### Reading a Demand Curve
We plot the relationship on a graph with price on the vertical axis and quantity demanded on the horizontal axis.
As price rises, quantity demanded falls, so the curve slopes down: higher prices weaken the incentive to buy, and
lower prices widen demand. The curve maps the whole range of price and quantity trade-offs across the operating
range. Mathematically we write Q = D(P). Price is the decision variable, the input, and quantity demanded is the
output the demand function calculates: when a business chooses a price, the function returns the volume it can
expect at that price. This turns qualitative strategy into quantitative forecasting and gives a direct route to judging
revenue potential. Take a linear model, Q = 1,000 − 20 P (the transcript prints the slope as 0.20, but the four values
it gives fit 20). At ₹10, expected demand is 800 units; at ₹20 it falls to 600; at ₹30 to 400; and at ₹40 only 200 units
sell. Each step shows the trade-off between price and volume and lets us compare scenarios exactly.

### Price Elasticity
Price elasticity measures how sensitive customer demand is to price changes. It is the percentage change in
quantity demanded divided by the percentage change in price. When elasticity is above one, demand is elastic:
customers are very sensitive, and a price cut raises total revenue because the volume gained outweighs the lower
price. When elasticity is below one, demand is inelastic: a price rise lifts revenue because the fall in volume is
small. The simplest form of demand curve is linear, Q = a − b P. The intercept a is the theoretical demand at a
price of zero, and the slope coefficient b is the number of units of demand lost for every ₹1 rise in price. Linear
curves are easy to estimate and interpret, but price elasticity changes along a straight line, so the curve is a
reliable local model near current prices and a risky one for extreme prices.
ESTIM AT INGALINEARANDAPOWERCURVE
Estimating the two curves                                                                          Linear against power
Linear: two observations                                     Working                                                         Linear                                Power
800 units at ₹50; 600 at ₹100                                slope = −200 ÷ 50 = −4                      Elasticity          changes along line                    constant
Intercept                                                    800 + 4 × 50 = 1,000                        Extremes            can go negative                       never reaches zero
Demand equation                                              Q = 1,000 − 4 P
Fitting             regression, two points                log transform or solver

### in Excel, plot the scatter and add a linear trendline: it shows the
Best for            small tactical moves                  major restructures
equation, and each ₹1 rise in price removes four units
Power: Q = A P^E                                             Working                                                                    Correlation is not causation
if sales fall after a price rise, rivals' cuts, the economy, the season
Price ₹100, demand 500, elasticity 2                         Q = A × P^−2
or lower marketing may share the blame; control for them with
Scaling constant A                                           500 × 100² = 5,000,000                                              multivariable regression or controlled market tests

### start with a trial value for A and use Goal Seek to make demand 500 at
₹100: Q = 5,000,000 × P^−2; a 2% price rise always cuts demand by a
a demand curve is a prediction engine, not a pricing decision: set it
set percentage, whatever the price level
beside unit cost to find the price that maximises profit
the transcript prints the linear equation as "1000 − 0.04"; four units per ₹1
highest volume comes at the lowest price; maximum profit comes where
fits the two observations, so 4 is used
marginal revenue equals marginal cost
*Figure 1.2 The two observations, the equation of 1,000 − 4 P, the ₹100, 500 units and elasticity of two, the constant of 5,000,000 and the linear and*
power comparison are the video's and recompute.

## Demand Curves

### Linear against Power Curves
When elasticity is expected to stay constant over a wide range of prices, managers use a power demand curve, Q
= A × P^E, in which the exponent is the constant elasticity. A 2% price rise then always causes the same
predictable percentage fall in demand, whatever the price level. Graphically the power curve is a smooth
downward arc that never reaches zero, which avoids the impossible negative demand that a straight line predicts
at high prices. Compared side by side, linear curves are simple to fit with ordinary regression or just two data
points, so they suit small price changes near current levels, but elasticity shifts along the line and extreme prices
give negative demand. Power curves keep elasticity constant and stay realistic over broad price swings, but they
need a logarithmic transformation or an iterative solver to estimate. The rule of thumb: choose linear for local,
tactical pricing and power for major price restructures.

### Worked Example: Estimating Each Curve
Managers estimate linear curves from historical sales or market observations. Given two observations, 800 units
sold at ₹50 and 600 units at ₹100, a straight line through them has a slope of −200 ÷ 50 = −4 and an intercept of
800 + 4 × 50 = 1,000, so the demand equation is Q = 1,000 − 4 P (printed "1000 − 0.04"). In Excel, plotting the
scatter and adding a linear trendline shows this equation, confirming that every ₹1 rise in price cuts demand by
four units. To estimate a power curve, combine the current price and volume with an estimated elasticity.
Suppose the price is ₹100, demand is 500 units and elasticity is two. The model takes the form Q = A × P^−2. In
Excel, set up the formula with a trial value for A and use Goal Seek to find the scaling constant that gives 500
units at ₹100. The answer is A = 500 × 100² = 5,000,000, so Q = 5,000,000 × P^−2.

### The Pitfall and the Next Step
A critical pitfall in estimating demand is confusing correlation with causation. If sales fall after a price rise, price
may not be the only cause: competitors may have cut prices, the economy may have shifted, a seasonal downturn
may have begun or marketing spend may have dropped at the same time. Proper estimation controls for these
outside factors through multivariable regression or controlled market tests. Without isolating the pure price effect,
the estimated curve will give biased and misleading pricing advice. Finally, a demand curve is not a pricing
decision. It is a prediction engine. To find the profit-maximising price, we combine it with unit costs to build a total
profit curve: the highest volume comes at the lowest price, but maximum profit comes where marginal revenue
equals marginal cost. Joining demand modelling, cost analysis and elasticity turns raw market data into an
optimised pricing strategy.
◈ KEY IDEA
Setting prices without data creates severe risk. A demand curve predicts volume at every price, linear models
capture local price changes with shifting elasticity, power curves keep sensitivity constant over wider ranges and a
demand curve estimates volume and does not itself make the choice: managers add unit cost to find the best price.
⚠ COMMON PITFALL
Reading a fall in sales after a price rise as proof that price caused it, or using a straight line far from observed
prices.
◎ EXAM POINTER
Fit the curve from observations (two points or regression), check the sign and size of the slope, add cost and then
look for the price that gives the highest profit.
◍ IN PRACTICE
Two observations, 800 units at ₹50 and 600 at ₹100, gave Q = 1,000 − 4 P: each ₹1 rise costs four units.

## Demand Curves
QUICK RECAP · TOPIC 1
Q = D(P): price is the decision variable and the curve slopes downward; Q = 1,000 − 20 P loses 200 units per ₹10.
Elasticity above 1: cut price to raise revenue; below 1: raise price to raise revenue.
Linear Q = a − b P suits small moves near current prices; power Q = A × P^E keeps elasticity constant and never
reaches zero.
Linear estimate: 800 at ₹50 and 600 at ₹100 give Q = 1,000 − 4 P; power: A = 500 × 100² = 5,000,000.
Control for rivals, season and marketing before blaming price; a demand curve is an input to the profit decision.

### 2           Using Excel Solver to Optimise Price
*Topic 2 of 8 · Serves Learning Objective 2*
IN ONE LINE
Profit is the contribution per unit times demand, so with linear demand it forms an inverted U in price, and
Excel Solver finds the top of that curve inside limits set by cost, competition and policy.

### Why This Matters
In the retailer's gaming zone, a high price on a flagship console gives healthy unit margins but slows turnover,
while steep discounts move large volumes at almost no profit. The two staff are caught between competing
targets. Balancing unit cost against demand response means weighing margin against volume. The aim is not the
highest mark-up or the biggest sales count but the mathematical sweet spot that gives the greatest total profit.
Imagine setting the price of a product. Raise it and each sale earns more, but fewer customers buy; slash it and
demand soars, but profit per unit shrinks towards zero. A retailer cannot look at price or volume alone: the right
balance comes from how price and demand work together on total financial performance.
FIVE PRICES AND THE PROFIT CURVE
Five prices, one product (unit cost ₹50)                                                     Profit against price: an inverted U
Price                Demand                      Revenue                        Profit          45,000                                    ₹105: 45,375
₹80                  1,200                       96,000                         36,000
₹90                  1,050                       94,500                         42,000
₹100                 900                         90,000                         45,000
₹110                 750                         82,500                         45,000
₹120                 600                         72,000                         42,000
revenue is highest at ₹80, but profit before fixed cost is highest at ₹100
and ₹110: the price for maximum revenue need not give maximum profit
30,000
profit = revenue − variable cost = (price − unit cost) × demand; each row                      ₹80                         ₹100                         ₹120
is one alternative price for one product, so profits are compared, not summed
profit = −15 P² + 3,150 P − 120,000: demand is a straight line, but price
demand falls 150 units for every ₹10 on the price: the data are illustrative and
enters twice, so profit is a curve that rises, peaks and then falls
assume one product, a constant unit cost of ₹50, fixed costs unchanged and
other demand factors constant                                        a rise in price first adds more per unit than it loses in volume; past the
peak the lost demand outweighs the extra margin
the first example in the video states a unit cost of ₹30 and ₹30,000 at ₹120;
the figures only fit a cost of ₹50, which gives ₹42,000 at ₹120 (see the QA note)             the curve is drawn from the video's equation; the five dots are the data
*Figure 2.1 The five prices, the demands, the revenue peak at ₹80 and the profits of ₹36,000, ₹45,000 and ₹45,000 are the video's; the other revenues*
and profits are worked out with the unit cost of ₹50 from the demonstration, and the curve is drawn from its equation.

## Solver and Price

### Building the Profit Model
To see the trade-off mathematically, break total profit into its parts. Revenue is the selling price times demand.
Variable cost is unit cost times demand. Subtracting variable cost from revenue gives total profit, which is the
contribution margin: (price − unit cost) × demand. Every pricing decision changes both terms of this product at
once. The video's opening table runs prices from ₹80 to ₹120: at ₹80 demand is 1,200 units and profit ₹36,000; at
₹100 demand falls to 900 units, but profit reaches ₹45,000; pushing the price to ₹120 brings profit down. (The
video states a unit cost of ₹30 and a profit of ₹30,000 at ₹120; the other figures fit a unit cost of ₹50, the cost in
the Excel demonstration, which gives ₹42,000 at ₹120.) The lesson is that the price with the highest volume is not
the price with the highest profit, and neither is the price with the highest revenue. Profit rises at first, peaks, then
drops sharply as lost demand outweighs the margin gained.

### Why the Profit Curve Is a Parabola
To locate the peak without guessing, express demand as a linear function of price, Q = a − b P. Here a is the
theoretical baseline demand at a price of zero and b is customers' price sensitivity, the units lost for every ₹1 rise.
This equation links pricing choices directly to buying behaviour. Substituting it into the profit formula gives profit =
(P − C)(a − b P). Expanding gives a P − b P² − a C + b C P, and grouping by powers of P shows a downward-
opening quadratic: −b P² + (a + b C) P − a C. Take a concrete example with demand Q = 18 − 2.4 P, measured in
hundreds, and a unit variable cost C of 2. Profit is (P − 2)(18 − 2.4 P), which expands to −2.4 P² + 22.8 P − 36.
Because the leading coefficient is negative, the graph is an inverted parabola with a single maximum at its vertex.
Setting the derivative to zero puts the vertex at P = 22.8 ÷ 4.8 = 4.75, that is ₹475 (the price is in hundreds of
rupees). Price optimisation is therefore not a linear climb but a search for the top of a curve.
> *THEEXCELDEMONSTR AT IONANDACONSTRAINEDRUN*
The Excel demonstration                                                               The algebra and a constrained run
Step                                             Result
profit = (P − C)(a − b P) = −b P² + (a + b C) P − a C
SLOPE, INTERCEPT, RSQ                            −15; 2,400; 1                                                                         the peak is at P* = (a + b C) ÷ 2 b
Demand                                           Q = 2,400 − 15 P

### video example: Q = 18 − 2.4 P (in hundreds), C = 2: profit

### Predicted at ₹95                                 975 units

### −2.4 P² + 22.8 P − 36; vertex 22.8 ÷ 4.8 = 4.75, that is ₹475
Profit function                                  −15 P² + 3,150 P − 120,000

### Solver constraints                               P ≥ 50 and P ≤ 160
Solver with limits                               Value
R square 1 means the line fits all five points exactly: real data scatter, so a   Floor, cap, minimum margin                       ₹80; ₹150; 20%

### perfect fit is rare and a high R square alone does not justify a model
Optimal price                                    ₹117.50
price cannot go below unit cost; demand reaches zero at ₹160 (2,400 ÷ 15);
Demand and profit                                15 units; ₹1,312.50
demand is entered as MAX(0, 2,400 − 15 P); the GRG Nonlinear method suits
the smooth profit curve                                 Margin reached                                   74.5% (not binding)
the margin check: (117.50 − 30) ÷ 117.50 = 74.5% and 15 × 87.50 =
Solver result                              At ₹105                                 At ₹80
1,312.50 recompute with a unit cost of ₹30
Demand                                     825                                     1,200
a 10% rise in baseline demand moves the optimum to ₹122.50 in the
Revenue                                    86,625                                  96,000                                   video (not rebuilt: the demand parameters are not given)
Variable cost                              41,250                                  60,000

### Solver gives the best price inside the model, not a real-world guarantee
Profit                                     45,375                                  36,000
+₹9,375, or 26.04%, on 375 fewer units: revenue falls but cost falls more
*Figure 2.2 The slope of −15, the intercept of 2,400, the R square of 1, the ₹95 prediction of 975 units, the profit function, the ₹105 result, the ₹86,625,*
₹41,250 and ₹45,375 and the constrained run are the video's and recompute.

## Solver and Price

### Worked Example: the Excel Demonstration
The supplementary demonstration takes a retailer selling at ₹80 with expected sales of 1,200 units who wants to
know whether a higher price would raise profit. The aim is profit maximisation, not revenue or volume
maximisation. Five alternative prices for one product are observed (not five different products): ₹80, ₹90, ₹100,
₹110 and ₹120, and each ₹10 rise goes with a loss of 150 units of expected demand. The data are illustrative. The
assumptions are one product, a constant unit variable cost of ₹50, fixed costs that do not change across the
alternatives (so profit is measured before fixed costs, the total contribution margin) and other demand factors,
such as competitors, promotions and market conditions, held constant. Revenue is price times expected demand,
variable cost is expected demand times unit cost and profit is revenue minus variable cost. Revenue is highest at
₹80, but profit before fixed costs is highest, among the five observed prices, at ₹100 and ₹110 (₹45,000 each). The
price that maximises revenue need not maximise profit, and the profits of the rows are compared, not summed.
Next, a scatter chart is drawn with price on the x axis (the independent variable) and demand on the y axis (the
dependent variable), and a linear trendline with its equation and R square is added: y = −15x + 2,400 with an R
square of 1. The slope means each ₹1 rise in price goes with 15 fewer units; the intercept of 2,400 is the
theoretical demand at a zero price under the fitted equation, not a verified forecast; and an R square of 1 means
the line fits all five points exactly, which is rare in real retail data. A high R square alone does not justify choosing a
model; the right form depends on the data, economic reasoning and the purpose. The same three numbers come
from the functions SLOPE, INTERCEPT and RSQ. The equation also predicts demand at prices not observed: at
₹95 it gives −15 × 95 + 2,400 = 975 units.
Since profit is (price − cost) × quantity and quantity is −15 P + 2,400, price appears twice and profit is quadratic: (P
− 50)(2,400 − 15 P) = −15 P² + 3,150 P − 120,000. Although demand is linear, profit is not, because price enters
both the margin per unit and the demand. A trendline of polynomial order two on the profit column draws an
inverted U: profit rises as the price rises, then falls because lost demand outweighs the extra contribution, and the
top of the curve is the profit-maximising price. That is why a non-linear method is appropriate. In the Solver set-up,
the cells hold the selling price, the unit variable cost of ₹50, predicted demand as MAX(0, −15 × price + 2,400), so
that it can never be negative, revenue, total variable cost and profit. In Data, Solver, the objective is the profit cell,
set to Maximum; the variable is the selling price; the constraints are price at or above unit cost (₹50) and price at
or below ₹160, because demand reaches zero at ₹160 (2,400 ÷ 15); and the method is GRG Nonlinear, which suits
the smooth profit curve. In practice, price limits also come from competitor prices, minimum margins, maximum
acceptable prices, company policy or regulation, and together the constraints define the feasible range. Solving
gives an optimal price of ₹105, with demand of 825 units, revenue of ₹86,625, total variable cost of ₹41,250 and
profit before fixed cost of ₹45,375 (the contribution is ₹55 a unit). The optimum lies between the observed prices
of ₹100 and ₹110, so Solver gives a more precise price than the observations. Against selling at ₹80 for ₹36,000,
the profit rises by ₹9,375, or 26.04%, even though 375 fewer units are sold (825 against 1,200): revenue falls, but
variable cost falls by more. Price optimisation seeks the highest expected profit, not the highest price or revenue.
The answer is optimal inside the model: it depends on the demand equation, the cost assumptions and the
constraints, and it assumes constant unit cost, unchanged market conditions and a single-product decision. The
data are illustrative, and the equation should not be extended beyond its range without justification. If demand
becomes more price sensitive, costs change or new constraints appear, the optimal price changes, so retailers
should keep updating and checking their demand models.

## Solver and Price

### Constraints in the Video's Own Run, and Sensitivity
In complex pricing with several constraints, solving derivatives by hand is impractical, so Excel Solver is used. One
cell is the decision variable, the price, and dependent formulas compute demand, revenue, variable cost and net
profit. Solver is set with a single objective, to maximise the profit cell by changing the price cell. Unconstrained
optimisation can give prices that are operationally impossible or commercially risky, so explicit boundaries are
added: a minimum price of ₹80 to protect brand equity, a maximum of ₹150 because of competitor price points
and a required minimum contribution margin of 20%. In the video's run, Solver settles at a constraint-optimal price
of ₹117.50 (printed "₹117 and 50 paise"), with expected demand of 15 units (printed as such) and total profit of
₹1,312.50, and the margin reaches 74.5%, so the margin boundary is comfortably met and not binding. These
figures recompute with a unit cost of ₹30: 87.50 × 15 = ₹1,312.50 and 87.50 ÷ 117.50 = 74.5%. Solver gives a
precise number, but leaders must still check it. Testing sensitivity, the video says that if baseline demand rises by
10% the optimal price shifts up to ₹122.50 (the demand parameters are not given, so this cannot be rebuilt).
Executives must keep verifying the demand assumptions, assess how competitors might respond and check
feasibility: optimisation supplies the engine, not the judgement.
◈ KEY IDEA
Higher prices raise unit margins but cut volume, so profit needs both together. Linear demand combined with
margin gives an inverted parabola, the best price sits at its top and spreadsheet solvers find the best price within
operating limits, but leaders must still test sensitivity.
⚠ COMMON PITFALL
Choosing the price with the highest revenue or volume, or trusting Solver's answer without checking the demand
assumptions and the constraints.
◎ EXAM POINTER
Fit demand (SLOPE, INTERCEPT, RSQ or a trendline), write profit as (price − cost) × demand, set the profit cell as the
objective, add the constraints, choose GRG Nonlinear and solve.
◍ IN PRACTICE
Solver moved the product from ₹80 and ₹36,000 of profit to ₹105 and ₹45,375: a 26.04% gain on 375 fewer units.
QUICK RECAP · TOPIC 2
Profit = (price − unit cost) × demand; the highest-revenue price (₹80) is not the highest-profit price (₹100 to ₹110).
Demand Q = 2,400 − 15 P gives profit −15 P² + 3,150 P − 120,000: an inverted U with its peak at P = 3,150 ÷ 30 = ₹105.
Solver: maximise profit by changing price; constraints price ≥ ₹50 and ≤ ₹160; GRG Nonlinear; MAX(0, …) keeps
demand non-negative.
Result: 825 units, revenue ₹86,625, variable cost ₹41,250, profit ₹45,375, up 26.04% from ₹36,000.
The answer is optimal in the model only: validate the demand equation, costs and constraints, and update them.

## Solvertable

### 3         Using SolverTable to Price Multiple Products
*Topic 3 of 8 · Serves Learning Objective 2*
IN ONE LINE
Portfolio profit is the sum of each product's profit, each with its own demand curve, and SolverTable repeats
Solver down the whole catalogue so hundreds of prices can be set and refreshed in seconds.

### Why This Matters
In the retailer's smart home department, hundreds of linked products have different costs and price elasticities,
and a manager cannot work out the profit-maximising price of each by hand without stalling merchandising
updates. Optimising a large catalogue calls for a scalable, automated, multi-product framework. The manager
opens a spreadsheet dashboard that feeds product-specific quadratic demand parameters into a master sheet,
and the team sees the need for an automated routine that optimises the whole portfolio in one pass. For a single
item the sequence is simple: price drives demand, demand gives revenue and subtracting costs gives profit. With
500 products, running 500 separate optimisations by hand becomes an unsustainable bottleneck, since every
product has its own unit cost, price sensitivity and price bounds. A single framework is needed that scales the
pricing logic of one product across the whole enterprise.
FROM ONE PRODUCT TO A PORTFOLIO
From one product to a portfolio                                                                        What the video states
Item                                                 Stated
total profit = sum over i = 1 to n of (price i − unit cost i) × demand i(price i)
demand for each product: Q = a + b P + c P² (quadratic)                 Product A prices tested                              ₹110, ₹130, ₹150
Product A unit cost                                  ₹60
1 master pricing template
Product A best price                                 ₹125
2 take each product's parameters                                                                 Product A maximum profit                             ₹4,500
Portfolio profit, three products                     ₹10,500
3 run Solver to optimise the price
a fixed 40% mark-up ignores how sensitive each item is; tailoring each
4 record the best price and profit                                                                               price to its own demand curve earns more across every segment
5 move to the next product                                                                                     a quadratic captures curved price sensitivity: a is base demand, b the
slope and c the curvature; each product gets its own parameters
SolverTable runs this loop for all 500 products in seconds, where doing it
the printed equation for product A is garbled and the data for B and C
by hand would be slow and error-prone
are not given, so the ₹4,500 and ₹10,500 cannot be rebuilt (QA note)
if costs rise 10%, update the unit costs in the input matrix and the whole
portfolio is re-optimised at once                                    optimal prices are not permanent: they depend on costs and market conditions
*Figure 3.1 The portfolio formula, the quadratic demand form, the Solver loop, the 40% mark-up comparison and the stated prices, cost and profits*
are the video's; the printed equation for product A is garbled.

## Solvertable

### The Portfolio Objective and the Demand Models
Instead of treating products as separate decisions, we set one objective for the enterprise: maximise total
portfolio profit, the sum of the profits of all products from one to n. Formally, total profit is the sum over products i
of (price i − unit cost i) × quantity demanded at price i. This adds up portfolio performance while keeping each
item's own economics. To build accurate demand models, historical price and demand observations are collected
for every item. Take three sample products from the catalogue. Product A has demand observed at prices of
₹110, ₹130 and ₹150 and a unit cost of ₹60, while products B and C have quite different price ranges and cost
structures. Laid out as a data matrix, these price and demand triplets are the empirical base for modelling
customer behaviour. Demand rarely changes in a strictly straight line, so to capture curved price sensitivity a
quadratic demand function is fitted for each product: Q = a + b P + c P². The intercept a is base demand, b sets
the linear slope and c captures the curvature and fitting the curve through the three observations gives separate
parameters for each item. (The transcript prints the fitted equation for product A in a garbled form, so it is not
reproduced here.)

### Profit Peaks and the SolverTable Loop
With the demand functions set, a profit curve is built for each product. Multiplying unit margin by quantity gives an
inverted U: as price rises from zero, profit climbs with the higher margin until it reaches a peak at the optimal
price, and beyond it steep falls in demand cancel the price gains and profit collapses. For product A, profit reaches
its maximum of ₹4,500 at an optimal price of ₹125 (as stated; the equation is not legible, so this is not rebuilt).
Each product has its own peak. Running Excel Solver by hand 500 times is slow and error-prone. SolverTable
automates the work as a computational loop: it takes a master pricing template, goes through each product's
parameters, runs Solver to optimise the price, records the optimal price and profit and moves on to the next
product. Instead of hours of manual runs, SolverTable evaluates a portfolio of 500 products automatically in
seconds.

### Optimised Prices against a Fixed Mark-up
Comparing optimised portfolio prices with a conventional fixed-margin rule shows the commercial value.
Traditional pricing applies a standard mark-up, such as 40%, to every item, ignoring differences in customer price
sensitivity. Portfolio optimisation tailors each price to its own demand curve. Summing the individual profits in the
example gives ₹10,500 for the portfolio, which the video says is a significant lift over fixed mark-up strategies (the
mark-up profit is not given). Customised optimisation beats rigid pricing rules in every catalogue segment.
Optimal prices are not permanent, because they depend on cost inputs and market conditions. If operating costs
rise by 10%, SolverTable lets the pricing team update the unit costs in the input matrix and re-optimise the whole
portfolio at once. The automated loop produces new optimal prices that protect overall margins while allowing for
the updated demand elasticities. By turning pricing from a static calculation into an automated, dynamic system,
retailers gain strategic agility and lasting profitability.
◈ KEY IDEA
Aggregate product margins to maximise total enterprise profit. Quadratic demand functions capture how customer
sensitivity differs across items, each item has a profit peak that balances volume and margin and an automated
loop finds the optimal prices in seconds so teams can refresh whole catalogues when costs change.
⚠ COMMON PITFALL
Applying one fixed mark-up to every product, or treating optimal prices as permanent when costs and markets
move.

## Solvertable
◎ EXAM POINTER
Collect price and demand data per product, fit a demand curve for each, build each profit curve, run Solver through
SolverTable and record the best price and profit.
◍ IN PRACTICE
Optimising the three-product example gave a portfolio profit of ₹10,500, with product A peaking at ₹125.
QUICK RECAP · TOPIC 3
Portfolio profit = sum over products of (price − unit cost) × demand at that price.
Each product has its own quadratic demand Q = a + b P + c P²: a base demand, b slope, c curvature.
Each profit curve is an inverted U; product A peaks at ₹125 with ₹4,500; the three-product portfolio earns ₹10,500.
SolverTable loops: template, product parameters, Solver, record best price and profit, next product; 500 products in
seconds.
Tailored prices beat a uniform 40% mark-up; update costs in the input matrix to re-optimise at once.

### 4        Finding the Optimal Bundle Price
*Topic 4 of 8 · Serves Learning Objectives 1, 2*
IN ONE LINE
A bundle works when customers value the items differently and the items complement each other, and its best
price is the peak of the margin-times-volume curve, tested against selling the items separately.

### Why This Matters
At the retailer's flagship store, shoppers are snapping up a new smartphone, yet high-margin accessories sit
untouched on the shelves and add-on sales are falling. Buying the phone and a case separately feels too
expensive to most customers. The two staff need a pricing plan that raises total basket value without wrecking
individual margins. High margins mean nothing if products never reach customers' hands. A retailer offers a
smartphone for ₹30,000 and a protective case for ₹1,500, ₹31,500 in total. Packaged together for ₹3,999 (printed;
the saving of ₹501 means a bundle price of ₹30,999), customers see a saving of ₹501. But does the discount
make the retailer more money? Profit depends on unit cost, customer demand and the probability of purchase,
and the size of the discount alone never guarantees more profit.

## Bundle Pricing
> *THREEW AY STOSELL , ANDPRICEAGAINSTPURCHASEPROBABILITY*
Three ways to sell a smartphone and a case                                                  Price, purchase probability and profit
Bundle price                                       Chance to buy
phone ₹30,000 + case ₹1,500 = ₹31,500 separately
bundle price printed ₹3,999 with saving ₹501: read as ₹30,999        ₹1,000                                             80%
₹1,600                                             35%
Separate
expected volume = customers × probability; profit = margin × volume
each item priced alone: maximum choice
(₹1,500 price, ₹900 cost: ₹600 × 500 units = ₹3,00,000)
Pure bundle
package or nothing: simple, less choice
Triple play, cost ₹950                 Option A                         Option B
Mixed bundle
items alone or together: most flexible                                                       Price                                  ₹1,500                           ₹1,800
Purchase rate                          70%                              50%
bundling works because segments value items differently: A prizes the phone,
B prizes the case, and a bundle adds their valuations together        Buyers of 10,000                       7,000                            5,000
complements (a camera and a memory card) lift perceived value; substitutes    Profit                                 ₹3.85 million                    ₹4.25 million
compete for the same need and add no profit
B wins: the higher margin outweighs the lost volume; profit against price
a discount alone never guarantees more profit: it depends on cost, demand                             is an inverted U, and the best bundle price is its peak
and the chance that a customer buys
(550 × 7,000 = 3.85 million and 850 × 5,000 = 4.25 million recompute)
*Figure 4.1 The ₹30,000, ₹1,500 and ₹501, the three approaches, the probabilities of 80% and 35%, the ₹1,500 and ₹900 example and both telecom*
options are the video's; the recomputed profits agree.

### Why Bundling Works and the Three Approaches
Bundling works because customers value products differently. Imagine two segments: segment A places a high
value on the smartphone and a low one on the case, while segment B values the case highly and the phone
moderately. A single separate price may put one segment off or leave money on the table. A bundle adds these
different valuations into one combined willingness to pay and so captures more of the market's value. Retailers
use three approaches. Separate pricing sells each item on its own and gives customers the most choice. Pure
bundling forces customers to buy the package or nothing, which simplifies operations but limits choice. Mixed
bundling offers both the single products and the bundle, giving the most strategic flexibility: it serves single-
product buyers and rewards full-package purchases with an attractive bundle price. The success of a bundle also
depends on how the products relate. Complementary products, such as a camera and a memory card, enhance
each other's usefulness, and bundling complements raises perceived value and the intent to buy. Substitutes
compete for the same need: bundling two rival items dilutes value and adds no profit. Effective bundles pair
products that reinforce each other.

### Purchase Probability, Profit and the Best Price
To find the best price we must see how price changes affect the probability of purchase. As the bundle price rises,
the chance that a customer buys falls. Total potential customers times the probability gives expected sales
volume: at ₹1,000 the probability might be 80%, but at ₹1,600 it falls to 35%. This demand response matters
because revenue alone does not drive profit; unit cost must be counted. Bundle profit is total revenue less total
bundle cost or, equivalently, margin per bundle times expected volume. If a bundle is priced at ₹1,500 with a unit
cost of ₹900, the margin per bundle is ₹600, and selling 500 units earns ₹3,00,000 of net profit. This gives the
classic trade-off. A price that is too low gives high volume but tiny unit margins and so poor profit. A price that is
too high gives large margins but negligible volume and also poor profit. Plotting total profit against bundle price
gives an inverted U, and the optimal bundle price is at its peak, where margin times volume is greatest.

## Bundle Pricing

### Worked Example: a Telecom Triple Play
A telecom provider is judging a triple-play bundle of internet, television and mobile services. The combined
delivery cost is ₹950 per customer, and there are 10,000 potential customers. Option A prices the bundle at ₹1,500
and gives a 70% purchase rate: 7,000 buyers, each with a margin of ₹550, for a profit of ₹3.85 million. Option B
prices it at ₹1,800 and gives a 50% purchase rate: 5,000 buyers, each with a margin of ₹850, for a profit of ₹4.25
million. Option B wins, because the higher margin outweighs the loss of volume.
> *CANNIBALIS AT ION , SO LV ERANDTHEFIVECHECKS*
Test the bundle against separate sales                                                      Where bundles are used, and five checks
Cannibalisation: laptop and mouse                                    Sector                       Bundle and purpose
laptop ₹60,000, mouse ₹2,000; bundle ₹61,000 is a ₹1,000 discount
if 60% of laptop buyers already bought a mouse separately, the                Fast-moving goods            cereal with slow-moving juice: basket size, clears stock
discount cuts margin on sales that were happening anyway,
and total net profit can fall                              Software                     mixed bundles of storage: lower tiers upgrade
Telecoms                     broadband, TV and mobile: churn down by 2%
so the bundle must beat the separate-sales baseline: new volume has to
outweigh the discount given to existing buyers
Excel Solver for the bundle price                                1 complementary fit: genuine customer value
objective: maximise total profit
2 demand assumptions backed by data
decision variable: the bundle price
3 incremental profit against separate sales
constraints: minimum margin, maximum discount, competitive price ceiling
4 competitive response checked: avoid price wars
Solver adjusts the price until it finds the global profit maximum              5 operational feasibility: packing, stock, billing
inside those limits
*Figure 4.2 The laptop and mouse example, the Solver set-up, the three sectors and the five checks are the video's.*

### Testing against Separate Sales, and Optimising
A bundle must always be judged against the baseline of separate pricing. Suppose a retailer sells laptops for
₹60,000 and mice for ₹2,000, and offers a bundle at ₹61,000, a ₹1,000 discount. If 60% of laptop buyers already
buy the mouse separately, a deep bundle discount may cannibalise high-margin separate sales without bringing
enough extra volume, and so reduce total net profit. To find optimal bundle prices systematically, analysts build
optimisation models in Excel Solver: total profit is the objective to maximise, the bundle price is the decision
variable and constraints enforce minimum profit margins, maximum customer discount thresholds and
competitive price ceilings. Solver adjusts the price until it finds the global profit maximum. Bundles differ by
industry. In fast-moving consumer goods, breakfast cereal bundled with slow-moving juice raises basket size and
clears stock. In software subscriptions, mixed bundling of cloud photo and document storage encourages lower-
tier users to upgrade while keeping the single-product options. In telecommunications, bundling broadband,
television and mobile cuts customer churn by 2%, which raises long-term customer lifetime value.

### Five Checks before Launch
Before launching any bundle, check five things. First, confirm the complementary fit, so that the customer gets
genuine value. Second, validate the demand assumptions with reliable data. Third, check that the bundle adds
profit compared with separate sales. Fourth, analyse competitors' likely responses to avoid price wars. Fifth, make
sure the bundle is workable in packaging, stocking and billing. This framework turns bundle pricing from
guesswork into sustainable profit.

## Bundle Pricing
◈ KEY IDEA
Customers value products differently, and bundling complements combines these valuations to capture their
collective value. Higher prices raise unit margins but cut purchase probability, total profit peaks where margin and
volume align and a bundle must beat separate sales so that new volume offsets any discount.
⚠ COMMON PITFALL
Assuming a discount makes a bundle profitable, or ignoring cannibalisation of buyers who would have bought both
items anyway.
◎ EXAM POINTER
Estimate purchase probability at each price, compute margin times expected volume, find the peak, then compare it
with the separate-sales baseline and the five checks.
◍ IN PRACTICE
The telecom bundle earned more at ₹1,800 (₹4.25 million) than at ₹1,500 (₹3.85 million) despite 2,000 fewer buyers.
QUICK RECAP · TOPIC 4
Bundles add different customer valuations; separate, pure and mixed bundling suit different markets; complements
work, substitutes do not.
Expected volume = customers × purchase probability; profit = margin × expected volume (₹600 × 500 = ₹3,00,000).
Profit against price is an inverted U: telecom ₹1,800 at 50% (₹4.25 million) beats ₹1,500 at 70% (₹3.85 million).
Test against separate sales: a ₹1,000 laptop-and-mouse discount can cannibalise sales when 60% already buy both.
Solver maximises bundle profit within margin, discount and ceiling limits; run the five checks before launch.

### 5       Price Skimming
*Topic 5 of 8 · Serves Learning Objective 1*
IN ONE LINE
Price skimming charges a high launch price to eager early buyers and then cuts it on a plan, capturing each
segment's willingness to pay in turn instead of settling for one price.

### Why This Matters
Enthusiasts are queuing outside the retailer's doors for the latest smart headphones. These early adopters value
innovation over cost, but price-sensitive mainstream buyers will not pay a premium. The staff know that early
adopters will pay top price today while mainstream shoppers will need lower prices later, so they must set an
initial price that captures peak early value before widening market reach. Set too low, and margin is lost; held high,
and volume is excluded. No single price captures both. Imagine launching a novel technology product. Consumers
do not value it equally. Segment A, the early adopters, value immediate access at $400. Segment B, the
mainstream buyers, cap their value at $250. Segment C, the price-sensitive group, will pay no more than $100.
This spread forms the willingness-to-pay curve.

## Price Skimming
> *A DESCENDING PRICE SCHEDULE AND ITS REVENUE*
A descending price schedule                                                    One price against skimming ($ per customer set)
Strategy                                   Buyers                           Revenue
$400
Single price $400                          A only                           400
Single price $250                          A and B                          500
$250
Single price $100                          A, B and C                       300
Skimming 400, 250, 100                     all in turn                      750
$100                            skimming gives $750 against the best single price of $500: +50%
(750 ÷ 500); at $250 the $150 that segment A would pay is left uncaptured
A: early adopters                  B: mainstream                   C: price sensitive
a static price forces a choice between margin and volume: high loses
month 0                            month 6                           month 12                                                          scale, low loses profit
launch at $400, step to $250 at month six and $100 at month twelve:
the video says a $400 price leaves 75% of potential volume unserved;
each segment enters in turn as the price reaches its willingness to pay
two segments of three are 67% if the segments are equal (sizes not given)
the steps follow the product life cycle: a high launch price funds early
research, a mid price drives growth, a competitive price protects share                          this converts theoretical consumer surplus into realised revenue over time
drops are planned transitions, not emergency discounts
*Figure 5.1 The segments at $400, $250 and $100, the single-price revenues of $400, $500 and $300, the schedule of months zero, six and twelve*
and the $750 against $500 are the video's and recompute.

### The Problem with One Price
At a single premium price of $400, only segment A buys, and revenue is $400, while segments B and C are
untouched. Broad adoption stalls, and the video says 75% of potential customer volume is shut out (with three
equal segments it would be two thirds; the segment sizes are not given), leaving production capacity underused
and market share on the table. Lowering the single price to $250 brings in segments A and B for $500, but
segment A would have paid $400, so $150 of customer value is left uncaptured. Dropping to $100 brings in
everyone but revenue falls to $300 and the margin earned on earlier buyers is lost. A single static price forces a
trade-off between margin and volume: high loses market scale, low destroys profitability. The question for pricing
strategy is how to capture premium margins from eager buyers without giving up the broad volume of price-
sensitive segments later.

### The Skimming Solution
Price skimming solves this through deliberate price discrimination over time. Instead of a static price, the retailer
runs a descending schedule over distinct phases. It starts with a high introductory anchor of $400 at launch,
taking maximum surplus before lowering the price as the market nears saturation. Segments enter in sequence:
at launch, $400 isolates the early adopters who want novelty; at month six the price steps down to $250 and
opens the mainstream market; by month 12 it falls to $100, which unlocks the price-sensitive majority and
completes market penetration. The path follows the product life cycle: high launch prices support the introduction
phase and fund initial research and development, mid-tier prices drive expansion in early growth and competitive
prices in maturity protect market share. The price drops are not emergency discounts but planned structural
transitions that extract value from each segment in turn. Cumulative revenue reaches $400 + $250 + $100 = $750,
against $500 for the best single price, a revenue gain of 50%. Sequential extraction maximises realised value
under the willingness-to-pay curve and converts theoretical consumer surplus into revenue over time.

## Price Skimming
> *CONDITIONS , A LT ERN AT IVESANDRISKSOFSKIMMING*
Six conditions for skimming                                                                      Alternatives and risks
1 strong product differentiation                                                                 Strategy               What it does
Penetration            low launch price: volume now, blocks rivals, little early margin
2 temporary competitive insulation
Premium                high price held for ever: protects exclusivity
3 high initial willingness to pay
Skimming               between the two: early margin, then volume
4 identifiable customer segments
rivals enter fast and squeeze the high-margin window
5 genuine product novelty
early buyers feel cheated: brand equity suffers
6 flexibility to cut price without brand dilution
high prices slow adoption; a market overestimate leaves stock
scoring a product on these six pillars, like a ladder, shows whether
skimming is structurally viable
unplanned cuts signal weakness, not strategy
mitigate risk with active life-cycle management: track competitors, tell
customers about planned drops, reward early buyers with perks or features
*Figure 5.2 The six conditions, the three strategies, the four risks and the mitigation steps are the video's.*

### When Skimming Works
Skimming needs particular market conditions. The product needs strong differentiation, temporary competitive
insulation, a high initial willingness to pay, identifiable customer segments, genuine novelty and the operating
flexibility to cut prices without diluting the brand. Scoring a product on these six pillars, like a diagnostic ladder,
shows whether skimming is structurally viable. Comparing alternatives clarifies when to use it. Penetration
pricing sets a low initial price to maximise immediate volume and keep competitors out, at the cost of early
margin. Premium pricing holds high prices indefinitely to protect luxury exclusivity. Skimming sits between them,
combining early margin capture with volume growth over the product life cycle.

### Risks and How to Manage Them
Skimming carries serious strategic risks. Fast entry by competitors can shorten the high-margin window without
warning. Early buyers may feel frustrated when prices fall, which damages brand equity. High initial prices can
slow adoption, and overestimating the market leads to inventory build-up. Unplanned price cuts signal weakness
and not strategy. Managing these risks takes active life-cycle management: retailers must keep track of
competitor benchmarks, announce planned price drops openly and reward early buyers with exclusive perks or
software features. By pairing deliberate price cuts with continuing innovation, firms stay differentiated while
capturing broad market volume over time.
◈ KEY IDEA
Consumers value products differently across segments. A single static price excludes buyers or gives up margin,
skimming steps the price down across planned product life-cycle stages and this sequential approach converts
consumer surplus into realised revenue, but it needs temporary competitive insulation and real novelty.
⚠ COMMON PITFALL
Cutting prices without a plan, or skimming a product that has no real novelty or that rivals can copy at once.

## Price Skimming
◎ EXAM POINTER
Identify the segments and their willingness to pay, set a descending schedule tied to life-cycle stages, test the six
conditions and prepare for the four risks.
◍ IN PRACTICE
Skimming at $400, $250 and $100 earned $750 against $500 for the best single price.
QUICK RECAP · TOPIC 5
Segments pay $400, $250 and $100; single prices give $400, $500 or $300 of revenue.
Skimming: $400 at launch, $250 at month six, $100 at month twelve: $750, which is 50% above the best single price.
Drops are planned life-cycle steps, not emergency discounts; each segment enters in turn.
Six conditions: differentiation, temporary insulation, high initial willingness to pay, identifiable segments, novelty, price
flexibility.
Risks: fast rivals, frustrated early buyers, slow adoption, overestimated market, unplanned cuts; manage by tracking,
communicating and rewarding.

### 6       Visual Merchandising
*Topic 6 of 8 · Serves Learning Objective 1*
IN ONE LINE
Where and how a product is displayed shapes attention, perceived value and willingness to pay, so display
changes should be run as measured tests and scaled only when the lift is proven.

### Why This Matters
Even premium products fail to sell when shoppers overlook them on dark, crowded lower shelves. At the retailer, a
high-end smart speaker is getting no traction because its shelf position destroys its perceived value. The two staff
must reposition visual anchors and display cues to direct attention and justify the premium price. Floor analytics
show almost no engagement in the dim corner, so the speaker is moved to eye level with a spotlight and
complementary anchor products to lift perceived value. Consider two identical skin care products at the same
price (printed ₹2,909), one on a cluttered, dimly lit shelf and the other in a clean, well-lit display with its benefits
spelled out. The first looks like a low-value commodity and the second commands a premium. Price is never
judged in isolation: a carefully designed presentation changes perception, and so willingness to pay, without
changing the product or the price tag.

## Visual Merchandising
> *PLACEMENT, ZONES, ANCHORS AND THE SEVEN-STEP PIPELINE*
Placement, zones and an anchor                                                  A seven-step pipeline and its metrics
High-level shelves                                                                             1 identify target products and study customer attention
capture primary attention: for high-margin items
2 choose placement zones
Checkout corridors
low-friction impulse additions in the final queue
3 build the display architecture
Cross-merchandising clusters
4 add anchor products where useful
complements together (sauce with pasta) cut search effort
5 set baseline metrics
the video's figures: eye level captures nearly 70% of primary focus and
moving a product from knee to eye level can triple sales volume
6 test over a defined period
The anchor effect                                7 scale the patterns that work
a ₹12,000 jacket beside a ₹7,500 jacket makes the ₹7,500 price                    track sales volume, conversion, inventory turnover and gross margin per
feel reasonable: prominence, proximity and contrast frame the mid tier              display square foot, before and after, controlling for season and campaigns
markdown tags show original price, new price and saving; constant discounting
Speciality coffee, ₹599                                      Result
erodes brand value and trains customers to wait for sales
Moved to eye level, ₹199 anchor below, spotlight and notes   unit sales +45% in four weeks
a garbled word in the transcript is read as attention (QA note)
Price and gross margin                                       unchanged; traffic stable
*Figure 6.1 The three zones, the 70% and threefold figures, the jacket anchor, the coffee example with its 45% lift and the seven steps are the video's.*

### Attention and Placement
In modern retail, customer attention is the ultimate bottleneck. Shoppers enter a store exposed to hundreds of
products but have limited mental energy, and attention flows through a selective cascade. Visual merchandising
directs this scarce resource by structuring visual cues, filtering products from an overwhelming store into the
shopper's narrow consideration set. If a product does not capture initial attention, its chance of purchase falls to
zero. Physical placement decides visibility. According to the video, gaze tracking shows that products at eye level
capture nearly 70% of primary customer focus, and moving a product from knee level to eye level can raise sales
volume up to threefold. Impulse items at checkout exploit zones of high dwell time and low deliberation. Retailers
earn from scarce shelf space by matching high-margin products to high-attention zones, to raise profit per square
foot. Perceived value is modelled as a function of display quality, brand positioning and reference anchors, divided
by the available alternatives. But there is a balance to strike: giving prime space only to high-margin items can
hide the essential destination products and confuse shoppers' navigation. Good visual design balances high-
visibility margin drivers with natural paths through the store.

### Zones and Anchors
Strategic merchandising uses different spatial zones. High-level shelves capture primary attention for high-margin
items. Checkout corridors target low-friction impulse additions in the final queue. Cross-merchandising clusters
put complementary goods together, such as gourmet sauce next to speciality pasta, which cuts search effort and
enlarges the basket. Each zone has its own visual mechanics, matching product traits to shoppers' mindsets at
each stage of the journey. Customers also judge prices by comparison with reference anchors. When a premium
jacket at ₹12,000 is placed prominently next to a mid-range jacket at ₹7,500, the higher price acts as a
psychological anchor and the ₹7,500 price at once feels reasonable and attractive. Visual prominence, spatial
closeness and display contrast decide how well an anchor product frames the customer's view of mid-tier pricing.

## Visual Merchandising

### Worked Example: a Speciality Coffee
In a supermarket, a speciality coffee priced at ₹599 was first buried on a lower shelf among budget brands and
sold poorly. Applying the framework, the retailer moved the coffee to an eye-level position, put a ₹199 budget
option below it as an anchor and added warm spotlighting and tasting-note signage. The physical setting was
completely transformed, and the effect was immediate and measurable: unit sales rose 45% over a four-week trial,
with full gross margin kept and no discount on the unit price. Control tracking confirmed that foot traffic stayed
stable, which isolates display design and position as the only causes. This shows that strategic presentation
unlocks demand by raising perceived value and clarifying a product's position on the shelf.

### Markdown Displays, Measurement and the Pipeline
When showing markdown prices, clarity is vital: promotional tags should state the original price, the reduced price
and the total saving to spark immediate purchase. But too many promotional displays carry hidden risks.
Constant discounting erodes the baseline brand value and teaches customers to hold back until sales come.
Retailers must model promotional effectiveness by balancing short-term volume spikes against long-term margin
erosion. Visual merchandising must be judged by hard metrics: sales volume, conversion rates, inventory turnover
and gross margin per display square foot. A rigorous evaluation compares performance before a display change
with performance after it, controlling for seasonality and marketing campaigns. Without measurement, visual
changes are only matters of taste and not optimised business strategy. To do this systematically, retailers follow
a seven-step pipeline: first identify the target products and analyse customer attention patterns; then select the
best placement zones; build suitable display architectures; integrate anchor products where helpful; establish
quantitative baseline metrics; test the change over a defined period; and scale the successful patterns across the
store network. Visual merchandising is not decorative styling but an analytical lever that governs attention, price
perception and sales speed, by controlling where eyes focus, how prices are framed and how value is
communicated.
◈ KEY IDEA
Customers do not judge prices in isolation: display presentation directly shapes willingness to pay. Eye-level shelves
capture primary shopper focus, adjacent premium anchors make mid-tier prices look more attractive and rigorous
tracking separates genuine sales lift from display effects, protecting brand equity without sacrificing margins.
⚠ COMMON PITFALL
Treating display changes as decoration with no baseline, or relying on constant discount displays that teach
customers to wait.
◎ EXAM POINTER
Pick target products, choose the zone, build the display with anchors, record the baseline, test for a defined period
against a control and scale what works.
◍ IN PRACTICE
Moving a ₹599 coffee to eye level beside a ₹199 anchor lifted unit sales by 45% with no discount.

## Visual Merchandising
QUICK RECAP · TOPIC 6
The same product at the same price is seen differently in different displays: presentation shifts willingness to pay.
Attention is the bottleneck: eye level captures nearly 70% of focus (video) and impulse items belong at checkout.
Zones: high-level shelves for margin items, checkout for impulse, clusters for complements; an anchor makes the mid
tier look reasonable.
Coffee example: eye level, ₹199 anchor and signage gave +45% unit sales in four weeks at full margin.
Measure volume, conversion, turnover and margin per display square foot before and after; follow the seven steps.

### Part B: Lesson 2 · Revenue Management
Handling Uncertainty
*Topic 7 of 8 · Serves learning objective 3*
IN ONE LINE
When demand is uncertain, model it as scenarios with probabilities, compare policies by expected profit and
keep a protection limit of stock for later, higher-paying buyers, updating the plan as real sales arrive.

### Why This Matters
With an unpredictable holiday weekend ahead, the electronics retailer faces a critical choice: sell out early to
bargain shoppers and lose the high-margin late buyers, or hold stock back and risk being stuck with unsold goods.
The two staff must set protection limits under highly uncertain demand. The decision rests on probabilistic
demand, balancing guaranteed early margin against the uncertain premium revenue of late buyers. Imagine
managing a seasonal inventory of 300 units. Early customers arrive first and will pay 50 a unit. Later customers
might arrive and offer 80 a unit, but whether they arrive is uncertain. If all the stock is committed early, profitable
late sales may be missed; if stock is reserved, it may be left unsold. Selling too early or holding too much creates
two distinct financial and operating risks. When demand is lower than expected, unsold units pile up, raising
holding costs and tying up capital until markdowns. When demand surges beyond the available stock, high-paying
customers are turned away, which means lost revenue and missed opportunity. Every unit committed to early,
lower-paying buyers brings immediate cash flow but cuts the capacity left for later buyers.

## Handling Uncertainty
> *SCENARIOS , LIMITSANDTHECHOICEOFPR OT ECTION*
Demand as scenarios with probabilities                                                               Choosing the protection limit
Scenario                                       Chance                            Demand           Strategy                               Early                Late (expected)                   Total
Low                                            30%                               500              A: protect 50                          10,000               1,600                             11,600
Base                                           50%                               800              B: protect 100                         10,000               3,200                             13,200
High                                           20%                               1,200                            B is better: protecting 100 units maximises expected profit even though
fewer units go to early buyers (the video calls these totals profit)
Expected demand                                100%                              790
expected demand = 0.30 × 500 + 0.50 × 800 + 0.20 × 1,200 = 790 units; the
transcript's "20% of 1000" and "70 IBD units" are read as 1,200 and 790
A common misconception
good revenue management does not need a perfect forecast or
300 units of inventory: protection limit + booking limit
no risk: uncertainty is permanent, and one point forecast hides tail
risk and opportunity cost
protect 100                                  booking limit 200: early buyers
it is a dynamic control process: as early sales unfold, watch actual
the protection limit is capacity reserved for later, higher-value demand;                            demand, update the scenario probabilities and adjust the limits
the booking limit is what is left for early, lower-paying customers
expected profit of 47,000 in the video cannot be rebuilt: scenario profits
early customers pay 50 a unit; later ones might pay 80, but their arrival                                                       are not given
is uncertain: sell early and miss late sales, hold back and risk unsold stock
*Figure 7.1 The 30%, 50% and 20% scenarios of 500, 800 and 1,200 units, the 300-unit capacity, the two strategies with their 10,000, 1,600, 3,200,*
11,600 and 13,200 are the video's; the 790 recomputes.

### Structuring Uncertain Demand
Retailers cannot rely on guesswork. They must structure uncertain demand with probabilistic methods to decide
how much inventory to protect, rather than assume a single point forecast. Effective revenue management looks
at the whole range of outcomes by modelling demand as a set of scenarios with assigned probabilities, turning
unpredictable market behaviour into a structured decision framework. Instead of one demand estimate, discrete
scenarios are built. Here, historical data give a 30% chance of low demand at 500 units, a 50% chance of base
demand at 800 units and a 20% chance of high demand at 1,200 units, which covers the whole range of market
uncertainty. Two thresholds govern the flow of stock. The protection limit is capacity strictly reserved for higher-
value future demand. The booking limit is the remaining inventory open to early, lower-paying customers.
Together, protection limit plus booking limit equals total inventory capacity, which creates an operating barrier
between customer segments.

### Expected Demand and Expected Profit
To find expected demand, sum each scenario's demand times its probability: 30% of 500, plus 50% of 800, plus
20% of 1,200 gives 150 + 400 + 240 = 790 units (the transcript prints "20% of 1000" and "70 IBD units", read as
1,200 and 790). This weighted average gives the central tendency while keeping the underlying probabilistic
spread. The same logic applies to money: expected profit is each scenario's net profit times its probability,
summed, which gives the expected financial value of a policy (the video states ₹47,000 for its example, but the
scenario profits are not given, so it cannot be rebuilt). This expected-profit equation is the main objective function
for comparing competing protection limits.

### Worked Example: Two Protection Limits
A retailer compares two strategies for its 300 units. Strategy A protects 50 units for late buyers: it brings
guaranteed early revenue of 10,000 and an expected late revenue of 1,600, a total of 11,600. Strategy B protects
100 units: the expected late revenue rises to 3,200, and the total expected profit to 13,200. Comparing the
expected values shows that strategy B is better: protecting 100 units maximises total expected profit even though
it restricts availability for early buyers. (The video calls these totals profit, although they add revenues.) Choosing
the best protection limit means maximising expected profit across all outcomes, not simply maximising early
sales or trying to remove the risk of unsold stock altogether.

## Handling Uncertainty

### A Misconception and the Dynamic View
A common misconception is that good revenue management needs perfect demand forecasts or the avoidance
of risk. In reality, uncertainty is permanent and unavoidable. A single point forecast ignores important tail risks
and opportunity costs. Basing operating decisions on expected-profit optimisation lets a business weigh
downside risks against upside revenue under real market uncertainty. Revenue management is also not a static
calculation but a dynamic control process. As early sales unfold, managers watch actual demand, update the
scenario probabilities and keep adjusting the protection limits (the transcript says "production limits"). By
combining probabilistic scenario modelling, expected-profit calculation and continuing recalibration,
organisations achieve lasting revenue optimisation under uncertain market conditions.
◈ KEY IDEA
Selling early secures income but risks turning away higher-paying buyers later. Probabilistic planning manages this
tension, the protection limit holds units for profitable future demand while the rest of the capacity becomes the
booking limit and managers observe real demand to update probabilities and adjust the limits.
⚠ COMMON PITFALL
Relying on one point forecast, or maximising early sales or avoiding unsold stock instead of expected profit.
◎ EXAM POINTER
List the scenarios and probabilities, compute expected demand and expected profit for each limit, choose the limit
with the highest expected profit and update as sales come in.
◍ IN PRACTICE
Protecting 100 units gave 13,200 against 11,600 for protecting 50, even though fewer units went to early buyers.
QUICK RECAP · TOPIC 7
Demand as scenarios: 30% at 500, 50% at 800, 20% at 1,200 units; expected demand 790 units.
Protection limit + booking limit = total capacity (300 units).
Expected profit of a policy is the probability-weighted sum of scenario profits; it is the objective for comparing limits.
Strategy B (protect 100) gives 13,200 against 11,600 for A (protect 50): the better policy.
Uncertainty cannot be removed: watch actual demand, update the probabilities and adjust the limits.

## Markdown Pricing

### 8       Markdown Pricing
*Topic 8 of 8 · Serves Learning Objectives 1, 3*
IN ONE LINE
A markdown is a planned price cut that clears stock before carrying cost and obsolescence eat the margin,
and a staged sequence of cuts earns more than one deep cut because each segment pays what it is willing to.

### Why This Matters
As the season ends, hundreds of previous-generation smartwatches sit unsold on the retailer's promotional
tables, taking up prime space needed for spring launches. The old stock blocks incoming seasonal shipments
from reaching the shelves, and the staff need a structured, time-phased markdown schedule to clear the excess
before new stock arrives. Mapping demand elasticity against remaining stock, they set three descending price
tiers over successive weeks to unlock deeper customer segments, each tier aimed at a different willingness to
pay, speeding up inventory movement while protecting margin across the clearance window. Imagine buying
1,000 winter coats in September for $50 each and pricing them at $150. By January, 400 have sold, but 600 are
stuck on the racks. The original selling window is closing, customers will no longer pay full price for out-of-season
clothing and the shelf space is still occupied. A markdown is not simply a price cut. It is a tactical way to clear
stock while preserving enterprise value.
> *THECO AT EXAMPLE , SEQUENCINGANDSECTORPRACTICE*
1,000 winter coats, $50 each                                                      One cut against a sequence (600 coats)
Plan                                           Units sold                     Profit stated

### 400 sold                                          600 left in January
Single cut to $100                             450                            $55,000
$120 first, then $100                          550                            $71,000
priced at $150 in September; customers will not pay full price for
out-of-season goods, yet the rack space is still taken
Gain from sequencing                                                          $16,000
sequencing takes the high-willingness shoppers early, then offers
Two pressures from unsold stock                                                  deeper discounts; the stated profits cannot be rebuilt at a cost of $50
(450 × $50 = $22,500; a 550-unit total cannot reach $71,000)
carrying costs grow weekly: storage, tied-up capital, floor space
obsolescence risk grows as the season fades or expiry nears
wait too long and salvage discounts erase the margin
Sector                                 Typical markdown
Fast fashion (Zara)                    frequent, shallow: 10 to 15%
early shoppers are not price sensitive; later ones are: each step down
Grocery                                steep, near expiry date
unlocks a deeper segment and speeds up clearance
Seasonal retail                        deep, after holiday events
revenue = price × demand; profit = (price − cost) × demand: the best price
balances volume against the margin lost, not top-line revenue
framework: overstock against time left, then elasticity and weekly carrying
aim: step the price down so that demand clears all stock just as                       cost, then a multi-period price sequence; monitor sell-through and adjust
the season ends
*Figure 8.1 The 1,000 coats at $50, the $150 price, the 400 and 600, the $100 and $120 plans with their 450 and 550 units, the stated profits and the*
sector practices are the video's.

## Markdown Pricing

### Why Markdowns Exist
Holding unsold stock creates two severe financial pressures. First, carrying costs build up every week in storage
fees, capital lag and use of the retail footprint. Second, obsolescence risk grows as products lose seasonal
relevance or near their expiry dates. Waiting too long forces extreme salvage discounts later that wipe out
margins, but cutting prices too hard too early destroys potential profit. Markdowns must balance this tension,
using price reductions to speed up demand before the stock's value decays completely. Customer response to
price changes through the season. Early shoppers show low price elasticity: they value novelty and readily pay full
price. As the season goes on, the remaining shoppers become much more price sensitive, so to move the
remaining units the price must fall to unlock deeper customer segments. By mapping price elasticity against
available stock, retailers measure how much demand rises at each possible discount tier, turning arbitrary pricing
into a predictable demand-response model. Think of the task as balancing three linked nodes: price, demand and
inventory. Price sets the slope of customer demand, which fixes how fast stock runs down over time. If stock runs
down too slowly, a lower price speeds clearance, but each cut squeezes the unit margin. The central aim is to step
the price down, keeping enough demand speed to clear all the stock just as the season ends.

### Revenue against Profit, and Sequencing
To optimise markdowns mathematically, distinguish revenue from profit. Revenue is price times demand, and
maximising it raises gross cash inflow but ignores the initial cost of the stock. Profit is (price − cost) × demand.
As the price falls, the margin per unit shrinks, and the best price is the one whose extra volume more than makes
up for the squeezed margin, maximising net earnings and not top-line revenue alone. Take 600 remaining coats
costing $50 each. A single discount to $100 sells 450 units and, the video says, gives $55,000 of profit. A two-
stage sequence that charges $120 first and $100 later sells 550 units and gives $71,000 of profit, so sequencing
earns $16,000 more than a single price drop. (These profits cannot be rebuilt: at a cost of $50, 450 units at $100
earn $22,500, and no split of 550 units between $120 and $100 can reach $71,000; the video's figures are given as
stated.) The principle holds: sequencing captures the shoppers with high willingness to pay early, then offers
deeper discounts to the rest.

### Markdowns across Sectors, and a Framework
Markdown practice differs across retail sectors with their operating limits. Fast-fashion retailers such as Zara use
frequent, shallow markdowns of 10 to 15% to protect brand equity while keeping turnover fast. Grocery retailers,
facing hard shelf-life expiry dates, apply steep, accelerated discounts near expiry to avoid a complete write-off.
Seasonal retail follows calendar deadlines and makes deep clearance cuts after holiday events, as carrying costs
and obsolescence timelines set different markdown structures. Systematising markdown pricing needs an
integrated decision framework. Retailers first compare the overstock ratio with the season remaining, then assess
demand elasticity and weekly carrying costs. With these set, they structure a multi-period pricing sequence
designed to clear the target inventory while maximising profit net of cost. Regular monitoring lets prices adapt if
sell-through rates differ from the forecast. Through structured sequencing, markdowns turn potential inventory
losses into maximised enterprise profit.
◈ KEY IDEA
Unsold stock brings rising holding costs and obsolescence over time. Strategic markdowns speed up inventory
movement to clear stock before the season ends, sequencing discounts captures surplus from the high-willingness
buyers first and incoming sales data then guide the markdown schedule through the season.
⚠ COMMON PITFALL
Waiting too long and then taking a salvage discount, or cutting too hard too early; also maximising revenue instead
of profit.

## Markdown Pricing
◎ EXAM POINTER
Compare overstock with time left, assess elasticity and weekly carrying cost, set a multi-period sequence of price
steps, then monitor sell-through and adjust.
◍ IN PRACTICE
Two stages ($120, then $100) beat one cut to $100 by the video's account ($71,000 against $55,000 of profit).
QUICK RECAP · TOPIC 8
A markdown is a tactical cut that clears stock while preserving value; delay raises carrying cost and obsolescence
risk.
Early shoppers are price insensitive and late ones sensitive: each step down unlocks a deeper segment.
Revenue = price × demand; profit = (price − cost) × demand; the best price balances volume against squeezed margin.
Sequence the cuts: the video's two-stage plan ($120 then $100) beat a single $100 cut.
Sector practice: Zara 10 to 15% shallow; grocery steep near expiry; seasonal deep after events; monitor sell-through.

### Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO            What you should now be able to do                                             Where it was covered
1           Describe various pricing techniques adopted by retail businesses              Topics 1, 4, 5, 6 and 8 · Figs 1.1 to
6.1, 8.1
2           Use Excel to arrive at a pricing strategy for the business                    Topics 1 to 4 · Figs 1.2 to 4.2
3           Implement pricing in times of uncertainty and volatility                      Topics 7 and 8 · Figs 7.1, 8.1
WEEK 11 · CONSOLIDATION

### The Module in Brief
Setting prices without data creates severe risk. A demand curve predicts customer volume at every price: linear
models capture local price changes while their elasticity shifts, and power curves keep sensitivity constant over
wider ranges. Demand curves estimate volume and do not make the choice, so managers add unit cost data to
find the best profit. Higher prices raise unit margins but cut volume, so profit needs both together, and combining
linear demand with margin gives an inverted parabola whose vertex is the best price. Spreadsheet solvers find the
best price within operating limits, and leaders must test sensitivity. Product margins are added up to maximise
total enterprise profit: quadratic demand functions capture how sensitivity differs across items, each item has a
profit peak that balances volume and margin, an automated loop finds these prices in seconds and tailored
pricing earns more than uniform mark-ups, with whole catalogues updated quickly when costs change.
Customers value individual products differently, so bundling complementary items combines their valuations;
higher prices raise unit margins but cut purchase probability, total profit peaks where margin and volume align
and a bundle must be set against separate sales so that new volume offsets any discount and cannibalisation.
Consumers value products differently across segments, so a single static price excludes buyers or gives up
margin, while price skimming steps the price down across planned life-cycle stages and converts consumer
surplus into revenue, if there is temporary competitive insulation and real novelty, and if firms keep early buyers
content by delivering continuing value. Customers do not judge prices in isolation: display presentation shapes
willingness to pay, eye-level shelves capture primary shopper focus, adjacent premium anchors make mid-tier
prices more attractive and rigorous tracking isolates the genuine sales lift, which protects brand equity without
sacrificing margins. Selling early secures income but risks turning away higher-paying buyers later, so
probabilistic planning manages the tension: the protection limit holds units for profitable future demand, the
remaining capacity is the booking limit for early customers and managers watch real demand to update the
probabilities and adjust the limits. Unsold stock brings rising holding costs and obsolescence over time, strategic
markdowns speed up inventory movement to clear stock before the season ends, sequencing discounts captures
the surplus of high-willingness buyers first and this staged approach protects margins to maximise overall profit,
with discount frequency balanced against product expiry timelines and incoming sales data guiding the schedule.
The Module Summary adds the applied picture. Learners saw how to turn raw retail data into structured pricing
models, how to judge complex pricing decisions across demand scenarios, how willingness to pay shapes the
optimal price of a bundle, how pure and mixed bundling compare for revenue and how prices can be adjusted over
time across segments through skimming. They also saw how store placement and visual presentation
measurably change shopper behaviour and purchase response, how markdowns, demand sensitivity and
inventory turnover are linked and how to build working Excel models to support pricing decisions in real time. Four
rules should guide the analysis. Demand curves are the base for understanding how price elasticity affects total
unit sales. Good pricing decisions weigh demand, revenue, unit cost and total profit together, not price tags or
sales volumes alone. Tools such as Excel Solver let managers find the exact price that best meets a chosen
strategic goal. And pricing structures must be tailored to the demand, elasticity and cost profile of each product
category. Retail revenue management in an uncertain world means navigating unpredictable demand, because
retailers must commit before actual demand is known: scenario analysis helps judge risk across market
outcomes, and managers must keep balancing the carrying cost of excess stock against the margin lost when
stock runs out. Revenue management is an ongoing, adaptive process, and robust revenue management models
let retailers adapt quickly to changing market dynamics and demand volatility.
WEEK 11 · CONSOLIDATION
THEMODULE AT AGLANCE
From price tags to profit-maximising decisions
Demand                              Optimise                                   Capture value                      Manage risk
linear and power curves;               profit curve, Solver,                      bundling, price skimming            protection limits under
elasticity; correlation             SolverTable for a whole                      and visual merchandising            uncertainty and staged
is not causation                        portfolio                                                                      markdowns
the price with the highest revenue or volume is rarely the price with the highest profit
Revenue management is an ongoing, adaptive process
Figure M1 Demand, optimisation, value capture and risk management: four steps from price tags to profit-maximising decisions.
Glossary and Self-Check
Term                                    Definition                                                                                                         Topic
Anchor price                            A reference price beside a product that frames how its price is judged                                             6
Booking limit                           Inventory left open to early, lower-paying customers                                                               7
Cannibalisation                         A new offer taking sales that existing offers would have made anyway                                               4
Contribution margin                     (Price − unit variable cost) × units sold: profit before fixed costs                                               2
Demand curve                            The relationship between price and quantity demanded, Q = D(P)                                                     1
Elastic demand                          Elasticity above 1: a price cut raises total revenue                                                               1
Expected demand                         The probability-weighted sum of scenario demands                                                                   7
Term                                    Definition                                                                                                         Topic
Expected profit                         The probability-weighted sum of scenario profits for a policy                                                      7
Inelastic demand                        Elasticity below 1: a price rise raises total revenue                                                              1
Markdown                                A planned price cut that clears stock while preserving value                                                       8
Mixed bundling                          Items sold singly and as a package                                                                                 4
Penetration pricing                     A low launch price to win volume and block rivals                                                                  5
Power demand curve                      Q = A × P^E: constant elasticity, never reaches zero                                                               1
Price elasticity                        % change in quantity demanded ÷ % change in price                                                                  1
WEEK 11 · CONSOLIDATION
Term                                   Definition                                                                   Topic
Price skimming                         A high launch price followed by planned cuts to reach each segment in turn   5
Protection limit                       Capacity reserved for later, higher-value demand                             7
Pure bundling                          Items sold only as a package                                                 4
Quadratic demand                       Q = a + b P + c P²: demand with curved price sensitivity                     3
Solver                                 The Excel tool that adjusts a decision cell to maximise an objective         2
SolverTable                            An add-in that repeats Solver across many products                           3
Willingness to pay                     The most a customer segment will pay for a product                           5

### Self-Check
Ungraded practice. Answer from memory first, then check.
**Q1.** Demand is 800 units at ₹50 and 600 at ₹100. Fit a line and forecast demand at ₹70.
> 720 units. Q = 1,000 − 4 P; 1,000 − 280.
**Q2.** Price ₹100, demand 500, elasticity 2: find A in the power curve.
> A = 5,000,000. 500 × 100², so Q = 5,000,000 × P^−2.
**Q3.** With Q = 2,400 − 15 P and unit cost ₹50, find the profit at ₹105 and say why not ₹80.
> ₹45,375 on 825 units. ₹80 gives the highest revenue but only ₹36,000 of profit.
**Q4.** Why is profit quadratic when demand is linear?
> Price appears twice, in the margin and in demand: profit = −15 P² + 3,150 P − 120,000, an inverted U.
**Q5.** What does SolverTable add to Solver?
> It repeats Solver for each product in a loop and records the best price and profit, so 500 items take seconds.
> WEEK 11 · CONSOLIDATION
**Q6.** A bundle costs ₹950 to deliver. At ₹1,800, 50% of 10,000 customers buy. Find the profit and compare it with ₹1,500 at
> 70%.
> ₹4.25 million against ₹3.85 million. 850 × 5,000 against 550 × 7,000: the higher margin outweighs the lost volume.
**Q7.** Segments pay $400, $250 and $100. Compare the best single price with skimming.
> $500 against $750 (+50%). The best single price is $250, selling to two segments.
**Q8.** Name three conditions for skimming and two risks.
> Conditions: differentiation, temporary competitive insulation, high initial willingness to pay (also segments, novelty, price flexibility).
> Risks: fast rivals, frustrated early buyers.
**Q9.** Scenarios: 30% at 500, 50% at 800, 20% at 1,200. Find expected demand, and define the protection limit.
> 790 units. The protection limit is capacity reserved for later, higher-value buyers; with the booking limit it makes up total capacity.
**Q10.** Why does a markdown plan aim at profit and not revenue, and why sequence the cuts?
> Revenue ignores the cost of the stock. Sequencing takes high-willingness buyers first and gives deeper discounts only to the rest.
