# Module 3: E-Commerce Dashboarding & Reporting

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
  - **1.** Executive vs Operational Dashboards
1.1   Designing the Executive Dashboard
1.2   Building Operational Dashboards
  - **2.** KPI Frameworks and Diagnostic Metrics
2.1   KPI Trees: Decomposing Revenue
2.2   Leading vs Lagging Indicators
  - **3.** Funnel Construction and Diagnosis
3.1   Building Conversion Funnels
3.2   Segmenting and Diagnosing Funnels
  - **4.** Cohort Retention Heatmaps
4.1   Reading Cohort Retention Heatmaps
  - **5.** Dashboard Design Principles
5.1   Visual Hierarchy, Layout and Decluttering

## Contents
TOPIC 1.1
Designing the Executive Dashboard
Five to eight metrics, trend context and the North Star
Imagine a Chief Executive Officer with exactly 90 seconds before a critical leadership meeting. She must determine whether the
business is healthy. Does she want to scan 47 metrics scattered across 12 pages of a spreadsheet, or see five key numbers on a
single screen? This tension defines executive dashboard design: we do not build dashboards to store data — we build them to
protect cognitive bandwidth and accelerate strategic decisions.
KEY INSIGHT — THE 5–8 METRIC RULE
Human working memory can process only 5–9 items simultaneously before comprehension breaks down. If a dashboard
exceeds this limit, decision speed drops precipitously. When designing for leadership, accept a deliberate trade-off:
sacrifice complete data coverage to gain immediate, actionable clarity.
Aligning Refresh Cadence to Decisions
A common misconception is that executive dashboards must update in real time. If an executive reviews performance once a
week before a Monday-morning meeting, updating the data every second is a costly engineering waste that adds unnecessary
visual noise. The refresh cadence must align directly with the executive’s decision-making frequency. For strategic oversight, a
daily refresh is the optimal choice, balancing freshness with simplicity.

## Contents
1.1     Designing the Executive Dashboard
CONTINUED
The Trend-Context Formula
A raw number on a dashboard is completely silent. If weekly revenue reads $500,000, one cannot tell whether that is a triumph or
a disaster. The trend-context formula solves this by combining three elements:
Current                                         Δ%                                       Label
The metric’s present value                      Percentage change from the baseline      A clear baseline reference (e.g. “vs last week”)
Together, these three elements transform an ambiguous number into a clear decision signal.
The North-Star Metric
An advanced executive dashboard goes beyond simple tracking by highlighting a single North-Star metric at the very top. This is
the one key indicator that represents long-term, sustainable customer-value creation. Short-term metrics such as revenue can be
temporarily inflated through aggressive discounting; a North-Star metric like repeat-purchase rate reflects true organisational
health. Placing it prominently ensures all teams align around sustainable growth.
PRACTICAL EXAMPLE — THE MONDAY-MORNING SCAN
A retail CEO opens her dashboard on Monday morning before her weekly leadership call. Because the dashboard is built
with strict visual hierarchy and trend context, she does not need to dig through detailed reports. In under 30 seconds she
scans five key metrics, identifies that growth is healthy but customer-acquisition costs are rising, and walks into her
meeting with absolute clarity.

## Contents
TOPIC 1.2
Building Operational Dashboards
Real-time control panels for day-to-day tactical decisions
Imagine a delivery in a quick-commerce network that takes 24 minutes instead of the promised ten. In a traditional operational
setup, this single failure is recorded in a database and compiled into a daily summary. By the time the dark-store manager reviews
the PDF report the next morning at 9 a.m., dozens of other late deliveries have already cascaded throughout the evening, and
frustrated customers have already abandoned the platform.
KEY INSIGHT — THE COST OF DELAYED INSIGHT
The difference between a 5-minute insight and a 24-hour report is not a matter of convenience — it is a massive financial
and operational divide. By collapsing the detection gap from 14 hours to zero, one can prevent 37 late deliveries, preserve
customer trust and avoid costly SLA penalties.
Now consider the same bottleneck through the lens of real-time visibility. At 6:47 p.m., the moment the dark store’s average
delivery time crosses the ten-minute threshold, the operational dashboard flags the issue. Within five minutes the manager
reassigns two riders from a nearby, less busy store. By 6:52 p.m. the delivery flow is restored and subsequent orders remain on
time.
Not an Executive Dashboard with Extra Detail
An operational dashboard is a live control panel, analogous to a vital-signs monitor in an intensive care unit. While executive
dashboards summarise broad strategic trends over weeks or months, operational dashboards display highly granular data meant
for immediate, day-to-day tactical decisions.

## Contents
1.2      Building Operational Dashboards
CONTINUED
The Five-Step Design Framework
  - **1.** Identify the operator and the precise decision they must make
  - **2.** Determine the decision frequency and the required response time
  - **3.** Select granular metrics dictated by the frequency and response window
  - **4.** Set the refresh rate of the underlying data pipeline
  - **5.** Define actionable thresholds that trigger automated alerts
APPLIED EXAMPLE — QUICK-COMMERCE DARK STORE
The dark-store operations manager asks: Should I reassign riders to meet our SLA? She checks the dashboard every 5
minutes within a 10-minute response window. Metrics displayed are store delivery time, active riders and pending orders —
refreshed at 5-minute intervals. If delivery time exceeds 12 minutes, a red tile triggers an automated Slack notification.
Anatomy of a Metric Tile
An effective metric tile minimises cognitive load. At the top left sits the specific unit identifier. In the centre, the current metric
value appears in a large, bold font. The background colour acts as a status indicator, switching from green to red when a
threshold is crossed. Crucially, the tile includes the target threshold and secondary operational metrics (e.g. pending orders,
active riders) so the manager has the immediate context needed to diagnose the root cause.
Streaming Pipelines, Not Batch Reports
Achieving a five-minute refresh rate requires a fundamentally different technical architecture. Traditional reports rely on daily
batch processing; operational dashboards require live streaming data pipelines. Because operators are busy running physical
sites, automated alerts must be layered on top of the visuals — pushed directly to Slack or WhatsApp — to bring the human back
into the loop immediately.

## Contents
TOPIC 2.1
KPI Trees: Decomposing Revenue
A hierarchical diagnostic framework for metric decomposition
Imagine revenue growth suddenly drops from 15 per cent to just 4 per cent quarter over quarter. Leadership demands immediate
answers. Without a structured diagnostic system, the team is forced to guess — launching parallel, uncoordinated investigations
into marketing spend, product quality and pricing. Weeks of valuable analytical time are wasted chasing false leads.
KEY INSIGHT — THE DIAGNOSTIC CRISIS
Tracking a high-level metric tells you that something changed, but it completely fails to explain why. To solve this crisis,
think of revenue not as a single number but as a machine driven by three independent dials.
The Three-Factor Revenue Model
Revenue is the product of three forces that multiply, not add:
Traffic                                         CR                                          AOV
How many visitors arrive at the storefront?     What fraction of those visitors make a      How much does each buyer spend on
purchase?                                   average?
Revenue = Traffic × Conversion Rate × Average Order Value
The multiplicative structure means a 10 per cent drop in any single driver propagates directly to a 10 per cent drop in total
revenue. For example, if baseline performance is 100,000 visitors, a 2 per cent conversion rate and a $50 AOV, revenue is exactly
$100,000. If conversion drops from 2 per cent to 1.8 per cent (a 10 per cent decline), revenue falls to $90,000 — and the KPI tree
instantly isolates the failure to a single branch.

## Contents
2.1     KPI Trees: Decomposing Revenue
CONTINUED
CASE STUDY — ONLINE FURNITURE RETAILER
Year-over-year revenue growth slows from 15 per cent to just 4 per cent. The analytics team maps both periods onto the
KPI tree. Baseline: 500,000 visitors, 2.1 per cent conversion, $100 AOV = $1.05 million. Current: traffic rose 10 per cent to
550,000, AOV stayed flat at $100, but conversion collapsed nearly 24 per cent to 1.6 per cent. Total revenue dropped to
$880,000. The tree instantly clears the marketing team — the product team must investigate the checkout flow and
product pages.
The Four-Factor Extension
The three-factor model has a blind spot: it treats all transactions equally. A business growing through expensive new-customer
acquisition looks identical to one sustained by loyal repeat buyers. Advanced teams therefore extend the framework by adding
repeat-purchase rate:
Revenue = Traffic × CR × AOV × Repeat-Purchase Rate
Consider two businesses with identical traffic, conversion and order values. Business A has a 20 per cent repeat-purchase rate;
Business B has a 60 per cent rate. Over time their trajectories diverge dramatically — Business B compounds its revenue at a
fraction of the acquisition cost.
Trade-offs Are Normal
A common misconception is that all branches must grow together. In a real business, drivers are interconnected and strategic
trade-offs are entirely normal. Raising prices increases AOV but may lower conversion — that is a deliberate, calculated trade-off,
not a failure. The KPI tree is a dynamic diagnostic map, not a rigid reporting dashboard where every number must be green.
REMEMBER — DIAGNOSTIC DECISION FRAMEWORK
1) Define the high-level metric. 2) Identify 2–4 independent operational drivers. 3) Assign clear organisational ownership to
each driver. 4) Establish unambiguous data sources and definitions. 5) When the top-line metric moves, test each branch
from left to right to isolate the root cause.

## Contents
TOPIC 2.2
Leading vs Lagging Indicators
Shifting from reactive post-mortems to proactive intervention
Imagine sitting in a monthly operations meeting reviewing the third-quarter churn report. The data shows churn has spiked to 18
per cent — a 3 per cent increase from the previous quarter. That means 3,000 customers have already cancelled their
subscriptions. The damage is done, the revenue is lost, and the team is left conducting a post-mortem.
KEY INSIGHT — THE ACTION WINDOW
Customer support data from three weeks prior to those cancellations reveals a clear pattern: support tickets mentioning
that the service was “too expensive” suddenly tripled. This was a leading indicator — a warning flash on the dashboard
that preceded the actual cancellations by 21 days. That 21-day gap is the action window: enough time to target at-risk
segments with a loyalty discount and prevent the churn from ever occurring.
Formal Definitions
Lagging                                                                  Leading
An outcome-oriented metric that confirms what has already occurred.      A predictive metric that signals future outcomes. Measured in real time —
Highly accurate and easy to measure, but historical — like a rear-view   like a windshield, showing what lies ahead so one can steer.
mirror.

## Contents
2.2      Leading vs Lagging Indicators
CONTINUED
The Causal Chain
A leading indicator is rarely an independent metric. It is typically an early symptom of a shared underlying cause. Rising support
tickets and rising churn are both caused by customer dissatisfaction. Because resolving a support ticket happens before a
customer cancels, the ticket volume rises first. Mathematically, one can model the lagging outcome as a function of leading
indicators, adjusted for a specific time lag. If the causal connection is understood, the leading indicator becomes a reliable proxy
for future performance.
PITFALL — IGNORED WARNING SIGNALS
Standard business reports focus heavily on lagging outcomes because they are easy to audit. This rewards explanation
but not action. If a separate process to act on early warnings is not built, leading indicators will simply become ignored
warnings and lagging outcomes will continue to arrive as surprises.
Building a Separate Leading-Indicator Dashboard
Knowing the difference between indicator types is only half the battle. The real challenge is organisational discipline. To actually
act on early warnings, teams must build a separate leading-indicator dashboard reviewed weekly rather than monthly, with clear
alert thresholds that trigger immediate action.
PART 2 — KEY TAKEAWAYS
Revenue = Traffic × CR × AOV; the multiplicative structure means a decline in any single driver propagates directly to the top line.
Extending to a four-factor model (adding repeat-purchase rate) reveals whether growth is sustainable or fuelled by expensive
acquisition.
Leading indicators provide an action window — the gap between the warning signal and the confirmed outcome — that shifts teams
from reactive firefighting to proactive intervention.
A dedicated weekly leading-indicator dashboard with alert thresholds prevents early-warning signals from being ignored.

## Contents
TOPIC 3.1
Building Conversion Funnels
Mapping the customer journey as a narrowing sequence of steps
Imagine running a cosmetics application. The dashboard proudly reports a 6.2 per cent overall conversion rate from app opens
to completed orders. But that single aggregate figure tells us how many customers completed their journey while completely
hiding where the other 93.8 per cent went. To optimise a digital business, one must move past single-number summaries and
examine the actual journey.
The Raw Sequence
Over a given period, the cosmetics app records the following sequential events:
50,000                      22,000                   6,000                      3,800                     3,100
App opens                   Product views            Add to cart                Checkout initiated        Orders placed
Scanning a list of raw numbers does not make friction points obvious. The funnel visualisation solves this by mapping these
sequential stages to a narrowing physical metaphor — just as liquid enters a physical funnel and some leaks out, customer
volume shrinks at every transition.
The Step-to-Step Conversion Formula
The conversion rate from step n to step n + 1 equals the number of users at step n + 1 divided by the number at step n, multiplied
by 100 per cent. This normalises the data, allowing one to compare transitions of completely different magnitudes.

## Contents
3.1     Building Conversion Funnels
CONTINUED
Applying the Formula
Transition                                                         Calculation                               Rate
App opens → Product views                                          22,000 ÷ 50,000                           44%
Product views → Add to cart                                        6,000 ÷ 22,000                            27%
Add to cart → Checkout                                             3,800 ÷ 6,000                             63%
Checkout → Orders                                                  3,100 ÷ 3,800                             82%
KEY INSIGHT — FIND THE BOTTLENECK
The transition from product views to add-to-cart converts at only 27 per cent — a massive 73 per cent of users who looked
at a product left without adding it to their cart. This is the bottleneck. If one looked only at the overall 6.2 per cent
conversion rate, time might have been wasted redesigning the checkout page, which already converts at a highly efficient
82 per cent.
Multi-Part Funnels
In the real world, customer journeys are rarely perfectly linear. A customer might add items to the cart from a product page, a
search-results page or a personalised recommendation carousel. Advanced analytics teams build multi-part funnels to track
these branching paths as they merge into shared checkout steps. The funnel is a diagnostic tool — it identifies where the leaks
are, but it is up to the team to investigate user behaviour, run A/B tests and fix the underlying friction.

## Contents
TOPIC 3.2
Segmenting and Diagnosing Funnels
Splitting blended metrics to expose hidden segment-level failures
Imagine reviewing the checkout funnel for an online pharmacy. The high-level dashboard shows a 72 per cent overall conversion
rate — for most e-commerce businesses, a highly successful number. It is easy to check it off as healthy and direct engineering
resources elsewhere. But this aggregate metric is a dangerous abstraction.
The Blended-Metric Trap
When the same dataset is split into two segments — desktop and mobile — the single story of 72 per cent breaks into two
completely different realities:
88%                                                                   45%
Desktop conversion rate                                               Mobile conversion rate
The smooth, high-performing average was hiding a massive leakage point. An overall conversion rate is a weighted average of all
user sessions. If one high-volume, high-performing segment dominates the average, critical failures in smaller or newer segments
remain completely invisible.
KEY INSIGHT — MAKE SEGMENT SPLITTING A CORE HABIT
To diagnose a product’s true health, move past aggregate numbers and make segment splitting a core analytical habit.
Split by device, traffic source, geography and user type before drawing any conclusions.

## Contents
3.2       Segmenting and Diagnosing Funnels
CONTINUED
Step-to-Step Diagnosis by Segment
The overall step-to-step rates are: browse-to-add 95 per cent, add-to-upload 95 per cent, upload-to-checkout 89 per cent (900
users uploaded, only 800 proceeded). That 89 per cent does not look catastrophic — until we split by segment. Calculating the
upload-to-checkout step separately for desktop and mobile reveals the exact failure point:
95%                                                                  63%
Upload → Checkout on desktop                                         Upload → Checkout on mobile
The upload-to-checkout transition on mobile converts at a staggering 63 per cent compared with 95 per cent on desktop. The
data has pointed to the exact room; now the technical investigation must find the broken light bulb.
ROOT CAUSE — MOBILE FILE PICKER
When the engineering team investigates, they discover the file-picker component used to upload prescriptions is
incompatible with major mobile web browsers, causing frequent crashes. Fixing this single mobile-specific issue can be
expected to raise mobile step conversion to 85 per cent, which would lift overall mobile conversion from 45 per cent to 52
per cent — a two-percentage-point lift in overall pharmacy revenue.
The Proactive Diagnostic Framework
Instead of waiting for a crisis, modern data-driven teams practise proactive funnel segmentation testing. The systematic
framework is:
  - **1.** Calculate overall conversion to establish the aggregate baseline
  - **2.** Split by primary segments (device, traffic source, geography, user type)
  - **3.** Calculate step-to-step rates within each segment to isolate the bottleneck
  - **4.** Investigate the root cause through qualitative and technical analysis
  - **5.** Prioritise the fix by calculating its overall revenue impact

## Contents
TOPIC 4.1
Reading Cohort Retention Heatmaps
Colour-encoded grids for tracking customer retention over time
Consider two ways of presenting the exact same cohort retention data. On the left, a standard numerical table. On the right, a
colour-encoded grid. If one asks which cohort performed best in its second month, the brain must manually scan every single
number in the table — but in the heatmap the visual cortex immediately registers the darkest cell. Colour encoding transforms a
slow cognitive search into an instant perceptual recognition.
Reading the Axes
Each row represents a cohort — a group of customers who joined the business during the same time period (e.g. January,
February or March). The columns represent relative time, measured as months post-acquisition, starting at Month 0 (the
acquisition month), followed by Month 1, Month 2, Month 3 and so on.
KEY INSIGHT — THE EXPECTED FADE
The colours naturally fade from dark on the left to light on the right. This left-to-right lightening is the expected pattern of
customer attrition over time. In Month 0, retention is always 100 per cent (every customer in the cohort is active). Over
time some customers naturally stop using the service, causing the retention percentage to drop. This decay is normal and
expected, not a sign of business failure.
The Two-Step Scanning Method
Once the baseline decay pattern is understood, one can scan the heatmap for anomalies — cells or blocks of cells that stand out
by being noticeably darker or lighter than their neighbours.
  - **1.** Scan horizontally along each row to see whether a cohort decays faster or slower than expected
  - **2.** Scan vertically down each column to compare different cohorts at the exact same relative stage of their lifecycle

## Contents
4.1     Reading Cohort Retention Heatmaps
CONTINUED
APPLIED EXAMPLE — FOOD DELIVERY LOYALTY PROGRAMME
A food delivery app launched a customer loyalty programme in April. Cohorts are separated into two groups: those
acquired before the launch (January–March) and those acquired after (April–June). Scanning down the columns for
Month 1 and Month 2, the cells for the April, May and June cohorts are significantly darker than those for the earlier
cohorts. This visual contrast provides immediate, powerful evidence: the post-launch cohorts show consistently higher
retention at the exact same customer age, supporting the hypothesis that the loyalty programme improved early customer
retention.
Context Still Matters
The heatmap reveals the visual pattern, but business context determines the true meaning. One must still verify whether the
increased retention justifies the acquisition cost and programme expenses. A darker cell is a signal, not a conclusion.
Auto-Scaling vs Fixed-Scaling
Some teams use auto-scaling, which stretches colours to fit only the current data — making a mediocre cohort look dark blue
simply because it is the best of a poor set. Others use fixed scaling, where 0 per cent is always white and 100 per cent is always
deep blue. Fixed scaling ensures every heatmap remains directly comparable over time, preventing visual distortions when
comparing different reports.
PART 3 & 4 — KEY TAKEAWAYS
A funnel visualisation exposes where customers drop off; the step-to-step conversion formula pinpoints the exact bottleneck.
Blended metrics can hide massive segment-level failures; always split by device, source and geography before drawing conclusions.
Cohort heatmaps transform slow number-scanning into instant visual pattern recognition through colour encoding.
Use fixed colour scaling rather than auto-scaling to ensure heatmaps are comparable across different reports and time periods.

## Contents
TOPIC 5.1
Visual Hierarchy, Layout and Decluttering
Guiding the viewer’s eye with size, colour, position and whitespace
Imagine presenting a sales-performance dashboard with 11 metrics, all packed into a uniform grid, each sharing identical
dimensions and colours. This layout states that every single data point is of equal importance. When everything is screaming for
attention, nothing is heard. Stakeholders waste valuable seconds scanning the screen trying to figure out where to start. Now
reorganise the exact same data: make total revenue significantly larger, place a medium-size trend chart next to it, and position
smaller supporting details below. Every viewer identifies the revenue metric first. Same data, completely different clarity.
KEY INSIGHT — VISUAL HIERARCHY IS FUNCTIONAL
Visual hierarchy is not decorative — it is the functional tool that controls attention. Think of a dashboard like a newspaper
front page: the headline is the biggest, most important story placed at the top; supporting stories are smaller and arranged
around it.
The Four Design Levers
  - **1.** Size — Larger elements command attention first because they signal immediate importance
  - **2.** Colour and contrast — Keep secondary elements in neutral greys; apply a single high-contrast accent colour to the primary
metric. Overusing colour destroys the effect
  - **3.** Position (the Z-pattern) — In left-to-right reading cultures, the eye sweeps in a Z: top-left → top-right → bottom-left → bottom-
right (the Gutenberg diagram). Place the primary metric at the top left
  - **4.** Grouping and whitespace — Cluster related metrics together and leave ample breathing room between clusters. Whitespace
alone creates clean boundaries; heavy borders are unnecessary

## Contents
5.1     Visual Hierarchy, Layout and Decluttering
CONTINUED
Decluttering for Clarity
A well-designed dashboard must also be ruthlessly decluttered. The same principles that govern executive dashboards — the 5–8
metric rule, aligned refresh cadence, trend-context formatting — apply to every dashboard audience. Specifically, effective
decluttering involves three practices:
Practice                                                                 Effect
Remove unnecessary lines and details that do not add value               Reduces visual noise and protects cognitive bandwidth
Keep background elements neutral; use a single accent colour             Instantly highlights critical bottlenecks and important metrics
Adopt a unified corporate style guide                                    Ensures every department’s report is easy to read without retraining
The Three-Second Glance Test
Once a design is complete, run the three-second glance test to validate it. Show the dashboard to a viewer for just three seconds.
If they can instantly identify the primary metric, the hierarchy is highly functional, turning raw data into immediate business
insight. If attention scatters, revisit the size, colour and position levers until a clear focal point emerges.
PART 5 — KEY TAKEAWAYS
Replace uniform grids with asymmetric layouts that vary size based on a metric’s importance.
Place the most critical metric in the top-left quadrant to align with natural reading gravity (the Z-pattern).
Use a single accent colour on a neutral background; overusing colour destroys the focal-point effect.
Validate every dashboard with the three-second glance test: if the primary metric is not immediately obvious, adjust the hierarchy.

## Contents
TOPIC Σ
Module Summary
E-Commerce Dashboarding & Reporting — eight topics at a glance
Topic                         Core Idea
1.1 Executive Dashboard       Restrict to 5–8 metrics, align refresh cadence to decision frequency and place a North-Star metric at the top
for sustainable-growth alignment.
1.2 Operational Dashboard     A live control panel built on streaming pipelines, with granular metric tiles and automated alerts
(Slack/WhatsApp) for immediate tactical intervention.
2.1 KPI Trees                 Revenue = Traffic × CR × AOV; a multiplicative tree isolates which dial moved. Extend with repeat-purchase
rate for a sustainability lens.
2.2 Leading vs Lagging        Leading indicators provide an action window before lagging outcomes confirm; a separate weekly
dashboard with alert thresholds turns warnings into interventions.
3.1 Building Funnels          The step-to-step conversion formula exposes the exact bottleneck; the cosmetics app’s view-to-cart 27 per
cent pinpointed the highest-impact fix.
3.2 Funnel Segmentation       A healthy blended metric can mask massive segment-level failures; split by device, source and geography to
diagnose the true picture.
4.1 Cohort Heatmaps           Colour-encoded grids turn slow number-scanning into instant pattern recognition; scan rows then columns,
and use fixed scaling for comparability.
5.1 Visual Hierarchy          Size, colour, position (Z-pattern) and whitespace control attention; validate with the three-second glance
test.
WHAT COMES NEXT
Module 4 shifts the focus from how data is visualised to how it is structured — exploring e-commerce data models, entity
relationships and the intelligence systems that underpin every dashboard built in this module.
