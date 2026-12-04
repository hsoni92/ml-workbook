# Module 4: E-Commerce Data Models and E-Commerce Intelligence Systems

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTINGO RI ENTED
How to use these notes
Key terms and notation at a glance
- **Part A.** Lesson 1 · Facts and Dimensions in Commerce Analytics
  - **1.** Facts versus dimensions
  - **2.** Star schema basics
- **Part B.** Lesson 2 · Product, Order and Inventory Data Models
  - **3.** Core e-commerce entities and relationships
  - **4.** Modelling challenges: returns, bundles and variants
- **Part C.** Lesson 3 · User Behaviour Event Schemas
  - **5.** Designing an event schema
  - **6.** Schema versioning
- **Part D.** Lesson 4 · Commerce Data Governance Basics
  - **7.** Data quality and access control
  - **8.** Documentation, metadata and consent
E    Lesson 5 · E-Commerce Platf orms and T echnology Landscape
  - **9.** Types of e-commerce platforms
  - **10.** India's platform landscape and ONDC
CONSO LI D AT ION
Module summary, by learning objective
Concept map, glossary and self-check
WEEK4 · F RO NT M ATTE R
This module covers how e-commerce data is structured, modelled and governed, and what technology and platform
choices underpin it. Learners will work with facts and dimensions, product, order and inventory data models, event
schemas, foundational data-governance practices and the major types of e-commerce platforms in use today.
By the end of the module, when a number looks wrong, you will know exactly which part of the system to check first.
That ability to trace a wrong number back to its source, instead of staring at a dashboard wondering what happened,
is the quality the module is built to give you.
Learning objectives
By the end of this module, you will be able to:
  - **1.** Identify fact and dimension tables and describe basic star-schema design.
  - **2.** Describe how product, order and inventory data relate to each other.
  - **3.** Design and version a user-behaviour event schema.
  - **4.** Explain core data-governance and data-quality practices for commerce analytics.
  - **5.** Differentiate e-commerce platform architectures and describe how platform choice affects analytics.
Topic map
Topic           What it covers                                                                          Lesson   Serves
  - **1.** Fact and dimension tables, their opposite shapes and why they are kept apart            1        LO 1
  - **2.** The star schema, the snowflake alternative and a four-step design framework             1        LO 1
  - **3.** Customer, product, order, order items and inventory; keys, and silent corruption        2        LO 2
  - **4.** Returns, bundles and variants: the structures that stop the clean model breaking        2        LO 2
  - **5.** The four components of an event record and how to keep it self-sufficient               3        LO 3
  - **6.** Version tags, the changelog and the schema registry                                     3        LO 3
  - **7.** Completeness, consistency and range checks; role-based access control                   4        LO 4
  - **8.** The data dictionary, metadata and the consent log                                       4        LO 4
  - **9.** Monolithic, headless and custom platforms, and the cost of measuring on each            5        LO 5
  - **10.** ONDC as an open protocol; buyer, seller and logistics records; rebuilding transaction   5        LO 5
visibility
WEEK4 · F RO NT M ATTE R
Beyond the videos
Activity                           What it involves                                                                    Time
Practice quizzes                   One quiz at the end of each lesson, based on the lesson content                     —
Reading 1                          To be provided                                                                      —
Reference                          Judah Phillips, Ecommerce Analytics: Chapter 5 (data model and technology),         —
Chapter 12 (platforms) and Chapter 14 (governance)
Experiential lab                   Design a simplified e-commerce data model                                           60 mins
Live session                       Understanding data relationships in e-commerce; discussion on governance            60 mins
and data quality issues
Key terms and notation at a glance
Skim these before your first read; they carry most of the module's vocabulary.
Fact t able                                                            Dim ensio n t able
Stores the quantitative measurements of business events,               Stores the descriptive context used to filter, slice and group
plus foreign keys. Narrow and tall.                                    the facts. Wide and short.
St ar schem a                                                          Sno wf lake schem a
A fact table at the centre with dimension tables around it,            Dimensions split further into linked tables. Saves a little
each joined by a direct key.                                           space, costs extra joins.
Prim ary and f o reign keys                                            Surro gat e key
A primary key identifies a row; a foreign key in another table         An arbitrary system-generated number with no business
points to it.                                                          meaning, such as product ID 42.
Silent dat a co rrupt io n                                             Ret urn reco rd
A broken link that raises no error but quietly produces wrong          A separate, immutable record of a return, anchored to the
numbers.                                                               original order.
Bundle m apping t able                                                 Event schem a
Maps each bundle to its component products, quantities and             A standard structure for recording what a user did, when and
individual prices.                                                     who did it.
Schem a versio n                                                       Schem a regist ry
An integer tag in every event record that says which                   A central service that stores each version's definition and
structure it follows.                                                  rejects events that do not match.
Qualit y pass                                                          Ro le-based access co nt ro l
A record passes only if it is complete, consistent and within          Permissions are given to roles, not to individuals.
range.
Dat a dict io nary                                                     Headless archit ect ure
The instruction manual for a data set: type, meaning, allowed          A custom storefront on a managed back end, joined by an
values and relations.                                                  API.
ONDC                                                                   Transact io n visibilit y
The Open Network for Digital Commerce: an open protocol                On ONDC, buyer app data plus seller app data plus logistics
that lets compliant buyer and seller apps interoperate.                data, assembled by the analyst.
WEEK4 · F RO NT M ATTE R
The formulas worth memorising
Quantity                           Formula or rule                                            Worked instance
Component refund                   component price ÷ sum of component prices ×                $20 ÷ $90 × $81 = $18
bundle price paid
Quality pass                       completeness AND consistency AND range                     Any failed check flags the record
Event record                       {event name, properties, timestamp, user ID,               cart_added
session ID, context}
Changelog entry                    {version, date, changes: field, action, reason}            Version 2 adds currency
Cost of missing                    hours lost × hourly rate                                   25 × $80 = $2,000
documentation
Platform trade-off                 speed to launch ∝ 1 ÷ freedom; effort ∝ freedom            SaaS is fast, custom is flexible
Transaction visibility on          buyer app data + seller app data + logistics data          One purchase, three records
ONDC
3 min → 2 s                           $18                               99%                                    $500
the same Paris revenue                the fair refund for a $20         less to write a data dictionary        monthly cost of the add-on a
query, before and after a star        moisturiser returned from an      entry ($20) than to                    monolithic platform needed
schema                                $81 bundle                        rediscover it ($2,000)                 for one tracking event
WEEK4 · TO PI C1 · FA C TS VE RSU SDIME NSI O NS
P AR TA · L ES SON1 · FAC TS AND DIM ENS IO NS INCOMM ER CE ANAL YTICS
Facts versus Dimensions
Topic 1 of 10 · Serves learning objective 1
IN ONE LINE
Facts are the measurable events and dimensions are the context around them; keeping the two in separate
tables makes analytical queries fast, because the huge table stays narrow and the descriptive detail lives in
small ones.
Why this matters
The festival's main transaction feed is processing thousands of voucher sales every minute. Kiran can see the dollar
amounts, but he has no idea which ticket tiers are buying them. To unlock business insight, the core events must be
separated from their descriptive context.
Now picture an online fashion store after five years of trading, with 40 million order records. Each record holds the
order identifier, customer identifier, product identifier and transaction amount. The business team asks: how much
revenue did we generate from customers in Paris who signed up in the last year, broken down by product category? On
the operational database this means joining five highly normalised tables: orders, customers, products, categories and
locations. The query scans millions of rows across tangled relationships and takes three minutes, leaving the
dashboards frozen. Transactional databases are designed for fast individual updates, not heavy analytical
aggregations.
T wo kinds of table
Think of a store receipt. The receipt is a single event: a transaction occurred and an amount of money changed hands.
That numeric value is a fact. But who bought the product, which exact item and when are the descriptive attributes
that give the event context; these are dimensions.
FAC TT ABLE D IM E NS IO NTA BLE
Stores the quantitative measurements of business events,             Stores the descriptive context used to filter, slice and
along with foreign keys. It sits at the very centre of the           group the measurements: customer names, cities, product
schema. Narrow and extremely tall: a few columns, mostly             categories, brand details. Wide and short: many descriptive
numeric identifiers and measurements, but millions or                columns, far fewer rows.
billions of rows.
Because the fact table is narrow, database engines can scan it at lightning speed. A retailer might have 40 million
orders but only 600,000 customers. Keeping the massive event table narrow and the heavy descriptive text in smaller
tables optimises both storage efficiency and query performance.
WEEK4 · TO PI C1 · FA C TS VE RSU SDIME NSI O NS
THEST RU CTU RA LASYMMET RY BE HINDTHES PE ED
FACT TABLE
DIMENSION TABLE
foreign key
Orders                                                                       Customers
wide and short
600,000 rows · many descriptive columns
narrow and tall
40 million rows · few columns
Narrow and tall to scan fast · wide and short to describe richly
Figure 1.1 Each order row points to a single customer row through a foreign key. One customer can place many orders, so the
relationship is one to many.
Worked example · the Paris revenue query
Step         What the database engine does
  - **1.** Start at the central Orders fact table, which holds the raw numeric transaction amounts
  - **2.** Join to the customer and product dimension tables through their identifiers
  - **3.** Filter the customer dimension for city = Paris and a sign-up date in the last year; the table is small, so this is almost
instant
  - **4.** Group the remaining records by the product category column from the product dimension
  - **5.** Sum the transaction amounts from the fact table
Because the engine scanned only a narrow fact table and joined it to small dimension tables, the whole process takes
two seconds, against three minutes on the operational database.
Keep dimensions wide and f acts narrow
Some beginners think adding columns to a dimension table will slow the system. In reality, dimension tables should
be kept as wide as possible, packed with rich descriptive attributes.
Size              Size
Add ten descriptive columns to…                                                                               Effect
before            after
the customer dimension (600,000 rows)                                     300MB             600MB             Negligible: a few extra milliseconds to
scan
the orders fact table (40 million rows)                                   40GB              90GB              Scan time suffers; every query slows
down
WEEK4 · TO PI C1 · FA C TS VE RSU SDIME NSI O NS
Pre-aggregation: a second payof f
An executive dashboard needs daily revenue by city and product category. If it queries the granular Orders fact table
directly, it scans 40 million rows on every refresh, which takes several seconds. Because facts and dimensions are
already separate, an aggregate fact table can be built: a daily order summary that stores pre-summarised totals
grouped by day, city and product category. This cuts the active data set from 40 million rows to 500,000, and the
dashboard query drops from eight seconds to 200 milliseconds. This optimisation is possible only because facts were
separated from dimensions in the first place.
◈ KEYI DE A
Facts are the quantitative measurements of business events and live in narrow, tall tables at the centre of the
schema. Dimensions are the rich descriptive contexts around them, in wide, short tables. Keeping them separate
enables rapid scans, efficient joins and pre-aggregation.
⚠ CO MMO NPITF ALL
Treating facts and dimensions as interchangeable, or trying to keep dimension tables as narrow as possible. The
damage comes from adding descriptive columns to the huge fact table, not to the small dimension.
◎ E XAM POI NT ER
Describe an analytical query in the video's order: start at the fact table, join to the dimensions, filter on a dimension
attribute, group by another dimension attribute, then sum the fact measure. State which table is narrow and tall and
which is wide and short.
◍ INP RAC TICE
The executive dashboard that showed daily revenue by city and category scanned 40 million rows on every refresh.
Pointed at a 500,000-row daily summary table, the same question comes back in 200 milliseconds instead of eight
seconds.
QUICKREC AP · TOPIC1
Transactional databases slow down under complex multi-table joins: three minutes for the Paris query.
Splitting numeric measurements from descriptive context restores performance: two seconds.
Fact tables stay narrow for rapid scans; wide dimension tables give rich filtering.
Ten extra columns cost 300MB in the dimension but 50GB in the fact table.
Grouping metrics into a summary table cuts scanned rows from 40 million to 500,000.
WEEK4 · TO PI C2 · STA R SC HE MA BA SI CS
  - **2.** Star Schema Basics
PA RT A · TO PI C2OF10 · SE RV ES LE A RNI NG O BJ EC TI VE1
IN ONE LINE
A star schema puts one lean fact table at the centre and connects each dimension to it directly, so many
different reports can run against the same single source of truth.
Why this matters
At the festival, the security team needs real-time entry volumes by gate while the finance desk demands instant
transaction updates by payment type. Instead of building two separate slow systems, Maya feeds both dashboards
from a single centralised transaction hub. A single hub serves many analytical dimensions, and each dimension
captures only the descriptive context its report needs.
The same applies to a growing e-commerce platform. The merchandising team needs total revenue by product
category; the regional sales team needs total revenue by customer city. Both are analysing the same transactional
history. Building two separate customised data sets would duplicate millions of rows, waste expensive storage and
risk creating conflicting versions of the truth. What is needed is one consistent source that serves both perspectives.
Building the star
Transactional data has two personalities. Facts are the quantitative events being measured, such as an order amount
or an item quantity. Dimensions are the descriptive context: who bought the product, what category it belongs to and
when it was bought. Separating them means each piece of information is stored exactly once. Physically, the
separation is implemented with primary keys and foreign keys. In the centre sits a lean, fast fact table holding only
numeric metrics and a set of foreign keys. Each dimension table is built around a primary key that uniquely identifies a
descriptive entity, such as a specific product. The foreign keys in the fact table point directly to these primary keys,
creating the referential link that makes joins seamless.
WEEK4 · TO PI C2 · STA R SC HE MA BA SI CS
AS TA RSCHEMA : ONEHU B, FO UR PO INTS
Product dimension
descriptive context
FK → PK
Orders · fact table
Date dimension            FK → PK                                                     FK → PK            Store dimension
metrics + foreign keys
descriptive context                                                                                      descriptive context
hub of the star
FK → PK
Customer dimension
descriptive context
Every dimension joins to the fact table in one hop, through a foreign key that points at the dimension's primary key
Figure 2.1 The fact table is the hub; the product dimension sits to the north, the customer dimension to the south, the date dimension to
the west and the store dimension to the east.
Worked example · two reports, one f act table
Report                                 How the engine answers it
Merchandising: revenue by              Read the central orders table, join it to the product dimension on the product identifier, filter
product category                       for the current quarter and sum the order amounts
Regional sales: revenue by             Read the exact same orders table but join it to the customer dimension instead
customer city
Both queries run against the same central facts, so the answers are perfectly consistent, without duplicating a single
transaction row.
Star, snowf lake and f lat table compared
Flat t able                                                                   St ar sche ma
Every attribute packed into one giant row. A customer with 1,000              Update exactly one row in the customer dimension and every
purchases has name, city and country repeated 1,000 times, and a              historical order instantly reflects the correct context. Dimensions stay
move to a new city means finding and updating all 1,000 rows.                 simple.
Sno wf lake sche ma                                                           T he sno wf lake co st
Dimensions split further: the product dimension links to a separate           Multiple complex joins for every single query, which slows
brand table. Saves a minor amount of disk space.                              performance. The star deliberately trades a tiny amount of storage for
large gains in speed and simplicity.
WEEK4 · TO PI C2 · STA R SC HE MA BA SI CS
Af our-step design f ramework
DESIGNINGASUCCESS FU LS TA RSCHEMA
  - **1.** 2                                      3                               4
Identify the core business         Identify the dimensions to               Assign quantitative            Link them using surrogate
event, such as an order: it
→   analyse it across: product,
→        metrics to the fact table
→             keys
becomes the central fact                customer, date                   and descriptive attributes
table                                                             to the dimensions
The industry standard for e-commerce intelligence, balancing simplicity, performance and maintenance
Figure 2.2 The four steps in sequence.
◈ KEYI DE A
Dividing events from descriptive attributes prevents redundant data storage. It gives a single source of truth: foreign
keys in the central hub reference primary keys in the dimensions.
⚠ CO MMO NPITF ALL
Splitting dimensions further to eliminate every last bit of duplication. The snowflake saves little disk space but forces
multiple complex joins on every query.
◎ E XAM POI NT ER
Follow the four steps in order: core event, dimensions, metrics and attributes, then surrogate keys. Label the fact
table at the centre and the dimensions around it, then say why each dimension joins directly to the single fact table.
◍ INP RAC TICE
Maya's single transaction hub feeds both the security dashboard, entry volumes by gate, and the finance dashboard,
transactions by payment type. Each analyst traverses a different dimensional branch but queries the identical
central fact source.
QUICKREC AP · TOPIC2
Dividing events from descriptive attributes prevents redundant data storage.
Foreign keys in the central hub reference the dimensions' primary keys: a single source of truth.
The star topology enables clean, reliable relational joins.
Denormalised dimensions reduce join complexity; the snowflake adds joins to save a little space.
Four steps: event, dimensions, metrics and attributes, surrogate keys.
WEEK4 · TO PI C3 · CO RE E NTI TI ESA ND RE LATI O NSHI PS
P AR TB · L ES SON2 · PRODUCT , ORD ER AND I NVENT ORYD AT AMOD EL S
Core E-Commerce Entities and Relationships
Topic 3 of 10 · Serves learning objective 2
IN ONE LINE
An e-commerce transaction is an intersection of five core tables bound by keys; when a key link breaks, the
system does not crash, it quietly reports wrong numbers.
Why this matters
A fan steps up with a wristband, ready to redeem merchandise. The tag confirms a valid purchase: one premium
Legendary Merch pack. But the boots locker scanner flashes red: zero inventory of the included collectable hoodie,
even though the racks are full. Searching the central system for the same product ID, Kiran finds 50 units in stock,
while the local scanner sees zero.
The same thing happens on an online furniture store. The dashboard confidently reports 200 sofas in stock, but the
warehouse team walks the floor and counts only 150 boxes. The system did not crash and no error code was thrown.
A catalogue refresh had silently broken the logical link between products and inventory. This is silent data corruption.
Five entities, each with one job
Entity                       Operational purpose
Customer                     Tells us who is buying
Product                      The catalogue's single source of truth
Order                        Records the financial transaction itself
Order items                  Bridges orders and products, because one order can contain multiple items
Inventory                    Tracks physical stock levels
These tables do not float in isolation. They are bound together by identification keys that act as logical pointers.
Worked example · tracing Alice's order
A customer named Alice Chen, customer ID 101, places an order for two sofas and one table on 15 January 2024. This
single business event does not write to one giant spreadsheet; it writes across the database.
Because Alice bought two different types of item, two lines are written to the order items table: one for the sofas
referencing product ID 42, one for the table referencing product ID 88. Inventory is then updated: sofa stock from 50 to
48 and table stock from 20 to 19. The query joins product on order items, with the order items' product ID equal to the
product table's product ID, so the database follows the pointer. If a product ID is deleted or mistyped, say product 42
is missing from the catalogue, the database does not crash during a left join. It simply returns a null for the product
name. The query completes successfully, but the dashboard now has a silent hole.
WEEK4 · TO PI C3 · CO RE E NTI TI ESA ND RE LATI O NSHI PS
ONEO RD E R, FI VE TA BLE S
Customer                          Order                                        Order items                Product
Alice Chen                     order ID 1001                           line 1: product 42 × 2             42 · sofa
customer ID 101                  15 January 2024                          line 2: product 88 × 1             88 · table
refers to customer 101                                                       catalogue truth
Inventory
A single order writes across the
sofa stock 50 → 48
tables, not into one flat sheet.
if product 42 is missing from the                            table stock 20 → 19
Each arrow is a key reference:                       catalogue, the join returns a null:
foreign key → primary key.                           a silent hole, not an error
To answer "what did Alice order?" the query must join the tables back together by following the product ID pointer
Figure 3.1 The order row references Alice's ID; two lines in the order items table reference product 42 and product 88; the inventory
table is updated for each.
Why split the data, and which keys to use
In a flat spreadsheet every order row duplicates the customer's name and email and the product's price. If a product's
price changes, hundreds of historical rows must be retroactively updated, risking massive errors. In a normalised
relational model each piece of data is stored exactly once: a price update happens in a single cell in the product table,
and all future orders reference the correct value.
NAT U RAL K EY                                                                    SU RRO G AT E K EY
A real-world business identifier, such as a stock keeping                         An arbitrary system-generated number with no business
unit (SKU) code. Intuitive, but fragile: if a rebrand changes                     meaning, such as product ID 42. It never changes: only the
every sofa SKU from Sofa 001 to SFW 2020, every                                   SKU text column is updated, and the table relationships
historical order referencing the old SKU breaks.                                  stay intact.
Operational data is asynchronous
In production, tables are rarely updated in one synchronous moment. When a customer confirms an order, the order
table is updated immediately, but the physical inventory is updated asynchronously: an event is emitted to a message
queue, and a downstream fulfilment system processes it to decrement the stock. If that system crashes or the event
is lost, the order table shows the transaction completed while the inventory table remains unchanged. Data engineers
therefore build automated reconciliation jobs that compare total order quantities against physical inventory changes,
to catch discrepancies before they corrupt business decisions.
◈ KEYI DE A
Silent data corruption does not announce itself: no crash, no error code, just wrong numbers. The goal of a data
architect is to build systems that do not fail silently.
⚠ CO MMO NPITF ALL
Using a real-world code such as a SKU as the link between tables. A rebrand then breaks every historical order that
references the old code, where a surrogate key would not have moved.
WEEK4 · TO PI C3 · CO RE E NTI TI ESA ND RE LATI O NSHI PS
◎ E XAM POI NT ER
State the three principles: always normalise the core entities to establish a single source of truth; use stable
surrogate keys to safeguard relationships against shifting business definitions; and treat operational data as
asynchronous, with continuous reconciliation pipelines to catch silent mismatches.
◍ INP RAC TICE
The furniture dashboard showed 200 sofas against 150 on the warehouse floor: a gap of 50. A catalogue refresh
had broken the link between products and inventory, and nothing in the system said so.
QUICKREC AP · TOPIC3
Five entities: customer, product, order, order items, inventory, bound by keys.
Alice's order wrote to every table: stock fell from 50 to 48 and from 20 to 19.
A left join with a missing product ID returns a null, not an error: a silent hole.
Surrogate keys decouple records from volatile business rules such as SKU codes.
Asynchronous fulfilment can fail without an alert; automated reconciliation uncovers the stock gaps.
W E E K 4 · TO PI C 4 · RE TU RNS, BU ND LE S A ND VA RI A NTS
  - **4.** Modelling Challenges: Returns, Bundles and Variants
PA RT B · TO PI C4OF10 · SE RV ES LE A RNI NG O BJ EC TI VE2
IN ONE LINE
Returns, bundles and variants each need their own structure: a separate return record, a bundle mapping table
and a parent-child SKU hierarchy, or the first return of a bundle sale corrupts the inventory and the ledger.
Why this matters
When an attendee returns a single item from a multi-product bundle, the point of sale system often panics. Without
the right data structure, calculating a fair partial refund or updating stock levels is nearly impossible. The system
recognises the bundle only as a single, indivisible product with no mapped component structure, so there is no
formula for a fair proportional refund.
A first e-commerce database imagines a clean, linear world: a customer places an order, the order contains a product
and the inventory count is decremented by the quantity purchased. That assumes every sale is final, every product is
one distinct item and inventory is a single number per product. Real retail is more complex: customers return products,
businesses package items as discounted bundles, and single products exist in several colours and sizes.
Worked example · the glow kit return
A beauty brand sells a curated glow kit containing a cleanser normally priced at $30, a serum at $40 and a moisturiser
at $20: $90 if bought individually. The kit is sold as a single bundle for $81, a 10% discount. Two weeks later the
customer returns just the moisturiser. Refunding its full individual price of $20 over-refunds, because the customer
bought it at a discount. Refunding one third of the bundle price, $27, pays back more than the moisturiser was ever
worth within the bundle. The bundle's component structure is needed.
Component refund = individual component price ÷ sum of all component prices × bundle price paid
$20 ÷ $90 × $81 = exactly $18, with the discount distributed proportionally across all items
T hree challenges
Challenge              The problem                                                       The pattern that solves it
Returns                A return is not a negative order; it is a unique                  A dedicated return record, anchored to the original
historical event that must preserve the original                  order by a foreign key
transaction
Bundles                Marketed as one product, but the warehouse                        A bundle mapping table: components, quantities and
tracks the physical components and the ledger                     individual catalogue prices
needs proportional values
Variants               A "classic blue t-shirt" is really blue small, blue               A parent-child SKU hierarchy
medium and blue large: separate SKUs,
separate stock
Without explicit relationships for these three concepts, the system suffers inventory corruption, financial
reconciliation failures and lost customer trust.
W E E K 4 · TO PI C 4 · RE TU RNS, BU ND LE S A ND VA RI A NTS
T he return record, and why a return is not a negative order
A naive developer inserts a negative quantity into the original order row, or creates a new order with a negative total.
This is highly dangerous: it destroys the historical integrity of the data. An auditor needs to see the exact, unmodified
record of the original sale, followed by a separate, distinct return event. Treating a return as a simple negation also
discards critical metadata, such as whether the item is damaged or can be restocked.
The return record is its own entity. Its schema holds a unique return ID, the original order ID as a foreign key, an array
or sub-table of the specific items returned, the actual refund amount, the return reason and the return date. Using the
order ID as the bridge creates a one-to-many relationship: a single order can have multiple partial returns over time,
while the original purchase ledger remains completely immutable. This gives a flawless audit trail for financial
reconciliation and fraud detection.
Variants: a parent-child SKU hierarchy
ONEC ATA LO GUEENT RY , TH RE ESTOC K- KE E PI NGUNITS
Parent product · Classic t-shirt
name, description, marketing images
what the customer browses
Child variant · small                             Child variant · medium                            Child variant · large
colour: blue                                      colour: blue                                   colour: blue
own SKU · own stock count                         own SKU · own stock count                      own SKU · own stock count
Order a blue medium and the system decrements that child SKU, never the parent
Figure 4.1 The parent product table holds catalogue information; the child variant table holds the actual inventory units. A returned
variant increments the stock of that specific SKU.
When all three collide: a f ive-step transaction
RE TU RN INGTHE LA VENDERMOISTU RI SER FRO MTHEG LO W KI T
12345
Look up the                     Consult the                    Retrieve its                    Write a new                     Increment the
original order      →         bundle mapping        →       proportional value         →    immutable return        →           stock of that
through the return               table: the item is a            and calculate the                record to the                  specific child SKU
record's foreign               component of the                  $18 refund                        ledger                            by one
key                          glow kit
Perfect financial accuracy and real-time inventory precision
Figure 4.2 The moisturiser is itself a variant, with a specific lavender scent tracked under its own SKU.
◈ KEYI DE A
Treat returns as unique historical events rather than simple subtractions. Dedicated return tables preserve the
original transaction for audit integrity.
W E E K 4 · TO PI C 4 · RE TU RNS, BU ND LE S A ND VA RI A NTS
⚠ CO MMO NPITF ALL
Recording a return as a negative quantity on the original order row, or as a new order with a negative total. The
original sale is distorted, and the return reason and restock status are lost.
◎ E XAM POI NT ER
List the fields of a return record and state the proportional refund formula with the numbers substituted. Then walk
through the five-step transaction in order, ending with the stock increment on the specific child SKU.
◍ INP RAC TICE
The attendee who returns one item from a bundle should receive $18 for the moisturiser, not the $20 list price and
not a flat $27 third of the bundle. The mapping table is what makes that fair refund possible.
QUICKREC AP · TOPIC4
Three challenges: returns, bundles and variants. Naive product-order tables fail on all three.
Return record: return ID, original order ID, items, refund amount, reason, date; the original order stays immutable.
Mapping tables split bundle prices proportionally: $20 ÷ $90 × $81 = $18.
Parent-child hierarchies protect inventory counts: stock moves on the child SKU only.
Linking sales tables to return records protects the financial audit trail.
WEEK4 · TO PI C5 · DE SI G NI NG ANE VE NT SC HE MA
P AR TC · L ES SON3 · US ER B EHAVI OUR EVENT SC HEM AS
Designing an Event Schema
Topic 5 of 10 · Serves learning objective 3
IN ONE LINE
An event record that carries a name, properties, a precise timestamp and two identity keys is self-sufficient, so
analysts can answer new questions later without re-instrumenting the system.
Why this matters
Hundreds of hungry fans abandon their digital carts at once, and Kiran needs to know exactly what went wrong, when
and to whom. The data shows abandonment volume, but not the precise step, the millisecond trigger or the frustration
points. Raw sales figures will not help. Every tap, every loading delay and every form field interaction must be recorded
as a discrete, time-stamped event.
Without a formal structure, three software engineers record the same add-to-cart action in three formats: one omits
the timestamp, another uses a vague item description and a third formats the user identifier differently. When an
analyst tries to find the most popular items at dinner time, the query fails. A single poorly designed record cascades
into broken dashboards, wasted engineering hours and lost business insight.
Four components of every event
#         Component                       What it must do
  - **1.** Event name                      The explicit label for what action occurred, such as cart_added when a user adds a pizza
to the basket. Without it, downstream systems cannot filter or group actions.
  - **2.** Properties                      The nested contextual details, as key-value pairs: the item identifier, the restaurant
identifier, the unit price and the quantity. They show exactly what was added and what it
cost.
  - **3.** Timestamp                       The exact millisecond of the action, in the standard ISO 8601 format: year, month, day,
hour, minute, second and an explicit time zone designator, typically Z for Coordinated
Universal Time. Precision is non-negotiable.
  - **4.** User and session                The user ID is a persistent key that follows one person across days, weeks and devices.
identifiers                     The session ID is a transient key that groups the actions of a single continuous visit. One
user generates many sessions, and both keys are needed.
Record only the date and you lose hourly trends and the order of actions. Knowing an item was added on 14 January is
insufficient; knowing it was added at 19:32:08 shows peak dinner-time traffic and whether the user added it before or
after viewing a promotional banner. With the user ID alone you cannot calculate session duration or follow the
conversion funnel within a single visit.
WEEK4 · TO PI C5 · DE SI G NI NG ANE VE NT SC HE MA
AN AT OMYOFANEVENT RE CO RD
event_name : "cart_added"
properties : { item_id, restaurant_id, unit_price (e.g. 12.99), quantity }
timestamp       : ISO 8601 to the second, with a time zone designator such as Z
user_id         : persistent key for the person
session_id       : transient key for this visit
context          : { app version, device type, network quality }                       (optional)
A self-sufficient record that reconstructs exactly what happened, when and to whom
Figure 5.1 An event record is a structured set: the event name, a nested set of action-specific properties, a high-precision timestamp, a
user identifier, a session identifier and an optional set of automatic context fields.
Not too thin, not too f at
M inimal sche ma                                                            Blo at e d sche ma
Event name, timestamp and user identifier only, assuming                    Every conceivable property, from device orientation to battery level, in
transaction details can be joined later from the transactional database.    every event. Immense storage overhead, and it confuses analysts.
Highly fragile: if the production schema changes, historical queries
break.
Balance d sche ma · t he o pt imum                                          Why se lf -suf f icie nt
The event name, the business properties unique to that action, a            Transactional databases are normalised and use foreign keys. An
precise timestamp, the identity keys and a highly selective set of          event record is a historical fact that must never change, so it is written
automatic context fields.                                                   self-contained, without relying on joins.
If a user buys an item at $12.99, that price is written directly into the event properties, even though it is already stored
in a product table. If the price becomes $14 next month, or the product table is restructured, the historical event stays
accurate, and analysts avoid slow, brittle joins across volatile tables.
Worked example · the 8% drop on version 2.3
Six months after launching a food delivery app, a major update, version 2.3, is released, and the overall add-to-cart
conversion rate suddenly drops by 8%. Without automatic context, the engineering and product teams would spend
days investigating the code base. Because the schema automatically records the app version and device type on
every event, the analyst splits the conversion data immediately: conversion stays perfectly flat for web and older app
versions and plummets only on version 2.3 on mobile devices. The bug is isolated in minutes.
WEEK4 · TO PI C5 · DE SI G NI NG ANE VE NT SC HE MA
Af ive-step decision f ramework
DESIGNINGA FU TU RE - PRO OFEVENTSCHEMA
12345
Identify the              Map them to the                Add the identity               Add automatic            Enforce high-
business
→      minimum required
→        keys: user ID and
→          context: app
→     precision ISO
questions you                 properties                    session ID                 version and device       8601 timestamps
must answer                                                                                  type
Figure 5.2 The five steps in sequence.
◈ KEYI DE A
Standardised event schemas preserve historical facts without relying on fragile database joins. Dual identifiers link
each record to an individual user and to a specific session.
⚠ CO MMO NPITF ALL
Falling into one of two extremes: a minimal schema that depends on later joins, or a bloated schema that stores
every conceivable property. Recording only a date, or only a user ID, also throws away analytical power.
◎ E XAM POI NT ER
Name all four components and say what each is for. Then apply the five-step framework, starting from the business
questions, and justify why the record writes its price and context directly into the event.
◍ INP RAC TICE
After version 2.3, a drop of 8% in add-to-cart conversion was traced to mobile users on that one version in minutes,
because every event carried the app version and device type.
QUICKREC AP · TOPIC5
Raw system logs create analytical failures; a standard event schema fixes the structure.
Four components: event name, properties, timestamp and user plus session identifiers.
Events are self-sufficient: the $12.99 price is written into the event, not looked up later.
Automatic context (app version, device type, network quality) isolates technical anomalies swiftly.
Analysts can diagnose conversion drops without modifying the code base.
WEEK4 · TO PI C6 · SC HE MA VE RSI O NI NG
  - **6.** Schema Versioning
PA RT C · TO PI C6OF10 · SE RV ES LE A RNI NG O BJ EC TI VE3
IN ONE LINE
Treat a schema as a living, versioned contract: tag every event with its version, log every change and let a
registry reject events that break the contract.
Why this matters
A sudden update to support international currencies accidentally breaks Nexus Coin's revenue reporting, mixing
different currencies into a single confusing total. As business needs evolve, the structure of the data must change
without breaking the historical records.
A data scientist evaluating a product redesign compares checkout completion rates before and after a multi-currency
launch. The conversion rate looks stable, but the absolute transaction values are distorted: some are in Indian rupees
and others in US dollars, pooled in the same column, with nothing to say when the currency shift occurred. The
analysis averages incompatible units together. This is the silent failure of schema evolution without explicit structural
tracking.
T he schema version tag
The fix is a mandatory metadata field, schema version, in every single event record. An event record is the set of its
fields f 1, f 2 through f n, together with the schema version as an integer. Because the tag travels inside the payload,
downstream tools no longer have to guess the structural state of the event: they can query it to learn which fields are
present and how to interpret them.
Version                    What changed                                           How the analysis treats it
Version 1                  Cart value (an implicit local currency, here           Apply a default conversion rate of ₹75 per dollar
Indian rupees) and item count
Version 2                  Adds an explicit currency field to support             Read the currency field and convert dynamically
international users
Version 3                  Adds a Boolean field, is guest checkout                Guest and registered checkouts can be told apart from
this point
Instead of blindly aggregating the cart value column, the analyst uses the version flag to split the data into two cohorts
and parses each correctly. That preserves the integrity of the historical data and gives a valid comparison of checkout
completion rates.
Unversioned and versioned pipelines
U NV E RS IO NE D P IP E LINE                                               V E RS IO NE D P IP E LINE
Old events are forced to match the latest schema, on the                    Multiple structural contracts coexist safely. The ingestion
assumption that every event has the new currency field.                     layer reads the version tag, routes the event to the right
Older events either fail to load because fields are missing,                parser and keeps downstream analytics structurally sound.
or load with null values: silent data corruption.
WEEK4 · TO PI C6 · SC HE MA VE RSI O NI NG
T he changelog and the schema registry
A version tag is useless unless backed by clear, human-readable documentation. The schema changelog is an
engineering contract that maps each version to product timelines and business decisions. For every version it records
the version number, the release date and a list of structural modifications, including the fields added, removed or
changed, with the business justification. A changelog entry is a structured record: a version, a date and a set of
changes, each with a field, an action and a reason. This preserves organisational knowledge, so an analyst years from
now can reconstruct exactly which fields existed at any point in time.
Manual discipline is only a starting point, because human error is inevitable. To scale, move to automated
enforcement with a schema registry: a centralised microservice that stores the exact structural definition of every
event version, typically in formats such as Protocol Buffers or Apache Avro. When an application emits an event, the
ingestion pipeline intercepts it and validates the payload against the registered schema for that version. A match is
accepted and written to the data lake; a mismatch, such as a missing required field or a wrong data type, is rejected
immediately at the ingestion boundary. Data quality control moves from a reactive process during analysis to a
proactive, automated one.
◈ KEYI DE A
Three pillars of schema versioning: embed a schema version tag in every event, maintain a detailed changelog
mapped to product milestones and use automated enforcement through a schema registry.
⚠ CO MMO NPITF ALL
Believing that adding an optional or nullable field does not need a version increment. A missing field and a field
holding a default value are different analytical states: an old event never captured the data, while a new event may
have captured a false or default value. Without a version tag, an analyst cannot tell which a null is.
◎ E XAM POI NT ER
For a change such as adding currency, state the version number, the new field and the reason, then explain how the
analysis splits the data into cohorts by version before any aggregation.
◍ INP RAC TICE
The multi-currency launch pooled rupees and dollars in one column. With a version flag, version 1 records are
converted at ₹75 per dollar and version 2 records at the rate their own currency field names.
QUICKREC AP · TOPIC6
Product evolution changes data structures; without version tags, queries aggregate incompatible records.
Each event carries an integer version, which guides ingestion to the correct parsing logic.
The changelog records version, date and each change with its field, action and reason.
A schema registry validates incoming events and rejects invalid ones before they enter the warehouse.
Optional fields still need a version increment.
WEEK4 · TO PI C7 · D ATA QUA LI TY A ND ACCE SS CO NTRO L
P AR TD · L ES SON4 · COMM ER CED AT AGO VER NANC EB AS ICS
Data Quality and Access Control
Topic 7 of 10 · Serves learning objective 4
IN ONE LINE
Trust in analytics breaks in two independent ways, incorrect content and uncontrolled visibility, so data quality
checks and access control are both part of governance.
Why this matters
A system glitch that records negative transaction values can quietly destroy financial reports if it is not caught. At the
same time, giving every employee unrestricted access to sensitive financial data creates massive security risks.
Balancing accuracy with security is a core operational requirement.
Two business teams run analytics on the exact same e-commerce transaction pipeline, yet at the end of the month
they report different total revenue. Both are right to be sceptical, but they face two different failures.
Team                     Failure                                 What happened
Team A                   Data quality                            A calculation bug mismatched line items and order totals
Team B                   Access control                          Unauthorised users accessed sensitive pricing tables, forcing the team to
filter records manually to protect privacy
Data quality ensures that the data represents physical reality accurately; access control ensures that only authorised
roles can view or modify it. A common misconception is that quality is only an engineering issue and access control
only a security issue. In truth both are business governance necessities: without quality, decisions rest on falsehoods;
without access control, you invite regulatory penalties and competitive leaks.
T hree pillars of data quality
Quality pass = completeness AND consistency AND range
every transaction record must satisfy all three independent checks; if any check fails, the record is flagged
TH RE ECHEC KS ONANON LI NE PH A RM ACY ' S10 ,0 00DAI LY O RD E RS
CH E CK 1 CH E CK 2 CH E CK 3
Co m pleteness                                         Co nsistency                                                Range
Mandatory fields must not be null. At 2             The order total must equal the sum of its                 Values must sit within business-
a.m. the check flags                          line items. A discount rounding bug                   sensible bounds. A quantity of −5 or a
300 o rders                                that causes a mismatch of even one                   price of $5,000 is mathematically valid
with a null prescription ID, and an alert               cent is flagged, preventing silent                        but business-impossible.
fires immediately.                                    revenue leakage.
Automated checks run on every write and flag anomalies within minutes, where a manual audit might catch them weeks
later
Figure 7.1 The three checks run continuously, before bad records corrupt downstream analytics.
WEEK4 · TO PI C7 · D ATA QUA LI TY A ND ACCE SS CO NTRO L
Role-based access control
Once the data is correct, the next question is who may see it. Role-based access control (RBAC) assigns
permissions to roles rather than to individuals. The data visible to a user is the set of rows and columns for which the
user's role is a member of the authorised roles.
THES AM ET ABLE AD IF FE RE NT V IE W
A regional sales manager and a global finance user query            Row-level security silently applies a filter and returns only
the same orders table. There is no duplicate copy to                the manager's own region. Sensitive global pricing and
maintain.                                                           other regions' data remain completely hidden.
◈ KEYI DE A
Trust breaks down through two independent pathways: incorrect content and uncontrolled visibility. A failure in
either pillar breaks organisational trust.
⚠ CO MMO NPITF ALL
Treating data quality as solely an engineering issue and access control as solely a security issue. Both are business
governance necessities.
◎ E XAM POI NT ER
Name the three checks and give one example of each: a null mandatory field, a total that differs from its line items
and an impossible quantity or price. Then state how RBAC filters rows without duplicating a table.
◍ INP RAC TICE
Of the pharmacy's 10,000 daily orders, 300 had a null prescription ID. The mandatory-field check caught every one at
2 a.m. and triggered an alert, instead of leaving them to surface in a reconciliation weeks later.
QUICKREC AP · TOPIC7
Reliable analytics depend on content accuracy and permission management.
Quality pass = completeness AND consistency AND range; any failure flags the record.
Automated gates evaluate null values, arithmetic logic and realistic limits.
RBAC filters query results automatically, giving each role its own view of one table.
RBAC protects sensitive records without duplicating tables.
WEEK4 · TO PI C8 · DOCUME NTATI O N, ME TA D ATA A ND CO NSE NT
  - **8.** Documentation, Metadata and Consent
PA RT D · TO PI C8OF10 · SE RV ES LE A RNI NG O BJ EC TI VE4
IN ONE LINE
A data dictionary, metadata and an auditable consent log turn raw data into a secure, reliable and compliant
asset, and documentation costs a small fraction of what its absence costs.
Why this matters
At Nexus Con's digital marketplace, new team members face undocumented database columns that demand
decoding with no reference guide. At the same time, modern privacy regulations demand that customers get clear,
real-time control over their personal data, yet staff lack the tools to give that transparency. Every column name, every
code value and every table relationship must be documented and searchable.
Worked example · the true cost of a missing def inition
A newly hired analyst inspects the order table on day one and finds two active columns, Order Status and Order Status
Version 2, with no description of why both exist or which is current. Without a data dictionary the analyst cannot look
up the answer, and must investigate.
Day                    What the analyst does
Day 1                  Writes exploratory queries to compare the unique values in each column
Day 2                  Searches public Slack channels for old conversations about database updates
Day 3                  Digs through git commit logs to find when the schema changed
Days 4 and 5           Reverse-engineers the data distribution, finally finding that version 2 holds a status value, "partially
shipped", that version 1 never supported
Five days of work are gone, solving a riddle that should have taken five seconds. At an hourly rate of $80, 25 hours of
investigation cost $2,000. One short paragraph in a data dictionary takes an engineer 15 minutes, which costs $20.
DOCUMENTINGONE FI E LD AGAINST RE DISCOVE RI NGIT
M issing do cume nt at io n
$2,000
25 hours × $80
One dict io nary e nt ry
$20
15 minutes of an engineer's time
The dictionary entry costs 99% less than the investigation it prevents
Figure 8.1 If a field's meaning cannot be verified, the data might as well not exist: undocumented data invites false assumptions, so
documentation is core infrastructure.
WEEK4 · TO PI C8 · DOCUME NTATI O N, ME TA D ATA A ND CO NSE NT
T hree structural pillars
Pillar                    What it is, and what it must hold
Data dictionary           An instruction manual for the data sets. For every table and column it defines the data type, the
business meaning, the allowed values and the relations.
Metadata                  Data about data. Where the dictionary says what a field means, metadata says who owns it, where it
came from and when it was last updated. It operates at data set, table and column level, so it shows
who is responsible, and which upstream systems are affected, when a pipeline breaks.
Consent                   The customer trust and legal compliance layer. Under regulations such as the General Data Protection
Regulation and the California Consumer Privacy Act, genuine consent gives customers clear, granular
choices.
Consent in practice
Consent is not just a checkbox. Move away from deceptive all-or-nothing "accept all" buttons and offer explicit
controls for distinct categories of tracking, such as basic analytics, marketing and personalisation. To satisfy
regulatory audits, a customer's selections cannot merely exist in a browser session. They must be written to an
immutable, structured consent log, which is itself a critical governed data set. If a regulator asks for proof of
compliance, the organisation must produce an auditable record of exactly what each customer agreed to, when they
agreed to it and the specific interface version they used.
◈ KEYI DE A
Undocumented data is worse than missing data. Documentation is not a luxury or an afterthought; it is the vital
infrastructure that converts raw data into a secure, reliable and compliant corporate asset.
⚠ CO MMO NPITF ALL
Offering customers an all-or-nothing consent button, or letting their choices exist only in a browser session. Without
an immutable consent log there is nothing to show a regulator.
◎ E XAM POI NT ER
Name the three pillars and say what each holds: type, meaning, allowed values and relations for the dictionary;
owner, source and last update for metadata; and who agreed to what, when and on which interface version for the
consent log.
◍ INP RAC TICE
The analyst who found two order status columns spent 25 hours learning that version 2 added "partially shipped". A
15-minute dictionary entry would have answered it in seconds.
QUICKREC AP · TOPIC8
Missing documentation cost $2,000 of an analyst's time; writing it takes about $20.
Data dictionary: data type, business meaning, allowed values and relations for every table and column.
Metadata: owner, source and last update, at data set, table and column level.
Consent needs granular choices, not all-or-nothing buttons.
An immutable consent log records what was agreed, when and on which interface version.
WEEK4 · TO PI C9 · E -C OMME RC E PLATF O RM S
P AR TE · L ES SON5 · E- COMM ER CEPL AT FO RMS AND T EC HNO LOGYL AND SC AP E
Types of E-Commerce Platforms
Topic 9 of 10 · Serves learning objective 5
IN ONE LINE
Platform architecture is an analytical constraint, not an operational detail: it decides which customer data you
can collect, how quickly and at what cost.
Why this matters
When a rigid all-in-one web platform prevents you from tracking how fans interact with your site, business decisions
are left in the dark. The choice of foundation for a digital storefront dictates how much control you have over your
data. The options become binary: pay $500 a month for a restricted add-on app, or accept that measurement stops
here. This is not a technical problem; it is an architectural one.
Take a simple goal: track which product filter customers click most often. On one e-commerce platform this is a quick
five-minute code change. On another you are blocked unless you buy a $500-a-month application. Same business
goal, completely different analytical path. Platform choice is the silent scaffold that determines what customer data
you can access, how quickly you can collect it and at what financial cost.
A continuum with two trade-of f s
E-commerce systems sit on a continuum defined by two relationships. First, speed to launch is inversely proportional
to customisation freedom. Second, engineering effort is directly proportional to customisation freedom. There is no
single best platform: every organisation must choose where to sit on this spectrum, based on its current scale, its
engineering resources and its measurement needs.
speed to launch ∝ 1 ÷ customisation freedom · engineering effort ∝ customisation freedom
The technical anatomy explains why. An online store has two components. The storefront is everything the customer
sees, clicks and interacts with. The back-end warehouse manages products, inventory, orders and payments. In
some architectures the two are tightly fused into a single unit; in others they are completely decoupled and
communicate through a translator called an application programming interface (API). The tighter the coupling, the
simpler the setup, but the harder it is to extract custom behavioural data. That structural difference sets your data
collection boundaries.
TH RE EA RC HITECTU RE SA LO NGONES PE CT RU M
Monolit hic Sa a S                                Hea d less                                  Fully cust om
Storefront and back end bundled.              Custom storefront on a managed                 Own every line of code. Absolute
Fastest to launch; the code is               back end. Flexible measurement,                 flexibility, massive operational
locked.                                 managed security.                                      burden.
Speed to launch falls and customisation freedom rises from left to right
Figure 9.1 Where a platform sits decides what events are tracked out of the box, which need custom engineering and which structural
barriers you face.
WEEK4 · TO PI C9 · E -C OMME RC E PLATF O RM S
Worked example · tracking an ingredient f ilter on three platf orms
A growing direct-to-consumer skin care brand wants to track which ingredient filter, sensitive skin or oily skin,
customers select.
Architecture                    What the brand can do
Monolithic SaaS, such           This event is not standard, and because the platform provider manages the storefront code,
as standard Shopify             custom tracking scripts cannot easily be injected. The brand must pay $500 a month for a third-
party analytics app or accept that it cannot track the behaviour. The cost of staying on a rigid
platform scales rapidly as measurement needs grow.
Headless, such as a             Tracking the filter is now trivial, because the developer owns the front-end code: three lines of
custom storefront on            tracking code, deployed in hours. The brand keeps the security of a managed back end and gains
Shopify Plus                    the measurement flexibility of a custom system. This is why headless has become the dominant
graduation path for scaling brands.
Fully custom                    The engineering team owns every line of code, from the user interface to the database.
Measurement is absolutely flexible, but every analytics feature must be built from scratch and
maintained indefinitely by in-house developers. The marginal cost of tracking is zero, but the
baseline infrastructure cost is exceptionally high.
An enterprise bank launching a digital wallet may choose a custom build for security and regulatory compliance; the
analytics team can then track anything it wants, as a secondary benefit.
T hree channels, one customer
A retailer operates a web store, a custom mobile app and physical in-store checkout kiosks, and wants to unify the
three channels under a single customer identification model. On a monolithic SaaS platform this is highly complex,
because the platform manages only the web storefront: web data must be extracted, combined with the mobile and
kiosk databases and put through intensive post-hoc data engineering in an external warehouse. On a headless or
custom system, all three channels are built as custom front ends that feed a unified event collector from day one.
Architectural alignment determines measurement alignment.
Choosing the path as the business grows
Stage of growth                                        What the video says
From 0 to $10 million in annual recurring              A standard SaaS platform is highly efficient
revenue
Scaling towards $50 million                            The cost of SaaS workarounds, app subscriptions and data silos begins to
exceed the cost of migrating to a headless configuration
Evaluate your current revenue, your in-house engineering capacity and the complexity of your core metrics, and choose
the architecture that minimises your total cost of measurement. The next topic turns to a different kind of platform:
India's open network, ONDC.
◈ KEYI DE A
Platform choice is an analytical constraint rather than an operational detail. When you choose a platform, you are
choosing your measurement agility.
WEEK4 · TO PI C9 · E -C OMME RC E PLATF O RM S
⚠ CO MMO NPITF ALL
Assuming that all platforms provide identical data. The architecture determines which events are tracked out of the
box, which require custom engineering and what structural barriers you will face.
◎ E XAM POI NT ER
State the two proportionality relationships, then place the platform on the spectrum. Justify the choice by current
revenue, in-house engineering capacity and the complexity of the core metrics, aiming to minimise the total cost of
measurement.
◍ INP RAC TICE
The skin care brand's ingredient-filter question cost $500 a month on a monolithic platform and three lines of code,
deployed in hours, once the storefront was headless.
QUICKREC AP · TOPIC9
Speed to launch trades off against customisation freedom, and engineering effort rises with that freedom.
Monolithic systems restrict code access by bundling the storefront and back end.
Decoupling the storefront lets you track custom events directly.
Software workarounds become expensive as the business scales.
Migrating architecture at key growth thresholds minimises total measurement cost.
WEEK4 · TO PI C10 · I ND IA ' S PLATF O RM LA ND SC A PE A ND O ND C
  - **10.** India's Platform Landscape and ONDC
PA RT E · TO PI C10OF10 · SE RV ES LE A RNI NG O BJ EC TI VE5
IN ONE LINE
On an open network such as ONDC, one purchase leaves three separate records in three companies' systems,
so the analyst has to assemble the transaction instead of reading it from a single dashboard.
Why this matters
At a major event, local vendors might process orders through open shared networks such as ONDC while the venue
tracks entry on its own private system. Vendor order systems, payment processors and ticket databases operate
independently across several provider networks, and matching a single order across them means manually cross-
referencing transaction codes that were never designed to work together. Reconciling these fragmented streams into
a single source of truth is a massive operational challenge.
Now imagine a customer in Delhi who opens a favourite shopping app and discovers a unique product sold by a small
merchant in Bengaluru, who lists only on a completely different local delivery application. They have never heard of
each other's platforms, yet the transaction completes within seconds. This is the power of an open network, where a
shared protocol bridges independent, fragmented systems.
A closed monolith and an open network
P RO P RIE TA RY P LA TFO RM OP EN NET WO RK
Platforms such as Amazon, Flipkart and Shopify operate as                  Break the monolith apart to allow open competition and
closed, proprietary monoliths: the buyer interface, the                    the data fractures too. Different companies operate the
seller dashboard and the logistics network are tightly                     buyer app, the seller app and the logistics system, so
coupled under one corporate roof. Data collection is simple                transaction data is scattered across independent
for the owner, because the platform database maps the                      databases.
search, click-through, purchase and delivery status to a
single customer profile. But merchant data and customer
access are trapped inside closed walls.
What ONDC is, and what it is not
The Open Network for Digital Commerce, ONDC, is not a shopping application, and it is not a central government
database. It is an open technical protocol: a shared set of rules and communication standards. Just as the HTTP
protocol allows any web browser to communicate with any web server, ONDC allows any compliant buyer app to
speak to any compliant seller app, giving interoperability without centralising the data.
Participant                        Role, and the data it holds
Buyer application                  The customer interface: it captures search terms, click-through rates and consumer payment
details
Seller application                 Manages the merchant's inventory, product catalogues and order confirmations
Logistics provider                 Handles physical fulfilment and delivery tracking
Each is operated by a different company, and each sees only its own step. A single purchase therefore creates three
separate, isolated records for an e-commerce analyst.
WEEK4 · TO PI C10 · I ND IA ' S PLATF O RM LA ND SC A PE A ND O ND C
ONE PU RC HASEONANO PE NNETWO RK, TH RE E RE CO RD S
Buyer application                                       Seller application                             Logistics provider
search terms                                        merchant inventory                              physical fulfilment
click-through rates                                    product catalogues                               delivery tracking
consumer payment details                                  order confirmations
one isolated record                                     one isolated record                            one isolated record
Transaction visibility = buyer app data + seller app data + logistics data
constructed by the analyst, not given by a single dashboard
Each party sees only its own step of the same purchase
On a proprietary platform you log in to one dashboard; on ONDC complete visibility must be constructed
Figure 10.1 If any component is missing, delayed or restricted, the analytical model is incomplete.
Worked examples · two sellers join ONDC
Seller                                What the analyst can and cannot see
A Bengaluru kirana                    Yesterday the store received eight orders after its products appeared in 250 search impressions
store, on a seller app                across various buyer apps. The owner wants the conversion rate, which on Amazon is a single
built by a local logistics            dashboard metric. On ONDC the seller app shows only the eight orders and 250 impressions. The
start-up                              click-through data and buyer details are held by the buyer app, which refuses to share granular user
behaviour for privacy reasons.
A larger B2C fashion                  It receives 50 orders in its first week on ONDC. When the analytics team tries to reconcile them
brand that already sells              with the main Shopify database, it hits a schema mismatch: the ONDC seller app does not capture
on Shopify                            customer emails, uses a different order identification scheme and lists stock keeping units under
completely different codes.
T he UPI parallel, and a new mindset
ONDC is modelled directly on the success of the Unified Payments Interface, UPI. Just as UPI unified payments
across separate banks and fintech apps using a single protocol in 2016, ONDC is unifying digital commerce. For
analysts this means a new mindset: accept that there is no single source of truth when evaluating ONDC, and weigh
the massive benefit of open customer discovery against the increased cost of complex multi-source data
orchestration.
◈ KEYI DE A
Open networks connect independent applications through a shared technical protocol. The price is that transactions
fragment across separate buyer, seller and delivery databases, and analysts must actively aggregate these sources
to track performance.
⚠ CO MMO NPITF ALL
Expecting one dashboard to show search-to-delivery metrics, as a proprietary platform does. On ONDC the full
picture has to be assembled, and a missing, delayed or restricted source leaves the model incomplete.
WEEK4 · TO PI C10 · I ND IA ' S PLATF O RM LA ND SC A PE A ND O ND C
◎ E XAM POI NT ER
Name the three participants and the data each holds, write the visibility formula, then state the trade-off: open
customer discovery against the cost of multi-source data orchestration. Add that there is no single source of truth on
ONDC.
◍ INP RAC TICE
The kirana store knows it received eight orders from 250 impressions, but not which clicks led to them. The fashion
brand cannot match its 50 ONDC orders to its Shopify records without mapping order identifiers and SKU codes
between the two systems.
QUICKREC AP · TOPIC10
Traditional platforms centralise operations within closed sites.
Open networks connect independent applications through a shared technical protocol.
Transactions fragment across separate buyer, seller and delivery databases.
Decentralised commerce expands merchant reach across external applications.
Teams must build custom pipelines to reconcile mismatched records.
WEEK4 · CO NSO LI D ATI ON
Module summary, by learning objective
Organised the way the exam will test you, rather than in topic sequence.
LO               What you should now be able to do                                                                          Where it was covered
  - **1.** Identify fact and dimension tables; describe basic star-schema design                                      Topics 1–2 · Figs 1.1–2.2
  - **2.** Describe how product, order and inventory data relate to each other                                        Topics 3–4 · Figs 3.1–4.2
  - **3.** Design and version a user-behaviour event schema                                                           Topics 5–6 · Figs 5.1–5.2
  - **4.** Explain data-governance and data-quality practices for commerce analytics                                  Topics 7–8 · Figs 7.1, 8.1
  - **5.** Differentiate platform architectures and how platform choice affects analytics                             Topics 9–10 · Figs 9.1, 10.1
The module in six sentences
Facts are measurable events and dimensions are their context, kept in separate tables so that one narrow orders
table, joined to different dimension tables in a star schema, can answer completely different business questions
without ever being rebuilt. Customers, products, orders and inventory connect through keys, and a mismatched
product ID can quietly corrupt the stock count. Returns, bundles and variants need their own structures, so that a
partial refund is fair and the inventory stays right. Event schemas record every action as a self-sufficient, time-
stamped record, and a version tag, a changelog and a schema registry stop old and new tracking data from being
silently mixed. Data governance adds completeness, consistency and range checks, role-based access control, a
data dictionary, metadata and an auditable consent log. Underneath it all sits the platform: monolithic versus headless,
and India's own ONDC, an open network built more like UPI than like a single company's app, whose transactions
fragment across buyer, seller and logistics records. The platform decides what can be measured, and the payoff of
the whole module is the ability to trace a wrong number back to its source.
Week4 · E -C ommerceDataModelsandIntelligenceSystems
↓                             ↓                              ↓                               ↓                              ↓
A · Fa ct sandB · Ent it ie sC · E ve ntD · Go ve rnan ce E · P la tfor ms
d ime ns io ns Topics 3 and 4s ch e ma s Topics 7 and 8 Topics 9 and 10
Topics 1 and 2 Topics 5 and 6
↓                             ↓                              ↓                               ↓                              ↓
Narrow fact, wide            Five entities, keys,            Four components,                Quality, access,               Monolithic, headless,
dimension, star              returns, bundles,               version tag, registry           dictionary, consent            custom, ONDC
schema                       variants
→ old and new never             → trustworthy data             → what can be
→ one source of truth        → no silent corruption          mixed                                                          measured
One idea underneath all ten topics
Structure data once, link it with stable keys, record it self-sufficiently and govern it, so that when a number looks wrong you know which
part of the system to check first
Figure M1 How the five lessons connect. This module is the plumbing underneath every dashboard.
WEEK4 · CO NSO LI D ATI ON
Glossary and self-check
Term                                   Definition                                                                         Topic
Aggregate fact table                   A pre-summarised fact table, such as totals by day, city and category, that cuts   1
the rows a dashboard scans
Bundle mapping table                   A bridge table listing each bundle's components, quantities and individual         4
prices
Buyer application                      The customer interface on ONDC: search terms, click-through rates and
consumer payment details
Consent log                            An immutable, structured record of what each customer agreed to, when and          8
on which interface version
Data dictionary                        The instruction manual for a data set: data type, business meaning, allowed        8
values and relations
Dimension table                        The descriptive context used to filter, slice and group facts; wide and short      1, 2
Event record                           An event name, properties, timestamp, user ID and session ID, with optional        5
context fields
Fact table                             The quantitative measurements of business events, with foreign keys; narrow        1, 2
and tall
Foreign key                            A column in one table that points to the primary key of another                    2, 3
Term                                   Definition                                                                         Topic
Headless architecture                  A custom storefront on a managed back end, connected by an API                     9
Metadata                               Data about data: who owns a field, where it came from and when it was last         8
updated
Monolithic platform                    A platform in which the storefront and back end are bundled as one unit            9
Natural key                            A real-world business identifier, such as a SKU code; fragile if the business      3
renames it
ONDC                                   The Open Network for Digital Commerce: an open technical protocol, not a
shopping app or a central database
Parent-child SKU                       A hierarchy in which a parent product holds catalogue detail and child variants    4
hold the stock
Primary key                            The column that uniquely identifies a row in a table                               2, 3
Quality pass                           A record passes only if it is complete, consistent and within range                7
Return record                          A separate, immutable record of a return, anchored to the original order by a      4
foreign key
WEEK4 · CO NSO LI D ATI ON
Term                                   Definition                                                                          Topic
Role-based access control              Permissions granted to roles rather than individuals, filtering rows and            7
columns automatically
Schema changelog                       A record of each version's number, date and changes, with field, action and         6
reason
Schema registry                        A central service that stores each version's definition and rejects non-matching    6
events
Schema version                         An integer tag in every event that identifies its structure                         6
Silent data corruption                 A broken link or mismatch that raises no error but produces wrong numbers           3
Snowflake schema                       A schema in which dimensions are split into further linked tables, adding joins     2
Star schema                            A central fact table joined directly to surrounding dimension tables                1, 2
Surrogate key                          An arbitrary system-generated identifier with no business meaning, stable           2, 3
when labels change
Transaction visibility                 On ONDC, buyer app data plus seller app data plus logistics data, constructed
by the analyst

### Self-check
Ungraded practice. Answer from memory first, then check.
Q1 A fashion retailer has 40 million orders and 600,000 customers. Why does the Paris revenue query take two seconds
on a star schema when it took three minutes on the operational database, and what happens if ten descriptive columns are
added to the fact table instead of the customer dimension?
It scans a narrow fact table and joins to small dimensions. The engine starts at the Orders fact table, joins to the customer and
product dimensions, filters the small customer table for Paris and the last year's sign-ups, groups by product category and sums
the amounts. Ten columns added to the 600,000-row dimension take it from 300MB to 600MB, a negligible cost; added to the 40-
million-row fact table, they take it from 40GB to 90GB and slow every query.
Q2 Alice Chen, customer ID 101, orders two sofas (product 42) and one table (product 88). Sofa stock is 50 and table stock
is 20. What is written to each table, and what happens if product 42 is later missing from the catalogue?
Four tables are written; a missing product gives a silent null. A customer row exists; an order row (ID 1001) references Alice's ID;
two order-item lines reference products 42 and 88; inventory falls from 50 to 48 sofas and from 20 to 19 tables. If product 42 is
missing, a left join does not crash: it returns a null product name, the query completes and the dashboard has a silent hole.
Q3 A glow kit contains a $30 cleanser, a $40 serum and a $20 moisturiser, and is sold as a bundle for $81. The customer
returns the moisturiser. What is the refund, what discount did the bundle carry, and why is neither $20 nor $27 correct?
$18, from a 10% discount. Component refund = $20 ÷ $90 × $81 = $18. The components cost $90 individually and the bundle $81,
so the discount is $9 ÷ $90 = 10%. Refunding $20 over-refunds a discounted purchase, and a flat third of the bundle, $27, pays back
more than the moisturiser was worth within the bundle.
Q4 A multi-currency launch has put rupees and dollars in the same cart value column. How does a schema version tag
allow a valid comparison of checkout completion rates, and what stops an invalid event entering the warehouse?
Split into cohorts by version; validate at ingestion. Version 1 records hold an implicit rupee value, converted at ₹75 per dollar;
version 2 records carry an explicit currency field and are converted dynamically. A schema registry validates each event against
the registered schema for its version and rejects any mismatch at the ingestion boundary.
WEEK4 · CO NSO LI D ATI ON
Q5 An online pharmacy processes 10,000 orders a day, and an automated check at 2 a.m. flags 300 orders with a null
prescription ID. Which check is this, what share of the day's orders is flagged, and which check catches an order quantity of
−5?
Completeness; 3%; the range check. Prescription ID is mandatory, so a null fails the completeness check: 300 ÷ 10,000 = 3%. A
quantity of −5 is mathematically valid but business-impossible, so the range check flags it. The consistency check covers a total
that differs from the sum of its line items.
Q6 A new analyst spends 25 hours, at $80 an hour, working out what two order status columns mean. An engineer could
have documented it in 15 minutes. Compute both costs and the saving, and name the three governance pillars.
$2,000 against $20: 99% less. 25 × $80 = $2,000; 15 minutes at $80 an hour is $20, which is 1% of the cost. The three pillars are the
data dictionary (type, meaning, allowed values, relations), metadata (owner, source, last update) and consent (granular choices,
recorded in an immutable consent log).
Q7 A skin care brand on a monolithic SaaS platform wants to track which ingredient filter customers select. What are its
options, how does a headless build change them, and what signals that it is time to migrate?
$500 a month or no tracking; three lines of code on headless. On a monolithic platform it must pay $500 a month for a third-party
analytics app or accept that it cannot track the behaviour. With a headless storefront the developer owns the front-end code, so
tracking takes three lines of code deployed in hours. Migration pays off when the cost of SaaS workarounds, app subscriptions
and data silos begins to exceed the cost of moving to headless, as the brand scales towards $50 million.
Q8 A Bengaluru kirana store sells on ONDC through a seller app. Yesterday it received eight orders from 250 search
impressions. What can the seller app show, and what is missing for a conversion rate? Explain why.
Only the eight orders and 250 impressions; the click data sits with the buyer app. On ONDC each participant sees only its own
step. The click-through data and buyer details are held by the buyer app, which refuses to share granular user behaviour for privacy
reasons. Transaction visibility must be constructed as buyer app data plus seller app data plus logistics data, and if any part is
missing, delayed or restricted the model is incomplete.
