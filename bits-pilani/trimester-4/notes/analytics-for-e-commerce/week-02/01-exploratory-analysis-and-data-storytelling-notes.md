# Week 2: Exploratory Analysis and Data Storytelling

## Where this fits

Week 1 followed a customer action from a tap to a dashboard and showed how governed events keep the data trustworthy. Once the data is flowing, an analyst still has to answer two questions before anyone makes a decision. Is this data telling the truth, and how do I explain what it says so that someone acts on it? This week covers both. The first half is about looking at the data: checking its shape, cleaning out junk, choosing between numbers and text, finding products that sell together, and catching unusual events. The second half is about communicating what you found. Week 3 builds on this by turning these checks into standing dashboards, KPIs (key performance indicators) and funnels.

The running thread is **one online store's quarterly review**. We start with an average order value that looks wrong, find out why, explain a spike in returns, improve a product page, watch the store's live order stream, and finally present all of it to the executive team.

## What you will learn

- Apply Tukey's four-step exploration (range, shape, categories, relationships) before trusting an average.
- Find outliers with the IQR rule and separate test data from real behaviour.
- Decide when structured data answers a question and when text (reviews, chats) is needed.
- Compute co-purchase percentage, support and lift, and say which product pairs are genuinely linked.
- Tell signal from noise in a live metric using a fixed threshold or a rolling Z-score.
- Turn a number into a short story (context, insight, recommendation) and draw a chart that passes a three-second test.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| EDA (exploratory data analysis) | Looking at data in several ways before modelling or reporting | Plot order values before quoting an average |
| Mean and median | Mean is the sum divided by the count; median is the middle value | Mean order Rs. 2,150, median Rs. 850 |
| Quartiles (Q1, Q3) | Values below which 25 and 75 per cent of the data fall | Q1 Rs. 600, Q3 Rs. 1,500 |
| IQR (interquartile range) | Q3 minus Q1, the spread of the middle half | Rs. 900 |
| Outlier | A value far from the rest | A Rs. 50 lakh order |
| Schema | The fixed set of columns and data types of a table | Order ID (integer), amount (currency) |
| Affinity | How strongly two products are bought together | Laptop and laptop bag |
| Lift | How much more often a pair occurs than chance would predict | Lift of 3.6 |
| Z-score | Distance from the recent mean in standard deviations | Z = 3 means 3 standard deviations above |
| Data-ink ratio | Share of a chart's ink that shows data rather than decoration | Fewer grid lines raise it |

## Part 1: Look before you trust a number

### The four steps

A fashion brand reports an average order value (AOV) of Rs. 2,150. That suggests a premium customer base. The median order is only Rs. 850. A few corporate gifting orders, some above Rs. 50,000, pull the average up, while the typical shopper spends far less. A premium marketing campaign would have targeted a segment that barely exists.

The statistician John Tukey advised looking at the shape of the data first and asking questions later. In practice that is four checks, from broad to fine, and no summary number is trusted until all four are done:

```mermaid
flowchart LR
  R["1. Range"] --> S["2. Shape"] --> C["3. Categories"] --> Rel["4. Relationships"]
```

| Step | Action | What it reveals | In the fashion example |
| --- | --- | --- | --- |
| Range | Compute minimum, maximum, mean, median | Boundaries, and whether extremes are physically plausible | Mean Rs. 2,150 against median Rs. 850 |
| Shape | Plot the distribution | Symmetry, skew, several peaks | A big cluster under Rs. 1,000 and a tail past Rs. 50,000 |
| Categories | Split into logical groups | Whether segments behave differently | Region, product line, channel |
| Relationships | Check correlations | What drives an outcome | Delivery distance against delivery time |

The result is two different customer profiles, typical retail shoppers under Rs. 1,000 and bulk corporate buyers, each needing its own plan.

### The five-number summary and the box plot

Instead of one average, describe the distribution by five landmarks: minimum, first quartile (Q1), median, third quartile (Q3), maximum. For the store:

| Minimum | Q1 | Median | Q3 | Maximum |
| --- | --- | --- | --- | --- |
| Rs. 100 | Rs. 600 | Rs. 850 | Rs. 1,500 | Rs. 52,000 |

The middle 50 per cent of customers spend between Rs. 600 and Rs. 1,500, a span called the interquartile range (IQR). A **box plot** draws this directly: a box from Q1 to Q3, a line at the median, whiskers for the typical range, and individual dots beyond the whiskers for outliers. The Rs. 52,000 maximum sits far from the box, which tells you immediately that something unusual is in the data. The next section deals with such points.

## Part 2: Is the unusual value real?

### Outliers and missing data

Now the quarterly review shows a 160 per cent jump in Q4 average order value. Before it reaches the board, the analyst checks whether it is real behaviour or a data problem. A histogram shows most Q4 orders between Rs. 300 and Rs. 3,000 and a handful of values around Rs. 50 lakh far to the right. A few such points are enough to drag an average up and create a false story of growth. A report that runs without errors is not therefore correct.

Two kinds of data problem exist:

| | Outliers | Missing data |
| --- | --- | --- |
| Visibility | Visible extreme values | Invisible absent values |
| Effect | Distort averages | Reduce the sample silently and add bias |
| Typical sources | Developer test transactions, system glitches, manual entry mistakes | Failed database integrations, lost network packets, incomplete user profiles |

### The IQR rule

A rule makes flagging objective. Compute $\text{IQR} = Q_3 - Q_1$. A value is an outlier if it is below $Q_1 - 1.5 \times \text{IQR}$ or above $Q_3 + 1.5 \times \text{IQR}$.

**Worked example with the five-number summary above:**

1. IQR = 1,500 - 600 = 900.
2. Upper fence = 1,500 + 1.5 x 900 = 1,500 + 1,350 = Rs. 2,850.
3. Lower fence = 600 - 1,350 = -Rs. 750, so nothing can fall below it (orders cannot be negative).
4. Any order above Rs. 2,850 is flagged, including the Rs. 52,000 order.

A flag is a prompt to investigate, not a command to delete. Corporate gifting orders are flagged yet are real.

### Investigating the Q4 spike

| Step | Action | Finding |
| --- | --- | --- |
| 1. Sort | Order values descending | Five transactions on top: three at Rs. 50 lakh, one at Rs. 48 lakh, one at Rs. 45 lakh |
| 2. Metadata | Check customer names | `dev_team_001` and `QA_test_002`, internal test accounts |
| 3. Cross-reference | Verify with the development team | Confirmed as test data from a system rollout |
| 4. Remove | Exclude test records | Clean dataset |
| 5. Recalculate | Re-run the Q4 average | Falls from Rs. 4,000 to Rs. 1,550, in line with earlier quarters |

The "160 per cent spike" was five internal test orders: 1,550 x 2.6 is about 4,030, which matches the inflated Rs. 4,000. To catch this automatically, build the check into the daily data pipeline. In Python, the pandas `.describe()` method returns count, mean, standard deviation, minimum and maximum; if the maximum is far above the mean, an IQR-based alert holds the dashboard for manual review before executives see it.

The values we have checked so far sit in tables. The next part asks what kind of data answers which kind of question.

## Part 3: Numbers and words, and what sells together

### Structured data: the "what" and "how much"

Every online order is recorded in a fixed format: an order ID in one slot, a customer name in another, the amount paid in a third. This is **structured data**: rows and columns, where each row is one record (an order), each column is one attribute, and each column has a strict data type (integer, text, currency). The rules together are the schema, the blueprint of the table. The skeleton is identical whether a brand takes ten orders a day or a global retailer takes millions.

Rigidity is a feature. Because every order fits the same grid, a system can pull one column instantly; in free text, finding today's revenue would mean reading every record. Structured data lives in relational databases or cloud warehouses (MySQL, PostgreSQL, BigQuery, Snowflake), organised as linked tables (orders, product catalogue, customers) joined by shared keys such as a customer ID. Analysts query them with SQL (Structured Query Language), which can scan millions of rows, filter one customer and total their spending in milliseconds. Compare:

| Structured | Unstructured |
| --- | --- |
| Order ID: number; Customer: name field; Amount: Rs. 2,700 | "I bought a beautiful leather bag for my sister's birthday on Tuesday. It cost me about Rs. 2,700 and she loved it." |
| Instantly sortable, filterable, calculable | Same facts, but parsing is needed to extract one number |

A common misconception is that more raw data always beats a strict schema. Ten consistent columns are worth more than fifty inconsistent ones, and the schema keeps corrupt entries out. Structured data also drives automatic alerts, such as a reorder trigger when stock drops.

### Unstructured data: the "why"

Suppose the store's return rate jumps overnight from 5 to 18 per cent. The database reports the spike at once but cannot say why. Return-reason fields are dropdowns, and when the real reason does not fit, customers choose "Other", so hundreds of rows say "Other" and the customer's voice is lost.

The team reads a random sample of 30 low-rated reviews from the past week, about 15 minutes of work. A phrase repeats: "The bottle looked much bigger in the photos." Close-up marketing photos made the product look larger. The brand retakes the photos with a hand in the frame for scale, and the return rate falls back to 5 per cent. Structured data showed the symptom (18 per cent returns, and what it cost); text showed the cause (a photo-to-reality mismatch).

This also illustrates the difference between correlation and cause: "returns rose after the new product launch" is a correlation; "the photos created a size illusion" is the cause that the reviews revealed.

Reading by hand does not scale. A brand with 500 products and 5,000 reviews a week needs automated natural language processing (NLP):

| Technique | What it does | Business value |
| --- | --- | --- |
| Sentiment analysis | Scores text positive, neutral or negative | Tracks trend; a rise in negative reviews from 10 to 35 per cent gives a warning 2-3 weeks before the return rate moves |
| Thematic clustering | Groups key phrases by word co-occurrence | 5,000 reviews become a breakdown such as 65 per cent sizing issues, the rest delivery and packaging |

| | Urgent, small scale | Ongoing, large scale |
| --- | --- | --- |
| Method | Manual sampling | Automated NLP |
| Strength | Immediate, easy to interpret, no setup | Continuous monitoring and quantified themes |

Structured metrics detect the problem; unstructured text explains it. Having both gives a diagnostic system that warns early.

## Part 4: Finding patterns

With clean data in hand, two pattern techniques matter in e-commerce. One looks for products that belong together; the other watches a live metric for events that do not belong.

### Affinity analysis (what sells together)

An electronics store finds that 80 per cent of customers buy laptops and 60 per cent buy laptop bags, and assumes these two best-sellers make a perfect bundle. Yet when a bag is recommended to every laptop buyer, only 54 per cent add it. Popular items are not necessarily bought together, so affinity must be measured from actual receipts, not sales rankings.

Three measures do that. Let $P(A)$ be the share of all orders containing A.

| Metric | Formula | Question answered |
| --- | --- | --- |
| Co-purchase % | $\dfrac{\text{orders with A and B}}{\text{orders with A}} \times 100$ | Of buyers of A, how many also buy B? |
| Lift | $\dfrac{P(A \cap B)}{P(A)\,P(B)} = \dfrac{\text{actual co-purchase rate}}{\text{rate expected by chance}}$ | Is the link stronger than chance? Above 1 genuine affinity, 1 independent, below 1 avoidance |
| Support | $\dfrac{\text{orders with A and B}}{\text{total orders}}$ | Are there enough orders to trust the pattern? |

Why lift is needed: if milk is in 85 per cent of orders and bread in 80 per cent, they will appear together often by chance alone. Their expected joint rate is $0.85 \times 0.80 = 68\%$. If the real joint rate is also 68 per cent, lift is 1, and there is no special link despite the high overlap.

**Worked example: 1,000 orders, 200 contain a laptop.** The base popularity of each add-on across all orders is given, and lift is computed as co-purchase rate divided by base popularity (the chance rate for an item in a random order):

| Add-on | Co-purchases with laptop | Co-purchase % (of 200) | Base popularity | Lift |
| --- | --- | --- | --- | --- |
| Laptop bag | 108 | 108 / 200 = 54% | 15% | 54 / 15 = 3.6 |
| Wireless mouse | 74 | 74 / 200 = 37% | 12% | 37 / 12 = 3.1 |
| Printer | 8 | 8 / 200 = 4% | 8% | 4 / 8 = 0.5 |

The bag and mouse are bought with laptops three times as often as chance predicts. The printer has lift below 1, so buyers of laptops are less likely than average to add a printer. The class material quotes lifts of 18, 15.4 and 2.5, which are five times the values above (they appear to divide by $P(A)$ a second time); applying the definition gives 3.6, 3.1 and 0.5, and the conclusion is the same: bag and mouse genuine, printer not. Support protects against noise: a 100 per cent co-purchase rate based on two orders means nothing, so check support first. For the bag, support is 108 / 1,000 = 10.8 per cent.

**Use it on the page.** The store replaces a generic "You Might Also Like" row on the laptop page with a "Complete Your Setup" row showing only the bag and the mouse. The add-on attachment rate rises from 18 per cent to 41 per cent, measured over 30 days. Affinity analysis comes back in Week 6 (merchandising).

### Anomaly detection (what does not belong)

A store's order counts fluctuate constantly, and most of it is normal variation. **Signal** is a genuine event that needs a response; **noise** is random variation that does not. "Normal" is not a single number but a range: if the platform averages 500 orders an hour, single hours will drift between about 450 and 550. An anomaly is a point outside the range expected for its context.

Two ways to draw the line:

| | Fixed threshold | Rolling Z-score |
| --- | --- | --- |
| Rule | Flag if value is above 3 times the historical daily average (baseline 500 gives 1,500) | Compare the current value with the mean and standard deviation of recent similar periods; flag if $\lvert Z \rvert$ is above 2 or 3 |
| Strength | Fast and easy to explain | Adapts: the band widens in busy periods and narrows in quiet ones, cutting false alarms |
| Weakness | Rigid; ignores daily and weekly cycles | Needs a sensible baseline window |

The Z-score is $Z = \dfrac{x - \bar{x}}{s}$, where $x$ is the current value, $\bar{x}$ the recent mean and $s$ the recent standard deviation.

**Example.** A grocery delivery app alerts at 2 AM: orders in one neighbourhood are four times the usual overnight level. Investigation finds a cricket match in its final over, driving snack orders. It is no attack and no fault; it is a profitable demand surge. Because the alert fired immediately, operations had a 15-minute window to send extra delivery partners before waits grew. An anomaly is an unusual event, not necessarily a problem. Detection is an early warning; people decide the response.

## Part 5: Telling the story

So far the analyst knows what is true. A finding that does not change a decision has no value, which is why the last half of the week covers communication.

### Why stories beat statistics

An analyst shows "Cart abandonment rate is 68%". The room nods and nothing happens. The same fact reframed, "out of every three shoppers who fill a cart, two walk away before paying", gets a team committed to fixing it. The data did not change; the framing did. A bare number uses analytical processing, which is precise but tiring and quickly forgotten. A human-scale story engages narrative processing, which makes durable memories. Good communication uses both.

A data story stands on three legs: **data** (the factual anchor, which stops the story drifting into fiction), **narrative** (the "why should I care", expressed in human consequences) and **visual** (which lowers mental effort and makes the point memorable). Without narrative you have a cold chart; without a visual, a forgettable report; without data, fiction.

| Scenario | Data | Narrative | Visual |
| --- | --- | --- | --- |
| Cart abandonment | 68 per cent abandoned | "Two of every three shoppers who fill a cart walk away. Recovering half adds Rs. 60 lakh of monthly revenue." | Three carts, two in red |
| Page load time | Load time up from 1.2 s to 2.8 s | "We lose 7 per cent of conversions per second of delay, about 15,000 lost transactions and Rs. 4.5 crore a month." | Line chart: conversion falling as load time rises |

Managers drown in dashboards of dozens of metrics. Pick the two or three that most directly affect behaviour and frame each as a story.

### Structuring the narrative

Two analysts show the same mobile checkout data. One sends a table of percentages with "data attached"; nothing is decided. The other opens with the question, shows that 40 per cent of mobile users abandon at the one-time-password (OTP) step, nearly double the 22 per cent on desktop, and proposes testing one-tap login for returning users. A decision is made in the meeting. The difference is structure. Analysts tend to present in discovery order (the sequence they worked in); decision-makers need **context, insight, recommendation**.

| Stage | Question | Retention example |
| --- | --- | --- |
| Context | What were we looking at, and why does it matter? | Repeat purchase rate fell from 35 to 31 per cent last month |
| Insight | What specific discovery did we make? | June-acquired customers repeat at 28 per cent against 38 per cent for other cohorts, and their email engagement is 12 per cent lower in the first 30 days |
| Recommendation | What should we do? | Send more email in the first 30 days to new customers; audit the June campaign message |

A recommendation must be specific and testable: "improve checkout" is not one. For executives short of time, invert the arc as the **pyramid principle**: recommendation first, then the insights supporting it, then context and raw data beneath. Readers can stop at any level and still follow the logic.

Three misconceptions to avoid: more charts do not make a stronger case (volume dilutes impact); an insight is not a metric ("40 per cent abandonment" is a metric, "OTP friction is the main barrier" is the insight); and skipping context does not save time, because a striking insight without context feels arbitrary.

### Choosing and polishing visuals

A supply-chain manager receives a 3D pie chart of delivery performance in nine regions, nine colours. The data is correct, yet finding the worst region takes five minutes. Redrawn as a sorted horizontal bar chart with one red highlight, it takes three seconds. A chart can be technically correct and still ineffective.

Four principles do the work:

1. **Chart type matches the question.** Line for trends over time, bar for category comparisons, histogram for distributions, scatter plot for correlations, pie only sparingly for part-to-whole with few categories.
2. **Data-ink ratio** (Edward Tufte): ink that shows data divided by all ink. Grid lines, 3D effects, many colours and repeated labels are non-data ink; remove them.
3. **Spotlight.** All bars neutral grey, one bold colour on the point that matters. All-bright charts scatter attention; all-grey charts hide the finding.
4. **Three-second test.** A newcomer should get the main point in three seconds, without decoding a legend.

**Worked transformation of a conversion-rate chart:**

| Step | Action | Effect |
| --- | --- | --- |
| 1. Chart type | Replace the 3D column chart with a horizontal bar | Removes distorting perspective |
| 2. Sort | Order bars worst to best, top to bottom | Eye lands on the problem |
| 3. Declutter | Remove grid lines and legend, label bars directly | Raises data-ink ratio |
| 4. Spotlight | Grey bars, red for the underperformer | Gaze goes to the red bar |
| 5. Annotate | One note with the value and target gap | Immediate, actionable context |

The result: Electronics, highlighted in red at 2.1 per cent conversion, is identified as the weak category in three seconds. Next week's dashboards apply these rules to standing reports.

## How the pieces connect

The week moves from a suspicious number to a decision. EDA and the IQR rule say whether a number can be trusted. Structured data says what happened and text says why. Lift and Z-scores find pairs that belong together and events that do not. The narrative arc and clean visuals carry the result to someone who can act, which feeds the notice-analyse-decide-act loop from Week 1.

## Common mistakes

- Reading the mean as "typical spend" when the distribution is right-skewed.
- Deleting every flagged outlier instead of investigating; some are real corporate orders.
- Building dashboards only on structured fields like return rate and missing the cause until revenue leaks.
- Recommending bundles by sales rank instead of lift, or trusting a high co-purchase rate with tiny support.
- Treating every anomaly as an incident, or ignoring alerts altogether.
- Handing over a dense table and expecting leadership to do the synthesis.
- Presenting in discovery order, or showing 20 metrics instead of 2 or 3.
- Drawing a correct but cluttered chart that fails the three-second test.

## Quick recall

**Q:** Four EDA steps? **A:** Range, shape, categories, relationships.
**Q:** IQR outlier bounds? **A:** Below $Q_1 - 1.5\,\text{IQR}$ or above $Q_3 + 1.5\,\text{IQR}$.
**Q:** When does unstructured data beat structured? **A:** When explaining why a metric moved; SQL shows that it moved.
**Q:** What does lift above 1 mean? **A:** The pair is bought together more often than chance.
**Q:** Why use a rolling Z-score over a fixed threshold? **A:** It adapts to daily and weekly cycles and cuts false alarms.
**Q:** Three parts of a data story? **A:** Data, narrative, visual.
**Q:** Order of the story arc? **A:** Context, insight, recommendation (not analysis order).
**Q:** Chart for trends? **A:** Line; for category comparison, sorted bar.

## One-line summary

A working analyst distrusts bare averages (EDA, IQR), pairs SQL with text for the "why", uses lift for bundles and Z-scores for alerts, and packages findings as short stories with honest, uncluttered charts.

## Memorizing Tips & Mnemonics

### Four-step EDA: **R-S-C-R** ("Really Smart Checks Reveal")
- **R**ange: min, max, mean, median
- **S**hape: plot the distribution
- **C**ategories: split into groups
- **R**elationships: correlations and drivers

### Story arc: **C-I-R**
- **C**ontext: why this metric matters now
- **I**nsight: what the data shows, not how you queried it
- **R**ecommendation: the specific, testable next step

### Hooks
| Concept | Hook | Rule |
| --- | --- | --- |
| Market basket | Lift above 1 = true pairing | Support = how many orders; co-purchase % = overlap; lift = beyond chance |
| Anomaly detection | Z beyond 2 or 3 | Flag values more than 2 or 3 standard deviations from the rolling baseline |
| Structured plus text | SQL = what, text = why | Numbers show the drop; reviews explain it |
| Chart choice | Line = time, bar = compare | Scatter for correlation, histogram for distribution; keep bar baselines at zero |
| Chart polish | Grey plus one colour | Sort, declutter, highlight, annotate |
