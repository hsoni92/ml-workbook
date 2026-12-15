# Week 1: E-Commerce Analytics Value Chain

## Where this fits

This is the first note of the course, so it sets up the whole picture. Every later week analyses data that an online business produces: funnels and dashboards (Week 3), product pages (Week 5), customer lifetime value (Week 9), forecasting (Week 12). Before any of that makes sense, you need to know three things. First, what kind of business is producing the data, because a brand selling on a marketplace and a brand selling on its own website own very different data. Second, how a customer click travels from a phone to a dashboard and where it can break on the way. Third, what a single piece of tracked data (an event) looks like and how teams agree on its name. Week 2 then takes clean data and asks how to explore it and turn it into a story.

The note follows one thread: **a brand selling noise-cancelling headphones at Rs. 2,999**, and the shoppers who buy them. We meet the brand's sales channels (Part 1), follow a shopper's tap through the analytics pipeline (Part 2), look closely at the data row that tap creates (Part 3), and finish with the agreements that keep that data trustworthy (Part 4).

## What you will learn

- Compare direct-to-consumer (D2C) and marketplace selling in rupees and in data ownership, and explain why a brand uses both.
- Calculate churn, retention and monthly recurring revenue (MRR) for a subscription business, and explain why blended churn misleads.
- Explain why India's rules and economics produce three e-commerce models, and what ONDC changes.
- Name the five stages of the analytics value chain and debug a wrong dashboard number by walking backward through them.
- Run the notice-analyse-decide-act loop and rank competing ideas with ICE and PIE scores.
- Describe an event, a session and a user, and write an event name and a tracking-plan row in the correct style.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| D2C (direct-to-consumer) | The brand runs its own store, checkout and delivery | The headphone brand's own website |
| Marketplace | A platform that lists many sellers and takes a commission per sale | Amazon, Flipkart |
| CAC (customer acquisition cost) | Marketing spend divided by new customers won | Rs. 50,000 spend, 100 new buyers: CAC Rs. 500 |
| Churn rate | Share of subscribers who cancel in a period | 150 of 1,000 cancel: 15 per cent |
| MRR (monthly recurring revenue) | Active subscribers times price per month | 850 active at Rs. 999 |
| Cohort | A group of customers who started in the same period | Everyone who subscribed in June |
| Event | A structured record of one user action at one moment | `cart_added` with price and product |
| Session | One visit, ended by a period of inactivity | A 20-minute browsing visit |
| Identity resolution | Linking activity from several devices to one person | Phone browsing plus laptop purchase |
| Tracking plan | A signed document that says what each event is and when it fires | A table of event, trigger, properties |

## Part 1: Who sells the product decides what data you own

### D2C versus marketplace

A brand reaches online buyers in two main ways. In the D2C model the brand owns the whole transaction: storefront, checkout and fulfilment (storing, packing and delivering the order). In the marketplace model a platform such as Amazon or Flipkart gathers many sellers, handles distribution, and charges a commission on every sale.

The headphone sells for Rs. 2,999 on both. What the brand keeps differs:

| Step | D2C store | Marketplace |
| --- | --- | --- |
| Selling price | Rs. 2,999 | Rs. 2,999 |
| Payment-gateway fee (2.5 per cent, about Rs. 75) | -Rs. 75 | -Rs. 75 |
| Platform commission (15 per cent, about Rs. 450) | none | -Rs. 450 |
| Net revenue per unit | Rs. 2,924 | Rs. 2,474 |

The gap is Rs. 450 per unit. For 100 buyers on each channel on day one, the D2C cohort nets Rs. 292,400 and the marketplace cohort Rs. 247,400.

Money is only half the difference. On D2C the brand captures the buyer's email address and phone number, so it can message that buyer later. On a marketplace the platform shields the buyer's identity, so the brand has no direct way to reach them again. That matters most for repeat purchases. Suppose 12 of the 100 D2C buyers return within 30 days after an email offer and buy a second product, adding about Rs. 36,000 of repeat revenue. The marketplace cohort, whose contact details the brand never sees, produces essentially no repeat sales over 12 months. The class material summarises this as D2C delivering "roughly 25 per cent more revenue from the same cohort". Checking the figures above, (292,400 + 36,000) / 247,400 is about 1.33, so the gap on these exact numbers is nearer one-third; treat 25 per cent as the rule-of-thumb figure and the arithmetic as the working. The reason is the same either way: a repeat buyer costs no fresh acquisition spend.

### Blended CAC and the combined strategy

Most brands sell on both. **Blended CAC** is total marketing spend divided by total new customers across D2C and the marketplace together. On D2C, CAC is visible: ad spend divided by new customers. On a marketplace the brand may pay no ad bill, but the commission works as its acquisition cost, plus the hidden cost of repeat revenue it can never capture. So a marketplace sale is more expensive than it looks on paper.

The sensible response is to give each channel the job it does best. The marketplace brings discovery and volume: shoppers already trust the platform and search inside it. Once a buyer has found the brand, the brand tries to move them to its own store, for example with an insert card or QR code in the parcel or a loyalty offer. Some beauty brands also list at 8 to 10 per cent above their own-site price on marketplaces such as Nykaa, to offset a commission of about 20 per cent there and to nudge repeat buyers to the brand's site.

```mermaid
flowchart LR
  M["Marketplace: discovery, trust, first purchase"] --> B["Bridge: insert card, QR code, loyalty offer"]
  B --> D["D2C store: repeat purchase, full margin, owned data"]
```

That covers one-time sales. A different kind of business sells the same product again and again, and its health depends on who stays rather than who buys.

### Subscription commerce

In ordinary retail the question is "Did they buy?", judged by conversion rate and average order value. In subscription commerce the question is "Will they stay?". Every billing cycle the subscriber chooses to renew or to churn (cancel). Three metrics describe this:

$$\text{Churn rate} = \frac{\text{subscribers lost in period}}{\text{subscribers at start of period}} \times 100$$

$$\text{Retention rate} = 100\% - \text{churn rate} = \frac{\text{subscribers remaining}}{\text{subscribers at start}} \times 100$$

$$\text{MRR} = \text{active subscribers} \times \text{average price per month}$$

**Worked example (a meal-kit service at Rs. 999 a month).** It starts June with 1,000 subscribers, so June MRR is 1,000 x 999 = Rs. 999,000. At the July renewal 150 cancel.

1. Churn = 150 / 1,000 x 100 = 15 per cent.
2. Retention = 100 - 15 = 85 per cent.
3. Active subscribers = 850.
4. July MRR = 850 x 999 = Rs. 849,150.

If 15 per cent of subscribers keep leaving every month, that one cohort decays towards zero in roughly seven months (the course quotes about seven; at a flat 150 lost per month the base empties in 1,000 / 150, about 6.7 months). If instead each month loses 15 per cent of those still active, the decay is compounding: after three months 1,000 x 0.85 x 0.85 x 0.85 is about 614 remain. Either way, a loss that sounds modest empties the base quickly, so small gains in retention are worth a lot.

### Why growth can hide the loss: cohort stacking and blended churn

Now suppose the service adds exactly 1,000 new subscribers at the start of each month, June to September, and every cohort churns at 15 per cent. By the start of September, four cohorts coexist:

| Cohort | Months of churn | Subscribers left |
| --- | --- | --- |
| June | 3 | about 614 |
| July | 2 | about 723 |
| August | 1 | 850 |
| September | 0 | 1,000 |
| **Total** | | **about 3,187** |

MRR is about 3,187 x 999, a little over Rs. 3.18 million. The business looks like a success, yet every older cohort is shrinking, and the total only holds up because new sign-ups keep arriving. This is the "treadmill" problem: if acquisition slows slightly, the total falls fast. (In the extreme, every original customer can be gone by month seven while headline subscribers still climb by 1,000 a month.)

This is why one blended number is not enough. **Blended churn** averages all subscribers into one figure. Take a software-as-a-service (SaaS) product with blended monthly churn of 8 per cent. A team reading only that figure might launch a broad loyalty programme. A cohort view (customers grouped by sign-up month and followed over time) shows something different: new users churn at 20 per cent in months 1 and 2, while users who survive past about month 5 or 6 churn at only 2 per cent. The average hides an early-stage crisis behind a healthy mature base.

| Zone | Months | Likely cause | Where to act |
| --- | --- | --- | --- |
| Early churn | 1-2 | Customer never reached the product's core value (onboarding failure) | Onboarding, time to first value |
| Late churn | 6 onward | Pricing fatigue, stale features, competitor substitution | Pricing, features, engagement |

Part 1 so far assumed the seller can choose a model freely. In India that choice is narrowed by law and by product economics, which is the next section.

### E-commerce models in India

India's e-commerce runs on three models, which differ in who holds the buyer data and how much capital is needed:

| Model | Examples | Data ownership | Capital need |
| --- | --- | --- | --- |
| Marketplace | Amazon, Flipkart | Platform holds buyer data | Moderate |
| Inventory-led / D2C | Licious, Mamaearth | Brand owns full dataset | High |
| Quick commerce | Blinkit, Zepto | Platform holds buyer data | Very high |

Foreign direct investment (FDI) rules require foreign-funded entities to operate as pure marketplaces: they cannot hold inventory, control pricing or favour affiliated sellers. That is why global players such as Amazon India operate marketplace-only.

Quick commerce promises delivery in 10 to 30 minutes from **dark stores**, small fulfilment centres (not open to shoppers) in dense city areas, stocked with fast-moving items. A dark store costs about Rs. 10-20 lakh to set up and needs roughly 50-100 orders a day to break even. Break-even depends on order density, so the model works in dense urban pockets and fails when stretched to low-density areas, where cost per order rises above what is sustainable.

Model choice follows the product, not preference: a commodity phone case (low margin, high volume, discovered through platform traffic) fits a marketplace; a differentiated brand such as Mamaearth (brand story, customer education, full margin and data) fits D2C. Perishables such as Licious meat need their own cold chain, which is a reason to be inventory-led.

**ONDC (Open Network for Digital Commerce)** is a government-backed protocol, not an app. As UPI let any payment app pay any bank account, ONDC lets a buyer on one app discover and buy from a seller listed on another, separating discovery from fulfilment. That challenges the traffic and data advantage of incumbent marketplaces.

## Part 2: How data becomes a decision

Whichever channel sells the headphone, a shopper's activity produces data, and that data only helps if it reaches a decision-maker intact. This part shows the path and what to do at the end of it.

### The five-stage value chain

Analytics is a chain of five stages, each depending on the one before. A break at any stage corrupts everything after it.

```mermaid
flowchart LR
  C["Created: events fired by user actions"] --> Col["Collected: captured by SDKs or APIs"]
  Col --> P["Processed: cleaned, transformed, modelled"]
  P --> A["Analysed: queried for patterns"]
  A --> R["Reported: dashboards and insights"]
```

Three kinds of source feed the chain, with different failure modes:

| Source | Contents | Character |
| --- | --- | --- |
| Web / app events | Page views, clicks, searches, scroll depth, add-to-cart | Very high volume |
| Transactions | Orders, payments, refunds, cancellations | Lower volume, must be exact |
| Product catalogue | SKU (stock-keeping unit) details, prices, categories, inventory | Fairly static |

**Example: a Myntra search.** A shopper searches "red sneakers". The search event is *created* in the app. An analytics SDK (software development kit, a code library inside the app) *collects* it and sends it to a data warehouse. It is *processed*: cleaned, de-duplicated and joined with the product catalogue. An analyst *analyses* it to find search-to-purchase conversion, and the result is *reported* on a dashboard of trending searches and revenue. Typical tools by stage: app code or front-end SDK (create), Segment or mParticle (collect), BigQuery, Snowflake and dbt (process), SQL and notebooks (analyse), Looker, Tableau or Power BI (report).

### Debugging backward

When a dashboard number looks wrong, the instinct is to blame the chart. The better method is to start at the report and test each earlier stage in turn: is the query correct? If so, is the processed data clean? If so, did collection capture every event? If so, was the event created at all? Whichever stage first fails is the cause. If Android search events stopped arriving at stage 2, redrawing the stage 5 chart only gives a cosmetic fix.

The chain delivers a number. A number changes nothing until somebody acts on it, which is the next section.

### From insight to action

Plain reporting answers "what happened?". The data-to-action loop adds "what should we do?" in four stages: **Notice** (spot the anomaly), **Analyse** (find the root cause), **Decide** (choose and prioritise a fix), **Act** (ship it, measure it, and return to Notice).

**Example.** A mobile team notices that 30 per cent of users abandon checkout at the delivery-date step. Session recordings show the calendar picker is hard to use on small screens. The team replaces it with three preset buttons ("Tomorrow", "In 2 Days", "Pick a Date"). Abandonment at that step falls from 30 to 11 per cent.

Loops stall at handoffs. Often data engineers notice, analysts diagnose, product managers decide and developers act, and each handoff costs time and context. Writing down the hypothesis and success metric, and naming one owner for the whole loop, reduces that cost.

When several ideas compete, a score gives a consistent ranking:

| Framework | Formula | Meaning of the terms |
| --- | --- | --- |
| ICE | $\dfrac{\text{Impact} \times \text{Confidence}}{\text{Effort}}$ | Size of effect, certainty of the estimate, resources needed |
| PIE | $\dfrac{\text{Potential} \times \text{Importance}}{\text{Ease}}$ | Room to improve, traffic or revenue value, simplicity |

Use the score early in Decide. A high-impact, low-confidence idea becomes a small experiment first; a moderate-impact, high-confidence, low-effort idea can ship straight away.

## Part 3: The raw material, events, sessions and users

Everything in Part 2 depends on what was created in stage 1. This part looks at that stage up close.

### Events

An **event** is a structured snapshot of one moment: an action, a standard name, and properties (key-value details). When a shopper taps "Add to Bag" on a lipstick on a beauty app:

| Field | Value |
| --- | --- |
| Event name | `cart_added` |
| product_id | NYK4471 |
| price | Rs. 649 |
| quantity | 1 |
| category | Makeup |

Two problems damage event data. The first is **naming drift**. If the web team logs `add_to_cart`, the mobile team `cart_added` and the backend `item_added` for the same action, a dashboard querying one name silently misses the rest. Nothing errors; the metric is just wrong.

The second is **duplicates**. On a weak mobile network, a user taps once, the request succeeds, the connection drops before confirmation arrives, and the app retries the same request. The database now holds two events for one tap. The fix is an **idempotent key**: a unique identifier created at the moment of the tap and sent with every attempt. The server records the first request and discards any later one with the same key.

```mermaid
flowchart LR
  T["Tap: key abc-123 assigned"] --> S["Sent: server records event"] --> R["Retry: same key, server discards it"]
```

### Users, sessions and identity

Events nest inside sessions and sessions inside users: **user > session > event**. A user is a persistent identity (anonymous or known), a session is a bounded visit, an event is one action.

Sessions end by inactivity. Google Analytics 4 and similar tools use a 30-minute idle timeout that resets on every new event. If events occur at 2:00 pm and 2:15 pm, the session runs to 2:45 pm; an event at 2:46 pm starts a new session.

**Cross-device problem.** A student browses a textbook site on a phone at lunch (3 events) and buys on a laptop in the evening (5 events). Without identity linking the system sees two users and one purchase:

| | Without identity linking | With identity linking |
| --- | --- | --- |
| Users | 2 | 1 |
| User-based conversion | 1 / 2 = 50 per cent | 1 / 1 = 100 per cent |

The inflated user count also distorts money metrics: acquisition cost looks halved because spend is divided over two "users", and lifetime value looks halved because the purchase is split across two profiles. Budgets then flow to channels that only look cheap.

| Matching method | How it works | Strength | Limit |
| --- | --- | --- | --- |
| Deterministic | Links by a first-party identifier such as login ID or email | 100 per cent accurate, no false matches | Only links activity after login; anonymous browsing stays unlinked |
| Probabilistic | Machine-learning guess from shared IP, device type, behaviour | Covers anonymous traffic | Statistical uncertainty, privacy concerns |

A quick health check is **sessions per user** (total sessions / unique users). A value of 2 to 5 is healthy repeat behaviour; below 1.5 suggests returning visitors are not being linked; above 10 suggests bots or tracking errors.

## Part 4: Agreeing on names before anyone writes code

Naming drift and duplicates are easier to prevent than to repair. Two documents do this.

### Event taxonomy

Suppose one action, completing a purchase, is tracked as `order_completed` on the website, `purchase_made` on iOS, `checkout_success` on Android and `transaction_confirmed` in a legacy backend. Merging them later takes complex SQL and custom pipelines, breaks historical continuity and costs weeks. The longer bad data accumulates, the dearer the repair.

An **event taxonomy** is a shared dictionary that defines every event name and property before tracking code is written, like a database schema for analytics. Its naming rule is **object then action**, in lowercase with underscores.

| Accepted | Rejected | Reason |
| --- | --- | --- |
| `cart_added`, `product_viewed`, `order_completed` | `add_to_cart` | Verb first |
| | `CartAdded` | Pascal case |
| | `CRT_ADD_ITEM` | All capitals |

Properties follow the same rule: `product_id` not `productId`, `ProductID` or `prod-id`; `item_price` not `itemPrice` or `price-of-item`. Naming chaos comes from decentralised teams each inventing their own style, not from carelessness. High-performing organisations therefore treat taxonomy compliance as a release gate: new events are proposed in a shared repository or governance tool, reviewed against the taxonomy, and checked again in code review. A naming error caught before launch costs almost nothing; one caught a year later costs weeks.

### Tracking plan

The taxonomy says how things are named. The **tracking plan** says which events exist and when they fire. It is a binding contract agreed before development by the business team (goals), the analyst (needed data structure) and the developer (implementation). It has three columns: event name (lowercase, past tense), trigger (the exact moment it fires), and properties (context).

**Example: a fashion app launches "save for later".**

| Event | Trigger | Properties |
| --- | --- | --- |
| `item_saved` | User taps the bookmark icon on a product card (not when the item loads in the saved list) | `product_id` (which items are saved most), `category` (fashion segment analysis), `screen_source` (where the journey began) |

The trigger must be precise: "when the item appears in the saved list" would fire on every page load and not on the save action.

Order matters. In a code-first timeline (develop, test, launch, then discover missing data, then rework) gaps appear after launch. In a plan-first timeline (plan, develop against it, test, launch) data is complete from day one. Advanced teams add automated schema validation inside the pipeline: each fired event is checked against the plan, and events with a missing required property, a wrong data type or an undocumented field are flagged or rejected. A multi-week data problem becomes a bug fixed within hours of a release.

## How the pieces connect

Business model (Part 1) decides what data you can own and which metrics matter. The value chain (Part 2) moves that data from creation to a report and the action loop turns the report into change. Events, sessions and users (Part 3) are the stage-1 material. Taxonomy and the tracking plan (Part 4) keep that material clean, so that stages 2 to 5, and every later week, can trust it.

## Common mistakes

- Comparing D2C and marketplace on first-sale margin alone, ignoring owned data and repeat revenue.
- Treating the two channels as rivals instead of stages in one funnel.
- Reading total subscribers or MRR as health when new cohorts mask decaying old ones, and acting on blended churn before checking cohorts.
- Assuming quick commerce can scale to every city, or that one model suits all products.
- Fixing the dashboard when the fault lies in collection or event creation.
- Leaving findings without an owner, so the loop never reaches Act.
- Writing the tracking plan after development, or letting each team invent its own names.

## Quick recall

**Q:** Why can D2C beat a marketplace on the same product? **A:** A higher net per sale (Rs. 2,924 against Rs. 2,474 on Rs. 2,999) plus owned contact data that drives repeat purchases without new acquisition spend.
**Q:** Churn formula and MRR? **A:** Lost / start x 100; MRR = active subscribers x price.
**Q:** Five value-chain stages in order? **A:** Created, collected, processed, analysed, reported.
**Q:** Where do you start when a metric looks wrong? **A:** At the report, then walk backward to creation.
**Q:** Three data sources? **A:** Events, transactions, product catalogue.
**Q:** Event naming pattern? **A:** Object_action, lowercase, underscores.
**Q:** Default session boundary? **A:** 30 minutes of inactivity, reset on each event.
**Q:** Four stages of the action loop? **A:** Notice, analyse, decide, act, then back to notice.
**Q:** What are the three columns of a tracking plan? **A:** Event name, trigger, properties.

## One-line summary

E-commerce analytics starts with who owns the customer and the metric math, moves each click through a five-stage pipeline you debug backward, and relies on governed events, sessions and a closed action loop.

## Memorizing Tips & Mnemonics

### Five-stage chain: **C-C-P-A-R**
- **C**reated: the user action fires an event
- **C**ollected: an SDK or API captures it
- **P**rocessed: cleaned, de-duplicated, joined and modelled
- **A**nalysed: queried for patterns
- **R**eported: shown on a dashboard

### Action loop: **N-A-D-A**
- **N**otice: spot the metric shift
- **A**nalyse: isolate the root cause
- **D**ecide: pick and rank the fix (ICE or PIE)
- **A**ct: ship it, measure, and feed back to Notice

### Hooks
| Concept | Hook | Rule |
| --- | --- | --- |
| Session boundary | 30-minute reset | 30 minutes idle ends a session; each new event resets the clock |
| Debug direction | Walk backward | Reported, analysed, processed, collected, created |
| D2C vs marketplace | Own vs rent | D2C owns customer and data; a marketplace rents you traffic |
| ONDC | Open mesh | Buyer apps and seller apps interoperate, like UPI |
| Event name | Object then action | `cart_added`, never `AddToCart` |
