# Module 2: Methods & Techniques for E-Commerce Analysis

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
  - **1.** Exploratory Data Analysis
1.1   The Four-Step EDA Workflow
1.2   Spotting Outliers and Data Quality Issues
  - **2.** Structured vs Unstructured Data
2.1   Structured E-Commerce Data
2.2   Unstructured Data and When to Use It
  - **3.** Pattern Discovery
3.1   Affinity Analysis: Finding What Sells Together
3.2   Anomaly Detection in Commerce Data
  - **4.** Storytelling with Data
4.1   Why Data Stories Beat Raw Statistics
4.2   Structuring the Narrative Arc
4.3   Choosing and Polishing Visuals

## Contents
TOPIC 1.1
The Four-Step EDA Workflow
Tukey’s systematic approach: range, shape, categories and relationships
A fashion brand reports an average order value of &rupee;2,150. On the surface this suggests a premium customer base. But the
median order value is only &rupee;850. A small number of corporate gifting orders — some exceeding &rupee;50,000 — drag the
average upward, masking the fact that the typical customer spends far less. Relying on the average alone would have led to a
marketing strategy targeting a premium segment that barely exists.
KEY INSIGHT — NEVER TRUST A SINGLE NUMBER
A high average can hide two completely distinct customer profiles: typical retail shoppers spending under &rupee;1,000,
and corporate buyers making bulk purchases. Exploratory data analysis reveals both.
Tukey’s Four-Step Workflow
The pioneering statistician John Tukey advised: look at the shape of the data first and ask questions later. The workflow
progresses from broad boundaries to granular detail — never trust any summary number until all four checks are complete:
Step                 Action                                  What It Reveals
1. Range             Calculate min, max, mean, median        Data boundaries; whether extreme values are physically plausible
2. Shape             Plot the distribution                   Symmetry, skew, or multiple distinct peaks
3. Categories        Break data into logical groups          Whether different segments (regions, products) behave differently
4. Relationships     Check correlations and associations     What drives key outcomes (e.g. delivery distance vs delivery time)

## Contents
The Five-Number Summary and Box Plot
Instead of relying on a single average, the five-number summary describes a distribution using five robust landmarks:
&rupee;100                       &rupee;600                        &rupee;850                        &rupee;1,500                       &rupee;52,
Minimum order                    First quartile (Q1)               Median                            Third quartile (Q3)                Maximum order
The middle 50 per cent of customers spend between &rupee;600 and &rupee;1,500. This span is the interquartile range (IQR). The
box plot visualises these five numbers directly: the central box spans Q1 to Q3, a line marks the median, whiskers extend to the
typical range, and data points beyond the whiskers are flagged as individual outliers.
FIGURE — BOX PLOT INTERPRETATION
LOWER                            Q1                        MEDIAN                            Q3                     UPPER WHISKER
WHISKER
&rupee;600                    &rupee;850                   &rupee;1,500                   &rupee;52,000
&rupee;100          →                              →                           →                              →
25th percentile               50th percentile              75th percentile                  Maximum
Minimum
SECTION 1.1 RECAP
Average order value (&rupee;2,150) masked the true median (&rupee;850) — a handful of corporate orders skewed the mean.
Tukey’s four steps: check range, check shape, check categories, check relationships.
The five-number summary (min, Q1, median, Q3, max) describes a distribution without relying on a single average.
The box plot visualises the middle 50 per cent (IQR) and flags outliers beyond the whiskers.
Never start modelling or hypothesis testing until all four exploratory steps are complete.

## Contents
TOPIC 1.2
Spotting Outliers and Data Quality Issues
The IQR method, investigation workflows and automated pipeline checks
A quarterly performance review shows a 160 per cent spike in average order value for Q4. Before presenting this to the executive
board, the analyst must determine whether the spike reflects real customer behaviour or a data anomaly.
Plotting a histogram of Q4 orders reveals that the vast majority cluster between &rupee;300 and &rupee;3,000, but a small handful
of extreme values in the &rupee;50 lakh range sit in complete isolation on the far right. Even a tiny number of such outliers can
pull the average upward, creating a false narrative of growth.
COMMON PITFALL
A report running without errors does not mean the data is correct. Every metric must be inspected before it is trusted.
Two Types of Data Anomalies
OUTLIERS                                                        MISSING DATA
Visible extreme values that distort statistical averages            Invisible absent values that silently reduce sample size and
introduce bias
SOURCES: TEST TRANSACTIONS BY DEVELOPERS, SYSTEM
GLITCHES, MANUAL ENTRY MISTAKES                                     SOURCES: FAILED DATABASE INTEGRATIONS, LOST
CONNECTION PACKETS, INCOMPLETE USER PROFILES
The IQR Method for Outlier Detection
The interquartile range (IQR) method provides an objective, statistical framework for flagging outliers at scale:
IQR = Q3 − Q1
Any data point below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR is flagged as an outlier.

## Contents
Worked Example — Investigating the Q4 Spike
Step                    Action                               Finding
1. Sort                 Sort order values descending         Five transactions rise to the top: three at &rupee;50 lakh, one at &rupee;48 lakh, one
at &rupee;45 lakh
2. Metadata             Check customer names                 Names are dev_team_001 and QA_test_002 — internal test accounts
3. Cross-               Verify against development           Confirmed as test data from a system rollout
reference               labs
4. Remove               Exclude test records from            —
analysis
5. Recalculate          Re-run the Q4 average                Average drops from &rupee;4,000 to &rupee;1,550, aligning with prior quarters
Automating Quality Checks in Pipelines
To prevent bad data from reaching stakeholders, inspection should be built directly into daily data pipelines. In Python, the
.describe() method on a pandas DataFrame returns count, mean, standard deviation, minimum and maximum values. If the
maximum is vastly larger than the mean, the system can automatically trigger an alert using the IQR threshold, flagging the
anomaly for manual review before the dashboard updates.
PRACTICAL TIP
Add automated statistical thresholds to your data pipelines so that outliers are caught and flagged before they reach
business reports, not after executives have already acted on distorted numbers.
SECTION 1.2 RECAP
A 160 per cent Q4 spike was caused by five internal test transactions, not real growth.
Outliers are visible extreme values; missing data is invisible and introduces silent bias.
The IQR method flags any point outside Q1 − 1.5×IQR or Q3 + 1.5×IQR.
A five-step investigation workflow: sort, check metadata, cross-reference, remove, recalculate.
Automated pipeline checks (e.g. pandas .describe()) catch anomalies before reports update.

## Contents
TOPIC 2.1
Structured E-Commerce Data
Schemas, scalability and the foundation for SQL querying
Every online purchase creates a digital footprint. The e-commerce platform does not write a free-form story about the transaction
— it records it in a highly specific, standardised format: an order identification number in one slot, the customer name in another,
the exact amount paid in a third. Whether it is a small D2C brand or a global retailer processing millions of orders daily, the
skeleton of this table is identical.
What Is Structured Data?
Structured data is information organised into a predictable framework of rows and columns. Each row represents a unique record
(e.g. one order), each column a specific attribute (e.g. customer name, order date), and each column is bound to a strict data type
— integers for order IDs, text for customer names, currency for amounts. This set of rules is called a schema, and it acts as the
unbreakable blueprint for the entire table.
Rows                                            Columns                                         Schema
Each row = one unique record (order, product,   Each column = one attribute with a fixed data   The unbreakable blueprint governing the
customer)                                       type                                            table’s structure
Why Rigidity Is a Feature
Structured data’s absolute consistency across millions of rows is what prevents operational systems from collapsing under scale.
Because every transaction is forced into the same grid, the system can target specific columns instantly. If data were scattered in
free-form text, finding today’s revenue would require reading every record one by one.

## Contents
Structured vs Unstructured — A Quick Comparison
STRUCTURED (SCHEMA-BOUND)                                                   UNSTRUCTURED (FREE-FORM)
Order ID: [numeric]                                                        “I bought a beautiful leather bag for my sister’s birthday on
Tuesday. It cost me about &rupee;2,700 and she loved it.”
Customer: [name field]
SAME INFORMATION; REQUIRES COMPLEX TEXT PARSING TO
Amount: &rupee;2,700
EXTRACT A SINGLE NUMBER
MACHINE-READABLE; INSTANTLY SORTABLE, FILTERABLE,
CALCULABLE
Relational Databases and SQL
Structured data is stored in relational databases or cloud data warehouses (MySQL, PostgreSQL, BigQuery, Snowflake). These
systems organise data into multiple related tables — one for orders, one for the product catalogue, another for customer profiles
— all connected by shared keys such as a customer identification number. To query these databases, analysts use Structured
Query Language (SQL), which can scan millions of rows, filter for a specific customer, and sum their total spending in
milliseconds.
REMEMBER
A common misconception is that structural rigidity is a limitation and that more raw data is always better. In reality,
consistency is far more valuable than sheer volume. A table with ten perfectly consistent columns outperforms one with
fifty inconsistent columns, and the strict schema prevents corrupt or missing information from entering the system.
SECTION 2.1 RECAP
Structured data uses rows, columns and a strict schema with enforced data types.
The rigid format is unchanged whether the business processes ten or ten million orders daily.
Relational databases store multiple linked tables; SQL queries exploit the schema for millisecond-speed analysis.
Consistency is more valuable than volume — a strict schema prevents corrupt data at entry.
Structured data is the foundation for automated business alerts (e.g. reorder triggers when stock drops).

## Contents
TOPIC 2.2
Unstructured Data and When to Use It
Customer voice, manual sampling and NLP-based analysis at scale
An e-commerce platform sees its product return rate spike overnight from 5 per cent to 18 per cent. The structured database
registers the anomaly instantly — but it is completely silent on why. The numbers show the symptom; they cannot diagnose the
disease.
Why Structured Data Falls Short
Structured data is designed around a rigid schema with limited dropdown categories. When the true reason for a return does not
fit, customers select “Other”. The database records hundreds of entries as “Other”, stripping away the rich qualitative detail of the
actual experience.
The Manual Sampling Framework
To bridge the diagnostic gap, the team pulls a random sample of 30 low-rated reviews from the past week. Reading these directly
reveals a repeating phrase: “The bottle looked much bigger in the photos.” The marketing photos used close-up angles that made
the product appear larger than it was. The brand retakes the photos with a hand in the frame to establish scale. Once updated, the
return rate drops back to 5 per cent.
STRUCTURED DATA                                                  UNSTRUCTURED DATA
Shows what happened — the 18 per cent return rate and its           Shows why — photo-to-reality expectation mismatch
financial scale
CAUSATION: MARKETING PHOTOS CREATED A SIZE ILLUSION
CORRELATION: RETURNS ROSE AFTER THE NEW PRODUCT
LAUNCH

## Contents
Scaling Up: NLP-Based Analysis
Manual sampling is powerful for urgent, small-scale diagnostics — 30 reviews takes 15 minutes and requires no technical setup.
But a global brand managing 500 products and receiving 5,000 reviews per week cannot read them all manually. Two automated
NLP techniques bridge the gap:
Technique          What It Does                                 Business Value
Sentiment          Scans text and assigns positive /            Tracks sentiment trends over time; a jump from 10 per cent to 35 per cent
analysis           neutral / negative scores                    negative triggers an alert 2–3 weeks before the return rate metric spikes
Thematic           Extracts key phrases, groups them into       5,000 reviews collapse into a quantitative breakdown (e.g. 65 per cent sizing
clustering         clusters by word co-occurrence               issues, remainder delivery and packaging)
Decision Matrix — When to Use Each Method
HIGH URGENCY, SMALL SCALE                                                     ONGOING, LARGE SCALE
Manual sampling                                                           Automated NLP
IMMEDIATE, HIGHLY INTERPRETABLE DIAGNOSIS; NO                             CONTINUOUS SENTIMENT MONITORING AND THEMATIC
TECHNICAL SETUP REQUIRED                                                  CLUSTERING AT VOLUME
KEY INSIGHT
Combining structured metrics with unstructured insights builds a complete, proactive diagnostic system. Structured data
detects the anomaly; unstructured data explains its root cause.
SECTION 2.2 RECAP
Structured data shows what happened; unstructured data (reviews, chat logs) reveals why.
The “Other” dropdown in return-reason fields strips away the actual customer voice.
Manual sampling (30 reviews, 15 minutes) diagnosed a photo-to-reality mismatch that drove 18 per cent returns.
Sentiment analysis provides a 2–3 week early warning before financial metrics spike.
Thematic clustering collapses thousands of reviews into quantified complaint categories.

## Contents
TOPIC 3.1
Affinity Analysis: Finding What Sells Together
Co-purchase rates, lift and support in product-pair discovery
An online electronics store observes that 80 per cent of customers buy laptops and 60 per cent buy laptop bags. The natural
assumption is that these best-sellers make the perfect bundle. But when the retailer recommends a bag to every laptop buyer,
only 54 per cent actually add it to the cart. This is the reality gap: popularity and affinity are independent.
KEY INSIGHT
Just because two products are individually popular does not mean customers want to buy them in the same transaction.
Affinity analysis examines actual customer receipts, not individual sales figures, to discover genuine product pairings.
Three Core Metrics
Metric            Formula                                             What It Measures
Co-purchase %     Orders with A & B ÷ Orders with A × 100             Basic affinity — of buyers of A, how many also buy B?
Lift              Actual co-purchase rate ÷ Expected rate by chance   Genuine affinity (>1) vs coincidence (=1) vs avoidance (<1)
Support           Orders with A & B ÷ Total orders                    Data sufficiency — is the pattern based on enough transactions?
The Coincidental-Correlation Trap
Milk is purchased in 85 per cent of all orders and bread in 80 per cent. Their high co-purchase rate (85 per cent) looks like strong
affinity, but because both products are bought so frequently on their own, they would appear together by random chance alone.
Lift corrects for this: the expected co-purchase rate is simply P(A) × P(B), and lift divides the actual rate by this expected rate.

## Contents
Worked Example — Electronics Store (1,000 Orders)
Out of 1,000 total orders, 200 contain a laptop. Within those 200 laptop orders:
Add-On                             Co-purchases                        Co-purchase %                   Base Popularity                    Lift
Laptop bag                         108                                 54%                             15% of all orders                  18.0
Wireless mouse                     74                                  37%                             12% of all orders                  15.4
Printer                            8                                   4%                              8% of all orders                   2.5
The bag and mouse show massive, genuine affinity (lift far above 1). The printer, despite reasonable individual popularity, has
minimal affinity with laptops. A 100 per cent co-purchase rate based on only two transactions would be meaningless noise —
robust affinity analysis requires sufficient support to distinguish real patterns from random variation.
Merchandising Application
Armed with this data, the retailer replaces a generic “You Might Also Like” section with a targeted “Complete Your Setup” section
on the laptop product page, featuring only the bag and the mouse. The irrelevant printer recommendation is removed.
18%                                                    41%                                              30 days
Baseline add-on attachment rate                        Attachment rate after affinity-based redesign    Time to measure the improvement
SECTION 3.1 RECAP
Popularity and affinity are independent — 60 per cent individual popularity does not guarantee co-purchase.
Co-purchase percentage measures basic overlap; lift separates genuine affinity from coincidental correlation.
Lift > 1 = genuine affinity; lift = 1 = no relationship; lift < 1 = avoidance.
Support ensures the pattern is based on sufficient data, not random noise.
Replacing generic recommendations with affinity-driven pairings lifted attachment rates from 18 per cent to 41 per cent.

## Contents
TOPIC 3.2
Anomaly Detection in Commerce Data
Signal vs noise, threshold rules and adaptive Z-scores
As a data scientist monitoring an e-commerce platform, most data fluctuations are normal variation. But occasionally a sudden
spike or drop demands attention. The critical challenge is separating signal (a genuine event requiring response) from noise
(random variation requiring no action). Without a systematic method, operations teams either waste time chasing false alarms or
miss critical system failures entirely.
Defining “Normal”
Normal is not a single static value — it is a dynamic range of expected variation. If the platform average is 500 orders per hour,
individual hours will naturally fluctuate between 450 and 550. An anomaly is any data point that falls entirely outside this
expected range for its given context.
Two Threshold Approaches
FIXED THRESHOLD                                             ROLLING Z-SCORE (ADAPTIVE)
Flag if value > 3× historical daily average                        Compare current value to mean and standard deviation of
recent similar periods
e.g. baseline 500 → threshold 1,500
Flag if |Z| > 2 or 3
FAST AND EASY TO EXPLAIN, BUT RIGID — FAILS TO
ACCOUNT FOR DAILY OR WEEKLY CYCLES                                 DYNAMICALLY WIDENS DURING BUSY PERIODS, NARROWS
DURING QUIET PERIODS — DRASTICALLY REDUCES FALSE
ALARMS

## Contents
Worked Example — Grocery Delivery at 2 AM
A grocery delivery app’s monitoring system triggers a high-severity alert at 2 AM: orders in a single neighbourhood have spiked to
four times the normal overnight average. Under a simple threshold rule, this is flagged as critical.
The team investigates and discovers that a major cricket match went into a dramatic final over at 2 AM, driving a genuine surge in
snack orders. This is not a fraudulent attack or system error — it is a highly profitable demand opportunity. Because the system
flagged the anomaly immediately, the operations team had a crucial 15-minute window to proactively route extra delivery partners
to the area before wait times blew up.
REMEMBER
An anomaly is simply an unusual event — not necessarily a problem. A common misconception is that every detected
anomaly requires a fix. In reality, investigation determines the correct response: some anomalies are threats, others are
opportunities.
KEY INSIGHT — EARLY WARNING, NOT DIAGNOSIS
Anomaly detection acts as an early warning system, giving operational teams the lead time to turn unexpected events into
successful business outcomes. The detection flags the event; human judgment determines the response.
SECTION 3.2 RECAP
Anomaly detection separates genuine signals from random noise in data streams.
Normal is a dynamic range, not a single static value.
Fixed thresholds are simple but rigid; rolling Z-scores adapt to natural business cycles.
An anomaly is not always a problem — the 2 AM cricket-match surge was a revenue opportunity.
Automated detection gives teams a critical headstart to respond before customer impact.

## Contents
TOPIC 4.1
Why Data Stories Beat Raw Statistics
The three-element framework: data, narrative and visuals
An analyst presents a slide to retail stakeholders: “Cart abandonment rate is 68%.” The room gives polite nods and no action
follows. The same analyst then reframes the identical statistic: “Right now, out of every three shoppers who fill a cart, two walk
away before paying.” Instantly, hands go up and the team commits to finding a solution.
The difference is not the data — it is the framing. A raw number engages only analytical processing, which is precise but mentally
exhausting and quick to forget. Translating it into a human-scale story activates narrative processing, which creates deep, durable
memories. Good data storytelling engages both modes simultaneously.
The Three-Legged Stool
DATA                                      NARRATIVE                                    VISUAL
The factual anchor that provides                Translates numbers into human-scale      Reduces cognitive load and makes
credibility and prevents narrative drift        consequences — answers “why              the insight memorable
should I care?”
Remove any one leg and the stool collapses: data + visual without narrative = a cold chart with no message; data + narrative
without visual = a forgettable report; narrative + visual without data = fiction.

## Contents
Applying the Framework — Two Retail Scenarios
Scenario 1: Cart Abandonment
Element         Application
Data            68 per cent cart abandonment rate
Narrative       “Out of every three shoppers who fill a cart, two walk away. Recovering just half would add &rupee;60 lakh in monthly revenue.”
Visual          Three shopping carts, two highlighted in red
Scenario 2: Page Load Time
Element         Application
Data            Page load slowed from 1.2 s to 2.8 s
Narrative       “We lose 7 per cent of conversions per second of delay — that is 15,000 lost transactions and &rupee;4.5 crore per month.”
Visual          Trend chart: conversion rate dipping as load time increases
PRACTICAL TIP — RUTHLESS PRIORITISATION
Managers are overwhelmed by cluttered dashboards with dozens of raw metrics. Instead of presenting 20 numbers, select
the 2 or 3 most critical metrics that directly impact behaviour and frame each as a story. This turns a passive report into
an active decision-making tool.
SECTION 4.1 RECAP
“68 per cent cart abandonment” fails to move a room; “two out of three walk away” triggers immediate action.
Data gives the story truth, narrative gives it meaning, visuals give it retention.
Both analytical and narrative processing must be engaged simultaneously for persuasion.
A 1.6-second page-load increase translates to &rupee;4.5 crore in monthly lost revenue.
Select 2–3 critical metrics and frame each as a human-scale story.

## Contents
TOPIC 4.2
Structuring the Narrative Arc
Context → Insight → Recommendation and the pyramid principle
Two analysts present the same mobile checkout data. The first sends a dense table of raw percentages with the note “data is
attached” — no decision is made. The second opens with a question, reveals that 40 per cent of mobile users abandon at the OTP
verification step (nearly double the desktop rate of 22 per cent), and recommends testing a one-tap login for returning users. A
decision is made in the same meeting.
The difference is structure. Most analysts present data in discovery order — the sequence they analysed it. But decision-makers
need a logical flow: understand the context before appreciating an insight, grasp the insight before evaluating a recommendation.
The Three-Part Narrative Arc
FIGURE — CONTEXT → INSIGHT → RECOMMENDATION
PART 1 PART 2 PART 3
Context                                           Insight                                  Recommendation
→                                                  →
What were we looking at and why does            What specific, actionable discovery did         Given this finding, what concrete action
it matter?                                        we make?                                      should we take?
Worked Example — Customer Retention
Arc Stage             Content
Context               Repeat purchase rate dropped from 35 per cent to 31 per cent last month
Insight               Customers acquired in June have a 28 per cent repeat rate vs 38 per cent for other cohorts; their email engagement is
12 per cent lower in the first 30 days
Recommendation        Increase email frequency in the first 30 days post-purchase for new customers; audit the June campaign messaging
for relevance

## Contents
Three Common Misconceptions
Misconception                                   Reality
More data and charts = stronger argument        Volume dilutes impact. Selectivity drives decision velocity.
An insight is the same as a raw metric          “40 per cent abandonment” is a metric. “OTP friction is the primary barrier” is the insight.
Skipping context saves time                     Without context, even a striking insight feels arbitrary and disconnected from business goals.
The Pyramid Principle for Executives
For extremely busy executives who need the bottom line first, the three-part arc can be inverted using the pyramid principle from
management consulting. Lead with the recommendation at the peak. Underneath it, present the key insights that support it.
Beneath those insights, provide the business context and raw data. Whether an executive reads only the first line or dives into the
appendix, the logical relationship between context, insight and recommendation remains intact.
KEY INSIGHT
Present findings in the logical order decision-makers need — not the sequence you used to analyse the data. A
recommendation must be specific, testable and directly addressed to the root cause identified in the insight.
SECTION 4.2 RECAP
The three-part arc: Context (the business question) → Insight (the actionable discovery) → Recommendation (the concrete action).
Discovery order (how you analysed) differs from decision order (how stakeholders decide).
A recommendation must be specific and testable, not vague (“improve checkout” is not actionable).
Selectivity beats volume — fewer, well-framed metrics drive faster decisions.
The pyramid principle inverts the arc so executives see the recommendation first.

## Contents
TOPIC 4.3
Choosing and Polishing Visuals
Chart type selection, data-ink ratio, highlighting and the three-second test
A supply chain manager receives a three-dimensional pie chart showing delivery performance across nine regions in nine
different colours. The data is 100 per cent accurate, yet it takes five minutes of focused scanning to identify the worst performer.
The same data redesigned as a sorted horizontal bar chart with one red highlight reveals the answer in three seconds.
KEY INSIGHT — THE PARADOX OF ACCURATE CLUTTER
A chart can be 100 per cent technically correct yet 0 per cent effective. Every visual element must justify its existence by
helping the viewer, not interrupting them.
Four Core Principles of Visual Design
Principle 1 — Chart Type Selection
Data Relationship                                       Recommended Chart
Trends over time                                        Line chart
Category comparisons                                    Bar chart
Part-to-whole                                           Pie chart (sparingly, few categories)
Distributions                                           Histogram
Correlations                                            Scatter plot
Matching the visual form to the data relationship is the foundation of clarity. A wrong chart type forces the audience to perform
mental translations.

## Contents
Principle 2 — Data-Ink Ratio (Tufte)
Edward Tufte defined the data-ink ratio as the ink (or pixels) used to display actual data divided by the total ink in the chart. Grid
lines, 3D perspective, multiple colours and redundant labels are all non-data ink. Stripping them away makes the actual data stand
out instantly.
Principle 3 — Strategic Highlighting (The Spotlight Principle)
If every bar is a different bright colour, visual noise results and the viewer does not know where to look. If every bar is the same
colour, nothing stands out. The solution: use a single neutral grey for context and a single bold, contrasting colour for the key
insight. This directs the viewer’s attention without conscious effort.
Principle 4 — The Three-Second Test
A viewer unfamiliar with the data should grasp the main point within three seconds. If they must scan axes, decode a legend, or
ask what the chart means, the visual is still too complex.
Worked Example — Conversion-Rate Transformation
BEFORE (3D COLUMN CHART)                                         AFTER (HORIZONTAL BAR, SORTED)
Five bright colours, heavy grid lines, separate legend, 3D           Flattened to 2D, sorted worst-to-best, labels placed directly on
perspective                                                          bars
AUDIENCE STRUGGLES TO ANSWER “WHICH CATEGORY IS                      Electronics bar highlighted in red: 2.1 per cent conversion
UNDERPERFORMING?”
STORY IS INSTANT; THE PROBLEM CATEGORY IS IDENTIFIED
IN THREE SECONDS

## Contents
The Step-by-Step Transformation
Step                   Action                                                             Effect
1. Chart type          Replace 3D column with horizontal bar                              Eliminates distorting perspective
2. Sort                Order bars worst-to-best, top-to-bottom                            Eye flows naturally to the problem area
3. Declutter           Remove grid lines and legend; label bars directly                  Increases data-ink ratio
4. Spotlight           Grey for all bars; bold red for the underperformer                 Viewer’s gaze goes directly to the highlighted bar
5. Annotate            Add a single annotation with value and target gap                  Provides immediate actionable context
PRACTICAL TIP
On a cluttered chart the viewer’s gaze path is scattered and chaotic, bouncing around for several seconds. On a refined
chart the gaze goes directly to the highlighted data point, reads the label, and extracts the insight instantly. If your chart
cannot pass the three-second test, simplify further.
SECTION 4.3 RECAP
A 3D pie chart with nine colours took five minutes to decode; a sorted bar chart with one highlight took three seconds.
Match chart type to data relationship: line for trends, bar for comparisons, scatter for correlations.
Maximise data-ink ratio by removing grid lines, 3D effects and redundant labels.
The spotlight principle: neutral grey for context, a single bold colour for the key insight.
Apply the three-second test: if a viewer cannot grasp the main point in three seconds, simplify further.

## Contents
Module Summary
This module equipped learners with the core analytical methods for exploring, interpreting and communicating insights
from e-commerce data — from exploratory workflows through pattern discovery to data storytelling.
EDA Workflow                                                                 Outlier Detection
Tukey’s four steps: range, shape, categories, relationships. Never trust     The IQR method flags extremes objectively; a five-step investigation
a summary number until all four checks are complete.                         separates test data from genuine behaviour.
Structured Data                                                              Unstructured Data
Schema-bound rows and columns enabling SQL queries at scale.                 Reviews and chat logs reveal why metrics move. Manual sampling for
Consistency is more valuable than volume.                                    urgency; NLP for scale.
Affinity Analysis                                                            Anomaly Detection
Co-purchase percentage, lift and support discover genuine product            Fixed and adaptive (Z-score) thresholds flag unusual events. An
pairings. Lift separates affinity from coincidence.                          anomaly is not always a problem.
Data Storytelling                                                            Narrative Arc
Data + narrative + visual. Translate abstract percentages into human-        Context → Insight → Recommendation. Present in decision order, not
scale ratios to drive action.                                                discovery order.
Visual Design
Chart type, data-ink ratio, spotlight principle and the three-second test.
ONE-LINE TAKEAWAY
Effective e-commerce analysis transforms raw data into clean, contextualised stories that move decision-makers from
understanding to action within seconds.
