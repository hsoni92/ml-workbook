# Module 8: Introduction to Retail Analytics

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and chart choices at a glance
- **Part A.** Lesson 1 · Introduction to Retail Analytics
  - **1.** Introduction to retail analytics
  - **2.** Retail data and information
  - **3.** Sources of retail data
  - **4.** Retail decisions and analytics
  - **5.** Managing retail data for analysis
- **Part B.** Lesson 2 · Using Excel f or Basic Analysis
  - **6.** Using Excel charts to summarise marketing data
  - **7.** Stacked charts
  - **8.** Pie charts
  - **9.** Scatter plots and other charts
  - **10.** Pivot charts
  - **11.** Summarising data with a histogram
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK8 · F RO NT M ATTE R
This module introduces the role of analytics in retail decision-making and the use of retail data for analysis. It also
introduces basic Excel tools for summarising and interpreting retail data.
The module's arc is that analytics turns raw, organised data into meaningful information that managers can use to
decide. Raw retail data is the foundation for actionable insight; different sources serve different purposes, so the right
source (loyalty logs, inventory records) must be matched to the business question; analysis is only as good as its data
preparation, and selecting and organising the relevant data is half the battle; and retail analytics is the bridge between
raw numbers and confident, evidence-based decisions. Excel charts summarise and communicate patterns, pivot
charts slice complex data on the fly and histograms show the distribution of numerical data. The final workflow: start
with the end in mind, clean and structure the raw data before analysis and use Excel as a practical, accessible toolkit,
remembering that the real value lies in interpreting the output and connecting it to strategic retail action.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Explain the role of retail data and analytics in supporting retail decisions.
  - **2.** Identify key sources and requirements for managing retail data for analysis.
  - **3.** Use basic Excel tools to summarise and interpret retail data.
Three Ideas the Module Keeps Returning To
I DEA 1I DEA 2I DEA 3
Q uestio n Bef o re D ata                      Co m bine and Clean                            Sho w It, T hen Act
A sharp business question picks the          One source is never enough, and none is     The right chart makes a pattern visible, but
method, filters the noise and ties analysis   flawless: integrate, check and govern the    value is created only when the manager
to a decision.                                     data.                                       acts.
WEEK8 · F RO NT M ATTE R
Topic Map
Topic         What it covers                                                                                  Lesson       Serves
  - **1.** Four types of analytics; the value pipeline; question first; two traces; three decision tiers   1            LO 1
  - **2.** The transaction record; five dimensions; merchandise hierarchy; baskets; time context           1            LO 2
  - **3.** Point of sale, inventory, digital and feedback data; internal and external; blind spots;        1            LO 2
selection
  - **4.** Six functions; the decision impact chain; silos; a store assortment case; monitoring            1            LO 1
  - **5.** Retail information systems; linking; ETL and warehouses; quality; access control                1            LO 2
  - **6.** Why visualise; why Excel; building and formatting a column chart                                2            LO 3
  - **7.** Stacked columns: parts of a whole; labels and formatting                                        2            LO 3
  - **8.** Pie and pie-of-pie charts; percentages; second plot size                                        2            LO 3
  - **9.** Scatter, bubble, filled map and combination charts; the secondary axis                          2            LO 3
  - **10.** Pivot tables and charts; fields; filters; zones; share of row total; slicers                    2            LO 3
  - **11.** Histograms and bins; histogram against bar chart; Pareto charts                                 2            LO 3
Beyond the Videos
Activity                               What it involves                                                                Time
Practice quizzes                       Short quizzes after the lesson videos                                           2–5 mins
each
Reading 1 (Lesson 1)                   Consumer Insights through Retail Analytics (ResearchGate)                       10–15 mins
Reading 2 (Lesson 2)                   These 47 Expert Excel Tricks Will Transform You Into a Power User               10–15 mins
(PCMag)
Experiential learning lab              To be confirmed                                                                 —
Discussion prompt                      Open-ended peer discussion                                                      10–15 mins
Live session                           Name to be confirmed                                                            60 mins
WEEK8 · F RO NT M ATTE R
Key Terms and Chart Choices at a Glance
Ret ail analyt ics                                                             Descript ive
Data turned into evidence for decisions.                                       What happened.
Diagno st ic                                                                   Predict ive
Why it happened.                                                               What is likely next.
Prescript ive                                                                  SKU
What to do about it.                                                           Stock keeping unit code for a product.
Merchandise hierarchy                                                          Market basket
SKU up to division.                                                            Items bought in one transaction.
Int ernal and ext ernal dat a                                                  ETL
Inside the firm; the market around it.                                         Extract, transform, load into a warehouse.
Dat a wareho use                                                               RBAC
Central store for analysis.                                                    Role-based access control.
Pivo t chart                                                                   Hist o gram
Chart linked to a pivot table.                                                 Frequency of numbers in bins.
The Chart Choices Worth Memorising
Chart                              Use it when                                                            Excel route
Clustered column                   comparing values across categories                                     Insert, Column or Bar, 2D Clustered
Stacked column                     showing parts of a whole, or how they change over time                 Insert, Column, 2D Stacked
Pie, pie of pie                    showing each category's share of a total, and a split of               Insert, Pie
one slice
Scatter                            seeing how two numeric variables relate                                Insert, Scatter
Bubble                             adding a third variable as bubble size (at least three                 Insert, Scatter, Bubble
variables)
Combo, secondary axis              series on very different scales (revenue and a                         Insert, Combo; Change Chart Type
percentage)
Pivot chart                        slicing large data by field, filter and slicer                         Insert, PivotChart and PivotTable
Histogram, Pareto                  the distribution of numerical data; the biggest groups                 Insert, Histogram or Pareto
first
43%                                    5                                      11%                                      90.03%
rise in Saturday revenue               dimensions of retail data:             sales lift at store A within             Delhi's electronics share of its
found by descriptive                   product, customer,                     three months, with stock-                pivot row total (6,499 of
analytics; the diagnosis led to        transaction, store or channel,         outs below 2%                            7,219)
an 8% margin gain                      time
WEEK8 · TO PI C1 · RE TA ILA NA LYTI CS
P AR TA · L ES SON1 · I NT RODUCTIONTOR ET AI L ANAL YTICS
Introduction to Retail Analytics
Topic 1 of 11 · Serves learning objective 1
IN ONE LINE
Retail analytics turns raw data into evidence for decisions through four types of analysis, always starting from a
sharp business question and ending in action that is tracked and fed back.
Why T his Matters
Outside a flagship store, weekend crowds stream through the doors, yet register receipts are dropping fast. An analyst
watches foot-traffic sensors while a manager checks the checkout counters. Gut feeling suggests adding staff, but
the real issue stays hidden: thousands are arriving and revenue is falling, an impossible equation, and unfiltered
intuition cannot say why shoppers leave empty-handed. Or imagine a retail chain whose sales surge 40% every
weekend. It looks like a victory, but it raises a critical question: what should you actually do? Order more inventory, add
staff or run untargeted promotions? Guessing without evidence leads to costly overstock or missed revenue. Retail
analytics is the systematic bridge from raw business observations to confident, evidence-based choices: it reduces
reliance on assumptions and intuition, though it does not remove guesswork entirely. In practice it examines data from
sales, customers, merchandise, inventory and store operations to understand performance, and it helps retailers move
from knowing what happened to understanding patterns, investigating reasons and identifying the right managerial
response.
FO URTY PE SOFANA LY TICSANDTHEVA LU E PI PE LI NE
Four types of retail analytics                                                                   The value pipeline
Descriptive                                              Diagnostic              Raw data
individual sales receipts
what happened?                                         why did it happen?
weekend sales were $50,000                          leisure shoppers buy premium
Information
goods
structured: a weekend spike
Predictive                                             Prescriptive             Insight
what is likely?                                      what should we do?          why customers behave so
forecast about $54,000                                an optimiser raises stock on
chosen lines           Decision
managers synthesise the insight
they complement one another; not every problem needs all four.
predictions carry uncertainty and are not guaranteed outcomes                    Action
on the retail floor
analytics starts from a sharp business question, never from data
collection for its own sake: the right question is half the battle                                      value is only created when action is taken
a precise question picks the method, filters out noise and ties
a 40% weekend surge raises a real question: more stock, more staff
the result to a decision
or targeted promotions? guessing leads to overstock or lost revenue
Figure 1.1 The four types, the $50,000 and $54,000 and the pipeline stages are the video's; $54,000 is 8% above $50,000.
WEEK8 · TO PI C1 · RE TA ILA NA LYTI CS
T he Value Pipeline and the Four T ypes
Modern retail runs on a continuous value pipeline. It begins with raw transaction data, such as individual sales
receipts. Structured, the data becomes information that shows patterns, like the weekend spike. Deeper analysis
turns information into insight, the reason customers behave this way. Managers synthesise the insight into a formal
decision, which becomes action on the retail floor. Value is created only when action is taken. Analytics comes in four
types, each answering a different question. Descriptive analytics asks what happened: it summarises history, for
instance weekend sales of $50,000, which shows the pattern but not the reasons. Diagnostic analytics asks why: it
examines purchasing behaviour, location, pricing or promotions, for instance premium products bought by leisure
shoppers. Predictive analytics asks what is likely to happen: using history and statistical forecasting it might forecast
weekend revenue of about $54,000, so managers can prepare, although predictions carry uncertainty and are not
guaranteed. Prescriptive analytics asks what we should do: it weighs possible actions and recommends one given
objectives and constraints, for instance an optimisation model recommending more stock on selected products while
considering inventory cost and profit. The four complement each other, though not every problem needs all of them.
Analytics must never begin with data collection for its own sake: effective analysis is driven by a sharp business
question, such as why foot traffic fell in particular regions. A precise question points to the relevant data, prevents
overload, dictates the method, filters out noise and ensures the output serves a decision. In retail, the right question is
half the battle.
TWOT RA CESANDTH RE EDECISIONTIE RS
Two traces through the pipeline                                                         Match depth to the decision horizon
Weekend surge
Operational
Step                Finding or action                                                         store managers: real-time data to restock empty shelves
Descriptive         Saturday revenue up 43%
Tactical
Diagnostic          weekend shoppers browse longer, buy premium goods
category managers: monthly trends to adjust promotions and
pricing
Decision            restructure displays by Friday; senior staff at peak hours
Result              8% margin increase                                                        Strategic
executives: multi-year forecasts for expansion and new
Loyalty management
markets
Step                Finding or action
analytics elevates managerial judgement; it does not replace it:
Descriptive         30% of members silent for 60 days: churn risk                                        managers weigh constraints, brand identity and market nuance
Predictive          individual return probabilities                                                         tracking results feeds fresh data back into the pipeline, so
models sharpen over time: a continuous feedback loop
Prescriptive        personalised offers to high-value shoppers
Result              22% return within 30 days
the first trace says 40% in the opening and 43% for Saturdays
Figure 1.2 The 43%, the 8% margin, the 30% and 60 days and the 22% are the video's; the video also speaks of a 40% weekend surge in
its opening.
WEEK8 · TO PI C1 · RE TA ILA NA LYTI CS
Worked T races
The weekend surge. Descriptive metrics confirm a 43% rise in Saturday revenue. Diagnostic probing shows that
weekend shoppers browse longer and buy higher-margin premium goods. With that insight managers restructure floor
displays by Friday evening and schedule senior sales staff for peak weekend hours. Measuring afterwards shows an
8% margin increase, which proves that structured analytics drives profit. Loyalty management. A retailer notices that
30% of its loyalty members have not bought in 60 days: descriptive analytics flags a risk that they will leave. Predictive
models score each customer's chance of returning from their transaction history, and prescriptive algorithms
recommend targeted, personalised re-engagement offers for high-value shoppers. The campaign produced a 22%
return rate within 30 days, moving the business from passive observation to proactive, precise customer loyalty
management. Analytics must also fit three tiers of the organisation. At the operational level store managers need real-
time data to restock empty shelves at once. At the tactical level category managers analyse monthly trends to adjust
regional promotions and pricing. At the strategic level executives use multi-year market forecasts to decide on store
expansion or market entry. Matching analytical depth to the decision horizon gives everyone actionable clarity without
overload. Analytics does not replace human leadership; it raises managerial judgement. Algorithms highlight
probabilities and recommend paths, but experienced managers weigh real-world constraints, brand identity and
market nuance before acting, and tracking the result feeds new data back into the pipeline, so models sharpen over
time.
◈ KEYI DE A
Retail analysis must not start with passive data collection. Business questions guide focus towards purposeful
action, and managers weigh algorithmic recommendations against practical constraints.
⚠ CO MMO NPITF ALL
Collecting data first and looking for a question later. Without a sharp question the data become noise, and no
decision follows.
◎ E XAM POI NT ER
Match each question to its type (what happened, why, what is likely, what to do), trace data to information, insight,
decision and action and name the organisational tier.
◍ INP RAC TICE
Restructuring displays and staffing after a diagnosed weekend pattern produced an 8% margin increase.
QUICKREC AP · TOPIC1
Raw data, information, insight, decision, action: value arises only on action.
Descriptive (what), diagnostic (why), predictive (what next), prescriptive (what to do).
Operational, tactical and strategic tiers need different depth and speed.
Track the result and feed it back: a continuous loop.
WEEK8 · TO PI C2 · D ATA A ND I NF O RM ATI ON
  - **2.** Retail Data and Information
PA RT A · TO PI C2OF11 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
Raw transaction records become information when they are organised along five dimensions, the merchandise
hierarchy, baskets, customer histories and time, so that the right level of aggregation answers each question.
Why T his Matters
Outerwear revenue drops sharply, but the total sales figure explains nothing. An analyst scans item tags and raw
transaction logs. Unless the records are organised into SKUs, market baskets and time intervals, the patterns stay
invisible: the raw figures must become structured. A modern retailer records 50,000 transactions a day across
hundreds of store channels. Picture an unorganised stream of records (prices, item codes, dates, payment types)
flowing into a server: to a store manager it is invisible and mute. It cannot say why sales are dropping, which products
are underperforming or which stores need replenishment. The fundamental challenge of retail analytics is not data
collection but data transformation: turning an unorganised river of raw events into a structured, decision-ready
framework.
THET RA NSACTION RE CO RD ANDTHE FI VEDIMENSIONS
A single transaction record                                                          Five dimensions of retail data
transaction ID               date and time            store location               SKU        1 Product
what was bought: stock keeping unit codes
customer ID
quantity                    unit price                discount                (optional)
2 Customer
the atomic building block: thousands of standard records form the               who bought, over time
base for every aggregation, pattern and piece of business intelligence
3 Transaction
A retailer records 50,000 transactions a day across hundreds of channels:
the financial and itemised event details
the challenge is not collection but transformation:
an unorganised river of events into a decision-ready structure                 4 Store or channel
where: physical or digital
a daily revenue total shows how much entered the register but hides
the drivers; five dimensions let analysts group by store, aggregate by          5 Time
category, filter by customer segment or compare across periods                when the event happened
that flexibility moves analysts from reactive monitoring                                 together they give a fuller view of retail activity and let
to proactive diagnosis                                                      managers answer complex business questions
Figure 2.1 The record fields, the five dimensions and the 50,000 transactions a day are the video's.
WEEK8 · TO PI C2 · D ATA A ND I NF O RM ATI ON
T he Atom of Retail Data, and Five Dimensions
The atomic building block is a single transaction record: one purchasing event at a point in time. It typically includes a
transaction identifier, date and time, store location, product code or SKU, quantity, unit price, any discount and an
optional customer identifier. One record tells a tiny, isolated story, but thousands of standard records form the base
data set for all higher aggregation, pattern recognition and business intelligence. Retail data is much broader than
sales revenue, and it is organised along five linked dimensions. Product defines what was bought, through stock
keeping unit codes. Customer identifies who bought, over time. Transaction holds the financial and itemised details of
the event. Store or channel says where it happened, physical or digital. Time records when. Together they give a fuller
view of retail activity and let retailers answer complex questions. Why is multidimensional structure so valuable? A
daily revenue total shows how much money entered the register but hides the drivers. By mapping transactions across
the five dimensions, analysts can group by store, aggregate by product category, filter by customer segment or
compare across periods. That flexibility moves them from reactive monitoring to proactive diagnosis, so that every
strategic decision rests on precise evidence.
HIE RA RC HY , BA S KE TS , TIMEANDAD RI LL- DOWN
The merchandise hierarchy, with roll-up and drill-down                                                  A drill-down: apparel sales down 8%
SKU               Subcategory            Category           Department             Division     Aggregate
blue LED             table lamps            lighting             home               hard lines   total apparel sales fall 8%: no clear remedy
lamp                                                        furnishings
roll up: high-level divisional summaries                            Product hierarchy
the fall is only in formal coats; casual wear is stable
drill down: isolate problem products
a division such as hard lines covers durable non-apparel goods like                   Store channel
household equipment and appliances; aggregate at the right level to                   only in northern stores
see structural trends without product noise
market basket: items bought together in one transaction (paint with
Time
brushes) reveal cross-merchandising; with a loyalty ID, purchases join
it began after week three, with an unseasonal warm spell
into a customer timeline: lifetime value, frequency and recency
time gives context: a 10% rise on a holiday week misleads; compare with                                 multidimensional structure turns a vague problem into a
comparable historical periods or multi-year rolling baselines                                               precise, targeted business solution
Figure 2.2 The hierarchy example, the basket and customer metrics and the 8% apparel decline are the video's.
Hierarchies, Baskets, Customers and T ime
To judge product performance, retailers organise SKUs into a merchandise hierarchy: a single SKU rolls up to
subcategory, category, department and division. A specific blue LED lamp rolls up to table lamps, lighting, home
furnishings and hard lines, a division covering durable non-apparel goods such as household equipment and
appliances. The nested structure supports roll-up, to view high-level divisional summaries, and drill-down, to isolate
problem products; aggregating at the right level shows structural trends without losing them in product noise.
Transactions also carry relational structure. A market basket is the set of items bought together in one transaction,
which shows cross-merchandising chances such as pairing paint with brushes. When a customer identifier is
attached through a loyalty programme, separate purchases join into a customer timeline, from which lifetime value,
purchase frequency and recency can be calculated: anonymous transactions become customer-linked histories, and
attention shifts from what was sold to who is buying and why. Time is more than a timestamp: sales vary by hour, day,
promotion cycle and season, so a 10% rise on the previous week can mislead if that week was a holiday. Compare
current sales with comparable historical periods or multi-year rolling baselines, so that real changes are told apart
from normal seasonal swings and interventions answer genuine shifts in demand.
WEEK8 · TO PI C2 · D ATA A ND I NF O RM ATI ON
Worked Example: An 8% Fall in Apparel
A department store faces an 8% decline in total apparel sales, and the aggregate gives no remedy. Drilling down the
product hierarchy shows that the decline is only in formal coats, while casual wear is stable. Cross-referencing store
channels shows that it occurs only in northern stores. Finally, temporal indexing shows that it began just after week
three, which coincides with an unseasonal warm spell. Multidimensional organisation turns a vague problem into a
precise, targeted solution, and managers can then make targeted inventory and promotion decisions.
◈ KEYI DE A
Raw transaction volumes conceal commercial patterns. Structuring records across the core dimensions, comparing
like periods and examining stores and products reveals specific problems.
⚠ CO MMO NPITF ALL
Comparing this week with last week without checking the calendar. A holiday week turns a normal week into a false
alarm.
◎ E XAM POI NT ER
List the five dimensions and the fields of a transaction record, define roll-up and drill-down on the hierarchy and use
the three cuts (product, store, time) to localise a problem.
◍ INP RAC TICE
An 8% apparel decline traced to formal coats in northern stores after a warm spell led to targeted inventory and
promotion decisions.
QUICKREC AP · TOPIC2
Transaction record: ID, date and time, store, SKU, quantity, price, discount, optional customer ID.
Five dimensions: product, customer, transaction, store or channel, time.
SKU, subcategory, category, department, division; roll up and drill down.
Compare against comparable periods, not just last week.
WEEK8 · TO PI C3 · SO U RC ESOF RE TA ILD ATA
P AR TA · L ES SON1 · I NT RODUCTIONTOR ET AI L ANAL YTICS
Sources of Retail Data
Topic 3 of 11 · Serves learning objective 2
IN ONE LINE
No single source explains a sales drop, so start from the question, pick only the sources that supply the
evidence, know each one's blind spot and integrate them through common keys.
Why T his Matters
Trail boot returns pile up at customer service while online product pages show high browsing interest. A manager
checks stockroom terminals, but point-of-sale records cannot explain why customers return their purchases. An
analyst compares e-commerce reviews, loyalty history and inventory logs to find the break. Single data streams give
incomplete pictures. Imagine arriving at retail headquarters to find that revenue fell 20% last month. Did customer
interest vanish? Did popular items go out of stock, or did poor service drive shoppers away? One sales figure confirms
that a drop occurred but is silent on the cause, so we must look beyond isolated metrics at the whole data ecosystem.
COM BI NING PO INTOFSA LE , INVENTO RY ANDDIGI TA LD ATA
A 20% revenue fall: combine the sources                                                  Internal and external data
Point of sale                        Inventory                  Digital and feedback                 Internal: precise and immediately available
what was bought,                   overlay on sales:                  browsing, carts,             transaction logs, loyalty tracking, inventory movements,
exact values;                  separates stock-outs             abandoned checkouts;                           customer service records
blind to unmet demand                from lost interest              reviews, service logs
high cart additions with low store inventory: demand is strong                           External: the environment around the results
and stock-outs halted sales: guesswork gives way to evidence                                   demographic profiles, competitive pricing,
macroeconomic trends
a zero in the sales log can hide strong demand for an item that
was sold out: transactions fall to zero but customers still want it
sales confirm that something dropped but are silent on the cause;                       internal data shows what is happening inside the business;
complementary evidence uncovers it                                      external data explains the setting that shaped those results
the scenario: trail boot returns pile up while product pages show high
interest; POS records cannot say why customers return purchases
Figure 3.1 The 20% revenue fall, the trail boot case and the diagnosis are the video's.
Reading Several Sources T ogether
Point-of-sale (POS) systems record what was bought, with exact transaction values and item counts, but they have a
critical blindness: they cannot measure unfulfilled demand. If an item is sold out, transactions fall to zero, which
masks high demand as zero sales. Overlaying inventory records on transactions separates availability bottlenecks
from true shifts in buyer interest: the first step to an accurate root-cause diagnosis. Operational data say what
happened on the shelves; digital interaction and feedback data show customer intent. E-commerce logs reveal
browsing, traffic, cart additions and abandoned checkouts, and so prove whether shoppers were looking to buy;
customer reviews and service logs capture sentiment and product quality complaints. Paired together, they turn silent
purchase metrics into a transparent, multidimensional view of customer behaviour. In the scenario, high e-commerce
cart additions with low physical store inventory confirm that demand stayed strong and stock-outs halted sales. By
synthesising POS, inventory and feedback data, guesswork is eliminated, and ambiguous signals become definitive
evidence for smarter strategy.
WEEK8 · TO PI C3 · SO U RC ESOF RE TA ILD ATA
ST RE NGTHS , BLI NDS PO TSANDTHESE LE CTION FRA MEWO RK
Every source has a strength and a blind spot                                       The question-first selection framework
Source                          Strength                        Blind spot
  - **1.** state the precise business question
Point of sale                   accurate total volume           no customer identity
Loyalty programme               links buys to individuals       misses non-members
  - **2.** decide the exact evidence needed to answer it
Social media                    real-time sentiment             self-selection bias
knowing the limits prevents over-reliance on one set and shows
which companion source a balanced, defensible analysis needs               3    select only the sources that supply that evidence
collecting data without direction leads to noise, confusion and
inflated storage costs
Example: a failed promotion
integration, not accumulation: connect point of sale, inventory,                      combine point-of-sale response rates with competitor
loyalty and external signals through unified customer and                          promotion data, so every byte collected has a purpose
product keys to remove blind spots
move from reactive reporting to proactive, evidence-based
start with the question; respect each source's limits; blend views
decisions
Figure 3.2 The three sources' strengths and limits and the three-step framework are the video's.
Internal and External Data, Blind Spots and Selection
Classify sources into internal and external domains. Internal data originates inside the retailer: transaction logs,
loyalty tracking, inventory movements and customer service records, with high precision and immediate accessibility.
External data (demographic profiles, competitor pricing, macroeconomic trends) gives the market context: internal
data shows what is happening inside the business, external data explains the environment shaping the results. Every
source has strengths and blind spots. POS captures accurate total volume but lacks customer identity. Loyalty
programmes link transactions to individuals over time but miss shoppers who are not enrolled. Unstructured social
media conversations capture real-time sentiment but suffer from self-selection bias. Knowing these limits prevents
over-reliance on one source and shows which companion source is needed for a balanced, defensible analysis.
Collecting data without direction creates noise, confusion and inflated storage costs, so analysts use a question-first
selection framework: state the precise business question; decide the exact evidence needed to answer it; select only
the sources that supply that evidence. To diagnose a promotional failure, for instance, combine POS response rates
with competitor promotion data, so that every byte collected serves the purpose. Ultimately retail intelligence rests on
integration, not accumulation: connect POS, inventory, loyalty and external market signals through unified customer
and product keys, remove blind spots and move from reactive reporting to proactive, evidence-based decisions.
◈ KEYI DE A
A drop in sales confirms that a problem exists; complementary evidence finds the cause. Transaction records
measure only completed sales when stock is available, so overlaying inventory shows whether shortages caused the
fall.
⚠ CO MMO NPITF ALL
Reading zero sales as zero demand. An empty shelf records no sales, however many customers wanted the item.
◎ E XAM POI NT ER
State the question, name the evidence needed, choose the sources, give each source's blind spot and describe how
keys link them.
WEEK8 · TO PI C3 · SO U RC ESOF RE TA ILD ATA
◍ INP RAC TICE
Strong cart additions with empty store shelves showed that stock-outs, not weak interest, halted sales.
QUICKREC AP · TOPIC3
POS shows what sold; inventory shows what was available; digital logs show intent; reviews show sentiment.
Internal data: inside the business; external data: demographics, competitor prices, macro trends.
Blind spots: POS no identity; loyalty misses non-members; social media self-selects.
Framework: question, evidence, sources; integrate through customer and product keys.
P AR TA · L ES SON1 · I NT RODUCTIONTOR ET AI L ANAL YTICS
Retail Decisions and Analytics
Topic 4 of 11 · Serves learning objective 1
IN ONE LINE
Retail decisions are linked across customer, merchandise, store and supply chain, so analytics must connect
departments, weigh benefits against costs and keep monitoring after the decision.
Why T his Matters
A downtown flagship's shelves sit empty in peak camping season while suburban stockrooms overflow with unsold
stock of the same product. A manager reviews regional performance and an analyst reviews stock allocation maps.
The distance between the sites masks a deeper operational failure: merchandising decisions, inventory levels and
local demand form one connected system, and an isolated fix at one location risks cascading failures across the
network. A retail enterprise is a web of choices. When a store underperforms, traditional management often isolates
the issue and blames local foot traffic or weak demand. But decisions never occur in a vacuum. A single decision to
stock the same assortment in every location can create stock-outs in busy urban stores and leave excess inventory
on suburban shelves. Decisions taken without cross-functional visibility cause systemic inefficiency.
SIXCONNECTED FU NCTIONSANDTHEDECISIONIM PA CTCHAIN
Six functions, one network                                          The decision impact chain: a new product line
Customer                        Merchandise
Store execution                                   Add a product line
understanding                     optimisation
Supply chain                      Marketing                       Growth strategy
Customer demand                                        Operations
bigger baskets and revenue                         shelf space, stock, resources
a network of pipes: demand flows in and revenue flows out; leaks
appear when merchandising misses local demographics or supply
chains cause stock-outs                                      Financial performance                              Customer experience
customer insight drives assortment, which sets inventory and                    carrying costs, stock-outs                          availability and choice
marketing: analytics maps these feedback loops so managers weigh
system-wide trade-offs before acting
more demand variability with weak inventory control means
two failure modes: data silos and reactive decisions; a campaign
higher carrying costs or more stock-outs, wiping out the benefit
that drives traffic fails if the supply chain has run out of stock
analytics lets managers compare benefits with costs before
a uniform assortment everywhere causes stock-outs in busy urban                                          committing resources
stores and excess stock on suburban shelves
Figure 4.1 The six functions and the four impact areas are the video's; the video's list reads "marketing and growth strategy" as two functions.
WEEK8 · TO PI C4 · DECI SI O NS A ND A NA LYTI CS
A Network of Functions, and the Impact Chain
To model the complexity, group retail operations into six core functions: customer understanding, merchandise
optimisation, store execution, supply chain management, marketing and growth strategy. Think of them as a network
of pipes: customer demand enters and revenue flows out, but if merchandising does not fit local demographics, or
supply chain delays cause stock-outs, leaks appear. Analytics is the diagnostic framework that maps the feedback
loops: customer insight drives assortment, which dictates inventory and marketing, so managers can weigh system-
wide trade-offs before acting. The retail decision impact chain shows the effect. Adding a new product line to a store
influences four areas: customer demand, operational requirements, financial performance and customer experience.
A new product may enlarge the basket and raise revenue, but it also needs shelf space, inventory investment and
operating resources. If demand becomes more variable and inventory is poorly managed, the retailer may face higher
carrying costs or more stock-outs, which cut the expected financial benefit. Analytics helps managers evaluate the
linked effects, compare benefits with costs and decide before committing resources. Without it, retailers suffer two
failure modes: data silos and reactive decisions. Siloed departments optimise local metrics at the expense of
enterprise profit: a marketing campaign that drives store traffic fails if the supply chain has run out of stock. Analytics
acts as a unifying lens over POS data, inventory status, local demographics and competitive threats, turning history
into forward-looking probabilistic models that let managers foresee unintended effects, optimise cross-functional
trade-offs and meet competition.
STO RE AANDSTO RE B: ACASETH RO UGHTOMONITO RI NG
Store A, store B: is demand really weak?                                                             Action, measurement, monitoring
Store A (suburban)                    Store B (urban)
Align the assortment with local needs
Six-month sales             steady decline                        strong growth                                       move 20% of floor space from speciality single-serve items
to bulk family staples; reset reorder points and safety stock
Shoppers                    families, bulk staples                young professionals, convenience                            for demand variability and replenishment
Assortment                  identical                             identical
Result at store A                            Within three months
descriptive reporting flags A as low demand and invites cuts to
inventory; the deeper checks say otherwise:                                 Sales                                        up 11%
severe stock-outs on family-pack items: demand existed but could not
Stock-out rate                               below 2%
become sales; a family-focused competitor opened half a mile away
four months ago                                                       a dashboard tracks actual sales against the predicted trajectory;
a deviation triggers diagnostic alerts for execution gaps, supply
the real cause: an assortment mismatch, worsened by stock-outs
delays or competitor moves
and competitive pressure; weak demand is not the cause
retail analytics is a loop: predict, act, measure, refine
form a diagnostic hypothesis and bring in demographics, inventory
availability, assortment profiles and local competitive density
Figure 4.2 The four findings, the 20% floor space, the 11% lift and the stock-out rate below 2% are the video's.
WEEK8 · TO PI C4 · DECI SI O NS A ND A NA LYTI CS
Worked Case: Is Demand Weak?
A grocery retailer sees store A, in a suburban neighbourhood, lose sales steadily for six months, while store B, in an
urban centre, keeps growing. Descriptive reporting marks A as a low-demand location and executives press to cut
inventory investment. But is demand really weak, or is a deeper breakdown hidden? Form a diagnostic hypothesis and
combine data on demographics, inventory availability, assortment profiles and local competition. Four findings emerge.
First, store A serves suburban families who buy bulk staples, while store B serves young professionals who buy
convenience items. Second, both stores carry the same assortment. Third, inventory logs show severe stock-outs of
family-pack items at store A: demand existed but could not become sales. Fourth, spatial mapping shows a new
family-focused competitor opened half a mile away four months ago. The fall is not weak demand but a serious
assortment mismatch made worse by stock-outs and competition. To fix it, align the assortment with local needs,
using demographics, purchase patterns, competitor activity and available shelf space: at store A, move 20% of floor
space from speciality single-serve items to bulk family staples. Adjust safety stock to demand variability and
replenishment needs, and set reorder points by weighing stock-out risk, holding costs and demand variability. The
action captures unmet local demand, reduces the risk of customers switching to the competitor and supports a larger
average basket. The cycle does not end with the decision: store A achieved an 11% sales lift within three months, with
stock-out rates below 2%. Persistent monitoring follows, through an automated dashboard that compares actual sales
with predicted trajectories and triggers diagnostic alerts when performance departs from forecast, to isolate
execution gaps, supply delays or competitor moves. Retail analytics is an iterative loop of prediction, action,
measurement and refinement.
◈ KEYI DE A
Retail decisions never operate in isolation. Analytics connects information across departments, balances revenue
against inventory holding cost and stock-out risk and keeps monitoring to update forecasts.
⚠ CO MMO NPITF ALL
Reading falling sales as weak demand. Stock-outs, a poor assortment or a new competitor may be hiding real
demand.
◎ E XAM POI NT ER
Name the four areas a decision touches, state the benefit against the cost, list the data combined to test a
hypothesis and describe the monitoring that closes the loop.
◍ INP RAC TICE
Moving 20% of floor space to family staples gave store A an 11% sales lift and stock-outs below 2% in three months.
QUICKREC AP · TOPIC4
Six functions form a network; a local fix can cause a leak elsewhere.
A new product line affects demand, operations, finances and customer experience.
Two failure modes: silos and reactive decisions.
Case: stock-outs and competition, not weak demand; 11% lift after the fix; keep monitoring.
WEEK8 · TO PI C5 · MA NA GI NG RE TA ILD ATA
  - **5.** Managing Retail Data for Analysis
PA RT A · TO PI C5OF11 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
Reliable analytics needs systematic collection, linked identifiers, an ETL feed to a warehouse, ongoing quality
cleansing and role-based access with responsible privacy safeguards.
Why T his Matters
Duplicate customer profiles and unmapped product codes corrupt a flagship store's promotion reporting. Conflicting
transaction entries appear at the till, and an analyst sees integration errors on the central system monitor. Flawed
databases lead straight to broken inventory orders and damaged customer trust. Managing retail data takes constant
care and protection, across every system from checkout terminals to back-end pipelines. Imagine counting 50,000
purchases only to find duplicate transactions, missing product codes and ambiguous prices: you cannot trust the
insight, because volume without structure breeds confusion. A retail information system solves this by unifying
collection, integration, quality checks and storage, so that relevant, reliable information reaches managers when they
decide, with less information overload, fewer data errors and lower security risk.
FRO MTHETI LL TOTHEDECISION
From the till to the decision: a retail information system
Operational systems                                      ETL                                      Data warehouse                                   Reports and models
operational systems record sales, stock and service in real time; a recurring extract, transform and load process standardises formats,
resolves field definitions and loads clean data into the warehouse, which separates fast checkout from heavy analytical queries
Collection and linking                                                                           What goes wrong without it
ad hoc collection happens after a problem and leaves gaps;                                          50,000 purchases with duplicate transactions, missing product codes
systematic collection builds a baseline that exposes seasonal                                        and ambiguous prices cannot be trusted: volume without structure
patterns and early shifts in behaviour                                                        breeds confusion, broken orders and lost customer trust
till, stock and loyalty systems often hold the same person under                                       a retail information system unifies collection, integration, quality
different keys: bridge them with verified email or loyalty tags,                                   checks and storage and keeps reliable information in managers' hands
and map item codes to merchandise categories
linked records show cross-channel shopping, so stock plans                                             it also cuts information overload, data errors and security risks
match real demand across stores and digital storefronts
Figure 5.1 The ETL flow, the linking identifiers and the 50,000 purchases are the video's.
WEEK8 · TO PI C5 · MA NA GI NG RE TA ILD ATA
Collecting, Linking and Storing
Compare ad hoc collection, which happens sporadically after a problem, leaves gaps and forces reactive
troubleshooting, with systematic collection, which gathers sales, inventory and customer activity continuously. The
continuous flow builds a historical baseline that exposes subtle seasonal patterns and early shifts in customer
behaviour, so trends show before they become costly emergencies: systematic collection is the prerequisite for
proactive, data-driven management. Information loses value when trapped in silos. POS terminals, inventory
databases and loyalty programmes often record the same person under different system keys. To build a complete
customer view, use record linking with common identifier bridges, such as verified email addresses or loyalty tags, to
unify fragmented purchase histories and link product reference tables so that cryptic item codes become clear
merchandise categories. Integrated records let category managers see cross-channel shopping and align inventory
plans with demand across physical stores and digital storefronts. To analyse integrated data at scale without slowing
the registers, retailers build data warehouses. Operational systems handle real-time sales, inventory updates and
service requests. A recurring extract, transform and load (ETL) process pulls raw operational records, standardises
inconsistent formats, resolves field definitions and loads clean data into the central analytical warehouse. This strictly
separates fast transaction processing from heavy analytical queries, so cross-store aggregations and multi-year
forecasts run without hurting live stores or checkout speed.
MISCONCE PT IONS , QUA LI TYU PKE EPANDACCESSCONT RO L
Three misconceptions                                                       Role-based access control (RBAC)
More data means better decisions                                                            Role                                   Can see
irrelevant noise obscures the signal
Store manager                          detailed local inventory
System data is flawless                                                                     Category manager                       multi-store trends
it is rarely clean without explicit quality checks
Compliance officer                     sensitive personal details
History does not matter
protecting payment information and identities keeps public
a three-month surge may be an annual seasonal spike
trust and meets regulatory compliance
a three-month surge read alone suggests booming demand and heavy
orders; a multi-year view shows a predictable annual peak
The eight practices of data management
data quality decays: customer details change, product lines evolve,
systematic collection, linked identifiers, quality checks,
legacy systems drift; a quarterly cycle of automated and manual
consolidated storage, role-based access, appropriate
cleansing finds duplicates, outdated contacts, inactive accounts
reporting, regular maintenance and privacy safeguards
and field errors
data freshness = recently validated records ÷ total records:
track it to keep quality high                                           together they keep information reliable for decisions
Figure 5.2 The misconceptions, the quarterly cleansing, the freshness measure and the three roles are the video's.
WEEK8 · TO PI C5 · MA NA GI NG RE TA ILD ATA
Misconceptions, Quality and Governance
Several misconceptions undermine retail data strategy. First, collecting huge volumes does not guarantee better
decisions: irrelevant noise only obscures the signal. Second, system-generated data are rarely flawless without
explicit quality checks. Third, ignoring history limits managers to short-term noise. A three-month sales surge read
alone suggests booming demand and prompts heavy orders; a multi-year view reveals a predictable annual seasonal
spike, so what looked like rapid growth was standard seasonality. Evaluate long-term context rather than reacting
impulsively to short-term swings. Data quality is not a milestone reached once: it decays as customer details change,
product lines evolve and legacy systems drift. Maintaining reliability needs an ongoing lifecycle: every quarter, retail
databases go through automated and manual cleansing that finds duplicate records, updates outdated customer
contacts, flags inactive accounts and checks field integrity. Tracking a data freshness metric, the ratio of recently
validated records to total system entries, helps retailers keep quality high. The last pillar combines granular access
control with responsible governance, since not all information should be open to everyone. With role-based access
control (RBAC), store managers see detailed local inventory, category managers analyse multi-store trends and
sensitive personal details stay restricted to authorised compliance officers. Protecting payment information and
personal identities keeps public trust and meets regulation. In summary, effective retail data management needs
systematic collection, linked identifiers, quality verification, consolidated storage, role-based access, appropriate
reporting, regular maintenance and responsible privacy safeguards, which together keep information reliable for
managers' decisions.
◈ KEYI DE A
Raw data volume creates confusion. A retail information system unifies continuous collection, ETL pipelines refresh
the warehouse for complex reporting and RBAC restricts sensitive customer information.
⚠ CO MMO NPITF ALL
Treating data quality as a one-off clean-up. It degrades continuously and needs a quarterly lifecycle of checks.
◎ E XAM POI NT ER
Describe the ETL flow and why the warehouse is separate, name the linking identifiers, define the freshness metric
and list who sees what under RBAC.
◍ INP RAC TICE
A multi-year view showed that a three-month surge was a normal annual peak, which avoided a heavy and
unneeded inventory order.
QUICKREC AP · TOPIC5
Systematic collection builds a baseline; link records with verified email or loyalty tags.
ETL moves clean data to a warehouse so queries do not slow the tills.
Three misconceptions: more data, flawless data and ignoring history.
Quarterly cleansing, a freshness metric and role-based access with privacy safeguards.
WEEK8 · TO PI C6 · CO LU MNC HA RTS
P AR TB · L ES SON2 · USI NG EX C EL FO RB AS IC ANAL YSIS
Using Excel Charts to Summarise Marketing Data
Topic 6 of 11 · Serves learning objective 3
IN ONE LINE
Charts turn dense rows of numbers into visual patterns, and a clustered column chart built from clean, headed
data in a few clicks is the basic tool for comparing categories.
Why T his Matters
The retail sector runs at speed: point-of-sale transactions, supply chain logs, customer footfall, online clicks and
inventory tallies are generated every second. For decision makers, raw numbers in endless rows and columns are
overwhelming and hide the critical insights. Data visualisation converts these large, complex data sets into intuitive
charts, graphs, heat maps and dashboards, so retail leaders can spot patterns, evaluate store performance, track
inventory turnover and analyse buying behaviour in real time. It matters for faster, more agile decisions, customer
segmentation and personalisation, supply chain and inventory optimisation and data democratisation.
WHYVISUA LI SE , ANDWHYE XC EL
Why visualise, and why Excel?                                                           Why Excel stays the backbone
Why visualise                                      What it enables               installed on almost every manager's workstation
charts, graphs, heat maps and                        faster, more agile decisions;
no specialised development or IT overhead to start
dashboards spot patterns,                       segmentation and personalisation;
judge store performance, track                        supply chain and inventory
inventory turnover, read buying                  optimisation; data democratisation    a familiar interface for most business stakeholders
Power Query and Power Pivot link to ERP systems (SAP, Oracle)
and SQL databases
raw numbers in endless rows hide the critical insights; visuals               built-in features cut the need for extra software licences
make them intuitive for decision makers in real time
Figure 6.1 The reasons for visualising and the five advantages of Excel are the video's.
Why Excel Remains the Backbone
Specialised business intelligence tools exist, yet Microsoft Excel remains the backbone of day-to-day analytics and
visualisation in retail. Almost every retail manager has it on the workstation. It needs no specialised development,
deployment or complex IT overhead to start visualising data, and most business stakeholders already know its
interface. Modern Excel, such as the version in Office 365, connects through Power Query and Power Pivot to
enterprise ERP systems like SAP and Oracle and to SQL databases, so large data sets can feed dynamic, refreshing
dashboards. Using built-in capabilities cuts the need for extra software licences for store managers and mid-level
teams.
WEEK8 · TO PI C6 · CO LU MNC HA RTS
AC LU STE RE DCO LU MNCHA RT : WH AT YOU BU I LD , ANDTHESTE PS
A 2D clustered column chart in Excel                                                     Build and format, step by step
North                   South                   East                   West   1 select the whole range, headers included (drag from A1, or
Ctrl+A)
2 Insert tab: Recommended Charts, or Insert Column or Bar
Chart
3 choose 2D Clustered Column; drag the handles to resize
4 plus icon: add chart elements; paintbrush: styles and
colours
Q1                      Q2                    Q3                   Q4     5 filter icon: pick series (regions) or categories
schematic: four regions by four quarters, sales in USD          (quarters), Apply
column charts compare values across categories: monthly sales,        6 Chart Design tab: Quick Layout and Add Chart Element
regional performance, product sign-ups
7 title: click it, select the text, type (for example,
the chart updates when the data change: setting D3 from 44,000 to         Quarterly sales)
20,000 lowers its column at once; a renamed header (central) shows too
8 Format Data Labels, Text Options: rotate all text 270° to
avoid overlap
data first: clear headers (region in column A, quarterly sales in USD
in B to E) and clean values beneath each column
Figure 6.2 The steps, the four regions, the quarters, the D3 change (44,000 to 20,000) and the 270° rotation are the video's; the columns
are schematic.
Building a Column Chart
Column charts are the go-to tool for comparing values across categories, such as monthly sales, regional
performance or product sign-ups. Step one is the data. Before touching the Insert button, structure the data: clear
column headers (region in column A, quarterly sales in USD in columns B to E) with the values listed cleanly beneath,
because Excel loves structure. Step two is selecting the range. Click and drag to select the entire range (click A1 and
drag to the end, or click A1 and press Ctrl+A), and do not leave out the headers, since Excel uses them to label the
chart series. Step three is inserting the chart. On the Insert tab, in the Charts group, Recommended Charts analyses
the data and suggests the best formats, with a column chart at the top; alternatively use the Insert Column or Bar
Chart icon and choose the standard 2D Clustered Column. The chart appears on the sheet. Resize it by dragging a
corner handle (height and width change together) or a side handle (stretch or narrow), making it large enough for the
data to breathe.
Formatting Controls and Live Updating
Three buttons appear at the top right of the chart. The plus icon (Chart Elements) adds axis titles, a chart title, data
labels, a data table, error bars, gridlines, a legend and a trendline, and the chart previews each change as the cursor
moves. The paintbrush icon (Chart Styles) changes the look: Office 365 offers modern themes and colour palettes.
The filter icon (Chart Filters) has two headings, series and category: in the example the series are the regions North,
South, East and West and the categories are the quarters, so clearing a tick and choosing Apply removes a region or
quarter from the chart. In the Chart Design contextual tab, Quick Layout reorganises the title, legend and gridlines in
one click, and Add Chart Element adds or removes parts. To edit a title, click it, select the text (Ctrl+A or the mouse)
and type, for instance Quarterly sales. If labels on close columns overlap, click one label (all labels of that series are
selected), right-click, choose Format Data Labels, then Text Options, then Text Direction and rotate all text by 270
degrees. Finally, the chart follows the data: changing cell D3 from 44,000 to 20,000 lowers the chart at once, and a
renamed header (such as central) appears in the chart.
◈ KEYI DE A
Visuals make patterns visible faster than rows of figures, and Excel is the accessible tool for it. Clean headers and a
full selected range are the foundation of every chart.
WEEK8 · TO PI C6 · CO LU MNC HA RTS
⚠ CO MMO NPITF ALL
Leaving the headers out of the selected range. Excel then cannot label the series for you.
◎ E XAM POI NT ER
Give the steps in order: structure the data, select the range with headers, insert a 2D clustered column, then format
with the plus, paintbrush and filter buttons and the Chart Design tab.
◍ INP RAC TICE
Changing one cell (44,000 to 20,000) showed at once how a single value moves a column.
QUICKREC AP · TOPIC6
Visualisation turns large data sets into charts, heat maps and dashboards for faster decisions.
Excel: already installed, no IT overhead, familiar, linked to ERP and SQL, no extra licences.
Select the range with headers; Insert, 2D Clustered Column.
Plus: elements; paintbrush: styles; filter: series and categories; Chart Design: Quick Layout.
  - **7.** Stacked Charts
PA RT B · TO PI C7OF11 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
A stacked column chart shows parts of a whole, or how the parts change over time, and its labels and elements
can be formatted one series at a time.
Why T his Matters
A column chart compares categories side by side, but a retailer often wants to see what each product contributes to a
total in each quarter. The video starts from a data table with four quarters in column A, units sold of three products and
the quarterly total in column E. A stacked chart builds each quarter into a single column, divided into the parts
contributed by each product.
WEEK8 · TO PI C7 · STA C KE DC HA RTS
S TA C KE DCO LU MN : PA RT SOFAWHO LE OVERTIME
Stacked column: parts of a whole over time                                                        Steps and formatting tips
Product 1 Product 2 Product 3
1 Insert, then the column chart icon, then 2D Stacked Column
2 type a chart title (for example, Quarterly product sales)
3 Add Data Labels from the plus icon
4 click a label once to select the whole series; twice to
select one label
Q1                     Q2                     Q3                  Q4
schematic: units of three products over four quarters
5 click gridlines once and press Delete to remove them
data: four quarters down column A, units of three products and the
quarterly total in column E; the total is not plotted as a series         6 Change Chart Type to try a 3D version; use Chart Design to
adjust
Excel's own tip: a stacked column chart compares parts of a whole,
or shows how the parts change over time
the video picks the 100% stacked option from the list, whose columns
all reach the same height and show shares only
Figure 7.1 The data layout, the steps and the formatting tips are the video's; the columns are schematic.
Building and Formatting a Stacked Chart
Go to Insert and use the column chart icon. The video chooses the 2D stacked column family. As Excel shows on
hover, a stacked column chart can be used to compare parts of a whole or to show how parts of a whole change over
time. In the demonstration the chart that appears is the 100% stacked column option, in which every column reaches
the same height and shows shares and not amounts. Add a title (for example, Quarterly product sales). To show
values, add data labels from the plus icon; clicking a label once selects the whole series (for example, the values 110,
105, 75 and 90), and clicking it a second time selects just that label, whose colour and formatting can then be
changed. To remove the gridlines, click once on a line and press Delete. The icons at the right of the chart work as in
the column chart. To switch the look, click the chart, choose a different chart type (for example, a 3D version, which
appears with a tilt that can be adjusted) and use the Chart Design tab to change elements.
◈ KEYI DE A
Use a stacked chart when the question is how a total is made up, and how that make-up changes from period to
period.
⚠ CO MMO NPITF ALL
Confusing the stacked and the 100% stacked options. The first shows amounts that add up; the second shows only
shares.
◎ E XAM POI NT ER
State the data layout (periods down, products across), the chart route (Insert, column chart, 2D stacked) and the
purpose (parts of a whole, over time).
◍ INP RAC TICE
Three products across four quarters show at a glance which product gives each quarter its volume.
WEEK8 · TO PI C7 · STA C KE DC HA RTS
QUICKREC AP · TOPIC7
Data: quarters, product units and a total column.
Insert, column chart, 2D stacked column: parts of a whole, or how they change over time.
Data labels: click once for the series, twice for a single label; Delete removes gridlines.
Change Chart Type tries other looks, such as 3D.
  - **8.** Pie Charts
PA RT B · TO PI C8OF11 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
A pie chart shows each category's share of a total, and a pie of pie breaks one slice, such as books, into its parts.
Why T his Matters
A retailer has product categories and a monthly sales value for each. Together they make 100% of sales, so the useful
question is how much each category contributes: a percentage contribution. A pie chart answers it. A second question
follows when a category has sub-parts: books come as three types, but books are a single category, so the retailer
wants both the book category's share of overall sales and the split within books.
PI EAND PI EOF PI E
Pie, and pie of pie                                                                                Steps and formatting
1 Insert, then Pie: 2D pie, 3D pie, doughnut or pie of pie
2 add data labels; recolour from the numbers or legend
3 right-click labels, Format Data Labels: tick Percentage,
clear Value
4 clear Leader Lines if the connecting lines are not wanted
one pie: each category's share of sales                   pie of pie: the last three items split out
5 select the small pie: Second Plot Size (100% equals the
first pie)
the sales data are in one column per category; the total is 100% of
sales, so each pie slice is a percentage contribution
6 set it near 60% to show it is a subset of the bigger pie
books come as three types; pie of pie shows how much the book
category contributes overall and how its parts split
the subtotal pie takes the last three figures of the data range
(the video's book values are unreadable in the transcript)
Figure 8.1 The chart types, the label options and the 100% and 60% plot sizes are the video's; the pies are schematic.
WEEK8 · TO PI C8 · PI EC HA RTS
Building a Pie and a Pie of Pie
On the Insert tab choose Pie: a 2D pie, a 3D pie or a doughnut chart, which differ only a little in presentation. A 2D pie
appears at once. Add data labels from the plus icon to show the numbers for each category, with a legend at the
bottom; click the pie to change colours. For the book problem, select the whole data range and choose pie of pie. The
chart takes the last three figures of the data and draws them in a smaller second pie, so the three book types appear
as the split of one slice. Format the labels: right-click the numbers, choose Format Data Labels and tick Percentage to
show each share; clear Value if the amounts are not wanted. Clear leader lines, the lines that connect labels with the
pie elements, if you do not want them. The size of the smaller pie is set in Series Options as the Second Plot Size: at
100% it equals the first pie, but a smaller size such as 60% makes it easier to see that it is a subset of the larger pie.
◈ KEYI DE A
Pie charts show shares of one total. Pie of pie adds a second level for a category with sub-parts.
⚠ CO MMO NPITF ALL
Using a pie when the values do not add up to a meaningful whole, or forgetting that pie of pie uses the last three
figures of the range.
◎ E XAM POI NT ER
Name the chart for the question (share of a total), the route (Insert, Pie) and the label settings (Percentage on, leader
lines off).
◍ INP RAC TICE
A category manager sees how much books contribute to overall sales and how the three book types divide it.
QUICKREC AP · TOPIC8
Pie, 3D pie and doughnut show each category's share of the total.
Pie of pie takes the last three figures for the smaller pie.
Format Data Labels: Percentage on, Value off; remove leader lines if unwanted.
Second Plot Size: 100% equals the first pie; about 60% shows a subset.
  - **9.** Scatter Plots and Other Charts
PA RT B · TO PI C9OF11 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
A scatter plot shows how two numbers relate, a bubble chart adds a third, a filled map shows values by region
and a combo chart with a secondary axis handles series on very different scales.
Why T his Matters
Some retail questions are not about categories at all. How is advertising spend related to the sales revenue it brings?
Does customer rating move with either? Are values by state or region easy to compare in a table? And what do you do
when one series, such as total revenue, is so much larger than another, such as a profit margin percentage, that the
smaller one flattens against the axis? Excel has a chart for each case.
WEEK8 · TO PI C9 · SC ATTE RA ND O THE RC HA RTS
SC AT TE R, BU BBLE ANDCOM BO CHA RT S
Scatter, bubble and combo charts                                                      Combo chart: when scales differ
profit margin
(line, right axis %)
revenue
(columns)
scatter: spend against revenue                          bubble: size is a third variable   schematic: monthly revenue and profit margin
scatter shows how two numbers move together (advertising spend                         when one series dwarfs another, a line or bar chart hides the small
on x, sales revenue on y); a third column, customer rating, can set                        one; select the data, Insert, Combo, then Change Chart Type
the bubble diameter: a bubble chart needs at least three variables
without a secondary axis the two draw as consecutive lines; tick the
filled map: a column of states, countries or regions and a column of                   secondary axis for profit margin and show it as a line: percentages on
values; Insert, then Maps, then Filled Map; restyle title and colour                             one side, total revenue per month on the other
the Excel steps: Insert tab, the chart group, then Change Chart Type
to add lines to a scatter
Figure 9.1 The variables, the bubble size, the map and the secondary axis are the video's; the plots are schematic.
Scatter, Bubble, Filled Map and Combo
The data table has advertising spend in dollars, the sales revenue for each spend and a customer rating. With only the
first two columns, choose Insert and then Scatter: advertising spend sits on the x axis and sales revenue on the y axis,
showing how they are related. Change Chart Type lets you add lines. A bubble chart is very similar but needs at least
three variables: choose Insert, Scatter, then Bubble, and the third variable, here the customer rating, sets the size (the
diameter) of each circle. A filled map needs a column of names, such as states, countries or regions, and a column of
associated values: choose Insert, then Maps, and the chart shades each place by its value; the title, style and colour
can be changed. When the values in different columns differ so much that a line or bar chart cannot show the smaller
ones properly (they come out too small in height), select the data and choose Insert, then a combo chart. In Change
Chart Type, mark a series as a secondary axis. Without one, the two series draw as two consecutive lines. With the
profit margin set to show as a line on a secondary axis, the percentages appear on one side and the total revenue
generated per month on the other, which makes both changes easy to read.
◈ KEYI DE A
Choose the chart by the data: two numbers (scatter), three (bubble), values by place (filled map) and different scales
(combo with a secondary axis).
⚠ CO MMO NPITF ALL
Plotting a percentage and a large money total on one axis. The percentage line flattens and says nothing until it has
its own axis.
◎ E XAM POI NT ER
Say what each variable does (x, y and bubble size), what a filled map needs (names and values) and why a combo
chart uses a secondary axis.
◍ INP RAC TICE
Plotting advertising spend against sales revenue shows quickly whether more spend goes with more revenue.
WEEK8 · TO PI C9 · SC ATTE RA ND O THE RC HA RTS
QUICKREC AP · TOPIC9
Scatter: x and y variables show a relationship; lines can be added.
Bubble: at least three variables; the third sets the circle size.
Filled map: a column of places and a column of values.
Combo chart: assign a secondary axis, for example profit margin as a line in percentages.
  - **10.** Pivot Charts
PA RT B · TO PI C10OF11 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
A pivot table summarises large data without changing the source, a pivot chart shows it visually and stays linked
to it and fields, filters and slicers let you slice the data in seconds.
Why T his Matters
A retail data set can hold thousands of rows: products sold from different stores in Indian cities, grouped into zones,
with the category, product name, payment mode, quantity, price, total sales and customer type (regular or member).
Reading it row by row answers nothing. A pivot table is the Excel feature that summarises, organises and analyses
large amounts of data without changing the original data set. Alongside it, a pivot chart is its visual form, and the two
are linked: a change made in either is reflected automatically in the other.
A PI VOTCHA RT ANDITS TA BLE , LI N KE D
A pivot chart and pivot table, linked                                                              Pivot chart fields
summarise large data without changing the original set; a change in the
chart or the table is reflected in the other                               Axis (categories)                                 Legend (series)
store city                                   product category
Store city                        Electronics             Groceries               Total
Delhi                             6,499                   720                     7,219                      Values                                             Filters
total sales                                   payment mode
Mumbai                            2,998                   140                     3,138
Ahmedabad                         2,398                   —                       2,398                    drag a field into an area; the chart and table both redraw
the video's sales, in rupees, read from its spoken numbers; Delhi's total
filter by payment mode: cash only; credit card and UPI together;
7,219 = 6,499 + 720 and Mumbai's 3,138 = 2,998 + 140 recompute
pick several items at once, then OK
The data set
click anywhere in the chart or table to bring back the field pane
products sold from stores in Indian cities, grouped into zones; fields:
and keep changing the view
category, product name, payment mode, quantity, price, total sales,
customer type (regular or member)
a second filter level is possible: payment mode first, customer type
Insert, then PivotChart (chart only) or PivotChart and PivotTable (both),                 second (for example, regular customers paying by cash or card)
on a new worksheet for clarity
Figure 10.1 The fields, the rupee sales and the filters are the video's; 6,499 + 720 = 7,219 and 2,998 + 140 = 3,138 recompute.
WEEK8 · TO PI C10 · PI VO TC HA RTS
Creating a Pivot Chart and Using Its Fields
Select the data, then choose Insert. There are two routes: PivotChart alone creates only the chart, while PivotChart
and PivotTable creates both at once. Choose a location (the same sheet, or a new worksheet, which the video prefers
for clarity). Two boxes appear, with the PivotChart Fields pane at the right. It has four areas: axis (categories), legend
(series), values and filters. Place store city on the axis, and the cities appear as the rows of the table. Put category in
the legend, and the categories become columns. Drag total sales into values to get the amounts. In the example,
Ahmedabad shows electronics sales of 2,398 rupees, Delhi 6,499 for electronics and 720 for groceries (a total of
7,219) and Mumbai 2,998 for electronics and 140 for groceries (a total of 3,138). For a filter, drag payment mode into
the filters area: it appears at the top of the table and chart, and choosing cash shows only cash transactions in both.
Choosing credit card shows only those; selecting several items, such as credit card and UPI, shows both. Clicking
anywhere in the table or chart brings back the field pane so that you can keep changing the view.
G RO U PI NG BY ZONE , RO WSHA RE SANDS LI CE RS
Grouping by zone, and shares of a row total                                                     Slicers: buttons that filter
Zone                    Cities in the zone
1 click in the chart; open the PivotChart Analyse tab
East                    Kolkata
2 Insert Slicer; tick zone, store city, category, payment mode
North                   Delhi
South                   Bangalore, Chennai, Hyderabad                                     3 move and resize the buttons where you want them
West                    Ahmedabad, Mumbai, Pune
4 click a button to filter the chart and table together
putting zone above store city takes precedence: the data show by zone,
then split into cities
click one city and one payment mode and the chart narrows at once;
Show values as: percentage of row total                                                choose West and all western locations appear
Store city                             Electronics              Groceries                             Value Field Settings, Show Values As, offers other views of the
same table (the video demonstrates percentage of row total)
Kolkata                                100%                     —
filters can be removed again to restore the full view
Delhi                                  90.03%                   9.97%
Delhi: 6,499 ÷ 7,219 = 90.03% and 720 ÷ 7,219 = 9.97% (recomputed)
Figure 10.2 The zones, the 90.03% and 9.97% and the slicer steps are the video's; the percentages recompute (6,499 ÷ 7,219 and 720 ÷
7,219).
Hierarchies, Row Shares and Slicers
Add zone to the rows. Placed above store city, zone takes precedence: East has only Kolkata, North only Delhi, South
has Bangalore, Chennai and Hyderabad and West has Ahmedabad, Mumbai and Pune, with the data shown by zone
and then split into cities. To see each category's percentage contribution, open Value Field Settings, choose Show
Values As and pick percentage of row total: Kolkata electronics is 100% of its row, while Delhi shows electronics at
90.03% and groceries at 9.97%. More levels can be added to the filters: with payment mode first and customer type
second, you can select cash and credit card payments and then look at what share of regular customers paid that
way, and the chart and table change together. Slicers are an easier way to filter. In the PivotChart Analyse tab, choose
Insert Slicer and tick fields such as zone, store city, category and payment mode. Each becomes a set of buttons that
can be moved and resized. Clicking a button filters the chart and table: one city shows its payment modes and
categories (for example, a store in the West zone with only cash transactions and only electronics sold, or a store in
the North zone with credit card and UPI transactions covering electronics and groceries), and choosing West shows
all the western locations. A filter is cleared with the clear button on the slicer.
WEEK8 · TO PI C10 · PI VO TC HA RTS
◈ KEYI DE A
A pivot chart gives a linked, interactive summary of a large data set: drag fields, filter, group and slice without
touching the source data.
⚠ CO MMO NPITF ALL
Editing the source data as if it were the pivot table. The source is unchanged by the pivot; change the field layout
instead.
◎ E XAM POI NT ER
Name the four field areas (axis, legend, values, filters), the two Insert routes, how Show Values As gives shares and
how slicers filter with buttons.
◍ INP RAC TICE
A zone-and-city pivot shows at once that Delhi's electronics make up 90.03% of its sales.
QUICKREC AP · TOPIC10
Pivot table: summarises without changing the data; pivot chart: its linked visual form.
Insert: PivotChart alone, or PivotChart and PivotTable; use a new worksheet for clarity.
Fields: axis, legend, values, filters; payment mode as a filter; zone above city.
Show Values As, percentage of row total: Delhi 90.03% and 9.97%; slicers filter with buttons.
  - **11.** Summarising Data with a Histogram
PA RT B · TO PI C11OF11 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
A histogram groups numerical data into bins to show shape, spread and pattern, and a Pareto chart ranks the
bins by frequency with a cumulative percentage line.
Why T his Matters
A list of purchase values or store traffic counts does not show how the numbers are spread: are they clustered,
skewed or scattered? A histogram is the graph that displays the frequency distribution of numerical data. It groups
continuous data into intervals called bins, and the height of each bar is the number of observations in a bin, which
helps to identify the shape, spread and pattern of the data.
WEEK8 · TO PI C11 · HI STO G RA M
HISTOG RA M , BI NSAND PA RE TOCHA RT
Histogram: the shape of numerical data                                                          Histogram against bar chart
Histogram                          Bar chart
Data                          numerical                          categorical
Groups                        intervals (bins)                   categories
Bars                          touch                              separated
Shows                         distribution                       comparison
change it: right-click the axis, Format Axis, Axis Options:
schematic: bars touch because the numbers are continuous
bin width 140 to 70, then 35; or set the number of bins (seven to 14)
bins group the values into intervals; each bar's height is the
number of observations in its bin; the shape, spread and pattern show                    hover over a bar for its lower and upper boundary and its frequency
data: lowest 503, highest 981; Excel sets the bin width itself, here 140,
giving four groups; the axis runs to 1,063 because the last bin ends there
Pareto chart
bars in descending order of frequency with a cumulative % line
a bin takes values above its lower edge up to and including its upper                   on a secondary axis; Insert, then Pareto, to find the factors that matter most;
edge: 538 sits in the 503 to 538 bar, and the next bar holds above 538                       here the 783 to 923 group, frequency 18, comes first, then 503 to 643
up to 573
Figure 11.1 The data range (503 to 981), the bin widths 140, 70 and 35, the move from seven to 14 bins and the Pareto groups are the
video's; the bars are schematic.
Building and Adjusting a Histogram
Select all the data points, choose Insert, then Histogram and give the chart a title (for example, Sales value). In the
video the data run from a lowest value of 503 to a highest of 981, and Excel sets the bin width automatically at 140,
giving four interval groups (the axis runs from 503 to 1,063, where the last bin ends). A histogram differs from a bar
chart. It is used for numerical data, where a bar chart is used for categorical data; it groups data into intervals, where a
bar chart compares categories; its bars touch because the numbers are continuous, where bar chart bars are
separated; and it shows distribution, where a bar chart shows comparison. To change the bins, right-click the axis,
choose Format Axis and go to Axis Options. The automatic width was 140: setting 70 changes the histogram, and 35
gives new groups. You can instead set the number of bins: the video moves from seven bins to 14. Colour and style
can be changed from the chart buttons. Hovering over a bar shows its lower and upper boundary and its frequency.
Note how boundaries work: with 503 and 538 as two boundary points, a value of 538 is counted in the bar ending at
538, and the next bar, which starts at 538, takes values above 538 up to 573, and the next takes values above 573 up
to 608.
T he Pareto Chart
A Pareto chart combines a bar chart and a line chart. It shows the data in descending order of frequency, with a
cumulative line on a secondary axis as a percentage of the total, so it identifies the most significant factors behind a
problem or result. To make one, either click an existing chart, choose Chart Design and Change Chart Type or start
from the numbers, choose Insert and pick the Pareto option. Note that it does not start from the lowest number: the
lowest value, 503, appears in the second group, because most of the values fall between 783 and 923, a group with a
frequency of 18, and the second-largest group lies between 503 and 643. The Pareto chart therefore shows which
groups matter most for attention.
WEEK8 · TO PI C11 · HI STO G RA M
Checking the Bins by Hand
Bin width                             Working: (1,063 − 503) ÷ width                  Bins and first boundaries
140 (automatic)                       560 ÷ 140                                       4: 503 to 643, 643 to 783, 783 to 923, 923 to 1,063
  - **70.** 560 ÷ 70                                        8 (the video speaks of seven)
  - **35.** 560 ÷ 35                                        16: 503 to 538, 538 to 573, 573 to 608, and so on
Computed here from the video's range. The Pareto groups the video names, 783 to 923 (frequency 18) and 503 to 643, are the width-140 bins; the video also calls
the first histogram "four interval groups".
◈ KEYI DE A
Use a histogram to see how numerical data are distributed, and a Pareto chart to see which groups carry most of the
weight.
⚠ CO MMO NPITF ALL
Using a bar chart for numerical data, or reading a boundary value in the wrong bin. A bin includes its upper edge and
starts above its lower edge.
◎ E XAM POI NT ER
Contrast the histogram with the bar chart on four points, and say how to set the bin width or the number of bins in
Axis Options.
◍ INP RAC TICE
A bin width of 35 instead of the automatic 140 reveals the finer shape of purchase values.
QUICKREC AP · TOPIC11
Histogram: frequency of numerical data in bins; bars touch.
Insert, Histogram; Format Axis, Axis Options: bin width (140, 70, 35) or number of bins (7 to 14).
Histogram for distribution and numerical data; bar chart for category comparison.
Pareto: bars in descending order plus a cumulative percentage line on a secondary axis.
WEEK8 · CO NSO LI D ATI ON
Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO             What you should now be able to do                                                                                       Where it was covered
  - **1.** Explain the role of retail data and analytics in supporting retail decisions                                            Topics 1 and 4 · Figs 1.1, 1.2, 4.1,
4.2
  - **2.** Identify key sources and requirements for managing retail data for analysis                                             Topics 2, 3 and 5 · Figs 2.1 to 3.2,
5.1, 5.2
  - **3.** Use basic Excel tools to summarise and interpret retail data                                                            Topics 6 to 11 · Figs 6.1 to 11.1
The Module in Brief
This module explored how data analytics turns raw, organised data into meaningful information that managers can
use to make decisions. It examined the relationship between data, information and strategic insight, evaluated the
sources of retail data, from transaction logs to customer feedback, and discussed how to prepare and manage the
data. Four principles stand out. First, raw retail data is the foundation for actionable insight. Second, different sources
serve different purposes, so you must match the right source, such as loyalty logs or inventory records, to your
business question. Third, analysis is only as good as the data preparation, and selecting and organising relevant data
is half the battle. Fourth, retail analytics is the bridge between raw numbers and confident, evidence-based
management decisions. In Excel, standard charts summarise and communicate clear patterns in sales or marketing
data, pivot charts let you slice, dice and analyse complex data sets on the fly, and histograms show the underlying
distribution of numerical data such as purchase values or store traffic; productivity techniques such as sorting,
filtering and structured tables keep the analysis clean, quick and reliable. The practical workflow is to start with the
end in mind and determine exactly what data the decision needs, to clean, organise and structure the raw data before
analysis and to use Excel as a practical, accessible toolkit to summarise, visualise and interpret it. Excel and analytical
tools do the heavy lifting, but the real value comes from interpreting the output and connecting it back to strategic
retail action.
THEMODU LE AT AG LA NCE
From raw numbers to a retail decision
Ask                                      Gather                                         Prepare                                      Show
a sharp business                        match the right source to                         structure, clean and                      Excel charts, pivots and
question; four types of                    the question; integrate                             govern the data                        histograms; interpret and
analytics                                                                                                                                act
Excel and analytical tools do the heavy lifting; the value is in interpreting the output and acting on it
Start with the end in mind: the decision you must make
Figure M1 Ask, gather, prepare and show: the module in four moves.
WEEK8 · CO NSO LI D ATI ON
Glossary and Self-Check
Term                                    Definition                                                                      Topic
Bin                                     An interval of values counted in one histogram bar
Combo chart                             A chart that mixes types, such as columns with a line, for different scales     9
Data freshness                          The ratio of recently validated records to total records                        5
Data warehouse                          The central store of cleaned data used for analysis                             5
Descriptive analytics                   Summarises what happened                                                        1
Diagnostic analytics                    Investigates why it happened                                                    1
ETL                                     Extract, transform and load: moves standardised data to the warehouse           5
Term                                    Definition                                                                      Topic
External data                           Demographics, competitor prices and macroeconomic trends                        3
Histogram                               A graph of the frequency distribution of numerical data
Internal data                           Transactions, loyalty, inventory and service records from inside the business   3
Market basket                           The set of items bought together in one transaction                             2
Merchandise hierarchy                   SKU, subcategory, category, department and division                             2
Pareto chart                            Bars in descending order with a cumulative percentage line
Pivot chart                             A chart linked to a pivot table, which summarises large data
Term                                    Definition                                                                      Topic
Predictive analytics                    Estimates what is likely to happen, with uncertainty                            1
Prescriptive analytics                  Recommends what to do given objectives and constraints                          1
RBAC                                    Role-based access control: each role sees only the data it needs                5
Record linking                          Joining one customer's records across systems with a common identifier          5
Secondary axis                          A second scale, for example percentages beside revenue                          9
Slicer                                  A button that filters a pivot chart and table together
Unfulfilled demand                      Demand that point-of-sale data cannot show, such as for sold-out items          3
WEEK8 · CO NSO LI D ATI ON

### Self-Check
Ungraded practice. Answer from memory first, then check.
Q1 Which type of analytics answers what happened, why, what is likely and what to do?
Descriptive, diagnostic, predictive, prescriptive. Value arises only when the manager acts on the answer.
Q2 Name the five dimensions of retail data.
Product, customer, transaction, store or channel, time.
Q3 Apparel sales fall 8%. Which three cuts localised the problem in the example?
Product hierarchy, store channel, time. Formal coats, northern stores, after week three.
Q4 Why can zero sales hide strong demand, and which data fix it?
An item sold out records no sales. Overlay inventory records, and use cart additions as a sign of intent.
Q5 What are the three steps of the question-first selection framework?
State the question, decide the evidence, select only the sources that supply it.
Q6 Store A's sales fall but its shelves show stock-outs and a new competitor opened nearby. Is demand weak?
No. The cause is an assortment mismatch with stock-outs and competition; the fix was an 11% lift.
Q7 What does ETL do, and why have a separate warehouse?
It extracts, standardises and loads data. The warehouse keeps heavy queries away from live checkouts.
Q8 Which chart: a share of a total; parts of a whole over time; two related numbers; revenue with a percentage?
Pie; stacked column; scatter; combo chart with a secondary axis.
Q9 Delhi's pivot row has electronics 6,499 and groceries 720. What are its row shares?
90.03% and 9.97%. 6,499 ÷ 7,219 and 720 ÷ 7,219; use Show Values As, percentage of row total.
Q10 How does a histogram differ from a bar chart, and how do you change its bins?
Numerical data with touching bars against categories with separate bars. Format Axis, Axis Options: bin width or number of bins.
