# Week 10: Retention, RFM, and Customer Profitability

## Where this fits
Week 9 built the idea of a customer lifecycle and customer lifetime value (CLV): a customer is worth more the longer they stay and the more they buy. This week asks the practical follow-up. A retailer has a limited loyalty budget (discounts, outreach, account managers). Which customers should receive it, and how do we know whether it is working?

The week answers in five questions, taken in order: who matters now, who is staying, who has left or is about to, who can actually be saved, and who is profitable once costs are counted. Each answer needs the one before it. Week 11 then moves from customers to the operations behind the order: fulfilment, inventory, returns and payments.

## What you will learn
- Score customers by recency, frequency and monetary value (RFM) and give each segment its own action.
- Compute a loyalty (retention) rate that removes new customers before dividing, and compare it fairly with a benchmark.
- Define churn with an inactivity window that fits the product category, and spot early warning signals.
- Explain why a churn-risk model (propensity) and a "who can be saved" model (uplift) lead to different budgets.
- Compute true customer profit after cost to serve and acquisition cost.

## Key terms
| Term | Plain meaning | Example |
| --- | --- | --- |
| RFM | Recency, frequency, monetary value: three numbers from the order ledger | Last order yesterday, 12 orders, high spend |
| Quintile score | A 1 to 5 score; the top 20% of customers on a measure get 5 | Top fifth by recency scores 5 |
| Segment | A group treated alike because of similar behaviour | Champions, at risk, lost |
| Loyalty (retention) rate | Share of the starting customers who are still active | 800 of 1,000 original users |
| Cohort | A fixed group that joined in the same period | Everyone who signed up in January |
| Churn rate | Share of the starting customers lost in the period | 500 lost of 10,000 = 5% |
| Inactivity threshold | How long a silence counts as "churned" | 30 days for groceries |
| Propensity | Probability that a customer churns | 65% risk |
| Uplift | Change in churn probability caused by an offer (offer versus no offer) | Churn falls from 20% to 12% because of the offer |
| Cost to serve | Running cost of serving a customer beyond the goods themselves | Shipping, support, payment fees, returns |
| True profit | Revenue less cost to serve less acquisition cost | See Part 5 |

The running thread is one retailer deciding where to spend a loyalty budget. Examples are the retailers used in the course (a bookstore, an electronics retailer, a subscription service); each is introduced where it is used.

## Part 1: Who matters now? RFM segmentation
**Intuition.** Before spending on anyone, rank customers using data you already hold. A bookstore with 20,000 registered customers wants to reward its best 200 today. It does not need a machine learning pipeline; the order ledger already holds three useful signals.

| Dimension | What it measures | What it tells you |
| --- | --- | --- |
| Recency | Time since the last order | Current purchase intent; the strongest single indicator of short-term responsiveness |
| Frequency | Number of orders in a fixed period | Habit and trust; separates one-time bargain hunters from regulars |
| Monetary value | Total spend | Revenue weight; who justifies dedicated service |

**Scoring.** Days, counts and rupees cannot be compared directly, so each is converted to a 1 to 5 score using quintiles (the top 20% of customers on that measure score 5, the bottom 20% score 1). Writing the three scores together gives a code from 555 down to 111. There are $5 \times 5 \times 5 = 125$ possible codes and, with 20,000 customers, 4,000 customers per quintile.

| Customer | Facts | R | F | M | Code | Reading |
| --- | --- | --- | --- | --- | --- | --- |
| A | Bought yesterday, 12 orders this year, average order ₹1,200 | 5 | 5 | 4 | 554 | Premier champion |
| B | Last order 8 months ago, one order, total ₹300 | 1 | 1 | 1 | 111 | Lost: re-engage or drop |
| C | Recent, frequent, moderate spend | 4 | 5 | 3 | 453 | Strong, second tier |
| D | Spent a fortune once, nothing in a year | 1 | 1 | 5 | 115 | At risk, not a top customer |

The digits are independent, which is why customer D looks very different from customer A despite one large purchase.

**From scores to segments.** Sorting the 20,000 bookstore customers by score showed that the top 200 (codes 555 down to 455) are 1% of customers (200 / 20,000) yet generate 40% of annual revenue. Scores map to segments, and each segment gets its own action:

| Segment | Pattern | Action |
| --- | --- | --- |
| Champions | Recent, frequent, high spend | Early access and VIP perks; no discount, they would buy anyway |
| Loyal buyers | Steady, good value | Targeted upsell campaigns |
| At risk | Frequency and spend still high, recency falling | Urgent, well-timed win-back offer; highest-return opportunity |
| Lost | Low on all three | Exclude, or low-cost automated checks |

Segments are behavioural states, not demographics. A champion who stops buying drifts into at risk as recency falls, and returns to champion if won back. Advanced teams add a fourth dimension (RFMC), such as product category or churn risk, which separates true brand advocates from shoppers who buy often only during sales.

```mermaid
flowchart TB
  T[Transaction logs] --> R[Recency score]
  T --> F[Frequency score]
  T --> M[Monetary score]
  R --> S[RFM segment]
  F --> S
  M --> S
  S --> A[Segment-specific campaign]
```

**Worked example: blanket versus targeted.** An electronics retailer emails 50,000 customers one 15% discount. Two percent buy, producing \$100,000 of revenue against a \$2,000 campaign cost, so profit is \$98,000. With RFM the same list splits into 8,000 champions, 12,000 at-risk and 30,000 lost customers:

| Segment | Action | Result |
| --- | --- | --- |
| Champions (8,000) | Early access, no discount; 8% convert at \$100 | $8{,}000 \times 8\% \times \$100 = \$64{,}000$ |
| At risk (12,000) | 20% win-back offer; 6% convert at \$120 | $12{,}000 \times 6\% \times \$120 = \$86{,}400$ |
| Lost (30,000) | Excluded | Saves \$500 of email cost |

Cost falls from \$2,000 to \$1,500, so profit is $64{,}000 + 86{,}400 - 1{,}500 = \$148{,}900$, a rise of 52% over \$98,000. Targeting kept margin on champions and spent only where it could change behaviour.

Before launching, an expected value check does the same arithmetic in advance: segment size × expected win-back rate × order value − campaign cost. For the at-risk group, $12{,}000 \times 6\% \times \$120 - \$500 = \$85{,}900$, a clear green light.

**Limit and bridge.** RFM is a snapshot of past behaviour, recalculated monthly. It says who matters now; it does not explain why someone stopped or predict what they will do. To know whether the customer base as a whole is holding together, we need a retention measure, which is Part 2.

## Part 2: Who stays? Measuring retention and benchmarking it
**Why net growth misleads.** A SaaS (software as a service) start-up has 1,000 active users in January and 1,100 in February. That looks like 10% growth. But marketing brought in 300 brand-new users, so only $1{,}100 - 300 = 800$ of the original January users are still active. The other 200 left. Growth hid a 20% loss. The loyalty rate removes new customers before dividing:

$$\text{Loyalty rate} = \frac{\text{active at end} - \text{new customers}}{\text{active at start}} \times 100\%$$

Here $(1{,}100 - 300) / 1{,}000 = 80\%$. Always split the ending count into survivors and newcomers before celebrating growth.

**Two ways to measure it.**

| Method | How it works | Use it for |
| --- | --- | --- |
| Cohort-based | Follow one fixed sign-up group month by month, adding no new users; builds a decay matrix | Diagnosis: do product changes improve long-term engagement for newer groups? |
| Rolling | Share active in an initial window who are still active in a later window | Quick operational monitoring |

Cohort survival has the same logic as actuaries' survival curves for policyholders.

**Worked example: the meal-kit service.** The dashboard showed a rolling 90-day rate of 55% for three quarters, so leadership assumed all was well. A cohort view showed customers who joined in the last three months were down to 45%. The rolling figure is an average over all active cohorts, and a large, loyal year-old cohort at 85% pulled it up. When the rolling rate is flat while recent cohorts fall, legacy stability is hiding current product friction; as old cohorts shrink, the overall rate will eventually fall.

**Benchmarking.** A rate means nothing alone, so compare in this order: first with your own history, then with outside figures, and only after checking method. An internal trend of 38% (six months ago), 41% (three months ago) and 45% (today) shows steady improvement, a reliable sign of product-market fit whatever an external report says.

An external report may cite 90% against your 78%, which looks like a 12-point gap. Every loyalty metric hides four method choices, and all four must match before comparing:

| Choice | Our 78% | Industry 90% | Match? |
| --- | --- | --- | --- |
| Start point | Paid conversion | Trial sign-up | No |
| Window | 30 days | 14 days | No |
| Definition of staying | Paid subscription | Free trial conversion | No |
| Cohort | All paid users | Restricted cohort | No |

To rescale the window, model decay as $R(t) = R_0 e^{-kt}$, where $k$ is the decay constant (how fast the active share falls). The course restates the 90% at day 14 as about 75% at day 30, turning a 12-point deficit into a 3-point lead (78 − 75). Check: with $R_0 = 100\%$, an exponential through 90% at day 14 gives $0.9^{30/14} \approx 79.8\%$ at day 30, which would put 78% about 2 points behind. The principle (align windows first) holds, but the restated figure depends on the curve used.

Two more tools help. Survival curves (share still active against days, day 0 to 90) show early drop-offs and plateaus that one number hides; curves that do not overlap signal a method mismatch. And cohort mix matters: organic search users retain at 38% and paid-ad users at 28%, so a blended 35% hides a 10-point gap (a 70/30 mix gives $0.7 \times 38 + 0.3 \times 28 = 35$). Split by acquisition channel before comparing.

The method in four steps: verify the internal trend, audit the external method on all four choices, rescale the window or split by segment, and communicate with full transparency.

**Bridge.** Retention tells us how many stayed. To count who left, we must first decide what "left" means.

## Part 3: Who has left, and who is leaving?
**Defining churn.** Churn is customers who cease activity, but activity needs a threshold: how long a silence counts. That threshold must come from how often customers naturally buy.

$$\text{Churn rate} = \frac{\text{customers lost in the period}}{\text{active at start}} \times 100\%$$

A grocery app starts a quarter with 10,000 active customers. Groceries are weekly, so a month of silence is real churn. If 500 make no purchase in the final 30 days, churn is $500 / 10{,}000 = 5\%$. For a fixed cohort and window, loyalty rate + churn rate = 100%; an 85% loyalty rate means 15% churn.

Windows differ by category: about 30 days for grocery delivery, 90 days for a fashion e-tailer, two years for a mattress retailer and three years for an auto dealership. A mattress retailer that used a 90-day rule saw 95% churn, because the natural purchase cycle is 7 to 10 years. Recalibrated to two years, the same customers showed 2.5% churn. The business was healthy; the measurement was broken. The reverse error also occurs: a 30-day rule flags bridge-inspection firms that rent equipment every six months as lost.

**Setting the threshold from data.** Plot a histogram of the gaps between consecutive purchases and set the threshold at the 95th percentile, so only truly abnormal silence counts. A fitness club's arbitrary 60-day rule flagged gym-goers who returned on day 70; moving to 90 days cut false churn signals from 12% to a true 4%. The framework has six steps: define the observation period, identify the category purchase cycle, choose an initial threshold, validate it on inter-purchase gaps, calculate the churn rate, and recalibrate as behaviour shifts. Three myths to drop: churn is universal, definitions are permanent, and high churn always means failure.

**Early warning.** A threshold rule fires only after the customer has gone. Customers withdraw gradually, so the aim is to see the withdrawal while a save is still possible. Four indicator categories cover it:

| Category | Example |
| --- | --- |
| Engagement decline | Visits fall from 4 a week to 1 |
| Transactional decline | Average order falls from \$400 to \$200 |
| Support escalation | Unresolved tickets, negative sentiment |
| Inactivity duration | Speed and extent of absence |

One signal, such as a single ticket, is noise. Several converging in a narrow window are a high-confidence signal. In the course's e-commerce case a high-value customer orders \$400 in week 3; in week 4 visits halve and the order falls to \$200; a delivery complaint goes unanswered in week 5; a second ticket, on quality, arrives in week 6. Automated detection opens an intervention window across weeks 4 to 7, and a personal apology plus a discount brought a new order within 48 hours. A rigid 60-day rule would have fired only around week 9, and outreach in week 10 is too late.

Two ways to combine signals:

| Approach | How | Trade-off |
| --- | --- | --- |
| Rule-based flag | Flag when two or more warning signs appear | Transparent, no machine learning, but treats every signal as equal |
| Weighted risk score | Weight each signal by predictive power (recency decay and support sentiment weigh more than a small dip in visits); updates continuously from green to red | Ranks everyone, so limited budget goes where return is highest |

**Bridge.** Early warning ranks who is at risk. Whether an offer will change what a risky customer does is a separate question.

## Part 4: Who can be saved? Propensity versus uplift
**Risk is not responsiveness.** A propensity model estimates the probability that a customer churns given their features; it is observational and predictive. An uplift model estimates the change in churn probability caused by an intervention, offer group versus control group. A doctor's analogy: a patient with a terminal illness has a high risk of a bad outcome but a drug may do nothing for them; a moderately ill patient may recover on the same drug.

**Worked example.** A company spends \$50,000 on a discount for its 1,000 highest-risk customers, whose historical churn probability was 65%. Churn fell only to 62%. Of the 1,000, 600 were lost causes (leaving because of poor fit or relocation), so no discount could help. Meanwhile 300 medium-risk customers who would have renewed if offered the discount received nothing, because their risk score was only moderate.

Plotting risk against responsiveness gives four groups:

| Group | Risk | Responsiveness | Decision |
| --- | --- | --- | --- |
| Persuadables | High | High | Primary target |
| Lost causes | High | Low | Do not target |
| Sleeping giants | Low | High | Target; a risk-only view overlooks them |
| Low risk, low uplift | Low | Low | Nothing to do |

A second case: a SaaS platform with 5,000 accounts and 10% monthly churn. A propensity model flags 500 high-risk accounts. Trial data show only 150 of them respond, plus 50 medium-risk accounts, so 200 accounts are worth targeting and 350 (500 − 150) are lost causes. Moving budget from those 350 to the 200 responsive accounts raised accounts saved from 24 to 59 with fewer discounts (these two counts are quoted from the course and cannot be derived from the figures given).

**Data needs.** Propensity models can be built from historical data. Uplift models need randomised experiments: offer the incentive to a treatment group, withhold it from a control group, and compare. Building uplift on history alone brings confounding bias and credits marketing for loyalty that would have happened anyway. The rule: use propensity to evaluate risk, use uplift to allocate budget.

**Bridge.** Even a persuadable customer is not worth saving at any price. The last part asks whether the customer is profitable.

## Part 5: Who pays? Cost to serve and true profit
**Revenue is not margin.** An electronics retailer's top account brings ₹200,000 a year and tops the leaderboard. Over 12 months it logged 34 support tickets, returned 40% of purchases and routinely chose expedited same-day delivery at the retailer's expense. Revenue shows what a customer pays, not what they cost.

Cost to serve is the operating expense of fulfilling, supporting and keeping a customer beyond the cost of goods:

$$\text{Cost to serve} = \text{shipping and logistics} + \text{support} + \text{payment fees} + \text{returns} + \text{overheads}$$

These costs vary with behaviour. Two customers buying the same ₹1,000 item differ greatly: a self-service buyer on standard delivery costs almost nothing extra; a high-touch buyer with expedited delivery, three tickets and a return erases the margin. The customer profitability waterfall starts at gross revenue and subtracts product costs, payment fees, shipping and logistics, support and returns, leaving net profit.

**Worked example: two accounts.** Customer A has revenue of ₹200,000 and a 46.6% margin (about ₹93,200). Customer B has revenue of ₹80,000 and a 56.1% margin (about ₹44,900). A earns more rupees through scale; B is nearly ten points more efficient and far less risky to keep. Mapping accounts on revenue against cost gives four groups:

| | Low cost | High cost |
| --- | --- | --- |
| High revenue | Ideal core: lock in loyalty | High maintenance: optimise (self-service, standard delivery, pricing tiers) |
| Low revenue | Efficient volume | Destroys value |

Cost-to-serve data is a blueprint for action, not a reason to abandon customers.

**Adding acquisition cost.** Acquisition cost is the marketing and sales spend needed to win the customer, an upfront investment spread over the relationship. The full equation:

$$\text{True profit} = \text{revenue} - \text{cost to serve} - \text{acquisition cost}$$

| Same ₹50,000 of revenue | Paid ads | Organic referral |
| --- | --- | --- |
| Cost to serve | ₹40,000 | ₹25,000 |
| Operating margin | ₹10,000 | ₹25,000 |
| Acquisition cost | ₹15,000 | ₹5,000 |
| True profit | −₹5,000 | +₹20,000 |

Company averages can hide deeply unprofitable cohorts. In the course's subscription case, paid search supplied 40% of sign-ups but, at ₹40,000 cost to serve plus ₹15,000 acquisition, lost ₹10,000 a customer; moving ₹5 million to referral channels raised profit within two quarters.

**Is loyalty spend worth it?** Test any loyalty spend against the margin it protects. A customer brings ₹100,000 a year at ₹30,000 cost to serve, a margin of ₹70,000 a year. A ₹15,000 dedicated manager who keeps them three years protects ₹210,000 of margin: clearly justified. (The course quotes a return of 8.3 times; the figures give ₹210,000 against ₹15,000, which is 14 times, or 13 times on the net ₹195,000, so use the figures.) A low-margin customer with ₹100,000 revenue and ₹95,000 cost to serve contributes ₹5,000 a year, or ₹15,000 over three years: the same ₹15,000 spend returns nothing net. Keeping every customer indiscriminately destroys capital. Strong companies compute a customer profitability score and set service tiers: dedicated managers and phone support at the top, self-service and chatbots at the bottom. Aligning service cost to profit cut cost to serve by 60% in the course's example.

## How the pieces connect
```mermaid
flowchart TB
  A["RFM: who matters now"] --> B["Loyalty rate: who stays"]
  B --> C["Churn window and early signals: who is leaving"]
  C --> D["Uplift: who can be saved"]
  D --> E["Cost to serve and true profit: who is worth saving"]
  E --> F[Loyalty budget]
```

RFM sorts customers by behaviour. The loyalty rate checks whether the base holds. A category-specific churn definition and early signals say who is slipping. Uplift filters those to the ones an offer can change. True profit filters again to those worth the spend. The loyalty budget goes to customers who pass all of these.

## Common mistakes
- Treating an RFM code as permanent or as a forecast; it is a monthly snapshot of past behaviour.
- Discounting champions, who would have bought anyway.
- Dividing ending users by starting users without subtracting new sign-ups.
- Trusting a flat rolling rate without checking recent cohorts.
- Comparing with an external benchmark before aligning start point, window, definition and cohort.
- Reading high churn as failure, or copying another category's inactivity threshold.
- Acting on a single warning signal, or waiting for the inactivity rule to fire.
- Spending on the highest-risk customers; high risk often means unfixable.
- Ranking customers by revenue, or leaving acquisition cost out of profit.

## Quick recall
**Q: Give the RFM codes for a customer who bought yesterday, has 12 orders and a second-tier ₹1,200 average order, and one who last bought eight months ago, once, for ₹300.**
A: 554 (premier champion) and 111 (lost).

**Q: Active users go from 1,000 to 1,100 with 300 new sign-ups. Loyalty rate?**
A: $(1{,}100 - 300)/1{,}000 = 80\%$; 200 users left.

**Q: Why did a mattress retailer see 95% churn?**
A: A 90-day window against a 7 to 10 year purchase cycle; at two years churn was 2.5%.

**Q: Name the four early warning categories.**
A: Engagement decline, transactional decline, support escalation, inactivity duration.

**Q: Why target by uplift, not propensity?**
A: Risk is not responsiveness; 600 of 1,000 high-risk customers were lost causes.

**Q: True profit for ₹50,000 revenue, ₹40,000 cost to serve, ₹15,000 acquisition?**
A: −₹5,000.

## One-line summary
Spend loyalty budget on customers who matter, are measured with a properly defined retention and churn window, can be changed by an offer, and stay profitable after cost to serve and acquisition cost.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **R-E-T-A-I-N** (Retention, RFM & Profitability)
- **R**ecency, **F**requency, **M**onetary (**RFM**): score 1 to 5 on each; recency is the strongest single indicator of short-term responsiveness.
- **E**xclude new users in retention: subtract new sign-ups so growth does not mask churn.
- **T**une inactivity windows by category: groceries about 30 days, mattresses two years (avoids a false 95% churn).
- **A**im for uplift, not just propensity: skip lost causes, target persuadables and sleeping giants.
- **I**nclude cost to serve (and acquisition cost): high-revenue accounts with heavy returns and support can be net-unprofitable.
- **N**udge early: converging warning signals in weeks 4 to 7 give a window to act before the rule fires.

### Catchy Acronyms & Visual Hooks

| Hook | Stands For | Quick Memory Rule |
| :--- | :--- | :--- |
| **R-F-M** | Recency, Frequency, Monetary | "Recently bought, often bought, big spender" |
| **Uplift groups** | Persuadables, Lost causes, Sleeping giants | "Only pay to persuade the persuadables" |
| **True profit** | Revenue − cost to serve − acquisition cost | "Top-line vanity, bottom-line sanity" |
| **Window rule** | Category purchase cycle | "Match the clock to the product" |
