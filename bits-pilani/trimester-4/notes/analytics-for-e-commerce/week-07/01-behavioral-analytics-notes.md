# Week 7: Behavioral Analytics

## Where this fits
Weeks 5 and 6 looked at single pages and the product range: how a product detail page performs and how merchandising decisions shape what sells. Both treat the shopper as a visitor at one place and one moment. This week asks a wider question: how do customers actually move through the store over days and channels, where do they get stuck, and how should we treat different kinds of customers differently? The answers matter because a store can look healthy page by page and still lose money in the gaps between pages, sessions and campaigns. The sections run in the order an analyst would work: join the events into a journey (Part 1), study the paths inside the site (Part 2), decide which drop-offs are real problems and find their cause (Part 3), and then use observed behaviour to decide who gets which message (Part 4). Week 8 takes the problems found here and asks how to fix them through tested experiments (conversion rate optimization).

## What you will learn
- Join events from different systems into one customer journey and read it as stages and touchpoints.
- Share credit for a sale across touchpoints with three attribution rules and see what each does to budgets.
- Tell a funnel from a flow, read a Sankey diagram, and judge whether a loop is confusion or comparison.
- Separate natural drop-off from leakage with a baseline and a two-sigma alert limit, then root-cause a leak.
- Build behavioural segments and match each one to an offer, including who should be excluded from a discount.

## Key terms
| Term | Plain meaning | Example |
| --- | --- | --- |
| Customer journey | All of one customer's events across stages, sessions, devices and days | Ad on day 1, purchase on day 12 |
| Touchpoint | One point of contact inside a stage | An email click |
| Journey map | Events ordered by time and channel for one user ID | Days on the x-axis, channels on the y-axis |
| Attribution model | The rule that splits credit for a conversion among touchpoints | Last click, equal weight, role-based |
| Flow analysis | Looking at every path users take, not one assumed path | Cart, recipe page, cart |
| Sankey diagram | A flow chart whose link width shows how many sessions took that link | A thick link from search to product |
| Revisit rate | How often a pair of pages is revisited within sessions | Product page and size guide |
| Natural drop-off | The stable, expected exit rate at a step | A steady 30% at plan selection |
| Funnel leakage | A drop-off significantly above its own baseline | 55% against a 30% baseline |
| Upper alert limit | Baseline mean plus two standard deviations ($\mu + 2\sigma$) | 30 + 2 x 1.5 = 33% |
| Root cause | The underlying defect behind a leak, not its first visible symptom | A test suite that skipped old devices |
| Behavioural segment | A group defined by what customers do | Cart abandoners |
| Demographic segment | A group defined by static attributes | 28-year-old women in Pune |
| Exclusion rule | A rule that keeps a segment out of a campaign | No discounts for loyal full-price buyers |

## Part 1: One customer, many sessions
A single session rarely tells the whole story. Take a shopper who buys a laptop backpack. On day 1 she sees an Instagram ad and scrolls past. On day 4 a friend recommends the brand. By day 10 she has searched Google and browsed the site for ten minutes. On day 12 a promotional email arrives and she buys. A dashboard that looks only at the last session sees a 12-minute visit that started from an email and credits the email with the whole \$100 sale. A 12-day decision is read as an instant one.

We will use this shopper as the running example for Parts 1 and 2. Later parts use cases from other retailers, but each asks the same question: what does the data say about real behaviour, judged against the right yardstick?

### Stages and touchpoints
Behaviour is mapped across four stages, which are the same for every customer.

| Stage | What the customer is asking | In the example |
| --- | --- | --- |
| Awareness | Does a solution exist? | Day 1 Instagram ad |
| Consideration | Is this product right for me? | Day 4 recommendation, day 10 search and browsing |
| Purchase | Should I buy now? | Day 12 email, then the sale |
| Post-purchase | Will I stay with this brand? | Ongoing loyalty |

A touchpoint is each discrete contact inside a stage. The example has four touchpoints across three channels. Placing each touchpoint in its stage turns raw logs into a behavioural journey, and it shows that a touchpoint should be judged by its job in the journey, not by its single-session conversion rate.

### Sharing the credit
Because one sale has several touchpoints, we need a rule for splitting the credit. That rule is an attribution model.

| Model | How the \$100 is shared | Consequence |
| --- | --- | --- |
| Last click | \$100 to the day-12 email, zero to the rest | The social ad looks useless and may be defunded |
| Equal weight | \$100 / 4 = \$25 to each touchpoint | Social ads and search are seen as drivers |
| Role-based | Weights by stage: 20% awareness, 40% consideration, 40% conversion | Credit follows each stage's role |

The budget consequence is the real point. A team that trusts last click may cut social advertising because it shows zero direct conversions. Fewer prospects then enter consideration, and weeks later the email's own conversions fall. No model is perfect, but sharing credit by stage is much closer to reality than single-touch credit.

```mermaid
flowchart LR
  A["Day 1: Instagram ad"] --> B["Day 4: friend recommends"]
  B --> C["Day 10: search and browse"]
  C --> D["Day 12: email, purchase"]
```

That tells us why journeys matter and how credit is shared. It does not yet tell us how to build the journey from raw data, which is the next step.

### Building a journey map from data
Ad impressions sit in marketing logs, email clicks in the campaign platform, browsing in web analytics. They look unrelated until they are joined on one unifying key, the user ID. Link every timestamped event to the same customer identifier and events recorded across several systems become the activity record of one customer.

Then order the events in time. Sorting reveals progression and decision speed, and the gaps between events show active interest or lost momentum. Formally, a **journey map** is an ordered set of records (timestamp, channel, event) for one user ID, drawn with time in days on the horizontal axis and channels on the vertical axis.

Take customer 12345. A display ad is seen on day 1. On day 4 she clicks an email and goes straight to a product page, so the email drove her to the site. She browses the sofa page again on day 8 and day 12, then buys. The path covers 12 days, six touchpoints and three channels, with an eight-day browsing loop that shows high interest and hesitation before the transaction.

One map is context. The pattern comes from stacking many. Across 10,000 journey maps, two clusters stand out:

- Cluster B, 35% of users: ad, email, browse, purchase.
- Cluster A, 25% of users: browse the sofa three times over 12 days, then vanish. The stall point is after the third visit.

A stall point is only a symptom, so we form a hypothesis: these customers cannot picture the product's size in their home. The retailer adds an augmented reality (AR) view after the second browse. An A/B test confirms it, with an 18% lift in conversion for the previously stalled cohort. At the scale of millions of customers, nobody can compare paths by hand, so teams use sequence clustering that minimises the edit distance between sequences, grouping similar paths into journey archetypes automatically.

**Bridge.** A journey map spans sessions and channels. Next we zoom inside the site and ask what users do between pages.

## Part 2: Paths inside the site
Part 1 followed one person across time. Here we look at the many paths users take on the site itself, and how to read them without jumping to conclusions.

### Funnel against flow
A funnel counts how many users reached each milestone. It assumes one fixed sequence and measures volume at isolated steps. Suppose 60% of users reach checkout. The 40% who did not are simply "unaccounted for": did they leave, go back to search, or wander off and return?

A **flow** treats navigation as a directed graph of all the sequences users actually follow, including loops, detours and dead ends. The same data changes meaning when split: the cart-stage drop breaks into 8% who exit the session, 4% who loop back to search, and 3% who detour to external pages and return. The data did not change, the lens did. A loop signals hesitation or missing information, a detour signals an unmet need, and an abrupt exit signals hard usability friction.

To build a flow, record each session as a sequence (home page, search, product, recipe page, cart, checkout) without forcing pre-assigned paths. Stack 1,000 sessions and group identical paths by frequency. The result is a Sankey diagram where link width is proportional to the number of transitions from node $i$ to node $j$ over all transitions:

$$w_{ij} \propto \frac{c_{ij}}{c_{\text{total}}}$$

Three shapes matter: a forward split (users branching by choice), a backward curve (a loop where users re-evaluate) and a downward end (a dead end or exit).

### Worked example: a grocery app
In 1,000 grocery-app sessions the funnel shows a 60% checkout rate. The Sankey shows that 15% of users who reach the cart leave for a recipe page and return about ten minutes later to check out. A funnel would read that exit as friction. The timing shows something else: shoppers wanted meal inspiration before buying, and the cart did not support meal planning, so they built a workaround.

The engineers embedded recipe suggestions in the cart instead of fighting the navigation. Flow analysis after launch showed:

| Measure | Before | After |
| --- | --- | --- |
| Cart-to-recipe detour | 15% | 2% |
| Cart dwell time | 12 minutes | 8 minutes |
| Checkout completion | 60% | 68% |

The lesson is to optimise for the pathways users really take, not for an assumed straight line.

### Loops: confusion or comparison?
Revisit counts are usually low and uniform, and then one page pair spikes far above the baseline. The spike catches the eye, but it cannot say whether users are confused or deliberately comparing. The raw frequency graph is identical in both cases. In a software-as-a-service (SaaS) product, users cycling between settings and integrations are checking their configuration, which is careful behaviour, not a failure. So a high revisit rate does not by itself mean flawed design.

A shoe retailer shows how to resolve it. 23% of shopping sessions contain a loop between the product page and the size guide, against a baseline page-pair revisit rate of under 3%, about eight times higher. On paper that looks like broken navigation. Mapping the pages shows the product page is the decision hub and the size guide supplies what is needed to pick a fit. The root cause was that the size tables did not say which country standard they showed, so customers kept re-checking. A header reading "sizes shown in UK sizes by default" cut product-to-size-guide revisits by 55%, from about eight times baseline to 3.5 times. It did not remove them, and it should not: genuine comparison is healthy. Using the source's 3.5 times a 3% baseline, that is about 10.5% of sessions.

Teams follow a context decision tree:

1. Calculate the page-pair revisit rate against baseline.
2. Verify the pages' functional dependencies: does one page naturally feed the other?
3. Cross-reference qualitative feedback and session replays. If feedback shows doubt, fix the information design. If it shows active task execution, preserve the flow.

At scale, sequence pattern mining algorithms such as PrefixSpan extract frequent repeating subsequences and surface hidden multi-step loops. Human judgement stays necessary: mining finds the pattern, context explains it.

**Bridge.** Paths show where users go. Part 3 asks a sharper question: when users leave a step, is that normal or a sign something broke?

## Part 3: Is this drop-off normal, and if not, why?
Every funnel step loses some people. Treating all losses as defects wastes effort, so we judge each drop-off against its own history.

### Natural drop-off and leakage
Think of a funnel as a water bucket. Evaporation is expected and steady: that is **natural drop-off**. A crack is a **leak**.

- Natural drop-off is the baseline exit rate in steady conditions. It is the historical sample mean $\mu$ over a stable window, such as 90 days, excluding known incidents and major promotional distortions.
- Leakage exists if and only if the current rate minus $\mu$ is significantly greater than zero.

The raw percentage does not decide it: 50% may be healthy at a high-friction sign-up step and alarming at a confirmation button. Every step has its own baseline, so comparing 25% at account activation with 10% at email verification is meaningless.

A subscription service shows this. 30% of users select a plan but drop before payment. Many teams would call that a defect, but it held steady across 52 consecutive weeks, so it is the baseline for natural friction. Then the payment-step drop-off jumps from 30% to 55%. Because the baseline was known, the team treated the 25-point jump as a failure at once. A third-party payment gateway outage was silently declining one card network's transactions, and the baseline localised the incident within 24 hours.

### The two-sigma alert
To detect leaks without relying on eyeballing, compute the standard deviation $\sigma$ of the historical drop-off rates and set an upper alert limit:

$$\text{limit} = \mu + 2\sigma$$

For the subscription funnel, with a 90-day mean of 30% and $\sigma = 1.5\%$, the limit is $30 + 2 \times 1.5 = 33\%$. The 55% result is far above 33%, so the alert fires. For systems that change over time, use rolling baselines that follow seasonal trends and organic growth.

When an alert fires, run this diagnostic workflow:

| Step | Action |
| --- | --- |
| 1 | Verify data integrity (rule out reporting errors) |
| 2 | Check system logs for technical disruptions such as gateway outages |
| 3 | Review recent user-experience changes and deployments |
| 4 | After the fix, confirm the drop-off returns below the two-sigma limit |

### Finding the root cause
The alert says that something is wrong, not what. The four-step framework narrows it down.

1. **Map what changed.** Leaks rarely appear spontaneously; releases, traffic shifts or third-party changes almost always come first. Place every deployment log and traffic shift beside the exact onset time of the drop. Events after the leak began are filtered out.
2. **Isolate the affected segment.** A leak rarely hits everyone equally, so split the funnel by device, operating system or traffic source.
3. **Combine quantitative and qualitative evidence.** When the drop in one segment lines up with error logs and support tickets, a hypothesis becomes a confirmed diagnosis.
4. **Apply a targeted fix and validate it by measurement.**

An electronics retailer's checkout conversion fell by about 20% after app version 3.2.1. Following the steps:

1. The update went live six hours before the drop.
2. Current iPhones were normal, but legacy devices on iOS 11 dropped by 65%.
3. iOS 11 checkout conversion fell from 14.2% to 4.9% (relative drop $(14.2 - 4.9)/14.2 \approx 65\%$). Session reviews showed taps on checkout not registering, and 20 support tickets reported an unresponsive payment button.
4. A hotfix restored the legacy touch handlers, and two hours later iOS 11 conversion was back at 14.1%.

The five whys go past the symptom: the button was unresponsive; update 3.2.1 changed the touch-event bindings; the code was incompatible with iOS 11; automated quality assurance (QA) skipped legacy devices; the test suite excluded older operating-system images. The true root cause is a gap in the testing setup, not the button.

Express a drop in a headline metric as a relative decline. If checkout conversion falls from 42% to 34%, the relative decline is $(42 - 34)/42 \approx 19\%$ (the source states about 18%; the arithmetic gives 19%).

In an organisation, several workflows run in parallel: product analytics isolates segments, engineering checks the release scope, QA isolates error logs and support collects complaints. An incident commander combines them into one diagnostic matrix. Two pitfalls matter:

- **Correlation is not causation.** A release and a leak that coincide do not prove the release caused it. Segment alignment must match: if an update changed Android navigation but checkout drops equally on all devices, the deployment is a false lead.
- **A deployed fix is a hypothesis until re-measured.** Without measurement, hidden failures such as rollbacks or caching glitches stay invisible.

**Bridge.** So far every customer was treated as part of a crowd. Part 4 asks who the customers are, and how that should change what we send them.

## Part 4: Segment by what customers do
### Demographic against behavioural
Take two customers, both 28-year-old women living in Pune earning ₹60,000 a month. A demographic system puts them in one bucket and assumes the same preferences. Their histories disagree. Customer A buys only in 20%-off clearance events and abandons full-price carts. Customer B buys at full price four times a year, never uses a code and writes detailed reviews. A discount for B wastes margin, and full-price highlights do not convert A. Treating them alike hurts both.

| | Demographic segmentation | Behavioural segmentation |
| --- | --- | --- |
| Groups customers by | Static attributes: age, gender, location, income, family status | Tracked actions: purchase frequency, discount sensitivity, browsing time, cart abandonment, engagement |
| Strength | Cheap and easy to collect; a macro snapshot | Measures observable intent; predicts future actions far better |
| Weakness | Weakly predictive of real-time buying decisions | Needs tracking infrastructure and continuous processing |

Customer A gets clearance alerts; customer B gets exclusive product drops and a VIP loyalty invitation.

### Batch against real time
Timing matters as much as grouping. A customer browses for five minutes, adds three items and leaves. A legacy system recomputes segments in an overnight batch job at 2 a.m., so the cart-abandonment email arrives ten hours later, after the customer has moved on. A real-time pipeline instead captures the exit as an event within milliseconds and changes the customer's state from browser to cart abandoner. The engine acts while intent is high, with an exit-intent pop-up offering free shipping or a message within an hour. When the customer buys, the profile is marked as converted via the reminder.

Formally the segment $s_t$ is a continuous function of recent actions, session context and history. Real-time updates give 15 to 30% more cart recovery than overnight batches.

### Matching offers to segments
With segments defined, each one needs a different message because each faces a different barrier.

| Segment | Signal and barrier | Matched offer |
| --- | --- | --- |
| Cart abandoners | About 95% purchase intent, stall at checkout over minor friction | Gentle reminder, minimal incentive |
| Browsers | Visit repeatedly, never add to cart; barrier is confidence and perceived risk | Social proof, first-purchase guarantee, not price cuts |
| Deal hunters | Driven by price and urgency | Discounts, watching margin |
| Loyal repeaters | High brand trust, buy often at full price | Recognition: VIP early access and tiered access, not a discount |

A good message combines the segment's demonstrated action, its main psychological driver and a value proposition that removes friction without hurting equity. Consider a campaign to 18,000 customers.

| Segment | Customers | Response | Conversions | Revenue |
| --- | --- | --- | --- | --- |
| Cart abandoners | 2,000 | 15% | 300 | \$15,000 |
| Browsers | 8,000 | 8% | 640 | \$28,800 |
| Deal hunters | 5,000 | 22% | 1,100 | \$44,000 |
| Loyal repeaters (VIP early access) | 3,000 | 18% | 540 | \$35,100 |
| Total, matched offers | 18,000 | | 2,580 | \$122,900 |

A blanket discount to everyone with a flat 12% response gives \$103,680. Matching lifts revenue by \$19,220, or 18.5%. Exclusion shows why the loyal group matters: had they received the standard 20% discount instead of VIP access, conversion would fall to 12%, giving \$23,400 (3,000 x 12% = 360 conversions at \$65), about a third less than \$35,100. Discounting full-price buyers erodes margin and brand prestige, so excluding them protects long-term value.

Behavioural segments are never final. Browsers become repeaters, and loyal customers turn price-sensitive in downturns. Continuous audits of transaction data and firm exclusion rules keep targeting accurate.

## How the pieces connect
```mermaid
flowchart TD
  M["Join events by user ID: journey map"] --> P["Paths and flows: clusters, loops"]
  P --> L{"Drop-off vs own baseline"}
  L -->|"within mu + 2 sigma"| N["Natural drop-off: accept or tune"]
  L -->|"above the limit"| I["Root-cause: what changed, which segment"]
  I --> F["Fix and re-measure"]
  M --> S["Behavioural segments"]
  S --> T["Matched offers and exclusions"]
```
The user ID makes the journey possible. Paths show where behaviour is unusual, baselines say whether the unusual is a problem, root-cause work finds the defect, and behavioural segments decide who receives which response. Week 8 picks up from here: once you know where and why customers stall, how do you design and test a fix?

## Common mistakes
- Giving all credit to the last click and then cutting the early channels that created the demand.
- Treating one customer's journey as typical, or acting on a cluster before an A/B test confirms the explanation.
- Reading every exit from a step as lost conversion without checking where users went and whether they returned.
- Treating a high revisit rate as a defect and removing healthy comparison.
- Calling a stable drop-off a defect, or comparing the drop-off of two different steps.
- Blaming the nearest release without checking that the affected segment matches, or stopping at deployment instead of at metric recovery.
- Assuming customers with identical demographics will respond to the same offer, or sending one discount to all.
- Leaving segment rules unchanged while behaviour shifts.

## Quick recall
**Q:** Why does a single-session view mislead? **A:** It credits only the last click; the 12-minute session ended a 12-day journey whose earlier touchpoints built the intent.
**Q:** How is \$100 shared under the three models? **A:** Last click \$100 to one touchpoint; equal weight \$25 each of four; role-based 20%, 40%, 40% by stage.
**Q:** What is a journey map? **A:** Timestamped channel events joined by user ID, plotted as days against channels.
**Q:** What did 10,000 journeys show? **A:** Cluster B (35%) converts via email; cluster A (25%) stalls after three browses; an AR view gave +18%.
**Q:** Funnel against flow? **A:** A funnel counts who reached a milestone; a flow shows the sequences taken, including loops, detours and dead ends.
**Q:** 23% of sessions loop between product page and size guide. A problem? **A:** Not by itself; check baseline, page dependencies, feedback and replays. A UK-sizes header cut revisits 55%.
**Q:** Leakage against natural drop-off? **A:** Leakage is a rate significantly above the step's own baseline $\mu$; limit is $\mu + 2\sigma$ (33% for 30% and 1.5%).
**Q:** Four root-cause steps? **A:** Map what changed, isolate the segment, combine evidence, fix and validate.
**Q:** Behavioural against demographic? **A:** Actions predict intent better than static attributes; real-time updates give 15 to 30% more cart recovery than batch.
**Q:** Matched offers against blanket discount? **A:** \$122,900 against \$103,680 (+18.5%).

## One-line summary
Behavioural analytics joins events into full journeys, reads paths and loops with context, judges drop-offs against their own baselines before root-causing leaks, and targets segments defined by actions, ideally in real time.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **J-O-U-R-N-E-Y** (Behavioral Analytics)
- **J**oin identities: stitch events by user ID into one journey
- **O**rder in time: map touchpoints by day and channel
- **U**ncover stalls: use path and flow analysis to see loops, detours and exits
- **R**ule out natural drop: judge each step against its own baseline ($\mu + 2\sigma$)
- **N**ame the cause: what changed, which segment, evidence, then validate
- **E**xperiment: test the fix before trusting it
- **Y**ield to behaviour: segment by actions and match offers, not demographics

### Catchy Hooks
| Concept | Hook | Quick memory rule |
| --- | --- | --- |
| Leakage vs natural | Bucket: evaporation vs crack | Steady loss is natural; a sudden rise above $\mu + 2\sigma$ is a leak |
| Journey map axes | Time x Channel | Days on the x-axis, channels on the y-axis, one user ID |
| Funnel vs flow | Count vs route | Funnel counts milestones, flow shows the route |
| Segment offers | Match the barrier | Reminder, proof, discount, recognition |
