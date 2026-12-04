# Module 9: Customer Lifecycle Analytics

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Customer Lif ecycle Stages
  - **1.** The customer lifecycle framework
  - **2.** Lifecycle against funnel view
- **Part B.** Lesson 2 · Cohort Analysis
  - **3.** Building acquisition cohorts
  - **4.** Using cohorts to evaluate change
- **Part C.** Lesson 3 · Customer Lif etime Value (CLV)
  - **5.** Calculating CLV
  - **6.** Applying CLV to business decisions
- **Part D.** Lesson 4 · Repeat Purchase Behaviour
  - **7.** Measuring repeat purchase rate
  - **8.** Drivers of repeat behaviour
E    Lesson 5 · Marketing and Advertising Analytics
  - **9.** Measuring marketing channel performance
  - **10.** Connecting ad spend to business outcomes
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK9 · F RO NT M ATTE R
This module covers how to track customers through their lifecycle, quantify their long-term value and measure the
marketing and advertising activity that drives acquisition. Learners define lifecycle stages, build cohort analyses,
calculate customer lifetime value (CLV), analyse repeat purchase behaviour and measure marketing channel
performance.
The module turns a view of customers as one-time transactions into a view of the whole relationship, the way a
business should see it. A customer moves through five stages (acquisition, activation, loyalty, referral and revenue)
and then cycles through them again. The lifecycle view tells you where to point a funnel. Cohort analysis and CLV
together answer the real question of what a customer is actually worth. Repeat purchase rate is the immediate,
observable signal that flags a problem today, well before a full CLV figure catches up. And acquisition cost means
something only when it is compared with lifetime value, never on its own.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Define customer lifecycle stages and related metrics.
  - **2.** Build and use cohort analysis to evaluate campaigns and product changes.
  - **3.** Calculate and apply customer lifetime value (CLV) to business decisions.
  - **4.** Analyse repeat purchase behaviour and its drivers.
  - **5.** Measure marketing and advertising channel performance and connect ad spend to business outcomes.
Three Ideas the Module Keeps Returning To
I DEA 1I DEA 2I DEA 3
T o tals Hide Q uality                   A Custo m er Is a Stream                       Co st Needs a Partner
Rising revenue can hide each new cohort     Value is cumulative: order value, how often   Acquisition cost and early returns mean
of customers being worth less.                     and for how long.                 little without lifetime value beside them.
WEEK9 · F RO NT M ATTE R
Topic Map
Topic        What it covers                                                                                    Lesson       Serves
  - **1.** The leaky bucket; the five stages and their metrics; a meditation app over 60 days                1            LO 1
  - **2.** Stage health; funnel conversion; nesting a funnel in a lifecycle zone; the six-step               1            LO 1
workflow
  - **3.** What a cohort is; the cohort table; the decay curve and its forecast                              2            LO 2
  - **4.** Age-aligned comparison; confounders; control cohorts; difference in differences                   2            LO 2
  - **5.** The three parameters; historic CLV; CLV to CAC; predictive CLV                                    3            LO 3
  - **6.** The unit economics waterfall; the CAC ceiling; segment budgets; confidence bands                  3            LO 3
  - **7.** Repeat purchase rate, frequency and interval; short windows                                       4            LO 4
  - **8.** Satisfaction, convenience and emotional loyalty; spurious loyalty; the diagnostic tree            4            LO 4
  - **9.** CAC by channel; CLV to CAC; payback; channel archetypes; reallocation                             5            LO 5
  - **10.** The attribution chain; ROAS against lifetime value; the three evaluation horizons                 5            LO 5
Beyond the Videos
Activity                               What it involves                                                                 Time
Practice quizzes                       One after each of the five lessons, based on the lesson content                  —
Reference 1                            Judah Phillips, Ecommerce Analytics: Chapter 9 (Analysing Ecommerce              —
Customers) and Chapter 6 (Marketing and Advertising Analytics)
Experiential lab                       Calculate CLV and perform cohort analysis                                        60 mins
Live session                           Interpreting lifecycle metrics; discussion on customer value creation            60 mins
Graded Quiz                            Based on Weeks 7 to 9                                                            30 mins
WEEK9 · F RO NT M ATTE R
Key Terms and Formulas at a Glance
Cust o m er lif ecycle                                                    St age healt h
Five stages, cycled repeatedly.                                           Share of users moving to the next stage.
Acquisit io n co ho rt                                                    Decay param et er λ
Customers who started in one time window.                                 How fast a cohort's active share falls.
Co nt ro l co ho rt                                                       Dif f erence in dif f erences
Users in the same market without the change.                              Target shift minus the baseline shift.
Cust o m er lif et im e value                                             CAC
Cumulative value of one customer.                                         Marketing spend per customer acquired.
CLV t o CAC rat io                                                        Repeat purchase rat e
Lifetime value per rupee of acquisition.                                  Share of customers who buy twice or more.
Purchase int erval                                                        Spurio us lo yalt y
The gap between consecutive orders.                                       Repeat buying held only by convenience.
ROAS                                                                      Payback perio d
Revenue divided by ad spend.                                              Months to recover the acquisition cost.
The Formulas Worth Memorising
Result                           Formula                                                             Worked instance
Funnel conversion                users at step B ÷ users at step A × 100%                            28% complete the reorder
Historic CLV                     average order value × frequency × lifespan                          1,200 × 12 × 1.5 = ₹21,600
CAC                              marketing spend ÷ new customers                                     ₹50,000 ÷ 100 = ₹500
Repeat purchase rate             customers with two or more purchases ÷ acquired ×                   280 ÷ 1,000 = 28%
100%
Purchase frequency               additional orders ÷ repeat customers                                520 ÷ 280 = 1.86
ROAS                             revenue ÷ ad spend                                                  300,000 ÷ 50,000 = 6 times
Net effect (DiD)                 shift in the target metric − shift in the baseline metric           8 − 7 = 1 point
Cohort decay                     R(t) = R₀ × e^(−λt)                                                 a larger λ means faster decay
4×                                    7.2 to 1                           34.4%                                  1 point
paying customers from the             CLV to CAC for a pet food          repeat rate in the last 90 days,       the tutorial's true gain, after
same 100 leads after                  subscriber: ₹21,600 against        against 28% over all time              netting 7 of the 8 points to
improving the later stages (5         ₹3,000                                                                    ad traffic
to 20)
WEEK9 · TO PI C1 · LI FEC YC LE F RA MEWO RK
P AR TA · L ES SON1 · CUSTOM ER LI FEC YCLEST AG ES
The Customer Lifecycle Framework
Topic 1 of 10 · Serves learning objective 1
IN ONE LINE
A customer moves through five stages, each with one job and one metric, and because the stages depend on
one another, improving a single stage in isolation does not produce lasting results.
Why T his Matters
Bolt Drive launches a summer promotion and download numbers break company records. Yet there is a worrying
trend: drivers download the app, register quickly and then thousands abandon their profiles before completing a first
charge at a station. Attracting drivers is only the first step, so downloads must stop being treated as success and
what happens next must be measured. Imagine spending heavily to bring 100 new users onto a platform on day one,
and three weeks later only 20 are active. Where did the other 80 go, and why? Most teams obsess over getting traffic
to the front door. Without tracking what follows, the marketing budget leaks away into an unmeasured void. Mapping
attrition across time shows the pattern: all 100 users enter on day one, about half have gone after the first session,
more quit for lack of habit and by day 21 only 20 stay. Was it a failed first impression, no recurring value or poor
engagement? Without a structural lens across the journey, teams make blind guesses.
THE LE A KY BU C KE T , ANDTHESAME100 LE ADSHAND LE D BE TTER
100 new users on day one: a leaky bucket                                                        Same acquisition, 100 leads each
day 1                                                                              100 active   Company A: 5 paying customers
day 7                                             50 active
low activation and weak return: a leaky bucket
day 14                              30 active
Company B: 20 paying customers
day 21                       20 active
better first-use activation and week-over-week loyalty
by day 21 only 20 of the 100 remain (day 7 and day 14 are read from the video)
tracking only the front door hides the leak: marketing spend drains
away into an unmeasured void                                                               A fourfold increase in revenue
with no extra advertising spend: small improvements
growth is not one department's metric: it is an interdependent system,                                    at several stages compound across the business
and every stage has one objective and one metric
if you optimise acquisition and ignore early product value, you burn capital
downloads are not success: measure what happens next
Figure 1.1 The 100, the 20 at day 21, the 5 and the 20 paying customers are the video's; the day-7 and day-14 bars are read from its
description.
Growth Is an Interdependent System
Compare two businesses with identical acquisition of 100 leads. Company A fills a leaky bucket: low activation and
weak continued use yield only 5 paying customers. Company B spends the same on advertising but improves the
stages after it (first-use activation and week-over-week loyalty) and converts 20 paying customers: a fourfold
increase in revenue without spending a single extra rupee on advertising. Growth is not one department's metric. It is
an interdependent system in which every stage has one precise objective and one distinct metric. If you optimise
acquisition while ignoring early product value, you burn capital; if you treat progression as a connected pipeline, small
improvements at several stages compound across the whole business.
WEEK9 · TO PI C1 · LI FEC YC LE F RA MEWO RK
T he Five Stages and T heir Metrics
In 2007 Dave McClure introduced a framework known affectionately as Pirate Metrics. Rather than a static linear
funnel, modern growth architecture treats it as a continuous feedback loop of five stages. Acquisition brings users in;
activation delivers their first valuable experience; loyalty builds a recurring habit; referral expands the base
organically; and revenue validates sustainable business value. Each stage performs a unique job and needs a distinct
metric. Acquisition is measured by cost per acquisition, to optimise channel performance. Activation is the percentage
of users completing their first key action (their aha moment) within 24 hours. The loyalty stage is measured by
recurring active use, such as weekly active users. Referral is measured by invite conversion rates, which lower
acquisition cost. Revenue is measured by conversion rates and average spend per user. Misaligned metrics destroy
focus. (The videos and the course outline name the third stage with a word that these notes do not use, so it is written
as loyalty throughout; it is not the same thing as the emotional loyalty driver in Topic 8.)
FI VES TA GESANDAMEDI TAT IONA PP OVER60D AY S
Five stages, each with one job and one metric: a cycle, not a funnel
Acquisition                            Activation                                  Loyalty                              Referral                         Revenue
bring users in                           first value                            recurring habit                      grow organically              sustainable value
cost per acquisition                 share completing the                       recurring active use,                  invite conversion             conversion rate and
first key action                       such as weekly active                      rate: lowers             average spend per user
within 24 hours                                 users                           acquisition cost
a user over 60 days: the meditation app
Day 0 Day 1 Weeks 2 to 9 Week 8 Week 9
social ad; acquisition                         first 10-minute                            returns three times a                      in-app incentive: a                 converts to a $12
cost 50 cents                            breathing session                                     week                                friend is referred                  monthly plan
each milestone came from a different product decision: ad copy, onboarding, contextual notifications, referral prompts, trial pricing
compounding the conversion rates along the pipeline: 1,000 acquired leads become 24 paying subscribers
introduced in 2007 by Dave McClure as 'Pirate Metrics'; growth teams sometimes add an earlier stage, awareness
improving activation and loyalty pays more than raising acquisition
Figure 1.2 The stages, metrics, timeline and the 1,000 to 24 are the video's ("a $12 month heat plan" is read as a $12 monthly plan).
Worked Example: One User, Five Stages
Follow a user of a meditation app over 60 days. On day zero a social ad brings the user in at an acquisition cost of 50
cents. On day one activation occurs: the user completes a ten-minute breathing session. Over weeks two to nine the
loyalty stage is logged as the user returns three times a week. At week eight an in-app incentive triggers a successful
referral of a friend. By week nine the user converts to a $12 monthly plan. Each milestone came from a different
product decision: ad copy for acquisition, onboarding for activation, contextual notifications for continued use, referral
prompts for viral growth and trial pricing for revenue. Compounding the conversion rates along this pipeline turns 1,000
acquired leads into 24 paying subscribers. For novel product categories, growth teams even add a preliminary sixth
stage, awareness, which establishes that the problem is real before acquisition can begin.
WEEK9 · TO PI C1 · LI FEC YC LE F RA MEWO RK
Checking the Figures by Hand
Check                                              Working                                              Result
Active share at day 21                             20 ÷ 100                                             20%
Users lost by day 21                               100 − 20
Company A paying share                             5 ÷ 100                                              5%
Company B paying share                             20 ÷ 100                                             20%
Revenue multiple, B over A                         20 ÷ 5                                               4 times
Meditation app pipeline                            24 ÷ 1,000                                           2.4%
These checks are computed here from the video's figures.
◈ KEYI DE A
Relying on user acquisition alone hides critical drop-off points. Each stage needs its own measure, and improving
activation and loyalty yields greater financial return than raising acquisition.
⚠ CO MMO NPITF ALL
Treating downloads or sign-ups as success. Without measuring the later stages, spend leaks away unseen.
◎ E XAM POI NT ER
Name the five stages in order, give the metric and the product lever for each and show how the conversion rates
compound along the pipeline.
◍ INP RAC TICE
Company B converted 20 paying customers from the same 100 leads as Company A's 5, by fixing activation and
loyalty and not by buying more traffic.
QUICKREC AP · TOPIC1
100 users on day one, 20 active by day 21: downloads are not success.
Five stages: acquisition, activation, loyalty, referral, revenue; each has one job and one metric.
Meditation app: 50 cent ad, first session, three visits a week, a referral, a $12 plan; 1,000 leads become 24
subscribers.
Same acquisition, better downstream stages: 5 becomes 20 paying customers.
WEEK9 · TO PI C2 · LI FEC YC LE AGAI NST FU NNE L
  - **2.** Lifecycle Against Funnel View
PA RT A · TO PI C2OF10 · SE RV ES LE A RNI NG O BJ EC TI VE1
IN ONE LINE
The lifecycle shows which relationship stage is broken and how costly it is; a funnel nested inside that stage
shows where and why users drop off, so the two views work together.
Why T his Matters
An analyst reviews the checkout data of a charging network. The payment flow shows a flawless 98% completion
rate, yet driver loyalty across six months is dropping sharply. Focusing on a single transaction misses the bigger
picture: one smooth payment does not guarantee long-term loyalty. Take a subscription meal kit service in decline. Its
dashboard shows that 42% of activated customers drop off after the first boxes arrive, but leadership cannot tell
whether the cause is product quality, pricing or delivery. Broad metrics show that a revenue problem exists but not
where or why. Without a structured framework, teams guess and attempt broad fixes without isolating the real
obstacle.
THE LI FE CYC LE FI NDSTHES TA GE ; THE FU NNEL FI NDSTHESTEP
The lifecycle says what is broken; the nested funnel says why
Awareness                            Activation                             Loyalty                            Revenue                              Referral
stage health                        stage health                     42% progress: weakest                   stage health                         stage health
stage health = users progressing ÷ users in the stage × 100%
nested funnel inside the weak stage: reordering
Funnel                             Lifecycle
100% start the reorder flow
Shape             linear, bounded                    cyclical, multi-way
65% reach the reorder screen
Time              hours or days                      months or years
28% complete
Lost users        dropped users are lost             re-engagement loops
conversion = users at step B ÷ users at step A × 100%
the bottleneck is a confusing delivery selection screen,                       Tells you         how to fix it                      what is broken
not dissatisfaction with the product
six steps: read lifecycle health; mark the weak stage; nest a funnel;
a 98% payment completion rate said nothing about                                        read step rates and intervals; fix; re-measure stage health
loyalty over six months
Figure 2.1 The 42%, 65% and 28% are the video's; the video names the fifth node "reference", read here as referral.
T wo Perspectives, One Diagnosis
The lifecycle view models the whole relationship across months or years as five sequential nodes: awareness,
activation, loyalty, revenue and referral. It computes stage health = users progressing ÷ users in the stage × 100%. In
the meal kit case the loyalty stage scores lowest, at 42%. The lifecycle pinpoints which stage needs urgent attention,
but it cannot say why users leave. For that we use a funnel view, which isolates one short-term progression and
tracks users step by step through a bounded sequence over hours or days. Funnel conversion rate = users at step B ÷
users at step A × 100%. Placing the funnel inside the weak lifecycle stage gives the complete diagnostic workflow:
the lifecycle gives macro breadth and the nested funnel zooms in on the micro actions. In the meal kit case, 65% of
customers reach the reorder screen but only 28% complete the order. The bottleneck is not satisfaction with the
product but a confusing delivery selection interface. The lifecycle reveals what stage is broken; the funnel reveals how
to fix it.
WEEK9 · TO PI C2 · LI FEC YC LE AGAI NST FU NNE L
Choosing the Perspective
A funnel is linear and bounded, runs over hours or days and optimises a single conversion path; dropped users are
simply lost. A lifecycle is cyclical and multidirectional, runs over months or years and judges the health of an ongoing
relationship, accounting for re-engagement loops and multi-stage loyalty. Using one linear tool on a long, complex
relationship is a mistake. A dangerous analytical trap is to assume that consistent conversion rates mean a healthy
business. Consider two funnels that each convert 50% at every step: they look identical and balanced. But overlay
revenue across lifecycle stages and a 50% drop at the final loyalty stage destroys 80% of total customer lifetime
value. Funnel rates measure the size of a drop-off; lifecycle metrics show its economic severity, and consistent rates
can hide a concentrated financial loss.
Worked Examples and the Six-Step Workf low
In software onboarding, a lifecycle dashboard reveals weak adoption; a nested funnel shows that 80% of users
complete individual tasks but only 22% invite team members, isolating a multi-user experience barrier. In e-commerce,
a scoped funnel tracking the time between purchases finds the interval widening from 20 days to 45 days, so ΔT =
+25 days. The issue is not sudden abandonment but gradual decay in engagement: scoped funnels expose subtle
temporal patterns inside an ongoing relationship. To put this into practice, follow six steps. One, evaluate multi-stage
health on the lifecycle dashboard. Two, declare any underperforming stage a zone of interest. Three, deploy a
dedicated nested funnel strictly inside it. Four, analyse step conversion rates and time intervals to find the root
bottleneck. Five, implement a targeted fix. Six, measure the stage health again to confirm recovery.
◈ KEYI DE A
Aggregate metrics show that performance has fallen. Lifecycle models identify the weak stage, funnels locate the
precise drop-off and lifecycle health shows the true financial severity.
⚠ CO MMO NPITF ALL
Reading uniform funnel conversion as health, or judging a long relationship from one flawless transaction such as a
98% payment completion rate.
◎ E XAM POI NT ER
State the two formulas, then run the six steps: lifecycle health, zone of interest, nested funnel, bottleneck, fix, re-
measure.
◍ INP RAC TICE
The meal kit's 28% reorder completion pointed to a delivery selection screen, not product quality: a fix the lifecycle
alone could never have named.
QUICKREC AP · TOPIC2
Stage health = users progressing ÷ users in the stage × 100%; funnel conversion = step B ÷ step A × 100%.
Funnel: linear, bounded, hours or days. Lifecycle: cyclical, months or years, with re-engagement loops.
Loyalty stage at 42%; nested funnel: 65% reach reorder, 28% complete.
Six steps from lifecycle health to confirmed recovery.
WEEK9 · TO PI C3 · ACQUI SI TI ONCO HO RTS
P AR TB · L ES SON2 · CO HO RT ANAL YSIS
Building Acquisition Cohorts
Topic 3 of 10 · Serves learning objective 2
IN ONE LINE
Grouping customers by when they joined separates customer quality from acquisition volume, and a fitted decay
curve turns the table into a forecast.
Why T his Matters
Bolt Drive's dashboard shows total monthly revenue climbing steadily, and the regional directors are pleased. But
when an analyst digs deeper, drivers who signed up in May spend 20% less by month three than those who joined in
January. The aggregate hides a quiet decline. Grouped by registration month, January sign-ups keep returning weekly,
while May sign-ups cut their charging sharply after 30 days. The same thing happens at a skincare brand. Leadership
celebrates six consecutive months of revenue growth, from ₹100,000 to ₹200,000, and the business looks
exceptionally healthy. But aggregate figures blur every customer group into one smooth curve. Slice the revenue into
monthly acquisition bands and acquisition volume has spiked: more new buyers enter every month, which keeps the
total rising. Volume alone, though, is not customer health.
THECOHO RT TA BLE ANDTHEDEC AY CU RV E
A cohort table: rows are start months                                      The decay curve and what it forecasts
age since acquisition
older cohort
Month 1             Month 3            Month 12
March                       ₹1,200
April                       ₹1,150
newer cohort: larger λ
May
read across: how one cohort decays                                                  R(t) = R₀ × e^(−λt)
read down: quality of each cohort at the same age                                fit λ on the first months of data to project the
lifetime curve without waiting 12 months
a cohort is defined by time: first purchase or registration in the same window
a larger λ for newer cohorts means the share still
(not by demographics or product tier): a common 'day zero' anchor
active is worsening: an early warning, not a post-mortem
revenue rose from ₹100,000 to ₹200,000 in six months
Bolt Drive: May sign-ups spend 20% less by month three
yet each new monthly cohort spent about 8% less in its first 90 days
than January sign-ups, hidden in the aggregate
more buyers arriving faster than quality was declining
Figure 3.1 The ₹1,200 and ₹1,150 are the video's; the May figure is printed as "₹158" and is not shown (see the QA note).
T he Hidden Pattern, and Why It Matters
Track each acquisition group's spend in its first 90 days and an alarming pattern emerges. Customers who joined in
March spent an average of ₹1,200 in month one; the April cohort spent ₹1,150; the May cohort dropped further. Each
successive monthly cohort spends about 8% less in its initial period than the one before: while total revenue rose,
individual cohort quality fell about 8% every month. Heavy acquisition volume was disguising a silent drop in customer
intent and quality. Without cohort analysis, leadership would keep expanding spend on low-quality channels, unaware
of the decay. That diagnostic gap is why cohort analysis is indispensable for judging true business health.
WEEK9 · TO PI C3 · ACQUI SI TI ONCO HO RTS
Def ining and Reading a Cohort T able
An acquisition cohort is defined strictly by time: a group of customers who made their first purchase or registered in
the same time window. Unlike demographic segments or product-tier groups, cohorts share a temporal baseline.
Defining customers by their acquisition moment sets a common day-zero anchor, so performance can be compared
on an equal ageing timeline across cohorts. The data sits in a two-dimensional grid: rows are acquisition periods
(March, April, May) and columns are time elapsed since acquisition, in steady milestones such as month one, month
three and month 12. Reading across a row shows how one cohort decays as engagement fades. Reading down a
column compares customer quality across cohorts at exactly the same age.
T he Decay Curve as a Forecasting T ool
Instead of relying on fixed snapshots, plot a continuous cohort decay curve, with time on the horizontal axis and spend
or the share still active on the vertical axis. Every cohort traces a downward curve, which can be written as an
exponential decay: R(t) = R₀ × e^(−λt), where R₀ is the initial level and λ the decay parameter. By fitting λ to the early
data (month one and the first months after), you can project a cohort's lifetime trajectory without waiting a full 12
months. If the fitted λ rises for newer cohorts, you know at once that customers are being kept less well. Cohort
analysis is then not just a retrospective diagnostic but a forecasting tool for strategic decisions.
◈ KEYI DE A
Total revenue can rise on acquisition volume alone. Cohorts isolate customer quality over time: rows show how a
cohort ages, columns show baseline quality across cohorts.
⚠ CO MMO NPITF ALL
Defining cohorts by demographics or product tier, or comparing cohorts by calendar date instead of by age since
acquisition.
◎ E XAM POI NT ER
Define the cohort by start period, build the grid, read across for ageing and down for quality, then fit λ on early data
to forecast.
◍ INP RAC TICE
Revenue doubled from ₹100,000 to ₹200,000 while each new monthly cohort spent about 8% less: only cohort
analysis showed it.
QUICKREC AP · TOPIC3
A cohort is a group that started in the same time window: a shared day zero.
Across a row: one cohort's decay. Down a column: quality at the same age.
March ₹1,200, April ₹1,150: each cohort spends about 8% less than the last.
R(t) = R₀ × e^(−λt); a rising λ for newer cohorts is an early warning.
WEEK9 · TO PI C4 · CO HO RTS A ND C HA NG E
  - **4.** Using Cohorts to Evaluate Change
PA RT B · TO PI C4OF10 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
A before and after cohort comparison can be confounded by outside events; a control cohort or an unaffected
baseline metric, with difference in differences, isolates the true effect of a change.
Why T his Matters
Bolt Drive introduces a monthly subscription plan in July to boost usage. August data shows higher charging, but a
major regional competitor closed several charging stations in the same week. Was the boost caused by the plan or by
the market shift? Likewise, a subscription business simplifies its cancellation flow in March and compares overall
figures from February to April: they improve, and leadership celebrates. But company-wide numbers blend existing
subscribers with new arrivals, hiding the lifecycle behaviour needed to verify causation. To remove the age-mixing
error, users are grouped into cohorts by sign-up date: the February cohort joined under the old cancellation flow and the
April cohort after the update. Plotting the share still active against weeks since sign-up, not calendar date, keeps the
comparison fair: both groups start at 100% in week zero.
DI FFE RE NCEINDI FFE RE NCES , ANDTHECONT RO LCOHO RT
Difference in differences: net out the background                                         The cancellation-flow case and the control cohort
Before (May)      After (July)     Shift                                                Confounded
April cohort keeps 3% more users at week 8 than
First purchase conversion                      8%                16%              +8 points                            February, but a rival shut down in late March
Bounce rate (a baseline
—                 —                +7 improvement
the tutorial cannot move)
Control cohort
true effect = 8 − 7 = 1 point (not 8)                                                   update shipped to web users only; mobile users share
the market but not the update: if mobile also rises 3%, the update added nothing
a summer ad campaign also ran in July and improved traffic quality:
external marketing drove 7 of the 8 points
four steps
the baseline metric must respond to the outside event just as the                    1 fix the change date; age-aligned cohorts (weeks since sign-up)
target does, yet be untouched by the change itself                           2 plot trajectories; look for concurrent outside events
3 if confounded, pick a control cohort or a baseline metric
a before and after cohort comparison alone is ambiguous:
4 compute the net effect; document the uncertainty
correlation is not causation when an outside event coincides
compare users at the same age, never by calendar date
document the remaining uncertainty before scaling
Figure 4.1 The 3%, the 8% to 16% conversion and the 7% bounce-rate shift are the video's; the grid layout is a schematic.
T he Weakness of a Simple Bef ore-and-Af ter Comparison
At week eight the April cohort holds a clear 3% advantage over February, which seems proof that the simplified flow
kept more users. But in late March a major competitor unexpectedly shut down, flooding the market with stranded
subscribers, at the same moment as the product rollout. Now the gap is deeply ambiguous: did the product change
keep users, or did the competitor's refugees lift the numbers? This is the fundamental weakness of a standard before
and after cohort analysis: correlation is not causation when an outside market event coincides with an internal
change. The comparison isolated the customers' lifecycle trajectories but could not separate product impact from
environmental noise. What is needed is a method that measures the background market force directly, alongside the
change.
WEEK9 · TO PI C4 · CO HO RTS A ND C HA NG E
Control Cohorts and Dif f erence in Dif f erences
A control cohort is a parallel group in the same market that does not receive the change. Suppose the cancellation
update went only to web users, while mobile app users stayed on the old system. Mobile users experience the
competitor's exit but not the update. If the mobile share still active also rises 3% over the same window, background
market growth explains the entire gain and the update had zero incremental impact. When no parallel group exists, use
difference in differences with an unaffected internal baseline metric. Track, for the same users before and after
March, both the share still active and the referral rate: referral is unaffected by cancellation flows but responds just as
strongly to a competitor's influx. Lay the pre-change and post-change values of both metrics in a two-by-two grid, and
subtract the baseline shift from the primary metric's shift: that isolates the true, unconfounded product effect.
Worked Example and the Four-Step Framework
An e-commerce platform launches a new onboarding tutorial in June. First-purchase conversion jumps from 8% in
May to 16% in July: an apparent gain of 8 points. But a summer ad campaign also ran in July. Using the home page
bounce rate as the unaffected baseline, which improved by 7% thanks to better ad traffic, the difference in
differences gives 8 − 7 = 1 point: external marketing drove 7 of the 8 points, and the tutorial's true incremental gain is
just 1. To judge product changes reliably, follow four steps. First, define the change date and group users into strict,
age-aligned cohorts. Second, plot the lifecycle trajectories and check for concurrent outside events such as
marketing spikes or market shifts. Third, if confounders exist, choose a simultaneous control cohort or a stable,
unaffected baseline metric. Fourth, compute the true net effect with difference in differences and document the
remaining uncertainty before scaling decisions.
◈ KEYI DE A
Top-line growth can mask underlying behaviour, and unmonitored outside events make an observed improvement
causally ambiguous. Difference in differences subtracts the background movement to leave the true effect.
⚠ CO MMO NPITF ALL
Crediting a change for a lift that coincides with a competitor event or an ad campaign, or choosing a baseline metric
that the change itself can move.
◎ E XAM POI NT ER
Fix the change date, align cohorts by age, check for outside events, add a control cohort or baseline metric, subtract
the baseline shift and state the remaining uncertainty.
◍ INP RAC TICE
An apparent 8-point jump in first purchases shrank to 1 point once the summer ad campaign was netted out with
the bounce rate.
QUICKREC AP · TOPIC4
Compare cohorts by weeks since sign-up, never by calendar date.
A rival's exit made the April cohort's 3% lead ambiguous; a control cohort (mobile users) can settle it.
Difference in differences: primary shift − baseline shift; 8 − 7 = 1 point.
Four steps: define and align, plot and check, control or baseline, compute and document.
WEEK9 · TO PI C5 · CA LC U LATI NG C LV
P AR TC · L ES SON3 · CUSTOM ER LI FET IME VAL UE ( CL V)
Calculating CLV
Topic 5 of 10 · Serves learning objective 3
IN ONE LINE
Customer lifetime value is the cumulative value of a relationship, historic CLV is average order value times
frequency times lifespan and comparing it with acquisition cost shows whether an acquisition is worth making.
Why T his Matters
Bolt Drive's growth team hesitates over spending ₹5,000 in direct sales costs to win a commercial delivery fleet. The
first 30-day charging fee looks too small to justify it, but enterprise vans charge twice daily for years and each fleet
account is worth over ₹43,000 over three years. Or imagine a marketing team debating ₹3,000 to acquire a customer
whose first transaction is ₹1,200. It looks like a clear loss, but judging value transaction by transaction gives a
dangerous false signal. We need to model the whole relationship: a customer is not a static event but a continuous
revenue stream through time. Each order is a cash inflow, and these inflows add up. Customer lifetime value (CLV)
measures that cumulative economic output from the first interaction to the last, shifting the view from unit-level profit
to relationship-level equity.
THEC LV FO RM U LA ANDTHE PE T FO ODE XA M PLE
Historic CLV = order value × frequency × lifespan                                      From unit profit to relationship equity
Average order value             Purchase frequency                Customer lifespan                      A revenue stream through time
magnitude: ₹1,200                 rate: 12 a year               endurance: 1.5 years          each order is a cash inflow; CLV is the cumulative output
from the first interaction to the last
₹1,200 × 12 = ₹14,400 a year; × 1.5 years = ₹21,600
Historic CLV
CLV ₹21,600                      an exact benchmark from past transactions:
it grounds acquisition budgets, loyalty strategy
acquisition cost ₹3,000                                                                                    and long-term forecasts
CLV to CAC = 21,600 ÷ 3,000 = 7.2 to 1:
Predictive CLV
each rupee spent on acquisition returns ₹7.2 of lifetime revenue
forecasts the spending of active customers using churn
probability and purchase timing (for example the
a ₹3,000 acquisition cost against a ₹1,200 first order looks like a loss:
beta geometric negative binomial model)
judging single transactions gives a false signal
(the pet food subscription example)                                  historic: baseline guardrails; predictive: real-time priorities
enterprise vans: ₹5,000 sales cost against over ₹43,000 of lifetime value
Figure 5.1 The pet food figures, the 7.2 to 1 and the ₹43,000 are the video's and recompute.
T hree Parameters and the Historic Formula
Break the revenue stream into three parameters. Average order value is the monetary baseline of each transaction.
Purchase frequency is how often a customer buys in a year. Customer lifespan is how long the relationship stays
active. They represent the magnitude, rate and endurance of revenue, and raising any one scales the total. Together
they give the historic formula: CLV = average order value × purchase frequency × customer lifespan. This
retrospective calculation sets the baseline performance of a cohort and turns qualitative customer relationships into a
quantitative benchmark that grounds acquisition budgets, loyalty strategy and long-term forecasts.
WEEK9 · TO PI C5 · CA LC U LATI NG C LV
Worked Example: A Pet Food Subscription
A pet food subscription has an average order value of ₹1,200 per delivery. Customers buy once a month, so the
frequency is 12 orders a year and they stay for an average of 18 months, or 1.5 years. Step by step: ₹1,200 × 12 =
₹14,400 a year; extended over 1.5 years, ₹14,400 × 1.5 = ₹21,600. A typical subscriber generates over ₹21,000 of
baseline revenue. Return to the dilemma: should we spend ₹3,000 to acquire this customer? Comparing the ₹21,600
CLV with the ₹3,000 customer acquisition cost (CAC) gives a CLV to CAC ratio of 7.2 to 1: for every rupee invested in
acquisition, the business secures ₹7.2 of lifetime revenue. The ₹3,000 is clearly a sound investment.
Historic and Predictive CLV
Historic CLV averages the past performance of a cohort. Predictive CLV forecasts the future spending of active
individual customers. Data science models such as the beta geometric negative binomial distribution use churn
probability and variations in purchase timing to predict each customer's remaining value. Historic calculations set the
baseline guardrails for acquisition; predictive algorithms let teams prioritise loyalty effort in real time. Together they
give the quantitative basis for maximising the equity of the customer portfolio across the whole lifecycle.
◈ KEYI DE A
Single purchases often create a misleading impression of loss. Cumulative cash flow reveals what a customer is
really worth, and a CLV to CAC ratio above one validates an acquisition.
⚠ CO MMO NPITF ALL
Judging an acquisition by the first order alone. Ignore frequency and lifespan and a profitable customer looks like a
loss.
◎ E XAM POI NT ER
Put lifespan in years, multiply order value by frequency by lifespan and divide by CAC for the ratio; say which CLV
(historic or predictive) you used.
◍ INP RAC TICE
A fleet account that looked too small on its first 30-day fee was worth over ₹43,000 across three years against
₹5,000 of sales cost.
QUICKREC AP · TOPIC5
CLV = average order value × purchase frequency × customer lifespan.
₹1,200 × 12 × 1.5 years = ₹21,600; against ₹3,000 CAC the ratio is 7.2 to 1.
Historic CLV sets the baseline; predictive CLV (such as the beta geometric negative binomial model) forecasts
active customers.
WEEK9 · TO PI C6 · C LV INDECI SI O NS
  - **6.** Applying CLV to Business Decisions
PA RT C · TO PI C6OF10 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
CLV is the ceiling on acquisition spend and a guide to where to put loyalty effort, but it is an estimate: cap CAC
below it and validate new cohorts before scaling.
Why T his Matters
At Bolt Drive's command centre, support tickets are handled strictly first come, first served: a high-value fleet account
waits as long as an occasional driver. As costs climb, resources must be reallocated intelligently, so turnaround
guarantees are shifted by CLV tier. Now a company that accelerates acquisition and celebrates record month-over-
month growth while its cash vanishes. Every customer costs ₹20,000 to acquire but yields only ₹18,000 of lifetime
profit: the business bleeds ₹2,000 on every sign-up. Revenue soars, but without a rigorous CLV framework, scaling up
does not build an empire; it accelerates bankruptcy. This is the growth-at-any-cost paradox.
THEUNITECONOMICSW AT E RFA LL ANDWHE RE TOS PE ND
Unit economics waterfall (₹ per customer)                                        Where the value is, and how sure we are
gross lifetime revenue 30,000                                     Furniture retailer
budget shoppers ₹8,000, design shoppers ₹42,000; 70% of
− operating, fulfilment, goods 12,000           the loyalty budget moved to design shoppers: losing one
costs as much as five budget shoppers
CLV 18,000
acquisition cost 20,000                                                              Enterprise SaaS
start-up accounts ₹50,000 against enterprise ₹500,000:
unit profit = 18,000 − 20,000 = −₹2,000 on every sign-up                                move dedicated managers to enterprise accounts; align
effort to value at risk
CLV is the ceiling on what can safely be spent to acquire and serve
guardrail: CAC below CLV; in practice cap it at 50% to 70% of CLV                                             New channel
CLV 18,000 at 60%: a safe target near ₹10,800                                    CAC ₹1,200 against a historical CLV of ₹6,000 (5 to 1);
a confidence band puts CLV as low as ₹3,000 (2.5 to 1):
test small first
three pillars: set acquisition limits; allocate loyalty budgets by
segment value, not headcount; treat CLV as an estimate, not a constant
long lifespans: discount future cash (a rupee in two years is worth less)
'growth at any cost': scaling a negative unit margin only accelerates losses
and adjust CLV downward
Figure 6.1 The waterfall and the segment cases are the video's; the 60% used for ₹10,800 is the video's pick within its 50% to 70% range.
T he Waterf all and the CAC Ceiling
Break down the unit economics as a waterfall. A customer generates ₹30,000 of gross lifetime revenue; after
operating costs, fulfilment and the cost of goods sold, ₹18,000 remains as the raw customer lifetime value. Subtract
the ₹20,000 customer acquisition cost and the unit profit is negative. CLV is the absolute budget ceiling for acquiring
and serving a customer safely, which gives the guardrail: the maximum safe CAC must never exceed CLV. In
practice, disciplined growth teams add a safety buffer and cap acquisition spend at 50% to 70% of CLV. With a CLV of
₹18,000, a safe target is near ₹10,800 (60%). Crossing the boundary turns profitable expansion into structural
destruction. Three pillars follow: set acquisition limits that guarantee a positive unit margin; allocate loyalty budgets by
segment value, not by headcount; and treat CLV as an evolving statistical estimate, not a guaranteed constant.
WEEK9 · TO PI C6 · C LV INDECI SI O NS
Worked Examples: Where the Value Is
A furniture retailer has two segments: budget shoppers with an average CLV of ₹8,000 and design-conscious
shoppers worth ₹42,000. At first both got the same loyalty emails. After 70% of the loyalty budget was moved to the
high-value shoppers, with VIP support and tailored outreach, churn dropped markedly: losing one design shopper
costs as much as losing five budget shoppers (42,000 ÷ 8,000 = 5.25). The same logic applies to operations. An
enterprise software firm compares start-up accounts worth ₹50,000 with enterprise accounts worth ₹500,000. Rather
than splitting customer success managers equally, assigning dedicated managers to enterprise accounts protects
millions in revenue, even if start-up churn rises slightly. Align operations with value at risk, not with raw account
counts.
Limits of CLV: Conf idence and T ime
Now consider scaling a new channel. A campaign has a CAC of ₹1,200 against a historical CLV of ₹6,000, which looks
highly profitable (5 to 1). But new cohorts have unvalidated loyalty profiles, and a confidence band shows that CLV
could fall to ₹3,000 (2.5 to 1). The safe strategy is to test with small cohorts, set conservative limits and validate true
lifetime behaviour before scaling spend. For long lifespans, apply discounting: a rupee earned two years from now is
worth less today because of time and risk, so adjust CLV downward to avoid overestimating future worth. The rules
together: keep CAC below CLV, align loyalty spend with segment value and churn risk and validate new cohort
estimates rigorously.
◈ KEYI DE A
CAC must not exceed the CLV ceiling. Positive unit economics protect a business from scaling its losses, and
focusing spend on high-value segments preserves more revenue than equal allocation.
⚠ CO MMO NPITF ALL
Scaling a channel on a historical CLV without a confidence band, or treating CLV as a constant. New cohorts and
long lifespans both call for caution.
◎ E XAM POI NT ER
Build the waterfall, subtract CAC for unit profit, apply the 50% to 70% cap and stress the CLV with a confidence band
and discounting before approving spend.
◍ INP RAC TICE
Moving 70% of the loyalty budget to the ₹42,000 design shoppers cut churn where each loss cost five budget
shoppers' worth.
QUICKREC AP · TOPIC6
₹30,000 revenue − ₹12,000 costs = ₹18,000 CLV; against ₹20,000 CAC the unit profit is −₹2,000.
CAC below CLV; cap it at 50% to 70% of CLV (₹10,800 at 60% of ₹18,000).
Budget loyalty effort by segment value: ₹8,000 against ₹42,000; ₹50,000 against ₹500,000.
CLV is an estimate: a ₹6,000 CLV may be ₹3,000; discount far-off cash.
W E E K 9 · TO PI C 7 · RE PE AT PU RC HA SE RATE
P AR TD · L ES SON4 · R EP EAT PURC HAS EB EHAVI OUR
Measuring Repeat Purchase Rate
Topic 7 of 10 · Serves learning objective 4
IN ONE LINE
Repeat purchase rate, frequency and interval show how customers behave within weeks, long before an annual
CLV model can confirm a change.
Why T his Matters
Bolt Drive launches an off-peak overnight charging discount to lift driver frequency around midnight. Annual financial
projections will not show the financial effect of this pricing change for another nine months. But filtering the live feed
to weekly driver repeat visits over 30 days shows the response at once. A speciality coffee brand sees the same thing.
In the second quarter, transactions reveal a quiet surge, yet the annual CLV model shows no change at all, because
lifetime value is updated only once a year and leaves a months-long blind spot. Meanwhile the repeat purchase rate
jumps from 22% to 31% in just eight weeks. Immediate transaction data reveals strategic shifts long before annual
financial models can confirm them.
RAT E , FRE QUENCY , INTE RV ALANDTHESHO RT WINDOW
1,000 acquired customers: who came back?                                           Why a short window gives faster signals
720 bought once                                                   280 repeat                                                 all-time repeat rate: 28%
years of history dilute recent change
repeat purchase rate = customers with two or more purchases ÷ acquired × 100%
= 280 ÷ 1,000 = 28%
last 90 days: 62 ÷ 180: 34.4%
frequency = additional orders ÷ repeat customers = 520 ÷ 280 = 1.86         detects the new subscription option at once
26 days                              61 days
Decision velocity
15 Jan                  10 Feb                                          12 Apr                     coffee brand: repeat rate rose from 22% to 31% in eight
weeks, while the annual CLV model showed nothing for months
interval = average gap = (26 + 61) ÷ 2 = 43.5 days
widening or irregular gaps flag falling engagement early; tight,
predictable gaps show habit and allow automated timing of campaigns                                       An early warning system
watch the rate continuously: optimise loyalty tactics, pivot
three dimensions: how many return (rate), how often (frequency)
weak offers and commit capital with real-time confidence
and how regularly (interval)
Figure 7.1 All figures are the video's and recompute (520 ÷ 280 = 1.857; 26 and 61 days average 43.5; 62 ÷ 180 = 34.4%).
T hree Dimensions of Loyalty
To capture early signals, split loyalty into three actionable dimensions. Repeat purchase rate is the percentage of the
customer base that returns for a second transaction. Purchase frequency is how many additional times those
returning customers buy. Purchase interval is the spacing and regularity between consecutive orders. Together they
turn raw ledger entries into a picture of continued use, depth and behavioural trajectory. Picture one acquisition cohort
over a window: it splits into two paths, single-purchase customers who never return and repeat customers who buy
again. That division gives the physical basis for the rate. Its real strength is decision velocity: when the coffee brand
launched a new subscription option, the monthly repeat rate responded within eight weeks, confirming product-market
fit at once, where waiting for the annual CLV model would have cost months of expansion.
W E E K 9 · TO PI C 7 · RE PE AT PU RC HA SE RATE
Worked Example: A Ledger of 1,000 Customers
Repeat purchase rate = customers with two or more purchases ÷ total acquired customers × 100%. In a ledger of
1,000 acquired customers, 280 bought at least twice and 720 only once: 280 ÷ 1,000 = 28%. The rate says who came
back; frequency says how deeply. Frequency = additional orders by repeat customers ÷ number of repeat
customers. The 280 repeat customers made 520 additional orders, so 520 ÷ 280 = 1.86 repeat orders per returning
customer. For the interval, take a customer who buys on 15 January, 10 February and 12 April. The first gap is 26 days
and the second is 61, so the average interval is (26 + 61) ÷ 2 = 43.5 days. Widening or irregular intervals flag declining
engagement early; tight, predictable ones show habit and allow precisely timed loyalty campaigns.
Window Length and Dilution
Computing the rate over all historical data causes metric dilution: years of past transactions mask recent
performance. Compare the all-time repeat rate of 28% with a 90-day window. In the last 90 days, 180 new customers
were acquired and 62 made a repeat purchase: 62 ÷ 180 = 34.4%. The 90-day window picks up the recent subscription
growth at once, which shows that tighter time windows give faster, more actionable decision signals. Watched
continuously, the rate becomes an early warning system that lets teams refine loyalty tactics, pivot weak offers and
commit capital with confidence.
◈ KEYI DE A
Annual CLV models lag real behaviour, while repeat rate tracks changes within weeks. Rate and frequency show
engagement depth, intervals show habit and shorter windows validate decisions faster.
⚠ CO MMO NPITF ALL
Computing the repeat rate over all history. Old transactions dilute the recent change you are trying to detect.
◎ E XAM POI NT ER
Count customers with two or more orders over those acquired; count extra orders over repeat customers; average
the gaps; and recompute on a recent window.
◍ INP RAC TICE
The coffee brand saw its repeat rate go from 22% to 31% in eight weeks while the annual CLV model had not yet
moved.
QUICKREC AP · TOPIC7
Rate (who returns), frequency (how often) and interval (how regularly).
280 ÷ 1,000 = 28%; 520 ÷ 280 = 1.86; gaps of 26 and 61 days average 43.5.
Last 90 days: 62 ÷ 180 = 34.4%, against 28% over all time.
WEEK9 · TO PI C8 · D RI VE RS OF RE PE AT BE HA VI OUR
  - **8.** Drivers of Repeat Behaviour
PA RT D · TO PI C8OF10 · SE RV ES LE A RNI NG O BJ EC TI VE4
IN ONE LINE
Repeat behaviour rests on satisfaction, convenience and emotional loyalty, and the lasting fix is to match the
tactic to whichever driver is limiting, not to discount.
Why T his Matters
Bolt Drive spends months offering 10% charging discounts, yet driver loyalty barely moves: price cuts alone do not
build true loyalty. Then the app adds guaranteed charger reservations and personalised battery health insights, and
drivers return far more often, with weekly repeat sessions rising across every regional hub, faster than projected.
Convenience and personalised insight were the real levers. A bookshop shows the same thing. A flat 5% loyalty
discount lifted repeat purchases by just 2%. The shop kept the 5% but added early access to author events and
personalised annual reading recaps, and repeat purchases rose by 12%: a six-fold gain from the same discount.
Discounting targets a transaction; event access and personal recaps tap deeper emotional drivers.
TH RE E LAY E RS OF RE PE AT BE HAVIOU R, ANDTHEDIAGNOSTICO RD ER
Three layers of repeat behaviour                                                          Diagnose the limiting driver, in order
Emotional loyalty                                          1 Satisfaction below 7?
trust, recognition, shared identity:
stop and fix the product: no marketing lever helps
the brand becomes irreplaceable
Convenience and habit                                          2 Satisfaction high, frequency low?
makes buying effortless: removes friction, creates
friction is the bottleneck: improve convenience
routine
Product satisfaction                                         3 Repeats only during discounts?
meets the core functional need: the non-negotiable base
emotional connection is missing: build it
repeat likelihood = f(satisfaction, convenience, emotional loyalty), each scored 0 to 10
Bookshop: a flat 5% discount lifted repeat purchases 2%;
profile 9, 9 and 1: repeat buying looks high but is fragile
5% plus author events and annual recaps lifted them 12%
two customers, both with an 85% repeat rate: a rival offers 20% off
spuriously loyal                                               truly loyal                       fitness app, 40% churn in three months, satisfaction 9 of 10:
bound by convenience: defects                               emotional and satisfied: stays           auto-renewal and notifications (convenience), progress reports
and streaks (emotional loyalty) cut churn
the observed repeat rate shows the past; emotional loyalty predicts resilience
Figure 8.1 The layers, the 9, 9 and 1 profile, the 85% repeat rate and the 20% rival discount are the video's.
T he T hree-Layer Model and Spurious Loyalty
Model repeat behaviour as three layers. At the base is product satisfaction: unless the core functional need is met, no
tactic above it can work. Above it sits convenience (habit), which makes buying effortless. At the top is emotional
loyalty, built on trust, recognition and shared identity, which makes the brand irreplaceable. Repeat likelihood is a
function of the three, R = f(S, C, E), each scored from 0 to 10. A customer scoring satisfaction 9, convenience 9 but
emotional loyalty 1 repeats often, but the loyalty is fragile; high scores on all three give high lifetime value and a strong
defence against competitors. This imbalance separates true from spurious loyalty. Two customers can show the
same 85% repeat rate in normal conditions. When a competitor enters with a 20% discount, the spuriously loyal
customer, held only by convenience, defects at once; the truly loyal one, anchored by emotional connection and
satisfaction, stays. The observed repeat rate reflects the past; emotional loyalty predicts resilience under competitive
pressure.
WEEK9 · TO PI C8 · D RI VE RS OF RE PE AT BE HA VI OUR
Diagnosing the Limiting Driver
Managers should work down a sequential decision tree. First, check satisfaction: if S is below 7, stop and fix product
quality, because no marketing lever can compensate for a broken core product. Second, check convenience: if
satisfaction is high but repurchase frequency is low, friction is the bottleneck. Third, check emotional loyalty: if repeat
behaviour appears only during promotional discounts, the emotional connection is missing. Apply it to a subscription
fitness app with 40% churn within three months. Member surveys give satisfaction of 9 out of 10, so the product
works. Convenience is low (manual workout selection and complex scheduling) and emotional loyalty is zero (no
progress tracking or community recognition). The app adds auto-renewal and push notifications for convenience, and
monthly progress reports and streak achievements for emotional loyalty, and churn falls significantly.
Choosing Between T wo T actics
A direct-to-consumer skincare brand weighs two tactics of equal cost. Tactic A sends monthly 10% discount emails.
Tactic B sends personalised skin health snapshots with progress charts and tailored usage advice. Discount emails
address convenience but give diminishing returns and breed price sensitivity. The snapshot targets emotional loyalty
and also raises satisfaction by helping users get better results, so it lifts customer lifetime value, because personal
expertise builds brand equity that competitors cannot easily copy. In summary: treat satisfaction as the non-
negotiable foundation, use habit and convenience to remove buying effort and build emotional loyalty to lower price
sensitivity and defend against competitor erosion. Managers can then stop over-investing in expensive discounts and
build relationships that survive market competition.
◈ KEYI DE A
Spurious loyalty is repeat buying that relies on convenience alone, and it breaks when a rival discounts. Assess
product satisfaction first, then convenience, then emotional loyalty.
⚠ CO MMO NPITF ALL
Reading a high repeat rate as proof of loyalty, or answering every problem with a discount. Both ignore which driver
is actually limiting.
◎ E XAM POI NT ER
Run the tree in order: S below 7 means fix the product; high S with low frequency means friction; repeats only on
discount means no emotional loyalty. Match one tactic to each.
◍ INP RAC TICE
The bookshop's events and recaps lifted repeat purchases by 12% against 2% from a flat 5% discount alone.
QUICKREC AP · TOPIC8
Three layers: satisfaction (base), convenience and habit, emotional loyalty (top); R = f(S, C, E), each 0 to 10.
A 9, 9, 1 profile repeats often but is fragile: it defects to a 20% rival discount.
Tree: S below 7, fix the product; friction next; then emotional loyalty.
Personalised value beats discounts: 12% against 2% at the bookshop.
WEEK9 · TO PI C9 · C HA NNE L PE RF O RM A NC E
P AR TE · L ES SON5 · M AR K ET I NG AND AD VER TISI NG ANAL YTICS
Measuring Marketing Channel Performance
Topic 9 of 10 · Serves learning objective 5
IN ONE LINE
Acquisition cost alone misleads: the cheapest channel is often not the most valuable, so compare CAC with CLV
and check payback before moving budget.
Why T his Matters
Bolt Drive compares two driver acquisition channels. Paid social ads cost ₹400 per new driver; fleet referral
partnerships cost ₹800. Six-month usage logs show that referred fleet drivers use chargers four times as often as
social leads, which gives much higher lifetime margins: social drivers return 1 to 4.5, referral drivers an extraordinary 1
to 8.1. That profit multiplier changes the channel strategy: performance has to be judged beyond the first acquisition
cost. Or take two channels side by side. Instagram ads cost ₹450 per new customer, so cutting the referral budget
looks like an obvious saving. Three months later the surprise comes: the Instagram customers spent only ₹1,800 in
total, while the referred customers spent ₹6,500. Raw acquisition cost hid the real picture of profitability.
INS TA G RA MAGAINST RE FE RRA L
Two channels for a jewellery brand
Why channels differ
Instagram ads                    Referral programme
Organic search
Spend                                   ₹45,000                          ₹35,000
high-intent buyers seeking solutions
New customers                           100
Paid social
CAC                                     ₹450                             ₹700                    impulse-driven shoppers, lower long-term intent
CLV                                     ₹1,800                           ₹6,500                  Referral
trusted recommendations: loyal, high-spending buyers
CAC to CLV                              1 to 4                           1 to 9.3
benchmark: CAC to CLV of 1 to 3 or better
Profit per customer                     ₹1,350                           ₹5,800
reallocate, do not cut: moving from 60% Instagram and
Payback (₹1,000 a month)                0.45 months                      0.7 months                             40% referral to 40% and 60% raises net profit
referral costs ₹250 more upfront per customer but earns over four times                        quarterly: calculate CAC, forecast CLV, check payback,
the profit (5,800 ÷ 1,350); both pay back in under a month                                               reallocate capital
CAC = total marketing spend ÷ new customers acquired in the same period                    opening case: paid social ₹400 and fleet referral ₹800 a driver;
returns of 1 to 4.5 and 1 to 8.1
(₹50,000 for 100 customers is ₹500 each)
Figure 9.1 The jewellery figures recompute (1,800 ÷ 450 = 4; 6,500 ÷ 700 = 9.3; 5,800 ÷ 1,350 = 4.3); the 1 to 4.5 and 1 to 8.1 of the
opening are stated, not derivable.
CAC, CLV and the Ratio
Customer acquisition cost (CAC) turns total marketing spend in a channel into a single cost per customer: CAC =
total marketing spend in a period ÷ new customers acquired in the same period. Spend ₹50,000 on a channel and win
100 customers and the CAC is ₹500. Acquisition cost is only half the equation: a cheap customer who leaves at once
is worth far less than an expensive one who buys repeatedly. CLV measures the total revenue one customer generates
over the whole relationship. Comparing the two as the CAC to CLV ratio reveals channel economics, and a ratio of 1 to
3 or better marks a healthy, sustainable channel. Channels differ in value because they attract different customer
archetypes: organic search attracts high-intent buyers seeking immediate solutions; paid social captures impulse-
driven shoppers with lower long-term intent; referral programmes use trusted recommendations and so bring loyal,
high-spending buyers. Normalising spend as CAC and setting it against CLV accounts for that variation and prevents
costly allocation mistakes.
WEEK9 · TO PI C9 · C HA NNE L PE RF O RM A NC E
Worked Example: A Jewellery Brand
A retail jewellery brand runs two campaigns. Instagram ads spend ₹45,000 to acquire 100 customers: CAC ₹450, CLV
₹1,800, a CAC to CLV ratio of 1 to 4 and a profit of ₹1,350 per customer. The referral programme spends ₹35,000 for
50 customers: a higher CAC of ₹700 but a CLV of ₹6,500, a ratio of 1 to 9.3 and a profit of ₹5,800 per customer.
Referral costs ₹250 more upfront per customer, yet earns over four times the profit per customer of Instagram.
Beyond lifetime profit, cash flow timing matters, so use the payback period: the number of months it takes customer
spending to recover the acquisition cost. With average monthly spend of ₹1,000 per customer, Instagram recovers its
₹450 in under half a month (0.45) and referral needs 0.7 months. Short paybacks free capital sooner for reinvestment.
Reallocate, Do Not Cut
With these metrics, marketing leaders optimise a portfolio instead of making binary cuts. Moving the budget from 60%
Instagram and 40% referral to 40% Instagram and 60% referral raises overall net profit: Instagram stays profitable and
scales customer volume, while referral maximises high-margin return. A quarterly decision framework keeps this
disciplined: calculate CAC, forecast CLV, check payback and reallocate capital. Regular portfolio reviews balance fast
payback against higher net profit margins.
◈ KEYI DE A
CAC in isolation misleads. Different channels attract customers who spend very differently, and comparing CAC with
CLV, with a minimum of 1 to 3, shows the genuine economic return.
⚠ CO MMO NPITF ALL
Cutting the channel with the higher CAC. A dearer channel can return several times more per rupee, as the referral
programme does.
◎ E XAM POI NT ER
Compute CAC from spend and customers, set CLV beside it for the ratio and profit per customer, add the payback
period, then reallocate the budget instead of cutting.
◍ INP RAC TICE
Shifting from a 60-40 to a 40-60 split between Instagram and referral raised net profit while Instagram kept scaling
volume.
QUICKREC AP · TOPIC9
CAC = spend ÷ new customers; judge it only beside CLV; a ratio of 1 to 3 or better is healthy.
Instagram: CAC ₹450, CLV ₹1,800, 1 to 4. Referral: CAC ₹700, CLV ₹6,500, 1 to 9.3.
Payback: 0.45 and 0.7 months at ₹1,000 a month.
Reallocate across channels; review quarterly.
WEEK9 · TO PI C10 · AD SPE ND A ND OU TC OMES
  - **10.** Connecting Ad Spend to Business Outcomes
PA RT E · TO PI C10OF10 · SE RV ES LE A RNI NG O BJ EC TI VE5
IN ONE LINE
A first-week return on ad spend can mislead; follow the spend through repeat purchases to lifetime value, and
scale only when the long-run ratio has matured.
Why T his Matters
A discounted summer promotion delivers a staggering 6 to 1 return on ad spend in its first week, and marketing
celebrates. Two months later the data show that the promotional drivers have stopped using Bolt Drive stations
altogether. Judging a campaign on immediate return alone can mislead. Picture two ad campaigns side by side.
Campaign A offers an aggressive 40% discount and returns six times the ad spend in week one: ₹300,000. Campaign
B offers a modest 10% discount and brings in only ₹150,000, a three-times return on the platform dashboard. A looks
like the undisputed winner. Six months on, the long-term data reverse the picture: A attracted bargain hunters with a
repeat purchase rate of just 9%, or 45 repeat buyers, while B captured loyal customers with a 34% repeat rate, or 68
repeat buyers. The weaker campaign in week one built a far better base of repeat revenue.
TWOCAM PA IGNSANDTHE AT T RI BU TIONCHAIN
Two campaigns, each with ₹50,000 of ad spend
The attribution chain
Campaign A (40% off)                       Campaign B (10% off)
ad spend
Week-one revenue                              ₹300,000                                   ₹150,000
clicks
ROAS                                          6 times                                    3 times
new customers
New customers; CAC                            500; ₹100                                  200; ₹250
Repeat rate at 6 months                       9% = 45 buyers                             34% = 68 buyers                        week-one revenue
Lifetime value (CLV)                          ₹600                                       ₹1,700                                 month-six repeats
CLV to CAC                                    6.0 to 1                                   6.8 to 1                                 lifetime value
A wins week one and loses the long run: bargain hunters seldom return
judging at one node is a blind spot
A is a top-heavy funnel (wide at the first sale, thin at repeat);
B is a balanced cylinder that keeps its weight through month six                        three horizons: 30-day ROAS for creative
testing; 90-day repeat rates for churn;
ROAS = revenue ÷ ad spend: 300,000 ÷ 50,000 = 6; CAC = spend ÷ customers                   scale only on mature six-month CLV to CAC
two months on, the promotional drivers had stopped using the stations
(the video's cumulative figures, ₹327,000 against ₹218,000, do not reconcile: see the QA note)
Figure 10.1 Every figure in the table is the video's and recomputes; the video's cumulative net revenue of ₹327,000 against ₹218,000
does not (see the QA note).
T he Attribution Chain
To make sense of the divergence, model behaviour not as isolated transactions but as a continuous pipeline. Ad
spend flows into ad clicks, then into newly acquired customers, into week-one revenue, on into month-six repeat
purchases and finally into total customer lifetime value. Every rupee travels the whole pipeline, and judging
performance at any single node creates a dangerous blind spot. The shapes of the two funnels show why the
campaigns behave so differently. Campaign A is a top-heavy funnel: wide at the first conversion, with 500 customers,
but narrow at repeat purchase. Campaign B is a balanced cylinder: 200 initial customers, but strong weight maintained
through month six. A cashes in its potential lifetime value at once, while B keeps customer capital across time.
WEEK9 · TO PI C10 · AD SPE ND A ND OU TC OMES
Worked Example: ROAS, CAC, CLV and the Ratio
Return on ad spend (ROAS) = revenue generated ÷ ad spend. Campaign A: ₹300,000 ÷ ₹50,000 = 6 times; Campaign B
is 3 times. CAC = total ad spend ÷ new customers: A acquired 500 buyers at ₹100 each, and B cost ₹250 per customer
(₹50,000 ÷ 200). Now bring in customer lifetime value, the sum of all revenue a buyer generates across the
relationship. A's price-sensitive buyers rarely return, so its CLV is ₹600. B's customers make frequent repeat
purchases, so its CLV is ₹1,700. The ultimate efficiency measure is the CLV to CAC ratio: A gives ₹600 ÷ ₹100 = 6.0 to
1 and B gives ₹1,700 ÷ ₹250 = 6.8 to 1. B produces more value per acquisition rupee, and the video adds that it also
generates higher cumulative net revenue (₹327,000 against ₹218,000 for A).
A T hree-Horizon Framework
The analysis gives a framework for ad allocation. First, use 30-day ROAS for campaign velocity and creative testing.
Second, track 90-day repeat rates to spot early churn or loyalty patterns. Third, make major budget-scaling decisions
only after the six-month CLV to CAC ratios have matured. Relying only on immediate platform reports misallocates
capital towards one-time buyers, whereas full attribution protects long-term profitability and sustainable growth.
◈ KEYI DE A
Initial sales spikes can mislead, because high early revenue often masks poor loyalty. Compare lifetime earnings
with acquisition cost, use early returns for creative testing and scale the core budget only once repeat patterns are
clear.
⚠ CO MMO NPITF ALL
Doubling the budget of the campaign with the best week-one ROAS. Deep discounts buy bargain hunters who do not
come back.
◎ E XAM POI NT ER
Compute ROAS and CAC, add repeat rate and CLV, form the CLV to CAC ratio and state which horizon (30 days, 90
days or six months) supports which decision.
◍ INP RAC TICE
The 6 to 1 summer promotion looked like a triumph in week one; two months on, its drivers had stopped using the
stations.
QUICKREC AP · TOPIC10
ROAS = revenue ÷ ad spend: A is 6 times, B is 3 times.
Repeat rates at six months: A 9% (45 buyers), B 34% (68 buyers).
CLV to CAC: A 600 ÷ 100 = 6.0; B 1,700 ÷ 250 = 6.8.
30 days for creative tests, 90 days for repeat rates, six months before scaling.
WEEK9 · CO NSO LI D ATI ON
Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO            What you should now be able to do                                                                                Where it was covered
  - **1.** Define customer lifecycle stages and related metrics                                                             Topics 1–2 · Figs 1.1, 1.2, 2.1
  - **2.** Build and use cohort analysis to evaluate campaigns and product changes                                          Topics 3–4 · Figs 3.1, 4.1
  - **3.** Calculate and apply customer lifetime value (CLV) to business decisions                                          Topics 5–6 · Figs 5.1, 6.1
  - **4.** Analyse repeat purchase behaviour and its drivers                                                                Topics 7–8 · Figs 7.1, 8.1
  - **5.** Measure marketing and advertising channel performance and connect ad                                             Topics 9–10 · Figs 9.1, 10.1
spend to business outcomes
The Module in Brief
A customer moves through five lifecycle stages (acquisition, activation, loyalty, referral and revenue) and cycles
through them repeatedly, not just once: the meditation app's user went from acquired to activated to loyal to referred.
The lifecycle view tells you where to zoom in, and the funnel, the skill you already have, gives the detail once you are
there. Cohort analysis and customer lifetime value together answer the real question of what a customer is actually
worth: it is exactly what the skincare brand's cohort view caught, a decline hiding under months of rising total revenue.
Repeat purchase rate is the immediate observable signal that CLV cannot yet give you: it flags a problem today, well
before a full CLV figure would catch up. And acquisition cost only means something once it is compared with lifetime
value; it is never judged on its own.
THEMODU LE AT AG LA NCE
What is a customer actually worth? Five lenses
Lifecycle                     Cohorts                              CLV                           Repeat rate                       Channels
five stages as a            group by start date;                 order value ×                   the early signal that          CAC beside CLV; judge
cycle; the funnel             net out outside                frequency × lifespan;                moves before CLV                campaigns at six
zooms in                      events                           cap CAC                                                            months
the lifecycle tells you where to point the funnel; cohorts and CLV tell you what customers are worth
Never judge acquisition cost, or a campaign, on its own
Figure M1 Lifecycle, cohorts, CLV, repeat rate and channels: five lenses on what a customer is worth.
WEEK9 · CO NSO LI D ATI ON
Glossary and Self-Check
Term                                   Definition                                                                        Topic
Acquisition cohort                     A group of customers who first bought or registered in the same time window       3
Activation                             The first key action, such as a first session, completed within 24 hours          1
Attribution chain                      The path from ad spend through clicks, customers and repeat purchases to
lifetime value
Cohort decay curve                     The fall of spend or active share with age: R(t) = R₀ × e^(−λt)                   3
Confounder                             An outside event, such as a competitor's exit, that coincides with a change       4
Control cohort                         A group in the same market that did not receive the change                        4
Customer acquisition cost              Total marketing spend divided by new customers acquired                           5, 9
(CAC)
Term                                   Definition                                                                        Topic
Customer lifetime value (CLV)          The cumulative value a customer generates over the relationship                   5, 6
Difference in differences              The shift in the target metric minus the shift in an unaffected baseline metric   4
Emotional loyalty                      Loyalty built on trust, recognition and shared identity                           8
Funnel conversion rate                 Users at step B divided by users at step A, times 100%                            2
Metric dilution                        Old transactions masking recent performance in an all-time rate                   7
Payback period                         Months for customer spending to recover the acquisition cost                      9
Predictive CLV                         A forecast of an active customer's remaining value                                5
Term                                   Definition                                                                        Topic
Purchase frequency                     Additional orders divided by repeat customers                                     7
Purchase interval                      The average gap between consecutive orders                                        7
Repeat purchase rate                   Customers with two or more purchases, over customers acquired                     7
ROAS                                   Revenue generated divided by ad spend
Spurious loyalty                       Repeat buying held only by convenience, which fails under a rival discount        8
Stage health                           Users progressing divided by users in the stage, times 100%                       2
Unit economics waterfall               Gross lifetime revenue less costs gives CLV, less CAC gives unit profit           6
WEEK9 · CO NSO LI D ATI ON

### Self-Check
Ungraded practice. Answer from memory first, then check.
Q1 Name the five lifecycle stages and one metric for each.
Acquisition, activation, loyalty, referral, revenue. Cost per acquisition; share completing the first key action in 24 hours; weekly
active users; invite conversion rate; conversion and average spend per user.
Q2 The lifecycle shows a 42% score at the loyalty stage; a nested funnel shows 65% reach the reorder screen and 28%
complete. What does each view tell you?
The lifecycle says what is broken; the funnel says how to fix it. The drop is at the reorder step, a confusing delivery selection
screen, not product quality.
Q3 Revenue rises from ₹100,000 to ₹200,000, but each new monthly cohort spends about 8% less. What does this show
and how do you read a cohort table?
Acquisition volume is hiding falling quality. Read across a row for one cohort's decay; read down a column for quality at the same
age.
Q4 A tutorial lifts first-purchase conversion from 8% to 16% while the bounce rate (unaffected by it) improves by 7. What is
the true effect?
1 point. Difference in differences: 8 − 7; the summer ad campaign explains the rest.
Q5 Order value ₹1,200, 12 orders a year, 18 months, CAC ₹3,000. Find CLV and the ratio.
₹21,600; 7.2 to 1. 1,200 × 12 × 1.5; 21,600 ÷ 3,000.
Q6 CLV is ₹18,000 and CAC ₹20,000. What is the unit profit, and what is a safe CAC?
−₹2,000; about ₹10,800. CAC must stay below CLV; cap it at 50% to 70% (here 60%).
Q7 Of 1,000 customers, 280 bought twice or more with 520 extra orders. Find the repeat rate and the frequency.
28%; 1.86. 280 ÷ 1,000; 520 ÷ 280. A 90-day window with 62 of 180 gives 34.4%.
Q8 Two customers repeat at 85%; a rival offers 20% off and one leaves. Why?
Spurious loyalty. Held by convenience alone (for example S 9, C 9, E 1); the loyal one has emotional connection and satisfaction.
Q9 Instagram: ₹45,000 for 100 customers, CLV ₹1,800. Referral: ₹35,000 for 50, CLV ₹6,500. Compare the channels.
CAC ₹450 against ₹700; ratios 1 to 4 against 1 to 9.3; profit ₹1,350 against ₹5,800. Referral wins per customer; reallocate instead
of cutting.
Q10 Campaign A: ROAS 6, CAC ₹100, CLV ₹600. Campaign B: ROAS 3, CAC ₹250, CLV ₹1,700. Which scales?
B. CLV to CAC of 6.8 against 6.0, and 34% against 9% repeat: scale only on mature six-month ratios.
