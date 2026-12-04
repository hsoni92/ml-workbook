# Module 8: Conversion Optimisation

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Conversion Optimisation Fundamentals
  - **1.** What is CRO?
  - **2.** Common CRO levers
- **Part B.** Lesson 2 · Cart Abandonment Analysis
  - **3.** Measuring cart abandonment
  - **4.** Recovery tactics and measuring impact
- **Part C.** Lesson 3 · User Experience Analytics
  - **5.** UX analytics tools
  - **6.** From UX data to fixes
- **Part D.** Lesson 4 · Optimisation Hypothesis Development
  - **7.** Writing a testable hypothesis
  - **8.** Prioritising experiments
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK8 · F RO NT M ATTE R
This module covers the fundamentals of conversion rate optimisation (CRO). You analyse cart abandonment and
user-experience data, and learn to write and prioritise testable optimisation hypotheses.
Almost every fix pulls one of three levers: friction (anything that makes an action harder than it needs to be), trust (the
signals that reassure a hesitant buyer) and relevance (showing the right thing to the right person). The discipline is a
cycle, and it is what carried a furniture retailer's year of tests to a real 14% lift in checkout completion: not one big
redesign but a steady, patient process of modest wins that compound. Cart abandonment is high everywhere, so it is
measured step by step through the checkout, and a recovery tactic is proved with a control group: a homeware brand's
reminder email appeared to recover 12% of abandoned carts, until a group that received no email recovered 9% on its
own, so the email's real effect was 3 percentage points. Numbers tell you what happened and how much; heatmaps
and recordings show how, and often why: a skin-care page's heatmap showed almost no clicks below the first
product photo, so most visitors never reached the ingredients or the reviews. A good hypothesis names the problem,
the change and the expected outcome, and ICE (impact, confidence, ease) tells you what to test first.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Explain the core principles and levers of conversion rate optimisation.
  - **2.** Analyse cart abandonment and evaluate recovery tactics.
  - **3.** Use UX analytics to diagnose friction and translate findings into fixes.
  - **4.** Write and prioritise testable optimisation hypotheses.
Three Ideas the Module Keeps Returning To
I DEA 1I DEA 2I DEA 3
T est, D o No t Guess                   Measure Against a Co ntro l                     D ef ine Success First
Treat every interface change as a testable     A headline rate means little until it is   Commit to the metric, the size and the
hypothesis, not a hunch.                compared with what would have                window before the test runs.
happened anyway.
WEEK8 · F RO NT M ATTE R
Topic Map
Topic        What it covers                                                                                  Lesson       Serves
  - **1.** Conversion rate; why a repeatable process beats a bold guess; the four-stage cycle and          1            LO 1
its feedback loop; test velocity
  - **2.** Friction, trust and relevance; the bookstore guest checkout; genuine against fake               1            LO 1
urgency; a four-step decision framework
  - **3.** The blended rate; step-level and segment-level rates; mobile against desktop; intent-           2            LO 2
adjusted abandonment
  - **4.** Headline recovery against a holdout; incremental lift and revenue; testing a message            2            LO 2
sequence; diminishing returns
  - **5.** Heatmaps, scroll maps and session recordings; rage clicks; the skin-care serum case             3            LO 3
  - **6.** Observe, confirm, specify and prioritise; the 30% threshold; the size-guide fix; the impact     3            LO 3
matrix; the friction log
  - **7.** Problem, change and outcome; vague against structured; the mobile product-page                  4            LO 4
example; pre-committing to criteria
  - **8.** Impact, confidence and ease; scoring two experiments; ICE as a decision aid; RICE and           4            LO 4
reach
Beyond the Videos
Activity                               What it involves                                                               Time
Practice quizzes                       Four quizzes, one at the end of each lesson, based on the lesson content       —
Reading 1                              To be provided                                                                 —
Reference                              Judah Phillips, Ecommerce Analytics, Ch. 8 (Optimizing for Conversion and      —
User Experience)
Experiential lab                       Analyse abandonment data and develop optimisation recommendations              60 mins
Discussion prompt                      Open-ended peer discussion                                                     —
Live session                           Evaluating optimisation opportunities; discussion of A/B testing examples      60 mins
WEEK8 · F RO NT M ATTE R
Key Terms and Formulas at a Glance
CRO                                                                      Co nversio n rat e
Systematically raising the conversion rate.                              Conversions as a share of visitors.
Test velo cit y                                                          Three levers
Completed experiments per month.                                         Friction, trust and relevance.
Cart abando nm ent                                                       St ep abando nm ent
Carts started but not completed.                                         Loss between two checkout stages.
Ho ldo ut gro up                                                         Increm ent al lif t
A control that receives no intervention.                                 Treatment rate minus control rate.
Heat m ap                                                                Scro ll m ap
Click density shown by colour.                                           How far visitors scroll down a page.
Rage click                                                               Frict io n lo g
Three or more clicks in two seconds.                                     A structured record of observed friction.
Test able hypo t hesis                                                   ICE sco re
Problem, change and expected outcome.                                    Impact, confidence and ease, combined.
The Formulas Worth Memorising
Measure                            Formula                                                    Worked instance
Conversion rate                    conversions ÷ visitors × 100%                              50 ÷ 1,000 = 5%
Blended abandonment                (carts started − completed) ÷ carts started × 100%         (1,000 − 342) ÷ 1,000 = 65.8%
Step abandonment                   (entering the step − proceeding) ÷ entering                (650 − 422) ÷ 650 = 35.1%
Incremental lift                   treatment rate − control rate                              12% − 9% = 3 points
Incremental revenue                extra orders × average order value                         300 × $80 = $24,000
ICE score                          impact × confidence × ease (ease inverted: 5 =             3 × 4 × 5 = 60
easiest)
Hypothesis form                    because [data], if we [change], then [metric] will         60% leave unscrolled; move the button;
[change] within [time]                                     +5–10% in two weeks
+20%                                  3 pts                             $24,000                               30–40%
more buyers when a 5%                 the real lift of an email whose   incremental revenue from              prevalence at which an
conversion rate becomes 6%            headline recovery was 12%         300 extra orders at $80               observed friction counts as
against a 9% holdout                                                    evidence
WEEK8 · TO PI C1 · W HAT ISC RO ?
P AR TA · L ES SON1 · CO NVER SIONOPTIMIS AT ION FU ND AM ENT AL S
What Is CRO?
Topic 1 of 8 · Serves learning objective 1
IN ONE LINE
Conversion rate optimisation is a repeatable cycle of diagnosing, hypothesising, testing and learning, and many
small tested wins compound better than one bold redesign.
Why T his Matters
A hospital supply company launches an untested redesign of its procurement portal and checkout rates plummet
overnight, while rivals gain share through steady, incremental testing. Diagnosis finds the friction (buyers abandoning
at a more complex payment form), and a structured hypothesis follows: if the payment complexity is reduced,
abandonment should fall. Compare two furniture retailers over a year. Retailer A runs 11 tests, fails seven times and
still gains 14%; Retailer B bets on one complete redesign built on internal opinion and sees no change. Why does
structured experimentation beat one bold guess?
THECYC LE , ANDTHETWO RE TA I LE RS
The four-stage CRO cycle                                                 Two retailers over one year
1 Diagnose                                2 Hypothesise                                     Retailer A: 11 small tests
analytics and session                     turn the observation into a                       7 failed, 4 won (+1.2, +0.8, +2.1, +1.5)
recordings show where users                    structured prediction                      reported result: a 14% checkout lift by month 12
meet friction
3 Test                                     4 Learn                                      Retailer B: one big redesign
a controlled split test                  deploy winners, drop losers,                    built for four months, launched in month five
against real behaviour                         keep the insight
dozens of changes at once: flat line, no insight
the learning feeds the next diagnosis: no repeated failures,
and each test targets a higher-leverage friction point                             test velocity: tests completed per month
ten disciplined tests a month learn faster than one perfect test a year
conversion rate = conversions ÷ visitors × 100%
1,000 visitors and 50 buyers: 5%. Moving 5% to 6% is +20% more buyers                       Google tested 41 shades of blue for ad links:
about $200 million a year, as the video states
Figure 1.1 The retailers' results and the four test gains are the video's; see the note on the 14% total below.
T he Metric and the Cycle
Conversion rate is the proportion of visitors who complete a target action such as a purchase: conversions ÷ total
visitors × 100%. With 1,000 visitors and 50 purchases it is exactly 5%, and raising it multiplies revenue without extra
spend on traffic. CRO is not random design tweaking or guesswork: it is the disciplined process of systematically
raising that percentage, treating every interface change as a testable hypothesis. Its engine is a continuous four-stage
cycle.
WEEK8 · TO PI C1 · W HAT ISC RO ?
#           Stage                        What happens
  - **1.** Diagnosis                    Analytics and session recordings uncover where users meet friction and drop off
  - **2.** Hypothesis                   Observations become structured predictions: earlier shipping estimates will lower cart
abandonment by removing surprise costs
  - **3.** Testing                      A controlled split test validates the prediction against real behaviour without risking overall
revenue
  - **4.** Learning                     Check for a statistically significant lift; deploy winners, discard losers and keep the insights
What turns this into a flywheel is the closed feedback loop: learning feeds behavioural data straight back into the next
diagnosis, so failed experiments are not repeated and each test targets a higher-leverage friction point. Moving 5% to
6% is a 20% increase in conversions.
Worked Example: Compounding Against One Big Bet
Retailer A's four winning tests gave +1.2%, +0.8%, +2.1% and +1.5%, stacking into a reported cumulative 14% lift in
checkout completion by month 12 (the four gains add up to 5.6, so the 14% must include effects the video does not
itemise). Retailer B spent four months on a redesign launched in month five that changed dozens of elements at once:
the rate stayed flat and nothing could be isolated or learned. Advanced practitioners track test velocity, the completed
experiments per month: ten disciplined tests a month compound wins faster than one perfect test a year. Google
tested 41 shades of blue for its ad links, said to be worth about $200 million a year.
◈ KEYI DE A
CRO treats design updates as testable hypotheses. The disciplined process compounds small gains, the closed loop
feeds fresh data into future cycles and higher test velocity accelerates cumulative gains.
⚠ CO MMO NPITF ALL
Changing many things at once and launching without a control. If the result is flat, nothing can be learned.
◎ E XAM POI NT ER
Name the four stages in order, say what each produces and explain how the learning stage closes the loop back to
diagnosis.
◍ INP RAC TICE
The portal's untested redesign removed the data that would have explained the drop; a payment-form hypothesis
tested in isolation would have kept it.
QUICKREC AP · TOPIC1
Conversion rate = conversions ÷ visitors × 100%; 5% to 6% is a 20% rise in buyers.
Cycle: diagnose, hypothesise, test, learn, with the learning feeding the next diagnosis.
Retailer A: 11 small tests, four wins, a 14% lift; Retailer B: one redesign, no lift, no insight.
Test velocity beats the rare perfect test.
WEEK8 · TO PI C2 · COMMONC RO LE VE RS
  - **2.** Common CRO Levers
PA RT A · TO PI C2OF8 · SE RV ES LE A RNI NG O BJ EC TI VE1
IN ONE LINE
Nearly every conversion barrier is friction, missing trust or poor relevance, and the levers work only as a balanced
system.
Why T his Matters
A chief nursing officer ordering emergency surgical kits finds mandatory verification in the way before delivery times
even appear; she closes the tab and phones an outside distributor. Picture a customer who picks a product, adds it to
the cart and enters checkout. The price is acceptable and intent is high, yet at the final step they abandon. What
stopped them? CRO is not psychological manipulation: it is the systematic identification and removal of hidden
structural barriers between user intent and a completed transaction. Every obstacle falls under three operational
levers.
FRI CTION , T RU ST , RE LE VANCEANDTHE FO U RT H LE VER
Three levers, one balanced system and a fragile fourth
Friction                                                         Trust                                                            Relevance
unnecessary effort                                            signals that reassure                                          the right offer, person, moment
complex forms · hidden navigation ·                                 reviews · clear returns ·                                       matched recommendations · clear
mandatory accounts · slow loading                                 transparent pricing · security                                 messaging · segmented landing pages
certificates
remove effort                                             reduce perceived risk                                                     match intent
no lever works alone: low friction and high trust cannot rescue an irrelevant offer
Fourth lever: genuine urgency                                                                      Fake urgency collapses trust
honest stock thresholds (only two left), real sale deadlines                                        false timers and false low-stock warnings: a brief spike,
overcomes procrastination, but depends on existing trust                                       then lost lifetime value, bad reviews, lasting reputational damage
decision framework: diagnose the barrier · choose an isolated intervention · baseline and test · measure and document
Figure 2.1 The three levers are interdependent; urgency is optional and only as good as the trust beneath it.
T he T hree Levers
Friction is any interface requirement that raises the user's cognitive or operational load: forms with complex rules,
hidden navigation, mandatory account creation and slow loading. It is insidious because users rarely complain: they
simply leave. Minimising effort raises throughput. Trust addresses scepticism: high-intent customers hesitate with
unfamiliar brands, and genuine reviews, clear return policies, transparent pricing and security certificates act as
psychological risk reducers. They do not change the product; they validate the business. Relevance ensures the right
offer reaches the right person at the right moment. Even with zero friction and total trust an irrelevant offer will not
convert: mismatched recommendations, vague messaging and generic landing pages disconnect from intent. No lever
works in isolation. High trust and low friction cannot rescue an irrelevant offer, and perfect relevance and trust fail if
checkout friction is insurmountable, so diagnosis must weigh all three together.
Worked example. An online bookstore's original checkout forced users to create an account, meet password
complexity rules and verify credentials before showing the order total. It removed mandatory account creation and
offered a streamlined guest checkout, changing nothing else. Checkout completion rose by double digits within 30
days, with no price changes, marketing adjustments or visual overhaul: removing effort let existing purchase intent
flow. Friction reduction is consistently the fastest and most cost-effective lever.
WEEK8 · TO PI C2 · COMMONC RO LE VE RS
A Fourth Lever, and a Decision Framework
Advanced practitioners add urgency: a real, time-sensitive reason to decide now, such as honest inventory thresholds
(only two items left) or genuine sale deadlines. It works by overcoming procrastination, but it rests entirely on trust.
Fabricated urgency, such as resetting fake countdown timers or false low-stock warnings, may give a brief spike, but
customers soon uncover the deception and the trust lever collapses: lifetime value plummets, negative reviews
multiply and brand reputation suffers lasting damage. To avoid such traps, follow a systematic framework: first,
diagnose the primary barrier (friction, trust or relevance); second, choose an isolated intervention that targets it; third,
set a baseline metric and run an isolated test; finally, measure the outcome, document the learning and iterate.
Intuition is replaced by rigorous data. Most high-impact wins come from subtracting friction, signalling trust and
matching relevance precisely, while testing hypotheses in isolation and keeping the messaging honest.
◈ KEYI DE A
CRO removes hidden purchase barriers rather than manipulating buyers. Reducing effort and building trust cannot
succeed without a relevant offer, and sustainable gains need balance across all three levers.
⚠ CO MMO NPITF ALL
Fixing one lever and ignoring the others, or inventing urgency. A fake timer buys a short spike and costs the trust the
whole system depends on.
◎ E XAM POI NT ER
Classify the barrier as friction, trust or relevance, pick one isolated intervention, state the baseline and the test, then
measure and record the learning.
◍ INP RAC TICE
The nursing officer left over mandatory verification before delivery times: a friction barrier, solvable by showing
delivery information first.
QUICKREC AP · TOPIC2
Three levers: friction (effort), trust (reassurance), relevance (fit with intent).
Guest checkout lifted completion by double digits in 30 days with nothing else changed.
Urgency must be genuine; fake urgency collapses trust and lifetime value.
Diagnose, isolate, baseline and test, measure and document.
WEEK8 · TO PI C3 · MEA SU RI NG CA RT A BA ND O NM E NT
P AR TB · L ES SON2 · C AR T AB AND O NM ENT ANAL YSIS
Measuring Cart Abandonment
Topic 3 of 8 · Serves learning objective 2
IN ONE LINE
A blended abandonment rate says revenue is leaking, the step-level rate says where and the segment-level rate
says who: measure first, then optimise.
Why T his Matters
A hospital supplier sees 68% of its supply carts left unpurchased, but one aggregate number hides the reality.
Breaking down the checkout shows that 45% of buyers abandoned at the final freight-fee disclosure, and filtering by
account type shows that regional clinics account for 80% of that shipping-fee abandonment: concentrated friction in
one buyer segment. Imagine any online store where 68% of carts are abandoned. At first glance that looks typical for
e-commerce, but a single summary metric is a blurred lens: it confirms that revenue leaks and conceals where.
ONECHEC KO UT , TH RE E LE VE LS OFANA LY SIS
1,000 carts through the checkout                                                     A three-level diagnostic hierarchy
Cart                                                                 1,000                                                   Blended rate
↓ 35.0%                          macro monitoring and benchmarks
Shipping info                                         650
↓ 35.1%
Step level
Payment options                             422                                                                 which stage of the journey loses users
↓ 19.0%
Purchase                                 342                                                                                 Segment level
who is losing: device, source, customer, cart value
blended rate = (1,000 − 342) ÷ 1,000 = 65.8%
step rate = (users entering − users proceeding) ÷ users entering                              Mobile against desktop at the shipping step
shipping to payment: (650 − 422) ÷ 650 = 35.1%                        Desktop: 260 enter, 182 proceed                               30%
intent-adjusted: drop 180 idle single-item carts, leaving 820:
Mobile: 160 enter, 84 proceed                                        47.5%
(820 − 342) ÷ 820 = 58.3%
mobile loses users about 1.6 times as fast as desktop
Figure 3.1 The counts and the 58.3% are the video's; the 35.1% is (650 − 422) ÷ 650, where the video states 42.8%.
Worked Example: T he Funnel by Stage
Decompose the checkout into sequential stages and track 1,000 users. All 1,000 have items in the cart; 650 advance
to shipping information; 422 reach payment options; 342 complete the purchase. The blended cart abandonment rate
= (carts started − completed purchases) ÷ carts started × 100% = (1,000 − 342) ÷ 1,000 = 65.8%, the high-level
benchmark. The step-level rate for stage n = (users entering step n − users proceeding to step n + 1) ÷ users entering
step n. Here 35% abandon before shipping information, and 19% drop between payment options and purchase ((422 −
342) ÷ 422). For the shipping-to-payment transition the same formula gives (650 − 422) ÷ 650 = 35.1%; the video
quotes 42.8% for this step, which its own counts do not give. The lesson holds either way: optimising without step-
level clarity wastes effort, since a payment-gateway redesign would address only the 80 carts lost at that stage, under
an eighth of the 658 lost.
Segment-level analysis applies the same formulas to a cohort, such as device type, traffic source or customer status,
and shows whether the friction hits everyone equally. The three levels form a diagnostic hierarchy: the blended rate for
macro monitoring and benchmarking, the step level for locating the friction and the segment level for identifying who
experiences it. This moves attention from observation to precise root-cause work.
WEEK8 · TO PI C3 · MEA SU RI NG CA RT A BA ND O NM E NT
Segments and an Honest Baseline
Segment by device. Of 1,000 starting carts, desktop accounts for 600 and mobile for 400. Overall, the two look alike
(the video gives desktop 32% and mobile 30% abandonment, from 408 and 280 completed purchases; these
completions do not match the funnel's 342, so treat that split as illustrative). The shipping step shows the real
divergence. On desktop, 260 users enter shipping and 182 proceed: 30% abandonment. On mobile, 160 enter and only
84 proceed: (160 − 84) ÷ 160 = 47.5%, about 1.6 times the desktop rate. That points to mobile-specific causes:
unexpected shipping fees with no easy access to promo codes, or cramped responsive layouts. On an impact matrix
that crosses volume with abandonment rate, mobile shipping lands in the urgent top quadrant, and fixing it delivers the
largest revenue uplift.
Not all abandonment is a failed purchase. If 180 carts hold a single item left idle for more than seven days (wishlist-
style bookmarking, not active intent), excluding them leaves 820 purchase-intent carts, and the intent-adjusted
abandonment is (820 − 342) ÷ 820 = 58.3%: a more honest baseline for optimisation.
◈ KEYI DE A
Summary metrics show overall loss but hide the exact drop points. Step-by-step analysis shows where shoppers
leave, segment analysis shows who and filtering non-intent carts gives an honest baseline.
⚠ CO MMO NPITF ALL
Redesigning a stage because the blended rate is high. Locate the step first, then the segment, then the cause.
◎ E XAM POI NT ER
Compute the blended rate, then each step rate from the entering and proceeding counts, then repeat for the
segments and remove non-intent carts before you set a baseline.
◍ INP RAC TICE
Regional clinics produced 80% of the hospital supplier's shipping-fee abandonment, so a fix aimed at that segment
targets the leak directly.
QUICKREC AP · TOPIC3
1,000 carts, 650, 422, 342: blended abandonment 65.8%.
Step rate = (entering − proceeding) ÷ entering; segment rate is the same within a cohort.
Mobile shipping step: 47.5% against 30% on desktop (about 1.6 times).
Excluding 180 idle single-item carts gives an intent-adjusted 58.3%.
WEEK8 · TO PI C4 · RE CO VE RY TA C TI CSA ND MEA SU RI NG IM PA CT
  - **4.** Recovery Tactics and Measuring Impact
PA RT B · TO PI C4OF8 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
A recovery campaign's headline rate counts buyers who would have returned anyway: only the gap over an
uncontacted holdout is the tactic's real, incremental lift.
Why T his Matters
A supplier sends automated re-engagement emails to procurement managers who abandon equipment orders and
celebrates a 12% recovery rate. Then an uncontacted holdout control group is added: 9% convert on their own. The
email sequence generated only a 3% real lift. Marketers often celebrate headline conversion metrics without asking
where they came from. A homeware brand sends a cart reminder three hours after abandonment and 12% of targeted
customers convert within a week: the campaign looks like an unqualified success. But crediting every converted cart
to the email is a measurement trap that mistakes correlation for causation.
INC RE MEN TA L LI FT ANDAMESSAGESEQUENCE
A holdout group isolates the real effect                                                   Testing each touchpoint of a sequence
Email alone
emailed: 12% convert
2% total
+ push notification
holdout, no email: 9% convert                                              +3 points
4% total
incremental lift = treatment rate − control rate = 12% − 9% = 3 points                   + 10% discount offer
6% total
10,000 carts: 900 holdout buyers; 3% lift = 300 extra orders
+ extra push at 72 hours
300 × $80 average order = $24,000 incremental revenue
6% total (no added lift: clutter)
a holdout feels costly, but the revenue it forgoes protects millions
in future spend on tactics with zero lift                                             each message adds 2 points until the fourth adds none
returns diminish as spend scales: early responders convert cheaply,
headline recovery counts buyers who were returning anyway                                     late-stage prospects need more spend for less; cap the budget
at the point where marginal returns decay
workflow: set a holdout · compute lift per tactic · disaggregate sequences · watch the return curve
Figure 4.1 The 12%, 9%, 10,000 carts, $80 and the 2%, 4%, 6%, 6% sequence are the video's.
Worked Example: Holdout and Incremental Lif t
To see what really drives the purchases, withhold the email from 10,000 identical abandoned carts: the holdout control
group sets the counterfactual baseline. Of those uncontacted customers, 900 convert anyway within the week: a 9%
baseline recovery rate, which shows that most prospective buyers return on their own. Subtracting it from the 12%
headline isolates the real contribution: incremental lift = treatment conversion rate − control conversion rate = 12% −
9% = 3 percentage points. The email did not cause 12% of users to buy; it caused 3 points. Removing external noise,
seasonal surges and baseline intent shows the pure efficacy of the tactic.
Converting points into money gives the bottom line. For 10,000 targeted carts at an average order value of $80, a 3% lift
is 300 extra recovered orders, and 300 × $80 = $24,000 in true incremental revenue; subtracting the campaign's costs
gives the genuine return on investment. Keeping a control group means withholding messages from potential buyers,
which feels counterintuitive, but the small revenue given up on a holdout protects millions in future spend that would
go to zero-lift tactics. Without the baseline, brands risk over-investing in tactics that merely claim credit for customers
already set to buy.
WEEK8 · TO PI C4 · RE CO VE RY TA C TI CSA ND MEA SU RI NG IM PA CT
Sequences and Diminishing Returns
Modern recovery rarely relies on one email: automated sequences combine emails, push notifications and discount
codes, so each touchpoint must be tested against its own control group. In the video's three-stage sequence, the
email alone gives a 2% lift; adding a push notification takes the total to 4% (the push contributes two points); adding a
third message, a 10% discount offer, takes it to 6% (another two). A fourth message, an extra push at 72 hours, leaves
the lift flat at 6%: pure inbox clutter that annoys customers without generating revenue. As a tactic scales, incremental
lift shows diminishing returns: early responders convert quickly with little exposure, while late-stage prospects need
more spend for smaller gains. Plotting spend against lift gives a curve that steepens and then flattens, and the
inflection point shows where to cap the budget. The disciplined workflow: set holdout controls to baseline natural
conversion; calculate true incremental lift for each tactic; disaggregate multi-touch sequences to remove redundant
touches; and monitor the return curve to allocate budget.
◈ KEYI DE A
Headline conversion rates often include buyers who return naturally. A holdout isolates that baseline, subtracting
control from treatment gives incremental lift and testing each step of a sequence reveals messages with no added
lift.
⚠ CO MMO NPITF ALL
Reporting the headline rate as the campaign's effect. Without a control group, correlation is mistaken for causation
and spend is wasted.
◎ E XAM POI NT ER
State the treatment and control rates, subtract, convert the points into orders and then revenue and note whether a
further touchpoint adds any lift.
◍ INP RAC TICE
The supplier's celebrated 12% recovery was really 3 points above the 9% that would have come back unprompted.
QUICKREC AP · TOPIC4
Incremental lift = treatment rate − control rate: 12% − 9% = 3 points.
10,000 carts: 300 extra orders at $80 = $24,000 incremental revenue.
Sequence lift: email 2%, plus push 4%, plus discount 6%, plus a fourth message still 6%.
Returns diminish with scale: cap the budget where the curve flattens.
WEEK8 · TO PI C5 · UXA NA LYTI CS TO O LS
P AR TC · L ES SON3 · US ER EX P ER I ENC E ANAL YTICS
UX Analytics Tools
Topic 5 of 8 · Serves learning objective 3
IN ONE LINE
Aggregate metrics say what happened; heatmaps, scroll maps and session recordings show where users focus,
how far they read and where they struggle.
Why T his Matters
Analytics show that clinic directors rarely add ventilators to their carts, but page-view counts cannot say why. A click
heatmap shows fiery orange clusters around the top photos while the technical compliance specifications below sit in
cold, untouched blue; session recordings show buyers lingering over pricing, searching for compliance details and
then leaving. Imagine a dashboard showing 1,000 monthly visitors and a 15% conversion rate: you know exactly 150
purchased, but what happened to the other 850? Aggregate metrics record entry and exit but obscure the interaction
journey, so we are blind to where users hesitate, search and quietly experience friction. UX analytics layers micro-
behavioural data (spatial position, cursor vectors, hover duration, scroll depth) over the page, moving from asking what
happened to seeing how users actually navigate.
T he Diagnostic T riad
Heatmaps map interaction density to a thermal spectrum: high click density is a warm red hotspot and low density a
cool blue, so the eye finds concentrations without reading raw x-y coordinate logs. Scroll maps show content reach
down a vertical axis as a histogram: the top of the page reaches nearly 100% of visitors and reach decays as they
scroll, so critical content below the 30% visibility line is effectively invisible to seven in ten visitors, however
compelling its design. Session recordings keep the exact order and timing of one visitor's interactions: while
heatmaps aggregate endpoints, replays show the narrative arc of cursor pauses, hesitation, backtracking and input
retries, and tell whether a high click density is real interest or confused navigation. The tools complement each other:
heatmaps give macro spatial hotspots, recordings give individual temporal context and scroll maps plot vertical
engagement decay. A rage click is the same element clicked three or more times within two seconds: it signals a
severe expectation mismatch, an interface that looked interactive but did not respond, and automated detection turns
hundreds of manual recording reviews into instant friction alerts.
THETH RE ETOO LS ANDTHESE RU M PA GE
Three tools, three views of the same page
Heatmap                                                    Scroll map                                                  Session recording
spatial density of clicks                                   how far down visitors reach                                      one visitor's timed journey
hot red = many clicks; cold blue = few                 content below 30% reach is invisible to 7 in 10                   pauses, hesitation, backtracking, input retries
rage click: the same element clicked three or more times within two seconds, so the interface implied it was interactive but did not respond
Serum page: 5,000 visits a month
After the redesign (A/B test)
see the top section                                                                    85%                          engagement spreads through the upper viewport
add-to-cart rises from 12% to 14.2%
reach ingredients and reviews                           30%
add-to-cart 12% against an 18% industry benchmark                                         1,000 visitors at 15% conversion: 150 buy; the other 850 are invisible
fix: a condensed ingredient badge and three review snippets                                    to aggregate metrics until a heatmap or recording shows why
moved into the top viewport
Figure 5.1 The 85%, 30%, 12%, 18% and 14.2% are the video's.
WEEK8 · TO PI C5 · UXA NA LYTI CS TO O LS
Worked Example: A Best-Selling Serum Page
A best-selling serum page draws 5,000 monthly visits but only 12% add to cart, against an 18% industry benchmark.
Traffic is healthy, so where is the friction? Overlay a heatmap and a scroll map. The heatmap shows intense click
density around the product photo and price but cold zones below. The scroll map explains why: 85% of visitors see the
top section, but only 30% reach the ingredient list and customer reviews. Session replays confirm that users hesitate
at the price, search briefly and leave without scrolling. The hypothesis: visitors trust the product image but need
ingredient and social-proof verification before committing.
The team reorganises the page, lifting a condensed ingredient badge and three review snippets into the top 85%
viewport, directly below the purchase button and running an A/B test. After the redesign, heatmaps show engagement
spread across the upper viewport, scroll maps show sustained reach and add-to-cart rises from 12% to 14.2% (a
relative gain of about 18%). By combining heatmaps, scroll maps and recordings, passive behavioural data became a
measurable improvement.
◈ KEYI DE A
Macro metrics track conversion outcomes; UX analytics capture spatial navigation to expose silent drop-offs.
Heatmaps aggregate density, scroll maps measure reach and recordings isolate the timeline and friction signals.
⚠ CO MMO NPITF ALL
Reading high click density as success. A recording may show the clicks are confusion, not interest.
◎ E XAM POI NT ER
Match the tool to the question: where (heatmap), how far (scroll map), what sequence and why (recording). Then
state the hypothesis and the test that checks it.
◍ INP RAC TICE
The ventilator page's hot photos and cold compliance specifications explained why directors rarely added the
product to the cart.
QUICKREC AP · TOPIC5
Heatmap: click density. Scroll map: vertical reach. Recording: one visitor's timed journey.
Content below 30% reach is invisible to seven in ten visitors.
Rage click: three or more clicks on one element within two seconds.
Serum case: 85% see the top, 30% reach the reviews; moving them up lifted add-to-cart from 12% to 14.2%.
WEEK8 · TO PI C6 · F RO MUXD ATA TO FI XE S
  - **6.** From UX Data to Fixes
PA RT C · TO PI C6OF8 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
Treat a single recording as a clue, confirm it with data at a 30% threshold, specify an exact change and rank it by
business impact before any code is written.
Why T his Matters
A recording shows a buyer hovering endlessly over a tiny text link before giving up: a valuable clue, but not proof of a
systemic issue. The analyst checks the quantitative event logs and finds that 38% of mobile procurement visitors hit
the same hurdle; she logs a ticket with precise classification and redesigns the text link as a high-visibility primary
button. You see a user hover four times over a size-guide link and then leave without buying. Is it a critical bug or one
person's quirk? Relying on a single recording is a trap: treating an isolated anomaly as fact wastes engineering hours.
A disciplined workflow bridges the gap.
O BS E RV E , CON FI RM , S PE CI FY , PRI O RI TISE
From one recording to a prioritised fix
1 Observe 2 Confirm 3 Specify 4 Prioritise
a user hovers over the                      38% of sessions show the                  replace the text link with                        760 users a week reach it:
size guide link four times                    same hover: above the 30%                  a high-contrast labelled                            top-tier priority; deploy
in 20 seconds and leaves                              threshold                          button with a ruler icon                                and measure
Evidence threshold (share of sessions or users)                                                          Business impact matrix
low volume, high risk:                      high volume and
1 to 5%: a hypothesis                            30 to 40%: evidence                              8% of high-value checkouts                     high risk: do first
waiting for 90% statistical confidence: analysis paralysis;
acting on a 10% sample: shipping ineffective changes
high volume, low risk:
result in one week: size guide clicks +65%, cart completions +12%                                      low priority
50% of low-intent browsers
friction log: timestamped entries (page, action, suspected cause);
high-frequency patterns rise to the top
x: user volume (low to high) · y: revenue risk (low to high)
Figure 6.1 The thresholds, 38%, 760 users a week, +65% and +12% are the video's; the matrix placements are illustrative.
T he Four Stages and the Evidence T hreshold
The four-stage workflow is observe, confirm, specify and prioritise. Notice a behaviour in one recording; validate its
frequency with quantitative data; translate it into a concrete, testable interface change; then rank the fix against
competing priorities by business impact before writing a line of code. It hinges on the hypothesis-to-evidence
threshold. A pattern in only 1 to 5% of recordings is merely a hypothesis, not proof; when quantitative metrics confirm
that 30 to 40% of users show the same friction, you have undeniable evidence of a real problem. The threshold stops
the team chasing noisy anomalies. Once confirmed, the problem needs a precise specification: "make the size guide
clearer" is too vague to build or evaluate, while "replace the text link with a labelled button" is not. Teams also manage
a trade-off between validation speed and statistical certainty: waiting weeks for 90% confidence causes analysis
paralysis, but acting on a 10% sample risks shipping ineffective changes. A 30 to 40% confirmation threshold
balances speed with confidence.
WEEK8 · TO PI C6 · F RO MUXD ATA TO FI XE S
Worked Example: T he Size-Guide Button
Stage 1: in a routine review a designer watches a user hover over a small text link labelled "size guide" four times
within 20 seconds, never click it and abandon the cart. Stage 2: heatmap data and event logs across thousands of
product-page sessions show that 38% of users hover repeatedly over the link without clicking; 38% comfortably
exceeds the 30% evidence threshold, so the friction is confirmed as systemic. Stage 3: rather than file a vague ticket,
specify the change: replace the understated text link with a high-contrast, fully labelled button with a ruler icon, which
is testable and instantly actionable for developers. Stage 4: funnel metrics show 760 users a week reach this point, a
top-tier business priority. After deploying the button and tracking for a week, size-guide clicks rise by 65% and overall
cart completions by 12%, validating the fix.
With several confirmed issues, place the fixes on a business impact matrix, with user volume on the horizontal axis
against revenue risk on the vertical axis. A friction point affecting 50% of low-intent browsers yields less than a bug
blocking 8% of high-value checkout users, and the high-impact quadrant comes first. To scale discovery without
endless review meetings, teams keep a friction log: members record timestamped observations (page, user action,
suspected cause), and high-frequency patterns rise to the top, feeding validated hypotheses into the matrix. By
combining qualitative recordings with quantitative thresholds, exact specifications and impact-based prioritisation,
guesswork is removed.
◈ KEYI DE A
Individual session replays are valuable cues, but frequency must be validated with data. Confirm patterns above
about 30% prevalence, specify precise structural redesigns and plot volume against financial impact so critical
problems are solved first.
⚠ CO MMO NPITF ALL
Fixing what one recording showed or writing a vague ticket. Neither can be tested, and an isolated anomaly may not
matter.
◎ E XAM POI NT ER
State the stage for each step, the prevalence against the 30% threshold, the exact specified change and the quadrant
of the impact matrix it lands in.
◍ INP RAC TICE
One buyer's hover over a text link became a 38% finding, a labelled button, a 65% rise in guide clicks and a 12% rise
in cart completions.
QUICKREC AP · TOPIC6
Observe, confirm, specify, prioritise.
1 to 5% of recordings is a hypothesis; 30 to 40% of users is evidence.
Size-guide case: 38% hover, 760 users a week, button gave +65% clicks and +12% completions.
Impact matrix: user volume against revenue risk; a friction log feeds it.
W E E K 8 · TO PI C 7 · W RI TI NG A TE STA BLE HYPO THE SI S
P AR TD · L ES SON4 · OPTIMIS AT ION HY POT HES ISD EVEL OPM ENT
Writing a Testable Hypothesis
Topic 7 of 8 · Serves learning objective 4
IN ONE LINE
A testable hypothesis ties a data-grounded problem to one specific change and a pre-committed outcome, so
every test teaches something, win or lose.
Why T his Matters
A product team wants to improve a hospital portal's order screen, but telling developers to "make checkout better"
produces misaligned builds and unmeasurable results. The analyst restructures the goal into a strict three-part
formula: an observed problem, a specific proposed change and a quantified metric prediction, for instance moving the
pricing tables above the fold to drive a predicted 7% lift in add-to-carts. Compare two teams updating a product page.
Team A declares "make the product page better": there is no problem statement or target metric, so the developers
make arbitrary aesthetic updates and no one can say what success looks like. Team B states: because 60% of mobile
users abandon without scrolling, if we move the buy button above the first photo then add-to-cart rates will increase.
Team B grounds the plan in observed drop-off data, defines an exact change and predicts a measurable result before
a line of code is written. Two weeks after launch, Team A's conversion has fluctuated slightly, but with no isolated
variable or baseline it cannot say whether the change helped or hurt, and nothing was learned. Team B tested one
change against one primary metric and has a definite answer either way. Ambiguity turns optimisation into expensive
guesswork.
PRO BLE M , CHANGE , OUTCOME
A testable hypothesis has three parts
1 Problem from data                                             2 Proposed change                                               3 Expected outcome
60% of mobile visitors leave                                    move the price and add-to-cart                                  mobile add-to-cart rate up 5 to
without scrolling past the first                                 button above the first product                                 10% (relative) within two weeks
photo                                                           image
grounded in analytics, recordings or                               concrete, specific, actionable                                one metric, a direction, a size and a
heatmaps                                                                                                                          time frame
because [data], if we [change], then [metric] will [direction and size] within [time]
Team A: “make the product page better”                                                           Team B: a pre-committed hypothesis
no problem statement, no metric, no baseline                                             one change, one primary metric, a target range and window
slight fluctuations: cannot say whether it helped or hurt                                          a definite answer, win or lose, plus a reason why
commit to the target before launch: otherwise a 0.5% change gets called a win, or the test window keeps stretching
Figure 7.1 The 60% and the 5 to 10% in two weeks are the video's worked example.
W E E K 8 · TO PI C 7 · W RI TI NG A TE STA BLE HYPO THE SI S
T he T hree Components
First, a problem grounded strictly in data, not intuition or preference: find where users meet friction in analytics logs,
session recordings or heatmaps, as in "60% of mobile visitors abandoned before scrolling". Without grounded
evidence you are testing random guesses. Second, a proposed change that is concrete, specific and actionable. Avoid
"improve the user experience" or "modernise the layout" and say, for example, "move the price and add-to-cart button
above the primary product image": developers can then build the exact variation without guessing your intent. Third, an
expected outcome that defines success before the experiment runs: one primary metric, the expected direction, a
magnitude estimate and a time frame, such as "add-to-cart rate will increase by 5 to 10% within two weeks".
Connected, the three form a causal model: a problem from data leads to a proposed change, which yields an expected
outcome. The chain forces critical thinking, keeps the experiment aligned and ensures every test yields actionable
intelligence.
Worked Example: Mobile Product Page
An analytics review shows mobile conversion lagging. Rather than guessing, the team studies mobile session
recordings and finds that 60% of mobile visitors leave the product page without scrolling past the primary photo: the
grounded foundation. The barrier is that the price tag and call-to-action button sit below the fold. The intervention:
relocate the price tag and add-to-cart button directly above the first product image, a change so unambiguous that the
front-end team can build the variant at once. Before launching, the team pre-commits to its evaluation: the primary key
performance indicator is the mobile add-to-cart rate, with a target relative lift of 5 to 10% over a strict two-week
window. Committing to a target range and time frame up front is an advanced best practice. If metrics are judged only
after a test concludes, it is tempting to call a minor 0.5% change a win or to extend the window endlessly. Pre-
commitment enforces scientific discipline, so the team measures transparently and builds genuine expertise.
◈ KEYI DE A
Vague ideas lead to wasted effort and unmeasurable results. A valid hypothesis connects an observed friction to an
isolated modification and tracks a single target metric, and success criteria are defined before launch.
⚠ CO MMO NPITF ALL
Moving the goalposts after seeing the results, or changing several things at once so no variable can be isolated.
◎ E XAM POI NT ER
Write it as one sentence: because [data], if we [specific change], then [one metric] will [direction and size] within [time].
Then check it for a baseline, a single variable and a target.
◍ INP RAC TICE
Moving the pricing tables above the fold, with a predicted 7% lift in add-to-carts, gave the portal team something
developers could build and analysts could judge.
QUICKREC AP · TOPIC7
Three parts: data-grounded problem, concrete change, outcome with metric, direction, size and time.
Team A (vague) learns nothing; Team B (60% abandon unscrolled, move the button) learns either way.
Example target: mobile add-to-cart up 5 to 10% in two weeks.
Pre-commit to the criteria before launch.
W E E K 8 · TO PI C 8 · PRI O RI TI SI NG E XPE RI M E NTS
  - **8.** Prioritising Experiments
PA RT D · TO PI C8OF8 · SE RV ES LE A RNI NG O BJ EC TI VE4
IN ONE LINE
Score each hypothesis on impact, confidence and ease to turn a chaotic backlog into a ranked queue, and treat
the score as a decision aid, not a rule.
Why T his Matters
With 20 competing feature ideas and only two sprint cycles left, a team cannot test everything. A platform overhaul
sounds exciting but needs months of effort. Scoring each test on impact, confidence and ease lets the analyst rank
the high-yield quick wins in minutes, and chaos becomes a data-driven roadmap. Growth teams rarely lack ideas; the
constraint is capacity. Suppose a team has 12 promising hypotheses, from full checkout overhauls to simple button
tweaks: testing them one after another would take over a year, yet the quarterly budget allows four. Without a rigorous
system teams default to novelty, executive opinion or gut feeling. If three months go into a complex experiment that
fails, the opportunity cost is large: three simpler, high-confidence wins were delayed. Without objective criteria,
decisions follow politics or the loudest voice, and senior-backed high-effort projects are fast-tracked while small,
high-impact refinements from analysts are ignored. The remedy is the ICE framework, developed by growth pioneer
Sean Ellis: a lightweight quantitative system that evaluates every hypothesis on three levers.
SCO RI NGA RE DESIGNAGAINSTASMA LL FI X
Scoring two experiments with ICE (each factor from 1 to 5)
Impact                                                      Confidence                                                         Ease
if true, how much will the key metric improve?                  how sure are we? research, data, past tests                   effort inverted: 5 = days of work, 1 = months
Impact      Confidence         Ease         As spoken: I × C ÷ E                 Ease as inverted: I × C × E
A: full checkout redesign (−5% abandonment)                     4           2                  1            8                                    8
B: one confusing error message (−2% form errors)                3           4                  5            2.4
ease is inverted (a higher score means less effort), so more ease should raise the score: multiplying ranks the quick fix first
either way the video's advice stands: ICE is a decision aid, and a one-week test gives learning that sharpens the larger project
RICE adds Reach                                                                              Why score at all?
how many users see the change in a period                                                      replaces opinion and the loudest voice
Figure 8.1 The inputs (4, 2, 1 and 3, 4, 5) and the video's results (8 and 2.4) are as stated; the last column is the product form described
below.
Impact, Conf idence and Ease
Impact asks: if the hypothesis is right, how much will it improve the key metric? It is scored from 1 (negligible) to 5 (a
game-changing boost to conversion, customer loyalty or revenue per user). Impact alone can mislead, since a
speculative idea may promise huge upside and carry a high risk of failure, so it is balanced by confidence: how sure
we are that the hypothesis is true. A 1 is purely speculative; a 5 is backed by strong user research, analytics or past
tests. Ease captures implementation effort (engineering days, design, QA and analytics set-up) and is inverted: a 5
means very low effort, executable in days, while a 1 means months of work. Mapping a whole backlog across the
three dimensions gives strategic zones: experiments that are high impact, high confidence and high ease are the
immediate priorities; lower scorers are strategic bets or quick wins; high-effort, low-confidence ideas are deferred.
W E E K 8 · TO PI C 8 · PRI O RI TI SI NG E XPE RI M E NTS
Worked Example: Redesign Against Error Message
A growth team chooses between hypothesis A, a complete checkout redesign expected to cut cart abandonment by
5%, and hypothesis B, simplifying one confusing error message on the checkout form, expected to cut form errors by
2%. For A: impact 4, confidence 2 (little research) and ease 1 (huge development cost). For B: impact 3, confidence 4
and ease 5. As spoken in the video, the score is impact × confidence ÷ ease: A gives 4 × 2 ÷ 1 = 8 and B gives 3 × 4 ÷ 5
= 2.4, so a strict ranking puts the redesign first. There is a catch in the arithmetic. The video defines ease as inverted
(5 means easiest), so a higher ease should raise the score, and the usual form of the score multiplies the three: A = 4
× 2 × 1 = 8 and B = 3 × 4 × 5 = 60, which ranks the quick fix first. Dividing by ease would favour hard projects, which is
the opposite of the framework's purpose. Either way, the video's advice stands: experienced teams look beyond raw
scores to learning velocity. Hypothesis B takes one week and delivers quick validation and customer relief, and its
learnings refine the assumptions behind the larger redesign. ICE is a decision aid, not a rigid mandate.
As organisations scale they often adopt RICE, which adds a fourth dimension, reach: how many users will experience
the change over a given period. By separating how many people are affected from how much each is helped, RICE
judges large site-wide improvements fairly against isolated patches.
◈ KEYI DE A
Limited testing capacity needs objective selection criteria. Scoring protects engineering time from subjective bias,
and strict scores must yield to practical learning velocity: small tests give data that guides larger initiatives.
⚠ CO MMO NPITF ALL
Mixing up the direction of ease. A high ease score means less effort, so it must raise the priority, and a formula that
divides by it will favour the hardest projects.
◎ E XAM POI NT ER
Score each idea from 1 to 5 on impact, confidence and ease, combine the scores, rank them, then sense-check the
top of the list against learning velocity and the team's capacity.
◍ INP RAC TICE
Twenty ideas and two sprints became an ordered roadmap within minutes, with the quick wins up front and the big
overhaul planned behind them.
QUICKREC AP · TOPIC8
ICE: impact, confidence, ease, each 1 to 5; ease is inverted (5 = easiest).
Redesign A: 4, 2, 1; error message B: 3, 4, 5. As spoken, 8 against 2.4; multiplied, 8 against 60.
ICE is a decision aid: a one-week test can teach what the big project needs.
RICE adds reach: how many users are affected.
WEEK8 · CO NSO LI D ATI ON
Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO           What you should now be able to do                                                                     Where it was covered
  - **1.** Explain the core principles and levers of conversion rate optimisation                                Topics 1–2 · Figs 1.1, 2.1
  - **2.** Analyse cart abandonment and evaluate recovery tactics                                                Topics 3–4 · Figs 3.1, 4.1
  - **3.** Use UX analytics to diagnose friction and translate findings into fixes                               Topics 5–6 · Figs 5.1, 6.1
  - **4.** Write and prioritise testable optimisation hypotheses                                                 Topics 7–8 · Figs 7.1, 8.1
The Module in Brief
CRO is a systematic cycle (diagnose, hypothesise, test, learn), not random tweaks, and that discipline carried the
furniture retailer's 11 tests to a real 14% lift by year end. Nearly every fix pulls one of three levers: friction, trust or
relevance. Cart abandonment is high everywhere, so you measure it step by step through the checkout and prove a
recovery tactic works with a control group: the homeware brand's 12% recovery rate meant something only once it was
checked against a 9% baseline with no email at all. Numbers tell you what happened and how much; heatmaps and
recordings show how, and often why, which is how the skin-care brand's heatmap explained a problem that a
spreadsheet of click numbers never could. A good hypothesis names the problem, the change and the expected
outcome, and ICE (impact, confidence, ease) tells you what to test first.
THEMODU LE AT AG LA NCE
Diagnose, hypothesise, test, learn
Fundamentals                       Abandonment                              UX evidence                           Hypotheses
CRO is a disciplined                blended, step and                    heatmaps, scroll maps                    problem, change,
cycle; fix friction,            segment rates; a holdout                and recordings; confirm               outcome; rank with ICE
trust and relevance                   shows real lift                           at 30%+
stop guessing at fixes: test them, and know whether they worked
Optimisation is an architectural discipline, not an aesthetic redesign
Figure M1 One cycle, four skills: fundamentals, abandonment, UX evidence and hypotheses.
WEEK8 · CO NSO LI D ATI ON
Glossary and Self-Check
Term                                   Definition                                                                  Topic
Blended abandonment rate               (carts started − completed purchases) ÷ carts started × 100%                3
Business impact matrix                 User volume plotted against revenue risk to rank fixes                      6
Confidence                             How sure we are that a hypothesis is true, scored 1 to 5                    8
Conversion rate                        Conversions ÷ total visitors × 100%                                         1
CRO                                    The disciplined process of systematically raising the conversion rate       1
Ease                                   Implementation effort, inverted so that 5 means very low effort             8
Friction                               Any requirement that raises the user's effort                               2
Term                                   Definition                                                                  Topic
Friction log                           A structured, timestamped record of observed friction                       6
Heatmap                                A map of click density shown as a thermal spectrum                          5
Holdout group                          A control group that receives no intervention                               4
ICE score                              A score combining impact, confidence and ease to rank experiments           8
Impact                                 How much a correct hypothesis would improve the key metric, scored 1 to 5   8
Incremental lift                       Treatment conversion rate minus control conversion rate                     4
Intent-adjusted abandonment            The abandonment rate after removing idle, non-intent carts                  3
Term                                   Definition                                                                  Topic
Rage click                             Three or more clicks on one element within two seconds                      5
Relevance                              Aligning the offer with the right person and moment                         2
RICE                                   ICE plus reach, the number of users affected                                8
Scroll map                             A histogram of how far down a page visitors reach                           5
Session recording                      A replay of one visitor's timed interactions                                5
Step abandonment rate                  (users entering a step − users proceeding) ÷ users entering                 3
Test velocity                          Completed experiments per month                                             1
WEEK8 · CO NSO LI D ATI ON
Term                                   Definition                                                                            Topic
Testable hypothesis                    A data-grounded problem, a concrete change and a pre-committed outcome                7
Trust signal                           Evidence that reassures a hesitant buyer, such as reviews or clear returns            2
Urgency                                A genuine, time-sensitive reason to decide now                                        2

### Self-Check
Ungraded practice. Answer from memory first, then check.
Q1 Name the four stages of the CRO cycle and the role of the feedback loop.
Diagnose, hypothesise, test, learn. The learning stage feeds behavioural data back into the next diagnosis, so failed experiments
are not repeated and each test targets a higher-leverage friction point.
Q2 A site with 1,000 visitors and 50 buyers moves from a 5% to a 6% conversion rate. What is the gain?
A 20% increase in buyers. (6 − 5) ÷ 5 = 20%: small conversion gains give a large business impact.
Q3 Classify each barrier: a forced account sign-up, an absent returns policy and a mismatched recommendation.
Friction, trust and relevance. No lever works alone, and the bookstore's guest checkout (a friction fix) lifted completion by double
digits in 30 days.
Q4 Use 1,000, 650, 422 and 342 carts to find the blended rate and the shipping-to-payment step rate.
65.8% and 35.1%. (1,000 − 342) ÷ 1,000 and (650 − 422) ÷ 650. The step rate says where to look; the segment rate says who.
Q5 A reminder email shows 12% recovery; a holdout converts at 9%. What is the lift, and what is it worth on 10,000 carts at
$80?
3 points; 300 extra orders; $24,000. Incremental lift = treatment − control; 3% of 10,000 is 300; 300 × $80.
Q6 Why does a fourth message in a sequence with 2%, 4% and 6% total lift deserve to be cut?
It adds no lift. The total stays at 6%, so the extra push at 72 hours is inbox clutter that costs goodwill and brings no revenue.
Q7 Match the tool to the question: where do users click, how far do they read, what sequence did one visitor follow?
Heatmap, scroll map, session recording. A rage click (three or more clicks within two seconds) flags an element that looks
interactive but does not respond.
Q8 A recording shows one user hovering over a link. When does it become a fix?
When data confirms it. A pattern in 1 to 5% of recordings is a hypothesis; at 30 to 40% of users it is evidence. Then specify the
exact change, rank it on the impact matrix and measure the result.
Q9 Write the mobile product-page hypothesis in full.
Because 60% of mobile visitors leave without scrolling past the first photo, if we move the price and add-to-cart button above it,
the mobile add-to-cart rate will rise by 5 to 10% within two weeks. Problem, change and outcome, committed before launch.
Q10 Score a redesign (4, 2, 1) and an error-message fix (3, 4, 5) for impact, confidence and ease. Which should run first?
Multiplying gives 8 and 60, so the fix first; the video's division by ease gives 8 and 2.4. Ease is inverted (5 = easiest), so more ease
should raise the score, and a one-week test also teaches what the redesign needs.
