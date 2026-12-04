# Module 7: Behavioural Analytics and Customer Journey Analysis

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Customer Journey Mapping
  - **1.** Journey stages and touchpoints
  - **2.** Building a journey map from data
- **Part B.** Lesson 2 · Navigation Path Analysis
  - **3.** Path and flow analysis techniques
  - **4.** Spotting unexpected navigation patterns
- **Part C.** Lesson 3 · Funnel Leakage Identif ication
  - **5.** Leakage against natural drop-off
  - **6.** Root-causing funnel leakage
- **Part D.** Lesson 4 · Behavioural Segmentation
  - **7.** Behavioural against demographic segmentation
  - **8.** Using behavioural segments for targeting
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK7 · F RO NT M ATTE R
This module focuses on understanding how customers move through the site and where they experience friction. You
map customer journeys, analyse navigation paths, identify funnel leakage and build behavioural segments to improve
the customer experience.
The module's core shift is in how you see your customers. A journey spans many touchpoints across time, and one
session rarely tells the whole story: a shopper sees an ad for a laptop backpack and scrolls past it, a friend mentions
the brand a few days later, weeks on she searches for it and browses without buying and a couple of days after that
she buys. Looking only at the last visit, you would think she decided in five minutes; joined up, it is one story and not
four separate visits. Flow analysis shows the path people actually take, such as a grocery shopper who adds to the
cart, wanders off to a recipe page and returns to check out: on paper that looks like confusion, in the data it is a habit
worth designing for. Leakage is a high drop-off measured against your own normal baseline: a checkout step that sits
at a steady 30% drop-off is normal, and the week it jumps to 55% it is a leak. And what people actually do usually
beats who they are, since two customers can share every demographic field and still behave nothing alike.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Map a customer's journey across touchpoints using data.
  - **2.** Analyse on-site navigation paths to understand user behaviour.
  - **3.** Identify and root-cause funnel leakage.
  - **4.** Segment users based on behaviour and apply the segments to targeting.
Three Ideas the Module Keeps Returning To
I DEA 1I DEA 2I DEA 3
O ne Identity, Many                        No rm al Is a Baseline                        Actio ns Beat Attributes
Sessio ns                      A drop-off or a revisit is judged against its   What customers do predicts what they will
Link events by user ID and the scattered           own history and context.                       do better than who they are.
visits become one story.
WEEK7 · F RO NT M ATTE R
Topic Map
Topic        What it covers                                                                                     Lesson       Serves
  - **1.** Why single-session views mislead; four stages; touchpoints; last-click, equal-weight and           1            LO 1
role-based attribution
  - **2.** User ID and chronology; the journey map grid; aggregating journeys into clusters; a stall          1            LO 1
point and its test; sequence clustering
  - **3.** Funnel against flow; session paths; Sankey diagrams and their three shapes; the grocery            2            LO 2
cart detour
  - **4.** Loops and revisit spikes; confusion against comparison; the size-guide case; the context           2            LO 2
decision tree; sequence mining
  - **5.** Natural drop-off; baselines; the leakage definition; the two-sigma alert limit; the                3            LO 3
diagnostic workflow
  - **6.** The four-step root-cause framework; the iOS 11 case; five whys; correlation against                3            LO 3
causation; validating the fix
  - **7.** Two identical profiles with opposite behaviour; static against dynamic segmentation;               4            LO 4
batch against real-time pipelines
  - **8.** Four behavioural segments; matching messages to barriers; a campaign worked in full;               4            LO 4
exclusion rules; continuous audits
Beyond the Videos
Activity                               What it involves                                                                  Time
Practice quizzes                       Four quizzes, one at the end of each lesson, based on the lesson content          —
Reading 1                              To be provided                                                                    —
Reference                              Judah Phillips, Ecommerce Analytics, Ch. 7 (Analyzing Behavioral Data)            —
Experiential lab                       Analyse customer journeys and identify funnel drop-off points                     60 mins
Discussion prompt                      Open-ended peer discussion                                                        —
Assessment                             A1                                                                                —
Live session                           Understanding customer friction points; improving customer journeys               60 mins
using behavioural data
WEEK7 · F RO NT M ATTE R
Key Terms and Formulas at a Glance
Cust o m er jo urney                                                     To uchpo int
Events across stages, sessions and days.                                 One point of contact within a stage.
Jo urney m ap                                                            At t ribut io n m o del
Events ordered by time and channel per user ID.                          The rule that splits credit for a conversion.
Flo w analysis                                                           Sankey diagram
All the paths users take, not one assumed path.                          Link width shows session volume.
Revisit rat e                                                            Nat ural dro p-o f f
How often a page pair is revisited.                                      The stable, expected exit rate.
Funnel leakage                                                           Upper alert lim it
Drop-off significantly above its baseline.                               Baseline mean plus two standard deviations.
Ro o t cause                                                             Behavio ural segm ent
The underlying defect behind a leak.                                     A group defined by what customers do.
Dem o graphic segm ent                                                   Exclusio n rule
A group defined by static attributes.                                    Keeping a segment out of a campaign.
The Formulas Worth Memorising
Measure                            Formula                                                      Worked instance
Equal-weight credit                conversion value ÷ number of touchpoints                     $100 ÷ 4 = $25 each
Role-based credit                  value × stage weights, summing to 100%                       20% + 40% + 40%
Sankey link width                  wᵢⱼ ∝ cᵢⱼ ÷ c_total                                          thicker link, more sessions
Leakage test                       current rate − baseline μ significantly above 0              55% against 30%
Upper alert limit                  μ + 2σ                                                       30 + 2 × 1.5 = 33%
Relative decline                   (old − new) ÷ old                                            (42 − 34) ÷ 42 = 19%
Campaign revenue                   customers × response rate × revenue per                      $122,900 across four segments
conversion, by segment
$25                                   33%                               +18.5%                               15–30%
credit to each of four                the upper alert limit for a 30%   lift from matched offers over        more cart recovery with real-
touchpoints under equal               baseline with σ = 1.5%            a blanket discount                   time pipelines than overnight
weighting                                                                                                    batches
WEEK7 · TO PI C1 · JOU RNE Y STA GESA ND TO UC HPO I NTS
P AR TA · L ES SON1 · CUSTOM ER JOUR NEY M AP PI NG
Journey Stages and Touchpoints
Topic 1 of 8 · Serves learning objective 1
IN ONE LINE
A conversion is only the visible end of a multi-day journey through four stages, and how credit is shared across
its touchpoints decides which channels survive the budget.
Why T his Matters
At a rail terminal, trains leave half empty despite strong demand because travellers cannot connect the digital offers
they saw with access at the platform gate: the digital path from billboard awareness through mobile ticketing to
turnstile validation is incomplete. Online, a customer buys a laptop backpack. In traditional analytics the purchase is
one 12-minute session that began with a promotional email, so the email seems to be the sole driver. In reality it is the
visible endpoint of a multi-day journey. Relying on single-session metrics, the log records a $100 purchase and gives
100% of the credit to the final channel: a dangerous illusion of direct causality that treats a 12-day decision as if it
were instant.
THE BA C KPA CKJOU RN EYANDTH RE EW AY STOSHA RE THEC RE DIT
One $100 purchase, four touchpoints, four stages
Awareness                                Consideration                                Purchase                                    Post-purchase
Day 1                              Day 4                 Day 10                          Day 12
Instagram ad                   friend's recommendation
search and 10 min browsing          promotional email: buys
Who gets the credit? (the video's three attribution models)
Last click                                              100%                                 100% to the email: the earlier touchpoints score zero
Equal weight                25%               25%               25%              25%         $25 to each of the four touchpoints
Role-based                 20%                  40%                        40%               awareness 20% · consideration 40% · conversion 40%
single-session views hide the awareness steps: defund them and later email conversions collapse
Figure 1.1 The days, the stages and the credit splits are the video's; the four touchpoints are the ad, the recommendation, the search and the email.
Four Stages and the T ouchpoints Inside T hem
Rewinding the timeline: on day 1 the customer saw an Instagram ad; a friend recommended the brand on day 4; by day
10 they had searched Google and browsed the site for ten minutes; on day 12 a promotional email triggered the
purchase. That is four touchpoints across three channels. To model this, map behaviour across four universal stages:
awareness, consideration, purchase and post-purchase, from total brand unfamiliarity to evaluation, commitment and
ongoing loyalty. A touchpoint is each discrete point of contact within a stage: the day-1 ad creates awareness; the
recommendation and the day-10 search and browsing sit in consideration; the day-12 email triggers purchase. Placing
each touchpoint in its stage turns raw logs into a behavioural journey.
Time is the critical dimension. A genuine journey spans several sessions, devices and days: the customer pauses,
reflects and re-engages, so analysts must stitch fragmented sessions into one continuous journey. Each stage
reflects a different intent: in awareness the customer asks whether a solution exists; in consideration, whether your
product is right; in purchase, whether to buy now. Judging touchpoints by single-session conversion rates hides their
true function in the wider pipeline.
WEEK7 · TO PI C1 · JOU RNE Y STA GESA ND TO UC HPO I NTS
Worked Example: Attribution Models
Model                           How the $100 is shared                               Consequence
Last click                      100% ($100) to the day-12 email; earlier             Social ads look useless and may be
touchpoints get zero                                 defunded
Equal weight                    $25 to each of the four touchpoints ($100 ÷ 4)       Social ads and search are recognised as
revenue drivers
Role-based                      Total credit is the sum of the touchpoint weights:   Credit follows each stage's role in the
awareness 20%, consideration 40%, conversion 40%     journey
Flawed attribution leads to destructive budget decisions. A team that trusts last-click data might defund social
advertising because it shows zero direct conversions; this starves the awareness pipeline, fewer prospects enter
consideration and weeks later the email's own conversions collapse. No model is perfect, but distributing credit by
journey stage reflects reality far better than single-touch approaches. Journey mapping is the prerequisite for
advanced marketing analytics: the journey gives the structural map, and attribution decides how to navigate it.
◈ KEYI DE A
Real customer decisions develop across several days and channels. Customers advance through awareness,
consideration, purchase and post-purchase, each stage with its own intent; removing early touchpoints damages
acquisition.
⚠ CO MMO NPITF ALL
Giving all the credit to the last click, then cutting the early-stage channels that created the demand the last click
harvested.
◎ E XAM POI NT ER
Place each touchpoint in its stage, state the order and the gaps in time, then compute the credit under each model
and note what each model would do to the budget.
◍ INP RAC TICE
The terminal's half-empty trains came from an incomplete digital path between the billboard, the mobile ticket and
the turnstile: passengers saw the offer but could not complete gate access.
QUICKREC AP · TOPIC1
One session hides the earlier touchpoints: a 12-minute session was the end of a 12-day journey.
Four stages: awareness, consideration, purchase, post-purchase; touchpoints sit inside them.
Last click gives $100 to one touchpoint; equal weight gives $25 to each of four; role-based uses 20%, 40%, 40%.
Defunding early touchpoints starves the pipeline that feeds late-stage sales.
WEEK7 · TO PI C2 · BU I LD I NG AJOU RNE YMAP
  - **2.** Building a Journey Map From Data
PA RT A · TO PI C2OF8 · SE RV ES LE A RNI NG O BJ EC TI VE1
IN ONE LINE
Link every timestamped event to one user ID, order it in time, plot it by channel, then aggregate thousands of
journeys into a few patterns that show where customers stall.
Why T his Matters
At the terminal, the mobile app logs show 600 travellers entered but the gate sensors captured only 300, and lounge
records show reroutes with no matching gate avoidance: individual data points tell only part of the story. Every day a
business collects thousands of customer events (ad impressions in marketing logs, email clicks in campaign
platforms, browsing in web analytics) that look disconnected: is an ad view on Monday linked to a visit on Thursday?
The breakthrough is one unifying thread, the user ID. Link every timestamped event across the separate databases to
one customer identifier and six events recorded across four systems coalesce into the activity record of one
customer.
From Events to a Map
Having linked events to an identifier, order them across time. Sorting chronologically reveals progression and decision
velocity, and the gaps between events show consideration, active interest or lost momentum. Formally, a journey map
is an ordered array of timestamp, channel and event records tied to a specific user ID, drawn on a dual-axis canvas
with time in days on the horizontal axis and channel touchpoints on the vertical axis.
Take customer 12345. On day 1 a display ad impression is plotted where day 1 meets the display channel. On day 4 an
email click is followed at once by a product-page browse, showing that the email drove the customer to the site. The
customer browses the sofa page again on day 8 and on day 12 (the video's "day 28" cannot fit a 12-day journey), then
buys. The path spans 12 days, six touchpoints and three channels, with an eight-day browsing loop: high interest
together with hesitation before the transaction.
ONEJOU RN EY , THENTHOUSANDS
A journey map for customer 12345                                              Aggregating thousands of journeys
ad                                                                                         Cluster B: 35% of users
Display                                                                                           ad → email → browse → purchase
click
Email                                                                                               Cluster A: 25% of users
browse the sofa three times in 12 days, then vanish
browse                  browse              browse
Web
purchase (red)                         stall point: after the third visit
  - **1.** 4                       8                  12                hypothesis: shoppers cannot picture the size at home
day                                            fix: an augmented reality view after the second visit
six touchpoints · three channels · 12 days
A/B test: +18% conversion
an eight-day browsing loop before the purchase
for the previously stalled cohort
link events to one user ID, then sort by time
Figure 2.1 The grid plots the video's six touchpoints; the cluster shares (35% and 25%) and the 18% lift are the video's.
WEEK7 · TO PI C2 · BU I LD I NG AJOU RNE YMAP
Worked Example: Finding the Stall Point
A single timeline gives context, but the power comes from aggregating thousands of journeys. Stack 10,000 journey
maps and a few dominant patterns crystallise. Cluster B, 35% of users, goes ad, email, browse, purchase. Cluster A,
25% of users, browses the sofa three times over 12 days and then vanishes: a systemic stall point after the third visit.
The hypothesis is that these customers cannot picture the product's dimensions at home, so the retailer adds an
augmented reality feature after the second browse session. An A/B test confirms it, with an 18% lift in conversion for
the previously stalled cohort.
At enterprise scale, across millions of customers, manual comparison is impossible. Data teams use sequence
clustering algorithms that minimise sequence edit distance to group similar pathways automatically, distilling millions
of click streams into journey archetypes and enabling automated, precise interventions.
◈ KEYI DE A
Isolated database records obscure behaviour; unifying events chronologically reveals the real pathway. Plotting
events on time and channel axes exposes hesitation and repeated consideration loops, and grouping paths shows
where journeys stall.
⚠ CO MMO NPITF ALL
Treating one customer's journey as typical, or acting on a cluster without testing the explanation. The stall point is a
hypothesis until an A/B test confirms the fix.
◎ E XAM POI NT ER
Join events on the user ID, sort them by time, plot day against channel, read the gaps, then aggregate to clusters and
test one hypothesis about the stall.
◍ INP RAC TICE
Showing the sofa in the customer's own room after the second visit gave an 18% lift for the cohort that used to
vanish after the third.
QUICKREC AP · TOPIC2
The user ID joins events across systems; sorting by time shows progression and gaps.
Journey map: ordered timestamp, channel and event records, plotted as days against channels.
Customer 12345: 12 days, six touchpoints, three channels, an eight-day browsing loop.
Clusters: B (35%) converts via email; A (25%) stalls after three browses; AR gave +18%.
WEEK7 · TO PI C3 · PATH A ND F LO WA NA LYSI S
P AR TB · L ES SON2 · NAVI G AT IONP AT H ANAL YSIS
Path and Flow Analysis Techniques
Topic 3 of 8 · Serves learning objective 2
IN ONE LINE
A funnel counts who reached a milestone; a flow shows the sequence they actually followed, with loops, detours
and dead ends that point to unmet needs.
Why T his Matters
At the terminal, 65% of passengers go directly to the gates while 35% detour into baggage services, and standard exit
metrics cannot explain it. In a traditional conversion funnel the aggregate drop-off looks straightforward: 60% of users
reach checkout, leaving 40% unaccounted for. But where did they go? A linear funnel forces a single predetermined
sequence and hides whether people abandoned, looped back to search or took a detour.
Funnel Against Flow
Split a single drop-off at the cart stage into its behavioural roots: 8% exit the session, 4% loop back to search and 3%
detour to external pages before returning. The data did not change; the lens did. A funnel enforces one hypothetical
sequence and measures volume at isolated steps. A flow visualisation models a directed graph of all active
sequences, capturing loops, detours and dead ends. Funnels answer how many reached a milestone; flows answer
what sequence users actually experienced. A loop signals hesitation or missing information, a detour an unfulfilled
need and an abrupt exit hard usability friction.
To build one, record each session as a sequence, for example home page, search, product, recipe inspiration, cart,
checkout, without forcing pre-assigned paths. Scale to 1,000 sessions, stack the sequences and group identical
paths by frequency: dense routes grow thick and rare ones stay as narrow threads. The result is a Sankey diagram, in
which link width encodes session volume: the bandwidth between node i and node j is proportional to the transitions
from i to j over the total, wᵢⱼ ∝ cᵢⱼ ÷ c_total. Three shapes matter: a forward-splitting stream (users' branching choices),
a backward-curving link (a loop where users re-evaluate) and a terminating downward stream (a dead end or exit).
FU NNELAGAINST FLO W , ANDTHEG RO CE RY DETOUR
A funnel hides where users went                                                      Three shapes in a Sankey diagram
reach checkout 60%                40% unaccounted for                                       Forward split
users branch at a decision
split the cart-stage drop into its behavioural roots:
Backward curve
8% exit the session                                                a loop: users re-evaluate
4% loop back to search
Downward end
3% detour to external pages, return                                                      a dead end or exit
link width ∝ transitions from i to j ÷ total transitions
funnel: how many reached a milestone
flow: what sequence they actually experienced
Grocery app, 1,000 sessions: 15% left the cart for a recipe page and came back
after embedding recipe suggestions in the cart: detour 15% → 2% · cart dwell time 12 → 8 minutes
checkout completion 60% → 68%
Figure 3.1 The percentages are the video's; the three cart-stage streams (8%, 4%, 3%) are shown as stated.
WEEK7 · TO PI C3 · PATH A ND F LO WA NA LYSI S
Worked Example: A Grocery Delivery Platf orm
Track 1,000 sessions on a grocery delivery platform. The funnel shows a 60% checkout rate, but the Sankey shows a
major detour: 15% of users who reach the cart page leave to browse a recipe inspiration page and return ten minutes
later to check out. A traditional view would read that exit as friction, but the timing shows users seeking meal
inspiration before buying: unassisted intent, with the cart not supporting meal planning, so users built a workaround.
The engineers embedded recipe suggestions in the cart rather than fighting the navigation. A post-launch flow
analysis confirmed the effect: the detour narrowed from 15% to 2%, average cart dwell time fell from 12 minutes to
eight and checkout completion rose from 60% to 68%. Optimise for true user pathways, not assumed linear models.
◈ KEYI DE A
Linear funnels assume one rigid path; directed graphs reveal actual loops and detours. Link thickness shows volume,
and detours often signal unfulfilled visitor needs, so redesigning around observed behaviour improves task
completion.
⚠ CO MMO NPITF ALL
Reading every exit from a step as lost conversion. Check where the users went and whether they came back before
calling it friction.
◎ E XAM POI NT ER
Record sessions as sequences, group identical paths by frequency, read the Sankey for splits, loops and dead ends,
then recommend a change that serves the detour.
◍ INP RAC TICE
Moving recipe suggestions into the cart shrank the detour from 15% to 2% and lifted checkout completion from 60%
to 68%.
QUICKREC AP · TOPIC3
Funnel: how many reached a milestone. Flow: the sequence they actually took.
Cart-stage drop split: 8% exit, 4% loop to search, 3% external detour.
Sankey link width ∝ transitions ÷ total; three shapes: split, loop, dead end.
Grocery case: detour 15% to 2%, dwell time 12 to 8 minutes, completion 60% to 68%.
WEEK7 · TO PI C4 · U NE XPE C TE D NA VI G ATI ON PATTE RNS
  - **4.** Spotting Unexpected Navigation Patterns
PA RT B · TO PI C4OF8 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
A spike in revisits does not say whether users are confused or comparing: only context, the page purposes and
the qualitative evidence tell you whether to fix it.
Why T his Matters
Passengers move repeatedly between check-in kiosks and an offline information display, an anxious loop, but raw
scan sequences and pause intervals cannot say whether this is friction or deliberate cross-referencing: context is the
diagnostic tool. On a website the issue shows up in page revisit counts. Most are low and uniform, then one page
spikes far above the baseline. The spike catches the eye but does not say whether it is friction or engagement: a user
returning to a page six times might be trapped in confusion, or might be a deliberate shopper comparing attributes. The
raw frequency graph is identical in both cases.
Reading Loops Saf ely
Web navigation is rarely linear: users loop backwards and forwards. In a session state diagram an unexpected pattern
appears as a tight bidirectional loop between two nodes, a focal point for structured investigation. Never assume it is
a usability bug to be suppressed: evaluate the page purpose, the information architecture and the user's goals. A
common misconception is that any high revisit rate means flawed design. In a software-as-a-service (SaaS)
application, users cycle between settings and integrations to verify configuration: intentional, diligent behaviour, not a
failure.
Worked Example: A Shoe Retailer
Session analytics show that 23% of shopping sessions contain a back-and-forth loop between the product page and
the size guide, against a baseline page-pair revisit rate of under 3%. On paper that looks like broken navigation.
Mapping the pages shows the product page is the decision hub and the size guide supplies what is needed to choose
a fit: users alternate to map international sizes against their shoe measurements. The root cause: the sizing tables do
not say which country standard is shown, so customers recheck out of uncertainty. A prominent header, "sizes shown
in UK sizes by default", cut product-to-size-guide revisits by 55%, from about eight times baseline to 3.5 times. It was
not eliminated, which is right, because genuine comparison is healthy.
Teams use a context decision tree: calculate the page-pair revisit rate; verify the pages' functional dependencies;
cross-reference qualitative feedback and session replays. If feedback shows doubt, fix the information design; if it
shows active task execution, preserve the flow. At scale, sequence pattern mining algorithms such as PrefixSpan
extract frequent repeating subsequences and surface hidden multi-step loops, but human judgement stays
indispensable: combine context with mining.
WEEK7 · TO PI C4 · U NE XPE C TE D NA VI G ATI ON PATTE RNS
THESIZE - GUIDE LO OPANDTHEDECISIONT RE E
Product page to size guide: a loop that needed context                                            The context decision tree
Baseline page-pair revisit rate                                                            1 Calculate the page-pair revisit rate
under 3%
Sessions with the loop (before)                                                            2 Verify the pages' functional dependencies
23%
3 Cross-reference feedback and session replays
After the header fix (3.5 × baseline)
about 10.5%
Feedback shows doubt                     Active task execution
23% against under 3%: about 8 times baseline
fix the information                      preserve the flow;
cause: sizing tables did not say which country standard was shown
design                           smooth transitions
fix: a header, “sizes shown in UK sizes by default”: revisits down 55%
not zero: genuine comparison is healthy and was preserved                         SaaS example: settings ↔ integrations is intentional checking
PrefixSpan mining finds repeating sequences at scale;
human judgement supplies the context
Figure 4.1 The after-fix rate of about 10.5% is computed from the video's 3.5 times a baseline of 3%.
◈ KEYI DE A
Raw revisit spikes do not indicate broken designs. Context shows where users are confused and where they are
comparing, and a targeted clarity label can fix the confusion while leaving genuine exploration intact.
⚠ CO MMO NPITF ALL
Treating a high revisit rate as a defect to remove. Eliminating healthy comparison behaviour damages the decision
path as well as the confusion.
◎ E XAM POI NT ER
Compute the page-pair revisit rate against baseline, state each page's purpose, bring in feedback and replays, then
decide: fix the information design or preserve the flow.
◍ INP RAC TICE
One header saying "sizes shown in UK sizes by default" cut size-guide revisits by 55% without touching the genuine
comparison.
QUICKREC AP · TOPIC4
A revisit spike is ambiguous: confusion and comparison look identical in the raw graph.
Shoe case: 23% of sessions against a baseline of under 3% (about eight times).
Root cause: no country standard shown; fix: a UK-sizes header; revisits down 55%.
Decision tree: revisit rate, page dependencies, feedback and replays; PrefixSpan at scale.
WEEK7 · TO PI C5 · LE A KA GEAGAI NST NATU RA LD RO P-O FF
P AR TC · L ES SON3 · FU NNEL L EAK AG EID ENT I FI C AT ION
Leakage Against Natural Drop-Off
Topic 5 of 8 · Serves learning objective 3
IN ONE LINE
Never judge a drop-off against zero: judge it against that step's own baseline, and flag a leak only when it rises
significantly above it, for example beyond the mean plus two standard deviations.
Why T his Matters
At the terminal, gate entries plummet from 90% to 60% after a software patch: twelve weeks of steady 90%
completion became 60% overnight, and mistaking that system friction for commuter disinterest would be costly.
Online, a subscription service monitors its pipeline weekly for over a year. 30% of users select a plan but drop off
before payment. Many teams would call that a defect, but because it stayed stable across 52 consecutive weeks it is
the operational baseline for natural friction. Then the payment-step drop-off jumps from 30% to 55%. Knowing the
baseline, the team treated a 25-point surge as an immediate failure: a third-party payment gateway outage was silently
declining one card network's transactions. The baseline localised the incident within 24 hours.
AS TA BLE BA SE LI NE , AJUMPANDANA LE RT LI MIT
Drop-off at the payment step against its own baseline                                              Natural drop-off against leakage
60%                                                                               55%
Natural drop-off
expected, predictable, structurally stable: the baseline mean μ
40%
upper alert limit 33% (30 + 2 × 1.5)
Leakage
baseline 30%                      current rate − μ is significantly above zero
20%
1 verify data integrity
0%                                                                                      2 check system logs for disruptions
time (the series is schematic: only 30%, 55%, 33% and σ = 1.5% are the video's)
3 review recent UX changes and deployments
a 25-point jump above the baseline is a leak;
the steady 30% is natural friction                               4 confirm recovery below the 2σ limit after the fix
each step has its own baseline: use rolling baselines for seasons and growth
Figure 5.1 The plotted series is schematic; the 30%, 55%, 1.5% and 33% values are the video's.
Def ining Natural Drop-Of f and Leakage
Natural drop-off is the baseline exit rate under steady-state conditions: expected, predictable and structurally stable.
It is the historical sample mean μ over a stable window, such as 90 days, excluding known incidents and major
promotional distortions. Leakage is an unexpected, abnormal shift away from that baseline: it exists if and only if the
current rate minus μ is significantly greater than zero, whatever the raw percentage (50% may be healthy at a high-
friction sign-up step but alarming at a confirmation button). Picture a funnel as a water bucket: evaporation is natural
drop-off, a crack is leakage. Every step has its own baseline: comparing 25% at account activation with 10% at email
verification is meaningless.
WEEK7 · TO PI C5 · LE A KA GEAGAI NST NATU RA LD RO P-O FF
Worked Example: T he T wo-Sigma Alert
To automate detection without relying on subjective observation, build a statistical control threshold from the sample
standard deviation σ of the historical drop-off rates, with an upper alert limit at the baseline mean plus two sigma: any
point reaching it is flagged as significant leakage. For the subscription funnel, with a 90-day baseline mean of 30% and
a standard deviation of 1.5%, the limit is 30 + 2 × 1.5 = 33%. The 55% result exceeds 33%, which triggers the alert.
When an alert fires, follow a systematic diagnostic workflow:
#          Step                                            Detail
  - **1.** Verify data integrity                           Rule out reporting errors
  - **2.** Check system logs                               Look for technical disruptions such as gateway outages
  - **3.** Assess recent changes                           User-experience changes and deployments
  - **4.** Confirm recovery                                After the fix, watch the drop-off return safely below the two-sigma
threshold
For evolving systems, use rolling baselines that adjust to seasonal trends and organic growth. Automating detection
with statistical thresholds and focusing engineers on deviations from baseline turns conversion noise into operational
intelligence.
◈ KEYI DE A
Stable drop-off is normal friction. True leakage occurs only when drop-off rises significantly above its historical
baseline, and a breach of the mean-plus-two-sigma limit signals significant leakage.
⚠ CO MMO NPITF ALL
Calling a stable 30% drop-off a defect, or comparing the drop-off of two different steps. Each step has its own
baseline.
◎ E XAM POI NT ER
Compute μ and σ over a stable window, set the limit at μ + 2σ, compare the current rate with it, then run the four
diagnostic steps.
◍ INP RAC TICE
Because the 30% baseline was known, a 55% payment-step drop-off pointed to a gateway outage within 24 hours.
QUICKREC AP · TOPIC5
Natural drop-off = baseline mean μ over a stable window; leakage = current rate significantly above μ.
Water-bucket picture: evaporation is normal, a crack is a leak.
Upper alert limit = μ + 2σ = 30 + 2 × 1.5 = 33%; 55% breaches it.
Workflow: data integrity, logs, recent changes, confirm recovery; use rolling baselines.
WEEK7 · TO PI C6 · RO O T-C AU SI NG FU NNE L LE A KA GE
  - **6.** Root-Causing Funnel Leakage
PA RT C · TO PI C6OF8 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
Find what changed, isolate who is affected, combine numbers with qualitative evidence, then fix and re-measure:
a fix is only a hypothesis until the data confirms it.
Why T his Matters
At the express terminal gates, hundreds of travellers are stranded, and an engineer finds the failure hits only users on
older smartphone operating systems. Resolving critical drop-offs needs structured investigation, not guessing.
Confirming that checkout conversion fell from 42% to 34% is only the beginning: that is a relative decline of about 19%
(the video says 18%). App deployments, API updates and traffic surges overlap in time, and without a method teams
chase false leads while revenue keeps leaking.
T he Four-Step Framework
Step 1: map what changed. Leakage rarely occurs spontaneously: system releases, traffic shifts or third-party
changes almost always come first. Place every deployment log and traffic shift beside the exact onset timestamp of
the drop; this bounds the investigation, and events after the leak began are filtered out. Step 2: isolate the affected
segment. A leak rarely hits all users equally, so split the funnel by device, operating system or traffic source to narrow
the suspects. Step 3: combine quantitative and qualitative evidence. When the numerical drop in one segment lines
up with error logs and support tickets, a hypothesis becomes a confirmed diagnostic fact. Step 4: apply a targeted fix
and validate it by measurement. This pipeline removes guesswork, shortens investigation and secures durable
revenue recovery.
THEE LE CT RO NICS RE TA I LE R' SCASE
Four-step root-cause framework, with the electronics retailer's case
1 What changed?                             2 Which segment?                       3 Combine the evidence                              4 Fix and measure
app update 3.2.1 went live                     iOS 11 devices: a 65%                   conversion 14.2% → 4.9%;                          hotfix: iOS 11 conversion
six hours before the drop                      drop; current iPhones                     taps not registering; 20                        back to 14.1% after two
normal                                     tickets                                          hours
iOS 11 checkout conversion                                                                         Five whys
1 Conversion dropped: the payment button was unresponsive
before the update                                                               14.2%
2 Update 3.2.1 altered the touch event bindings
after the update                              4.9%
3 The code was incompatible with iOS 11
after the hotfix                                                                14.1%           4 Automated QA skipped legacy devices
the drop is relative: 14.2 → 4.9 is about 65%                            5 The test suite excluded older OS images: the true root cause
correlation is not causation: require segment alignment, and confirm every fix with measurement
Figure 6.1 The conversion rates, the 65% drop and the timings are the video's.
WEEK7 · TO PI C6 · RO O T-C AU SI NG FU NNE L LE A KA GE
Worked Example: App Update 3.2.1
An electronics retailer's checkout conversion crashes by 20% after app version 3.2.1. Step 1: the update deployed six
hours before the drop. Step 2: current iPhones are normal, but legacy models on iOS 11 suffer a 65% drop. Step 3: iOS
11 conversion fell from 14.2% to 4.9%, session reviews show checkout taps failing to register and 20 support tickets
report an unresponsive payment button: the update broke touch-event binding on legacy systems. The five whys go
further: the button was unresponsive; update 3.2.1 altered the touch-event bindings; the code was incompatible with
iOS 11; automated quality assurance skipped legacy devices; the test suite excluded older operating-system images.
The true root cause is a gap in the testing architecture. Step 4: a hotfix restores the legacy handlers and the test suite
is updated; two hours later iOS 11 conversion is back from 4.9% to 14.1%, and the measurement closes the loop.
Pitf alls and Coordination
In an organisation, parallel workflows run at once: product analytics isolates segments, engineering investigates the
release scope, quality assurance isolates error logs and customer support collects complaints, and an incident
commander unifies them into one diagnostic matrix. Two pitfalls matter. First, temporal correlation is not causation: a
release and a leak that coincide do not prove the release caused it, and true causation needs segment alignment (if an
update changed Android navigation but checkout drops equally on all devices, the deployment is a false lead). Second,
deploying a fix does not complete the job: without re-measurement it is only a hypothesis, and hidden failure modes
such as rollbacks or caching glitches stay invisible.
◈ KEYI DE A
Coinciding events create false leads. Causation requires matching deployment times and affected user groups;
combining user data with error logs isolates the failure point; and measuring performance afterwards confirms real
recovery.
⚠ CO MMO NPITF ALL
Blaming the nearest release without checking that the affected segment matches, or stopping when the fix is
deployed instead of when the metric has recovered.
◎ E XAM POI NT ER
Name the four steps in order, give one piece of evidence for each, state the root cause with the five whys, then say
how the fix will be measured.
◍ INP RAC TICE
The leak was isolated to older phones running legacy operating systems, which is why a blanket manual check at
the gates was never the real fix.
QUICKREC AP · TOPIC6
Four steps: what changed, which segment, combine evidence, fix and validate.
iOS 11: 14.2% to 4.9% after update 3.2.1; hotfix returned it to 14.1% in two hours.
Five whys ends at a testing gap: QA skipped legacy devices.
Correlation is not causation; a fix is a hypothesis until re-measured.
WEEK7 · TO PI C7 · BE HA VI OU RA LAGAI NST DEMOG RA PHI C
P AR TD · L ES SON4 · B EHAVI OUR AL S EG M ENT AT ION
Behavioural Against Demographic Segmentation
Topic 7 of 8 · Serves learning objective 4
IN ONE LINE
Demographics say who a customer is; behaviour says what they will do, so behavioural segments, updated in
real time, predict and drive conversion far better.
Why T his Matters
Two commuters of identical age, residence and career status approach the express concourse, yet one goes straight
to full-price express boarding while the other waits only for promotional notifications: static demographics failed to
predict their actions. Every digital touchpoint relies on segmentation, from recommendations to promotional pricing,
and if the customer view is flawed even the best marketing engine wastes budget. Take two customers, both 28-year-
old women living in Pune earning ₹60,000 a month. On paper they share a cohort bucket and, a traditional system
assumes, the same preferences and discount sensitivity.
IDENTICAL PRO FI LE S , O PPO SITE BE HAVIOU R, ANDTWO PI PE LI NES
Same demographics, opposite behaviour                                               Overnight batch against real time
Batch (legacy)
both: 28 years old · live in Pune · earn ₹60,000 a month
browses 5 min, adds 3 items, leaves
batch job at 2 a.m. → abandonment email ten hours later
Customer A                                     Customer B                                        the customer has moved on
buys only in 20%-off                           buys at full price four
clearance events;                            times a year; no codes;
abandons full-price carts                       writes detailed reviews                                  Real time (modern)
event stream captures the exit within milliseconds
state: browser → cart abandoner
A: clearance alerts · B: exclusive drops and the VIP tier                          pop-up with free shipping, or an email within one hour
treating them alike hurts both: a discount for B wastes margin;
full-price highlights do not convert A
15 to 30% more cart recovery than overnight batches
demographics say who; behaviour says what they will do                       sₜ = a continuous function of recent actions, session context and history
Figure 7.1 The two customers and the 15 to 30% recovery figure are the video's; the timing of the legacy email is as stated.
T wo Kinds of Segmentation
Their histories contradict the profile. The first buys only in 20%-off clearance events and abandons full-price carts; the
second buys at full price four times a year, never uses a code and writes detailed reviews. Treating them alike hurts
both. Demographic segmentation groups customers by static attributes (age, gender, location, income bracket, family
status): cheap and easy to collect, but weakly predictive of real-time buying decisions. Behavioural segmentation
groups customers by tracked actions over time (purchase frequency, discount sensitivity, browsing duration, cart
abandonment, engagement), which measures observable intent and predicts future actions far better, though it needs
tracking infrastructure and continuous processing. Demographics give a macro snapshot; behaviour gives the
precision for automated decisions. So the first customer gets clearance alerts, and the second gets exclusive product
drops and a VIP loyalty invitation.
WEEK7 · TO PI C7 · BE HA VI OU RA LAGAI NST DEMOG RA PHI C
Worked Example: Batch Against Real T ime
A customer browses for five minutes, adds three items to the cart and leaves. Legacy systems process segments in
overnight batch jobs at 2 a.m., so the cart-abandonment email arrives ten hours later and the customer has moved on.
Real-time behavioural pipelines replace batches: an event stream captures the exit within milliseconds and updates
the state from browser to cart abandoner, and the engine acts while intent peaks, with an exit-intent pop-up offering
free shipping or a message within an hour. When the customer buys, the profile is marked converted via the reminder.
Mathematically the segment sₜ is a continuous function of recent actions, session context and history; real-time
updates drive a 15 to 30% increase in cart recovery over overnight batches, a competitive edge in conversion,
efficiency and customer loyalty.
◈ KEYI DE A
Demographic profiles fail to reveal actual intent; tracking observed actions predicts future decisions. Event pipelines
evaluate recent actions and session context instantly, removing the latency of legacy batch systems.
⚠ CO MMO NPITF ALL
Assuming that customers who share every demographic field will respond to the same offer. They can behave
nothing alike.
◎ E XAM POI NT ER
State the business question, say whether static attributes or observed actions answer it, give the trade-off (cost
against precision) and name the update cadence the use case needs.
◍ INP RAC TICE
Two commuters with the same age, residence and career status behaved in opposite ways at the concourse: one
paid full price, the other waited for promotions.
QUICKREC AP · TOPIC7
Demographic: static, cheap, weakly predictive. Behavioural: dynamic, precise, predictive.
Same demographics, opposite behaviour: clearance buyer against full-price advocate.
Batch (2 a.m., ten hours later) against event stream (milliseconds, within one hour).
Real time gives 15 to 30% more cart recovery.
WEEK7 · TO PI C8 · BE HA VI OU RA L SE GME NTS FOR TA RG E TI NG
  - **8.** Using Behavioural Segments for Targeting
PA RT D · TO PI C8OF8 · SE RV ES LE A RNI NG O BJ EC TI VE4
IN ONE LINE
Match each behavioural segment's barrier with its own offer, and exclude segments that a discount would only
hurt, to raise revenue and protect brand equity.
Why T his Matters
A broadcast notification sends hundreds of passengers into the terminal's VIP lounge at once, because a blanket alert
went to every app user in the city network: the same offer reached high-value repeat travellers and price-sensitive
commuters alike. Now imagine one 20% discount email to the whole customer database. The deal hunter converts;
the casual browser opens it and does nothing; the loyal repeat customer ignores it, having normalised paying full price;
and the recent full-price buyer is frustrated at feeling penalised. A uniform message treats four behaviours as
identical and erodes lifetime value.
T he Four Segments and T heir Of f ers
Cart abandoners show about 95% purchase intent but stall at checkout over minor friction; they need gentle reminders
and minimal incentives. Browsers visit repeatedly without adding to the cart; their barrier is confidence and perceived
risk, so they need social proof or a first-purchase guarantee, not price cuts. Deal hunters run on price sensitivity and
urgency and respond to discounts, but over-discounting compresses margin. Loyal repeaters have high brand trust
and buy often at full price; discounts bring no extra volume, and they are motivated by recognition: exclusive tiered
access and VIP treatment. The best message combines the segment's demonstrated action, its main psychological
driver and a value proposition that removes friction without sacrificing equity. Real-time telemetry routes each session
through state-machine logic, so when a user abandons a high-value cart the matching offer goes out within hours.
M AT CHEDO FFE RS AGAINSTA BLA N KE TDISCOUNT
Four behavioural segments, four matched offers
Cart abandoners                                    Browsers                                     Deal hunters                               Loyal repeaters
95% purchase intent, stall                      visit repeatedly, never                       price and urgency driven                       high trust, full-price
at checkout                                      add to cart                                                                                  buyers
→ gentle reminder, minimal                       → social proof, first-                        → discounts (but watch                      → VIP early access, not a
incentive                               purchase guarantee                                   margin)                                      discount
Campaign revenue across 18,000 customers
Blanket discount (12% response)                                                                                                  $103,680
Matched offers                                     $15,000           $28,800                $44,000                      $35,100            $122,900 (+18.5%)
conversions: 2,000 × 15% · 8,000 × 8% · 5,000 × 22% · 3,000 × 18%
Loyal repeaters: VIP early access                                                          Same group, a 20% discount instead
18% convert: $35,100                                                            12% convert: $23,400 (a third less revenue)
Figure 8.1 The browsers' $28,800 and the deal hunters' 5,000 customers are the figures that make the four segments sum to $122,900
and 18,000.
WEEK7 · TO PI C8 · BE HA VI OU RA L SE GME NTS FOR TA RG E TI NG
Worked Example: An 18,000-Customer Campaign
Segment                                Customers                   Response    Conversions           Revenue
Cart abandoners                        2,000                       15%         300                   $15,000
Browsers                               8,000                       8%          640                   $28,800
Deal hunters                           5,000                       22%         1,100                 $44,000
Loyal repeaters (VIP early             3,000                       18%         540                   $35,100
access)
Total, matched offers                  18,000                      —           2,580                 $122,900
Under a generic blanket discount, a flat 12% response gives $103,680, so the matching framework lifts revenue by
$19,220, or 18.5%. The loyal-repeater group shows why exclusion matters. Had they received the standard 20%
discount instead of VIP early access, their conversion would fall to 12%, giving only $23,400 and cutting that
segment's revenue by about a third (the video says 31%). Discounting full-price buyers triggers buyer's remorse and
erodes brand prestige; excluding them from discounts protects long-term customer equity. Behavioural segmentation
is never static: browsers become repeaters and loyalists turn price-sensitive in economic shifts, so continuous audits
of transaction data and firm exclusion rules keep targeting precise. Aligning tailored messages with observable
behaviour maximises immediate campaign profit while guarding long-term brand equity.
◈ KEYI DE A
Blanket emails treat distinct customers identically and damage brand value. Monitor actual actions, not static
profiles; each signal reveals a specific barrier, and unnecessary discounts erode margins and frustrate loyal full-price
buyers.
⚠ CO MMO NPITF ALL
Offering the same discount to everyone, or leaving the segment rules unchanged while behaviour shifts.
◎ E XAM POI NT ER
For each segment give the observable signal, the barrier and the matched offer, then say who should be excluded
from the discount and why.
◍ INP RAC TICE
A blanket alert sent every app user to the VIP lounge at once; a segmented alert would have reached only the high-
value repeaters it was meant for.
QUICKREC AP · TOPIC8
Four segments: cart abandoners, browsers, deal hunters, loyal repeaters.
Offers: reminder, social proof or guarantee, discount, VIP recognition.
Matched offers: $122,900 against $103,680 for a blanket discount (+18.5%).
Excluding loyal repeaters from discounts protects revenue and brand equity.
WEEK7 · CO NSO LI D ATI ON
Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO           What you should now be able to do                                                                         Where it was covered
  - **1.** Map a customer's journey across touchpoints using data                                                    Topics 1–2 · Figs 1.1, 2.1
  - **2.** Analyse on-site navigation paths to understand user behaviour                                             Topics 3–4 · Figs 3.1, 4.1
  - **3.** Identify and root-cause funnel leakage                                                                    Topics 5–6 · Figs 5.1, 6.1
  - **4.** Segment users based on behaviour and apply the segments to targeting                                      Topics 7–8 · Figs 7.1, 8.1
The Module in Brief
Module 7 changes how you see your customers. A journey spans many touchpoints across time, and one session
rarely tells the whole story: the ad, the friend's mention, the direct search and the purchase two weeks later are one
story, not four separate visits. Flow analysis shows the path people actually take, including detours such as cart, then
recipe page, on a grocery app: the kind of path a funnel alone would hide. Leakage is a high drop-off measured against
your own normal baseline, not the ordinary natural drop-off: a steady 30% is normal, and 55% is a leak because it is far
higher. Last, behavioural segments, which describe what people actually do, usually beat demographic ones, because
two customers can share every demographic field and still behave nothing alike.
THEMODU LE AT AG LA NCE
From a single session to the whole customer relationship
Map                                Follow                                 Diagnose                                 Target
stitch events by user ID            flows and loops show the                  leakage is a rise above               behavioural segments get
across sessions, days               paths people really take                the baseline; root-cause                  matched offers and
and channels                                                                       it                                exclusions
one session rarely tells the whole story: what people do beats who they are
Understand customer friction, then improve journeys using behavioural data
Figure M1 Four steps, one aim: understand customer friction and improve journeys with behavioural data.
WEEK7 · CO NSO LI D ATI ON
Glossary and Self-Check
Term                                   Definition                                                                      Topic
Attribution model                      The rule for sharing credit for a conversion across touchpoints                 1
Behavioural segmentation               Grouping customers by observed actions such as purchase frequency and           7, 8
discount sensitivity
Cart abandoner                         A customer with high purchase intent who stalls at checkout                     8
Context decision tree                  Revisit rate, page dependencies, then feedback and replays, to decide whether   4
a loop is a problem
Customer journey                       A customer's events across stages, sessions, devices and days                   1
Demographic segmentation               Grouping customers by static attributes such as age, location and income        7
Equal-weight attribution               Credit divided equally among all touchpoints                                    1
Term                                   Definition                                                                      Topic
Exclusion rule                         A rule that keeps a segment out of a campaign to protect margin or brand        8
equity
Five whys                              Asking why repeatedly to move from a symptom to the root cause                  6
Flow analysis                          Modelling all the sequences users follow, including loops, detours and dead     3
ends
Funnel leakage                         A drop-off significantly above its historical baseline                          5
Journey map                            An ordered record of timestamp, channel and event for one user ID               2
Last-click attribution                 All the credit to the final touchpoint                                          1
Natural drop-off                       The expected, stable exit rate at a step under steady conditions                5
Term                                   Definition                                                                      Topic
Real-time pipeline                     An event stream that updates a customer's segment in milliseconds               7
Role-based attribution                 Credit set by each touchpoint's stage, for example 20%, 40%, 40%                1
Root cause                             The underlying defect that explains a leak, found after a symptom is isolated   6
Sankey diagram                         A flow chart in which link width encodes session volume                         3
Sequence mining                        Algorithms such as PrefixSpan that extract frequent repeating paths             4
Touchpoint                             A discrete point of contact within a journey stage                              1
Upper alert limit                      The baseline mean plus two standard deviations                                  5
WEEK7 · CO NSO LI D ATI ON

### Self-Check
Ungraded practice. Answer from memory first, then check.
Q1 Why is a single-session view misleading for the backpack purchase?
It credits only the last click. The purchase ended a 12-day journey (ad on day 1, recommendation, search and browsing, email on
day 12), and the earlier touchpoints built the intent.
Q2 Share $100 across the four touchpoints under last-click, equal-weight and role-based attribution.
$100 to the email; $25 each; and 20%, 40%, 40% by stage. Last click would wrongly suggest defunding the social ad, starving the
pipeline.
Q3 What makes a journey map, and what did aggregating 10,000 of them reveal?
Timestamped channel events linked by one user ID, plotted as days against channels. Cluster B (35%) converts through email;
cluster A (25%) browses three times and vanishes: a stall point an AR feature lifted by 18%.
Q4 How does a flow differ from a funnel, and what are the three Sankey shapes?
A funnel counts who reached a milestone; a flow shows the sequences they followed. Shapes: a forward split (choice), a backward
curve (a loop) and a downward end (a dead end).
Q5 23% of sessions loop between the product page and the size guide. Is that a problem?
Not by itself: it needs context. Check the page-pair revisit rate, the pages' dependencies and feedback or replays. Here the size
tables did not name the country standard; a UK-sizes header cut revisits by 55% and kept the healthy comparison.
Q6 A step's baseline is 30% with σ = 1.5%. Find the alert limit and say whether 55% is a leak.
30 + 2 × 1.5 = 33%; 55% exceeds it, so yes. It is 25 points above baseline, a sign of failure and not normal friction.
Q7 Checkout conversion falls from 42% to 34%. Find the relative decline and name the four root-cause steps.
(42 − 34) ÷ 42 = about 19%. Map what changed; isolate the segment; combine quantitative and qualitative evidence; fix and validate
by measurement.
Q8 Why is "the update shipped just before the drop" not enough to blame the update?
Correlation is not causation. Causation needs segment alignment (the affected users must match what the update changed),
converging evidence and a re-measurement after the fix.
Q9 Why did two 28-year-old women in Pune on ₹60,000 a month need different offers?
Demographics say who, behaviour says what they do. One buys only in 20%-off clearances; the other pays full price four times a
year, never uses codes and writes reviews: clearance alerts for one, exclusive drops and the VIP tier for the other.
Q10 Why do matched offers beat a blanket discount, and what happens if loyal repeaters get a 20% discount?
$122,900 against $103,680 (+18.5%). Loyal repeaters convert at 18% with VIP early access ($35,100) but only 12% with a discount
($23,400), so excluding them from discounts protects revenue and brand equity.
