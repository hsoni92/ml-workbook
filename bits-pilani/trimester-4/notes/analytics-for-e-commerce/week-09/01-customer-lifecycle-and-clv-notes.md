# Week 9: Customer Lifecycle and Lifetime Value

## Where this fits
Weeks 7 and 8 worked inside the visit: how customers move through the site, where they leak out, and how to test fixes. Those views end when the order is placed. This week follows the customer after the order, over months and years, and asks a question the checkout cannot answer: what is a customer actually worth, and how much may we pay to win one? The answer is built in five steps. First, the lifecycle view says which stage of the relationship is weak (Part 1). Cohorts then separate customer quality from sheer volume (Part 2). Customer lifetime value (CLV) puts a rupee figure on the relationship (Part 3). Repeat behaviour gives an early signal that moves long before CLV can (Part 4). Finally, channel and ad-spend analysis compares what we pay to acquire customers with what they return (Part 5). Week 10 builds on this by studying retention, segmenting customers by recency, frequency and monetary value (RFM), and profitability.

A single question runs through the sections: a subscription pet food business is considering spending ₹3,000 to acquire a customer whose first order is ₹1,200. On the first order alone, that looks like a loss. Each part adds a tool for judging whether it really is.

## What you will learn
- Name the five lifecycle stages with one metric each, and combine a lifecycle view with a nested funnel to diagnose a weak stage.
- Build and read an acquisition cohort table, and evaluate a change fairly with age-aligned cohorts and difference in differences.
- Calculate historic CLV, compare it with acquisition cost (CAC), and set a ceiling on acquisition spend.
- Measure repeat purchase rate, frequency and interval, and diagnose which driver of repeat behaviour is limiting.
- Judge marketing channels and campaigns by CAC against CLV and payback, not by first-week returns.

## Key terms
| Term | Plain meaning | Example |
| --- | --- | --- |
| Customer lifecycle | Five stages a customer passes through, then cycles again | Acquisition to revenue |
| Stage health | Share of users in a stage who progress to the next | 42% at the loyalty stage |
| Nested funnel | A step-by-step funnel placed inside one weak stage | Reorder flow inside loyalty |
| Acquisition cohort | Customers who first bought or registered in the same period | March sign-ups |
| Decay parameter $\lambda$ | How fast a cohort's active share or spend falls | Larger $\lambda$ means faster decay |
| Control cohort | A group in the same market that did not get the change | Mobile users when only web got an update |
| Difference in differences | Shift in the target metric minus shift in an unaffected baseline metric | 8 - 7 = 1 point |
| CLV | Cumulative value one customer generates over the relationship | Order value x frequency x lifespan |
| CAC | Marketing spend divided by new customers acquired | ₹50,000 / 100 = ₹500 |
| Repeat purchase rate | Customers with two or more purchases, over customers acquired | 280 / 1,000 = 28% |
| Spurious loyalty | Repeat buying held only by convenience | Defects when a rival discounts |
| ROAS | Return on ad spend: revenue divided by ad spend | 300,000 / 50,000 = 6 times |
| Payback period | Months for a customer's spending to recover CAC | ₹450 at ₹1,000 a month = 0.45 months |

## Part 1: Where in the relationship is it weak?
### The leaky bucket
Imagine spending heavily to bring 100 new users onto a platform on day one. About half are gone after the first session, more leave for lack of habit, and by day 21 only 20 remain (the day-7 and day-14 figures of roughly 50 and 30 are read from the course chart). Where did the other 80 go? Teams that watch only the front door, counting downloads or sign-ups, cannot say, and the marketing budget drains away unseen.

The point is that growth is a system. Take two businesses that each acquire 100 leads. Company A has low activation and weak continued use, and ends with 5 paying customers. Company B spends the same on advertising but improves first-use activation and week-over-week loyalty, and ends with 20. That is four times the revenue with no extra advertising rupee. If you optimise acquisition while ignoring early product value, you burn capital.

### Five stages, each with one job and one metric
The framework is known as Pirate Metrics, introduced by Dave McClure in 2007. It treats growth as a loop of five stages, not a one-way funnel. (The source calls the third stage loyalty, and so do these notes; the original framework's name for it is retention. It is not the same as the emotional loyalty driver in Part 4.)

| Stage | Job | Metric |
| --- | --- | --- |
| Acquisition | Bring users in | Cost per acquisition |
| Activation | Deliver the first valuable experience (the "aha" moment) | Share completing the first key action within 24 hours |
| Loyalty | Build a recurring habit | Recurring active use, such as weekly active users |
| Referral | Grow the base organically | Invite conversion rate, which lowers acquisition cost |
| Revenue | Validate sustainable value | Conversion rate and average spend per user |

```mermaid
flowchart LR
  A["Acquisition"] --> B["Activation"]
  B --> C["Loyalty"]
  C --> D["Referral"]
  D --> E["Revenue"]
  E --> A
  C -.->|"weak stage"| F["Nested funnel"]
```

Follow one meditation-app user over 60 days. On day 0 a social ad brings her in at an acquisition cost of 50 cents. On day 1 she completes a ten-minute breathing session (activation). From weeks 2 to 9 she returns three times a week (loyalty). At week 8 an in-app incentive prompts her to refer a friend. By week 9 she converts to a \$12 monthly plan (revenue). Each milestone came from a different product decision: ad copy, onboarding, contextual notifications, referral prompts and trial pricing. Compounding the conversion rates along this pipeline turns 1,000 acquired leads into 24 paying subscribers, or 2.4%. For new product categories, teams sometimes add a sixth, earlier stage, awareness.

### Lifecycle against funnel
Weeks 3 and 7 used funnels. A funnel is linear and bounded and runs over hours or days; users who drop out are simply lost. A lifecycle is cyclical, runs over months or years, and includes re-engagement loops. They answer different questions, so they work together.

| Lens | Formula | Tells you |
| --- | --- | --- |
| Lifecycle | Stage health = users progressing / users in the stage x 100% | What is broken |
| Funnel | Conversion = users at step B / users at step A x 100% | Where and why inside that stage |

A subscription meal-kit service shows the combination. Its lifecycle view scores the loyalty stage lowest, at 42%. That says which stage is weak, not why. A funnel nested inside the stage, the reorder flow, shows 65% of customers reach the reorder screen but only 28% complete the order. The bottleneck is a confusing delivery-selection screen, not dissatisfaction with the product. Similarly, a charging network's payment flow completed 98% of the time while six-month driver loyalty fell sharply: a smooth transaction says nothing about the relationship.

Uniform funnel rates can also hide severity. Two funnels may each convert 50% at every step and look balanced, yet a 50% drop at the final loyalty stage destroys 80% of total customer lifetime value (the source's figure). Funnel rates give the size of a drop-off; lifecycle metrics show its economic weight.

Two more examples show the nested funnel. In software onboarding, 80% of users complete individual tasks but only 22% invite team members, isolating a multi-user barrier. In e-commerce, a funnel scoped to the time between purchases finds the gap widening from 20 to 45 days, $\Delta T = +25$ days: not sudden abandonment, but gradual fading.

The workflow has six steps: (1) read multi-stage health on a lifecycle dashboard; (2) declare any underperforming stage a zone of interest; (3) deploy a dedicated funnel strictly inside it; (4) read step conversion and time intervals to find the bottleneck; (5) apply a targeted fix; (6) measure stage health again to confirm recovery.

**Bridge.** The lifecycle tells us where to look. Before we trust any total, though, we need to check whether the customers arriving now are as good as the ones who arrived earlier. That is what cohorts do.

## Part 2: Are newer customers as good as older ones?
### What totals hide
A skincare brand celebrates six months of rising revenue, from ₹100,000 to ₹200,000. But split revenue by the month customers first bought and a pattern appears: each new monthly group spends less in its first 90 days than the one before, about 8% less by the course's figure. Volume was rising faster than quality was falling, so the total looked healthy. Bolt Drive, a charging network, found the same: May sign-ups spent 20% less by month three than January sign-ups.

An **acquisition cohort** is a group of customers who made their first purchase or registered in the same time window. It is defined by time, not by demographics or product tier, so every cohort shares a "day zero". The data sits in a grid: rows are acquisition periods (March, April, May) and columns are time since acquisition (month 1, month 3, month 12). Customers from March spent ₹1,200 on average in month one and the April cohort ₹1,150. (That pair is a drop of about 4%; the course's 8% is its stated average for successive cohorts, and its May figure is not legible, so use the stated trend and not this pair.)

- Read across a row to see how one cohort decays as it ages.
- Read down a column to compare the quality of different cohorts at the same age.

### Turning the table into a forecast
Plotting spend or the share still active against age gives a decay curve, which can be modelled as exponential decay:

$$R(t) = R_0 \, e^{-\lambda t}$$

where $R_0$ is the starting level and $\lambda$ is the decay parameter; a larger $\lambda$ means faster decay. Fit $\lambda$ on the first months of data and you can project a cohort's lifetime trajectory without waiting 12 months. If $\lambda$ rises for newer cohorts, customers are being retained worse, which is an early warning, not a post-mortem.

### Evaluating a change fairly
Suppose a subscription business simplifies its cancellation flow in March. Comparing company-wide numbers from February to April mixes old subscribers with new ones. Instead, build cohorts: the February cohort joined under the old flow, the April cohort after the change. Plot the share still active by weeks since sign-up, not calendar date, so both start at 100% in week 0 and compare users of the same age.

At week 8 the April cohort keeps 3% more users. But a major competitor shut down in late March, flooding the market with stranded subscribers. Did the change keep users, or did the competitor's exit? A plain before-and-after comparison cannot say.

Two fixes exist.
- **Control cohort.** If the update went only to web users, mobile users share the market but not the update. If the mobile active share also rises 3%, the update added nothing.
- **Difference in differences.** With no parallel group, pick a baseline metric the change cannot move but that responds to the outside event just as the target does (here, the referral rate). Subtract the baseline's shift from the target's shift.

A worked case: an e-commerce platform launches a new onboarding tutorial in June, and first-purchase conversion rises from 8% in May to 16% in July, an apparent 8 points. A summer ad campaign also ran in July. The home-page bounce rate, which the tutorial cannot move, improved by 7 points because of better ad traffic.

| Metric | Before | After | Shift |
| --- | --- | --- | --- |
| First-purchase conversion (target) | 8% | 16% | +8 points |
| Bounce rate improvement (baseline) | | | +7 |

True effect = 8 - 7 = 1 point. External marketing drove 7 of the 8 points. The four-step framework: fix the change date and build age-aligned cohorts; plot trajectories and look for outside events; if confounded, choose a control cohort or baseline metric; compute the net effect and document the remaining uncertainty before scaling.

**Bridge.** Cohorts say whether customers are getting better or worse. They do not yet say what each one is worth in rupees, which we need to answer our pet food question.

## Part 3: What is a customer worth, and what may we pay?
### Historic CLV
A customer is not a single event but a stream of orders, each a cash inflow. Customer lifetime value (CLV) is the cumulative value of that stream. Three parameters describe it: average order value (magnitude), purchase frequency (rate) and customer lifespan (endurance).

$$\text{Historic CLV} = \text{average order value} \times \text{purchase frequency} \times \text{lifespan}$$

Back to the pet food subscription. The average order is ₹1,200, customers buy monthly (12 orders a year) and stay 18 months (1.5 years):

1. ₹1,200 x 12 = ₹14,400 a year.
2. ₹14,400 x 1.5 = ₹21,600 CLV.
3. Against a CAC of ₹3,000, the CLV to CAC ratio is 21,600 / 3,000 = 7.2 to 1.

So the ₹3,000 that looked like a loss against a ₹1,200 first order is a sound investment: each rupee of acquisition secures ₹7.2 of lifetime revenue. In the same spirit, Bolt Drive hesitated over ₹5,000 of direct sales cost for a delivery fleet because the first 30-day fee looked small, but enterprise vans charge twice daily for years and each account is worth over ₹43,000 across three years.

Historic CLV averages the past of a cohort and sets baseline guardrails. **Predictive CLV** forecasts the remaining value of active individual customers using churn probability and purchase timing, for example with the beta geometric negative binomial (BG/NBD) model, and lets teams prioritise loyalty effort in real time.

### CLV as a ceiling
CLV is the ceiling on what can safely be spent to acquire and serve a customer. Consider a unit economics waterfall in rupees per customer:

| Item | Amount |
| --- | --- |
| Gross lifetime revenue | 30,000 |
| Less operating, fulfilment and goods costs | -12,000 |
| CLV | 18,000 |
| Less acquisition cost | -20,000 |
| Unit profit | -2,000 |

Every sign-up loses ₹2,000, and growing faster only accelerates the loss ("growth at any cost" is the paradox). The guardrail is that CAC must stay below CLV, and disciplined teams add a buffer and cap CAC at 50% to 70% of CLV. At 60% of ₹18,000, the safe target is about ₹10,800.

CLV also guides where to spend effort. A furniture retailer has budget shoppers worth ₹8,000 and design-conscious shoppers worth ₹42,000. Losing one design shopper costs as much as losing 5.25 budget shoppers (42,000 / 8,000), so after the retailer moved 70% of its loyalty budget to design shoppers, churn fell. An enterprise software firm with start-up accounts worth ₹50,000 and enterprise accounts worth ₹500,000 assigns dedicated managers to the latter, aligning effort with value at risk, not with account counts.

CLV is an estimate, not a constant. A new channel has a CAC of ₹1,200 against a historical CLV of ₹6,000 (5 to 1), but new cohorts have unvalidated loyalty, and a confidence band puts CLV as low as ₹3,000 (2.5 to 1), so test with small cohorts before scaling. For long lifespans, discount future cash and adjust CLV downward, because a rupee in two years is worth less than one today.

**Bridge.** CLV takes a year or more to confirm. When something changes this month, we need a faster signal.

## Part 4: Repeat behaviour, the early signal
### Three measures
Annual CLV models update slowly. A speciality coffee brand saw transactions surge in a quarter while its annual CLV model showed nothing; its repeat purchase rate, however, rose from 22% to 31% in eight weeks. Repeat behaviour splits into three dimensions.

| Measure | Formula | Example |
| --- | --- | --- |
| Repeat purchase rate | Customers with two or more purchases / customers acquired x 100% | 280 / 1,000 = 28% |
| Purchase frequency | Additional orders / repeat customers | 520 / 280 = 1.86 |
| Purchase interval | Average gap between consecutive orders | (26 + 61) / 2 = 43.5 days |

For the interval, a customer buys on 15 January, 10 February and 12 April, giving gaps of 26 and 61 days. Widening or irregular gaps flag falling engagement early; tight, predictable gaps show habit and allow campaigns timed to it. (This also applies the nested-funnel idea from Part 1: the 20-to-45-day gap is a purchase-interval signal.)

Window length matters. Computing the rate over all history causes metric dilution, because years of old transactions mask recent change. In the last 90 days, 180 customers were acquired and 62 repeated: 62 / 180 = 34.4%, against 28% over all time. The short window picks up recent subscription growth at once.

### What drives repeat behaviour
A repeat rate shows what happened, not why. Bolt Drive offered 10% charging discounts for months with little effect, then added guaranteed charger reservations and personalised battery-health insights, and repeat sessions rose across every hub. A bookshop's flat 5% loyalty discount lifted repeat purchases by 2%; adding early access to author events and personalised annual reading recaps lifted them by 12%.

Model repeat behaviour as three layers: product satisfaction (the base: the core need is met), convenience and habit (buying is effortless), and emotional loyalty (trust, recognition and shared identity). Repeat likelihood is a function of the three, $R = f(S, C, E)$, each scored 0 to 10. A customer scoring 9, 9 and 1 repeats often but fragilely. Two customers may both show an 85% repeat rate; when a rival offers 20% off, the spuriously loyal one, held only by convenience, defects, while the one with emotional connection stays. The observed rate shows the past; emotional loyalty predicts resilience.

To find the limiting driver, work down a decision tree:

1. Satisfaction below 7? Fix the product; no marketing lever helps.
2. Satisfaction high but frequency low? Friction is the bottleneck; improve convenience.
3. Repeats only during discounts? Emotional connection is missing; build it.

A fitness app with 40% churn in three months and satisfaction 9 of 10 fits step 2 and 3: it added auto-renewal and push notifications (convenience), and progress reports and streak achievements (emotional loyalty). A skincare brand choosing between monthly 10% discount emails and personalised skin-health snapshots at equal cost should pick the snapshots: discounts breed price sensitivity and diminishing returns, while personal expertise raises satisfaction and builds brand equity competitors cannot copy.

**Bridge.** Now we know what customers are worth and how to read their loyalty. The last step is to judge the channels and campaigns that buy them.

## Part 5: Judging channels and campaigns
### CAC against CLV by channel
$$\text{CAC} = \frac{\text{total marketing spend}}{\text{new customers acquired in the same period}}$$

Spend ₹50,000 and win 100 customers: CAC is ₹500. A cheap customer who leaves quickly is worth less than a dear one who stays, so compare CAC with CLV. A CAC to CLV ratio of 1 to 3 or better marks a healthy channel (the same as CLV at least three times CAC). Channels draw different people: organic search attracts high-intent buyers, paid social impulse-driven shoppers with lower long-term intent, and referral trusted, loyal, high-spending buyers.

A jewellery brand's two campaigns:

| | Instagram ads | Referral programme |
| --- | --- | --- |
| Spend | ₹45,000 | ₹35,000 |
| New customers | 100 | 50 |
| CAC | ₹450 | ₹700 |
| CLV | ₹1,800 | ₹6,500 |
| CAC to CLV | 1 to 4 | 1 to 9.3 |
| Profit per customer | ₹1,350 | ₹5,800 |
| Payback at ₹1,000 a month | 0.45 months | 0.7 months |

Referral costs ₹250 more per customer but earns over four times the profit (5,800 / 1,350 = 4.3), and both pay back in under a month. The lesson is to reallocate, not cut: moving from 60% Instagram and 40% referral to 40% and 60% raises net profit, while Instagram stays profitable and keeps scaling volume. Review quarterly: calculate CAC, forecast CLV, check payback and reallocate.

### From ad spend to lifetime value
A discounted summer promotion returns 6 to 1 on ad spend in week one, and marketing celebrates. Two months later the promotional drivers have stopped using the stations. Judging at one point in the chain is a blind spot, so follow the rupee through the whole attribution chain: ad spend, clicks, new customers, week-one revenue, month-six repeats, lifetime value.

Two campaigns, each with ₹50,000 of ad spend:

| | Campaign A (40% off) | Campaign B (10% off) |
| --- | --- | --- |
| Week-one revenue | ₹300,000 | ₹150,000 |
| ROAS (revenue / spend) | 6 times | 3 times |
| New customers | 500 | 200 |
| CAC | ₹100 | ₹250 |
| Repeat rate at six months | 9% = 45 buyers | 34% = 68 buyers |
| CLV | ₹600 | ₹1,700 |
| CLV to CAC | 6.0 to 1 | 6.8 to 1 |

A wins the first week and loses the long run, because deep discounts attract bargain hunters. B's value per acquisition rupee is higher. (The source also quotes cumulative net revenue of ₹327,000 against ₹218,000 for B and A; those figures do not reconcile with the table, so they are left out.) Use three horizons: 30-day ROAS for campaign speed and creative testing, 90-day repeat rates for early churn, and six-month CLV to CAC before scaling budgets.

## How the pieces connect
```mermaid
flowchart TD
  A["Lifecycle: which stage is weak?"] --> B["Nested funnel: which step?"]
  A --> C["Cohorts: is quality holding?"]
  C --> D["CLV: what is a customer worth?"]
  D --> E["CAC ceiling: 50% to 70% of CLV"]
  F["Repeat rate: early signal"] --> D
  E --> G["Channels and campaigns: CAC vs CLV, payback"]
```
The lifecycle locates the weak stage and cohorts check that quality is holding. CLV turns the relationship into a rupee ceiling for CAC, repeat rate warns weeks before CLV moves, and channel analysis spends the budget against that ceiling. Week 10 develops retention, RFM segmentation and customer profitability from this base.

## Common mistakes
- Treating downloads or sign-ups as success, or reading uniform funnel rates as health.
- Judging a long relationship from one smooth transaction (a 98% payment completion rate).
- Defining cohorts by demographics, or comparing cohorts by calendar date instead of age.
- Crediting a change for a lift that coincides with a competitor event or ad campaign, or choosing a baseline metric that the change itself can move.
- Judging an acquisition by the first order alone.
- Scaling a channel on a historical CLV with no confidence band, or treating CLV as a constant.
- Computing repeat rate over all history, or reading a high repeat rate as proof of loyalty.
- Answering every loyalty problem with a discount.
- Cutting the channel with the higher CAC, or doubling the budget of the campaign with the best week-one ROAS.

## Quick recall
**Q:** Five lifecycle stages and a metric each? **A:** Acquisition (cost per acquisition), activation (first key action in 24 hours), loyalty (weekly active users), referral (invite conversion), revenue (conversion and spend per user).
**Q:** Lifecycle against funnel? **A:** Lifecycle finds the weak stage; a nested funnel finds the step and the reason.
**Q:** How to read a cohort table? **A:** Across a row, one cohort's decay; down a column, quality at the same age.
**Q:** True effect when conversion rises 8 points but unaffected bounce rate improves 7? **A:** 8 - 7 = 1 point.
**Q:** CLV for ₹1,200, 12 orders a year, 18 months, CAC ₹3,000? **A:** ₹21,600; ratio 7.2 to 1.
**Q:** CLV ₹18,000, CAC ₹20,000? **A:** Unit profit -₹2,000; safe CAC about ₹10,800 (60%).
**Q:** Repeat rate and frequency for 1,000 customers, 280 repeaters, 520 extra orders? **A:** 28% and 1.86; a 90-day window of 62 / 180 gives 34.4%.
**Q:** Why do two 85% repeaters differ under a rival's 20% discount? **A:** Spurious loyalty (convenience only) against emotional loyalty.
**Q:** Instagram against referral? **A:** CAC ₹450 vs ₹700, ratio 1 to 4 vs 1 to 9.3, profit ₹1,350 vs ₹5,800; reallocate.
**Q:** Which campaign scales: A (ROAS 6, CAC ₹100, CLV ₹600) or B (ROAS 3, CAC ₹250, CLV ₹1,700)? **A:** B, 6.8 vs 6.0 and 34% vs 9% repeat; scale on six-month ratios.

## One-line summary
Follow customers across lifecycle stages, check cohort quality, value them with CLV, watch repeat rate for early warning, and judge every channel by CAC against CLV and payback, not by first-order or first-week returns.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C-O-H-O-R-T** (Lifecycle and CLV)
- **C**ohort analysis: group by start period and align by age to expose hidden decay
- **O**wn the lifecycle: acquisition, activation, loyalty, referral, revenue, as a loop
- **H**istoric against predictive CLV: past average vs forecast of active customers
- **O**utpace CAC: keep CAC below CLV, capped at 50% to 70% (a CAC to CLV ratio of 1 to 3 or better)
- **R**epeat rate: a short window flags loyalty change weeks before CLV
- **T**est changes with DiD: age-aligned cohorts plus difference in differences

### Catchy Hooks
| Hook | Stands for | Quick memory rule |
| :--- | :--- | :--- |
| Pirate Metrics | Acquisition, Activation, Loyalty, Referral, Revenue | A loop, not a leaky pipe |
| 1 to 3 rule | CAC to CLV of 1 to 3 or better | "Three to thrive" |
| Age-align | Compare cohorts by weeks since sign-up | Apples by age, not calendar |
| Repeat rate | Share who buy twice or more | Early warning radar |
| S-C-E | Satisfaction, Convenience, Emotional loyalty | Fix the base first |
