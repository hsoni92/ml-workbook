# Week 9: Retail Analytics and Resource Allocation

## Where this fits

Week 8 showed how to collect, organise and chart retail data, and introduced the four types of analytics: descriptive, diagnostic, predictive and prescriptive. Most of that week stayed with describing and diagnosing. This week moves to prescribing: using the data to decide where limited resources should go. Week 7 already warned that spending must match strategy; here the matching is done with numbers. The week has two halves. First, what customers buy and who they are (market baskets, lift, RFM, direct mail). Second, how much effort and space to give each product (response curves and marginal analysis). Week 10 then asks how to forecast sales, which is the input many of these models need.

**Running thread.** A supermarket chain. Its analysts first find which products sell together and arrange the shelves accordingly, then choose which customers to mail, and finally decide how to split sales calls and shelf feet among products. The same question runs through every section: where does the next unit of money, effort or space earn the most?

## What you will learn

- Compute support, confidence and lift for a product pair and say whether it is a real affinity.
- Turn lift into a store layout using Excel Solver.
- Score customers with RFM and judge a direct mail campaign by ROI.
- Describe diminishing returns with the power and ADBUDG curves.
- Allocate sales calls and shelf space by equalising marginal return.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Market basket | Items bought together in one visit | Meat and vegetables on one receipt |
| Support | Share of all baskets that contain both items | 200 of 1,000 = 20% |
| Confidence (A to B) | Of baskets with A, the share that also have B | 200 of 300 = 66.7% |
| Lift | Observed joint purchases divided by the number expected if the items were unrelated | 200 / 120 = 1.67 |
| RFM | Recency, frequency, monetary value: three scores describing a customer | Code 555 |
| ROI (return on investment) | Net profit divided by cost | -16.7% |
| Response function | Sales (output) as a function of effort (input) | Sales against calls |
| Diminishing returns | Each extra unit of effort adds less than the one before | 50, then 18, then 11.6 per unit |
| Marginal profit | Extra profit from one more unit of effort | \$30 per extra call |
| Opportunity cost | Return lost from the best alternative use | A foot given to C is a foot A cannot have |
| Solver | Excel add-in that searches for the best values of chosen cells | Best shelf plan |

## Part 1: What sells together

### Baskets and association rules

A market basket is the set of items bought in one visit. From many baskets analysts build association rules, written "A implies B", meaning that buying A raises the chance of buying B. Rules drive recommendation widgets, shelf layouts and bundle promotions. The analysis can be descriptive (past co-occurrence, to tune a layout), predictive (projecting future purchases for recommendation engines) or differential (comparing segments or periods to catch seasonal shifts and changing habits). The pipeline is: ingest transaction logs, extract frequent item combinations, generate candidate rules, score them, and act on the best.

### Support, confidence and lift

Consider 1,000 receipts. Meat appears on 300, vegetables on 400, and both on 200.

| Measure | Meaning | Working | Result |
| --- | --- | --- | --- |
| Support | Share of baskets with both | 200 / 1,000 | 20% |
| Confidence (meat to vegetables) | Of meat baskets, share with vegetables | 200 / 300 | 66.7% |
| Expected together if unrelated | Total x P(meat) x P(vegetables) | 1,000 x 0.30 x 0.40 | 120 |
| Lift | Observed / expected | 200 / 120 | 1.67 |

$$\text{Lift} = \frac{P(A \text{ and } B)}{P(A)\,P(B)}$$

Confidence alone can mislead, because if B is already popular it will appear in many baskets with A by chance. Lift removes that effect by comparing with the independence baseline. A lift of 1.67 means meat and vegetables appear together 67% more often than chance predicts.

### Filtering and cautions

A large catalogue produces thousands of candidate rules, so retailers filter: lift above 1.5 removes random pairings and support above 2% removes rare noise. In the source illustration this narrows 47 raw rules to 15 actionable ones. Two cautions apply:

- **Lift is not cause.** Meat does not cause vegetable purchases; a hidden third factor such as meal planning may drive both.
- **High lift is not high profit.** Bread and milk have high volume but lift of only 1.17; meat and vegetables have lower volume but lift of 1.67. Rank by lift together with unit margin and volume, test with A/B trials and track each deployed rule for decay.

### The same calculation in Excel

The demonstration uses 5,000 transactions and eight items (butter, bread, milk, chocolate, eggs, cheese, onion, apple), with 1 for bought and 0 for not bought.

1. Select the data and make a table (Insert, Table), named `sales`. It gives banded rows, filter arrows and automatic growth.
2. On a new sheet, count each item's ones with INDIRECT, which points to the matching table column. Bread appears 2,414 times, butter 2,325. Support is each count divided by 5,000.
3. For each pair, multiply the two columns row by row (a row counts only if both items were bought), sum, and divide by 5,000.
4. Confidence is the pair support divided by one item's support; lift is that confidence divided by the other item's support. The diagonal (item against itself) is set to 1 by hand, and the matrix is symmetric.
5. Colour scales (Conditional Formatting) highlight high and low lifts.

Results: bread and butter 1.98, chocolate and milk 1.72. Check the first: 2,222 baskets with both, so $2{,}222 / (5{,}000 \times 0.4828 \times 0.4650) = 1.98$. Lift extends beyond pairs: 819 of 5,000 baskets hold three chosen items, giving a three-way lift of 1.77 (lists built with Data Validation make it dynamic).

**Bridge.** Lift ranks which products belong together. The next step is to turn that ranking into where products stand on the floor.

## Part 2: From lift to store layout

Two stores with identical products and prices can differ by 40% in cross-category sales purely because of arrangement. Raw co-occurrence counts mislead because popular items meet by chance, so lift is the signal. Take bread and butter: 400 and 300 purchases among 1,000 transactions, probabilities 0.40 and 0.30, expected together $0.12 \times 1{,}000 = 120$. If 180 baskets contain both, lift is $180/120 = 1.5$.

| Lift | Meaning | Layout rule |
| --- | --- | --- |
| Above 1 | Positive synergy | Co-locate, or share a traffic path |
| About 1 | Independent | Place for space efficiency |
| Below 1 | Substitutes or repel | Separate them |

Ranking pairs (bread and butter at 1.5 down to chips and soda at 1.1) gives a priority list, but aisles are fixed, floor area is bounded and traffic must flow. Not every high-lift pair can be adjacent, and the number of possible layouts runs into billions. A solver is needed. The model has an objective (maximise total lift of neighbouring items), decision cells (which item goes where) and constraints (fixed shelves, each item used once).

### Solver demonstration

Eight items sit on eight shelves in two rows of four, A1 to B4. Number the items 1 to 8 in the order of the lift table: 1 bread, 2 butter, 3 milk, 4 chocolate, 5 eggs, 6 cheese, 7 onion, 8 apple. Start with item k on shelf k.

1. Use INDEX to place items from the numbers.
2. Sum the lift between each shelf's item and its neighbours, reading values from the lift table with INDEX. The starting total is 25.62 (for example bread and eggs have lift 0.93).
3. Open Solver (Data tab; if missing, File, Options, Add-ins, tick Solver Add-in).
4. Set the objective to the total-lift cell, Max; changing cells are the eight shelf cells; constraint: all different (each item once); tick non-negative.
5. Choose the Evolutionary method, which suits arrangement problems. The other options, GRG Nonlinear and Simplex LP, suit other models.

Result: one row holds 4, 3, 8, 1 and the opposite row 7, 6, 5, 2. So chocolate sits beside milk and bread faces butter, the two high-lift pairs. The source does not state the optimised total.

**Bridge.** Products are now placed. The next question is about people: which customers are worth sending a limited-budget offer.

## Part 3: Which customers to target

### RFM scoring

A database of 10,000 customers and a budget for only 500 contacts this month needs a way to choose. Blanket offers waste money and tire uninterested shoppers. RFM groups buyers by behaviour using three measures built from the transaction logs:

- **Recency:** days since the last order (a recent buyer responds better).
- **Frequency:** number of orders (habit, separating loyalty from a one-off).
- **Monetary value:** total spend (the accounts bringing most revenue).

Taken alone, each misleads: a big spender whose last order was 18 months ago is a churn risk. Each customer is ranked on each measure and divided into five equal groups (quintiles) of 20% each, scored 1 to 5 with 5 best. The three scores form a code. 555 is a champion; 111 is dormant and low value. Positions move over time as customers buy or stay away.

**Worked example.**

| Customer | History | Code | Share of promotion budget | Treatment |
| --- | --- | --- | --- | --- |
| A | Champion | 555 | 50% | VIP rewards, premium upsells |
| C | 30 days, 8 orders, \$2,500 | 444 | 30% | Nurture campaigns |
| B | 120 days, 3 orders, \$800 | 222 | 20% | Low-cost automated re-engagement |

### The boundary cliff and exact RFM

Bands create artificial edges. Two customers can both score 5 for monetary value, one having spent \$10,000 and the other \$810 just inside the top group, and traditional scoring treats them as equals. (This is a separate illustration from customer B above, whose \$800 scores 2.) Exact RFM keeps the raw days, order counts and amounts and uses distance-based methods such as K-means clustering in three dimensions to find natural groups without cut-offs.

### Judging a direct mail campaign

Mailing 100,000 customers at \$0.50 each costs \$50,000; at a 2% response that is 2,000 responses at \$25 each. A targeted mailing of 20,000 chosen customers costs \$10,000 and, at 8%, gets 1,600 responses at \$6.25 each. The targeted list gets fewer responses in total but at a fifth of the cost. Volume raises print and postage faster than revenue, so the aim shifts from reach to net return.

The pipeline: collect logs, segment, isolate high-value groups, cost against expected revenue, select recipients, evaluate. Tiers follow the RFM pyramid: top tiers get seasonal catalogues, middle tiers targeted discounts, bottom tiers win-back mail or nothing.

Three linked measures follow the customer journey:

| Measure | Formula | Example |
| --- | --- | --- |
| Response rate | responses / mailers x 100 | 200 / 10,000 = 2% |
| Conversion rate | purchases / responses x 100 | 50 / 200 = 25% |
| ROI | (revenue - cost) / cost x 100 | (2,500 - 3,000) / 3,000 = -16.7% |

Net profit here is \$2,500 - \$3,000 = -\$500, so the campaign loses money despite its responses. ROI is the final decision metric: campaign A (100,000 mailers, 5% response) had a negative ROI, while campaign B (30,000 high-RFM customers) earned 800%.

**Bridge.** Parts 1 to 3 decided what goes where and who gets a message. Parts 4 and 5 handle the bigger question underneath: how much effort or space each product deserves.

## Part 4: How effort turns into sales

### The effort-response chain

Effort (what managers control) produces a market response, which produces sales and profit. Effort needs a standard unit that depends on the channel: sales calls in direct sales, dollars in digital advertising, metres of shelf space in retailing, customer contacts in direct marketing.

Why equal splits fail: with 1,000 customer interactions, splitting 500 and 500 between products A and B feels fair. But if A yields 50 more units per call and B only 10, moving 100 calls from B to A gains 5,000 units and loses 1,000, a net gain of 4,000 with no extra capacity.

### Diminishing returns

Effort and response form a curve, not a diagonal. In the source data, effort rising from 10 to 50 units lifts sales from 500 to 890. The marginal response per ten-unit step:

| Step | Gain | Per unit of effort |
| --- | --- | --- |
| 0 to 10 | 500 | 50 |
| 10 to 20 | 180 | 18 |
| 20 to 30 | 116 | 11.6 |
| 30 to 50 | 94 in all | falls to about 4 |

Total sales at 30 units are about 796 (680 + 116, derived), and the last two steps add 94 to reach 890. Beyond about 30 units each unit returns under 10 sales, so effort should shift to any product with a higher marginal return.

### Fitting a curve

Doubling effort from 10 to 20 units takes sales from 500 to 680, not 1,000. Response modelling follows a pipeline: collect effort and response data, plot scatter diagrams, identify the curve shape, choose a function, estimate its parameters, check the fit, forecast.

**Power curve.** $y = a x^b$, with $0 < b < 1$ forcing diminishing returns. Fitted to five observations (effort 10 to 50) by non-linear regression or a trendline, $a = 222.53$ and $b = 0.3632$. The curve gives about 514 at 10, 661 at 20 and 921 at 50. At 60 calls it gives $222.53 \times 60^{0.3632} \approx 984$, a gain of about 7% over 50 calls although effort rises 20%. The source states a forecast of 916 (a 2.9% gain) for 60 calls, which does not agree with its own parameters; the computed value is used here, and the lesson (a 20% rise in effort buys a much smaller rise in sales) holds either way. The power curve assumes response starts from the very first unit of effort.

**ADBUDG curve.** $y = A + (B - A)\dfrac{x^C}{D + x^C}$, with $A$ the base response with no effort, $B$ the saturation ceiling, $C$ the steepness and $D$ where acceleration turns into diminishing returns. It has three zones: an awareness threshold (flat), growth (rapid) and saturation (capped). It fits slow starts, such as in-store demonstrations that do little for the first hours.

| Model | Parameters | Use when |
| --- | --- | --- |
| Power | 2 | Simple diminishing returns, quick to fit |
| ADBUDG | 4 (needs a solver) | S-shape, threshold or hard ceiling |

### Where to stop

The aim is net profit, not volume. Overlay a cost line on the response curve: extra effort pays while marginal revenue exceeds marginal cost, and the best effort is where they are equal. Beyond that point effort costs more than it earns.

**Bridge.** The curves say how one product responds. The final part shares limited effort and space among several products.

## Part 5: Sharing limited effort and space

### Sales calls across products

A sales force has 1,000 calls this month and four products with different conversion and margin. Product A converts easily at medium margin, B converts poorly at high margin, C has medium response and high margin, D converts rapidly at low margin. Splitting equally, 250 calls each, A produces 25 sales worth \$1,250 and B six sales worth \$1,200. The four products together give a baseline profit of \$4,600, so C and D together give \$2,150.

The profit model has three layers: a response function (calls to units), gross profit (units x margin per unit), and the cost of calls (calls x cost per call):

$$\text{Net profit} = \sum (\text{quantity} \times \text{unit margin}) - (\text{total calls} \times \text{cost per call})$$

The unit cost is real: 1,000 calls at \$200 a call cost \$200,000. Marginal profit is the extra profit from one more call; if raising calls from 1,000 to 1,100 adds \$3,000, marginal profit is \$30 per call. (This \$30 is a method illustration; compared with the stated \$200 cost per call it would mean not expanding, so treat the two numbers as separate examples.) With several products, total profit is highest when the last call earns the same marginal profit in every product. If A's is higher than B's, move calls from B to A until they equalise.

In Excel the model is set up in Solver with the objective (maximise net profit), changing cells (calls per product) and constraints (calls not negative, total 1,000). The response curves are non-linear, so use the GRG Nonlinear method, which follows the slope of the profit surface.

| Product | Equal split | Optimised |
| --- | --- | --- |
| A | 250 | 150 |
| B | 250 | 300 |
| C | 250 | 350 |
| D | 250 | 200 |
| Profit | \$4,975 | \$6,800 |

The source quotes the equal-split profit as \$4,600 early and \$4,975 later. Against \$4,975 the gain is \$1,825 (37%) with the same 1,000 calls; against \$4,600 it would be \$2,200. Review quarterly: update the response functions and re-run Solver.

### Shelf space

Shelf space behaves the same way. A store has 15 feet for three beverage products. Equal five-foot shares give profits of \$3,400, \$3,500 and \$2,500, a total of \$9,400: equal space gives unequal profit. Every foot given to one product is a foot another cannot have, which is the opportunity cost.

Profit against space is S-shaped. For an illustrative product, profit is \$4,000 at 2 ft and rises by \$2,500 (to 4 ft), \$1,500 (to 6 ft), \$900 (to 8 ft) and \$500 (to 10 ft): doubling the space does not double the profit. (The source's equal-split figure of \$3,400 for a product at 5 ft is a different example from this one.) The Gompertz curve fits this shape:

$$y = a \exp\!\big(-c \exp(-b x)\big)$$

where $x$ is space, $y$ profit, $a$ the saturation limit, $b$ the growth rate and $c$ the position of the curve. It has three stages: early (little visibility), growth (space passes a threshold and profit climbs steeply) and mature (saturated, marginal returns collapse). Rational allocation first identifies each product's stage.

Add cost. If a foot costs \$400 to maintain, a growth-stage gain of \$800 justifies expansion and a mature-stage gain of \$200 does not. Expand until marginal response equals marginal cost.

For the beverage case, a further foot earns \$500 for energy drink, \$450 for juice and only \$200 for water. Move a foot from water to energy drink, recalculate, move another from water to juice, and stop when marginal returns balance: 6, 6 and 3 feet.

```mermaid
flowchart LR
  E["Equal space: 9,400"] --> P["Proportional to profit: 9,500"]
  P --> M["Marginal balancing, 6-6-3 ft: 9,650"]
```

The gain is \$250 (2.7%) over equal space with no extra store space. Proportional allocation falls short because it assumes returns stay static instead of measuring what each extra foot adds. The same logic applies to e-commerce recommendation slots, call time across business accounts and advertising spend across channels. The source gives the space as 15 feet in one place and 1,000 square feet in another; the 15-foot reading is used here.

## How the pieces connect

Lift finds what sells together and Solver turns that into a layout. RFM finds who is worth contacting and ROI checks that contact pays. Response curves show that effort and space have diminishing returns, so the rule for both calls and shelf feet is the same: move resources from low marginal return to high until the returns are equal, and stop where marginal return meets marginal cost. Then keep measuring and update the models. The next week, forecasting, supplies the estimates of future sales on which such allocations depend.

## Common mistakes

- Reading high confidence or high volume as affinity, or high lift as cause or profit.
- Placing every high-lift pair side by side by hand.
- Scoring customers on one RFM measure, or treating two customers in the same band as equal.
- Maximising reach or response rate while ROI is negative.
- Splitting calls or space equally, or in proportion to current profit.
- Expecting double the effort to double sales.
- Maximising unit sales and ignoring margin and call cost.
- Forecasting from a curve whose parameters do not reproduce the data.

## Quick recall

**Q:** Meat and vegetables lift from the receipts example? **A:** 200 / 120 = 1.67; filter lift above 1.5 and support above 2%.
**Q:** RFM code 555 against 111? **A:** Champion against dormant; allocate spend by tier.
**Q:** ROI with \$2,500 revenue and \$3,000 cost? **A:** -16.7%.
**Q:** Shifting 100 calls from B (10 per call) to A (50 per call)? **A:** +4,000 net units.
**Q:** Solver call split and profit? **A:** 150 / 300 / 350 / 200; \$4,975 to \$6,800.
**Q:** Shelf rule and result? **A:** Stop where marginal response equals marginal cost; 6-6-3 ft gives \$9,650.

## One-line summary

Week 9 pairs basket lift and RFM targeting with response curves and marginal optimisation so that sales calls and shelf feet flow to the highest incremental profit until returns balance across products.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-O-L-V-E-R** (resource allocation)
- **S**upport, confidence and **L**ift: market basket rules (lift above 1 means real affinity, not coincidence)
- **O**ptimise layout: high-affinity pairs adjacent, using Solver
- **L**everage RFM: recency, frequency, monetary value to target direct mail
- **V**alidate response curves: power (diminishing returns) against ADBUDG (threshold and ceiling)
- **E**qualise marginal returns: move calls or space until the last unit earns the same everywhere
- **R**espect constraints: call and space caps, each item placed once

### Catchy Acronyms & Visual Hooks

| Concept | Mnemonic / Hook | Quick meaning |
| --- | --- | --- |
| Market basket | **S-C-L** ("See Combo Lift") | **S**upport (how often), **C**onfidence ($P(B \mid A)$), **L**ift (above 1 is a real boost) |
| Customer scoring | **R-F-M** ("Recent, Frequent, Money") | **R**ecency, **F**requency, **M**onetary |
| Response curves | Power = simple flattening; ADBUDG = S-curve | Power flattens from the start; ADBUDG has a threshold and a ceiling |
| Solver trio | **O-V-C** ("Objective, Variables, Constraints") | What to maximise, which cells change, what limits apply |
