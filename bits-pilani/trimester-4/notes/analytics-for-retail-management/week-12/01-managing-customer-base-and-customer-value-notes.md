# Week 12: Managing Customer Base and Customer Value

> BITS Pilani study notes. For enrolled learners' personal study only.

## Where this fits

Imagine a retailer with 10,000 active customers that sends every one of them the same discount, stocks the same range everywhere and runs the same advertising. Conversion is poor, marketing money is wasted and stock sits in the wrong places, because the customers are not alike. Some buy often in small baskets, some buy rarely but spend heavily, and some respond only to seasonal offers.

This week answers three questions about that customer base: who are these customers and which groups do they form, what is each customer worth over the whole relationship, and how risky or uncertain is that worth. Week 11 priced products and managed markdowns; this week turns to the people who buy at those prices. It also sets up Week 13, where customer value, loyalty and acquisition cost become inputs to the value of the whole retailer.

## What you will learn

- Describe a customer with five kinds of data and explain why profiling is not the same as segmentation.
- Use conjoint analysis to recover what customers value from the trade-offs they make, including the soap example.
- Group customers by preference with K-means clustering and turn the groups into actions.
- Calculate customer lifetime value (CLV) with the loyalty-adjusted multiplier.
- Describe how Monte Carlo simulation and Markov chains replace one value estimate with a distribution.
- Score churn with an activity probability instead of a yes-or-no cut-off, and use it to direct spending.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Customer profile | One row of data per customer built from five kinds of information | Age, income, visits per year, favoured category, response to promotions |
| Segmentation | Dividing customers into groups of similar customers that can be treated differently | Price-focused, premium-seeking, balanced |
| Attribute and level | An attribute is a product feature; levels are its possible values | Price is the attribute; ₹15 and ₹20 are its levels |
| Conjoint analysis | A method that asks customers to rank complete products, then works out how much each feature is worth to them | Ranking 16 soaps |
| Part-worth utility | The rating points a feature level adds compared with a baseline level | Shea butter adds 1.8375 points |
| Centroid | The average profile of all customers in a cluster | The mean preference weights of the price-focused group |
| K-means | A method that assigns each customer to the nearest of K centroids and moves the centroids until the total distance is small | Three clusters of grocery shoppers |
| Loyalty rate $r$ | Share of customers who are still customers next period | 80% |
| Churn rate | Share of customers lost; equals 1 minus the loyalty rate | 20% |
| Discount rate $d$ | The rate used to turn future money into today's money | 10% |
| Customer lifetime value (CLV) | Present value of all the profit a customer is expected to bring | \$1,100 |
| Monte Carlo simulation | Running a model thousands of times with random inputs to see the spread of outcomes | 10,000 simulated customers |
| Markov chain | A model of moving between states where the next state depends only on the current one | Recent, less recent, inactive |
| Recency and frequency | Time since the last purchase, and number of purchases so far | 15 weeks silent, twice a month for a year |
| Activity probability | The estimated chance, from 0% to 100%, that a customer is still active | 65% |

## Part 1: Who are the customers and which groups do they form?

### Step 1: Build a profile

Treating 10,000 customers alike hides who they are, so the first job is to describe them. A customer profile gathers raw data from every touchpoint into one structured record. It uses five kinds of information.

| Dimension | What it tells you | Examples |
| --- | --- | --- |
| Demographic | Who the person is | Age, income, occupation |
| Psychographic | What they care about | Values, lifestyle, brand affinity |
| Purchase behaviour | What they actually do | Order frequency, recency, average basket size |
| Preferences | What they favour | Product attributes, styles, categories |
| Response | How they react to marketing | Promotions, price changes, channels |

Mathematically, the profile of customer $i$ stacks one vector from each space: $(d_i, p_i, b_i, x_i, r_i)$ for demographic, psychographic, behaviour, preference and response data. Collecting all five gives the best predictive accuracy, but they cost different amounts. Till and demographic data are cheap. Psychographic and preference data need surveys, so the depth of data should match the decision being made.

Arrange four customers in a table and patterns appear. Customers A and C are younger, with moderate income, frequent visits, small baskets and a taste for casual wear. Customer B is middle-aged with higher income, medium frequency and higher spend. Customer D is older, has the highest income, buys rarely and spends the most per transaction. Across the course data set, purchase frequency ran from 2 to 24 transactions a year. Four customers already show three patterns: frequent small spenders, a mid-spend regular and a rare big spender.

Profiling and segmentation are different steps. Profiling is descriptive: it looks at the whole base and shows how customers vary. Segmentation is the operational step that partitions customers into groups of similar customers that can be acted on. Profiling is the input; segmentation is the output. Online platforms keep updating each customer's profile as the customer browses and buys, and that live profile feeds recommendations, dynamic prices and tailored offers.

A profile says what customers look like, but not what they trade off when they choose. The next section handles that.

### Step 2: Find what customers value with conjoint analysis

Why not just ask? When asked directly, customers say every feature is essential: top quality, fast delivery, long warranty and a low price all at once. These stated preferences collapse once a budget applies. Conjoint analysis measures revealed preferences instead. It shows customers complete product profiles and asks them to rank them, so they must give up something to get something, and the size of each trade-off is then worked out.

The method has a fixed order:

1. Define attributes (general features such as brand, price, type) and levels (specific values such as \$2 or \$4). They should be clear and not overlap.
2. Combine levels into hypothetical product profiles.
3. Collect each customer's ranking or rating of the profiles.
4. Convert levels to dummy variables: a 1-or-0 indicator for each level. An attribute with $L$ levels needs $L-1$ dummies, because the left-out level is the baseline that scores 0.
5. Run a regression for each customer, with the rating as the outcome and the dummies as predictors. Each coefficient is the size and direction of one level's effect on preference.
6. Cluster the coefficient rows to find segments.

```mermaid
flowchart TB
  P[Product profiles] --> R[Customer rankings]
  R --> REG[Regression per customer]
  REG --> CL[Cluster coefficient vectors]
  CL --> S[Segment strategy]
```

In a soda example, customer A has a price coefficient of -2.0 (very sensitive to price) and customer B has -0.5 on price and +2.4 on brand. The two customers want different things, and the coefficients show exactly how.

**Worked example: the soap data.** A category manager tests four soap attributes with two levels each: colour (pink or white), price (₹15 or ₹20), fragrance (floral or citrus) and core ingredient (shea butter or cocoa butter). Four attributes with two levels give $2^4 = 16$ possible soaps, and each one was rated on a 1 to 10 scale. Pink, ₹15, floral, shea butter (P01) scored 8.8; white, ₹20, citrus, cocoa butter (P16) scored 2.7. In Excel the ratings are the Y range and the four dummy columns the X range of the Regression tool in the Data Analysis add-in. The baseline soap is white, ₹20, citrus, cocoa.

The result had $R^2 = 0.992$, so the four features explain over 99% of the variation in ratings, with all p-values below 0.05.

| Coefficient | Value | Meaning |
| --- | --- | --- |
| Intercept | 2.5938 | Expected rating of the baseline soap |
| Pink instead of white | +1.3125 | Points added by colour |
| ₹15 instead of ₹20 | +2.7625 | Points added by the lower price |
| Floral instead of citrus | +0.6125 | Points added by fragrance |
| Shea instead of cocoa butter | +1.8375 | Points added by ingredient |

Each coefficient is a part-worth utility. The rating is the customer's whole-product reaction; the regression splits it into points for each feature, much as a prism splits white light.

Check the fit. The predicted rating of the pink, ₹15, floral, shea soap is $2.5938 + 1.3125 + 2.7625 + 0.6125 + 1.8375 = 9.12$, against an actual 8.8. The baseline soap is predicted at 2.5938 against an actual 2.7. Small gaps remain because least squares fits one additive line to all 16 rows and does not force each row to match exactly.

To compare features, use the utility swing: the highest part-worth minus the lowest within an attribute. Because the baseline is 0, each swing equals its coefficient.

$$\text{relative importance} = \frac{\text{swing of the attribute}}{\text{total swing}}$$

| Attribute | Swing | Importance |
| --- | --- | --- |
| Colour | 1.3125 | $1.3125 / 6.525 = 20.11\%$ |
| Price | 2.7625 | $2.7625 / 6.525 = 42.34\%$ |
| Fragrance | 0.6125 | $0.6125 / 6.525 = 9.39\%$ |
| Core ingredient | 1.8375 | $1.8375 / 6.525 = 28.16\%$ |
| Total | 6.525 | 100% |

Price is the biggest driver. Now use it for a decision. The manager asks whether to upgrade to shea butter and charge ₹20 instead of ₹15. Shea adds 1.8375 points; the price rise costs 2.7625 points. The net is $1.8375 - 2.7625 = -0.925$ points. Shoppers like shea butter but will not gladly pay ₹20 when ₹15 is the benchmark. The manager should look at cost efficiency, an intermediate price or a targeted segment, rather than assume a premium ingredient brings pricing power.

Three assumptions sit behind this: utility is additive (pink together with floral adds no extra synergy), the design is balanced (all 16 combinations appear equally, so the dummies are uncorrelated) and price is treated as a shift between two levels rather than a slope. The model is also compensatory, so a big price cut can offset a weaker scent. Importance depends on the levels tested: widen the price gap and price takes a larger share.

Conjoint segmentation beats two common alternatives. Demographic segments mix customers with opposite tastes, and direct surveys get "everything matters" answers. Conjoint groups customers by preference weights, which the course reports keep a 70 to 85% correlation with actual purchase decisions. It needs no special software: Excel, Python or R are enough.

We now have one preference vector (a row of coefficients) per customer. The next step groups customers whose rows are similar.

### Step 3: Group customers with K-means clustering

Picture a preference space in which each customer is a point. One axis can be price sensitivity and another brand loyalty. Two customers close together have similar preferences, and the straight-line distance between them measures how different they are. Between customers $i$ and $j$, with preference coefficients $\beta$ on each attribute $k$, the Euclidean distance is:

$$d_{ij} = \sqrt{\sum_k (\beta_{ik} - \beta_{jk})^2}$$

**Worked example: three customers.** Customer A has coefficients (price, brand, features) of (-0.8, 0.2, 0.1) and customer B has (-0.7, 0.3, 0.2).

1. Differences: $0.1$, $0.1$, $0.1$.
2. Squares: $0.01 + 0.01 + 0.01 = 0.03$.
3. Distance: $\sqrt{0.03} \approx 0.17$.

The distances from A to C and from B to C are 0.9 and 0.67 as given. Both are far larger than 0.17, so A and B join one cluster (price-focused) and C forms another (high brand and feature weight, weak price sensitivity). A distance of 0.7 between A and B would make B closer to C and break the grouping, so 0.17 is the figure that fits.

K-means repeats two moves. It assigns every point to the nearest centroid, then moves each centroid to the mean of its points, until the total distance stops improving. The boundaries come from distance rules, not from a manager's opinion. The full pipeline is: ingest transaction logs, fit a regression for each customer, compute distances, run K-means, read each cluster's centroid (its mean coefficients), then label and act.

| Segment | What it values | Action |
| --- | --- | --- |
| Price-focused | Price sensitivity dominates | Discount promotions and value messaging |
| Premium seekers | High brand and feature weights, low price sensitivity | Prestige branding, exclusive features, premium prices |
| Balanced buyers | Equal weight on every attribute | Mid-tier pricing, messages on quality and overall value |

Clustering on preferences beats clustering on demographics. An age band of 25 to 35 mixes every taste, whereas a budget-conscious student and a retired bargain hunter can share high price sensitivity and fall in the same cluster, so one campaign serves both.

**Worked example: K-means in Excel.** A grocery retailer groups 12 customers (C01 to C12) by monthly spend (₹1,200 to ₹9,200) and monthly visits (2 to 6).

1. Rescale both variables to a 0 to 1 scale with min-max normalisation, $(x - \min) / (\max - \min)$. Without it rupees would swamp visits in the distances.
2. Set starting centroids for $k = 3$: (0.15, 0.15), (0.45, 0.85) and (0.85, 0.20). The data show, at a glance, a low spend and visits group, a more spend and more visits group, and a high spend, few visits group.
3. For each customer compute the distance to each centroid with `SQRT(SUMXMY2(point, centroid))` and assign the nearest with `MATCH(MIN(...), ..., 0)`.
4. Run Solver to minimise the total minimum distance by changing the centroid cells (each between 0 and 1) with the Evolutionary method, because MIN and MATCH change in steps. The total distance falls from about 1.477 to 0.783, and the assignments do not change, which supports three clusters.
5. Profile each cluster on the raw data with `COUNTIF`, `AVERAGEIF` and `SUMIF`.

"Cannot improve the current solution" is a normal stopping message, not an error. The three segments are light or occasional buyers (reward on the fourth monthly visit), frequent top-up buyers (fresh dairy, daily essentials, basket add-ons) and bulk or stock-up shoppers, C09 to C12 (larger packs, staple combos, value bundles).

Part 1 told us who the customers are and which groups they form. It did not say what a customer is worth, which is Part 2.

## Part 2: What is a customer worth, and how sure are we?

### Step 4: Customer lifetime value

Suppose a new buyer's first order earns ₹500 of profit. The ledger closes that entry. But if the same customer returns each month for eight months at ₹500 a visit, the relationship is worth ₹4,000. Judging acquisition on the first sale alone treats a relationship as a one-off event.

CLV answers three questions: how much can be spent to acquire a customer, which segments deserve premium resources, and how much to spend on loyalty programmes. A simple version, profit per period times expected periods, assumes customers never leave and ignores the time value of money. A realistic version applies two filters to each future period:

- A loyalty gate. Only a share $r$ of customers stay each period, so expected profit shrinks by $r$ each period.
- A discount filter. Money received later is worth less today, so profit is divided by $(1+d)$ each period.

Adding up this infinite series of shrinking amounts gives one ratio, the multiplier. With profit per period $m$, loyalty rate $r$ and discount rate $d$:

$$\text{multiplier} = \frac{1+d}{1+d-r}, \qquad \text{CLV} = m \times \text{multiplier}$$

**Worked example: a software subscription.** Profit is \$300 a year, loyalty 80% and the discount rate 10%.

1. Multiplier: $1.10 / (1.10 - 0.80) = 1.10 / 0.30 = 3.67$.
2. CLV: $300 \times 3.67 = \$1{,}100$.

Check it period by period. Year 1 is \$300. Year 2 is $300 \times 0.8 = 240$, discounted once: $240 / 1.10 = \$218$. Year 3 is $300 \times 0.8^2 = 192$, discounted twice: $192 / 1.10^2 = \$158.7$. Each term is the one before multiplied by $0.8 / 1.1 = 0.727$, so the series sums to $300 / (1 - 0.727) = \$1{,}100$, matching the multiplier. So up to \$1,100 can be spent on acquiring this customer and the firm still breaks even.

CLV is very sensitive to loyalty:

| Loyalty rate | Calculation | Multiplier |
| --- | --- | --- |
| 70% | $1.10 / 0.40$ | 2.75 |
| 80% | $1.10 / 0.30$ | 3.67 |
| 90% | $1.10 / 0.20$ | 5.50 |

Each 10-point gain in loyalty adds more than the one before, so value grows faster than loyalty. That drives three decisions:

- Channel choice. If search customers have a CLV of \$800 and social customers \$500, moving budget to search improves efficiency without raising total spend.
- Loyalty programmes. A telecom company spent \$50 a user a year to lift annual loyalty from 95% to 97%. The course reports CLV rising by over \$200, a return of about 4 to 1 (the profit and discount rate are not given, so this cannot be rebuilt).
- Upkeep. Loyalty, margins and discount rates change, so they must be recalculated regularly.

CLV gives one number per customer. A single number hides how much customers differ, which is what simulation addresses.

### Step 5: Value under uncertainty with Monte Carlo and Markov chains

A statement such as "this customer is worth exactly \$500" implies certainty. In fact purchase frequency changes month to month, loyalty is a probability and profit moves with the product mix. Over three months one customer may build \$800 of value while another leaves at once and costs the acquisition spend. Multiplying fixed averages hides that risk. A better question is what the whole distribution of values looks like and how likely each outcome is.

Monte Carlo simulation answers it in four steps:

1. Define the problem and the uncertain inputs.
2. Give each input a distribution: Bernoulli for yes-or-no events (buy or leave), uniform for equal likelihood across a range (a discount rate), normal for values around an average (profit per order).
3. Run thousands of trials, drawing random values each time.
4. Read the output: mean, percentiles, chance of a loss.

One run is one possible future. With 10 runs the distribution is erratic; with 1,000 the main pattern appears; at 10,000 it converges, so the mean, median and tail risk are stable.

Customers also move through lifecycle stages, which a Markov chain models. Take three states: recent purchaser, less recent purchaser and inactive. A table of transition probabilities gives the chance of moving between states. The memoryless property says the next state depends only on the current state, not on history. From the recent state the example gives 60% stay recent, 30% become less recent and 10% become inactive. In a simulated period the model draws a uniform random number between 0 and 1, compares it with the cumulative probabilities, moves the customer to the matching state and adds profit if a purchase occurs.

**Worked example: is a \$50 acquisition worth it?** A retailer spends \$50 to win a customer. There is a 75% chance of a first purchase earning \$40. If the customer buys, there is a 65% chance of a second purchase earning \$35. No first purchase means no further revenue. A draw below the threshold means a purchase.

- Run 1: draw 0.85 is above 0.75, so no purchase. Net value is -\$50.
- Run 2: draws 0.45 (below 0.75) and 0.60 (below 0.65) give two purchases. Net value is $-50 + 40 + 35 = +\$25$.

The exact outcomes of the model as described are:

| Outcome | Probability | Net value |
| --- | --- | --- |
| No purchase | 25% | -\$50 |
| One purchase | $0.75 \times 0.35 = 26.25\%$ | $-50 + 40 = -\$10$ |
| Two purchases | $0.75 \times 0.65 = 48.75\%$ | +\$25 |

Expected value: $0.25(-50) + 0.2625(-10) + 0.4875(25) = -12.50 - 2.625 + 12.1875 = -\$2.94$. The median is -\$10 and only 48.75% of acquired customers end positive. Thousands of simulated runs would converge on these figures. (The course reports an average of \$18.50, a median of \$25 and a 75% chance of a positive value; these do not follow from the stated inputs. The method is what matters.)

Now test a strategy: a \$2 follow-up in period 2 lifts the repurchase chance from 65% to 80%. The \$2 is spent on every customer who bought in period 1. The outcomes become -\$50 (25%), $-50 + 40 - 2 = -\$12$ (15%, buys once) and $-50 + 40 - 2 + 35 = +\$23$ (60%, buys twice). Expected value: $-12.50 - 1.80 + 13.80 = -\$0.50$, a gain of \$2.44 over -\$2.94. The simulation shows both the upside and the downside before money is committed.

Simulation values the whole customer, but it assumes we know who is still a customer. The last step deals with that.

### Step 6: Churn and activity probability

In retail, customers rarely announce they are leaving. Suppose 1,000 buyers were active last year and 400 have made no repeat purchase. Have all 400 gone? Some have, and others are between normal buying cycles. Treating them alike wastes marketing money and distorts revenue projections.

For the whole base, health is measured by the loyalty rate and the churn rate, and since the two split the base completely:

$$\text{churn rate} = 1 - \text{loyalty rate}$$

A 60% loyalty rate means 40% churn. For single customers, a common rule is "silent for 12 weeks means churned". That creates a cliff: a customer at 11 weeks counts as active and one at 12 weeks is written off, which does not match real behaviour. A better approach gives each customer an activity probability.

Two measures come from the transaction log. Recency is the time since the last purchase; it rises each silent day and resets to zero at each purchase, like a light that dims until a purchase switches it back on. Frequency is the number of past purchases, a measure of habit. Together they sort customers:

| | High frequency | Low frequency |
| --- | --- | --- |
| Short gap | Engaged and loyal | New and untested |
| Long gap | At risk, in decline | Likely churner |

High frequency cushions a long silence. A customer who bought twice a month for a year and has been silent for 15 weeks would be called churned by the 12-week rule, yet the history gives a 65% activity probability.

Probability then converts to money:

$$\text{expected value} = \text{potential value} \times \text{activity probability}$$

A customer with \$500 of potential value and an 80% probability has an expected value of $500 \times 0.80 = \$400$; at 30% it is $500 \times 0.30 = \$150$. Grouping customers by probability directs the spending:

| Activity probability | Action |
| --- | --- |
| Above 70% | Standard, low-cost marketing |
| 30% to 70% | Intensive re-engagement, because recovery is likely |
| Below 30% | Automated win-back offer, only if the value exceeds the cost |

Churn analysis also diagnoses the whole base. If churn rises from 35% to 42% while purchase frequency stays stable, the recency distribution has shifted, which points to competition or friction in the buying interval rather than falling loyalty. The work is a loop: transactions give recency and frequency, these give activity probability, probability decides the intervention, and monitoring after the campaign recalculates the probabilities and the lifetime value forecasts.

```mermaid
flowchart LR
  T[Transactions] --> RF[Recency and frequency]
  RF --> A[Activity probability]
  A --> EV[Expected value]
  EV --> M[Marketing spend]
  M --> T
```

## How the pieces connect

The six steps form one chain. A profile describes the base. Conjoint turns each customer into a row of preference weights. K-means groups those rows into segments with distinct actions. CLV puts a money value on a typical customer in each segment, using loyalty and discounting. Monte Carlo and Markov chains show how uncertain that value is. Activity probability keeps the base honest by weighting value by the chance a customer is still there. Week 13 takes the loyalty rate, acquisition cost and customer counts from this chain and uses them to value the retailer itself.

## Common mistakes

- Treating profiling as segmentation: profile first, then cluster.
- Surveying "what matters" instead of using trade-offs.
- Reading attribute importance without remembering it depends on the levels tested.
- Clustering raw variables without normalising, so one variable swamps the other.
- Segmenting by demographics alone when preference clusters cut across them.
- Capping acquisition spend on first-order margin instead of CLV.
- Leaving out churn or the time value of money in CLV.
- Quoting one CLV as certain.
- Labelling customers churned at a fixed number of weeks.

## Quick recall

**Q: Why use conjoint instead of a survey?** Surveys give stated preferences that collapse under budgets; rankings of complete profiles reveal trade-offs.

**Q: How are importance and swing related?** Importance is a feature's swing divided by the total swing.

**Q: What is the multiplier for $r = 0.8$, $d = 0.1$?** $1.10 / 0.30 = 3.67$, so \$300 a year gives \$1,100.

**Q: What does a Markov chain assume?** The next state depends only on the current one.

**Q: What is expected value for \$500 potential at 30% activity?** \$150.

## One-line summary

Profile and group customers by what they value, value each with a loyalty- and discount-adjusted lifetime figure, show the risk with simulation, and weight everything by the chance the customer is still active.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C-U-S-T-O-M-E-R**
- **C**onjoint analysis: part-worth utilities from trade-offs, not from asking.
- **U**nderstand clusters: K-means groups customers by preference distance (normalise first).
- **S**imulate: Monte Carlo gives a distribution, not a single number.
- **T**rack lifetime value: $m \times (1+d)/(1+d-r)$.
- **O**bserve recency and frequency: they drive activity probability.
- **M**arkov states: recent, less recent, inactive; the next state depends only on the current one.
- **E**xpected value: potential value times activity probability.
- **R**etain: small loyalty gains give large CLV gains (multiplier 2.75, 3.67, 5.50).

### Catchy hooks

| Concept | Hook | Quick meaning |
| --- | --- | --- |
| Dummy variables | $L$ levels, $L-1$ dummies | The left-out level is the baseline at 0 |
| K-means preparation | Normalise, pick K, cluster | Put variables on the same scale before measuring distance |
| CLV | Gate, then filter | Loyalty gate shrinks profit; discount filter shrinks its value |
| Churn | Dimming light | Recency rises with silence and resets at each purchase |
| Simulation runs | 10, 1,000, 10,000 | Erratic, patterned, converged |
