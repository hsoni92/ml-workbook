# Week 4: Data Modeling and Governance

## Where this fits

Weeks 1 to 3 asked what to measure: the analytics value chain, exploratory analysis and storytelling, and dashboards with KPIs and funnels. Every one of those outputs assumed that the numbers underneath were correct and easy to query. This week looks underneath the dashboard and asks: how must commerce data be structured, recorded and governed so that a number can be trusted, and so that when it looks wrong you know where to look first? The answer runs from the shape of the tables (facts and dimensions), through the entities an order touches and the events a user generates, to the rules that keep data correct, documented and lawful, and finally to the platform that decides what you can collect at all. Week 5 then uses these foundations to analyse a single product page.

## What you will learn

- Separate facts from dimensions and design a star schema for orders.
- Describe how customer, product, order, order items and inventory link, and how returns, bundles and variants extend that model.
- Design an event record and version it as the business changes.
- Apply quality checks, role-based access, a data dictionary, metadata and consent logging.
- Explain how monolithic, headless and custom platforms, and India's ONDC network, limit or widen what you can measure.

## Running example

One online store carries us through the chapter. It has 40 million order records and 600,000 customers, sells sofas, tables and a beauty "glow kit", and runs an app that records user events. Each part returns to it with a new question.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Fact table | Table of measurements about business events, plus keys that point to context | One row per order with amount and quantity |
| Dimension table | Table of descriptive context used to filter and group facts | Customer city, product category, date |
| Primary key / foreign key | A primary key uniquely identifies a row; a foreign key in another table points to it | order row holds customer ID 101 |
| Surrogate key | Meaningless system-generated ID that never changes | Product ID 42 |
| Natural key | Real-world identifier that can change | SKU code "Sofa 001" |
| Silent data corruption | A broken link or mismatch that raises no error but yields wrong numbers | Join returns a null product name |
| Event schema | A standard structure for recording what a user did, when and who did it | `cart_added` record |
| Schema version | Integer tag in every event naming its structure | `schema_version = 2` |
| Schema registry | Service that stores each version's definition and rejects events that do not match | Rejects an event missing `currency` |
| RBAC | Role-based access control: permissions are given to roles, not to individuals | Regional manager sees only own region |
| Data dictionary | Manual describing each table and column | "order_status_v2 adds partially shipped" |
| Headless | Custom storefront on a managed back end, joined by an application programming interface (API) | Custom storefront on Shopify Plus |
| ONDC | Open Network for Digital Commerce, an open protocol that lets compliant buyer and seller apps interoperate | Delhi buyer app, Bengaluru seller app |

## Part 1: Shaping the tables (facts, dimensions, star schema)

### Why the shape matters

Take the store's question: how much revenue came from customers in Paris who signed up in the last year, broken down by product category? On the operational database this means joining five normalised tables (orders, customers, products, categories, locations) over millions of rows, and it takes about three minutes. Operational databases are built for fast single-row updates, not heavy analytical aggregation.

The fix is to split data into two kinds of table.

- A **fact** is a measurable event: an order happened and an amount changed hands. Fact tables are narrow and extremely tall: few columns (identifiers and numbers), millions or billions of rows.
- A **dimension** is context for that event: who bought, which item, when. Dimension tables are wide and short: many descriptive columns, far fewer rows (600,000 customers against 40 million orders).

A fact row points to a dimension row through a foreign key, and one customer can place many orders, so the relationship is one to many.

### The same query on the split model

| Step | What the engine does |
| --- | --- |
| 1 | Start at the central orders fact table, which holds the amounts |
| 2 | Join to the customer and product dimensions through their identifiers |
| 3 | Filter the small customer dimension for city = Paris and a sign-up date in the last year |
| 4 | Group the remaining rows by product category from the product dimension |
| 5 | Sum the transaction amounts from the fact table |

The engine scans only a narrow fact table and joins to small dimensions, so the answer arrives in about two seconds instead of three minutes.

### Keep facts narrow, dimensions wide

Adding ten descriptive columns to the 600,000-row customer dimension grows it from 300 MB to 600 MB, which costs a few milliseconds per scan. Adding the same ten columns to the 40-million-row fact table grows it from 40 GB to 90 GB, and every query slows down. So descriptive columns belong in dimensions, never in the fact table.

Separation also allows an **aggregate fact table**: a daily summary of totals by day, city and category. An executive dashboard that scanned 40 million rows (about eight seconds) now scans 500,000 rows and returns in about 200 milliseconds.

### The star schema

Keeping each fact once, with context stored once, leads to the **star schema**: one lean fact table at the centre, each dimension joined directly to it by a foreign key that points at the dimension's primary key.

```mermaid
flowchart TD
  F["fact_orders (metrics + foreign keys)"]
  D1[dim_product]
  D2[dim_customer]
  D3[dim_date]
  D4[dim_store]
  F --> D1
  F --> D2
  F --> D3
  F --> D4
```

Two teams can now use the same hub. Merchandising wants revenue by product category: join orders to the product dimension. Regional sales wants revenue by customer city: join the same orders to the customer dimension. Neither team copies a single order row, so their totals cannot drift apart.

Two alternatives show why the star wins:

| Design | How it works | Cost |
| --- | --- | --- |
| Flat table | Every attribute in one row | A customer with 1,000 orders has name and city repeated 1,000 times; a move means updating 1,000 rows |
| Star schema | Customer city stored once in the dimension | Update one row and all history reflects it |
| Snowflake schema | Dimensions split further (product links to a brand table) | Saves a little disk space, adds joins to every query |

Designing a star follows four steps: choose the core business event (an order) as the fact table; choose the dimensions to analyse it across (product, customer, date); put the quantitative metrics in the fact table and descriptive attributes in the dimensions; link them with surrogate keys.

**Bridge:** the star assumes you know what an order is made of. The next part looks at the entities an order actually touches.

## Part 2: What an order is made of (entities, keys, returns, bundles, variants)

### Five entities, joined by keys

An order is not one blob. It is spread over five tables.

| Entity | Job |
| --- | --- |
| Customer | Who is buying |
| Product | The catalogue's single source of truth |
| Order | The financial transaction |
| Order items | Bridge between orders and products, because one order holds several items |
| Inventory | Physical stock levels |

**Trace one order.** Alice Chen (customer ID 101) orders two sofas and one table on 15 January 2024. Two order-item lines are written: product 42 (sofa) with quantity 2, and product 88 (table) with quantity 1. Inventory is updated: sofa stock 50 to 48, table stock 20 to 19. To answer "what did Alice order?" the query joins order items to product on the product ID.

Now suppose product 42 is missing from the catalogue. A left join does not fail; it returns a null product name. The query succeeds and the dashboard quietly has a hole. This is silent data corruption. The same mechanism explains a furniture dashboard showing 200 sofas while the warehouse counts 150: a catalogue refresh broke the product-to-inventory link and nothing raised an alert.

### Three design principles

1. **Normalise the core entities** so each fact is stored once. A price change is then one cell in the product table, not hundreds of historical rows.
2. **Link with surrogate keys, not natural keys.** If a rebrand changes every sofa SKU from "Sofa 001" to "SFW 2020", orders that referenced the old SKU break. A surrogate key (product 42) never changes; only the SKU text column is updated.
3. **Treat operational data as asynchronous.** The order table updates immediately, but inventory is updated later by an event on a message queue that a fulfilment system processes. If that system crashes or the event is lost, orders show as complete and stock is unchanged. Engineers therefore run automated reconciliation jobs that compare ordered quantities against inventory changes.

### When the clean model breaks

The basic model assumes every sale is final, every product is one item and stock is one number per product. Real retail has returns, bundles and variants, each needing its own structure.

| Challenge | Problem | Pattern |
| --- | --- | --- |
| Returns | A return is a distinct historical event, not a negative order | Separate return record tied to the original order by a foreign key |
| Bundles | Sold as one product, but the warehouse tracks components and the ledger needs proportional values | Bundle mapping table: components, quantities, individual prices |
| Variants | A "classic blue t-shirt" is really blue small, medium and large, each with its own stock | Parent-child SKU hierarchy |

**Returns.** Entering a negative quantity on the original order row, or a new order with a negative total, destroys the audit trail and discards whether the item is damaged or restockable. A return record holds its own return ID, the original order ID (foreign key), the items returned, the refund amount, the reason and the date. One order can have several partial returns, and the original sale stays unchanged.

**Variants.** The parent product holds catalogue information (name, description, images). Each child variant holds its own SKU and stock count. Ordering a blue medium decrements that child, never the parent; a return increments that child.

**Bundles, worked example.** The glow kit contains a cleanser (\$30), a serum (\$40) and a moisturiser (\$20), which is \$90 bought separately. The kit sells for \$81, a 10% discount. The customer returns only the moisturiser.

- Refunding \$20 over-refunds, because the customer got a discount.
- Refunding one third of the bundle (\$27) over-refunds as well.
- The fair refund spreads the discount in proportion to component prices:

$$\text{component refund} = \frac{\text{component price}}{\sum \text{component prices}} \times \text{bundle price paid} = \frac{20}{90} \times 81 = 18$$

So the refund is \$18. The full transaction runs in five steps: look up the original order through the return record's foreign key; consult the bundle mapping table; calculate the \$18 refund; write an immutable return record to the ledger; increment stock of that specific child SKU by one.

**Bridge:** tables describe what the business holds. User behaviour, the clicks that lead to an order, needs a different structure: the event.

## Part 3: Recording behaviour (event schemas and versioning)

### What an event record contains

Without a standard, three engineers record "add to cart" three ways: one omits the timestamp, one uses a vague description, one formats the user ID differently, and the dinner-time popularity query fails. An event schema fixes the structure. Every event has four components.

| Component | Purpose | Example |
| --- | --- | --- |
| Event name | Label for the action | `cart_added` |
| Properties | Key-value details of the action | item ID, price 12.99, quantity |
| Timestamp | Exact time in ISO 8601 format with a time zone, such as Z for UTC | `2024-01-14T19:32:08Z` |
| User ID and session ID | User ID is persistent across days and devices; session ID groups one continuous visit | One user, many sessions |

Recording only a date loses hourly trends and the order of actions. A user ID alone cannot give session duration or a within-visit funnel. Optional automatic **context** fields (app version, device type, network quality) complete the record.

### Self-sufficient, not thin and not bloated

A minimal schema (name, timestamp, user) relies on later joins to the transaction database, which breaks when that database changes. A bloated schema records every conceivable property in every event, wasting storage and confusing analysts. The balanced schema writes the business properties for that action plus a selective set of context fields. If a buyer pays \$12.99, that price goes into the event even though the product table also holds it; if the price becomes \$14 next month, the historical event stays correct.

**Worked example.** After app version 2.3 launches, add-to-cart conversion falls 8%. Because every event carries app version and device type, the analyst splits the data: web and older versions are flat, and only version 2.3 on mobile fell. The bug is isolated in minutes.

Five steps to design an event schema: list the business questions; map them to the minimum properties; add user and session IDs; add automatic context; enforce ISO 8601 timestamps.

### Schema versioning

Business changes force the structure to change. Suppose the store launches multi-currency checkout. Rupee and dollar values now sit in one column with nothing to say when the switch happened, and averaging them is meaningless. The fix is a mandatory integer `schema_version` in every event.

| Version | What changed | Analysis treatment |
| --- | --- | --- |
| 1 | Cart value (implicitly rupees) and item count | Convert at a default ₹75 per dollar |
| 2 | Adds explicit `currency` field | Read currency and convert dynamically |
| 3 | Adds Boolean `is_guest_checkout` | Guest and registered checkouts separable from here |

The analyst splits data into cohorts by version before aggregating. Without versions, a pipeline that forces old events into the newest schema either rejects them or loads nulls, which is silent corruption.

Two supports make versions workable. The **changelog** records for each version its number, date and changes (field, action, reason), so an analyst years later can reconstruct which fields existed when. The **schema registry** stores the exact definition of each version (for example in Protocol Buffers or Apache Avro) and validates every incoming event, rejecting mismatches such as a missing required field or a wrong type at the ingestion boundary. Quality control moves from reactive to automatic.

Even an optional or nullable new field needs a version increment: an old event never captured the value, while a new event may have captured a default, and without the tag you cannot tell which null is which.

**Bridge:** a good structure can still hold bad or exposed data. Governance handles that.

## Part 4: Keeping data trustworthy (quality, access, documentation, consent)

### Two independent ways trust breaks

Two teams report different month-end revenue from the same pipeline. Team A had a data quality failure (a bug mismatched line items and order totals). Team B had an access control failure (unauthorised users reached sensitive pricing tables, so records had to be filtered by hand). Quality means data matches reality; access control means only authorised roles can view or change it. Both are business governance matters, not "engineering versus security" issues.

### Quality pass

$$\text{quality pass} = \text{completeness} \wedge \text{consistency} \wedge \text{range}$$

A record is flagged if any check fails. Example from an online pharmacy with 10,000 daily orders:

| Check | Rule | Example |
| --- | --- | --- |
| Completeness | Mandatory fields not null | At 2 a.m. the check flags 300 orders with a null prescription ID and fires an alert |
| Consistency | Order total equals sum of line items | A rounding bug off by one cent is flagged |
| Range | Values within business bounds | Quantity of -5, or a price of \$5,000 that is valid but business-impossible |

These run on every write, catching problems within minutes instead of weeks later in manual reconciliation.

### Role-based access control

RBAC gives permissions to roles. A user sees the rows and columns for which their role is authorised. A regional sales manager and a global finance user query the same orders table; row-level security applies a filter so the manager sees only their region, while global pricing and other regions stay hidden. No duplicate copy is needed.

### Dictionary, metadata and consent

Documentation is the third pillar. A new analyst finds `order_status` and `order_status_v2` in the orders table with no explanation.

| Day | Work |
| --- | --- |
| 1 | Queries comparing the values in each column |
| 2 | Searching Slack for old conversations |
| 3 | Digging through git commit logs |
| 4-5 | Reverse-engineering the data, finding that v2 has "partially shipped" |

That is 25 hours at \$80 per hour, or \$2,000. A dictionary entry takes about 15 minutes of an engineer's time, or \$20, which is 99% less.

| Pillar | Holds |
| --- | --- |
| Data dictionary | Type, business meaning, allowed values and relations for every table and column |
| Metadata | Data about data: owner, source, last update, at dataset, table and column level |
| Consent | Customer choices under laws such as GDPR and the California Consumer Privacy Act |

Consent needs granular choices (basic analytics, marketing, personalisation) rather than an all-or-nothing "accept all" button. Choices must be written to an immutable consent log recording what was agreed, when, and on which interface version, so a regulator can be shown proof.

**Bridge:** all of this has to be built on some platform, and the platform decides how much of it you control.

## Part 5: The platform underneath (monolithic, headless, custom, ONDC)

### Platform choice limits measurement

An online store has a **storefront** (what the customer sees and clicks) and a **back end** (products, inventory, orders, payments). The tighter they are fused, the easier the setup and the harder it is to extract custom behaviour data. Two trade-offs follow: speed to launch is inversely proportional to customisation freedom, and engineering effort is directly proportional to it.

$$\text{speed to launch} \propto \frac{1}{\text{customisation freedom}}, \qquad \text{engineering effort} \propto \text{customisation freedom}$$

| Architecture | Description | Effect on tracking |
| --- | --- | --- |
| Monolithic SaaS | Storefront and back end bundled; code locked | Fastest launch; custom events need paid apps |
| Headless | Custom storefront on a managed back end | Flexible measurement, managed security |
| Fully custom | You own every line of code | Maximum flexibility, heavy ongoing burden |

**Worked example.** A skin care brand wants to track which ingredient filter (sensitive or oily skin) shoppers pick. On standard Shopify the event is not standard and custom scripts cannot be injected, so it costs \$500 a month for a third-party app or the brand goes without. On a headless build (custom storefront on Shopify Plus) the developer owns the front end and adds three lines of tracking code in hours. On a fully custom build tracking is free at the margin but all infrastructure is in-house. A retailer with web, mobile app and in-store kiosks finds unifying customer identity far easier when all three are custom front ends feeding one event collector.

Rule of thumb from the course: standard SaaS is efficient up to about \$10 million in annual recurring revenue; towards \$50 million the cost of workarounds, subscriptions and silos begins to exceed the cost of migrating to headless. Choose by revenue, engineering capacity and metric complexity, to minimise the total cost of measurement.

### ONDC: when the platform is a network

Amazon, Flipkart and Shopify are closed monoliths: buyer interface, seller dashboard and logistics sit under one owner, so search, click, purchase and delivery map to a single customer profile. ONDC is not a shopping app and not a central database. It is an open protocol, a shared set of rules, so that any compliant buyer app can talk to any compliant seller app (like HTTP lets any browser talk to any server). It is modelled on UPI, which unified payments across banks and apps.

The price is fragmentation. Different companies run each part, and each sees only its own step.

| Participant | Data it holds |
| --- | --- |
| Buyer application | Search terms, click-through rates, consumer payment details |
| Seller application | Inventory, catalogues, order confirmations |
| Logistics provider | Fulfilment and delivery tracking |

$$\text{transaction visibility} = \text{buyer app data} + \text{seller app data} + \text{logistics data}$$

The analyst constructs this; no single dashboard provides it. Two cases: a Bengaluru kirana store sees 8 orders and 250 search impressions on its seller app, but the click data is held by the buyer app, which will not share granular behaviour for privacy. A fashion brand with 50 first-week ONDC orders cannot reconcile them with its Shopify database, because the ONDC seller app lacks customer emails, uses different order IDs and different SKU codes. The mindset: there is no single source of truth on ONDC, so weigh open customer discovery against the cost of multi-source data orchestration.

## How the pieces connect

```mermaid
flowchart LR
  A["Facts and dimensions"] --> B["Entities, keys, returns, bundles, variants"]
  B --> C["Event schemas and versions"]
  C --> D["Quality, access, dictionary, consent"]
  D --> E["Platform: monolith, headless, ONDC"]
```

Structure data once, link it with stable keys, record events self-sufficiently, govern all of it, and remember the platform sets the limit on what you can collect.

## Common mistakes

- Treating facts and dimensions as interchangeable, or adding descriptive columns to the fact table.
- Splitting dimensions into a snowflake to save a little space and paying in joins.
- Linking tables by SKU text instead of a surrogate key.
- Recording a return as a negative quantity or negative order.
- Using a minimal schema that depends on later joins, or a bloated one with everything.
- Skipping a version increment for an "optional" field.
- Treating data quality as only engineering and access control as only security.
- Offering all-or-nothing consent, or storing choices only in a browser session.
- Assuming all platforms give the same data, or expecting one dashboard on ONDC.

## Quick recall

**Q:** Fact vs dimension? **A:** Facts are measurable events with foreign keys, narrow and tall; dimensions are descriptive context, wide and short.
**Q:** Star schema shape? **A:** One central fact table joined directly to dimension tables by foreign key to primary key.
**Q:** Five core entities? **A:** Customer, product, order, order items, inventory.
**Q:** Fair refund for the \$20 moisturiser from the \$81 kit? **A:** 20/90 x 81 = \$18.
**Q:** Four event components? **A:** Event name, properties, timestamp, user and session identifiers.
**Q:** Why schema version? **A:** So old and new structures (such as rupee-only vs currency field) are never silently mixed.
**Q:** Three quality checks? **A:** Completeness, consistency, range.
**Q:** Monolithic vs headless? **A:** Monolith limits custom events; headless lets you instrument any UI event.
**Q:** ONDC challenge? **A:** One purchase leaves buyer, seller and logistics records that the analyst must assemble.

## One-line summary

Trustworthy commerce analytics rests on a star-shaped model of facts and dimensions, stable keys, self-sufficient versioned events, automated quality and access gates, documented metadata and consent, all bounded by whether you run a closed platform or the open ONDC network.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-T-A-R** (Star Schema Modeling)
- **S**urround: one central **Fact** table surrounded by **Dimension** tables
- **T**ransactions in Facts: numeric measures (`revenue`, `qty`, `events`)
- **A**ttributes in Dims: descriptive context (who, what, where, when)
- **R**ead-fast: narrow fact, few joins, clean BI queries

### Vertical Acrostic: **G-A-T-E** (Data Governance & Quality)
- **G**overned contracts: strict event schemas plus **schema versioning**
- **A**utomated checks: completeness, consistency and range on every write
- **T**iered access: **RBAC** by role
- **E**xplainable metadata: dictionary, ownership and an auditable consent log

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Facts vs Dims** | **Verbs vs Nouns** | Facts are verbs (orders, clicks); dimensions are nouns (users, products, dates). |
| **Monolith vs Headless** | **Locked vs Custom** | Monolith limits custom tracking; headless lets you instrument any UI event. |
| **ONDC Challenge** | **Many Apps, One Order** | Buyer, seller and logistics records must be combined by the analyst. |
