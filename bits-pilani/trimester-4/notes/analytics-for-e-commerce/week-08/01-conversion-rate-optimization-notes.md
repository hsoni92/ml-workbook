# Week 8: Conversion Rate Optimization (CRO)

## Where this fits
Week 7 ended with a diagnosis: behavioural analytics shows where journeys stall, where drop-off rises above its baseline and which segments are affected. Diagnosis alone does not make money. This week asks how to turn those findings into fixes that are tested, measured and ranked, so that the store converts more of the visitors it already has. The sections follow one working cycle. First the idea and the levers (Part 1), then the biggest leak in most stores, cart abandonment, and how to measure recovery honestly (Part 2), then the evidence from user behaviour that explains why people leave (Part 3), and finally how to turn that evidence into testable hypotheses and rank them (Part 4). The next weeks widen the lens to the whole customer relationship: week 9 follows customers over time and measures what each one is worth.

## What you will learn
- Describe CRO as a repeating cycle (diagnose, hypothesise, test, learn) and explain why many small tested wins beat one big redesign.
- Classify a barrier as friction, trust or relevance and choose an isolated fix.
- Measure cart abandonment at the blended, step and segment level, and adjust it for carts with no purchase intent.
- Separate the real effect of a recovery campaign from buyers who would have returned anyway, using a holdout group.
- Use heatmaps, scroll maps and session recordings to form a fix, and confirm it with data before building.
- Write a testable hypothesis and rank competing experiments with the ICE score.

## Key terms
| Term | Plain meaning | Example |
| --- | --- | --- |
| Conversion rate | Share of visitors who complete a target action | 50 buyers from 1,000 visitors = 5% |
| CRO | Conversion rate optimization: systematically raising that rate | Testing a guest checkout |
| Test velocity | Number of experiments completed per month | Ten per month beats one per year |
| Friction, trust, relevance | The three levers: effort, reassurance, fit with intent | Forced sign-up, missing reviews, wrong product |
| Cart abandonment | Carts started but not completed | 1,000 carts, 342 purchases |
| Holdout group | A comparable group that gets no intervention | Abandoners who receive no email |
| Incremental lift | Treatment rate minus holdout rate | 12% - 9% = 3 points |
| Heatmap | Click density drawn as colour | Red clusters on a product photo |
| Scroll map | Share of visitors who reach each part of a page | 30% reach the reviews |
| Rage click | Three or more clicks on one element within two seconds | Tapping a button that does nothing |
| Hypothesis | A prediction naming problem, change and expected outcome | "Because 60% leave unscrolled, if we move the button..." |
| ICE score | Impact, confidence and ease, combined to rank experiments | 3 x 4 x 5 = 60 |

## Part 1: What CRO is and what it pulls on
### The metric and the cycle
Conversion rate is the share of visitors who complete a target action such as a purchase:

$$\text{Conversion rate} = \frac{\text{conversions}}{\text{visitors}} \times 100\%$$

With 1,000 visitors and 50 purchases the rate is 5%. Moving it from 5% to 6% means 60 buyers instead of 50, which is 20% more buyers from the same traffic and no extra advertising spend. CRO is the disciplined process of raising that rate. It treats every interface change as a hypothesis to test, not a taste to be implemented.

Its engine is a four-stage cycle.

```mermaid
flowchart LR
  D["Diagnose"] --> H["Hypothesise"]
  H --> T["Test"]
  T --> L["Learn"]
  L --> D
```

| Stage | What happens |
| --- | --- |
| Diagnose | Analytics and session recordings show where users meet friction and drop off |
| Hypothesise | The observation becomes a structured prediction, for example "earlier shipping estimates will lower abandonment by removing surprise costs" |
| Test | A controlled split test checks the prediction on real behaviour without risking all revenue |
| Learn | Check for a statistically significant lift; deploy winners, drop losers, keep the insight |

The loop back from Learn to Diagnose is what makes it a flywheel: failed experiments are not repeated, and each test goes after a higher-leverage friction point.

### Why many small tests win
Compare two furniture retailers over one year. Retailer A runs 11 small tests; seven fail and four win (gains of +1.2, +0.8, +2.1 and +1.5), and by month 12 it reports a 14% lift in checkout completion. Retailer B spends four months building one complete redesign based on internal opinion and launches it in month five. The redesign changes dozens of elements at once, the conversion line stays flat, and nothing can be isolated or learned. (The four itemised gains add to 5.6, so the reported 14% must include effects that the source does not itemise; the point is the contrast, not the sum.)

The habit behind Retailer A is test velocity, the number of experiments completed per month. Ten disciplined tests a month learn faster than one perfect test a year. Google is said to have tested 41 shades of blue for its ad links, reportedly worth about \$200 million a year.

### Three levers
Each experiment needs a target. Nearly every conversion barrier is one of three things:

| Lever | Meaning | Examples |
| --- | --- | --- |
| Friction | Anything that raises the user's effort | Complex forms, hidden navigation, mandatory accounts, slow loading |
| Trust | Signals that reduce perceived risk | Reviews, clear returns, transparent pricing, security certificates |
| Relevance | The right offer for the right person at the right moment | Matched recommendations, clear messaging, segmented landing pages |

Friction is hard to see because users rarely complain; they simply leave. Trust does not change the product, it validates the business. Relevance matters because a store with zero friction and full trust still fails to convert an irrelevant offer. The levers work together: perfect relevance and trust fail if checkout friction is insurmountable.

A bookstore shows the first lever. Its checkout forced customers to create an account, meet password rules and verify credentials before they saw the order total. It removed mandatory account creation and offered a guest checkout, changing nothing else. Completion rose by double digits within 30 days with no price, marketing or visual change. Removing effort let existing intent flow, which is why friction reduction is usually the fastest and cheapest lever.

Some teams add a fourth lever, urgency: a real, time-sensitive reason to decide now, such as an honest stock threshold ("only two left") or a genuine sale deadline. It beats procrastination but rests on trust. Fake countdown timers or false low-stock warnings may give a brief spike; customers soon see through them, and the result is lost lifetime value, bad reviews and lasting reputational damage.

To apply the levers consistently, use a four-step framework: diagnose the primary barrier (friction, trust or relevance); choose one isolated intervention that targets it; set a baseline metric and run an isolated test; measure, document the learning and iterate.

**Bridge.** The levers tell us what kinds of problems to look for. The most expensive place to look is the checkout, where intent is already high.

## Part 2: Cart abandonment and recovery
### One number, three levels
Suppose a store sees 68% of carts abandoned. That looks typical, but one summary number confirms that revenue leaks and hides where. We use three levels, each answering a different question.

| Level | Question | Use |
| --- | --- | --- |
| Blended rate | How much do we lose overall? | Monitoring and benchmarks |
| Step level | At which stage? | Locating friction |
| Segment level | Who is losing? (device, source, customer type, cart value) | Targeting the fix |

The store we follow has 1,000 carts. 650 move on to shipping information, 422 reach payment options and 342 complete the purchase.

$$\text{Blended abandonment} = \frac{\text{carts started} - \text{completed}}{\text{carts started}} = \frac{1000 - 342}{1000} = 65.8\%$$

For a step, the rate is the share of users entering that step who do not proceed:

$$\text{Step abandonment} = \frac{\text{entering the step} - \text{proceeding}}{\text{entering the step}}$$

| Transition | Calculation | Rate |
| --- | --- | --- |
| Cart to shipping | (1,000 - 650) / 1,000 | 35.0% |
| Shipping to payment | (650 - 422) / 650 | 35.1% |
| Payment to purchase | (422 - 342) / 422 | 19.0% |

(The source states 42.8% for the shipping-to-payment step, which its own counts do not give; the formula gives 35.1%.) The table already steers effort. A redesign of the payment gateway would address only the 80 carts lost at that last step, under an eighth of the 658 carts lost overall.

### Segments and an honest baseline
Splitting by device finds a divergence the blended rate hides. At the shipping step, 260 desktop users enter and 182 proceed, so 30% abandon. On mobile, 160 enter and 84 proceed, so $(160 - 84)/160 = 47.5\%$ abandon, about 1.6 times the desktop rate. That points to mobile-specific causes such as unexpected shipping fees with no easy way to enter a promo code, or cramped layouts. (The source also gives overall desktop and mobile rates of 32% and 30%, from completion counts that do not match the 342 above; treat that split as illustrative.) On an impact matrix that crosses step volume with abandonment rate, mobile shipping lands in the urgent top quadrant.

Not every abandoned cart is a lost sale. Suppose 180 carts hold a single item left idle for more than seven days, which is wishlist-style bookmarking, not active intent. Removing them leaves 820 carts with purchase intent, so the intent-adjusted rate is $(820 - 342)/820 = 58.3\%$. That is a more honest baseline for optimisation.

A hospital supplier's case shows segments at work: of a 68% abandonment, 45% of buyers left at the final freight-fee disclosure, and regional clinics produced 80% of that shipping-fee abandonment. The fix targets one fee and one segment, not the whole checkout.

### Measuring recovery honestly
Once we know where carts are lost, a common response is a reminder email. A homeware brand emails abandoners three hours later and 12% of them convert within a week. That looks like a win, but crediting every converted cart to the email confuses correlation with causation. Many of those customers would have returned anyway.

The fix is a holdout group: withhold the email from a comparable set of abandoned carts. Of 10,000 carts, 900 uncontacted customers (9%) still convert. So:

$$\text{Incremental lift} = \text{treatment rate} - \text{holdout rate} = 12\% - 9\% = 3 \text{ percentage points}$$

The email did not cause 12% of users to buy; it caused 3 points. In money, 3% of 10,000 carts is 300 extra orders, and at an average order value of \$80 that is $300 \times 80 = \$24{,}000$ of true incremental revenue, before subtracting campaign costs. A holdout feels costly because it withholds messages from potential buyers, but the small revenue it gives up protects the much larger spend that would otherwise go to tactics with zero lift.

Real recovery programmes are sequences of email, push notification and discount, and each step needs its own control.

| Sequence | Total lift |
| --- | --- |
| Email alone | 2% |
| Email + push notification | 4% |
| Email + push + 10% discount offer | 6% |
| Add an extra push at 72 hours | 6% (no added lift) |

Each of the first three messages adds two points, while the fourth adds nothing and only clutters the inbox. Returns also diminish as a tactic scales: early responders convert cheaply, while late-stage prospects need more spend for less gain. Plotting spend against lift shows a curve that steepens and then flattens, and the flattening point is where to cap the budget.

**Bridge.** The numbers say where carts leave and what a recovery tactic is truly worth. They do not say why people leave, which is the job of user-experience evidence.

## Part 3: Seeing why users leave
### Three tools
A dashboard may say 1,000 monthly visitors and a 15% conversion rate, so 150 purchased. What happened to the other 850 is invisible. User-experience (UX) analytics adds micro-behaviour (position, hover time, scroll depth) on top of the page.

| Tool | What it shows | Limit |
| --- | --- | --- |
| Heatmap | Click density as a colour scale: hot red for many clicks, cool blue for few | Aggregates endpoints, not sequence |
| Scroll map | Share of visitors reaching each depth of the page; the top reaches nearly 100% and reach decays | Says nothing about intent |
| Session recording | One visitor's timed journey: pauses, backtracking, input retries | One person, so only a clue |

Content below the 30% reach line is effectively invisible to seven in ten visitors, however good its design. Recordings also separate real interest from confusion: high click density may be either. A rage click, the same element clicked three or more times within two seconds, signals an interface that looked interactive but did not respond, and automatic detection turns hundreds of manual reviews into instant friction alerts.

### A worked case: the serum page
A best-selling skin-care serum page gets 5,000 visits a month but only 12% add to cart, against an 18% industry benchmark. The heatmap shows heavy clicking on the product photo and price and cold zones below. The scroll map explains why: 85% of visitors see the top section, but only 30% reach the ingredients and reviews. Replays show users hesitating at the price, searching briefly, and leaving without scrolling. The hypothesis is that visitors like the image but need ingredient and social-proof verification before committing. The team lifts a condensed ingredient badge and three review snippets into the top viewport and runs an A/B test. Add-to-cart rises from 12% to 14.2%, a relative gain of about 18%.

### From one recording to a ranked fix
One recording is a clue, not proof. A four-stage workflow turns a clue into a fix.

1. **Observe.** A designer watches a user hover over a small text link labelled "size guide" four times in 20 seconds, never click it, and abandon the cart.
2. **Confirm.** Heatmap data and event logs across thousands of sessions show that 38% hover repeatedly without clicking. A pattern in only 1 to 5% of sessions is a hypothesis; 30 to 40% is evidence. 38% clears the threshold. The 30 to 40% bar balances speed against certainty: waiting weeks for 90% statistical confidence is analysis paralysis, while acting on a 10% sample risks shipping ineffective changes.
3. **Specify.** "Make the size guide clearer" cannot be built or judged. "Replace the text link with a high-contrast, labelled button with a ruler icon" can.
4. **Prioritise.** Funnel data shows 760 users a week reach this point, a top-tier priority. After a week of tracking, size-guide clicks are up 65% and cart completions up 12%.

With several confirmed issues, place them on a business impact matrix with user volume on one axis and revenue risk on the other. A friction point affecting 50% of low-intent browsers matters less than a bug blocking 8% of high-value checkouts, so the high-volume, high-risk quadrant is fixed first. A friction log, with timestamped entries of page, user action and suspected cause, lets the team collect observations without endless review meetings, and high-frequency patterns rise to the top.

**Bridge.** We now have well-evidenced problems. The last part turns each into an experiment and chooses the order.

## Part 4: From problem to ranked experiment
### Writing a testable hypothesis
"Make checkout better" produces misaligned builds and unmeasurable results. A testable hypothesis has three parts:

1. A problem grounded in data (analytics, recordings, heatmaps), not intuition.
2. A concrete change that developers can build without guessing.
3. An expected outcome that defines success before the test: one primary metric, a direction, a size and a time frame.

The template is: because [data], if we [change], then [metric] will [direction and size] within [time].

Compare two teams updating a product page. Team A declares "make the product page better" and ships arbitrary aesthetic tweaks. Conversion fluctuates slightly, and with no isolated variable or baseline nobody can say whether the change helped, so nothing is learned. Team B observes that 60% of mobile visitors leave without scrolling past the first photo, because the price and buy button sit below the fold. It moves them above the first image and predicts a 5 to 10% relative lift in the mobile add-to-cart rate within a strict two-week window. Either result teaches something.

Committing to the target and window before launch matters. If metrics are judged only afterwards, it is tempting to call a 0.5% change a win or to stretch the window forever.

### Choosing what to test first
A team may have 12 promising hypotheses and budget for four. Without a rule, choices follow novelty, seniority or the loudest voice, and a three-month experiment that fails delays three simpler wins. The ICE framework, attributed to growth practitioner Sean Ellis, scores each hypothesis on three factors, each from 1 to 5:

| Factor | Question | Scale |
| --- | --- | --- |
| Impact | If true, how much will the key metric improve? | 1 negligible, 5 game-changing |
| Confidence | How sure are we, based on research, data or past tests? | 1 speculative, 5 strongly supported |
| Ease | How little effort is needed (engineering, design, QA, analytics set-up)? | 5 days of work, 1 months of work |

Ease is inverted, so a higher score means less effort and should raise priority. The score is therefore a product:

$$\text{ICE} = \text{Impact} \times \text{Confidence} \times \text{Ease}$$

Take two candidates. A is a full checkout redesign expected to cut abandonment by 5%: impact 4, confidence 2 (little research), ease 1. B simplifies one confusing form error message, expected to cut form errors by 2%: impact 3, confidence 4, ease 5.

| Hypothesis | Impact | Confidence | Ease | ICE (product) |
| --- | --- | --- | --- | --- |
| A: redesign | 4 | 2 | 1 | 8 |
| B: error message | 3 | 4 | 5 | 60 |

B ranks first. (The source speaks of impact x confidence / ease, which gives 8 for A and 2.4 for B and would favour the hard project; that contradicts ease being inverted, so the product form is used here.) The score is a decision aid, not a rule: B takes one week and delivers quick learning that sharpens the assumptions behind the larger redesign. Larger organisations often use RICE, which adds Reach, the number of users who see the change in a period, so site-wide improvements are judged fairly against isolated patches.

## How the pieces connect
```mermaid
flowchart TD
  A["Levers: friction, trust, relevance"] --> B["Measure: blended, step, segment abandonment"]
  B --> C["Explain: heatmap, scroll map, recording, 30% rule"]
  C --> D["Hypothesis: problem, change, outcome"]
  D --> E["Rank with ICE"]
  E --> F["Test with a control, then recovery measured as lift"]
  F --> A
```
The levers say what kind of problem to expect. Step and segment rates locate it, UX tools explain it, a hypothesis turns it into a testable change, ICE orders the queue, and a control group tells you whether the change really worked. The result feeds the next diagnosis. Week 9 applies the same measure-against-a-baseline thinking to customers over time.

## Common mistakes
- Changing many things at once and launching without a control, so a flat result teaches nothing.
- Fixing one lever and ignoring the others, or inventing urgency.
- Redesigning a stage because the blended abandonment rate is high, instead of locating the step and then the segment.
- Reporting the headline recovery rate as the campaign's effect.
- Reading high click density as success when it may be confusion.
- Acting on one recording, or writing a vague ticket that cannot be tested.
- Moving the goalposts after seeing results.
- Dividing by ease in an ICE score, which favours the hardest projects.

## Quick recall
**Q:** Four CRO stages? **A:** Diagnose, hypothesise, test, learn, with learning feeding the next diagnosis.
**Q:** Gain from 5% to 6% on 1,000 visitors? **A:** 50 to 60 buyers, 20% more.
**Q:** Classify a forced sign-up, no returns policy, a mismatched recommendation. **A:** Friction, trust, relevance.
**Q:** With 1,000, 650, 422 and 342, what are the blended and shipping-to-payment rates? **A:** 65.8% and 35.1%.
**Q:** 12% emailed, 9% holdout. Lift and value on 10,000 carts at \$80? **A:** 3 points; 300 orders; \$24,000.
**Q:** Why cut a fourth message in a 2%, 4%, 6% sequence? **A:** It adds no lift and only clutters.
**Q:** Which tool for where, how far, what sequence? **A:** Heatmap, scroll map, session recording.
**Q:** When does one recording become a fix? **A:** When 30 to 40% of sessions show it, then a specific change is written and ranked.
**Q:** Score A (4, 2, 1) and B (3, 4, 5). **A:** 8 and 60; run B first.

## One-line summary
CRO compounds small, controlled wins: find the friction, trust or relevance gap, measure abandonment by step and segment, prove recovery against a holdout, confirm UX evidence before acting, and rank pre-committed hypotheses with ICE.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C-R-O-W-N** (Core CRO Loop)
- **C**onversion levers: **Friction, Trust, Relevance**, fix the leak before buying more traffic
- **R**ecovery and true lift: measure incremental lift against a **holdout**, not raw recovery
- **O**bserve UX behaviour: **heatmaps** (where), **scroll maps** (how far), **recordings** (what sequence, rage clicks)
- **W**rite testable hypotheses: because [data], if we [change], then [metric] will [move] within [time]
- **N**umber and rank with **ICE**: Impact x Confidence x Ease (ease inverted, 5 = easiest)

### Catchy Hooks
| Hook | Stands for | Quick memory rule |
| :--- | :--- | :--- |
| F-T-R | Friction, Trust, Relevance | "Fix The Road": the three levers of every checkout and landing page |
| I-C-E | Impact, Confidence, Ease | "ICE it before you slice it": score before building |
| Abandonment | 1 - completed / carts started | Decompose by step, then by segment |
| Holdout rule | True lift against raw recovery | "No holdout, no credit" |
