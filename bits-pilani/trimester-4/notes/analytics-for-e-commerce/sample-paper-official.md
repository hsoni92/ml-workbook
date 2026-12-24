# Analytics for E-Commerce — Comprehensive Test: Sample Paper 1

**BITS Digital**
**Paper type:** Sample / Practice Test Paper
**Maximum marks:** 40
**Duration:** 2 hours

This paper is for practice only.

## Note to Students

1. Answer all four questions. Each question carries 10 marks. The marks of each part are shown in brackets.
2. Every question is complete in itself. All the formulas and numbers you need are given in the question.
3. You will type your answers. Write calculations in plain text, for example: 10,000 x 0.8 = 8,000.

---

## Q1. E-Commerce Foundations and Data `[10]`

### (a) Order journey and revenue models `[5]`

Ishaan orders a pair of wireless earphones from an online store. The earphones are packed in a warehouse and a courier partner delivers them to his home. He pays online.

1. List the main steps, and the main players, between the moment Ishaan clicks “Buy” and the moment the earphones reach his door. Pick any two of these steps and say what could go wrong at each, and what data the store would look at to find out.
2. Apart from the money it earns from selling products, name two other ways in which an e-commerce company can earn money. Give a short example of each.

### (b) Data quality and data modeling `[5]`

Taste Town is a bakery chain. You open its online order file and notice four things. The city column has “Pune”, “pune” and “PUNE”. Some orders appear twice with the same order number. The date column has “05-12-2026” in some rows and “12/05/26” in others. Some rows have no phone number.

1. Explain why each of these four problems matters for analysis and how you would fix it. Also say why you should not simply delete every row that looks odd.
2. Taste Town now wants a proper data model with one fact table and some dimension tables. For each of these fields, say whether it belongs in the fact table or in a dimension table, and why: order amount, quantity ordered, customer city, product category, order date. Also give one rule that data governance should set about customer phone numbers.

---

## Q2. Product Pages, Merchandising and Dashboards `[10]`

### (a) Product page and merchandising `[6]`

FreshNest sells houseplants and pots online. The team wants to improve the page of a ceramic plant pot. Many reviews say, “The pot arrived cracked.” The homepage has space for only four products.

1. List four numbers you would track for this product page and say what each one tells the team.
2. What will the “cracked” reviews do to the rating, the return rate and future sales? Suggest two actions for FreshNest.
3. How would you choose the four products for the homepage? Give three things you would look at. Also explain why showing a product that is out of stock is a mistake.

### (b) Dashboard interpretation `[4]`

The dashboard of an online medicine store shows these figures for this week. Orders: 1,000 (last week 1,200). Revenue: Rs 4.8 lakh (last week Rs 5.5 lakh). Return rate: 6% (the usual level is 5%). Deliveries on time: 92% (the target is 95%).

1. Write three or four lines for the manager telling what the dashboard shows. Which number worries you the most, and why?
2. Suggest two things that could be added to this dashboard to make it more useful, and explain why each would help.

---

## Q3. Customer Journeys, Testing and Customer Value `[10]`

### (a) Journey analysis and conversion testing `[6]`

Rahul wants to buy a laptop. He sees an online ad, reads reviews on a video site, compares two shopping sites, adds a laptop to the cart and leaves. Two days later a reminder email brings him back, and five days after that he buys it.

1. List the stages of Rahul’s journey and the touchpoints in it. Why would a report that looks at one visit at a time miss the real story?
2. The store can try one of three changes: (A) change the colour of the “Buy” button, (B) show the delivery date on the product page, (C) add 20 more banners to the homepage. Which one would you test first, and why? Say whether it works on friction, trust or relevance.
3. The store tested a new product page. On the old page, 8 out of 200 visitors bought. On the new page, 9 out of 200 visitors bought. The manager wants to announce that the new page is better. Explain why this may be wrong and what you would do next.

### (b) Customer acquisition and cohorts `[4]`

An online toy store spent Rs 50,000 on ads last month and got 250 new customers. On average, a customer gives the store Rs 600 of profit over the time he or she stays. Reference formula: CAC = money spent on winning customers / number of new customers.

1. Work out the CAC. Compare it with the profit from one customer and say whether the store is doing well. Give a reason.
2. Explain in your own words what a cohort is. Give one example of a cohort for this toy store and say one thing you would track for it over time.

---

## Q4. Retention, Inventory, Attribution and Data Governance `[10]`

### (a) Retention, RFM and inventory `[5]`

A grocery delivery app wants its customers to stay with it for longer. It also has a few stock problems in its warehouse: it keeps too much of a slow-selling item and too little of a fast-selling item.

1. Explain what customer retention means and why it is usually cheaper than winning new customers. Explain what R, F and M stand for in RFM, with a small example. Suggest one action for customers who ordered often and spent a lot in the past but have not ordered for a long time.
2. Explain one cost of keeping too much stock of a slow item and one cost of keeping too little stock of a fast item.

### (b) Attribution, seasonality and data-driven decisions `[5]`

An online shoe store sees its sales rise every January, when many people decide to get fit. One shopper first saw the store’s video ad, later clicked a link in an email, and finally bought after clicking a Google ad. Separately, the store has four teams. Each team keeps its own customer data and counts sales in its own way. The store also collects customers’ phone numbers at checkout.

1. Explain what attribution means. Which channel gets the credit under first-click and which under last-click? Also explain what seasonality means, and why comparing January sales with December sales may not show real growth.
2. Suggest two steps the store should take to become more data-driven and say which one should come first. Also name two things the store must do about the phone numbers under India’s data protection law (the DPDP Act).

---

*End of Question Paper*

---

# Solutions

## Q1. E-Commerce Foundations and Data

### (a) Order journey and revenue models

**1. Steps and players between "Buy" and delivery**

| Step | Main players |
|---|---|
| Order is placed and recorded | Customer, store website or app, order management system |
| Online payment is authorised | Customer, payment gateway, customer's bank or UPI app |
| Order is sent to the warehouse, stock is reserved | Store, warehouse team, inventory system |
| Item is picked, packed and labelled | Warehouse staff |
| Handover to the courier, shipment is tracked | Courier partner, store's logistics team |
| Last-mile delivery and confirmation | Delivery agent, Ishaan |

Two steps and what can go wrong:

- Payment: the payment may fail, be charged twice, or the customer may drop out at the payment page. The store would look at payment success rate by gateway and by bank, failure reason codes, and the drop-off rate on the payment step.
- Last-mile delivery: the address may be wrong, the customer may be absent, the parcel may be delayed or damaged. The store would look at on-time delivery percentage, number of delivery attempts, failed-delivery rate, return-to-origin rate, and complaints by courier partner and pin code.

**2. Other ways to earn money**

- Advertising or sponsored listings: brands pay to have their product shown at the top of search results or on the homepage. Example: an earphone brand paying for a sponsored slot on the marketplace.
- Commission or fees from sellers on a marketplace: the platform takes a percentage of each sale, plus fees for fulfilment or shipping. Example: 8 percent commission on every pair of earphones a third-party seller sells.

(Subscriptions would also be valid, for example a paid membership that gives free delivery.)

### (b) Data quality and data modeling

**1. The four problems**

| Problem | Why it matters | Fix |
|---|---|---|
| "Pune", "pune", "PUNE" | Grouping by city treats them as three cities, so Pune's sales are split and understated | Standardise the case (for example, convert to proper case) and trim spaces, then map to a master list of cities |
| Duplicate orders with the same order number | Orders, revenue and customer counts are inflated | Identify duplicates on order number, check whether all other fields match, keep one record |
| Two date formats (05-12-2026 and 12/05/26) | Dates may be read as day-month or month-day, so 05-12 could be 5 December or 12 May. Trends, monthly totals and delivery times go wrong | Agree one format (for example YYYY-MM-DD), find out the source of each format and parse each separately |
| Missing phone numbers | Cannot contact the customer for delivery issues or marketing, and customer matching across orders gets weaker | Find out why they are missing (form not mandatory, a system fault), fill them from other records where legitimate, otherwise mark as unknown and fix the form |

Why not delete every odd-looking row: deleting rows removes real sales and reduces the sample, and the missing values may not be random (for example, all walk-in or app orders may lack a phone number), which would bias the results. A row with a missing phone number still has a valid order amount. A duplicate may also be a genuine second order that was keyed with the wrong number. The better approach is to check, correct, flag and document, and delete only when a row is clearly invalid.

**2. Fact table versus dimension tables**

| Field | Table | Reason |
|---|---|---|
| Order amount | Fact | It is a numeric measure of the business event that is summed and averaged |
| Quantity ordered | Fact | Also a measure of the event |
| Customer city | Dimension (customer) | It describes who the customer is, and is used to slice the measures |
| Product category | Dimension (product) | It describes the product and is used for grouping |
| Order date | Dimension (date), with a date key in the fact table | The date table holds day, month, quarter and holiday flags used for analysis, and the fact table keeps only the key |

Data governance rule for phone numbers: use purpose limitation and role-based access. A phone number given for delivery updates should be used only for that purpose, and only the roles that need it (for example delivery support) should see it. Analysts and marketing see a masked or hashed version unless the customer has separately agreed to marketing calls or messages.

(From the Week 4 notes: a record passes the quality check only if it passes completeness, consistency and range. The missing phone number is a completeness failure, the duplicate order and the mixed date formats are consistency failures, and these checks should run automatically on every write, with a data dictionary entry that records the agreed format of each column.)

---

## Q2. Product Pages, Merchandising and Dashboards

### (a) Product page and merchandising

**1. Four numbers to track**

- Conversion rate (orders / page visits): shows whether the page persuades visitors to buy.
- Add-to-cart rate: shows interest. If it is high but conversion is low, the problem is at checkout or with delivery cost.
- Average rating and number of reviews: shows quality as customers see it, and how much trust the page builds.
- Return rate (returns / orders): shows whether what arrives matches the expectation, and here it picks up the damage problem.

Bounce rate or page views would also be acceptable.

**2. Effect of the "cracked" reviews and two actions**

The reviews will pull the average rating down. Low ratings and a visible "arrived cracked" comment reduce trust, so conversion falls and future sales drop. More cracked pots mean more returns and refunds, with extra shipping and replacement costs, and unhappy customers who may not buy again. A lower rating can also push the product lower in search results.

Two actions:
1. Fix the packaging: use thicker boxes, bubble wrap or corrugated inserts, and check with the courier partner and warehouse where the damage occurs (compare damage rate by courier and by pin code).
2. Respond publicly to the reviews and offer easy replacement or refund, then update the product page with photos of the packaging and a clear damage policy to rebuild trust.

**3. Choosing four homepage products**

Three things to look at: (1) sales and conversion rate over recent weeks, (2) profit margin and rating, and (3) stock availability and seasonal or trend relevance (for example, indoor plants before a festival). Customer interest from searches or personal browsing history can also be used.

Showing an out-of-stock product is a mistake because the customer clicks, cannot buy, and gets frustrated. It wastes one of only four slots, lowers the homepage click-to-purchase rate, harms trust, and the visitor may switch to a competitor.

### (b) Dashboard interpretation

**1. Summary for the manager**

Orders fell by about 17 percent (1,000 against 1,200) and revenue fell by about 13 percent (Rs 4.8 lakh against Rs 5.5 lakh). The average order value actually went up, from about Rs 458 (5.5 lakh / 1,200) to Rs 480 (4.8 lakh / 1,000), so the problem is the number of orders and not the order size. Returns are above the usual level (6 percent against 5 percent) and deliveries are on time only 92 percent of the time against a 95 percent target.

The number that worries me most is the drop in orders, because it reduces revenue directly and the other numbers may be causes. Late deliveries and higher returns, which are both service problems, can also keep customers from ordering again, and for a medicine store, a late delivery can affect health, so I would look at that next.

**2. Two additions**

- A trend over time (weekly or daily lines for orders, returns and on-time rate): one week against the last does not show whether this is a blip or a continuing slide.
- A breakdown by reason or segment, for example returns by reason and delivery delays by city or courier: it shows where to act instead of only showing that something is wrong.

- Trend context on each number, as in the Week 3 notes: the current value, the percentage change from a baseline, and a label that names the baseline (for example "Orders 1,000, down 16.7 percent vs last week"). A bare number does not say whether it is good or bad.

(Others that would work: conversion rate, cancellation rate and stock-out rate. A funnel view would show where the 200 lost orders dropped out, and if traffic held but conversion fell, the cause is on the site, not in marketing.)

---

## Q3. Customer Journeys, Testing and Customer Value

### (a) Journey analysis and conversion testing

**1. Stages and touchpoints**

| Stage | Touchpoint in Rahul's journey |
|---|---|
| Awareness | Online ad |
| Consideration | Reviews on the video site, comparison of two shopping sites |
| Intent | Adds the laptop to the cart, then leaves |
| Re-engagement | Reminder email two days later |
| Purchase | Buys five days after that |

A report that looks at one visit (session) at a time would show the first visit as a non-purchase (cart abandonment), the email visit as a non-purchase, and only the last visit as a purchase. It would give all the credit to the last visit and ignore the ad, the review site and the email which influenced him, and it would count Rahul as multiple unrelated visitors if it does not link them. Looking at the whole journey per customer (across sessions and devices) shows which touchpoints are actually working and how long the decision takes (here, 7 days).

**2. Which test first**

Option B, showing the delivery date on the product page. It tackles a real cause of hesitation (uncertainty about when the item arrives). In the Week 8 framework the three levers are friction (effort), trust (reassurance that reduces perceived risk) and relevance (fit with what the shopper wants). A visible delivery date mainly works on trust, with a small friction benefit because the shopper does not have to go to checkout to find out. It is also one isolated change that can be tested cleanly, and it would score well on ICE (impact times confidence divided by effort) because it is cheap to build. Option A (button colour) is a small change with little effect on the decision. Option C (20 more banners) would clutter the page, distract from the product and probably lower conversion, and it is mostly about promoting more things, not about relevance to the shopper.

**3. 8/200 against 9/200**

Old page: 8 / 200 = 4.0 percent. New page: 9 / 200 = 4.5 percent. The difference is only one order. With samples this small, a difference of this size can happen purely by chance, so it is not enough to say the new page is better. A statistical test (a two-proportion test) would show a p-value far above 0.05, so the result is not significant. The Learn step of the testing loop is to deploy a winner only after a statistically significant lift.

What I would do next: continue the test with a much larger sample (calculating the required size beforehand from the baseline rate and the smallest improvement worth detecting), randomly split traffic between pages, run it for full weekly cycles, and use a significance test before deciding. The manager should not announce anything yet.

### (b) Customer acquisition and cohorts

**1. CAC**

CAC = 50,000 / 250 = Rs 200 per customer.

The Rs 600 profit per customer is the customer lifetime value (CLV) here. The CLV to CAC ratio is 600 / 200 = 3 to 1, which meets the usual 1 to 3 healthy-channel benchmark (CLV at least three times CAC). CAC is also 200 / 600 = 33 percent of CLV, below the 50 to 70 percent cap that disciplined teams set on acquisition spend. The store makes 600 - 200 = Rs 400 net on each customer acquired, and total 250 x 400 = Rs 1,00,000 over the customers' lifetime. A ratio of about 3:1 is generally considered healthy, so the store is doing well, as long as the Rs 600 figure is right and customers really do stay that long. The payback should also be checked, because profit comes over time while the ad spend is paid up front.

**2. Cohort**

A cohort is a group of customers who share the same starting event in the same time window, for example the month of their first purchase. Every cohort has a common day zero, and the groups are followed over months since that day (not calendar months), so cohorts of the same age can be compared fairly.

Example for the toy store: customers who made their first purchase in November (during the festive sale). One thing to track is the percentage of this cohort that places a second order in each of the following months (repeat rate), to compare with customers acquired in a non-sale month. Reading across a row shows how one cohort decays, and reading down a column compares cohorts at the same age. A festive-sale cohort often looks good in month 0 and weaker later.

---

## Q4. Retention, Inventory, Attribution and Data Governance

### (a) Retention, RFM and inventory

**1. Retention and RFM**

Customer retention means keeping existing customers buying from the business over time (and stopping them from leaving for competitors). It is usually cheaper than winning new customers because there is no acquisition cost (no ads or sign-up offers), existing customers already know and trust the app, they respond more easily to offers, and they tend to spend more per order over time.

RFM:
- R (Recency): how recently the customer ordered (scored 1 to 5, and the strongest single sign of short-term response).
- F (Frequency): how often they order.
- M (Monetary): how much they spend.

Example: Meera ordered 3 days ago (recent), 12 times in the past 3 months (frequent) and spent Rs 15,000 in total (high). She would score something like 5-5-5 and is a champion. A customer who spent a lot once and has not ordered in a year might score 1-1-5, which is at risk or lost, not a top customer.

Action for customers who ordered often and spent a lot but have not ordered for a long time (high F and M, low R): these are the "at risk" segment, whose frequency and spend are still high but whose recency is falling. Send an urgent, well-timed win-back offer (for example a discount or free delivery on their usual items), and ask why they stopped. This is the highest-return group for a targeted offer, whereas champions should get early access or perks and not a discount, because they would buy anyway.

**2. Inventory costs**

- Too much of a slow item: money is tied up in stock, and there are storage costs, a risk of expiry (for groceries), damage or obsolescence, and eventually markdowns or write-offs.
- Too little of a fast item: stock-outs mean lost sales, and unhappy customers who may switch to another app (and may take their whole basket with them).

### (b) Attribution, seasonality and data-driven decisions

**1. Attribution and seasonality**

Attribution is the method of deciding which marketing channel or touchpoint gets credit for a sale.

- First-click: the credit goes to the first touchpoint, the video ad.
- Last-click: the credit goes to the last touchpoint before the purchase, the Google ad.
- (The email gets nothing in either model. It would receive credit in a multi-touch model such as linear, where each of the three gets one third, or time-decay, which weights later touches more. The model is a chosen rule and not a fact, and if early touches get zero credit, spending on awareness tends to get cut.)

Seasonality is a pattern that repeats at the same time every year (or week or month) because of regular events, like the January fitness resolutions here. Comparing January sales with December sales may not show real growth because January is naturally a high season and December is a different season (with festive buying for other items). A better comparison is January against the same period last year, or sales after removing the seasonal effect. Seasonality is confirmed only after at least two full years of data.

**2. Becoming data-driven and the phone numbers**

Two steps:
1. Build one customer identity (identity resolution, so each customer is one record) and a metric dictionary, which is one written source of definitions (name, formula, owner) for what counts as a sale, a customer or a returning order, shared by all four teams.
2. Use data in decisions through regular dashboards and testing (for example, A/B tests before changes) and train the teams to use them.

The first step should come first, because with four teams counting sales in different ways, any dashboard or test would give conflicting numbers and nobody would trust it.

Two things the store must do about phone numbers under the DPDP Act:
- Get valid consent: a clear stated purpose, an independent opt-in for each purpose (for example delivery separate from marketing), no pre-selected boxes, and easy withdrawal. Then apply purpose limitation (the number collected for delivery cannot be used for marketing without fresh consent) and data minimisation (collect only what is needed).
- Keep reasonable security safeguards (encryption, role-based access, audit logs) and report a breach to the Data Protection Board within 72 hours. Here the store is the data fiduciary and the customer is the data principal.
