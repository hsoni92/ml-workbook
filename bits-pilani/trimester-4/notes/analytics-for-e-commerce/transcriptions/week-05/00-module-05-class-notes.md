# Module 5: Product Analytics

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Product Detail Page Analytics
  - **1.** Key product detail page metrics
  - **2.** Diagnosing product detail page performance
- **Part B.** Lesson 2 · Product Engagement Metrics
  - **3.** Measuring product engagement
  - **4.** Building an engagement score
- **Part C.** Lesson 3 · Search-to-Product Analysis
  - **5.** Analysing search queries
  - **6.** Linking search behaviour to product discovery
- **Part D.** Lesson 4 · Product Perf ormance KPIs
  - **7.** Core product KPIs
  - **8.** Ranking and segmenting products
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK5 · F RO NT M ATTE R
This module dives into product-level analytics, from the product detail page to search-driven discovery. Learners
analyse product engagement, connect search behaviour to product performance and track the KPIs that guide
product-level decisions. It opens with a trap: assuming that high traffic means a product is doing well. A headphone
model gets 8,000 views a month but only a 1% add-to-cart rate, while a near-identical model with a fifth of the views
converts far better: the high-traffic model is a well-hidden problem. It then turns to engagement signals, which often
show up before sales catch up (a new water bottle with hundreds of wishlist saves), traces the path from search to
purchase (a stationery retailer's search term returns zero results hundreds of times a month) and ends by segmenting
products into stars, steady sellers and underperformers.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Analyse product detail page performance to identify improvement opportunities.
  - **2.** Measure product engagement and build an engagement score.
  - **3.** Analyse the path from search to product interaction to find discovery gaps.
  - **4.** Define, rank and segment products using performance KPIs.
Topic Map
Topic        What it covers                                                                           Lesson   Serves
  - **1.** Page views, bounce rate and add-to-cart rate; persuasion against exposure failure; the   1        LO 1
PDP performance quadrant
  - **2.** The peer comparison; four quality pillars; the performance gap; prioritising fixes;      1        LO 1
scheduled audits
  - **3.** Leading against lagging indicators; wishlist saves, reviews, repeat views and time on    2        LO 2
page; the engagement-to-sales ratio
  - **4.** A weighted engagement score; ranking a homepage carousel; recalibrating the weights      2        LO 2
  - **5.** Zero-result, low-conversion and high-conversion queries; the vocabulary gap; search      3        LO 3
abandonment
  - **6.** The four-stage search pipeline; click-through against conversion; the alignment gap      3        LO 3
  - **7.** Sales, conversion rate and return rate; the performance triad; effective revenue         4        LO 4
  - **8.** The Pareto skew; a sales-and-quality grid; stars, steady sellers, underperformers and    4        LO 4
new products
WEEK5 · F RO NT M ATTE R
Beyond the Videos
Activity                               What it involves                                                                   Time
Practice quizzes                       One after each of the four lessons, based on the lesson content                    —
Reading 1                              To be provided                                                                     —
Reference 1                            Judah Phillips, Ecommerce Analytics, Ch. 10 (Analyzing Products and                —
Orders)
Experiential learning lab              Evaluate product performance across categories using engagement and                60 mins
conversion metrics
Discussion prompt                      Listed in the COD without a title                                                  —
Live session                           Identifying high-performing and underperforming products; product                  60 mins
optimisation discussion
Key Terms and Formulas at a Glance
Skim these before your first read; they carry most of the module's vocabulary.
Page views                                                                Bo unce rat e
A cumulative count of page impressions: reach.                            Visitors who leave after one page.
Add-t o -cart rat e                                                       PDP quadrant
Add-to-cart actions per page view.                                        Views against add-to-cart rate: four groups.
Persuasio n f ailure                                                      Expo sure f ailure
Traffic arrives but does not convert.                                     The page converts but few see it.
Leading indicat o r                                                       Engagem ent -t o -sales rat io
Engagement that points to future sales.                                   Engagement signals per order.
Engagem ent sco re                                                        Zero -result search
A weighted sum of behavioural signals.                                    A query that returns nothing: unmet demand.
Search abando nm ent                                                      Alignm ent gap
Results viewed, nothing clicked.                                          Current rank minus rank by conversion.
Co nversio n rat e                                                        Ret urn rat e
Purchases per unique viewer.                                              Returned units per unit sold.
Paret o principle                                                         Pro duct segm ent s
A few products drive most revenue.                                        Stars, steady sellers, underperformers, new.
WEEK5 · F RO NT M ATTE R
The Formulas Worth Memorising
Metric                             Formula                                                      Worked instance
Bounce rate                        single-page visitors ÷ total visitors × 100                  55% of 5,000 leaves 2,250
Add-to-cart rate                   unique add-to-carts ÷ page views × 100                       8,000 views at 1.2%: 96
Relative gap                       (peer average − page) ÷ peer average                         (8 − 2.6) ÷ 8 = 67.5%
Engagement-to-sales ratio          (wishlist + reviews + repeat views) ÷ orders                 442 ÷ 28 ≈ 15.8
Engagement score                   1 × wishlist + 3 × reviews + 2 × repeat visits               4 + 12 + 4 = 20
Alignment gap                      |current rank − rank by conversion|                          4 → 1: gap of 3
Conversion and return              purchases ÷ viewers; returns ÷ units sold                    Dress A: 6%; 4%
rates
Effective revenue                  gross sales − return costs                                   Dress B falls well below A
96 v 90                               15.8 : 1                          +200%                                 ≈ 70%
cart additions from 8,000             engagement signals per            relative conversion gain from         of category revenue earned
views and from 2,000 views:           order for the new serum:          four lifestyle photos: 2.6% to        by four of twelve laptops, the
the same result by opposite           customers want it,                7.8%                                  stars
paths                                 something stops them
WEEK5 · TO PI C1 · KE Y PD PME TRI CS
P AR TA · L ES SON1 · PRODUCTD ET AI LP AG E ANAL YTICS
Key Product Detail Page Metrics
Topic 1 of 8 · Serves learning objective 1
IN ONE LINE
Page views, bounce rate and add-to-cart rate together show whether a product page is reaching the right people
and persuading them; any one of them alone tells an incomplete story.
Why T his Matters
Tony watches the live traffic tracker spike for Willow's new premium fitness headphones, yet the checkout queue
stays silent. Thousands of potential buyers are opening the page and almost none take the next step. Sasha confirms
a massive drop-off at the first point of interaction: 12,400 visitors arrived and fewer than 100 reached checkout. The
bounce rate takes 71% of the traffic at the entry point alone, and the visitors who remain convert at barely 1.03%. (A
71% bounce on 12,400 leaves about 3,600 visitors; the video says 3,000.) How do we measure whether a specific
page is doing its job?
Imagine two product pages at the end of a month with nearly identical results: one drove 96 cart additions and the
other 90. A busy manager might conclude they are equally good. But looking only at the outcome is an analytical trap.
Add top-of-funnel traffic and conversion rates and the illusion disappears.
SAMEOUTCOME , O PPO SITE PRO BLE MS
Model A                                                                       Model B
8,000 views                                                                  2,000 views
× 1.2% add-to-cart                                                           × 4.5% add-to-cart
= 96 cart additions                                                          = 90 cart additions
Persuasion failure                                                             Exposure failure
attracts traffic but fails to convince: marketing spend is wasted                       highly persuasive, but practically invisible
Nearly identical outcomes, opposite operational paths, and so opposite fixes
Figure 1.1 8,000 × 1.2% = 96 and 2,000 × 4.5% = 90: the path to the volume determines the fix.
Model A suffers a persuasion failure: it attracts traffic but fails to convince visitors to buy, so the team wastes
marketing spend. Model B suffers an exposure failure: it persuades well but is practically invisible. These are
different business problems needing different solutions, so identify which you have before allocating budget or design
resources.
WEEK5 · TO PI C1 · KE Y PD PME TRI CS
T he T hree Core Metrics
Metric                           Definition                                                                           What it tells you
Page views                       A simple cumulative count of total page impressions                                  Market reach and awareness
Bounce rate                      Visitors who left the site immediately after viewing only                            Whether the page is relevant the
this page ÷ total visitors to the page × 100                                         moment visitors land
Add-to-cart rate                 Total unique add-to-cart actions ÷ total page views × 100                            The purest signal of persuasive
power: images, descriptions,
pricing and social proof working
together
Worked Example: T racing a Cohort of 5,000
Step        Action                                                 Working
  - **1.** Apply the bounce rate                                  A 55% bounce rate loses 2,750 of the 5,000 visitors, leaving 2,250
engaged sessions
  - **2.** Apply the conversion rate                              At 2.1% of the engaged visitors: 2,250 × 0.021 ≈ 47 cart additions
The bounce rate filters the audience before final conversion occurs.
T he PDP Perf ormance Quadrant
To manage a catalogue of dozens or hundreds of products, plot views on the horizontal axis and add-to-cart rate on
the vertical axis: four actionable groups of pages appear, and the framework stops teams wasting effort on low-
impact optimisations.
THE PD P PE RFO RM ANCEQUAD RA NT
high     Product 2: 800 views, 6.2%
Hidden gems                                                     Stars
few views · high add-to-cart rate                      many views · high add-to-cart rate
market them                                            protect and amplify
Add-to-
cart rate
Low priority pages                                            Problem pages
few views · low add-to-cart rate                        many views · low add-to-cart rate
avoid low-impact work                                        audit the experience
low                                                                      Product 1: 10,000 views
Page views: low → high
Figure 1.2 Product 1 has 10,000 views and a weak add-to-cart rate; Product 2 has only 800 views but a 6.2% rate.
Mapping the two products diagnoses Product 1 as a problem page that needs an immediate user experience audit and
Product 2 as a hidden gem that needs marketing exposure. A third page has 4,000 views, a high 68% bounce rate and
a low 1.1% add-to-cart rate. Many teams would blame the page design, but a high bounce rate with low conversion
usually points to a traffic quality or messaging misalignment: the campaigns bring the wrong audience, or the page's
hero message does not match the advertisement that brought visitors there.
WEEK5 · TO PI C1 · KE Y PD PME TRI CS
T hree Misconceptions and a Checklist
First, do not treat high page views as a success metric on their own: they measure reach, not performance. Second,
do not assume a bounce rate over 50% always means failure: luxury products naturally bounce more, because the
page filters for high-intent buyers. Third, never assume identical cart volumes mean equal success. The four-step
diagnostic checklist: (1) check the views: is the volume sufficient to draw conclusions? (2) evaluate the bounce rate:
is the audience qualified and engaged? (3) analyse the add-to-cart rate: does the page persuade those who stay? (4)
map the product to the quadrant and execute the matching action plan.
◈ KEYI DE A
Similar outcomes hide different operational realities: evaluate both visitor volume and purchase intent. Exposure
failures need new traffic; persuasion failures need design changes.
⚠ CO MMO NPITF ALL
Equating equal cart volumes with equal performance, or high views with success.
◎ E XAM POI NT ER
Run the checklist in order (views, bounce, add-to-cart), then name the quadrant and the action.
◍ INP RAC TICE
Willow's headphones had 12,400 visitors and fewer than 100 checkouts: a problem to diagnose, not a success to
celebrate.
QUICKREC AP · TOPIC1
Three metrics: page views (reach), bounce rate (relevance), add-to-cart rate (persuasion).
96 cart additions from 8,000 views and 90 from 2,000: persuasion against exposure failure.
Cohort: 5,000 visitors, 55% bounce, 2,250 stay, 2.1% add to cart: about 47.
Quadrant groups: stars, hidden gems, problem pages, low priority.
High bounce plus low conversion usually means traffic quality or message mismatch.
WEEK5 · TO PI C2 · DIAG NO SI NG PD P PE RF O RM A NC E
  - **2.** Diagnosing Product Detail Page Performance
PA RT A · TO PI C2OF8 · SE RV ES LE A RNI NG O BJ EC TI VE1
IN ONE LINE
Comparing a weak page with near-identical peers separates product demand from page execution, and an audit
of four pillars shows which fix to make first.
Why T his Matters
In wellness tech one high-end smart blender converts at barely a third of its near-identical counterparts. Sasha and
Tony review the listings side by side, and the data points to a structural gap on the page, not a product flaw: missing
photos, an incomplete description and no customer reviews.
With six similar blenders, five convert at 8% and one at 2.6%, at the same price, for the same audience and with similar
traffic. It is a mistake to assume the low converter is simply unpopular: the demand is there, and the issue is how the
product is presented. Comparison separates product-level demand from page-level execution.
Quantif ying the Gap and Auditing Four Pillars
Subtract the underperformer's conversion rate from the peer average to get the absolute gap, then express it as a
percentage of that average: the 5.4-point gap (8 − 2.6) is a 67.5% relative underperformance. With ten products, you
can inspect every page by hand; with 50, 200 or thousands, manual oversight breaks down and a data-driven
framework must flag the anomalies. To find the cause, break the experience into four measurable pillars and set the
page beside its peers:
Pillar                                  What a deficit means
Photography                             Visual trust: with too few photos, users lack visual certainty
Information completeness                The technical details: a short description leaves key questions unanswered
Social proof                            Credibility, such as reviews
Technical performance                   A fast, frictionless experience: a slow load time causes technical abandonment
Objective metrics for each pillar turn subjective design critiques into testable hypotheses. Not everything can be fixed
at once, so map the fixes by estimated conversion impact against ease: high-impact, easy fixes come first; high-
impact, difficult fixes are scheduled for later; low-impact, difficult fixes are discarded.
THE BLE NDERGAPANDTHE PRI O RI TIS AT IONM AT RI X
Conversion rate of the blender pages                                                        Prioritisation matrix
Five peers
8.0%                           High impact                    High impact
Outlier before                                                                            difficult: schedule later           easy: do first
2.6%                                                   impact
Outlier after four lifestyle photos
Low impact                 Low impact, easy
7.8%                          difficult: discard               not specified
gap: 8 − 2.6 = 5.4 points, 5.4 ÷ 8 = 67.5% relative                                       ease of implementation: hard → easy
after the fix: (7.8 − 2.6) ÷ 2.6 = 200% relative gain
four pillars: photography · information · social proof · speed
Figure 2.1 The video does not say how to treat a low-impact, easy fix, so that cell is marked as not specified.
WEEK5 · TO PI C2 · DIAG NO SI NG PD P PE RF O RM A NC E
Worked Examples: Fix It, or Accept It
Case                            Audit and action                                                          Result
The underperforming             Three gaps: no lifestyle photos, a brief 90-character description and a   2.6% → 7.8%: a 200%
blender (2.6%)                  lag in reviews. The largest was visual: peers had five photos including   relative gain, in line with
a lifestyle shot, it had one studio shot and appliances are highly        its peers
visual. The team added four lifestyle photos within two weeks
A men's T-shirt (5.1%           The audit finds no significant gaps: photos, descriptions and load        A product-level issue:
against about 7%)               times are virtually identical. The gap is likely colour preference        page optimisation is low
return, so accept the
baseline
The first fix delivered the maximum return for minimal effort by targeting the high-leverage gap. To scale this across a
large catalogue, move from reactive firefighting to proactive, scheduled audits: large e-commerce teams run
structured quarterly audits and score every product page against a standardised checklist. An eight-point quality index
puts the health of the whole catalogue on one dashboard, and pages scoring below the target threshold are flagged
automatically for the optimisation queue.
◈ KEYI DE A
Identical peer products reveal baseline demand, so a conversion deficit indicates a page-presentation flaw.
⚠ CO MMO NPITF ALL
Concluding that a low converter is simply unpopular, or optimising a page whose gap is a product-level preference.
◎ E XAM POI NT ER
Compute the absolute and relative gap, audit the four pillars against peers, rank fixes by impact and ease.
◍ INP RAC TICE
Four lifestyle photos lifted the blender from 2.6% to 7.8% in a fortnight.
QUICKREC AP · TOPIC2
Peer comparison separates demand from execution; gap 8 − 2.6 = 5.4 points, 67.5% relative.
Four pillars: photography, information, social proof, technical speed.
Prioritise high-impact, easy fixes first; discard low-impact, difficult ones.
The blender's fix gave +200% relative; the T-shirt's gap was colour preference.
Quarterly scored audits flag pages below the threshold.
WEEK5 · TO PI C3 · MEA SU RI NG E NG AGEME NT
P AR TB · L ES SON2 · PRODUCT ENG AG EM ENT M ET RICS
Measuring Product Engagement
Topic 3 of 8 · Serves learning objective 2
IN ONE LINE
Engagement signals lead and sales lag: wishlist saves, reviews, repeat views and time on page show what
customers are thinking before a card is swiped.
Why T his Matters
A newly launched botanical serum shows disappointing early sales, and there is pressure to cut its marketing budget.
But Sasha's dashboard shows wishlist saves and repeat visits surging quietly, with every engagement metric above
the baselines for new launches. The seven-day gap between the engagement peak and the sales conversion is the
opportunity window.
On Friday the sales dashboard shows a flat line: 28 units sold, a slow starter by traditional measures. But looking only
at purchases is like reading the scoreboard after the game. That same week hundreds of visitors were saving the
serum to wishlists, returning to compare it and reading every word of the description. These micro-interactions are
engagement signals. Engagement metrics are leading indicators, because they measure the active processes of
research and deliberation; sales are lagging indicators, because they confirm outcomes that have already occurred.
Relying only on lagging indicators means reacting to the past: in the seven-day window the team could have moved the
serum to the homepage, backed it with marketing or checked inventory.
Four Signals
Online we cannot see customers touching the fabric, so engagement is defined as any active, non-transactional
interaction with a product page: evidence that a customer is thinking about it.
Signal                          Measures                 What it means
Wishlist saves                  Intent                   A deliberate act of future intent: "I want this, but I am not ready to buy
yet"
Reviews written                 Advocacy                 A deep emotional and cognitive investment, creating social proof that
influences other shoppers
Repeat views                    Deliberation             A customer revisiting across sessions, comparing options and returning
to your product
Time on page                    Depth of interest        A long dwell time suggests active reading of specifications, images and
reviews
Why do customers save and return? In 1927 the psychologist Bluma Zeigarnik (the transcript reads "Blumer Zygon")
showed that people obsess over unfinished tasks far more than completed ones. A saved wishlist item or abandoned
cart is an open loop that draws the customer back.
Worked Example: T he Serum's Engagement-to-Sales Ratio
At the end of week one the serum has 28 sales. The engagement-to-sales ratio is the sum of wishlist saves, reviews
and repeat views divided by the number of orders: (340 + 12 + 90) ÷ 28 = 442 ÷ 28 ≈ 15.8 to 1. For every purchase there
are nearly 16 high-intent interactions.
WEEK5 · TO PI C3 · MEA SU RI NG E NG AGEME NT
ENGAGEMENTAGAINSTO RD E RS , WEEKONE
One week after launch: engagement against orders for the botanical serum
Wishlist saves                                                                                     340
Repeat views
Reviews written
Orders
engagement-to-sales ratio = (340 + 12 + 90) ÷ 28 = 442 ÷ 28 ≈ 15.8 to 1
leading indicators run about seven days ahead of the sales spike: the opportunity window
Figure 3.1 Massive wishlist saves and repeat views, but few reviews and modest sales.
A high ratio is a diagnostic alarm: customers want the product, but something stops them at the register. Strong
wishlist and repeat-view volume with few reviews suggests a credibility gap: interested customers hesitate for lack
of social proof. So the team skips expensive price cuts and runs a two-part intervention: move the serum to a
prominent homepage slot, and email the first 28 buyers a small loyalty reward in exchange for an honest review.
Lifecycle changes how signals are read: for a new launch, sales data are too sparse, so early wishlist saves and
repeat views carry the most weight; for a mature product, repeat purchases and review sentiment are more
informative than raw engagement counts.
◈ KEYI DE A
Sales reveal lagging outcomes; non-transactional interactions signal interest before purchases occur. High values of
the engagement-to-sales ratio expose conversion bottlenecks.
⚠ CO MMO NPITF ALL
Judging a new launch by sales alone.
◎ E XAM POI NT ER
Add wishlist saves, reviews and repeat views, divide by orders, then read the pattern for the bottleneck.
◍ INP RAC TICE
The serum moved to the homepage and its 28 buyers were invited to review it.
QUICKREC AP · TOPIC3
Engagement signals lead; sales lag; the seven-day gap is the opportunity window.
Four signals: wishlist saves, reviews, repeat views, time on page.
Engagement-to-sales ratio: (340 + 12 + 90) ÷ 28 ≈ 15.8.
Many saves and views but few reviews points to a credibility gap.
New launches lean on intent signals; mature products on sales history and sentiment.
WEEK5 · TO PI C4 · E NG AGEME NT SC O RE
  - **4.** Building an Engagement Score
PA RT B · TO PI C4OF8 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
A weighted vote count, with higher weights for higher-effort actions, turns noisy behavioural data into one score
that ranks the whole catalogue.
Why T his Matters
Choosing products for the featured homepage carousel used to mean endless guesswork and spreadsheets. Tony is
drowning in separate metrics across thousands of items, and the team needs one way to rank overall interest. With
2,000 products and exactly five carousel slots, one product has many wishlist adds but no reviews and another has
few wishlist adds but exceptional repeat visits; without a framework, curators fall back on gut feel, which is slow,
unscalable and biased.
The remedy is a single engagement score: one scalar that compresses several signals, so the whole catalogue is
sorted instantly under the same rules. The carousel can query the top five every Monday; inventory managers can use
score spikes to allocate stock; and the score is a baseline for A/B tests.
A Weighted Voting System
Think of the score as a weighted vote: every action is a vote of interest, but a wishlist add is low friction, while a
written review needs time and effort, so it counts for more. Weights should reflect how strongly each signal predicts
conversion, determined from historical data. For the catalogue:
Score = (wishlist adds × 1) + (reviews × 3) + (repeat visits × 2)
a weighted linear combination: clean, computationally efficient and explainable, so it can run across thousands of products every week
TH RE E PRO DUCTS , ONE RA N KI NG
Engagement score = wishlist adds × 1 + reviews × 3 + repeat visits × 2
Product A                    10×1                       1×3          3×2             = 19
Product B          4×1                           4×3                           2×2     = 20
Product C             6×1                     2×3                                      9×2                                = 30
wishlist adds (weight 1)                    reviews (weight 3)                    repeat visits (weight 2)
Ranking: C (30), B (20), A (19): deeper engagement outweighs raw popularity
Figure 4.1 Product B beats Product A despite far fewer wishlist adds; Product C leads on sustained repeat visits.
Worked Example: Ranking T hree Products
Product                     Wishlist adds                         Reviews                Repeat visits                  Working                Score
A 10 13 10 + 3 + 6 19
B4424 + 12 + 4 20
C6296 + 6 + 18 30
WEEK5 · TO PI C4 · E NG AGEME NT SC O RE
The ranking is C (30), then B (20), then A (19). Product C wins because its high repeat-visit count signals sustained
interest, which the weighting captures. A major homeware retailer automated its homepage with this score; within a
quarter the selections converted 18% better than the previous year's gut-feel choices.
Resist Over-Engineering, and Keep It Alive
Adding 50 more signals will not help: a team won the $1 million Netflix Prize for a 10% more accurate recommendation
algorithm, yet Netflix never fully deployed it, because the engineering and maintenance costs outweighed the marginal
benefit. And a score is not set and forget: if video reviews replace long text reviews, weights left unchanged for 18
months go stale and rankings drift. Recalibrate, lowering the text-review weight and adding a heavy weight for video
views. The four pillars:
#           Pillar                                  What to do
  - **1.** Signal identification                   Choose 3 to 5 core behavioural metrics showing clear intent
  - **2.** Weight calibration                      Assign values from historical conversion data
  - **3.** Maintenance and auditing                Review the weights quarterly to prevent ranking drift
  - **4.** Simplicity and explainability           Keep the formula transparent so stakeholders can trust and debug it
◈ KEYI DE A
A single score standardises evaluation across a large catalogue; high-effort reviews get larger weights than low-
friction wishlist adds, and regular audits keep the weights current.
⚠ CO MMO NPITF ALL
Treating all signals as equal, or never revisiting the weights.
◎ E XAM POI NT ER
Multiply each signal by its weight, sum and rank; say why the weights differ.
◍ INP RAC TICE
A homeware retailer's scored carousel beat its merchandisers' choices by 18% on conversion within a quarter.
QUICKREC AP · TOPIC4
Score = 1 × wishlist adds + 3 × reviews + 2 × repeat visits.
A = 19, B = 20, C = 30: rank C, B, A.
One scalar ranks 2,000 products and feeds the carousel, stock decisions and A/B baselines.
Do not over-engineer: the Netflix Prize algorithm was never fully deployed.
Four pillars: signals, weights, quarterly audits, explainability.
WEEK5 · TO PI C5 · A NA LYSI NG SE A RC HQUE RI ES
P AR TC · L ES SON3 · S EAR C H- TO - PRODUCT ANAL YSIS
Analysing Search Queries
Topic 5 of 8 · Serves learning objective 3
IN ONE LINE
The search box is a direct line from the customer to your inventory: zero-result and low-conversion queries show
unmet demand and discovery failures, each with its own fix.
Why T his Matters
Customers type specific queries into the platform, but many hit dead ends. Sasha spots hundreds of searches for
specialised left-handed items returning zero results, and frustrated shoppers leave. The search log is an unfiltered
window into unmet demand. A customer clicking through two categories is exploring, often with no specific goal; a
customer who types a query is stating exactly what they want in their own words. That explicit intent is why searchers
typically convert at more than double the rate of pure browsers, and why the search box should be treated as a direct
communication channel from customer to inventory system.
T hree Outcomes, a Vocabulary Gap and a Matrix
Outcome                            Meaning
Zero-result search                 The catalogue returns nothing: a critical failure point and raw unmet demand
Low-conversion search              Products are found but rarely bought: a mismatch between what the customer asked for and
what the algorithm displayed
High-conversion search             Strong product-market fit
A major barrier is the linguistic gap between customers, who describe problems and attributes ("shoes for flat feet"),
and catalogue managers, who tag inventory with technical terms ("maximum pronation control", "medial post
support"). If the search relies on literal keyword matching rather than synonym mapping and attribute expansion, high-
intent customers see a zero-result page and the stocked inventory stays hidden. To prioritise effort, map search terms
on search frequency (horizontal) against conversion rate (vertical): high-frequency, low-conversion queries are the top
optimisation targets (the traffic exists but is not served); high-frequency, high-conversion queries are core strengths to
protect; low-frequency zero-result queries can be monitored, but high-frequency zero-result queries are urgent signals
of unmet demand needing procurement or synonym tagging.
WEEK5 · TO PI C5 · A NA LYSI NG SE A RC HQUE RI ES
A LO W - CONVE RS IONQUE RY , FI XE D
Conversion of the query “running shoes for flat feet”                                   The three outcomes of any query
Sitewide, running-shoe searches
18%                                          Zero result
raw unmet demand
This query before
8%
Low conversion
After two weeks of fixes
ranking or presentation mismatch
15%
High conversion
180 searches a month: about 14 orders at 8%, about 27 at 15% (derived)
strong product-market fit
42 results existed, but the stability shoes were tagged “over pronation”
not “flat feet”, so they sat on page three
frequency × conversion: act first on high-frequency, low-conversion terms
Figure 5.1 The bars are the video's rates; the monthly order counts are computed here from the 180 searches.
Worked Example: "Running Shoes f or Flat Feet"
A running-shoe retailer flags the query "running shoes for flat feet": 180 searches a month, 42 results returned (so not
a zero-result failure), but a conversion rate of only 8% against the sitewide 18% for running-shoe searches. The query
has two layers of intent: the category (running shoes) and a physiological attribute (flat feet). The results are ranked
purely by popularity or recency, so the top five are neutral shoes with minimal arch support, unsuitable for flat feet. The
stability shoes are tagged "over pronation correction" and "medial support columns", never "flat feet", so the engine
falls back on a category search ranked by sales and pushes them to page three. The three-part fix:
#          Action
  - **1.** Update the metadata: add "flat feet" and "arch support" as synonyms and attributes on every stability SKU
  - **2.** Adjust the ranking rules to put products matching both category and attribute above generic best sellers
  - **3.** Update thumbnails and short descriptions to highlight stability features
Two weeks later the conversion rate rises from 8% to 15%.
Zero-Result Searches and Search Abandonment
Zero-result searches are risk-free market signals: traditional research is speculative, but search data are behavioural
proof of active demand. A stationery retailer saw "left-handed scissors" over 400 times a month with zero results. It
invested $8,000 in a small range of left-handed stationery (scissors, rulers, notebooks), needing only 12 hours of
listing and SKU set-up. In the first month the query converted at 22% against a sitewide 15% and generated $18,000 of
revenue, quickly recovering the inventory investment. The search abandonment rate is the percentage of searches
where the user views the results page but clicks no product. It sits between zero-result and low-conversion: results
exist but none is compelling, which typically points to poor thumbnails, uncompetitive pricing or weak ranking
relevance. The operational framework runs in order:
WEEK5 · TO PI C5 · A NA LYSI NG SE A RC HQUE RI ES
#          Step
  - **1.** Filter by query frequency, then check the result count
  - **2.** Zero results: decide whether it is a tagging gap or a true inventory gap
  - **3.** Results exist: check conversion. High: maintain the ranking. Low: check abandonment
  - **4.** High abandonment: improve thumbnails and top-three ranking relevance. Low abandonment with low conversion:
optimise descriptions and pricing
◈ KEYI DE A
Shoppers state exact needs when they search, and customers describe problems rather than technical
specifications: synonym tags bridge the gap. Unsolved queries prove demand before capital is committed.
⚠ CO MMO NPITF ALL
Applying one fix to every failure: tagging gaps, inventory gaps, ranking and presentation problems each need their
own.
◎ E XAM POI NT ER
Follow the decision order: frequency, result count, conversion, abandonment, then name the fix.
◍ INP RAC TICE
An $8,000 range for "left-handed scissors" brought $18,000 in month one, sourced on the evidence of a search log.
QUICKREC AP · TOPIC5
Searchers convert at more than double the rate of browsers; classify every query as zero, low or high conversion.
Customers say "flat feet"; catalogues say "over pronation": add synonyms.
Flat-feet query: 8% against an 18% norm, rising to 15% after the fixes.
Left-handed scissors: 400+ zero-result searches, 22% conversion, $18,000 in month one.
Abandonment sits between zero-result and low conversion.
WEEK5 · TO PI C6 · SE A RC HA ND DI SC O VE RY
  - **6.** Linking Search Behaviour to Product Discovery
PA RT C · TO PI C6OF8 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
Rank follows keywords and popularity, but customers buy what solves their problem: the gap between click-
through and conversion shows which products deserve the top slot.
Why T his Matters
Tony traces a puzzling path: shoppers searching for gym bags skip the top-ranked results to buy a lower-ranked
model. We assume the top results are the best matches, but ranking often relies on keyword frequency or historical
popularity, not real-time satisfaction. Two metrics expose the disconnect: click-through rate (initial interest) and
conversion rate (true satisfaction). The top-ranked bag captures a massive 70% click-through rate because of its
position, yet converts at 2%; the fourth-ranked bag gets only 16% of clicks but converts at 11%. The first bag matches
the broad keyword "gym bag" but is a basic model; the fourth has shoe compartments, wet-dry pockets and water-
resistant materials, which is what most shoppers mean. Shoppers click the first result because it is there, and buy the
fourth because it solves their problem. Moving it to the top lifts conversions with no new inventory, marketing or
design spend.
THE PI PE LI NEANDTHEMISM AT CH
1 · Search term                           2 · Result clicked                      3 · Product viewed                            4 · Outcome
the customer's words                      what captured attention                  depth of engagement                      bought, carted or bounced
Gym-bag search: the top-ranked bag against the fourth-ranked bag
Ranked first                                                                                                 70% click-through
2% conversion
Ranked fourth                             16% click-through
11% conversion
They click the first result because it is there; they buy the fourth because it solves the problem
Figure 6.1 Per search, the first bag sells about 1.4 times in 100 searches (70% × 2%) and the fourth about 1.8 (16% × 11%): computed
here.
T he Four-Stage Pipeline
The journey is a continuous pipeline: (1) the search term, where the customer tells us what they want; (2) the results
clicked, showing which displayed products captured attention (the transition from stage 1 to 2 tests metadata and
keyword relevance); (3) the product viewed, measured by time on the page and scroll depth; and (4) the outcome:
bought, added to the cart or bounced back to search, the ultimate source of truth. A massive drop between clicks and
product views suggests weak page load times or images; a drop between views and outcomes suggests the features
or price do not match the searcher's intent.
WEEK5 · TO PI C6 · SE A RC HA ND DI SC O VE RY
Worked Example: T he Alignment Gap and Its Value
For a sportswear retailer, the search term "running shoes" is queried 5,000 times in a week. The alignment gap is the
absolute difference between a product's current rank and the rank it deserves by conversion. The performance shoe
is ranked fourth but has the highest conversion rate, so its conversion rank is first: a gap of 4 − 1 = 3, a severe
misalignment.
Step        Calculation                                   Result
  - **1.** Clicks at the top rank                        70% click-through × 5,000 searches = 3,500 clicks
  - **2.** Conversions at 11%                            3,500 × 0.11 = 385 conversions a week
  - **3.** The uplift                                    An additional 315 purchases a week: a 5.5-fold lift, so the shoe
currently makes about 70 (385 ÷ 5.5)
The transcript does not show the table of the top four results, so the current 70 is implied by the stated lift. In
production, teams feed search-to-outcome data into machine learning models to automate query understanding, and
they segment it by context: regional vocabulary, such as "sneakers" in Boston against "trainers" in London, signals
distinct brand preferences.
◈ KEYI DE A
Prominent products attract clicks through visibility alone; true satisfaction means meeting functional purchase
intent. Promoting high converters to the top captures existing search traffic without extra marketing spend.
⚠ CO MMO NPITF ALL
Trusting rank as a measure of fit: a high click-through rate can sit beside a poor conversion rate.
◎ E XAM POI NT ER
Compare click-through with conversion, compute the alignment gap, then project clicks × conversion at the new rank.
◍ INP RAC TICE
Reordering the gym-bag results lifts sales without a single new product, advertisement or design change.
QUICKREC AP · TOPIC6
Pipeline: search term, result clicked, product viewed, outcome.
First bag: 70% click-through, 2% conversion; fourth bag: 16% and 11%.
Alignment gap = current rank − rank by conversion: 4 − 1 = 3.
Top rank: 3,500 clicks × 11% = 385 conversions, 315 more a week (5.5 times).
Segment by context, such as regional vocabulary.
WEEK5 · TO PI C7 · CO RE PRO DUCT KPI S
P AR TD · L ES SON4 · PRODUCTP ER FO RM ANC EKPIS
Core Product KPIs
Topic 7 of 8 · Serves learning objective 4
IN ONE LINE
Sales, conversion rate and return rate form a performance triad: revenue alone hides how efficiently a product
sells and how well it satisfies.
Why T his Matters
Two designer dresses generate identical revenue (the opening scene says $80,000 a month each, the body eight lakh
rupees), but the second carries a 22% return rate. Dress A attracts 10,000 viewers; Dress B needs 50,000. Revenue is
a lagging outcome that hides the operational reality.
THE PE RFO RM ANCET RI AD FO RTWOD RE SSES
Two dresses with identical revenue: sales, conversion and returns
Viewers                                        Conversion rate                                            Return rate
50,000                            6%                                                                          22%
10,000                                                                     1.2%                                4%
Dress A Dress B Dress A Dress B Dress A Dress B
A: efficient and satisfying · B: needs five times the traffic and returns nearly a quarter of its sales
Figure 7.1 Bars are the video's figures for viewers, conversion rate and return rate.
T he T hree Dimensions
KPI                               Definition                                                                              What it reveals
Sales                             Gross revenue (units × unit price) or units sold                                        Scale of demand and reach; a
lagging indicator
Conversion rate                   Purchases ÷ unique viewers × 100                                                        Pre-purchase efficiency
Return rate                       Returned units ÷ units sold × 100                                                       Post-purchase satisfaction; high
sales with high returns is a
false match
Worked Example: T he T wo Dresses
Dress A                                                               Dress B
Viewers                                10,000                                                                50,000
Conversion rate                        6%: 600 units                                                         1.2% (as stated)
Return rate                            4%: 24 of 600 returned                                                22%: 220 of 1,000 returned
Verdict                                An efficient engine: less traffic, high conversion,                   Needs huge traffic, then loses nearly a
satisfied buyers                                                      quarter to returns
WEEK5 · TO PI C7 · CO RE PRO DUCT KPI S
The figures for B are inconsistent: 1.2% of 50,000 is 600 units, but the return count uses 1,000, which needs 2%. The
pattern is unaffected.
T hree Decisions and an Ef f ective Revenue
Decision                           Reasoning
Treat a 22% return rate as         In the service logs 60% of returns cite small sizing, 25% thin material and 15% colour mismatch:
a signal                           a description problem. A corrected sizing chart and fabric videos should bring returns to a
projected 8%
Spend one lakh rupees of           Product X: ₹5 lakh, 8% conversion, 3% returns. Product Y: ₹6 lakh, 3% and 8%. Promoting Y feeds
marketing                          an inefficient machine; X is efficient and satisfying. Choose X
Delete a ₹50,000 product?          It converts at 12% with 2% returns: a niche product starving for traffic. At ten times the viewers
(5,000 to 50,000) sales scale to ₹5 lakh: invest in growth
Contribution-adjusted profitability subtracts the direct cost of returns (return shipping, restocking fees and damaged-
goods write-offs) from gross sales to give an effective revenue: Dress A's margin stays intact, while Dress B's 22%
return rate may make it unprofitable.
◈ KEYI DE A
Top-line sales hide the operational reality: conversion measures purchase interest from incoming traffic, the return
rate reflects satisfaction and deducting return costs reveals true margins.
⚠ CO MMO NPITF ALL
Judging a product by revenue alone.
◎ E XAM POI NT ER
Read all three KPIs together.
◍ INP RAC TICE
Dress B's returns traced to sizing: a corrected chart, not a discount, was the fix.
QUICKREC AP · TOPIC7
Triad: sales (scale), conversion (efficiency), returns (satisfaction).
Dress A: 6% conversion, 4% returns; Dress B: 1.2% and 22%.
Returns: 60% sizing, 25% material, 15% colour; promote the efficient product.
Effective revenue = gross sales − return costs.
WEEK5 · TO PI C8 · RA NKI NG A ND SE GME NTI NG
  - **8.** Ranking and Segmenting Products
PA RT D · TO PI C8OF8 · SE RV ES LE A RNI NG O BJ EC TI VE4
IN ONE LINE
A catalogue never performs uniformly: segment products on sales and quality thresholds, then give each
segment its own strategy.
Why T his Matters
With thousands of items, Tony cannot manage every product page individually; he and Sasha need a systematic way
to group inventory and focus marketing budget and warehouse space where they matter most. Take a store of 500
products earning $1 million a month. It is tempting to see a uniform engine, but just 40 products, 8% of the catalogue,
generate half of the revenue ($500,000): the Pareto principle. At the other end about 100 products contribute almost
nothing, yet they take premium homepage space, marketing and photography budgets and warehouse shelves.
Homepage space, promotional budget and logistics capacity are finite, so treating all products equally wastes
resources on laggards and starves the champions.
Four Segments and T heir Mandates
Sales alone are not enough: a high-sales product with a very high return rate is an operational liability. So plot sales
(scale) against quality and sustainability (conversion rate, or one minus the return rate), set thresholds and divide the
space into segments:
Segment                         Profile                                                  Strategic mandate
Stars                           High sales, high conversion, exceptionally low returns   Aggressive promotion, guaranteed
inventory, prime homepage placement
Steady sellers                  The reliable backbone: consistent moderate to good       Optimise and maintain to protect steady
sales, acceptable returns                                cash flow
Underperformers                 Low sales, poor conversion or excessive returns          Diagnose: salvage through pricing or
presentation, or remove
New or unproven                 Fewer than 30 transactions: data too volatile to judge   Monitor quietly, without premature
interference
Worked Example: T welve Laptops
A lead merchandiser has 90 days of data on 12 laptop models and sets three thresholds from the category's history:
high sales means at least 200 units, a good conversion rate at least 7% and an acceptable return rate 5% or less;
fewer than 30 transactions means new.
WEEK5 · TO PI C8 · RA NKI NG A ND SE GME NTI NG
THETWE LV E LA PT O PS ONTHESEGMEN TAT IONG RI D
12 laptops, last 90 days: thresholds 200 units, 7% conversion, 5% returns
Steady sellers                                        Stars
quality:
conversion,                       H                                            ABFK                 4 of 12 laptops
returns                                                                                        (33%) earn about
70% of revenue
Underperformers                                 Not yet classified
CDGIL                                               —
sales volume: lower → higher
New or unproven (fewer than 30 transactions): laptops E and J
Figure 8.1 Laptop H is a steady seller with solid sales but moderate conversion; E and J are too new to classify.
Four stars (A, B, F, K) are 33% of the catalogue but earn about 70% of category revenue, so resources should protect
them. The plan: maximise star inventory and place them at the top of the category page; maintain the steady seller (H);
diagnose, rather than delete, the five underperformers (C, D, G, I, L). Laptop L has an 18% return rate, signalling a
product-quality defect; Laptop D has 200 units of sales but only a 5% conversion rate, so its page needs better
photography or a pricing adjustment. Segmentation is a dynamic loop: seasonality, trends and your own interventions
change performance, so re-segment every quarter to see whether an underperformer has become a steady seller or a
star is starting to decline.
◈ KEYI DE A
A small fraction of products generates most revenue, and each segment needs a tailored strategy. Diagnose root
causes before removing lagging products.
⚠ CO MMO NPITF ALL
Treating all products equally, or ranking on sales alone.
◎ E XAM POI NT ER
State the thresholds, classify every product, then give each segment its action.
◍ INP RAC TICE
Of 500 products, 40 earned half the revenue while about 100 earned almost none: segmentation shows where to
spend.
QUICKREC AP · TOPIC8
Pareto: 40 of 500 products (8%) earn $500,000 of $1 million.
Segments: stars, steady sellers, underperformers, new or unproven (under 30 transactions).
Thresholds: 200 units, 7% conversion, 5% returns.
Laptops: A, B, F, K stars; H steady; C, D, G, I, L underperformers; E, J new.
Re-segment quarterly: performance changes.
WEEK5 · CO NSO LI D ATI ON
Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO            What you should now be able to do                                                                             Where it was covered
  - **1.** Analyse product detail page performance to identify improvement                                               Topics 1–2 · Figs 1.1, 1.2, 2.1
opportunities
  - **2.** Measure product engagement and build an engagement score                                                      Topics 3–4 · Figs 3.1, 4.1
  - **3.** Analyse the path from search to product interaction to find discovery gaps                                    Topics 5–6 · Figs 5.1, 6.1
  - **4.** Define, rank and segment products using performance KPIs                                                      Topics 7–8 · Figs 7.1, 8.1
What a Single Product Page Can Now Tell You
You learned to read a product detail page's performance properly: the headphone example, with huge traffic but a
weak add-to-cart rate, is a real problem hiding behind an impressive view count. You learned to measure engagement,
and how wishlist saves on a new product can be an early signal of real demand that shows up before the sales
numbers catch up. You learned to trace the path from search to purchase: the stationery retailer had hundreds of
monthly searches returning zero results, a gap in its own catalogue that sat invisible until someone checked. And you
learned to rank and segment products, telling a genuine star from a steady seller, and both from an underperformer
quietly dragging down the average. Now you can look at any product on any website and ask sharp questions: is this
page doing its job, and is engagement telling a different story from sales?
THEMODU LE AT AG LA NCE
Week 5 · Product Analytics
A · Product Detail Page                          B · Engagement                     C · Search to Product                    D · Product KPIs
Topics 1 and 2 Topics 3 and 4 Topics 5 and 6 Topics 7 and 8
Views, bounce, add-to-cart;                Wishlists, reviews, repeat views;     Zero-result and low-conversion           Sales, conversion, returns;
peer audit of four pillars                 weighted engagement score            queries; rank against outcome              stars, steady sellers,
exposure or persuasion?                         leading, not lagging                 fix without new stock                 underperformers, new
“This product is not selling well” stops being a feeling and becomes something you can diagnose
Read each product on several metrics together: any single number tells an incomplete story
Figure M1 How the four lessons connect: from one page to the whole catalogue.
WEEK5 · CO NSO LI D ATI ON
Glossary and Self-Check
Term                                   Definition                                                                       Topic
Add-to-cart rate                       Unique add-to-cart actions ÷ page views × 100: the purest signal of a page's     1
persuasive power
Alignment gap                          The absolute difference between a product's current rank and its rank by         6
conversion
Bounce rate                            Visitors who leave after viewing only the page ÷ total visitors × 100            1
Contribution-adjusted                  Gross sales less the direct costs of returns, giving an effective revenue        7
profitability
Conversion rate                        Purchases ÷ total unique viewers × 100                                           7
Credibility gap                        High interest but few reviews: customers hesitate for lack of social proof       3
Engagement score                       A weighted linear combination of behavioural signals, giving one ranking value   4
per product
Engagement signals                     Non-transactional interactions: wishlist saves, reviews, repeat views, time on   3
page
Term                                   Definition                                                                       Topic
Engagement-to-sales ratio              (Wishlist saves + reviews + repeat views) ÷ orders                               3
Exposure failure                       A page that persuades well but is practically invisible: it needs traffic        1
Hidden gem                             A page with few views and a high add-to-cart rate: it needs marketing exposure   1
Lagging indicator                      A metric, such as sales, that confirms outcomes already occurred                 3
Leading indicator                      A metric, such as engagement, that points towards future outcomes                3
Opportunity window                     The gap between the engagement peak and the sales spike (seven days for the      3
serum)
Page views                             A cumulative count of total page impressions: reach                              1
Pareto principle                       A small fraction of products generates most of the revenue                       8
WEEK5 · CO NSO LI D ATI ON
Term                                   Definition                                                                             Topic
PDP performance quadrant               Views against add-to-cart rate, dividing pages into stars, hidden gems, problem        1
pages and low priority
Persuasion failure                     A page that attracts traffic but fails to convince visitors to buy                     1
Product segmentation                   Classifying products into stars, steady sellers, underperformers and new or            8
unproven
Return rate                            Returned units ÷ units sold × 100: a proxy for satisfaction and expectation            7
alignment
Search abandonment rate                The share of searches where results are viewed but no product is clicked               5
Synonym mapping                        Tagging products with the customer's words so search can match them                    5
Vocabulary gap                         The difference between how customers describe products and how the                     5
catalogue tags them
Zero-result search                     A query that returns nothing: raw, unmet demand                                        5

### Self-Check
Ungraded practice. Answer from memory first, then check.
Q1 Model A has 8,000 views and a 1.2% add-to-cart rate; Model B has 2,000 views and 4.5%. Find the cart additions and
name each page's problem.
96 and 90. A is a persuasion failure: it attracts traffic but does not convince, so marketing spend is wasted. B is an exposure
failure: it persuades well but few see it, so it needs traffic. The same outcome needs opposite fixes.
Q2 Of 5,000 visitors, 55% bounce. Of the rest, 2.1% add to cart. How many cart additions? What does a page with 4,000
views, a 68% bounce rate and a 1.1% add-to-cart rate usually indicate?
About 47. The bounce loses 2,750, leaving 2,250 sessions, and 2,250 × 0.021 ≈ 47. A high bounce with low conversion usually points
to traffic quality or messaging misalignment (the campaign or hero message does not match the visitors), not to bad page design.
Q3 Five blenders convert at 8% and one at 2.6%. Find the absolute and relative gap. After four lifestyle photos it converts
at 7.8%: what is the relative gain?
5.4 points; 67.5%; +200%. 8 − 2.6 = 5.4 and 5.4 ÷ 8 = 67.5%. The gain is (7.8 − 2.6) ÷ 2.6 = 200%. The fix targeted the largest gap, the
visual one, at minimal effort.
Q4 A serum has 28 orders, 340 wishlist saves, 12 reviews and 90 repeat views. Find the engagement-to-sales ratio and the
likely bottleneck.
About 15.8 to 1; a credibility gap. (340 + 12 + 90) ÷ 28 = 442 ÷ 28 ≈ 15.8. Strong wishlist and repeat-view volume with few reviews
suggests customers are interested but lack social proof, so move it to the homepage and ask buyers for reviews rather than
cutting the price.
Q5 With weights 1 (wishlist), 3 (review) and 2 (repeat visit), score A (10, 1, 3), B (4, 4, 2) and C (6, 2, 9) and rank them.
A = 19, B = 20, C = 30; rank C, B, A. A: 10 + 3 + 6. B: 4 + 12 + 4. C: 6 + 6 + 18. Deeper engagement outweighs raw popularity, and the
weights need a quarterly audit.
WEEK5 · CO NSO LI D ATI ON
Q6 A query for "running shoes for flat feet" gets 180 searches, 42 results and an 8% conversion rate against 18% sitewide.
Diagnose it and say what "left-handed scissors" with 400 zero-result searches tells you.
A tagging and ranking mismatch; a true inventory gap. The stability shoes were tagged "over pronation", not "flat feet", and ranked
below popular neutral shoes. Add synonyms, rank category plus attribute first and update thumbnails: conversion rose to 15%. The
scissors query is behavioural proof of demand for something not stocked: a small range returned 22% conversion and $18,000 in
month one.
Q7 The fourth-ranked running shoe has the best conversion (11%). Find the alignment gap, and the clicks and conversions
at the top rank (70% click-through, 5,000 searches).
Gap 3; 3,500 clicks; 385 conversions. The gap is 4 − 1 = 3. At the top: 0.70 × 5,000 = 3,500 clicks and 3,500 × 0.11 = 385. The video
states a lift of 315 purchases a week, 5.5 times the current figure.
Q8 Product X: ₹5 lakh revenue, 8% conversion, 3% returns. Product Y: ₹6 lakh, 3% and 8%. Which gets a one-lakh marketing
budget, and why?
Product X. Promoting Y feeds an inefficient machine: much of the budget goes to non-converting traffic and returns eat the margin.
A small traffic increase to X gives a higher, profitable sales lift with minimal return overhead.
Q9 With thresholds of 200 units, 7% conversion and 5% returns, and fewer than 30 transactions meaning new, classify
Laptop L (18% returns) and a product with 20 transactions. What action for each segment?
An underperformer; a new product. L's return rate signals a quality defect: diagnose it, do not simply delete. The 20-transaction
product is too volatile to judge: monitor it quietly. Stars get inventory and top placement; steady sellers are maintained;
underperformers are diagnosed.
Q10 In a 500-product catalogue earning $1 million a month, 40 products earn $500,000. What principle is this, and why
does it matter for resources?
The Pareto principle: 8% of the products earn 50% of revenue. Homepage space, promotional budgets and logistics capacity are
finite, so treating all products equally wastes them on laggards and starves the stars. Segment every quarter, because
performance changes.
