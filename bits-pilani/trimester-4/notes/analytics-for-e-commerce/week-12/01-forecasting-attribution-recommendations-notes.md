# Week 12: Forecasting, Attribution, and Recommendations

## Where this fits
Weeks 1 to 11 mostly looked backwards: what happened in the funnel, which customers stayed, where operations broke. This week turns to what comes next, and it does so through three connected questions that an online store has to answer to run itself. First, how much will customers buy, and when? That is **forecasting** and **seasonality**, and it feeds the inventory and fulfilment decisions of Week 11. Second, which marketing touches deserve credit for the demand we do get, so we know where to spend? That is **attribution**. Third, once a visitor is on the site, which products should we put in front of them? That is **recommendation**, and with it the wider question of what AI adds to all of the above. Week 13 then asks how an organisation keeps all of these analytics trustworthy over years.

The three ideas share one theme: a decision about the future (an order, a budget, a product slot) should rest on evidence and on a model whose assumptions you can name, not on a gut feeling.

## What you will learn
- State a demand forecast as a range, and test whether a complex model is worth more than a simple average.
- Compute a moving average, and read MAPE (mean absolute percentage error) and bias together.
- Tell a genuine season from a one-off spike, and work backwards from a peak to deadlines for stock, hiring and marketing.
- Split credit for a sale across touches with last-click, first-click, linear and time-decay rules, and pick one for a business.
- Explain collaborative, content-based and hybrid recommenders, including the cold-start problem.
- Describe what AI automates in commerce and why people must stay in charge of high-risk decisions.

## Key terms
| Term | Plain meaning | Example |
| --- | --- | --- |
| Demand forecast | A range of likely future demand, built from past patterns | 900 to 1,100 units next week |
| Moving average | Mean of the last *n* periods | Last 4 weeks averaged |
| MAPE | Average size of the error as a percentage of actual demand | 12% |
| Bias | Average of signed errors; shows a consistent lean | Always 5% too low |
| Forecast value added (FVA) | Accuracy gained over a simple baseline | 10% error down to 8% |
| Seasonality | Demand that repeats at calendar intervals | December peak every year |
| Autocorrelation | A series' correlation with itself shifted by a fixed lag | Near 0.8 at a 12-month lag |
| Lead time | Time between placing an order or starting a task and being ready | 10 weeks from supplier |
| Touchpoint | One interaction on the way to a purchase | An influencer post |
| Attribution model | A rule that shares the credit for a sale across touchpoints | Linear: equal shares |
| Sparsity | Share of empty cells in the user-by-item table | Over 99% empty |
| Cold start | A new item or user with no history | A newly launched tent |
| Human in the loop | People review high-risk automated decisions | Price cuts over 15% |

## Part 1: Forecasting demand and judging the forecast
### Why forecast at all
Every purchase order is a bet on future demand. Imagine a regional manager at a stationery chain who is sure a popular pen will sell double for the four weeks of back-to-school season. Two years of data show a lift of about 40%, concentrated in the first two weeks only. Ordering for a flat double over four weeks gets both the size and the timing wrong, and boxes sit unsold in weeks three and four. (In a similar trail-camera case the source puts the cost of such a mistake at about \$50,000 of excess inventory.)

Forecasting replaces the gut feeling with a four-stage pipeline: past data, then pattern recognition (seasonality, trend, repeating cycles), then a probabilistic forecast, then a decision. The word *probabilistic* matters. A forecast is a range, like a 60% chance of rain, not a single exact number. A range such as 900 to 1,100 units lets you size a safety buffer, because two costly failures pull in opposite directions:

| Failure | Cost |
| --- | --- |
| Over-forecast | Excess stock ties up capital and forces markdowns |
| Under-forecast | Stock-outs, lost sales, unhappy customers |
| Wrong timing | Stock arrives in the wrong weeks |

A forecast feeds many decisions: warehouse staffing (a forecast of 5,000 peak orders a day means hiring 12 temporary workers), procurement schedules, promotion timing and pricing. For slow-moving jackets, if a 25% discount lifts sales by 60%, a planned markdown in week three clears stock at better margins than a panic 50% sale later. Forecasts need not be perfect: if staffing and safety stock are sized for a bounded range such as 4,500 to 5,500 orders, the operation absorbs normal swings without emergency labour.

The last idea in this section keeps the whole effort honest. **Forecast value added (FVA)** asks whether a fancy model beats a simple baseline by more than it costs to build, run and retrain. A machine-learning model with 8% error against a simple method's 10% gains only 2 points; if that does not pay for its upkeep, the simple method is the better business decision.

That tells us why to forecast and how to judge it, but not which methods to start with. That is next.

### Simple methods
Take a bookstore whose weekly demand for one title was 100, 110, 95 and 105 units. The wiggle between 95 and 110 is random noise. Averaging recent weeks cancels individual anomalies and reveals the underlying level.

- **Naive forecast:** next week equals this week, so 105. It is instant but chases the noise.
- **Simple moving average:** $F(t+1) = \dfrac{\text{sum of the last } n \text{ values}}{n}$. With $n=4$: $(100 + 110 + 95 + 105) \div 4 = 410 \div 4 = 102.5$ units for week 5. Every week in the window counts equally, so week 1 matters as much as week 4.
- **Weighted moving average:** give recent weeks more weight, for example 0.5, 0.3 and 0.2 on the last three weeks. (The weight 0.5 is 2.5 times the weight 0.2; the source's "five times" is a slip.)
- **Exponential smoothing:** new forecast = old forecast + $\alpha$ × latest error, with $0 < \alpha < 1$. A high $\alpha$ adapts quickly to recent shifts; a low $\alpha$ keeps a long memory. It needs no list of weights.

### Measuring accuracy: MAPE and bias
To compare methods we need a standard score. **MAPE** is the average absolute error as a percentage of the actual value. Because it is a percentage, it compares products and stores of different sizes. As an illustration, if the 102.5 forecast meets an actual of 100, the error is 2.5 units, which is 2.5% of 100; averaging such percentages over many weeks gives the MAPE.

MAPE ignores direction, so it needs a partner. **Bias** averages the signed errors and shows whether the forecast leans one way. A forecast can have a respectable 12% MAPE and still run 5% below demand every week, causing chronic stock-outs. Random noise cannot be fixed, but a steady bias can: add a constant offset.

In the bookstore, a four-week moving average reached 12% MAPE, which met reordering needs. A machine-learning model reached 10%, but those two points cost six weeks of engineering plus infrastructure and constant retraining. That is FVA in practice, summarised as four steps:

1. Set the acceptable error for your context.
2. Deploy the simplest applicable method.
3. Check MAPE and bias together.
4. Test a complex model only if MAPE exceeds the limit, and adopt it only if the gain beats the cost.

A good forecast method still has to cope with demand that rises and falls on a calendar. The next part handles that.

## Part 2: Seasonality, and planning for the peak
### Is it a season or a one-off?
Observed demand is made of a level and trend, plus a **seasonal effect**, plus random noise. Seasonality repeats at the same calendar point across several full cycles because of weather, holidays or schedules. It works at several scales: weekly (weekend behaviour), monthly (paydays) and annual (weather and festivals such as Diwali or Easter, whose dates move).

A garden-supplies retailer sees fertiliser demand jump to 500 units in March against a baseline near 120, and wants to triple next March's order. But the two earlier Marches sold 120 and 110 units. The spike appeared in one cycle out of three, driven by an unusually early warm spring. Ordering 750 units would leave far more stock on the shelf than demand justifies, tying up capital and risking product degradation. The rule: a single observation is noise until proven otherwise, so **two full years is the minimum**, because one year gives only one observation per calendar period.

Different categories behave differently:

| Category | Pattern |
| --- | --- |
| Electronics | Strong annual season, December at 2.5 times the baseline |
| Apparel | Spring and autumn peaks; irregular July surges are promotional noise |
| Grocery staples | No annual season, a strong weekly rhythm |

Obvious surges can be seen by eye, but weak or noisy patterns need **autocorrelation**: the correlation of the demand series with itself shifted by a fixed lag. A coefficient near 0.8 at a 12-month lag confirms strong annual seasonality and removes eyeballing bias.

Practical routine: gather at least two clean years, plot them on an aligned calendar, strip out promotional anomalies, confirm subtle patterns by autocorrelation, convert the verified timing into lead-time buffers, and review baselines each year.

### Planning the peak once it is confirmed
Confirmed seasonality is worth a plan with three phases, preparation, peak and clearance, coordinating five pillars: inventory procurement, staffing ramp-up, marketing spend, dynamic pricing and post-season clearance. If one pillar fails, such as hiring too late, the whole chain stalls. Each pillar has a lead time (inventory about 12 weeks, recruitment 8, marketing 6), so you work **backwards from the peak date**.

Worked example, a summer outdoor retailer expecting a 300% surge from June to August:

| Item | Units |
| --- | --- |
| Peak sales target | 120,000 |
| Lead-time demand | 20,000 |
| Safety stock | 18,000 |
| Planned ending stock | −10,000 |
| **Procurement need** | $120{,}000 + 20{,}000 + 18{,}000 - 10{,}000 = 148{,}000$ |

The 148,000 is derived from the components given. Working back from 1 June: the inventory order deadline is 1 April, recruitment begins 1 March (six weeks of hiring plus two of training), and marketing launches in mid-February. (A strict 10-week supplier lead time before 1 June would put the order a little before 1 April, so treat 1 April as a planning date and check slack.) At peak, fulfilment headcount rises from 20 to 60 for three times the volume.

When demand falls in September, a planned four-step markdown calendar recovers more cash than one panic sale: 15% off in week one, 30% in week two, 40% in week three, then 50% for final liquidation. Skipping this phase is costly: a winter-wear brand whose peak went perfectly found unsold coats filling a third of its warehouse in March and blocking spring stock.

Planning is a cycle, not an event:
- Ten days after the peak, hold a **post-mortem** of forecast variance, inventory turns and stock-out logs, and feed the lessons into next year's model.
- Use **dynamic safety stock** that follows forecast confidence: higher before an uncertain peak, lower after to release working capital.
- Check any plan against six criteria: lead-time slack, forecast confidence alignment, structured markdown calendars, early staffing ramps, pre-peak marketing momentum and mandatory post-mortems.

```mermaid
flowchart LR
  Pre["Pre-season: order, hire, market"] --> Peak["Peak: execute"]
  Peak --> Post["Post-season: tiered markdowns"]
  Post --> PM["Post-mortem: update forecast"]
  PM --> Pre
```

So far we have predicted how much will sell. The next question is which of our marketing efforts created that demand.

## Part 3: Attribution, who gets credit for a sale
### One journey, several touches
Forecasts say demand will come; marketing decides where to spend to create it. A customer rarely buys after one interaction. Take a ten-day journey: day 1 an influencer post, day 5 an organic search, day 8 a retargeting email, day 10 a \$100 purchase. Four touchpoints, one purchase. An **attribution model** is a rule that assigns each touchpoint $i$ a weight $c_i$ with $\sum c_i = 1$ (100% of revenue). The rule is not neutral, because ad platforms optimise towards whatever gets credit: if early touches get zero, spending on them is cut, awareness shrinks, and the pool of future buyers dries up.

| Model | Day 1 | Day 5 | Day 8 | Day 10 | Favours | Blind spot |
| --- | --- | --- | --- | --- | --- | --- |
| Last click ($c_n = 1$) | 0% | 0% | 0% | 100% | Late, high-intent channels | Awareness |
| First click ($c_1 = 1$) | 100% | 0% | 0% | 0% | Discovery channels | Closing touches |
| Linear ($c_i = 1/n$) | 25% | 25% | 25% | 25% | Every touch | Oversimplifies impact |
| Time decay ($w_i = e^{-\lambda \Delta t_i}$) | lowest | low | higher | highest | Recent touches | Arbitrary decay rate |

In time decay, $\Delta t_i$ is the time before conversion, so touches near the purchase get exponentially more credit while early visibility is kept. On the \$100 purchase, linear gives \$25 to each touch. **Algorithmic (data-driven) models**, using Shapley values or Markov chains, assign credit by incremental lift and suit long journeys with large data sets.

### A skincare example
A direct-to-consumer skincare brand sees influencers driving under 2% of direct sales under last click, and management is ready to cancel the programme. Path analysis shows influencer touches in 40% of converting paths. Re-running the same journeys with a linear model lifts attributed influencer revenue from \$27,000 to over \$500,000, and return on ad spend from −82% to +230%. Both returns imply about \$150,000 of spend: $27{,}000 \div 150{,}000 - 1 = -82\%$ and $495{,}000 \div 150{,}000 - 1 = +230\%$. The data did not change; the rule did.

### Choosing, keeping and testing a model
A buyer sees a social ad (day 1), a nurture email (day 4), a brand search (day 5), a retargeting ad (day 8) and buys for \$200 on day 14. Last click gives 100% to retargeting; first click gives 100% to social; linear gives \$50 to each of four channels; time decay weights day 8 most and day 1 least. Budgets follow: under last click the executive team puts 70% into retargeting and defunds social, while under time decay social keeps 20%. Neither is the truth; choosing is a strategic decision.

Decision rules, matched to the journey:
- Under one day and one touch (a food app where 85% of orders happen in one session under ten minutes): last click is enough, and multi-touch adds overhead with no change in credit.
- Over one day and over three touches (enterprise software, three weeks, six channels): use multi-touch.
- If cross-channel tracking is incomplete: stay with a simpler model until the data matures.

Then be consistent. If a team switches from last click to time decay in April, email revenue appears to jump 40% overnight, purely from the counting rule. Instead, run two models side by side for a trial period and compare. If rankings match, the simple one suffices. If they diverge, the gap is a diagnostic: social media had 0.5% of credit under last click but 12% under time decay, because it opens journeys on day 1 that search closes on day 14. The governance steps are: match complexity to the journey, check tracking quality first, apply one model consistently, and re-test yearly in parallel.

Attribution tells us which channels bring people to the site. The next part is about what they see once there.

## Part 4: Recommendations and AI
### The recommendation problem
A retailer launches an ultra-light tent but the recommender shows it to nobody. Why? Picture a table with users in rows and products in columns, each cell a score for how much that user likes that item (the **utility matrix**). Over 99% of cells are empty, since no one has interacted with most items. This is **sparsity**. The recommender's job is to predict the missing cells and rank unseen items for each user. A new item or user with no history is the **cold start** problem.

| Approach | Uses | Strength | Weakness |
| --- | --- | --- | --- |
| Collaborative filtering | Behaviour of similar users (cosine similarity between user vectors) | Surprising, serendipitous finds | Fails on new items and users |
| Content-based filtering | Item attributes (weight, fabric, genre) matched to a preference profile | Works on day one for new items | Narrow filter bubbles |
| Hybrid | Both | Covers each other's gaps | More engineering |

The hybrid blends them: $\text{score} = \alpha \times \text{collaborative} + \beta \times \text{content-based}$. For a brand-new tent, $\alpha = 0$ and $\beta$ is at its maximum, so weight and fabric place it beside credible neighbours. As purchases accumulate, $\alpha$ rises and community signals take over. Modern systems add **vector embeddings**, which map users and items into one space where closeness means similarity. Limits remain: recommenders match patterns without understanding (a gift is not a personal preference) and can amplify historical demographic bias, so they need continuous bias checks.

### What AI adds, and where people stay in charge
AI in commerce mostly automates the questions this course already asked, at larger scale:

| Application | What it does |
| --- | --- |
| Demand forecasting | Weekly SKU predictions from history, seasons, promotions (Part 1 and 2) |
| Dynamic pricing | Hourly prices across millions of SKUs using inventory and competitor data |
| Inventory optimisation | Turns forecast demand into automated purchase orders |
| Fraud detection | Real-time risk scores from billions of past transaction patterns |
| Search ranking | Orders results by likelihood of purchase |

Effectiveness = data quality × question clarity × human oversight; if any factor is zero, the result is zero. The cautionary case: an electronics retailer's pricing model, trained on past demand, met a supply shock that halted restocking. It read slow stock and fewer purchases as falling interest and slashed prices on scarce stock for two weeks until an analyst noticed margin shrinking while sales velocity soared and added a manual price guardrail. Models are static pattern matchers until retrained, and they fail silently outside their training experience.

Hence **human-in-the-loop** thresholds: low-risk actions (flagging a \$10 suspicious transaction) run automatically, while high-risk ones (a price cut over 15%, a \$50,000 inventory order) go to an analyst. Human corrections are labelled, stored and fed into monthly retraining. Before launch, check data recency, define metrics tightly, set review thresholds and build monitoring alerts. If one accessory goes viral and demand runs 300% above forecast, monitoring should flag the variance so planners can expedite reorders.

## How the pieces connect
```mermaid
flowchart LR
  F["Forecast: how much, when (range)"] --> S["Seasonality: confirm, then plan the peak"]
  S --> A["Attribution: which marketing created demand"]
  A --> R["Recommenders: which items to show"]
  R --> AI["AI automates all, people guard edge cases"]
  AI -.->|"post-mortems and retraining"| F
```
Forecasting sets how much to stock and when; seasonality tells you whether a surge will repeat; attribution tells you which spending drives it; recommenders turn visitors into purchases of the right items; AI scales each step, with people guarding the cases the data never saw. Throughout, the same habits apply: start simple, state the assumptions, and keep one consistent rule.

## Common mistakes
- Getting the timing wrong as well as the size: ordering a flat double for four weeks when the lift lasts two.
- Judging a forecast by MAPE alone and missing a steady bias.
- Reading one big month as a season, or assuming one category's calendar fits another.
- Planning the peak and forgetting clearance and the post-mortem.
- Cutting a channel because last click credits it with nothing.
- Switching attribution models mid-year and mistaking the jump for real growth.
- Relying on collaborative filtering for a new product or user.
- Treating AI as autonomous and self-correcting.

## Quick recall
**Q: What does FVA ask?** Whether a complex model's accuracy gain over a simple baseline exceeds its cost.
**Q: Four-week moving average of 100, 110, 95, 105?** 410 ÷ 4 = 102.5.
**Q: What does bias reveal that MAPE hides?** A consistent lean, fixable with a constant offset.
**Q: Minimum evidence for seasonality?** Two full years, confirmed by autocorrelation (near 0.8 at the annual lag).
**Q: Procurement need in the summer example?** 120,000 + 20,000 + 18,000 − 10,000 = 148,000 units.
**Q: Linear credit on a four-touch \$100 sale?** \$25 each.
**Q: Why did the new tent not appear?** Cold start; set $\alpha = 0$ so content features drive the score.
**Q: Which actions go to a human?** High-risk ones, such as price cuts over 15% or \$50,000 orders.

## One-line summary
Forecast demand as a range with the simplest adequate method, confirm seasons before planning around them, treat attribution and recommendation models as chosen assumptions, and keep a person in charge of what automation cannot see.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **F-A-R-M** (Forecasting, Attribution & Recommendations)
- **F**orecasting foundations: separate **Level, Trend, Seasonality, Noise**; check **MAPE and bias**; plan for supplier lead times.
- **A**ttribution models: **First, Last, Linear, Time-decay, Data-driven**; every model has a **blind spot**, so run two in parallel.
- **R**ecommendation systems: **Collaborative** (users like you), **Content-based** (items like this), **Hybrid** (solves **cold start**).
- **M**anage the peak: separate **repeated annual cycles** from **one-off events** before locking in stock and staff.

### Catchy Acronyms & Visual Hooks

| Hook | Stands For | Quick Memory Rule |
| :--- | :--- | :--- |
| **L-T-S-N** | **L**evel, **T**rend, **S**easonality, **N**oise | "Decompose before you forecast": never confuse a spike with a trend. |
| **CF vs. CB** | **C**ollaborative vs. **C**ontent-**B**ased | "People like you" vs. "items like this"; hybrid beats cold start. |
| **F-L-T-D** | **F**irst, **L**inear, **T**ime-decay, **D**ata-driven | "Pick your blind spot": last click undervalues awareness. |
| **Cold Start** | New user or new item | "No history, no CF": fall back to content attributes. |
