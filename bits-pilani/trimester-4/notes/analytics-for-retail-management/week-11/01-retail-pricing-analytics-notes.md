# Week 11: Retail Pricing Analytics

> BITS Pilani study notes. For enrolled learners' personal study only.

## Where this fits

Week 10 (forecasting sales) showed how to estimate how many units a retailer will sell, including how a causal model such as regression links sales to price. This week pushes that idea to its natural end: if you can describe how demand responds to price, you can ask which price earns the most profit. That is the central question of retail pricing analytics. Most customers do not share one willingness to pay (the most they will pay), so a single fixed price leaves value on the table, and limited stock forces further choices such as bundling, timed price changes and markdowns.

The running thread is one product with a unit cost of ₹50 and a linear demand curve. We first learn to describe its demand (Part 1), then find its best price by hand and with Excel Solver, and scale it to a catalogue (Part 2). Part 3 asks how to raise what customers will pay without simply moving one price: bundles, price skimming and visual merchandising. Part 4 deals with the time and risk side: uncertain demand, protection limits and markdowns. Week 12 (customer base and customer value) then shifts from the price of a product to the value of the customer.

## What you will learn

- Fit linear and power demand curves and read price elasticity.
- Explain why profit, not revenue or volume, peaks at an interior price, and find that price with algebra and Excel Solver.
- Judge bundles, price skimming and display changes by profit, not by discount size.
- Use scenarios and probabilities to choose a protection limit under uncertain demand.
- Explain why staged markdowns beat a single cut.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Demand curve | Units sold at each price, $Q = D(P)$ | $Q = 1{,}000 - 4P$ |
| Price elasticity | % change in units divided by % change in price | Above 1 elastic, below 1 inelastic |
| Contribution margin | (Price - unit cost) x units sold; profit before fixed cost | (105 - 50) x 825 = ₹45,375 |
| Solver | Excel tool that changes a cell to maximise a target | Change price to maximise profit |
| SolverTable | Add-in that repeats Solver for many products | Price 500 items in one run |
| Pure / mixed bundle | Sold only as a package / sold alone or as a package | Phone plus case |
| Cannibalisation | A new offer takes sales that would have happened anyway | Bundle discount to people who already buy both |
| Price skimming | High launch price, then planned cuts | ₹ price steps down every six months |
| Anchor price | A reference price that frames another price | ₹12,000 jacket next to a ₹7,500 jacket |
| Protection limit | Stock kept back for later, higher-paying buyers | 100 of 300 units |
| Booking limit | Stock open to early buyers | 200 of 300 units |
| Markdown | Planned price cut to clear stock | Winter coats in January |

## Part 1: Describing how demand responds to price

### The demand curve and elasticity

A retailer deciding between ₹50 and ₹80 for a product faces a trade-off. A higher price earns more per unit but loses customers; a lower price wins volume but shrinks the margin. Without a prediction of customer response, pricing is guesswork. A **demand curve** gives that prediction: $Q = D(P)$. Price $P$ is the decision, and the function returns the volume expected at that price. It slopes downward because higher prices weaken the incentive to buy.

A linear example, $Q = 1{,}000 - 20P$ (the lecture prints the slope as 0.20, but its four data points fit 20):

| Price | Units |
| --- | --- |
| ₹10 | 800 |
| ₹20 | 600 |
| ₹30 | 400 |
| ₹40 | 200 |

Each ₹10 rise loses 200 units. **Price elasticity** measures how sensitive demand is:

$$\text{Elasticity} = \frac{\%\Delta Q}{\%\Delta P}$$

Above 1, demand is elastic: customers are sensitive, and a price cut raises total revenue because the volume gained outweighs the lower price. Below 1, demand is inelastic: volume barely falls, so a price rise lifts revenue. On a straight line, elasticity changes from point to point. Here, using $|E| = bP/Q$ with $b = 20$: at ₹10, $20 \times 10 / 800 = 0.25$; at ₹40, $20 \times 40 / 200 = 4$. So the same line is inelastic at the cheap end and elastic at the dear end.

### Two forms of demand curve

In the linear form $Q = a - bP$, $a$ is demand at a price of zero and $b$ is the units lost per ₹1 rise. It is easy to fit, but because elasticity shifts along the line, it is a reliable local model near today's price and risky for extreme prices (it can even predict negative demand).

When elasticity should stay constant over a wide range, use the power form $Q = A \times P^{E}$, where the exponent $E$ is the elasticity. A 2% price rise then always causes the same percentage fall in demand at any price level, and the curve never reaches zero.

| | Linear | Power |
| --- | --- | --- |
| Elasticity | Changes along the line | Constant |
| Extremes | Can go negative | Never reaches zero |
| Fitting | Regression or two points | Log transform or solver |
| Best for | Small tactical moves | Major price restructures |

Worked examples of fitting each:

**Linear from two points.** 800 units at ₹50 and 600 at ₹100.
1. Slope: $(600 - 800)/(100 - 50) = -200/50 = -4$.
2. Intercept: $800 + 4 \times 50 = 1{,}000$.
3. Equation: $Q = 1{,}000 - 4P$. Forecast at ₹70: $1{,}000 - 280 = 720$ units. In Excel, plot a scatter and add a linear trendline to see the same equation.

**Power from one point and an elasticity.** Price ₹100, demand 500, elasticity 2, so $Q = A \times P^{-2}$. Use Goal Seek on a trial $A$ until demand is 500 at ₹100: $A = 500 \times 100^2 = 5{,}000{,}000$, so $Q = 5{,}000{,}000 \times P^{-2}$.

### A warning before moving on

If sales fall after a price rise, price may not be the only cause. Competitors may have cut prices, the season may have turned, or marketing may have dropped. Correlation is not causation. Control for outside factors with multivariable regression or controlled market tests, or the curve will give biased advice.

A demand curve also only predicts volume. It does not say which price to choose. For that we need cost, which is Part 2.

## Part 2: Finding the best price

### Why revenue is the wrong target

Profit before fixed cost is the contribution margin: revenue minus variable cost, or $(P - C) \times Q$. Price appears twice, once in the margin per unit and once in the demand, so raising it helps one factor and hurts the other.

Take the running example. Five alternative prices for one product (not five products), unit cost ₹50, and demand falls 150 units for every ₹10 rise:

| Price | Demand | Revenue | Profit = (P - 50) x Q |
| --- | --- | --- | --- |
| ₹80 | 1,200 | 96,000 | 30 x 1,200 = 36,000 |
| ₹90 | 1,050 | 94,500 | 40 x 1,050 = 42,000 |
| ₹100 | 900 | 90,000 | 50 x 900 = 45,000 |
| ₹110 | 750 | 82,500 | 60 x 750 = 45,000 |
| ₹120 | 600 | 72,000 | 70 x 600 = 42,000 |

Revenue is highest at ₹80, but profit is highest at ₹100 and ₹110. Profits in different rows are alternatives, so they are compared, not summed. (The lecture's opening sentence mentions a ₹30 unit cost with ₹30,000 at ₹120; the table only fits a ₹50 cost, which gives ₹42,000 at ₹120.) Profit rises as the price climbs, peaks, then falls as lost demand outweighs the extra margin.

### The profit curve is an inverted U

With $Q = a - bP$, profit is $(P - C)(a - bP)$. Expanding: $aP - bP^2 - aC + bCP$, i.e.

$$\text{Profit} = -bP^2 + (a + bC)P - aC$$

The leading coefficient is negative, so the graph is an inverted parabola with one maximum, at the vertex:

$$P^* = \frac{a + bC}{2b}$$

Fit the five points: the slope is -15 and the intercept 2,400 (Excel `SLOPE`, `INTERCEPT`; `RSQ` gives 1, a perfect fit that is rare in real data), so $Q = 2{,}400 - 15P$. Check: at ₹95, $2{,}400 - 1{,}425 = 975$ units. Profit with $C = 50$:

$$(P - 50)(2{,}400 - 15P) = -15P^2 + 3{,}150P - 120{,}000$$

Vertex: $P^* = (2{,}400 + 15 \times 50)/(2 \times 15) = 3{,}150/30 = ₹105$. That sits midway between ₹100 and ₹110, which both earn ₹45,000, as symmetry predicts.

A second, smaller example from the lecture: $Q = 18 - 2.4P$ (in hundreds), $C = 2$. Profit $= (P - 2)(18 - 2.4P) = -2.4P^2 + 22.8P - 36$. Vertex $= 22.8/4.8 = 4.75$, which is ₹475 (price in hundreds of rupees).

### Letting Excel Solver do it

With several constraints, solving by hand is impractical. **Solver** needs one objective, one decision cell and constraints.

1. Cells hold price, unit cost (₹50), demand `=MAX(0, 2400 - 15*price)` (so demand never goes negative), revenue, variable cost and profit.
2. Data, Solver: objective = profit cell, Maximum; variable = price.
3. Constraints: price $\geq$ ₹50 (not below unit cost) and price $\leq$ ₹160 (demand is zero there, $2{,}400/15 = 160$). Real limits may also come from competitor prices, minimum margins or policy.
4. Method: GRG Nonlinear, which suits a smooth curve.

Result at ₹105 against the starting ₹80:

| | At ₹105 | At ₹80 |
| --- | --- | --- |
| Demand | 825 | 1,200 |
| Revenue | 86,625 | 96,000 |
| Variable cost | 41,250 | 60,000 |
| Profit | 45,375 | 36,000 |

Profit rises by ₹9,375, or $9{,}375/36{,}000 = 26.04\%$, even though 375 fewer units sell: revenue falls, but variable cost falls by more. Solver's ₹105 lies between the observed prices, so it is more precise than the table.

The answer is optimal only inside the model: it assumes the demand equation, constant unit cost, unchanged competitors and a single-product decision. In the lecture's constrained run (floor ₹80, cap ₹150, minimum margin 20%) Solver settled at ₹117.50 with 15 units and ₹1,312.50 profit, margin 74.5%, so the margin constraint was not binding. These figures recompute with a unit cost of ₹30: $87.50 \times 15 = 1{,}312.50$ and $87.50/117.50 = 74.5\%$. The lecture also says that a 10% rise in baseline demand moves that optimum to ₹122.50 (the demand parameters are not given, so this cannot be rebuilt). Leaders must still test sensitivity, check how competitors might react and check feasibility.

```mermaid
flowchart LR
  D[Fit demand from data] --> P["Profit = (P - C) x Q"]
  P --> S[Solver maximises profit]
  S --> X[Constraints: floor, cap, margin]
```

### From one product to a catalogue: SolverTable

A smart-home department may have hundreds of products, each with its own cost, elasticity and price bounds. Doing 500 Solver runs by hand is slow and error-prone. The objective becomes portfolio profit:

$$\text{Total profit} = \sum_{i=1}^{n} (P_i - C_i) \times Q_i(P_i)$$

Each product gets its own demand model, here quadratic: $Q = a + bP + cP^2$, where $a$ is base demand, $b$ the slope and $c$ the curvature, fitted through that product's observed price and demand points. The profit curve of each product is again an inverted U with its own peak. **SolverTable** loops: take the master pricing template, load a product's parameters, run Solver, record best price and profit, move to the next product. In the example, product A (prices tested at ₹110, ₹130, ₹150; unit cost ₹60) peaks at ₹125 with profit ₹4,500, and the three products together earn ₹10,500. (The printed equation for A and the data for B and C are not legible, so these are quoted as stated, not rebuilt.)

Tailored prices beat a uniform mark-up such as 40%, which ignores how sensitive each item is. If costs rise by 10%, update the unit costs in the input matrix and the whole portfolio is re-optimised at once. Optimal prices are not permanent.

Part 2 assumed one price per product. Part 3 looks at ways to earn more than one price allows.

## Part 3: Capturing more value than one price allows

### Bundle pricing

A shopper buys a ₹30,000 phone but not the ₹1,500 case: ₹31,500 together feels too much. Packaging them at ₹30,999 shows a saving of ₹501 (the lecture prints ₹3,999, but a ₹501 saving implies ₹30,999). Does the discount help the retailer? Only if the bundle adds profit.

Bundling works because segments value items differently. Segment A prizes the phone, segment B the case, and a bundle adds their valuations into one willingness to pay. It also needs complementary products (camera and memory card); substitutes compete for the same need and add no profit.

| Approach | Description | Trade-off |
| --- | --- | --- |
| Separate | Each item priced alone | Maximum choice |
| Pure bundle | Package or nothing | Simple operations, less choice |
| Mixed bundle | Alone or together | Most flexible |

As bundle price rises, purchase probability falls (for example 80% at ₹1,000, 35% at ₹1,600). Then:

$$\text{Expected volume} = N \times \text{purchase probability}, \qquad \text{Profit} = \text{margin} \times \text{expected volume}$$

Small example: price ₹1,500, cost ₹900, margin ₹600; 500 units give $600 \times 500 = ₹3{,}00{,}000$. Too low a price means high volume on a tiny margin; too high means a large margin on negligible volume. Profit against price is again an inverted U.

Worked example, telecom triple play (internet, TV, mobile), delivery cost ₹950, 10,000 potential customers:

| | Option A | Option B |
| --- | --- | --- |
| Price | ₹1,500 | ₹1,800 |
| Purchase rate | 70% | 50% |
| Buyers | 7,000 | 5,000 |
| Margin | 550 | 850 |
| Profit | 550 x 7,000 = ₹3.85 million | 850 x 5,000 = ₹4.25 million |

Option B wins: the higher margin outweighs the lost volume.

A bundle must also beat the separate-sales baseline. Laptop ₹60,000 and mouse ₹2,000, bundle ₹61,000 (a ₹1,000 discount). If 60% of laptop buyers already buy a mouse separately, the discount cuts margin on sales that were happening anyway: cannibalisation, and total profit can fall. Solver can find the best bundle price: objective is total profit, variable is the bundle price, constraints are minimum margin, maximum discount and a competitive price ceiling. Uses: fast-moving goods (cereal with slow-moving juice, to raise basket size and clear stock), software (mixed storage bundles that encourage lower tiers to upgrade), telecoms (broadband, TV and mobile; churn down 2%).

Five checks before launch: (1) complementary fit, (2) demand assumptions backed by data, (3) incremental profit against separate sales, (4) competitive response (avoid price wars), (5) operational feasibility (packing, stock, billing).

### Price skimming

Bundling uses one price for combined goods. Skimming uses different prices for different buyers over time. Suppose a new product has three segments: early adopters pay up to \$400, mainstream buyers \$250, price-sensitive buyers \$100 (one buyer each, for illustration).

| Strategy | Who buys | Revenue |
| --- | --- | --- |
| Single price \$400 | A only | \$400 |
| Single price \$250 | A and B | 2 x 250 = \$500 |
| Single price \$100 | A, B and C | 3 x 100 = \$300 |
| Skimming \$400, \$250, \$100 | All, in turn | 400 + 250 + 100 = \$750 |

The best single price earns \$500; skimming earns \$750, a gain of $750/500 - 1 = 50\%$. At \$250, segment A would have paid \$400, so \$150 of its value goes uncaptured. The schedule: launch at \$400, step to \$250 at month six, \$100 at month twelve. It follows the product life cycle: a high launch price funds early research, a mid price drives growth, a competitive price protects share in maturity. The drops are planned transitions, not emergency discounts. (The lecture says a \$400 price leaves 75% of potential volume unserved; with three equal segments it would be two thirds, but segment sizes are not given.)

Skimming works when six conditions hold: strong differentiation, temporary competitive insulation, high initial willingness to pay, identifiable customer segments, genuine novelty, and flexibility to cut price without brand dilution. Alternatives: penetration pricing (low launch price for volume now and to block rivals, little early margin) and premium pricing (a high price held for ever to protect exclusivity). Skimming sits between them.

Risks: rivals enter fast and shrink the high-margin window; early buyers feel cheated and brand equity suffers; high prices slow adoption, or an overestimated market leaves stock; unplanned cuts signal weakness. Manage them by tracking competitors, announcing planned drops, and rewarding early buyers with perks or features.

### Visual merchandising

Price is never judged in isolation. Two identical products at the same price, one on a dim cluttered shelf and one in a clean lit display with benefits shown, are seen as different values. Customer attention is the bottleneck: a product not noticed cannot be bought. The lecture reports that eye level captures nearly 70% of primary focus and moving an item from knee to eye level can raise sales up to threefold. Prime space for only high-margin items can hide essential destination products, so balance margin drivers against natural paths through the store.

Zones: high-level shelves for margin items, checkout corridors for impulse additions, and cross-merchandising clusters for complements (sauce beside speciality pasta) that cut search effort. An **anchor** makes a price feel reasonable: a ₹12,000 jacket placed prominently beside a ₹7,500 jacket makes ₹7,500 look attractive, depending on prominence, closeness and contrast.

Worked example: a ₹599 speciality coffee, on a low shelf among budget brands, sold poorly. The retailer moved it to eye level, placed a ₹199 budget option below as an anchor, and added warm spotlighting and tasting notes. Unit sales rose 45% over a four-week trial with full margin and no discount; foot traffic stayed stable, which isolates the display as the cause.

Markdown tags should show the original price, new price and saving, but constant discount displays erode brand value and teach customers to wait. Measure sales volume, conversion, inventory turnover and gross margin per display square foot before and after, controlling for season and campaigns. The seven-step pipeline: identify target products and attention patterns; choose placement zones; build the display architecture; add anchors; set baseline metrics; test over a defined period; scale what works.

Parts 2 and 3 assumed demand is known. Part 4 drops that assumption.

## Part 4: Pricing when demand is uncertain and stock ages

### Scenarios and protection limits

Imagine 300 units of seasonal stock. Early customers pay 50 a unit; later customers might pay 80, but may not arrive. Sell everything early and you miss profitable late sales; hold stock back and it may stay unsold, raising holding cost. Instead of one point forecast, model demand as scenarios with probabilities:

| Scenario | Probability | Demand |
| --- | --- | --- |
| Low | 30% | 500 |
| Base | 50% | 800 |
| High | 20% | 1,200 |

Expected demand $= 0.30 \times 500 + 0.50 \times 800 + 0.20 \times 1{,}200 = 150 + 400 + 240 = 790$ units. (The lecture's "20% of 1000" and "70 IBD units" are read as 1,200 and 790.) Expected profit works the same way: each scenario's profit times its probability, summed. This is the objective for comparing policies.

Two limits split the stock: the **protection limit** is capacity reserved for later, higher-value demand, and the **booking limit** is what remains for early, lower-paying customers. Protection limit plus booking limit equals total capacity.

| Strategy | Early | Late (expected) | Total |
| --- | --- | --- | --- |
| A: protect 50 | 10,000 | 1,600 | 11,600 |
| B: protect 100 (booking limit 200) | 10,000 | 3,200 | 13,200 |

B is better: protecting 100 units maximises the expected total even though fewer units go to early buyers. (The lecture calls these totals profit, though they add revenues; the lecture's ₹47,000 expected profit cannot be rebuilt since scenario profits are not given.)

Good revenue management needs neither a perfect forecast nor zero risk: uncertainty is permanent, and a single point forecast hides tail risk and opportunity cost. It is also a dynamic control process. As early sales arrive, watch real demand, update scenario probabilities and adjust the limits.

### Markdown pricing

Stock that is not sold ages. Imagine 1,000 winter coats bought in September at \$50 each and priced at \$150. By January 400 have sold and 600 remain on racks. Carrying costs (storage, tied-up capital, floor space) grow weekly and obsolescence risk rises as the season fades. Wait too long and salvage discounts erase the margin; cut too hard too early and potential profit is lost. A **markdown** is a planned price cut that clears stock while preserving value.

Customers respond differently over the season: early shoppers are price insensitive; later ones are sensitive. Each step down unlocks a deeper segment. Price, demand and inventory are linked: price sets demand speed, which fixes how fast stock runs down. The aim is to step the price down so demand clears all stock just as the season ends.

Revenue is price times demand and ignores what the stock cost. Profit is $(P - C) \times Q$. For the 600 remaining coats the lecture says a single cut to \$100 sells 450 units for \$55,000 profit, while \$120 first and \$100 later sells 550 units for \$71,000, so sequencing earns \$16,000 more. (These profits cannot be rebuilt at a \$50 cost: 450 units at \$100 give only \$22,500, and no split of 550 units can reach \$71,000. They are given as stated.) The principle holds: take the high-willingness shoppers early, then give deeper discounts to the rest. This is skimming in reverse, run on ageing stock.

| Sector | Typical markdown practice |
| --- | --- |
| Fast fashion (Zara) | Frequent, shallow cuts of 10 to 15% |
| Grocery | Steep cuts near expiry date |
| Seasonal retail | Deep cuts after holiday events |

Framework: compare overstock with season remaining, assess elasticity and weekly carrying cost, set a multi-period price sequence, monitor sell-through and adjust.

## How the pieces connect

Part 1 turns price into volume through a demand curve. Part 2 combines that curve with unit cost so profit, not revenue, picks the price, and Solver and SolverTable do the searching for one product or hundreds. Part 3 recognises that one price per product leaves value uncaptured and offers three tools: bundles (combine valuations), skimming (price by segment over time) and displays (raise perceived value without changing price). Part 4 adds uncertainty and time: scenarios and protection limits decide how much to hold back, and markdowns decide how to release ageing stock. In every case the target is expected profit, and every model needs refreshing as demand, costs and competitors move. Week 12 turns from products to customers.

## Common mistakes

- Choosing the price with the highest revenue or volume; maximise $(P - C) \times Q$.
- Reading a sales fall after a price rise as proof price caused it; control for rivals, season and marketing.
- Using a straight-line demand curve far from observed prices.
- Trusting Solver without checking demand assumptions and constraints.
- Applying one fixed mark-up to every product, or treating optimal prices as permanent.
- Assuming a bundle discount is profitable, or ignoring cannibalisation.
- Cutting prices without a plan, or skimming a product rivals can copy immediately.
- Treating displays as decoration with no baseline, or constant discount displays that teach customers to wait.
- Relying on one point forecast of demand instead of scenarios.
- Waiting too long for a salvage markdown, or cutting too hard too early.

## Quick recall

**Q1.** 800 units at ₹50 and 600 at ₹100. Fit a line and forecast at ₹70.
**A.** $Q = 1{,}000 - 4P$; at ₹70, 720 units.

**Q2.** With $Q = 2{,}400 - 15P$ and unit cost ₹50, find profit at ₹105 and say why not ₹80.
**A.** ₹55 x 825 = ₹45,375. ₹80 gives the highest revenue but only ₹36,000 profit.

**Q3.** Why is profit quadratic when demand is linear?
**A.** Price appears twice, in the margin and in demand: $-15P^2 + 3{,}150P - 120{,}000$, an inverted U.

**Q4.** Bundle cost ₹950. ₹1,800 at 50% of 10,000 against ₹1,500 at 70%?
**A.** ₹4.25 million against ₹3.85 million; the higher margin outweighs lost volume.

**Q5.** Segments pay \$400, \$250, \$100. Best single price against skimming?
**A.** \$500 (at \$250) against \$750, a 50% gain.

**Q6.** Scenarios 30% at 500, 50% at 800, 20% at 1,200: expected demand, and what is a protection limit?
**A.** 790 units. Capacity reserved for later, higher-value buyers; with the booking limit it makes up total capacity.

**Q7.** Why do markdown plans aim at profit and why sequence the cuts?
**A.** Revenue ignores the cost of the stock; sequencing takes high-willingness buyers first and gives deeper discounts only to the rest.

## One-line summary

Estimate demand, price for profit rather than revenue, use bundles, skimming and displays to capture value across customer segments, and manage uncertainty and ageing stock with scenarios, protection limits and staged markdowns.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **P-R-I-C-E-S**
- **P**rice elasticity: above 1 elastic (cut price, revenue up); below 1 inelastic (raise price, revenue up)
- **R**evenue is not profit: maximise $(P - C) \times Q$
- **I**ntegrate bundles: they work when segments value items differently and the items complement each other
- **C**apture with skimming: start high for early adopters, then step down on a plan
- **E**xpect uncertainty: scenarios, probabilities and protection limits
- **S**alvage with markdowns: staged cuts clear stock before it ages

### Catchy hooks

| Concept | Hook | Quick meaning |
| --- | --- | --- |
| Elasticity | Elastic = Easy to lose buyers (above 1) | Cut price to raise revenue; inelastic (below 1) raise price |
| Best price | Vertex $P^* = (a + bC)/2b$ | Top of the inverted-U profit curve |
| Skimming vs penetration | Skim = Start high; Penetrate = Price low | Skim for early margin, penetrate for fast share |
| Protection limit | Protect the high payer, cap the early discount | Protection + booking = total capacity |
