# Module 10: Loyalty and Churn Analytics

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · RFM Segmentation
  - **1.** The RFM scoring method
  - **2.** Using RFM for targeting
- **Part B.** Lesson 2 · Loyalty Metrics
  - **3.** Calculating the loyalty rate
  - **4.** Benchmarking loyalty
- **Part C.** Lesson 3 · Churn Analysis
  - **5.** Defining and measuring churn
  - **6.** Early warning signals and churn prediction
  - **7.** Propensity against uplift modelling for loyalty
- **Part D.** Lesson 4 · Customer Prof itability Analysis
  - **8.** Cost-to-serve basics
  - **9.** Balancing cost and margin
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK10 · F RO NT M ATTE R
This module covers how to segment customers by value and detect churn early, including the distinction between
predicting who will churn and predicting who can be saved. Learners build RFM segments, track loyalty metrics,
analyse churn, differentiate propensity from uplift modelling and assess customer profitability.
The module aims to stop you treating every customer the same, and to put loyalty budget and attention where it can
genuinely make a difference. RFM stands for recency, frequency and monetary value: three simple signals that need
no complex modelling and still segment a customer base well, as the electronics retailer found when it replaced one
blanket 15% discount with sharper, segment-specific offers. To measure loyalty you must subtract new customers
before you divide, because raw growth can quietly mask real churn: a meal kit company's steady 55% rolling figure hid
a decline to 45% among its newest customers. What counts as churned varies by category, so it must be defined
deliberately: a mattress retailer that borrowed a grocery app's threshold saw churn read above 95%. Propensity asks
who is likely to churn; uplift asks who can actually be saved, and the second question is the one the loyalty budget
should target. And revenue is not the same as margin once cost to serve is counted: your biggest customers and your
most profitable customers can be two completely different lists.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Build and apply RFM segmentation for customer targeting.
  - **2.** Calculate and benchmark customer loyalty metrics.
  - **3.** Analyse churn and identify early warning signals.
  - **4.** Differentiate propensity and uplift modelling approaches for targeting loyalty interventions.
  - **5.** Assess customer profitability beyond revenue.
Three Ideas the Module Keeps Returning To
I DEA 1I DEA 2I DEA 3
T reat Custo m ers                     D ef ine Bef o re Yo u Measure                  Save and Serve Wisely
D if f erently                    Loyalty and churn depend on a start point,   Spend on those who can be saved and on
Segment by behaviour, and give each          a window and a category: set them first.      those who are profitable, not on those
segment the action it can respond to.                                                              who are merely big.
WEEK10 · F RO NT M ATTE R
Topic Map
Topic        What it covers                                                                                   Lesson       Serves
  - **1.** Recency, frequency and monetary signals; quintile scores; the 555 to 111 code; segment           1            LO 1
tiers; RFMC
  - **2.** Blanket against targeted campaigns; segment actions; the profit comparison; expected             1            LO 1
value
  - **3.** Net growth against loyalty rate; the formula; cohort-based and rolling measures; the             2            LO 2
masked decline
  - **4.** Internal trends; the four method choices; restating a benchmark; survival curves; channel        2            LO 2
mix
  - **5.** Category-specific inactivity windows; the churn rate; empirical thresholds; the six-step         3            LO 3
framework
  - **6.** The decay pattern; four indicator categories; convergence; rule-based and weighted               3            LO 3
scores
  - **7.** Risk against responsiveness; the two-by-two; randomised tests; a SaaS example                    3            LO 4
  - **8.** Cost to serve; the four drivers; the waterfall; two accounts; the two-by-two of revenue          4            LO 5
against cost
  - **9.** True profit; unprofitable channels; whether loyalty spend pays; service tiers                    4            LO 5
Beyond the Videos
Activity                               What it involves                                                                Time
Practice quizzes                       One after each of the four lessons, based on the lesson content                 —
Reference 1                            Judah Phillips, Ecommerce Analytics: Chapter 9                                  —
Experiential lab                       Conduct RFM segmentation and churn analysis                                     60 mins
Live session                           Loyalty strategy discussion; prioritising customers for intervention            60 mins
WEEK10 · F RO NT M ATTE R
Key Terms and Formulas at a Glance
RFM sco re                                                               Cham pio ns
Recency, frequency, monetary: 1 to 5 each.                               Top RFM scores: recent, frequent, high spend.
At risk                                                                  Lo yalt y rat e
High frequency and spend, recency dropping.                              Share of starting customers still active.
Ro lling m easure                                                        Survival curve
Share active in one window still active later.                           Share still active plotted over time.
Churn rat e                                                              Inact ivit y t hresho ld
Customers lost ÷ active at the start.                                    Silence that counts as churn, by category.
Early warning signal                                                     Pro pensit y
A behavioural shift before formal churn.                                 Probability that a customer churns.
Uplif t                                                                  Lo st cause
Change in churn caused by an intervention.                               High risk, no response to treatment.
Co st t o serve                                                          True pro f it
Operating cost of serving a customer.                                    Revenue − cost to serve − acquisition cost.
The Formulas Worth Memorising
Result                          Formula                                                          Worked instance
Loyalty rate                    (active at end − new customers) ÷ starting active ×              (1,100 − 300) ÷ 1,000 = 80%
100%
Churn rate                      customers lost in the period ÷ active at the start × 100%        500 ÷ 10,000 = 5%
Link                            loyalty rate + churn rate = 100%                                 85% and 15%
Expected campaign               segment size × response rate × order value − campaign            12,000 × 6% × $120 − $500 = $85,900
profit                          cost
Decay of loyalty                R(t) = R₀ × e^(−kt)                                              restates a 14-day rate on 30 days
Uplift                          churn probability with the offer less without it (treated        needs a randomised test
against control)
Cost to serve                   shipping and logistics + support + payment fees +                the four drivers
returns + overheads
True profit                     revenue − cost to serve − acquisition cost                       50,000 − 40,000 − 15,000 = −₹5,000
40%                                   80%                               2.5%                                −₹5,000
of annual revenue from the            loyalty rate behind a headline    churn at a two-year window,         true profit on a customer
top 200 of 20,000                     gain of 10% in active users       against 95% at 90 days, for         who brought ₹50,000 of
customers (1%)                                                          the same customers                  revenue
WEEK10 · TO PI C1 · RF M SC O RI NG
P AR TA · L ES SON1 · R FM S EG M ENT AT ION
The RFM Scoring Method
Topic 1 of 9 · Serves learning objective 1
IN ONE LINE
Recency, frequency and monetary value, scored 1 to 5 each, turn a raw transaction ledger into a three-digit code
that ranks and segments customers without any complex modelling.
Why T his Matters
In the operations room of Aero Tech Solutions, an analyst watches thousands of enterprise drone rentals with no
systematic filter. High-frequency infrastructure partners get the same treatment as a client who rented one sensor
package eight months ago. To protect revenue the team needs a simple, reliable way to score client behaviour from
real transaction data. Imagine a bookstore with 20,000 registered customers and years of transaction logs holding
dates, counts and spending totals. The marketing team wants to reward its top 200 customers today. How do you find
them instantly without building a machine learning pipeline? The answer is already in the raw sales ledger, in three
behavioural signals.
TH RE ESIGNA LS , A1TO5SCO RE EACH , AND FO URCUSTOME RS
Three signals in the sales ledger                                                      Four customers, four codes
Recency                            Frequency                        Monetary         Customer               R      F    M     Code       Reading
time since the last                   orders in a fixed             total spend: worth
order: current                    period: habit and                of the account
A554 554 premier champion
intent                                trust
- **Part B.** 1      1    1     111        lost: re-engage or drop
quintiles turn days, counts and rupees into a 1 to 5 score: top 20% score 5,
bottom 20% score 1; the code runs from 555 down to 111                       (spent big once)       1      1    5     115        at risk, not a top customer
RFM scores are snapshots, recalculated monthly; they diagnose past                 C                      4      5    3     453        recent, frequent, moderate
behaviour, not future actions or the reason a customer stopped
A: bought yesterday, 12 orders this year, average order ₹1,200 (second tier)
bookstore example: 20,000 customers; reward the top 200 now,
B: last order eight months ago, one order, total spend ₹300
from the ledger alone, with no machine learning
the three digits are independent: a 115 has spent a fortune
once but not returned in a year
Figure 1.1 The scores and codes (A 554, B 111, C 453 and the 115 profile) are the video's; the written transcript gives A's monetary score
as four.
T he T hree Signals
Recency is how much time has passed since a customer's last order. Someone who bought a book yesterday is
engaged and receptive to new announcements; someone who last bought two years ago is drifting away. Recency
measures immediate purchase intent and is the strongest single indicator of short-term responsiveness to marketing.
Frequency is how many transactions a customer completed over a fixed timeframe. Twelve purchases a year show
an established habit and trust, a single purchase a casual buyer; frequency separates one-time bargain hunters from
habitual customers and measures the strength of the long-term relationship. Monetary value is how much the
customer has spent. High spenders justify dedicated service and premium marketing because they drive significant
revenue. Side by side, the three give a three-dimensional behavioural snapshot without writing a line of algorithmic
code.
WEEK10 · TO PI C1 · RF M SC O RI NG
Scoring with Quintiles
To compare unlike metrics, convert each to a standard 1 to 5 scale using quintiles: the top 20% of customers on a
dimension score 5 and the bottom 20% score 1. Days, transaction counts and currency become a simple three-digit
code from 555 down to 111. Customer A last bought yesterday (top quintile, recency 5), made 12 purchases this year
(frequency 5) and has an average order of ₹1,200, in the second tier (monetary 4): the code is 554, a premier
champion. Customer B last bought eight months ago (the lowest quintile, recency 1), has one transaction (frequency
1) and a total spend of just ₹300 (monetary 1): the code is 111, a lost customer needing immediate re-engagement or
removal. The dimensions are independent. A customer scoring 115 spent a fortune once but has not returned in a year:
at risk, not a top customer. Customer C scores 453: recent, highly frequent, moderate spending. Three digits capture
nuanced behaviour faster than a black-box model.
WHE RE THE RE VENUESITS , ANDANACTION FO REACHSEGMENT
Sorting 20,000 customers by RFM score                                               Each segment gets its own action
customers: the top 200 are 1%
Champions
exclusive VIP access and early invites; no discount needed
annual revenue: they generate 40%
Loyal buyers
champions: scores 555 down to 455                          targeted upsell campaigns
simple sorting turns raw ledger entries into business leverage
RFMC: add a fourth dimension (such as category or churn risk)
At risk
to tell true advocates from shoppers who buy only on sale;
urgent, well-timed win-back offer: the highest-return
the approach stays transparent and rule-based
opportunity
segments are behavioural states, not demographics:                 Lost
a champion who stops buying drifts to at risk, and back again if won over   filtered out, or low-cost automated checks, to avoid
wasted spend
recalculate monthly to catch changes before customers churn
every numeric code maps to an automated strategy
Figure 1.2 The 200, the 1% and the 40% are the video's (200 ÷ 20,000 = 1%); the four segment actions are the video's.
From Scores to Segments and Actions
Applying the scoring to all 20,000 customers instantly organises an unstructured database. Sorting by RFM score
shows a striking pattern: the top 200 champions, scoring 555 down to 455, generate 40% of annual revenue while
being just 1% of customers. Scores map directly to segment tiers. Champions receive exclusive VIP access; loyal
buyers receive targeted upsell campaigns; at-risk customers receive urgent win-back discounts; lost customers are
filtered out to avoid wasted ad spend. Every segment gets an automated strategy, so numeric codes translate into
return on investment. Advanced teams extend the framework to RFMC with a fourth dimension, such as category or
churn risk, which helps tell true brand advocates from shoppers who buy often only during sales; the added tag keeps
the rule-based approach transparent while sharpening targeting. Two cautions apply. RFM scores are dynamic
snapshots, not permanent labels, and they shift from month to month. And RFM diagnoses past behaviour: it does not
predict future actions or explain why a customer stopped buying. Use it as the primary diagnostic tool, recalculated
monthly to catch changes before customers churn.
WEEK10 · TO PI C1 · RF M SC O RI NG
Checking the Figures by Hand
Check                                          Working                                               Result
Possible RFM codes                             5×5×5                                                 125
Customers per quintile                         20,000 ÷ 5                                            4,000
Share of customers in the top 200              200 ÷ 20,000                                          1%
Revenue per champion against the               40% ÷ 1%                                              40 times
average
Revenue share of the other customers           100% − 40%                                            60%, from 99%
These checks are computed here from the video's figures.
◈ KEYI DE A
Transaction logs reveal tiered purchasing patterns. Each customer gets a 1 to 5 score per metric, the combined
profile ranks them and top scores earn rewards while at-risk segments get automated win-back campaigns.
⚠ CO MMO NPITF ALL
Treating an RFM code as a permanent label, or as a forecast. It is a monthly snapshot of past behaviour and cannot
say why a customer stopped buying.
◎ E XAM POI NT ER
Compute each metric from the ledger, convert to quintile scores (top 20% = 5), write the three-digit code, map it to a
segment and name the action for that segment.
◍ INP RAC TICE
The bookstore's top 200 customers, found by sorting a ledger, were 1% of the base and produced 40% of annual
revenue.
QUICKREC AP · TOPIC1
Recency (intent), frequency (habit), monetary (worth); quintile scores 1 to 5; codes 555 to 111.
A = 554 champion; B = 111 lost; 115 = spent big once, at risk; C = 453.
Top 200 of 20,000 customers (1%) generate 40% of revenue.
RFMC adds a fourth dimension; scores are monthly snapshots of the past.
WEEK10 · TO PI C2 · RF MFOR TA RG E TI NG
  - **2.** Using RFM for Targeting
PA RT A · TO PI C2OF9 · SE RV ES LE A RNI NG O BJ EC TI VE1
IN ONE LINE
Routing different offers to champions, at-risk and lost customers lifts campaign profit without sacrificing margin,
and an expected value calculation confirms it before launch.
Why T his Matters
A blanket 20% renewal discount goes to every corporate account. Loyal fleet managers resent the non-exclusive perk
and inactive accounts ignore the blast. The team needs a targeted strategy that rewards top accounts, re-engages
fading ones and stops wasting money on unrecoverable clients. Picture the retail version: a uniform 15% discount
email to a list of 50,000 customers before a major sale. The result is often mediocre: a 2% conversion rate and
$98,000 of profit. Treating everyone identically ignores each customer's behavioural state, wasting margin on buyers
who would spend anyway and missing those who need attention. Beneath the list lie three groups: highly active
loyalists, others slipping away after months of inactivity and some who have disengaged altogether.
A BLA N KE TEMAILAGAINST RFM RO UTING
One blanket 15% email against RFM routing (50,000 customers)                                          Expected value before you commit
Segment                Size          Action                       Result                                           Expected profit, the 12,000 at risk
segment size × win-back rate × order value − campaign cost
Champions              8,000         early access, no discount    8% convert: $64,000                         12,000 × 6% × $120 = $86,400; less $500 = $85,900
a clear green light
At risk                12,000        20% win-back offer           6% × $120: about $86,400
Lost                   30,000        excluded                     saves $500 of email cost   Recency
a forward-looking signal of current purchase intent
Unsegmented            50,000        15% to everyone              2%: $100,000 revenue
Frequency and spend
net profit $98,000 (unsegmented)
reflect past habits: historical worth
$148,900 (RFM)
At risk
a 52% rise: tailoring the message to customer readiness
frequency and spend high, recency has dropped: arrest the decline
$64,000 + $86,400 − $1,500 of cost = $148,900
even on conservative conversion assumptions, targeted
(the video's unsegmented cost is $2,000; skipping the lost group saves $500)
re-engagement delivers a superior return
Figure 2.1 The sizes, rates and $148,900 are the video's and recompute; the $1,500 cost is the $2,000 less the $500 saved, and 8,000 ×
8% × $100 = $64,000.
Segments, Actions and T heir Logic
RFM splits the 50,000 into three dynamic groups: 8,000 champions, 12,000 at-risk customers and 30,000 lost
customers, each needing a different approach. Champions get an exclusive early-access invitation with no margin-
draining discount: they were always going to buy. At-risk customers get a targeted 20% win-back offer to halt their
defection. The lost group is excluded entirely, which removes unnecessary delivery costs. Each position in the RFM
space sets a tactical response. Champions occupy the top tier with recent, frequent, high-value purchases. At-risk
customers cluster where frequency and spend are still high but recency has dropped sharply; they are the highest-
return opportunity, because a well-timed, high-value intervention can arrest the decline before churn becomes
permanent. Lost customers sit in the low-recency, low-frequency, low-monetary corner and get low-cost automated
checks or none. Crucially, RFM segments are dynamic behavioural states, not fixed demographics: a champion who
stops buying drifts into the at-risk zone as recency falls, and if re-engaged returns to champion status. Recalculating
regularly keeps campaigns in step with shifting behaviour.
WEEK10 · TO PI C2 · RF MFOR TA RG E TI NG
Worked Example: T he Prof it Waterf all
Unsegmented: all 50,000 customers converted at 2%, giving $100,000 of revenue against a $2,000 campaign cost:
profit $98,000. With RFM: champions converted at 8% with no discount and generated $64,000; the at-risk group
converted at 6% and generated over $86,000 (12,000 × 6% × $120 is $86,400); skipping the 30,000 lost customers
saved $500 of email delivery cost. Net profit rose to $148,900, up from $98,000: a rise of 52%. Differentiated
messages captured the upside without giving margin away to loyal buyers. A sophisticated team goes one step further
and calculates expected value before committing capital: segment size × estimated win-back rate × average order
value, less expected campaign cost. For the 12,000 at-risk customers, at a 6% conversion rate and a $120 order value,
that is $86,400 less costs of $500, or $85,900 of net expected profit: a clear green light. Expected value turns a
qualitative marketing decision into a financial model, and even on conservative conversion assumptions targeted re-
engagement delivers a superior return.
◈ KEYI DE A
Blanket promotions waste margin on disengaged buyers. Recency shows current intent, frequency and spend show
past habit and expected value confirms profitability before deployment.
⚠ CO MMO NPITF ALL
Discounting champions. They would have bought anyway, so the discount only gives margin away.
◎ E XAM POI NT ER
Size each segment, set its action, compute segment revenue, subtract the cost and compare total profit with the
blanket case; then check expected value before launch.
◍ INP RAC TICE
The electronics retailer's single 15% discount gave mediocre results; segmenting by RFM the next quarter raised net
profit from $98,000 to $148,900.
QUICKREC AP · TOPIC2
8,000 champions (early access), 12,000 at risk (20% win-back), 30,000 lost (excluded).
Profit $98,000 to $148,900: a 52% rise.
Expected value for the at-risk group: 12,000 × 6% × $120 − $500 = $85,900.
Segments are states, not demographics: customers move in and out.
WEEK10 · TO PI C3 · LO YA LTY RATE
P AR TB · L ES SON2 · LOY AL TYM ET RICS
Calculating the Loyalty Rate
Topic 3 of 9 · Serves learning objective 2
IN ONE LINE
Subtract new customers before you divide: the loyalty rate isolates how many original customers are still active,
while net growth and rolling averages can hide a steep decline.
Why T his Matters
A quarterly board presentation shows active drone subscriptions rising from 1,000 to 1,100. Behind the growth, 300
new sign-ups masked 200 enterprise clients quietly cancelling. Relying on top-line totals creates a dangerous illusion
of health. Take a SaaS start-up: 1,000 active users in January and 1,100 in February. A net gain of 100 looks like
healthy 10% growth, but does it prove that the existing base is satisfied and staying? Decompose February's 1,100.
Audit logs show marketing acquired 300 brand-new users, who entered the platform for the first time. Subtract them
from 1,100 and only 800 of the original January users remained active. Divide by the starting base of 1,000 and the
loyalty rate is 80%: 200 original users churned. Net customer growth masks churn, whereas the loyalty rate isolates
product durability. A company can appear to grow while burning through its original base; measuring the true rate
removes acquisition noise.
THE RAT E , TWOW AY STOMEASU RE IT , ANDAMAS KE DDEC LI NE
Active users: 1,000 in January, 1,100 in February                                                  The meal kit service: a stable average that lies
rolling 90-day: 55%
800 original users still active                                 300 new
flat for three quarters
200 original users gone
legacy cohort, a year old: 85%
loyalty rate = (active at end − new customers) ÷ starting active × 100%                                                                                                     props up the average
(1,100 − 300) ÷ 1,000 = 80%
newest cohort, last three months: 45%
the headline gain of 100 users (10% growth) hid a 20% loss:
the hidden crisis
net growth masks churn, while the rate isolates product durability
Two ways to measure it
Watch the gap
Cohort-based                                         Rolling                                           a flat rolling average beside falling recent cohorts is an early
a fixed group from one sign-up                  share active in an initial window                            warning: legacy stability is masking modern product friction,
window, followed month by month                     still active in a later window:
and as old cohorts shrink the overall rate will fall
with no new users added: a                      a quick operational snapshot
decay matrix; a diagnostic engine                      and a real-time monitor
the same survival logic dates from actuaries modelling policyholders
Figure 3.1 The 1,000, 1,100, 300 and 800 and the 55%, 85% and 45% are the video's; the rate recomputes ((1,100 − 300) ÷ 1,000 = 80%).
T he Formula, Cohort-Based and Rolling
The basic loyalty rate = (active customers at the end of the period − new customers acquired) ÷ starting active
customers × 100%. The numerator isolates survival by stripping out acquisition bias; the denominator fixes the
baseline cohort. This is the benchmark for customer health. Over longer horizons use the cohort-based measure: a
cohort is a fixed group who signed up in the same time frame (such as January), followed across sequential months
with no new users added. That builds a decay matrix which separates long-term stickiness from changing acquisition
volumes. The alternative is the rolling measure: the percentage of users active in an initial window who are still active
in a later target window. It gives an immediate operational snapshot of platform health without months of history or
individual user lineage mapping. Which to use depends on the question. The cohort-based measure is a precise
diagnostic engine, answering whether product updates improve long-term engagement for new user groups; the rolling
measure is a real-time monitor of overall activity. Mastering both balances high-level monitoring with deep causal
diagnosis.
WEEK10 · TO PI C3 · LO YA LTY RATE
Worked Example: T he Meal Kit Service
A meal kit service's dashboard showed a stable rolling 90-day rate of 55% for three consecutive quarters, and
leadership assumed the product was stable. A granular cohort analysis showed a hidden crisis: customers who joined
in the past three months had collapsed to 45%. Why did the rolling figure miss it? A rolling measure is a weighted
average across all active cohorts. A very large, highly loyal legacy cohort from a year ago was still at 85%, and its
volume pulled the average up and masked the steep drop among younger, more vulnerable customers. The gap
between the rolling figure and recent cohorts is a vital early warning signal: when the rolling figure is flat while recent
cohorts degrade, legacy stability is masking modern product friction. As legacy cohorts shrink with time, the overall
rate will eventually fall unless the team fixes the recent cohorts. The framework is old: over a century ago, actuaries
modelled policyholder survival curves in starting cohorts, and cohort survival remains the gold standard for judging
durable health, for life insurance or subscription software alike.
◈ KEYI DE A
Top-line expansion can mask churn. Remove new acquisitions, divide by the starting customers and watch for a flat
rolling average beside declining recent cohorts.
⚠ CO MMO NPITF ALL
Dividing the ending count by the starting count without removing new sign-ups. That reads acquisition as product
durability.
◎ E XAM POI NT ER
Subtract new customers from the end count, divide by the start, state the churned remainder, then pick cohort-based
for diagnosis or rolling for monitoring.
◍ INP RAC TICE
Active drone subscriptions grew from 1,000 to 1,100 while 200 original clients cancelled: only 800 of the original
1,000 remained.
QUICKREC AP · TOPIC3
Rate = (end − new) ÷ start × 100%: (1,100 − 300) ÷ 1,000 = 80%.
Cohort-based (fixed group, decay matrix) for diagnosis; rolling (window to window) for monitoring.
Rolling 55% hid a recent-cohort decline to 45% behind a legacy cohort at 85%.
WEEK10 · TO PI C4 · BE NC HM A RKI NG
  - **4.** Benchmarking Loyalty
PA RT B · TO PI C4OF9 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
A single percentage means nothing alone: check the internal trend first, and compare with an external
benchmark only after aligning start point, window, definition and cohort.
Why T his Matters
An industry report says top subscription platforms keep 85% of users monthly, against Aero Tech's 72%. But the
report's methodology section shows it measured 14-day consumer app trials, not 12-month industrial equipment
leases. Raw industry targets lead teams to panic-driven decisions. Imagine presenting a 78% monthly rate to an
executive board in isolation: the single percentage is silent, and you cannot tell whether it signals excellence or crisis.
Metrics need structured comparison points, starting with your own history. Teams often rush to external reports: a
published study claims the gold standard is 90%, and seeing 78% next to 90% triggers panic and demands for drastic
feature overhauls. But comparing raw numbers without checking method is a dangerous trap.
A LI GNINGACOM PA RI SONANDTHEINTE RN ALT RE ND
Is 78% against 90% a fair comparison? Align the four choices first
Internal trend first
Choice              Our 78%                                Industry 90%                            Match?
6 months ago                                     38%
Start point         paid conversion                        trial sign-up                           no
Window              30 days                                14 days                                 no         3 months ago                                       41%
Definition          paid subscription                      free trial conversion                   no
today                                                  45%
Cohort              all viewable paid users                restricted                              no
matching only one of four invalidates a direct comparison
steady upward momentum is the most
reliable sign of product-market fit,
restating on the same 30-day window (R(t) = R₀ × e^(−kt)):
whatever an unverified benchmark says
the video's 90% at day 14 becomes about 75% at day 30
a 12-point deficit becomes a 3-point advantage (78 − 75)                                       a single percentage is silent: it needs
a comparison point to mean anything
check: with R₀ = 100%, 0.9^(30 ÷ 14) = 79.8%, which would put 78% about 2 points
behind: flagged in the QA note
the opening scene quotes 85% against 72%; the lesson uses 90% against 78%
Figure 4.1 The table, the 90% to 75% and the 38%, 41% and 45% are the video's; the 79.8% check is computed here (see the QA note).
Internal T rend First, T hen the Four Choices
Start with the internal trend. Six months ago the rate was 38%, three months ago 41% and today 45%. A consistent
upward trajectory is the most reliable signal of product-market fit, and internal momentum proves operating health
whatever an unverified external number suggests. Then examine the benchmark's method. The 90% industry standard
measured a 14-day free-trial conversion window, while the company's 78% tracks 30-day paid subscription loyalty: two
different time horizons. The benchmark was not better; it was measured over a shorter period in which churn had less
time to act. Every loyalty metric encodes four methodological choices: the start point (when the clock starts), the
measurement window (over what duration), the definition of staying (paid renewal or simple platform activity) and the
cohort composition (which user segments are included). All four must be aligned before any comparison. Here they
are not: the company's metric starts at paid conversion and theirs at trial sign-up; 30 days against 14; all viewable paid
users against a restricted cohort. Matching only one of four invalidates a direct comparison.
WEEK10 · TO PI C4 · BE NC HM A RKI NG
Worked Example: Restating the Benchmark
To compare fairly, model the decay. The rate falls exponentially over time: R(t) = R₀ × e^(−kt), where k is the decay
constant. In the video's account, a 90% rate at day 14 decays to about 75% by day 30 under standard decay curves.
Restated on an identical 30-day window, the benchmark drops from 90% to 75%, so the company's 78% sits three
points above it. What looked like a 12-point deficit (90 − 78) is a 3-point advantage (78 − 75): proof of why methods
must be aligned. (A caution for the reader: taking R₀ as 100%, an exponential through 90% at day 14 gives about 79.8%
at day 30, not 75%; the principle stands, but the exact restated figure depends on the curve used.)
SU RV IVALCU RV ES , CHANNELMIXANDTHE FO U R- STEPMETHOD
Survival curves, day 0 to day 90 (schematic)                                                  Cohort mix drives the curve
organic search                                                              38%
paid ad traffic                                               28%
red: benchmark, a steep fall during the free trial, then artificially flat              blended average                                                         35%
green: our curve, steady paid subscriber loyalty
time (days)
the blended 35% hides a 10-point gap between channels
(35% implies roughly 70% organic and 30% paid: derived)
overlay curves on aligned axes: a visible mismatch signals a method mismatch,
and curves show early drop-offs and long-term plateaus that one number hides
Why composition matters
four steps: verify the internal trend; audit the external method
external benchmarks reflect their own channel mixes,
on all four choices; rescale the window or split by segment;                                so split by acquisition channel before comparing
communicate with full transparency
Figure 4.2 The 38%, 28% and 35% are the video's; the curve shapes are schematic and the 70-30 mix is derived from the blended 35%.
Survival Curves, Channel Mix and the Method
For rigour, build cohort survival curves: time on the horizontal axis and the share still active on the vertical axis, from
day zero to day 90. Instead of a single number, curves show the functional form of loyalty, exposing early onboarding
drop-offs and long-term plateaus. Overlaid on aligned axes, a visible mismatch signals a method mismatch: the
benchmark curve falls steeply during the free trial and then flattens artificially, while the company's curve reflects
steady paid-subscriber loyalty. Cohort composition also bends the curve. Splitting the cohort by acquisition channel
shows organic search users at 38% and paid ad traffic at 28%, and the blended 35% hides that variance; external
benchmarks reflect their own channel mixes, so segment-level breakdown is essential. Benchmark in four steps.
First, verify internal trends to establish momentum. Second, audit the external method on all four dimensions. Third,
rescale misaligned windows or split by segment. Fourth, communicate results with full transparency. Rigorous
benchmarking turns misleading metrics into clear direction and protects teams from false alarms.
WEEK10 · TO PI C4 · BE NC HM A RKI NG
Checking the Figures by Hand
Check                                                Working                                                            Result
The apparent gap                                     90 − 78                                                            12 points
The restated gap (video)                             78 − 75                                                            3 points ahead
Decay constant from 90% at day 14                    −ln 0.9 ÷ 14                                                       0.0075 a day
Rate at day 30 from that constant                    0.9^(30 ÷ 14)                                                      79.8%
Internal gain in six months                          45 − 38                                                            7 points
Gap between channels                                 38 − 28                                                            10 points
Organic share implied by 35% blended                 (35 − 28) ÷ (38 − 28)                                              70%
These checks are computed here from the video's figures; the day-30 rate differs from the video's 75% (see the QA note).
◈ KEYI DE A
A single loyalty percentage has no operating meaning alone. Establish the internal baseline, then compare only
metrics with the same start point, window, definition and cohort, restating where horizons differ.
⚠ CO MMO NPITF ALL
Reacting to an external number before reading its methodology. A shorter window flatters a rate, and blended
averages hide segment gaps.
◎ E XAM POI NT ER
List the four choices for both metrics, mark each match or mismatch, rescale the window with the decay model and
state the result with the method used.
◍ INP RAC TICE
A report's 85% for 14-day consumer app trials set against Aero Tech's 72% on 12-month equipment leases was not a
like-for-like comparison.
QUICKREC AP · TOPIC4
Internal trend first: 38%, 41%, 45% is momentum.
Four choices: start point, window, definition, cohort; one match out of four is not enough.
R(t) = R₀ × e^(−kt) restates a 14-day rate on 30 days; 12-point gap becomes a 3-point lead in the video.
Survival curves and channel splits (38% and 28%, blended 35%) expose what a single figure hides.
WEEK10 · TO PI C5 · DEFI NI NG C HU RN
P AR TC · L ES SON3 · C HU RN ANAL YSIS
Defining and Measuring Churn
Topic 5 of 9 · Serves learning objective 3
IN ONE LINE
Churn is defined by a category-specific inactivity threshold, so set that threshold from the real gaps between
purchases before you calculate any rate.
Why T his Matters
Red alerts flood a dashboard when a default 30-day inactivity rule flags seasonal bridge inspection accounts as lost.
These engineering firms rent heavy lidar and thermography drones only every six months because of seasonal
weather, so the default cut-off caused a massive false alarm. Realistic inactivity boundaries must reflect actual client
behaviour, not arbitrary deadlines. Or imagine a business where 95% of customers disappear within 90 days. A high-
end mattress retailer's internal audit flagged exactly that, and executives panicked. Was the business failing, or was
the metric flawed? Customers do not buy a new mattress every three months: the natural purchase cycle is 7 to 10
years. A 90-day inactivity threshold treats normal, healthy gaps as abandonment and pushes active customers into the
churned category. When the retailer recalibrated the threshold from 90 days to two years, the same dataset gave a
churn rate of just 2.5%: the business was thriving, and only the measurement window had been broken.
TH RE SHO LD S BY C AT EGO RY , THE RAT EANDANEM PI RI CALCUT - O FF
The same customers, two definitions                                                          Derive the threshold from the data
mattress retailer, 90-day rule                                                                                                                95th percentile
churn 95%
recalibrated to two years
churn 2.5%
natural purchase cycle: 7 to 10 years, so a 90-day rule calls
healthy intervals abandonment: the metric was broken, not the business
histogram of gaps between consecutive purchases (schematic)
inactivity threshold by category
fitness club: a 60-day rule flagged gym-goers who returned on day 70;
grocery delivery         fashion e-tailer        mattress retailer          auto dealership                 at 90 days false churn signals fell from 12% to a true 4%
30 days                  90 days                  2 years                   3 years
1 define the observation period               4 validate it on inter-purchase gaps
churn rate = customers who churned in the period ÷ active at the start × 100%            2 identify category purchase cycles           5 calculate the churn rate
grocery app: 500 ÷ 10,000 = 5%; loyalty rate + churn rate = 100%                 3 select an initial inactivity threshold      6 recalibrate as behaviour shifts
(an 85% loyalty rate means a churn rate fixed at 15%)
myths: churn is universal; definitions are permanent; high churn is failure
bridge inspectors rent every six months: a 30-day rule flags them all as lost
Figure 5.1 The 95% to 2.5%, the category thresholds, 500 ÷ 10,000 and 12% to 4% are the video's; the histogram is schematic.
T he Rate, and Why the Window Is Category-Specif ic
Churn is the opposite of staying: customers who cease activity. But activity cannot be measured in a vacuum, so a
churned customer needs an explicit, category-specific inactivity threshold before any metric can be calculated. The
churn rate = customers who churned during the period ÷ total active customers at the start of the period × 100%. A
grocery delivery app begins the quarter with 10,000 active customers. Because grocery shopping is weekly, four
weeks of silence means true churn. If 500 customers make no purchase in the final 30 days, churn is 500 ÷ 10,000 =
5%. Different business models need very different windows: 30 days for weekly grocery delivery, 90 days for a fashion
e-tailer, two years for a mattress retailer and three years for an auto dealership. Borrowing a competitor's threshold
without matching purchase frequency leads to catastrophic misdiagnosis. Churn and loyalty are mirror images over
any cohort and period: loyalty rate + churn rate = 100%. If a calibrated threshold gives an 85% loyalty rate, churn is
mechanically 15%.
WEEK10 · TO PI C5 · DEFI NI NG C HU RN
Setting the T hreshold Empirically
Instead of guessing or copying industry convention, data teams derive the boundary from data: plot a histogram of the
observed gaps between consecutive purchases and set the churn threshold at the 95th percentile, so only truly
abnormal inactivity counts as churn. A fitness club used an arbitrary 60-day rule that repeatedly flagged occasional
gym-goers as churned, only for them to return on day 70. Recalibrating empirically to 90 days smoothed out natural
seasonal variation and cut false churn signals from 12% to a true baseline of 4%. Three misconceptions plague churn
analytics. First, that churn is a universal metric: it is category-dependent. Second, that definitions are permanent:
thresholds must shift as habits evolve. Third, that high churn always signals failure: often it only reveals a broken
definition. Follow a six-step framework: define the observation period; identify category purchase cycles; select an
initial inactivity threshold; validate it empirically on inter-purchase distributions; calculate the churn rate; and keep
recalibrating as behaviour shifts. Getting the definition right is the foundation of sustainable growth.
◈ KEYI DE A
Measuring customer loss needs a category-specific window. A mismatched threshold treats normal pauses as
permanent abandonment, and a percentile of real purchase gaps removes false churn signals.
⚠ CO MMO NPITF ALL
Reading a high churn figure as business failure, or copying another category's threshold. Check the definition before
reacting to the number.
◎ E XAM POI NT ER
State the observation period and the category cycle, set the threshold from the 95th percentile of purchase gaps,
divide churned by starting customers and check that loyalty plus churn is 100%.
◍ INP RAC TICE
The mattress retailer's churn went from 95% to 2.5% on the same customers once the window matched a 7 to 10
year purchase cycle.
QUICKREC AP · TOPIC5
Churn rate = lost in the period ÷ active at the start × 100%; loyalty rate + churn rate = 100%.
Windows: grocery 30 days, fashion 90 days, mattresses two years, auto three years.
Threshold at the 95th percentile of purchase gaps; fitness club 60 to 90 days cut false churn from 12% to 4%.
WEEK10 · TO PI C6 · EA RLY WA RNI NG SI G NA LS
  - **6.** Early Warning Signals and Churn Prediction
PA RT C · TO PI C6OF9 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
Customers withdraw quietly weeks before they formally churn, and several behavioural signals converging in a
narrow window open a window to intervene while a recovery is still possible.
Why T his Matters
An account manager scans engagement heatmaps across dozens of client profiles over six weeks. A mining
account's weekly flight bookings have plummeted from eight to a single login. Critical support inquiries sit unresolved
in the portal, ignored for weeks before formal cancellation. She recognises the pattern: silent behavioural withdrawal
preceded an account loss months ago, and unresolved technical friction caused the disengagement now spiralling
towards churn. Departure rarely happens overnight. Disengagement begins silently, weeks before formal churn. A
healthy customer's activity is high and predictable; when subtle friction arises, the behavioural footprint shrinks.
Traditional operations detect churn only after a customer crosses a rigid inactivity threshold, such as 60 days without
a purchase. By week nine, when the system flags the customer, they have already moved to a competitor, and
reaching out in week ten is useless.
THEEA RLY WA RN INGWINDOWAND FO URINDIC AT ORC AT EGO RI ES
Late detection against an early warning window
intervention window: weeks 4 to 7
wk 1               wk 2                   wk 3                  wk 4               wk 5               wk 6                wk 7                wk 8               wk 9                 wk 10
orders shrink + open ticket                                                                     week 9: the rule flags churn
visits drop                       reach out: friction fixed                                                                            week 10: too late
healthy activity is high and predictable; withdrawal starts quietly, weeks before a rigid rule (such as 60 days) fires
Engagement decline                                         Transactional decline                                 Support escalation                                      Inactivity duration
visits fall, for example 4 a                                 average order falls, for                          unresolved tickets; negative                            speed and extent of absence
week to 1                                         example $400 to $200                                       sentiment
one signal is noise; several converging in a narrow window are a high-confidence churn signal
rule-based flag (two or more warning signs): transparent, but treats every signal equally
weighted risk score: weights by predictive power (recency decay, support sentiment high), updated live from green to red
the e-commerce case: $400 orders at week 3; visits halve and orders fall to $200 at week 4; ticket at week 5; second ticket at week 6
Figure 6.1 The weeks, the four categories and the $400 to $200 and four-to-one examples are the video's.
T he Early Warning Model
An early warning model tracks behavioural signals and catches the decay while it is happening. At week three visit
frequency drops. At week four order values shrink alongside an unresolved support ticket. These converging
indicators open an intervention window between weeks four and seven: reaching out at week five resolves the
friction and restores engagement. Late detection relies on hard thresholds after disengagement is complete and ends
in permanent revenue loss; early detection focuses on behavioural trends and creates a proactive window in which
intervention succeeds. Organisations shift from passive loss reporting to active, data-driven customer care. To detect
risk systematically, group the indicators into four categories. Engagement decline measures interaction frequency,
such as a fall from four visits a week to one. Transactional decline measures spend depth, such as an average order
falling from $400 to $200. Support escalation tracks rising friction: a surge in unresolved tickets or a negative
sentiment shift. Inactivity duration measures the speed and extent of complete absence. Tracking all four gives a
complete picture of customer health.
WEEK10 · TO PI C6 · EA RLY WA RNI NG SI G NA LS
Convergence, and a Worked Example
The power of early warning lies in convergence. A single signal, such as one support ticket, is often just noise. When
several appear together in a narrow time window (visits drop, order values contract and tickets spike in the same
month) churn risk rises sharply and the signal is high-confidence. Mapped onto one high-value customer's profile, that
might show three critical flags and one warning flag across the four categories, giving operations a clear, prioritised
list for outreach. In an e-commerce case, a high-value customer who browses weekly and orders monthly spends
$400 per order in week three. By week four visits have halved and the order falls to $200. In week five a complaint
about delayed delivery goes unanswered. By week six a second ticket, about quality, marks a critical convergence,
and because automated detection is active it triggers an immediate intervention window. A support lead personally
apologises and offers a discount; the customer feels valued and places a new order within 48 hours.
Rule-Based Flags Against Weighted Scores
Simple systems use basic counts, but advanced platforms calculate a continuously updating weighted risk score. A
formula gives each signal a weight based on its predictive power: for instance, recency decay and support sentiment
carry higher weights than a minor dip in visits. The composite score updates in real time as new behaviour arrives,
moving from green to red. Rule-based flagging uses simple binary conditions, such as flagging a customer when two
or more warning signs occur. It is transparent and easy to implement without machine learning, but it treats every
signal equally. Continuous weighted scoring ranks every customer on a continuous scale, so operations can prioritise
limited loyalty resources where return on investment is highest.
◈ KEYI DE A
Departure happens gradually through subtle behavioural changes. Tracking early shifts opens a window for
recovery, and when engagement drops line up with support tickets the risk multiplies quickly.
⚠ CO MMO NPITF ALL
Waiting for the inactivity rule to fire, or acting on one isolated signal. The first is too late; the second is often noise.
◎ E XAM POI NT ER
Name the four indicator categories with an example of each, state the convergence rule, give the intervention window
and contrast rule-based with weighted scoring.
◍ INP RAC TICE
A second ticket in week six triggered outreach that brought a new order within 48 hours; a rigid rule would have
flagged the account only in week nine.
QUICKREC AP · TOPIC6
Weeks 3 to 4: visits and orders fall and a ticket stays open; window weeks 4 to 7; a rule fires only at week 9.
Four categories: engagement, transactional, support escalation, inactivity duration.
One signal is noise; converging signals are high-confidence.
Rule-based (two or more signs) against weighted continuous scores.
WEEK10 · TO PI C7 · PRO PE NSI TY A ND U PLI FT
  - **7.** Propensity Against Uplift Modelling for Loyalty
PA RT C · TO PI C7OF9 · SE RV ES LE A RNI NG O BJ EC TI VE4
IN ONE LINE
A churn propensity model says who is likely to leave, an uplift model says who an offer can change and loyalty
budget belongs with the second question.
Why T his Matters
A manager sends high-value hardware credit offers to accounts flagged as high churn risks, yet cancellations barely
move. A post-campaign review shows most targeted accounts had already chosen a competitor, while moderately
hesitant clients who would have responded to outreach received nothing. The budget was spent on the unfixable while
the persuadable middle was ignored. The same happens at scale. Imagine spending $50,000 to target the 1,000
highest-risk customers with a discount. History ranks them at a scary 65% churn probability, yet after the campaign
churn fell only to 62%. Why? Propensity models measure risk accurately, but risk is not responsiveness. Dissect the
1,000: 600 were lost causes, leaving because of poor product fit or moving away, and no discount could save them:
high risk score, zero response potential. Worse, the model ignored medium-risk customers outside the target list: 300
highly responsive customers would have renewed at once if offered the same discount, but their propensity score
was only moderate, so they received nothing.
RI SKAGAINST RE S PO NSIVENESS
Propensity against uplift: a two-by-two                                                 $50,000 on the 1,000 highest-risk customers
vertical: uplift (responsiveness) · horizontal: churn risk
churn fell only from 65% to 62%:
600 lost causes: no discount could save them
Sleeping giants                                       Persuadables
low risk, high uplift: target                   high risk, high uplift: primary target   and 300 medium-risk customers who would have renewed received nothing
A SaaS platform: 5,000 accounts, 10% monthly churn
Propensity only           Uplift guided
Not discussed                                         Lost causes
Targeted                             500 high-risk             200 responsive
low risk, low uplift                         high risk, low uplift: do not target
Of which lost causes                 350 wasted                0
Accounts saved                       24
propensity: P(churn | features), observational and predictive
uplift: the change in churn probability, treated against control                              150 high-risk responsive + 50 medium-risk sleeping giants
= 200; the 24 and 59 are the video's, not derivable
uplift needs a randomised test: offer to a treatment group,
withhold from a control group; history alone adds confounding bias                                 rule: propensity to evaluate risk, uplift to allocate budget
risk shows how sick a customer is, not whether the medicine works
Figure 7.1 The 1,000, the 65% and 62%, the 600 and 300 and the SaaS counts are the video's; the 24 and 59 saved accounts cannot be derived from the figures
given.
Propensity and Uplif t Def ined
High churn risk measures how sick a customer is, but it cannot say whether your intervention will work as medicine.
We must move from predicting static outcomes to estimating individual treatment response. Propensity modelling
estimates the conditional probability that a customer churns, given their features: it is observational and predictive.
Uplift modelling estimates the conditional average treatment effect: the change in churn probability between receiving
the intervention and receiving a control. Uplift asks what changes specifically because of our action. Think of a
clinical trial. A patient with a severe terminal illness has a high propensity for a bad outcome, but a new drug may offer
zero therapeutic uplift, while a moderately ill patient may recover dramatically on the same drug. Loyalty campaigns
work the same way: treat the patients who respond, not just the sickest. Plotting propensity against uplift gives a two-
by-two. Persuadables (high risk, high uplift) are the primary target. Lost causes (high risk, low uplift) are not to be
targeted. Sleeping giants (low risk, high uplift) are responsive candidates that a risk-only view overlooks.
WEEK10 · TO PI C7 · PRO PE NSI TY A ND U PLI FT
Data Needs, and a Worked Example
Propensity models are easy to build on historical observational data. Uplift models need randomised experimental
data: run a test that offers the incentive to a treatment group and withholds it from a control group, and the difference
across randomised cohorts isolates the true causal impact from baseline behaviour. Building uplift models on history
alone, without randomised controls, brings severe confounding bias and wrongly credits marketing for natural loyalty.
Take a SaaS platform with 5,000 accounts and 10% monthly churn. A standard propensity model flags 500 high-risk
accounts. Experimental trial data for an uplift model show that only 150 of the high-risk accounts respond, plus 50
medium-risk accounts in the sleeping giant quadrant. Moving the budget away from the 350 lost causes (500 − 150)
towards the 200 responsive accounts across risk tiers doubles efficiency: instead of saving 24 accounts by
untargeted effort, the uplift-guided campaign saves 59 with fewer discounts. The rule: use propensity to evaluate risk,
but use uplift to allocate budget when experimental data exist; target the high-uplift quadrants. Combining risk
identification with causal responsiveness avoids wasted spend. Common intuition says help the highest-risk
customers first, but risk and responsiveness often diverge, because high risk often stems from unfixable causes
such as product incompatibility.
◈ KEYI DE A
Targeting on churn probability alone wastes budget. Measuring how individuals respond to a treatment, using
randomised control groups, avoids lost causes and finds the segments that can be saved.
⚠ CO MMO NPITF ALL
Equating risk with responsiveness, or training an uplift model on history without a randomised control group. Both
credit or aim at the wrong customers.
◎ E XAM POI NT ER
Define both models, place customers in the two-by-two, say why uplift needs a treatment and control test and show
the budget moving from lost causes to responsive accounts.
◍ INP RAC TICE
A $50,000 discount on the 1,000 riskiest customers cut churn from 65% to only 62%, because 600 of them were lost
causes.
QUICKREC AP · TOPIC7
Propensity: P(churn given features). Uplift: churn with the offer against without it.
Persuadables: target. Lost causes: do not. Sleeping giants: low risk, responsive.
Uplift needs a randomised treatment and control test.
SaaS: 500 flagged; 350 lost causes; 200 responsive; 24 saved becomes 59.
WEEK10 · TO PI C8 · CO ST TO SE RVE
P AR TD · L ES SON4 · CUSTOM ER PRO FI T AB ILITY ANAL YSIS
Cost-to-Serve Basics
Topic 8 of 9 · Serves learning objective 5
IN ONE LINE
Revenue shows what a customer pays, not what they cost: subtract product costs and the four cost-to-serve
drivers to find true profitability, which can rank customers very differently from revenue.
Why T his Matters
A manager celebrates a top infrastructure client producing $200,000 a year in drone rentals, until an analyst finds 34
emergency technician dispatches, high return rates and expedited shipping: overhead has swallowed the gross
margin, and revenue alone has become a misleading metric. An electronics retailer's top account yields ₹200,000 on
paper and tops the sales leaderboard. But topline shows what a customer pays, not what they cost. Over 12 months
this account logged 34 technical support tickets, returned 40% of its purchases and routinely chose expedited same-
day delivery at the retailer's expense. Every phone call, return and priority courier costs real money. If account
managers look only at revenue, they over-invest loyalty budgets in accounts that consume large operating resources
and give minimal return.
THE PRO FI TA BI LI TYW AT E RFA LL ANDTWOACCOUNTS
The customer profitability waterfall                                                      Two accounts, two rankings
gross revenue                                                                                                                    Customer A               Customer B
− product costs            Revenue                                ₹200,000                 ₹80,000
− payment fees
Profit margin                          46.6%                    56.1%
− shipping and logistics
Profit (derived)                       about ₹93,200            about ₹44,900
− support
A earns more rupees through scale; B is nearly ten points more efficient
− returns
High maintenance                                   Ideal core
= net profit                                                                                         high revenue, high cost:                    high revenue, low cost: lock
optimise (self-service,                              in loyalty
cost to serve = shipping and logistics + support labour + payment                    standard delivery, pricing
processing + reverse logistics or returns + segment-specific overheads                              tiers)
the same ₹1,000 item can carry very different costs: a self-serve                       Destroy value                               Efficient volume
customer on standard delivery costs almost nothing extra; a high-touch one                    low revenue, high cost                        low revenue, low cost
with expedited delivery, three tickets and returns destroys the margin
Figure 8.1 The waterfall, the 46.6% and 56.1% and the matrix are the video's; the two profit amounts are derived from those margins.
Def inition, Waterf all and the Four Drivers
Cost to serve is the total operating expense of fulfilling, supporting and maintaining a customer beyond the base cost
of goods sold: shipping and logistics + support labour + payment processing + reverse logistics or returns + any
segment-specific overheads. Operationalise it with the customer profitability waterfall: gross revenue flows in like
water into a bucket and cost drains deplete it. Start with gross revenue, subtract product costs, then payment fees,
shipping and logistics, ticket support and return costs; the remainder is true net profit. The four drivers: shipping and
logistics (speed, surcharges, distance); support (ticket volume, call duration, effort); payment fees (card processing
against cash on delivery); and returns (reverse freight, inspection labour, write-offs). They are not fixed overhead but
vary with behaviour: two customers buying identical ₹1,000 items can have entirely different cost profiles. A self-serve
customer on standard delivery costs almost nothing extra, while a high-touch customer who asks for expedited
delivery, files three tickets and returns items destroys the margin.
WEEK10 · TO PI C8 · CO ST TO SE RVE
Worked Example: Customer A and Customer B
Compare two accounts. Customer A has revenue of ₹200,000 but heavy logistics, support and return costs; Customer
B has revenue of ₹80,000 and minimal friction. The waterfall gives a counterintuitive result: A earns more absolute
profit through scale but has a 46.6% margin, while B has a 56.1% margin, nearly ten points more efficient. Profitability
rank diverges from revenue rank: B is more efficient and far less risky to keep. Across thousands of accounts, map
the portfolio onto a two-by-two of gross revenue against cost to serve. High revenue with low cost is the ideal core;
high revenue with high cost is high maintenance; low revenue with low cost is efficient volume; low revenue with high
cost destroys enterprise value. Cost-to-serve data is not a reason to abandon customers but a blueprint for action. For
high-maintenance accounts like A, optimise cost: self-service portals, standard delivery or adjusted pricing tiers. For
star accounts like B, lock in loyalty aggressively.
◈ KEYI DE A
High gross revenue often hides substantial operating friction. Cost to serve combines logistics, support, payment
and return costs, and the waterfall deducts them to reveal net profit.
⚠ CO MMO NPITF ALL
Ranking customers and deciding where to put effort by revenue. The biggest account can be the least efficient, and
cost to serve is not fixed: it follows the customer's behaviour.
◎ E XAM POI NT ER
List the four drivers, run the waterfall from gross revenue to net profit, compare margins as well as rupees and place
each account in the revenue and cost two-by-two.
◍ INP RAC TICE
A top account with 34 tickets, 40% returns and free same-day delivery looked like a titan on revenue and thin on
profit.
QUICKREC AP · TOPIC8
Cost to serve = shipping and logistics + support + payment fees + returns + overheads.
Waterfall: revenue − product costs − the four drivers = net profit.
A: ₹200,000 at a 46.6% margin; B: ₹80,000 at a 56.1% margin.
Optimise high-maintenance accounts; lock in the star accounts.
WEEK10 · TO PI C9 · CO ST A ND MA RG IN
  - **9.** Balancing Cost and Margin
PA RT D · TO PI C9OF9 · SE RV ES LE A RNI NG O BJ EC TI VE5
IN ONE LINE
True profit is revenue less cost to serve less acquisition cost, and it shows which channels and customers to
invest in and which loyalty spend does not pay.
Why T his Matters
In a quarterly strategy review, a manager presents an aggressive acquisition channel: 847 new fleet units driven by
heavily discounted onboarding promotions. But when an analyst subtracts the steep acquisition costs, specialist
technician onboarding and enterprise support contracts from account revenue, the bottom line flips to a negative
result and stops the review. Relying on top-line acquisition volume blinds growth teams to the fact that channels
destroy value at very different rates; even within profitable cohorts, some channels and some customer tiers sit in
negative margin. Imagine a customer with ₹50,000 of headline revenue. Sales celebrate, but topline tells only half the
story, and judging value by revenue alone risks running a business on a financial illusion.
T RU E PRO FI T BY CHANNE L, ANDIS LO YA LT YS PE NDWO RT HIT ?
True profit = revenue − cost to serve − acquisition cost                                    Is loyalty spend worth it?
Same ₹50,000 of revenue                  Paid ads                    Organic referral              Margin ₹70,000 a year (₹100,000 − ₹30,000)
a ₹15,000 dedicated manager keeps the customer for three
Cost to serve                            ₹40,000                     ₹25,000
years: ₹210,000 of margin; the video calls the return 8.3 times
(₹210,000 ÷ ₹15,000 is 14: see the QA note)
Operating margin                         ₹10,000                     ₹25,000
Acquisition cost                         ₹15,000                     ₹5,000
Margin ₹5,000 a year (₹100,000 − ₹95,000)
the same ₹15,000 buys ₹15,000 of margin over three years:
True profit                              −₹5,000                     +₹20,000
zero net value; keeping everyone destroys capital
the operating margin of the paid-ads customer is eaten by the
ad spend: serving them erodes ₹5,000 of value
service tiers by a customer profitability score
channel case: paid search gives 40% of sign-ups at cost to serve
₹40,000 plus acquisition ₹15,000: −₹10,000 a customer                       Tier one                                         Tier three
(implies revenue of ₹45,000); moving ₹5 million to referral lifted profit     dedicated managers, phone                          self-service, chatbots
aggregate company averages can hide deeply unprofitable cohorts
aligning service cost to profit cut cost to serve by 60%
acquisition cost is an upfront investment to amortise over the relationship
Figure 9.1 The profit table, the paid search case and the manager example are the video's; the video's 8.3 times does not recompute (see
the QA note).
T he Complete Prof itability Framework
Start with total customer revenue: the top-line income from purchases or subscriptions over time, necessary for cash
flow but only the gross ceiling before any operating or acquisition cost. Subtract the direct cost to serve (fulfilment,
support, returns processing and segment-specific friction) to reach the operating contribution margin. Then deduct the
customer acquisition cost: the marketing and sales spend needed to convert a prospect, an upfront investment to be
amortised across the relationship. Omitting it paints an overly optimistic picture. The universal equation: true profit =
revenue − cost to serve − acquisition cost. For the ₹50,000 customer, fulfilling subscription boxes, processing returns
and support cost ₹40,000 to serve, leaving an operating margin of ₹10,000. But ₹15,000 was spent on digital ads to
acquire them, so true profit is −₹5,000: despite ₹50,000 of revenue, serving this customer eroded ₹5,000 of value. A
customer from an organic referral channel brings the same ₹50,000, costs only ₹25,000 to serve and ₹5,000 to
acquire: true profit +₹20,000. Evaluating customers this way shows that company averages often disguise deeply
unprofitable cohorts.
WEEK10 · TO PI C9 · CO ST A ND MA RG IN
Applying It to Channels and Loyalty Spend
A subscription company found that its paid search channel produced 40% of sign-ups, but high return rates pushed
cost to serve to ₹40,000 with acquisition cost at ₹15,000: net profit was −₹10,000 a customer. Moving ₹5 million to
organic referral channels raised profit within two quarters. The framework also governs loyalty spending. A customer
brings ₹100,000 a year with ₹30,000 cost to serve: ₹70,000 of annual margin. A ₹15,000 dedicated manager keeps
them for three years, generating ₹210,000; the video calls the return on investment 8.3 times and fully justified.
Contrast a low-margin customer with ₹100,000 of revenue but ₹95,000 of cost to serve: annual profit contribution is
only ₹5,000. The same ₹15,000 of loyalty spend buys just ₹15,000 over three years: zero net value. Keeping every
customer indiscriminately destroys capital. High-performing companies calculate a customer profitability score and
segment customers into service tiers: tier one receives dedicated relationship managers and phone support; tier three,
with marginal profitability, is routed to self-service tools and chatbots. Aligning service cost with profitability cut cost
to serve by 60% and turned marginal segments into sustainable contributors.
◈ KEYI DE A
Top-line revenue often masks net losses. Fulfilling orders and acquiring customers can erase apparent gains, and
segment calculations reveal deficits that overall averages hide.
⚠ CO MMO NPITF ALL
Leaving acquisition cost out of customer profit, or spending loyalty budget on every customer. A customer whose
margin barely covers the spend returns zero.
◎ E XAM POI NT ER
Subtract cost to serve, then acquisition cost, from revenue; do it per channel and segment; and test any loyalty
spend against the margin it protects.
◍ INP RAC TICE
Moving ₹5 million from paid search, at −₹10,000 a customer, to organic referral lifted profit within two quarters.
QUICKREC AP · TOPIC9
True profit = revenue − cost to serve − acquisition cost.
₹50,000 of revenue: paid ads −₹5,000; organic referral +₹20,000.
A ₹15,000 manager pays on a ₹70,000 margin and not on ₹5,000.
Profitability tiers: dedicated managers at the top, self-service at the bottom.
WEEK10 · CO NSO LI D ATI ON
Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO             What you should now be able to do                                                                                 Where it was covered
  - **1.** Build and apply RFM segmentation for customer targeting                                                           Topics 1–2 · Figs 1.1, 1.2, 2.1
  - **2.** Calculate and benchmark customer loyalty metrics                                                                  Topics 3–4 · Figs 3.1, 4.1, 4.2
  - **3.** Analyse churn and identify early warning signals                                                                  Topics 5–6 · Figs 5.1, 6.1
  - **4.** Differentiate propensity and uplift modelling approaches for targeting loyalty                                    Topic 7 · Fig 7.1
interventions
  - **5.** Assess customer profitability beyond revenue                                                                      Topics 8–9 · Figs 8.1, 9.1
The Module in Brief
RFM stands for recency, frequency and monetary value. It needs no complex modelling and still segments a customer
base well: it is exactly what led the electronics retailer to replace one blanket discount with sharper, segment-specific
offers. To measure loyalty you have to subtract new customers before you divide, because raw growth alone can
quietly mask real churn, the way the meal kit company's steady 55% rolling figure was hiding a real decline to 45%
among new customers. What counts as churned varies a lot by category, so you define it deliberately; the mattress
retailer learned this the hard way, borrowing a grocery app's threshold and watching churn read above 95%. Propensity
asks who is likely to churn. Uplift asks who can actually be saved, and that second question is the one a loyalty
budget should target. And revenue is not the same as margin: once cost to serve is properly counted, your biggest
customers and your most profitable customers can be two completely different lists.
THEMODU LE AT AG LA NCE
Where to spend loyalty effort: five questions
Who matters?                  Who stays?                       Who has left?                 Who can be saved?                       Who pays?
RFM scores and               subtract new                    a category-specific                  uplift, not just                revenue less cost to
segments: act by          customers; compare                threshold; spot early                risk; test with a               serve and acquisition
behavioural state         cohorts, not averages                    signals                         control group                         cost
your biggest customers and your most profitable customers can be two completely different lists
Stop treating every customer the same
Figure M1 Who matters, who stays, who has left, who can be saved and who pays: five questions for spending loyalty effort.
WEEK10 · CO NSO LI D ATI ON
Glossary and Self-Check
Term                                   Definition                                                                      Topic
At risk                                An RFM segment with high frequency and spend but falling recency                1, 2
Champions                              Customers with the top RFM scores: recent, frequent, high spend                 1, 2
Churn rate                             Customers lost in the period divided by those active at the start, times 100%   5
Cohort-based measure                   A fixed sign-up group followed over time with no new users added                3
Convergence                            Several warning signals appearing together in a narrow time window              6
Cost to serve                          Shipping and logistics, support, payment fees, returns and overheads for a      8
customer
Decay constant (k)                     The rate in R(t) = R₀ × e^(−kt) at which the active share falls                 4
Term                                   Definition                                                                      Topic
Inactivity threshold                   The silence that counts as churn, set by category                               5
Loyalty rate                           (Active at end − new customers) ÷ starting active × 100%                        3
Lost cause                             A high-risk customer who will not respond to an offer                           7
Persuadable                            A high-risk customer who responds to an offer: the primary target               7
Propensity                             The conditional probability that a customer churns given their features         7
Quintile score                         A 1 to 5 score: top 20% of customers on a metric score 5                        1
RFM and RFMC                           Recency, frequency and monetary scoring, and the version with a fourth          1
dimension
Term                                   Definition                                                                      Topic
Rolling measure                        The share active in an initial window who are still active in a later window    3
Sleeping giant                         A low-risk, highly responsive customer                                          7
Survival curve                         The share still active plotted against time                                     4
True profit                            Revenue less cost to serve less acquisition cost                                9
Uplift                                 The change in churn probability caused by an intervention, treated against      7
control
Waterfall                              Gross revenue less each cost drain, down to net profit                          8
Weighted risk score                    A continuously updated score that weights signals by predictive power           6
WEEK10 · CO NSO LI D ATI ON

### Self-Check
Ungraded practice. Answer from memory first, then check.
Q1 Customer A last bought yesterday, has 12 orders this year and a ₹1,200 average order (second tier). Customer B last
bought eight months ago, once, for ₹300. Give their RFM codes.
554 and 111. A is a premier champion; B is a lost customer to re-engage or drop.
Q2 Why score from the ledger, and what two cautions apply?
It needs no complex modelling. The scores are monthly snapshots, and they diagnose past behaviour without predicting future
actions or explaining why a customer stopped.
Q3 A blanket email gives $98,000 of profit. RFM routes 8,000 champions (8%, $64,000), 12,000 at risk (6% at $120) and
skips 30,000 lost customers. What is the new profit?
$148,900, up 52%. $64,000 + $86,400 − $1,500 of cost. Expected value for the at-risk group: $86,400 − $500 = $85,900.
Q4 Active users rise from 1,000 to 1,100 with 300 new sign-ups. What is the loyalty rate?
80%. (1,100 − 300) ÷ 1,000; the 10% net growth hid 200 lost customers.
Q5 A rolling 90-day rate holds at 55% while the newest cohort is at 45% and a legacy cohort at 85%. What is happening?
The legacy cohort is masking a recent decline. The gap between rolling and recent cohorts is an early warning.
Q6 What four choices must match before a benchmark comparison?
Start point, measurement window, definition of staying and cohort composition. One match out of four is not enough; rescale the
window with R(t) = R₀ × e^(−kt).
Q7 A mattress retailer sees 95% churn on a 90-day rule. What goes wrong, and what is the fix?
The window ignores a 7 to 10 year purchase cycle. At two years churn is 2.5%; set thresholds at the 95th percentile of purchase
gaps.
Q8 Name the four early warning categories, and say when a signal becomes actionable.
Engagement, transactional, support escalation and inactivity duration. One signal is noise; several converging in a narrow window
open the intervention window (weeks 4 to 7 in the example).
Q9 Of 1,000 high-risk customers, 600 are lost causes. Why did a $50,000 discount cut churn only from 65% to 62%, and
what should be modelled instead?
Risk is not responsiveness. Use uplift, estimated from a randomised treatment and control test and target persuadables and
sleeping giants.
Q10 A customer brings ₹50,000, costs ₹40,000 to serve and ₹15,000 to acquire. A referral customer costs ₹25,000 and
₹5,000. Find true profit for each.
−₹5,000 and +₹20,000. True profit = revenue − cost to serve − acquisition cost.
