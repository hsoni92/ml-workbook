# Module 1: Introduction to E-Commerce Analytics & the E-Commerce Analytics Value Chain

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
  - **1.** E-Commerce Business Models
1.1   D2C vs Marketplace Economics
1.2   Subscription Commerce and Churn Analytics
1.3   E-Commerce in the Indian Context
  - **2.** The Analytics Value Chain
2.1   Mapping the Five-Stage Analytics Value Chain
2.2   From Insight to Action: The Data-to-Action Loop
  - **3.** Events, Users and Sessions
3.1   Events: The Building Block of Analytics
3.2   Users, Sessions and Identity Resolution
  - **4.** Event Taxonomy and Tracking Plans
4.1   Designing an Event Taxonomy
4.2   Building a Tracking Plan

## Contents
TOPIC 1.1
D2C vs Marketplace Economics
Revenue splits, data ownership and the blended-channel strategy
Two dominant models define how products reach consumers online. In a direct-to-consumer (D2C) model the brand owns the
entire transaction — storefront, checkout and fulfilment. In a marketplace model, a platform such as Amazon or Flipkart
aggregates sellers and handles distribution, charging a commission on every sale. The economic difference between the two is
significant.
Revenue Comparison — Noise Headphones at &rupee;2,999
D2C CHANNEL                                                  MARKETPLACE CHANNEL
Selling price: &rupee;2,999                                         Selling price: &rupee;2,999
Payment-gateway fee (2.5 per cent): −&rupee;75                      Commission (15 per cent): −&rupee;450
Gateway fee (2.5 per cent): −&rupee;75
Net revenue: &rupee;2,924
Net revenue: &rupee;2,474
The margin difference of &rupee;450 per unit widens further once repeat purchases are factored in. On a D2C store the brand
captures the buyer’s email address and phone number; on a marketplace the platform shields the buyer’s identity, limiting the
brand’s ability to market to that customer again.
KEY INSIGHT — REPEAT-RATE ECONOMICS
A 12 per cent repeat-purchase rate on D2C translates to roughly 25 per cent more cohort revenue over time than the same
cohort routed through a marketplace, because repeat buyers incur no fresh acquisition cost.
Blended Customer Acquisition Cost
Most brands run both channels simultaneously. The combined cost of acquiring a customer across all channels is expressed as
blended CAC — total marketing spend divided by total new customers acquired across D2C and marketplace together. If the
marketplace drives high volumes at low unit margins while D2C captures fewer but more profitable repeat buyers, the blended
figure guides where incremental budget should flow.

## Contents
The Blended-Channel Strategy
Rather than committing entirely to one model, an effective growth strategy uses each channel for the stage of the customer
journey it serves best. The marketplace provides discovery and volume — consumers already trust the platform, search within it
and convert with minimal friction. Once a buyer discovers the brand, the goal shifts to drawing them into the D2C store for loyalty
and retention, where the brand controls the relationship and retains the full margin.
FIGURE — BLENDED-CHANNEL FUNNEL
STAGE 1 STAGE 2 STAGE 3
Marketplace                                           Bridge                                         D2C Store
→                                                 →
Discovery, trust, first purchase                Insert card, QR code, loyalty offer             Repeat purchase, full margin, owned
data
COMMON PITFALL
Treating D2C and marketplace as competing channels rather than complementary stages. Marketplace sales are not lost
margin — they are the top of a funnel that feeds long-term D2C profitability.
SECTION 1.1 RECAP
D2C retains &rupee;2,924 per unit vs &rupee;2,474 on a marketplace for a &rupee;2,999 product.
Marketplaces shield buyer identity; D2C captures email and phone for re-marketing.
A 12 per cent D2C repeat rate generates roughly 25 per cent more cohort revenue.
Blended CAC combines acquisition spend across all channels for a single diagnostic metric.
Use the marketplace for discovery and volume; migrate repeat buyers to D2C for margin and data.

## Contents
TOPIC 1.2
Subscription Commerce and Churn Analytics
Recurring revenue, churn mechanics and cohort-level diagnostics
Subscription commerce converts a one-time purchase into a recurring revenue relationship. In every billing cycle the subscriber
faces a binary decision — renew or churn. Unlike traditional retail, where each sale is independent, subscription health is
measured by how many customers remain active over time.
The Mathematics of Churn
If a business starts with 1,000 subscribers and loses 15 per cent each month with no new additions, the base is depleted in
roughly seven months. The formulas governing subscription health are straightforward:
Lost ÷ Start × 100                              100% − Churn                                    Active × Price
Churn Rate                                      Retention Rate                                  MRR
Worked Example — Meal-Kit Service
Metric                                                     Value
Price per month                                            &rupee;999
Starting subscribers                                       1,000
Cancellations in month 1                                   150
Churn rate                                                 150 ÷ 1,000 × 100 = 15 per cent
Retention rate                                             100% − 15% = 85 per cent
MRR after month 1                                          850 × &rupee;999 = &rupee;8,49,150
KEY INSIGHT — COMPOUNDING LOSS
A seemingly modest 15 per cent monthly churn compounds rapidly. After three months only about 614 of the original
1,000 subscribers remain (1,000 × 0.85³). Small improvements in retention yield outsized revenue impact.

## Contents
Cohort Stacking and Blended-Churn Traps
A cohort is a group of subscribers who started in the same month. As new cohorts join each month, the active subscriber count
at any point is the sum of surviving members from every prior cohort — a concept called cohort stacking.
Consider four successive monthly cohorts (June through September). Each begins at a different size and decays at its own rate.
The overall subscriber total at any date is the sum of survivors across all four cohorts. This is why blended churn — total
cancellations divided by total active subscribers — can be dangerously misleading.
FIGURE — BLENDED CHURN MASKS COHORT-LEVEL REALITY
SAAS EXAMPLE — BLENDED VIEW                                                    COHORT-LEVEL VIEW
Overall monthly churn: 8 per cent                                        Months 1–2 churn: 20 per cent
LOOKS ACCEPTABLE                                                         Month 6+ churn: 2 per cent
EARLY-STAGE CRISIS HIDDEN BY MATURE SURVIVORS
In this SaaS example, the blended 8 per cent figure averages a severe early-stage churn of 20 per cent with a healthy 2 per cent
among long-tenured users. Cohort analysis reveals the true shape of the problem.
Diagnostic Zones
Zone                Timeframe            Likely Root Cause
Early churn         Months 1–2           Onboarding failure — the customer never experienced the product’s core value
Late churn          Month 6+             Pricing fatigue, feature stagnation or competitive substitution
PRACTICAL TIP
Always analyse churn at the cohort level before acting on blended figures. Early-churn problems demand onboarding
improvements; late-churn problems call for pricing, feature or engagement interventions.
SECTION 1.2 RECAP
Subscription revenue hinges on the binary renew-or-churn decision each billing cycle.
Churn rate = lost ÷ starting subscribers × 100; MRR = active × price.
At 15 per cent monthly churn, a 1,000-subscriber base is depleted in roughly seven months.
Blended churn can mask severe early-stage attrition behind healthy long-tenured cohorts.
Diagnose early churn (months 1–2) as onboarding failure; late churn (month 6+) as pricing or fatigue.

## Contents
TOPIC 1.3
E-Commerce in the Indian Context
Market models, FDI regulations and quick-commerce economics
India’s e-commerce landscape is shaped by three principal models, each with distinct operational and data characteristics:
Model                             Examples                        Data Ownership                           Capital Need
Marketplace                       Amazon, Flipkart                Platform holds buyer data                Moderate
Inventory-led / D2C               Licious, Mamaearth              Brand owns full dataset                  High
Quick commerce                    Blinkit, Zepto                  Platform holds buyer data                Very high
FDI Regulations and the Marketplace Constraint
Indian foreign-direct-investment rules impose a critical structural constraint: foreign-funded entities must operate as pure
marketplaces. They cannot hold inventory, control pricing or favour affiliated sellers. This regulation forces global players such as
Amazon India into a marketplace-only model, shaping the competitive landscape fundamentally.
Quick-Commerce Economics — The Dark Store
Quick commerce promises delivery within 10–30 minutes by operating from dark stores — small fulfilment centres located in
densely populated urban areas, stocked with a curated range of fast-moving products. The economics are location-dependent:
&rupee;10–20 L                                                      50–100
Setup cost per dark store                                           Orders per day to break even
COMMON PITFALL
Quick commerce is not universally viable. Its breakeven depends on order density, which is achievable only in dense urban
pockets. Expanding into lower-density areas pushes per-order costs above sustainable levels.

## Contents
Product–Model Fit
Choosing the right model is not a matter of preference; it is determined by the product category, capital availability, margin
structure and customer relationship requirements. The transcript presents a simple decision framework:
Product / Brand                           Recommended Model               Rationale
Phone case (commodity)                    Marketplace                     Low margin, high volume; discovery via existing platform traffic
Mamaearth (differentiated brand)          D2C                             Brand story, customer education, full margin and data ownership
ONDC — The Protocol Layer
The Open Network for Digital Commerce (ONDC) is a government-backed protocol designed to interoperate across e-commerce
platforms, analogous to what UPI achieved for payments. Under ONDC, a buyer on one application can discover and purchase
from a seller listed on a different application. This protocol challenges the data and traffic advantages held by incumbent
marketplaces by decoupling discovery from fulfilment.
REMEMBER
Two misconceptions are common: (1) that quick commerce can scale nationally — it remains limited to dense urban
areas; and (2) that one model fits all products — product–model fit depends on margin structure, capital and relationship
needs.
SECTION 1.3 RECAP
India’s e-commerce runs on three models: marketplace, inventory-led/D2C and quick commerce.
FDI rules restrict foreign-funded entities to marketplace-only operations in India.
Dark stores cost &rupee;10–20 lakh to set up and need 50–100 daily orders to break even.
Product–model fit is determined by margin, capital and customer-relationship needs.
ONDC decouples discovery from fulfilment, functioning as a UPI-like protocol for commerce.

## Contents
TOPIC 2.1
Mapping the Five-Stage Analytics Value Chain
From data creation to business reporting
E-commerce analytics is not a single activity; it is a sequential chain of five stages, each depending on the one before it. A break
at any stage propagates downstream, rendering all subsequent outputs unreliable.
FIGURE — THE FIVE-STAGE VALUE CHAIN
STAGE 1 STAGE 2 STAGE 3 STAGE 4 STAGE 5
Created                    Collected                     Processed             Analysed                    Reported
Events generated   →       Captured via SDKs      →            Cleaned,     →    Queried for      →        Dashboards and
by user actions                or APIs                     transformed,          patterns                    insights
modelled
Three Data Sources
Every e-commerce analytics pipeline draws from three primary data sources:
WEB / APP EVENTS                                   TRANSACTIONS                           PRODUCT CATALOGUE
Page views, clicks, searches, scroll               Orders, payments, refunds,             SKU details, prices, categories,
depth, add-to-cart actions                         cancellations                          inventory counts
Worked Example — Myntra Search
A shopper searches for “red sneakers” on Myntra. At Stage 1 the search event is created in the app. At Stage 2 it is collected by
an analytics SDK and sent to a data warehouse. At Stage 3 the raw event is processed — cleaned, deduplicated and joined with
the product catalogue. At Stage 4 an analyst analyses the query to identify search-to-purchase conversion. At Stage 5 the finding
is reported on a dashboard showing trending search terms and their revenue contribution.

## Contents
The Backward Diagnostic Algorithm
When a dashboard metric looks wrong, the instinct is to question the report itself. The correct approach is to work backwards
through the chain: start at the reporting layer and test each predecessor stage until the break is found. If the report looks odd,
check whether the analysis query is correct. If the query is correct, check whether the processed data is clean. If the data is clean,
check whether collection captured every event. If collection is complete, check whether the event was created at all.
KEY INSIGHT — SEQUENTIAL DEPENDENCY
A broken link at any stage propagates forward through every subsequent stage. Fixing a reporting issue without tracing it
back to its source stage produces a cosmetic repair, not a genuine solution.
Modern Data Stack Mapping
Each stage in the value chain maps to a specific tool category in the modern data stack:
Stage                           Role                                          Tool Examples
Created                         Event generation                              App code, front-end SDK
Collected                       Ingestion                                     Segment, mParticle
Processed                       Transformation                                BigQuery, Snowflake, dbt
Analysed                        Querying                                      SQL queries, notebooks
Reported                        Visualisation                                 Looker, Tableau, Power BI
SECTION 2.1 RECAP
The analytics value chain has five sequential stages: Created → Collected → Processed → Analysed → Reported.
Three data sources feed the chain: web/app events, transactions and the product catalogue.
A break at any stage propagates downstream, corrupting all subsequent outputs.
Diagnose metric issues by working backward from the report to the creation stage.
Each stage maps to a tool category in the modern data stack (Segment → BigQuery/dbt → Looker).

## Contents
TOPIC 2.2
From Insight to Action: The Data-to-Action Loop
Closing the gap between analytics and business outcomes
Traditional analytics operates in a linear mode — data flows from collection through analysis to a report, answering the question
“what happened?” But knowing what happened is only valuable if it leads to a change. The data-to-action loop converts analytics
from a passive reporting function into a continuous improvement cycle with four stages:
FIGURE — THE FOUR-STAGE ACTION LOOP
STAGE 1 STAGE 2 STAGE 3 STAGE 4
Notice                            Analyse                        Decide                           Act
→                                 →                               →
Spot the anomaly or trend           Diagnose the root cause       Choose and prioritise the        Implement, measure,
fix                          repeat
Worked Example — Mobile Checkout Abandonment
A mobile e-commerce team notices a 30 per cent abandonment rate at the delivery-date selection step. They analyse session
recordings and identify that the calendar date picker is difficult to use on small screens. They decide to replace the calendar
widget with three preset buttons (“Tomorrow”, “In 2 Days”, “Pick a Date”). After acting on this change, abandonment at that step
falls from 30 per cent to 11 per cent.
KEY INSIGHT — HANDOFF RISK
In many organisations each stage of the loop is owned by a different team: data engineers notice, analysts diagnose,
product managers decide and developers act. Every handoff between teams introduces delay and context loss.
Minimising handoff friction is as important as the analysis itself.

## Contents
Prioritisation Frameworks
When multiple improvement opportunities emerge simultaneously, teams need a systematic way to decide which to tackle first.
Two widely used scoring frameworks help rank competing ideas:
ICE SCORE                                                                    PIE SCORE
(Impact × Confidence) ÷ Effort                                               (Potential × Importance) ÷ Ease
IMPACT = EXPECTED SIZE OF THE EFFECT; CONFIDENCE =                          POTENTIAL = ROOM FOR IMPROVEMENT; IMPORTANCE =
CERTAINTY OF THE ESTIMATE; EFFORT = RESOURCES                               TRAFFIC OR REVENUE VALUE; EASE = SIMPLICITY OF
REQUIRED                                                                    EXECUTION
Both frameworks convert qualitative judgment into a numerical ranking, enabling teams to compare opportunities on a consistent
scale rather than relying on intuition or seniority to break ties.
PRACTICAL TIP
Apply ICE or PIE scoring early in the “Decide” stage. A high-impact change with low confidence should be tested as a small
experiment before full roll-out, while a moderate-impact change with high confidence and low effort can be deployed
immediately.
SECTION 2.2 RECAP
Linear analytics answers “what happened?”; the action loop adds “what should we do?”
The four-stage loop: Notice → Analyse → Decide → Act.
Replacing a calendar picker with preset buttons cut mobile checkout abandonment from 30 per cent to 11 per cent.
Every handoff between teams introduces delay; minimising handoff friction is critical.
ICE and PIE scores convert competing improvement ideas into a comparable numerical ranking.

## Contents
TOPIC 3.1
Events: The Building Block of Analytics
Structured snapshots, naming conventions and idempotent safeguards
An event is a structured snapshot of a single moment in time. It is the fundamental unit of data in e-commerce analytics, and it
consists of three essential components:
Action                                           Name                                        Properties
The physical behaviour (e.g. tapping a button)   A consistent, standardised category label   Key–value pairs describing the details
Worked Example — Beauty Platform
When a shopper taps “Add to Bag” on a lipstick, the system records a structured event:
Field                                                                 Value
Event name                                                            cart_added
product_id                                                            NYK4471
price                                                                 &rupee;649
quantity                                                              1
category                                                              Makeup
The Naming-Consistency Problem
When engineering teams build different parts of a system without a unified standard, the same physical action generates multiple
different records. The front-end web team might log add_to_cart, the mobile team logs cart_added, and the backend
inventory team logs item_added. When a dashboard queries for a specific event name, it silently misses all actions logged
under the other names. Metrics break without any error message.

## Contents
The Idempotent Key
On mobile networks with patchy connectivity, a second problem arises. A user taps “Add to Bag” once, the request goes through,
but the network drops before the phone receives a confirmation. The application automatically retries, sending the exact same
request a second time. Without a safeguard, the database records two distinct events for a single user action, artificially inflating
metrics.
The solution is an idempotent key — a unique identifier assigned to the user’s intent at the exact millisecond of the tap. When the
server receives the first request it records the event. When the duplicate retry arrives with the same key, the server recognises it,
discards the duplicate and counts the action only once.
FIGURE — IDEMPOTENT-KEY FLOW
STEP 1 STEP 2 STEP 3
Tap                      →                      Sent                      →                         Retry
Key abc-123 assigned                              Server records event                         Same key → server discards
KEY INSIGHT
Structured events with standardised names ensure metrics aggregate correctly. Idempotent keys ensure each physical
action is counted exactly once, even on unreliable mobile networks.
SECTION 3.1 RECAP
An event has three components: action (behaviour), name (standardised label) and properties (key–value details).
Decentralised naming across teams causes silent metric fragmentation — dashboards miss unmatched event names.
Idempotent keys prevent duplicate events on patchy mobile networks by tying each action to a unique identifier.
Metrics reliability depends on both naming consistency and deduplication safeguards.

## Contents
TOPIC 3.2
Users, Sessions and Identity Resolution
The three-tier hierarchy, session timeouts and cross-device linking
Digital analytics is built on a strict three-tier nested hierarchy:
FIGURE — USER » SESSION » EVENT HIERARCHY
TIER 1 TIER 2 TIER 3
User                                        Session                                             Event
»                                                 »
Persistent identity (anonymous or                 Bounded visit (idle timeout)                  Atomic action (click, view, purchase)
known)
Events must belong to a session, and sessions must belong to a user.
Session Timeout — The 30-Minute Rule
Platforms such as Google Analytics 4 use a default 30-minute idle timeout. The clock is event-driven: it resets with every new
event, not from the initial page load. If a user triggers an event at 2:00 pm and another at 2:15 pm, the session extends to 2:45
pm. If no further action occurs by 2:45 pm, the session expires. A new event at 2:46 pm starts a fresh session.
The Cross-Device Identity Problem
A student browses a textbook website on their phone during lunch, triggering three events. That evening they return on a laptop
and complete a purchase, triggering five more events. The analytics system records two sessions from two different devices.
Without identity linking, the system treats these as two distinct users.
WITHOUT IDENTITY LINKING                                                        WITH IDENTITY LINKING
Reported users: 2                                                            Actual users: 1
User-based conversion: 1 ÷ 2 = 50 per cent                                   User-based conversion: 1 ÷ 1 = 100 per cent
FALSE — THE SAME PERSON MADE BOTH VISITS                                     CORRECT — A SINGLE BUYER ACROSS DEVICES

## Contents
Consequences of Double Counting
When the user count is artificially inflated, downstream financial metrics are distorted. Customer acquisition cost (CAC) appears
halved (the spend is divided across two reported users instead of one), making campaigns look deceptively cheap. Customer
lifetime value (LTV) is also halved, because the purchase value is split across two separate profiles. These errors lead to mis-
allocated marketing budgets and overvalued acquisition channels.
Deterministic vs Probabilistic Matching
Method             Mechanism                                      Accuracy                          Limitation
Deterministic      First-party identifiers (login ID,             100 per cent — zero               Only links sessions where the user authenticates;
email)                                         false positives                   misses anonymous pre-login behaviour
Probabilistic      ML models using shared IP, device              Statistical — introduces          Works on anonymous traffic but raises significant
type, browsing patterns                        uncertainty                       privacy concerns
Sessions-per-User Ratio — A Diagnostic Health Check
The sessions-per-user ratio (total sessions ÷ total unique users) is a quick diagnostic for identity resolution quality:
2–5                                                     < 1.5                                                    > 10
Healthy range — normal repeat visits                    Identity resolution likely broken — returning            Likely bot traffic or severe tracking errors
visitors not linked
SECTION 3.2 RECAP
Analytics data follows a strict hierarchy: User » Session » Event.
Sessions close after 30 minutes of inactivity; the clock resets with each new event.
Cross-device visits without identity linking inflate user counts and distort CAC and LTV.
Deterministic matching is 100 per cent accurate but requires authentication; probabilistic matching covers anonymous traffic with
statistical uncertainty.
A sessions-per-user ratio of 2–5 is healthy; below 1.5 signals broken identity resolution.

## Contents
TOPIC 4.1
Designing an Event Taxonomy
Naming conventions, the object–action pattern and governance
When different platforms track the same user action under different names, the central analytics dashboard cannot aggregate the
data. Consider a single action — completing a purchase — tracked four different ways across a company’s systems:
Platform                                         Event Name Used
Website                                          order_completed
iOS app                                          purchase_made
Android app                                      checkout_success
Legacy backend                                   transaction_confirmed
Fixing this after the fact requires complex SQL queries and custom transformation pipelines to map all four names onto a single
canonical event. This retroactive repair breaks historical continuity, delays business decisions and wastes weeks of engineering
time. The longer bad data accumulates, the more expensive the remediation.
The Event Taxonomy
An event taxonomy is a shared, documented dictionary that defines the structure of every event name and its properties before a
single line of tracking code is written. It functions as a database schema for product analytics.
The Object–Action Pattern
The naming rule is simple: lowercase letters, words separated by underscores, structured as object followed by action.
CORRECT                                                        REJECTED
cart_added                                                       add_to_cart (verb first)
product_viewed                                                   CartAdded (Pascal case)
order_completed                                                  CRT_ADD_ITEM (all caps)

## Contents
Property Naming Consistency
The naming convention must extend beyond event names to event properties. If the event name is standardised but property
names are inconsistent, downstream data remains fragmented. The same lowercase-underscore discipline applies:
Correct                    Rejected Variants
product_id                 productId (camelCase), ProductID (Pascal), prod-id (hyphenated)
item_price                 itemPrice, ITEM_PRICE, price-of-item
Governance — Taxonomy as a Release Gate
A taxonomy is only as effective as its enforcement. High-performing organisations treat taxonomy compliance as a hard release
gate. Before developers write tracking code, they propose new events in a shared repository or a specialised governance tool. The
proposal is reviewed against the taxonomy, and tracking code is validated during code reviews.
KEY INSIGHT — COST ASYMMETRY
Catching a naming error before launch costs almost nothing. Catching it a year later — after millions of inconsistent
records have accumulated — is catastrophic, requiring weeks of engineering time and broken historical comparisons.
COMMON PITFALL
Naming chaos does not happen because developers are careless. It happens because naming is decentralised. When
teams build in silos, each developer invents their own naming logic — some use Pascal case, some use hyphens, others
use all capitals. Without a shared dictionary, you do not have a data pipeline; you have a collection of independent naming
decisions.
SECTION 4.1 RECAP
Different teams using different names for the same action causes silent metric fragmentation.
An event taxonomy is a database schema for analytics — it defines every name and property before coding begins.
The object–action pattern uses lowercase and underscores: cart_added, product_viewed.
Property names must follow the same convention as event names to prevent downstream fragmentation.
Taxonomy compliance should be enforced as a hard release gate in the development process.

## Contents
TOPIC 4.2
Building a Tracking Plan
Pre-development contracts, three-column structure and automated validation
A tracking plan is not passive post-development documentation — it is an active, binding contract signed by three essential
stakeholders before any code is written: the business team (strategic goals), the analyst (required data structure) and the
developer (implementation).
The Three-Column Structure
Column             Purpose                                                          Example
Event Name         Identifies the system action; lowercase, past tense              product_viewed
Trigger            Defines the exact moment the event fires                         When the product detail page fully loads
Properties         Captures the context (key–value pairs)                           product_id, price, category
Worked Example — Fashion App “Save for Later”
A fashion application is launching a new save-for-later feature. The tracking plan row:
EVENT                                          TRIGGER                                    PROPERTIES
item_saved                                      User taps the bookmark icon on a              product_id — which items are
product card (not when the item loads         saved most
in the saved list)
category — fashion segment
analysis
screen_source — where the journey
began
COMMON PITFALL
Treating the tracking plan as a retrospective document created after development is complete. Writing a plan after coding
defeats its entire purpose — missing properties are discovered post-launch, forcing rework cycles.

## Contents
Plan-First vs Code-First Timelines
INCORRECT: CODE FIRST                                                        CORRECT: PLAN FIRST
Develop → Test → Launch → Discover missing data →                          Tracking plan → Develop against plan → Test → Launch →
Rework                                                                     Clean data from day one
EXPENSIVE POST-LAUNCH REPAIR CYCLE                                         NO REWORK; COMPLETE DATA FROM THE FIRST RELEASE
Automated Schema Validation
Advanced teams place an automated validation gate directly inside the data pipeline. When an event is fired from the application,
the validation engine checks it against the tracking plan in real time. If an event is missing a required property, contains an
incorrect data type or introduces an undocumented field, the system flags or rejects it immediately. This turns a multi-week data
disaster into a bug that is caught and resolved within hours of a release.
KEY INSIGHT
A tracking plan aligns business, analytics and engineering before code is written. Automated validation extends this
alignment into production, catching errors in real time rather than weeks after launch.
SECTION 4.2 RECAP
A tracking plan is a pre-development contract between business, analyst and developer.
The three-column structure specifies event name, trigger and properties for every tracked action.
Trigger definitions must be precise — “when the user taps the bookmark”, not “when the saved list loads”.
Plan-first development eliminates the costly discover–rework cycle of code-first approaches.
Automated schema validation gates catch tracking errors within hours, not weeks.

## Contents
Module Summary
This module established the foundational concepts of e-commerce analytics — from the business models that generate
the data, through the value chain that processes it, to the events, sessions and governance structures that ensure its
reliability.
D2C vs Marketplace                                                 Subscription Churn
D2C retains full margin and data ownership; marketplaces provide   Churn rate = lost ÷ start × 100. Cohort-level analysis reveals patterns
discovery and volume. A blended strategy uses both.                hidden by blended averages.
Indian Context                                                     Analytics Value Chain
FDI rules, dark-store economics and ONDC shape the competitive     Five sequential stages (Created → Collected → Processed →
landscape for e-commerce in India.                                 Analysed → Reported); breaks propagate.
Data-to-Action Loop                                                Events
Notice → Analyse → Decide → Act. ICE and PIE scores prioritise     Structured snapshots with three components (action, name,
competing improvements.                                            properties). Idempotent keys prevent duplicates.
Sessions & Identity                                                Event Taxonomy
30-minute idle timeout defines sessions. Cross-device identity     Object–action naming, lowercase underscores, enforced as a release
resolution prevents inflated user counts.                          gate before deployment.
Tracking Plans
Pre-development contracts specifying event name, trigger and
properties. Automated validation catches errors in real time.
ONE-LINE TAKEAWAY
Reliable e-commerce analytics begins with structured events, standardised naming and a tracking plan agreed before a single
line of code is written.
