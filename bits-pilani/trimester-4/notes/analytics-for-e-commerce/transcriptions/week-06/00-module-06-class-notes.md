# Module 6: Merchandising Intelligence

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Merchandising Ef f ectiveness Metrics
  - **1.** Measuring placement performance
  - **2.** Attributing sales to merchandising
- **Part B.** Lesson 2 · Digital Shelf Optimisation
  - **3.** What is the digital shelf?
  - **4.** Benchmarking the digital shelf
- **Part C.** Lesson 3 · Category Perf ormance Analysis
  - **5.** Category-level KPIs
  - **6.** Comparing categories and seasonality
- **Part D.** Lesson 4 · Product Portf olio Analysis
  - **7.** Segmenting the product portfolio
  - **8.** Pruning and expanding the portfolio
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK6 · F RO NT M ATTE R
This module explores how analytics informs merchandising and assortment decisions. Learners measure
merchandising effectiveness, evaluate digital shelf presence and analyse category and portfolio performance to
guide assortment strategy. Its recurring lesson is that a click is not a sale. An electronics retailer features a new
smartwatch on its home page and sales jump 30%, until someone checks overall category revenue and finds it barely
moved: the banner redirected which watch people bought, it created no new demand. On the digital shelf, two nearly
identical phone chargers sit side by side, one with a clean photo and a visible rating and one without either, and the
gap in clicks has almost nothing to do with the charger. At category level, a rainwear brand's revenue seems to
collapse from July to September, until the same months a year earlier show the same seasonal pattern. The module
ends with the whole portfolio: the hero products and the long tail of everything else. The payoff is to stop mistaking a
redirected click for real growth, and a normal season for a crisis.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Measure merchandising effectiveness and attribute sales to placements.
  - **2.** Evaluate and benchmark digital shelf presence.
  - **3.** Analyse category-level performance, including seasonality.
  - **4.** Segment the product portfolio to guide assortment decisions.
Topic Map
Topic        What it covers                                                                              Lesson   Serves
  - **1.** Click-through rate; normalising for exposure; baselines for each placement; the             1        LO 1
supermarket eye-level analogy
  - **2.** Cannibalisation; before-and-after against A/B tests; incremental lift; holdout groups;      1        LO 1
business significance
  - **3.** The five-part product card; the two-to-three-second window; the audit checklist;            2        LO 2
automated monitoring
  - **4.** Rank, reviews, price positioning and share of search; the review gap; a realistic closing   2        LO 2
plan
  - **5.** Disaggregating a headline; revenue, growth, conversion, AOV and penetration; allocating     3        LO 3
a budget
  - **6.** Same period last year; the Indian retail calendar; planning ahead; seasonal                 3        LO 3
decomposition
  - **7.** Pareto concentration; heroes, long tail, seasonal and candidates; budget and supply         4        LO 4
chain by segment
  - **8.** Pruning scorecard; gap priority score; the balance matrix; the quarterly cycle              4        LO 4
WEEK6 · F RO NT M ATTE R
Beyond the Videos
Activity                               What it involves                                                                Time
Practice quizzes                       One after each of the four lessons, based on the lesson content                 —
Reading 1                              To be provided                                                                  —
Reference                              Judah Phillips, Ecommerce Analytics, Ch. 10 (Analyzing Products and             —
Orders)
Graded quiz                            Based on Weeks 4 to 6                                                           30 mins
Experiential learning lab              Compare merchandising performance across product categories                     60 mins
Discussion prompt                      Listed in the COD without a title                                               —
Live session                           Merchandising decisions driven by analytics; digital shelf optimisation         60 mins
discussion
Key Terms and Formulas at a Glance
Skim these before your first read; they carry most of the module's vocabulary.
Im pressio ns                                                             Click-t hro ugh rat e
How many times a placement was shown.                                     Clicks as a share of impressions.
Placem ent baseline                                                       Cannibalisat io n
A placement's own historical CTR.                                         Gains taken from related products.
Increm ent al lif t                                                       Ho ldo ut gro up
The extra sales caused by a placement.                                    A permanent 5–10% control group.
Digit al shelf                                                            Share o f search
Search results and category pages.                                        Top-five presence across key terms.
Share o f vo ice                                                          Cat ego ry penet rat io n
Share of the advertising conversation.                                    Active customers who bought the category.
Average o rder value                                                      Sam e perio d last year
Category revenue per order.                                               The fair seasonal comparison.
Seaso nal deco m po sit io n                                              Hero pro duct s
Trend, seasonal pattern and noise.                                        A small elite earning most revenue.
Lo ng t ail                                                               Gap prio rit y sco re
Many modest sellers: breadth of choice.                                   Search volume × (1 − fulfilment rate).
WEEK6 · F RO NT M ATTE R
The Formulas Worth Memorising
Metric                             Formula                                                    Worked instance
Click-through rate                 clicks ÷ impressions × 100                                 408 ÷ 8,000 = 5.1%
Incremental lift                   (group A − group B) ÷ group B                              (200 − 195) ÷ 195 = 2.56%
Share of search                    terms with a top-five rank ÷ relevant terms × 100          3 of 8 = 37.5%
Category penetration               unique category buyers ÷ active customers × 100            skincare: 40%
Average order value                category revenue ÷ category orders                         supplements: $125
Seasonal check                     this period against the same period last year              $80k against $75k: +6.7%
Revenue contribution               SKU revenue ÷ portfolio revenue; cumulate                  25 of 800 SKUs: 55%
Gap priority score                 search volume × (1 − fulfilment rate)                      2,400 searches, nothing fulfilled
5.1%                                  87%                              86×                                    55%
click-through rate of the             of the smartwatch's 30%          the review-volume                      of revenue earned by just 25
recommendation carousel,              sales gain was redirected        advantage of the market                of 800 products: the hero
against 1.8% for the home             demand, not new buyers           leader: 5,200 against 60               segment
page banner
WEEK6 · TO PI C1 · PLA CEME NT PE RF O RM A NC E
P AR TA · L ES SON1 · M ER C HAND ISI NG EFFEC TI VENES SM ET RICS
Measuring Placement Performance
Topic 1 of 8 · Serves learning objective 1
IN ONE LINE
Raw clicks reward exposure, not effectiveness: divide by impressions to get the click-through rate, then judge
each placement against its own baseline.
Why T his Matters
At Apex Athletics a premium smart yoga mat gets vastly different attention depending on where shoppers meet it. The
data show a troubling pattern: the highest-visibility placement drives fewer engaged interactions per viewer than the
personalised recommendation slot. Raw engagement numbers are not enough; the team must normalise metrics
against the exposure each placement receives.
Imagine a premium accent chair with the same price, the same photo and the same description in three places on the
store. At first glance the home page banner looks best because it drove more clicks, but raw volume ignores a critical
variable: how many people actually saw each placement. If one placement is shown to 50,000 people and another to
8,000, clicks alone cannot judge them. We need a metric that measures the quality of engagement relative to reach.
Click-T hrough Rate
The click-through rate (CTR) divides the total clicks on a placement by its total impressions and multiplies by 100. It
answers: of every 100 people who saw this placement, how many clicked it? It isolates the placement's true ability to
capture attention, independent of the traffic routed to it.
CTR = clicks ÷ impressions × 100
applied to the furniture store's three placements below
C LI C K- TH RO UGH RAT ES FO RTH RE E PLA CEMENTS
Three placements for one chair: raw clicks against click-through rate
Home page banner
1.8%
900 clicks · 50,000 impressions
Category top slot
3.4%
408 clicks · 12,000 impressions
“Recommended for you” carousel
5.1%
408 clicks · 8,000 impressions
The carousel is nearly three times as effective per viewer as the banner (5.1 ÷ 1.8 ≈ 2.8), despite fewer raw clicks
Figure 1.1 900 ÷ 50,000 = 1.8%; 408 ÷ 12,000 = 3.4%; 408 ÷ 8,000 = 5.1%. (The video first describes the banner as 500 clicks; its worked
calculation uses 900.)
WEEK6 · TO PI C1 · PLA CEME NT PE RF O RM A NC E
Fair Comparison and Baselines
The misconception is that the placement with the most clicks is the best. In a simpler scenario the banner had 500
clicks and the category top slot only 300; but the category page has a 6% rate against the home page's 1%, so it is six
times more efficient. Even so, a click-through rate cannot be compared naively across placements: a home page
banner reaches a broad, low-intent audience, while a category page reaches shoppers already browsing for furniture.
So compare each placement against its own historical baseline.
Placement                          Historical baseline   Test result        Verdict
Home page banner                   1.2%                  1.8%               An uplift
Category top slot                  4%                    3.4%               A decline, despite the higher raw rate
The idea has roots in physical retail: supermarkets know that eye level is buy level, and brands pay a premium for
middle-shelf space because it drives higher sales velocity than bottom shelves for the same product. The home page
banner and category top slot are the premium shelves of digital commerce, and CTR measures this real estate just as
retailers measure sales velocity per shelf foot. The unified framework: (1) calculate CTR to normalise engagement;
(2) compare it with historical baselines to allow for audience intent; (3) cross-reference it with conversion rates, so
clicks turn into purchases; (4) balance these against placement cost and inventory levels.
◈ KEYI DE A
Normalising for reach enables a fair comparison of merchandising efficiency; CTR isolates a placement's true ability
to capture attention.
⚠ CO MMO NPITF ALL
Awarding the trophy to the placement with the most raw clicks, or comparing rates across placements without
baselines.
◎ E XAM POI NT ER
Compute CTR for each placement, rank them, then compare each with its own baseline before concluding.
◍ INP RAC TICE
The carousel's 5.1% is nearly three times the banner's 1.8%, although the banner collected more clicks.
QUICKREC AP · TOPIC1
CTR = clicks ÷ impressions × 100; raw clicks ignore exposure.
Banner 1.8%, category slot 3.4%, carousel 5.1%.
Compare with each placement's baseline: 1.8% against 1.2% is an uplift; 3.4% against 4% is a decline.
Then check conversion, cost and inventory.
W E E K 6 · TO PI C 2 · ATTRI BU TI NG SA LE S
  - **2.** Attributing Sales to Merchandising
PA RT A · TO PI C2OF8 · SE RV ES LE A RNI NG O BJ EC TI VE1
IN ONE LINE
A sales spike during a promotion is not proof the promotion caused it: use a simultaneous control, check the
whole category for cannibalisation and judge the lift against its cost.
Why T his Matters
A surge in smartwatch sales looks like a win for Alex's new promotional layout, but Maya's dashboard shows
neighbouring fitness trackers plummeting. The featured watch sells 30% more over two weeks and the team credits
the banner, yet a rise during a promotion does not prove the promotion caused it: correlation is not causation. A
category reality check shows the whole category grew only 4%, so the surge was not new customers.
The reason is cannibalisation: 87% of the gain came from customers switching from traditional watches or fitness
trackers on the same site (the new share is 4 ÷ 30, about 13%). The banner shifted the sales mix without growing the
business. Clicks and page views are vanity metrics: focus on purchase-level attribution.
NEWDEMANDOR RE DI RE CTEDDEMAND ?
How much of the lift is genuinely new demand?
Smartwatch banner
+30% for the featured watch; category +4%                  new                                       87% redirected
Espresso machine A/B test
+2.56% for the machine; category +1%                                   new                                   about 60% redirected
new share = category growth ÷ product growth: 4 ÷ 30 ≈ 13% and 1 ÷ 2.56 ≈ 39%
Clicks and page views are vanity metrics; only purchases that would not otherwise have happened count
Figure 2.1 The new share is the category's growth divided by the featured product's growth.
Bef ore and Af ter Against an A/B T est
Comparing May (before the placement) with June (after) is unreliable: seasons, holidays, campaigns and competitors
all change between the periods. The remedy is a simultaneous A/B test: randomly split visitors, in the same period,
into group A (the featured group, which sees the banner) and group B (the control group, which does not), so external
variables are held constant. The incremental lift is:
lift = (sales of group A − sales of group B) ÷ sales of group B
group B is the baseline, so the percentage is attributable to the placement
Before and after is easy but conflates variables; an A/B test needs set-up to randomise traffic but isolates causation
and detects cannibalisation: simultaneous control is the gold standard.
W E E K 6 · TO PI C 2 · ATTRI BU TI NG SA LE S
Worked Example: An Espresso Machine
Step        Action                                  Working
  - **1.** Run a two-week 50/50 test               Group A (featured) averages 200 units a day; group B (control) 195
  - **2.** Compute the lift                        (200 − 195) ÷ 195 ≈ 2.56% a day
  - **3.** Check the category                      The whole coffee appliance category (including alternative makers and
accessories) grew only 1%
  - **4.** Subtract cannibalisation                About 60% of the machine's gain was taken from other coffee appliances;
only about 40% (1 ÷ 2.56) is genuinely new
Holdout Groups and Business Signif icance
For long-term merchandising, retailers use a holdout group: a small permanent control group, typically 5 to 10% of
visitors, who never see featured placements. Comparing the 90% who do with the 10% holdout over several months
gives a rigorous measure of incremental value, free of seasonal fluctuation. And statistical significance is not
business significance: a 2.56% lift may be real, but with thin margins or constant design costs it may not justify the
cost. The framework: ignore vanity metrics; use simultaneous A/B tests; check the category and subtract
cannibalisation; weigh the lift against the investment.
◈ KEYI DE A
Promotions often redirect existing demand rather than generate new buyers: evaluate total category volume, use
randomised control groups and weigh a proven lift against the cost of keeping it.
⚠ CO MMO NPITF ALL
Crediting a banner without a control or a category check.
◎ E XAM POI NT ER
Compute (A − B) ÷ B, the category growth and the cannibalised share.
◍ INP RAC TICE
The smartwatch banner's 30% jump against a 4% category rise showed redirected demand.
QUICKREC AP · TOPIC2
Smartwatch +30%, category +4%: 87% cannibalised.
Before and after is confounded; use a simultaneous A/B test.
Lift = (A − B) ÷ B: (200 − 195) ÷ 195 ≈ 2.56%; about 60% of it cannibalised.
Holdout: a permanent 5–10% control group.
Statistically significant is not necessarily worth the cost.
WEEK6 · TO PI C3 · THE DIGI TA L SHE LF
P AR TB · L ES SON2 · DIGIT AL S HEL FOPTIMIS AT ION
What Is the Digital Shelf?
Topic 3 of 8 · Serves learning objective 2
IN ONE LINE
Search results and category pages are the digital shelf, where five components of a product card decide a sale
within two to three seconds, before the detail page is ever opened.
Why T his Matters
Even premium hardware can fail if its online presentation is flawed: Maya notes a blurry primary image and a
confusing title on a new heart rate monitor, and shoppers stroll past it. Imagine two identical products at the same
price where one outsells the other ten to one: most buyers never looked at the alternative, because the decision was
made at first contact. In physical retail brands fight over eye-level shelves and end caps; online, search results and
category pages play the same role, the digital shelf. A poorly presented product is functionally invisible.
Shoppers scrolling results work within a first-impression window of just 2 to 3 seconds per product card: if the card
does not communicate value at once, they scroll past. Early listings were static database entries; as marketplaces
matured in the 2010s, brands realised that digital merchandising needed physical-store rigour.
T he Anatomy of a Product Card
FI VECOM PO NENTSWO RKI NGASONESYSTEM
1 · Primary image
about 60% of the card:
First-impression window:
instant recognition on a
clutter-free neutral background
2 to 3 seconds per card
primary image                      Charger A (all five right):
80% of the clicks
2 · Title                                                                                 3 · Rating and review count
brand, function, key specs:                                                               instant social proof
searchable, not a slogan
★★★★½ 4.6           $39.99      In stock      4 · Price: transparent, comparable
5 · Stock status: availability and urgency
Any failing element compromises the whole card's conversion potential
Figure 3.1 A standard product card; the proportions are schematic.
Component                            Role
Primary image                        About 60% of the card: instant recognition; clutter-free on a neutral background
Title                                A precise, searchable string of brand, function and key specifications, not a slogan
Rating and review count              Instant social proof; less purchase anxiety
Price                                Transparent and clearly formatted
Stock status                         Signals availability and can trigger urgency
WEEK6 · TO PI C3 · THE DIGI TA L SHE LF
The Digital Shelf Audit Checklist asks a binary question of each element (clutter-free image? key specifications in the
title? rating visible? pricing clear? stock explicit?). If any fails, the whole card's conversion potential is compromised.
Worked Examples
Case                               What happens
Two phone chargers at              Charger A has a clean white-background shot, a title giving the 65-watt capacity and three ports,
$39.99                             a 4.6-star rating and a clear in-stock indicator. Charger B has a cluttered lifestyle photo, a vague
title, no rating and unmarked stock, which takes too much effort to decode. Charger A captures
80% of the clicks
A premium ceramic                  Excellent reviews, yet outsold by a lower-rated competitor. The audit finds a confusing lifestyle
cookware set                       shot and an emotional title; a clean product layout and a title specifying a ten-piece oven-safe
set recover market share
Large brands cannot audit manually: automated monitoring scrapes marketplaces every few hours and flags a
vanished image or a competitor's price drop at once.
◈ KEYI DE A
Image, title, rating, price and stock operate as an integrated unit: a failure in any one compromises overall
conversion.
⚠ CO MMO NPITF ALL
Writing titles as slogans or using a confusing photo.
◎ E XAM POI NT ER
Run the binary checklist on all five components.
◍ INP RAC TICE
Charger A won 80% of the clicks at the same price, purely on card quality.
QUICKREC AP · TOPIC3
The digital shelf is search results and category pages; the window is 2 to 3 seconds.
Five components: image (about 60%), title, rating, price, stock.
The audit checklist is binary; one failing element compromises the card.
Automated scraping monitors the shelf at scale.
W E E K 6 · TO PI C 4 · BE NC HM A RKI NG THE SHE LF
  - **4.** Benchmarking the Digital Shelf
PA RT B · TO PI C4OF8 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
Compare your listing with competitors on rank, reviews, price positioning and share of search, then close the gap
you can actually close.
Why T his Matters
A superior Apex product is buried at rank seven beneath competitors with thousands of reviews. Online the search
results page is your shelf, and visibility falls off a cliff: position one captures about 30 to 40% of search clicks and
position seven 5 to 10%. The video calls this a 6 to 8 fold loss; the ranges give 3 to 8 times. Digital shelf benchmarking
is the systematic measurement of your listings against direct competitors in the same search results, across four
dimensions: rank position, review volume and rating, price positioning and share of search.
Worked Example: A Vitamin C Serum
Dimension                       Your serum                  Brand A                       Reading
Rank                            Position 7                  Position 1                    Six places behind
Reviews                         60, 4.8 stars               over 5,200, 4.7               An 86-fold advantage in volume (5,200 ÷ 60 ≈ 86.7)
stars                         despite a slightly lower rating: massive social proof for
customers and the ranking algorithm
Price positioning               Static ₹899, no             A dynamic                     A presentation gap, not necessarily a quality gap: visual
discount shown              discount with a               urgency and perceived value
savings badge
Share of search                 Top five for 3 of           7 of 8: 87.5%                 Their visibility is resilient across the search journey
8 terms: 37.5%
Share of search = relevant search terms where you appear in the top five ÷ total relevant terms × 100 (eight key terms
such as "brightening serum" and "face serum"). The diagnosis: review volume is the primary gap, driving Brand A's
rank and share of search; price presentation is a secondary, highly fixable gap. Separating the variables avoids
copying everything the competitor does and shows which lever yields the highest return. (The transcript garbles Brand
A's original price as "₹299, now ₹749".)
THEC LI CKC LI FF ANDTHESE RU M BE NCHMA RK
Share of search clicks by rank                                               Vitamin C serum against Brand A
yours                 Brand A
Rank 1                                                    30–40%
Reviews                      60 · 4.8★             5,200+ · 4.7★
Rank 7                  5–10%
Search share               3 of 8 = 37.5%          7 of 8 = 87.5%
a drop of six places loses 3 to 8 times the traffic            Price                        static ₹899          discount badge
(the video says 6 to 8)
primary gap: review volume (86 times); secondary: price presentation
Rank, reviews, price positioning and share of search: find the lever that returns most
Figure 4.1 The shaded part of each rank bar is the range of the video's estimate.
W E E K 6 · TO PI C 4 · BE NC HM A RKI NG THE SHE LF
A Realistic Plan, and T wo Distinctions
Thousands of reviews cannot appear overnight, but a six-month target is realistic: 60 to 300 reviews, through
automated emails to past buyers (20 to 40 a month) and post-purchase QR codes on packaging (10 to 20 a month),
plus a quick win: change the static ₹899 to a limited-time deal format. Review volume is an algorithmic visibility signal,
not a measure of quality (the 4.8 rating proves the product is excellent), so do not buy fake reviews or slash prices.
Share of search also differs from share of voice, the share of the advertising conversation, which is passive,
expensive and media-driven; share of search shows how often you appear when customers are actively seeking to
buy. Competitors keep adjusting prices and accumulating reviews, so benchmark quarterly.
◈ KEYI DE A
Higher positions capture most traffic, review counts strongly influence ranking and clear discounts lift conversion:
close the gaps within your resource constraints.
⚠ CO MMO NPITF ALL
Copying every tactic of the market leader, buying reviews or cutting prices unsustainably.
◎ E XAM POI NT ER
Record the rank gap, the review ratio, the price presentation and the share of search, then name the primary and
secondary gaps.
◍ INP RAC TICE
The serum's plan: 60 to 300 reviews in six months plus a deal-format price.
QUICKREC AP · TOPIC4
Rank 1 takes 30–40% of clicks; rank 7 takes 5–10%.
Four dimensions: rank, reviews, price positioning, share of search.
Serum: 60 against 5,200 reviews (86×); share of search 37.5% against 87.5%.
Reviews are the primary gap; price presentation is the quick win.
Share of search is active and high intent; share of voice is passive and costly. Benchmark quarterly.
WEEK6 · TO PI C5 · C ATE GO RY-LE VE L KPI S
P AR TC · L ES SON3 · C AT EG ORYP ER FO RM ANC E ANAL YSIS
Category-Level KPIs
Topic 5 of 8 · Serves learning objective 3
IN ONE LINE
A healthy headline growth rate can mask product-level failure: disaggregate the category, then read revenue,
growth, conversion, order value and penetration as one system.
Why T his Matters
In the strength-training department a single viral kettlebell hides a severe decline in the core smart dumbbell line. A
home and kitchen category reports 18% year-over-year growth, which suggests the strategy is working, but an
aggregate without decomposition is dangerous: a category is a portfolio. Disaggregated, three core legacy lines have
each fallen 20% (−$320,000 in total), while new lines D and E, launched from zero, generated $600,000 and $520,000:
a $1.12 million influx that masked the crisis.
THENETCHANGEHIDESTHEDEC LI NE
Home and kitchen: an 18% headline hides a collapse in the core lines ($ thousands)
+520                          +800
+600
-320
Legacy lines A, B, C                  New line D                   New line E                    Net change
the core lines lost 20% each ($320k in total) while two launches added $1.12M
aggregates without decomposition are dangerous: disaggregate the category
Figure 5.1 The net change of +$800,000 is computed here. The video's totals do not fully reconcile ($1.8 million with 18% growth would
imply far less); see the QA notes.
T he Core KPIs
Category analysis is the strategic middle layer between SKUs (overwhelming) and the whole company (too broad), like
a grocery aisle manager.
KPI                                     Definition                                                                      What it shows
Category revenue                        The sum of price × quantity sold across the category                            Size
Growth rate                             Percentage change in revenue against a prior period                             Trajectory
Category conversion rate                Unique category visitors who purchase                                           Merchandising quality
Average order value                     Total category revenue ÷ total category orders                                  Spend per transaction
Category penetration                    Unique category buyers ÷ total unique active customers × 100                    A broad base or a small loyal
group?
WEEK6 · TO PI C5 · C ATE GO RY-LE VE L KPI S
Worked Example: Skincare Against Supplements
An executive splits an expansion budget between two departments that both earn $500,000 a year; the KPI profiles
differ.
Skincare                                              Supplements
Growth rate                        12%                                                   8%
Conversion rate                    8%                                                    3%
Average order value                $65                                                   $125
Penetration                        40%: broad but shallow appeal                         10%: narrow but committed
Growth strategy                    Penetration is already 40%: optimise conversion. 8%   Expand penetration: 10% to 15%
to 10% yields $13,000                                 unlocks $62,500
The two incremental figures are the video's; they imply about 200 extra orders at $65 and 500 at $125, which the video
does not state.
◈ KEYI DE A
Headline revenue increases can conceal severe losses; categories with identical revenue can need entirely different
investments.
⚠ CO MMO NPITF ALL
Judging a category by aggregate growth alone.
◎ E XAM POI NT ER
Disaggregate, then read all five KPIs together.
◍ INP RAC TICE
Same revenue, opposite plays.
QUICKREC AP · TOPIC5
An 18% headline hid three legacy lines down 20% (−$320,000) behind two launches (+$1.12 million).
KPIs: revenue, growth, conversion, average order value, penetration.
Skincare: 8% conversion, $65, 40% penetration. Supplements: 3%, $125, 10%.
Allocate by structural leverage, not by revenue alone.
W E E K 6 · TO PI C 6 · SE A SO NA LI TY
  - **6.** Comparing Categories and Seasonality
PA RT C · TO PI C6OF8 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
Compare a period with the same period last year, not with the month before, so that a predictable seasonal swing
is not mistaken for a business failure.
Why T his Matters
A sudden 70% drop in monthly running gear sales appears on Alex's dashboard. Maya overlays the same period from
the previous three years and finds an identical seasonal pattern: July's revenue aligns year over year and the
September decline mirrors it, so the category is performing predictably. In a rainwear category, July revenue is
$100,000 and September collapses to $30,000, which looks like a catastrophe in isolation. But last year July was
$100,000 and September $31,000: the curves are nearly identical, a predictable recurring pattern. So compare
September with last September: $30,000 against $31,000 is stable (a 3.2% dip, though the video calls it growth),
healthy performance for the end of the monsoon season.
Why the Same Period Matters
Think of the daily temperature cycle: 6 a.m. is always colder than 2 p.m. Compare today's 6 a.m. with yesterday's 2
p.m. and you conclude the planet is freezing; compare 6 a.m. with 6 a.m. to see whether the climate is changing. Retail
seasonality is a predictable cyclic pattern tied to the calendar and driven by local factors. In India the video describes
four periods: the early months of the year, the monsoon from June to September (spikes in rainwear and outdoor
gear), the festive season of October and November dominated by Diwali (gifting and apparel peak) and a winding-
down December (the transcript garbles the first period). Not all categories behave alike: raincoats concentrate almost
all sales in the monsoon months, while socks are staples with a flat, low seasonality profile. Highly seasonal
categories demand same-period analysis; low-seasonality ones can be tracked month over month.
TW O SE A SONA LCA SE S
Rainwear: July to September                                               Winter wear: October to January
$300k
$100k $100k
$200k
$30k     $31k                                                                                          $80k
$50k
July                 Sep                                                  Oct              Nov               Dec           Jan
this year (colour) against last year (grey): the same 70% drop            January −73% on December, but +6.7% on last January ($75k)
Compare September with last September, not with August: a predictable dip is not a crisis
Figure 6.1 Grey bars are last year's values; the winter wear figures are in thousands of dollars.
W E E K 6 · TO PI C 6 · SE A SO NA LI TY
Worked Example: Winter Wear
Winter wear sells $50,000 in October, $200,000 in November and peaks at $300,000 in December, then falls to
$80,000 in January: a 73% decline (80 ÷ 300 − 1). Before panicking, check the same period last year: January sales
were $75,000, so this January is actually up 6.7% year over year. Understanding the cycle changes operations.
Procurement must happen 4 to 6 months in advance, during the low season of August and September, from same-
period forecasts; marketing should not be spread evenly but concentrated in August and September for pre-season
awareness, peaked in the festive conversion window and cut back to clearance-only in January.
For advanced planning, seasonal decomposition breaks a wavy time series into three layers: the underlying trend (is
the category genuinely growing or shrinking across years?), the seasonal pattern (the predictable annual swings) and
the residual noise (random short-term fluctuation). Stripping out season and noise reveals the true trajectory. The
framework: identify the seasonality profile and never use month-over-month for highly seasonal products; map
operations to the seasonal calendar, planning procurement 4 to 6 months ahead; and use decomposition to separate
seasonal waves from the long-term trend.
◈ KEYI DE A
A number that looks alarming alone can be normal with the right comparison: same-period-last-year metrics reveal
true performance.
⚠ CO MMO NPITF ALL
Using month-over-month drops as alarms for a highly seasonal category.
◎ E XAM POI NT ER
Compute the year-over-year change for the same month, then decompose into trend, season and noise.
◍ INP RAC TICE
Winter wear's January fell 73% on December yet rose 6.7% on last January; procurement runs 4 to 6 months ahead.
QUICKREC AP · TOPIC6
Rainwear: July $100k to September $30k, against $100k to $31k last year.
Winter wear: January $80k against $75k last year: +6.7%, not a crisis.
Procure 4 to 6 months ahead; concentrate marketing on the peaks.
Decompose into trend, seasonal pattern and noise.
WEEK6 · TO PI C7 · SE GME NTI NG THE PO RTF O LI O
P AR TD · L ES SON4 · PRODUCTPORT FO LIO ANAL YSIS
Segmenting the Product Portfolio
Topic 7 of 8 · Serves learning objective 4
IN ONE LINE
Revenue is concentrated in a few hero products, so classify the portfolio into heroes, long tail, seasonal products
and discontinuation candidates and fund each accordingly.
Why T his Matters
Spreading the marketing budget equally across hundreds of products is inefficient: Maya's analysis shows just 25
hero styles generate over half the revenue. With 800 SKUs every item looks equal, but a uniform strategy starves the
value drivers and lets weak items drain efficiency. Ranked by revenue, 25 styles generate 55% and the bottom 300
products only 8%: Pareto concentration. Two metrics measure it: an SKU's revenue contribution (its annual revenue ÷
total portfolio revenue, as a percentage) and the cumulative revenue contribution down the ranked list; plotting the
cumulative curve locates the inflection points where returns flatten.
RE VENUECONCENT RAT IONANDASEGMENTED BU DGET
800 products: where the revenue sits                                              A $500,000 marketing budget
Uniform                       $625 for each of 800 SKUs
55%                                    37%             8%
Segmented                   heroes 60%            long tail 30%   10%
25 SKUs: 55% of revenue                  bottom 300 of 800: 8%
$300,000 · $150,000 · $50,000
(the middle figure is computed: 100 − 55 − 8)
Segment profiles from the video
Hero                                     Long tail                           Seasonal                              Candidates
3–10% of SKUs                             40–60% of SKUs                     over 70% of sales                        bottom 10–20%
50–80% of revenue                         15–35% of revenue                 in four months or less                     under 2% of value
Figure 7.1 A uniform split gives each SKU $625 ($500,000 ÷ 800); the segmented split gives 25 heroes $12,000 each (computed).
T he Segments
Segment                         Profile                                                                       How to manage it
Hero products                   A small elite, typically 3 to 10% of SKUs, generating 50                      Constant inventory protection and high
to 80% of revenue                                                             marketing support
Long tail                       40 to 60% of SKUs; modest individually, 15 to 35% of                          Organic breadth; low-cost storage;
revenue together. Not low value: they provide the                             monthly or quarterly replenishment with
breadth of choice that keeps customers loyal                                  lower safety stock
Seasonal products               Over 70% of annual sales within four months or less                           Dynamic allocation that ramps up
(winter coats, holiday decorations)                                           before the window and moves to
clearance straight after
Candidates for                  The bottom 10 to 20% of products, under 2% of portfolio                       Do not remove blindly: check margins,
discontinuation                 value: slow-moving stock that consumes space                                  contribution to customer lifetime value
and whether they are essential
accessories to heroes
WEEK6 · TO PI C7 · SE GME NTI NG THE PO RTF O LI O
The long tail depends on the channel. Physical shelf space forces a focus on heroes; online, under the economics of
the infinite shelf (a concept popularised by Chris Anderson), low storage and fulfilment costs let platforms profitably
aggregate thousands of niche items, whose combined revenue can rival or exceed a few blockbusters.
Worked Example: A Footwear Brand With 800 SKUs
Rank the 800 products by revenue, compute individual and cumulative contributions and set thresholds to form three
segments (the transcript does not show the table). A uniform split of a $500,000 budget gives each product a useless
$625. Instead: 60% ($300,000) to the 25 heroes; 30% ($150,000) to the long tail; the remaining 10% to the candidates.
Segmentation must also drive the supply chain: heroes get a safety-stock strategy with a 99% service level and rapid
two-week replenishment; the long tail's slower, predictable aggregate demand is managed with monthly or quarterly
cycles; candidates go on a strict pull-only model or are run down to free warehouse capacity. Segmentation is a
dynamic snapshot: a long tail product can surge into a hero, and a mature hero declines into the long tail and
eventually into a candidate, so analyse, segment and rebalance quarterly.
◈ KEYI DE A
Treating all products equally starves the revenue drivers: capital and supply chains must match product velocity.
⚠ CO MMO NPITF ALL
Writing off the long tail as low value.
◎ E XAM POI NT ER
Rank, cumulate, set thresholds, then assign budgets.
◍ INP RAC TICE
60% of a $500,000 budget ($300,000) goes to the 25 heroes instead of $625 to every SKU.
QUICKREC AP · TOPIC7
25 of 800 SKUs earn 55% of revenue; the bottom 300 earn 8%.
Heroes, long tail, seasonal products, discontinuation candidates.
Budget 60/30/10; heroes: 99% service level and two-week replenishment.
Re-segment quarterly: products migrate.
W E E K 6 · TO PI C 8 · PRU NI NG A ND E XPA ND I NG
  - **8.** Pruning and Expanding the Portfolio
PA RT D · TO PI C8OF8 · SE RV ES LE A RNI NG O BJ EC TI VE4
IN ONE LINE
Prune weak products with a multi-metric scorecard and expand where search demand goes unmet, on a
scheduled quarterly cycle.
Why T his Matters
At Apex Athletics an oversized catalogue clutters customer attention; Maya prunes 60 underperforming yoga
accessories, and Alex redirects the freed photography budget, homepage and inventory slots towards new products
matching unfulfilled searches. A homeware retailer with 250 products believes more items mean more sales, but a
bloated assortment dilutes focus, complicates navigation and ties up capital in stagnant stock. Twelve
underperformers carry an opportunity cost: they occupy homepage slots and search space and demand photography
days, copywriting, inventory holding costs and marketing. Search logs show a demand gap: 2,400 searches for
antimicrobial kitchen towels returned zero results, explicit unsolved demand. The retailer prunes the 12 (the video says
this cuts the catalogue by 4%; 12 of 250 is 4.8%), reallocates the resources to launch eight new products including the
towels, and over two quarters revenue rises 11% with a leaner, more focused portfolio.
Scorecards and the Balance Matrix
Tool                                      How it works
Composite pruning score                   Average the percentile ranks of a product's conversion rate, profit margin, repeat purchase
rate and search volume (not sales alone, which biases against high-margin or niche items). A
product in the bottom quartile across these for two or more consecutive quarters is flagged
for pruning
Gap priority score                        Search volume × (1 − fulfilment rate), where the fulfilment rate is how often a search leads to
a successful product view or purchase. High volume with low fulfilment signals a critical
assortment gap and ranks expansion opportunities
Portfolio balance matrix                  Search volume (horizontal) and conversion rate (vertical), each split at the catalogue median:
stars (protect); niche products (steady margins); high volume, low conversion (fix or prune);
low volume, low conversion (prime pruning candidates)
THE BA LA NCEM AT RI XANDTHEQUA RT E RLY CYC LE
Portfolio balance matrix (medians as the split)                           The 13-week quarterly review
Niche products                              Stars                   W1–2       W3–4                    Weeks 5–13
execute and monitor
high conversion, low volume          high conversion, high volume
steady margins                           protect
W1–2 collect and score · W3–4 decide and validate
conversion
Gap priority score = search volume × (1 − fulfilment rate)
Weak products                         Opportunities
Pruning score = average percentile rank of conversion,
low conversion, low volume           low conversion, high volume             margin, repeat purchase and search volume
prime pruning candidates                    fix or prune
Bottom quartile for two or more quarters: flag for pruning
search volume: low → high
Fewer, more relevant products: pruning 12 and launching eight lifted revenue 11% in the video's case
Figure 8.1 The 13-week cycle is the video's example for a platform with 5,000 active products.
W E E K 6 · TO PI C 8 · PRU NI NG A ND E XPA ND I NG
Worked Examples and a Cycle
The 12 products to prune have shown sustained underperformance over three quarters, with conversion below 1% and
returns above 20%; the case compares their revenue contribution with their operational carrying costs (the video's
financial table is not in the transcript). For the kitchen towels, a supplier quotes a unit cost of $3 and the plan is a $12
retail price. The video calls this a 65% gross margin; (12 − 3) ÷ 12 is 75%. With a conservative 5% conversion of the
2,400 searchers, that is 120 units a month: $1,440 of revenue and $1,080 of contribution (computed here). A platform
with 5,000 active products runs a 13-week quarterly review: data collection and scoring in weeks 1 and 2, decision-
making and cross-functional validation in weeks 3 and 4 and execution and monitoring for the rest of the quarter.
Scheduled reviews prevent catalogue bloat and avoid reactive emergency clean-ups. When Steve Jobs returned to
Apple in 1997 he found more than a dozen overlapping computer models; he cut the line to four core products on a
two-by-two grid (consumer and pro, laptop and desktop), which simplified engineering and marketing and returned
Apple to profitability within two years.
◈ KEYI DE A
Large inventories dilute focus and tie up capital; curated assortments lower carrying costs and lift revenue.
⚠ CO MMO NPITF ALL
Treating assortment management as an emergency clean-up, or pruning on a single metric such as sales volume.
◎ E XAM POI NT ER
Score every product on the same criteria, flag the bottom quartile for two quarters and rank gaps by search volume ×
(1 − fulfilment).
◍ INP RAC TICE
Pruning 12 products and launching eight, including the towels, lifted revenue 11% in two quarters.
QUICKREC AP · TOPIC8
Prune 12 of 250, launch eight: revenue up 11%.
Composite score: percentile ranks of conversion, margin, repeat purchase, search volume.
Gap priority score = search volume × (1 − fulfilment rate).
Towels: $3 cost, $12 price, 120 units a month: $1,080 contribution (computed).
Quarterly review: weeks 1–2 score, 3–4 decide, 5–13 execute.
WEEK6 · CO NSO LI D ATI ON
Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO            What you should now be able to do                                                                         Where it was covered
  - **1.** Measure merchandising effectiveness and attribute sales to placements                                     Topics 1–2 · Figs 1.1, 2.1
  - **2.** Evaluate and benchmark digital shelf presence                                                             Topics 3–4 · Figs 3.1, 4.1
  - **3.** Analyse category-level performance, including seasonality                                                 Topics 5–6 · Figs 5.1, 6.1
  - **4.** Segment the product portfolio to guide assortment decisions                                               Topics 7–8 · Figs 7.1, 8.1
Real Signal or Noise Dressed Up to Look Alarming?
You learned to measure placement properly: the smartwatch banner's sales jump looked like a win until the category-
wide number revealed it was mostly redirected demand, not real growth. You learned to evaluate the digital shelf: the
pair of nearly identical phone chargers told you almost everything about why one converts and the other does not, and
it had nothing to do with the product. You looked at category-level performance: the rainwear brand's apparently
collapsing revenue was the same seasonal pattern repeating from the year before, so a number that looks alarming
alone can be normal with the right comparison. And you learned to segment a whole portfolio, telling genuine hero
products from the long tail around them. You can now zoom out from a single product to an entire category and know
at every level whether what you see is a real signal or noise.
THEMODU LE AT AG LA NCE
Week 6 · Merchandising Intelligence
A · Placement                            B · Digital Shelf                       C · Category                            D · Portfolio
Topics 1 and 2 Topics 3 and 4 Topics 5 and 6 Topics 7 and 8
Click-through rate; baselines;               Five-part product card;              Disaggregate revenue; KPIs;            Heroes, long tail, seasonal,
A/B tests, cannibalisation                benchmark rank, reviews,                 same period last year                candidates; prune with a
and holdout groups                     price and share of search            and seasonal decomposition              scorecard; expand on gaps
Zoom out from a placement to a shelf, a category and a portfolio and ask at every level: signal or noise?
A number that looks alarming alone can be normal with the right comparison
Figure M1 How the four lessons connect: from a placement to a whole portfolio.
WEEK6 · CO NSO LI D ATI ON
Glossary and Self-Check
Term                                   Definition                                                                      Topic
A/B test                               Random, simultaneous groups seeing different experiences to isolate             2
causation
Average order value                    Total category revenue ÷ category orders                                        5
Cannibalisation                        Sales gains taken from related products rather than from new demand             2
Category penetration                   Unique category buyers ÷ total active customers × 100                           5
Click-through rate                     Clicks ÷ impressions × 100                                                      1
Composite pruning score                The average percentile rank of conversion, margin, repeat purchase and search   8
volume
Digital shelf                          Search results and category pages as the online equivalent of a store shelf     3
Digital shelf benchmarking             Measuring your listings against direct competitors on four dimensions           4
Term                                   Definition                                                                      Topic
Gap priority score                     Search volume × (1 − fulfilment rate)                                           8
Hero products                          A small elite of SKUs, 3 to 10%, earning 50 to 80% of revenue                   7
Holdout group                          A small permanent control group, 5 to 10% of visitors, who see no featured      2
placements
Impressions                            The number of times a placement was shown                                       1
Incremental lift                       (Group A − group B) ÷ group B                                                   2
Infinite shelf                         The economics of low storage cost that make a long tail profitable online       7
Long tail                              40 to 60% of SKUs, modest individually, 15 to 35% of revenue together           7
Pareto concentration                   A few items generating most of the revenue                                      7
WEEK6 · CO NSO LI D ATI ON
Term                                   Definition                                                                        Topic
Placement baseline                     A placement's own historical click-through rate                                   1
Same period last year                  The like-for-like comparison that removes seasonal swings                         6
Seasonal decomposition                 Splitting a time series into trend, seasonal pattern and residual noise           6
Seasonal products                      Over 70% of sales in four months or less                                          7
Share of search                        Relevant terms where you rank in the top five ÷ relevant terms × 100              4
Share of voice                         A brand's share of the total advertising conversation                             4
Vanity metric                          A metric, such as clicks, that does not show incremental value                    2
Portfolio balance matrix               Search volume against conversion, split at the medians                            8

### Self-Check
Ungraded practice. Answer from memory first, then check.
Q1 A banner has 900 clicks from 50,000 impressions; a category slot 408 from 12,000; a carousel 408 from 8,000. Find
the CTRs and rank them. Why is a CTR still not enough on its own?
1.8%, 3.4% and 5.1%; carousel, category slot, banner. The carousel is nearly three times as effective as the banner. Placements
reach different audiences, so compare each with its own baseline (a 1.8% banner against a 1.2% baseline is an uplift; 3.4% against
a 4% baseline is a decline), then check conversion, cost and inventory.
Q2 A featured smartwatch sells 30% more, but its category grows 4%. How much of the gain is new demand, and what is
this called?
About 13% new; 87% cannibalised. 4 ÷ 30 ≈ 13%, so about 87% came from customers switching from other watches or fitness
trackers: cannibalisation. The banner redirected demand and shifted the sales mix.
Q3 In a 50/50 test, group A sells 200 units a day and group B 195. Find the lift. The whole category grew 1%: what share of
the lift is genuinely new?
About 2.56%; about 40% new. (200 − 195) ÷ 195 = 2.56%. With the category up 1%, only 1 ÷ 2.56 ≈ 40% is new; about 60% was taken
from other appliances. Then ask whether the lift justifies the operational cost.
Q4 Name the five components of a product card and the time window in which shoppers decide. What does the audit
checklist do?
Image, title, rating and reviews, price and stock status; 2 to 3 seconds. The checklist makes a binary evaluation of each element.
If any fails, the whole card's conversion potential is compromised.
Q5 Your serum is ranked seventh with 60 reviews and top-five for 3 of 8 terms; Brand A is first with 5,200 reviews and top-
five for 7 of 8. Find the review ratio and the two shares of search, and name the primary gap.
About 86 times; 37.5% and 87.5%; reviews. 5,200 ÷ 60 ≈ 86.7, 3 ÷ 8 = 37.5% and 7 ÷ 8 = 87.5%. Review volume is the primary gap;
price presentation is a secondary, fixable gap.
WEEK6 · CO NSO LI D ATI ON
Q6 A category shows 18% growth, yet three legacy lines each fell 20% (−$320,000) while lines D and E added $600,000
and $520,000. What is the net change, and what should you do?
+$800,000; disaggregate. 600,000 + 520,000 − 320,000. The headline hides a collapse in the core lines, because aggregates without
decomposition are dangerous: examine each product line before acting.
Q7 Skincare has 8% conversion, a $65 order value and 40% penetration; supplements 3%, $125 and 10%. Both earn
$500,000. Where does each need to grow?
Skincare: conversion; supplements: penetration. Skincare already reaches 40% of customers, so growth must come from
converting better; supplements have high-value but few buyers, so reach is the lever (the video puts the gains at $13,000 and
$62,500).
Q8 Winter wear sells $300,000 in December and $80,000 in January, against $75,000 last January. Is January a crisis?
When should procurement start?
No: +6.7% year over year; 4 to 6 months ahead. The month-on-month fall is 73%, but 80 ÷ 75 is +6.7%. Procurement starts 4 to 6
months before the peak, in the low season (August and September), and marketing concentrates on the peaks.
Q9 25 of 800 SKUs earn 55% of revenue and the bottom 300 earn 8%. Split a $500,000 marketing budget and name the
supply-chain rule for heroes.
$300,000, $150,000 and $50,000; a 99% service level. Heroes get 60%, the long tail 30% and the candidates 10%, instead of $625
for every SKU. Heroes also get two-week replenishment to prevent stock-outs.
Q10 Give the pruning rule and the gap priority score. For a $3 towel sold at $12 with 2,400 searches and 5% conversion,
find units, revenue and contribution.
Bottom quartile for two or more quarters; 120 units, $1,440 and $1,080. The gap priority score is search volume × (1 − fulfilment
rate). 2,400 × 5% = 120 units; × $12 = $1,440; × $9 margin = $1,080 (a 75% gross margin, not the 65% the video states).
