# Week 11: Operations, Fulfillment, and Inventory

## Where this fits
Week 10 asked which customers deserve loyalty spending. That effort is wasted if the order itself goes wrong: a late parcel, an empty shelf, a wrong-size return or a failed payment can undo the relationship that marketing built. This week looks at the part of e-commerce customers never see, where many of the biggest and most fixable problems sit.

We follow one purchase through the business. First the order must be fulfilled on time (Part 1). That needs the right stock on hand (Part 2). If the item comes back, the return must be understood and reduced (Part 3). And at the door of the whole process, the payment must succeed without letting fraud through (Part 4). Week 12 builds on this by forecasting demand more formally, attributing sales to marketing and recommending products.

The three habits that repeat in every part: compare against a target, split averages to find where the loss really is, and match each fix to its cause and prove it works.

## What you will learn
- Trace a late delivery back to the stage that caused it and find the real bottleneck.
- Compute sell-through, turnover, days in stock and GMROI, and explain why blended averages mislead.
- Set reorder points and safety stock that follow velocity and seasonality, and put a money value on a stock-out.
- Read a return rate against its category benchmark, break it down by reason, and test a fix with a control group.
- Compute payment success by method and use a risk score to route orders to approve, verify or block.

## Key terms
| Term | Plain meaning | Example |
| --- | --- | --- |
| SLA (service level agreement) | A guaranteed time limit for one stage | Packing within 4 hours |
| SLA gap | Actual average time minus SLA target | 8 h actual − 5 h target = +3 h |
| Bottleneck | The stage with the largest positive SLA gap | Packing in a flash sale |
| Sell-through | Share of available stock sold in a window | 375 of 500 chargers = 75% |
| Inventory turnover | Cost of goods sold (COGS) ÷ average inventory value | 50 lakh ÷ 10 lakh = 5 |
| GMROI | Gross margin return on inventory investment = turnover × gross margin | 4 × 45% = 1.8 |
| Reorder point | Stock level that triggers a new order | 25 a day × 7 days = 175 |
| Lead time | Days from placing a supplier order to receiving it | 7 days |
| Safety stock | Extra buffer for unexpected demand | About 31 units above 700 |
| Stock-out | Stock reaches zero and the item cannot be bought | Shelf empty for 3 days |
| Return rate | Units returned ÷ units sold | 2,400 ÷ 10,000 = 24% |
| Reason code | Recorded cause of a return | Wrong size |
| Payment success rate | Successful ÷ attempted payments, per method | UPI 96% |
| Risk score | 0 to 100 estimate of fraud likelihood | 85 = probable fraud |

UPI (Unified Payments Interface) is India's instant bank-to-bank payment system. The examples below come from several different retailers in the course; they are placed along the path of a single order.

## Part 1: Getting the order out the door
### The five stages and their time budgets
Every purchase moves through five stages: order placed, confirmed (payment and inventory verified), packed in the warehouse, shipped (handed to a courier) and delivered. Each stage has a service level agreement (SLA). For a refrigerator order, the SLAs are 30 minutes for confirmation, 4 hours for packing, 24 hours for the courier hand-off and 96 hours for transit: $0.5 + 4 + 24 + 96 = 124.5$ hours, about a five-day delivery promise. The stage SLAs are time budgets that add up to the promise.

```mermaid
flowchart LR
  P[Placed] --> C[Confirmed]
  C --> K[Packed]
  K --> S[Shipped]
  S --> D[Delivered]
```

### Why one small delay becomes a big one
The stages are linked, so a delay rarely stays small. Suppose a staffing shortage on Monday stretches packing from 4 hours to 14, a 10-hour overrun, and the parcel is sealed at 2:30 a.m. Tuesday. The courier's trucks leave every 48 hours, so the parcel misses the Tuesday 8 a.m. truck and waits until Wednesday morning. A 10-hour warehouse delay becomes a 48-hour transit delay, and a five-day promise becomes a seven-day delivery.

### Three metrics and stage adherence
| Metric | Meaning | Who controls it |
| --- | --- | --- |
| OTS (order to ship time) | Hours from order placement to warehouse shipment | Warehouse |
| STD (ship to delivery time) | Transit time | Courier |
| OTD (on-time delivery percentage) | Share of orders delivered on or before the promised date | The whole chain |

OTS and STD separate warehouse performance from transit; OTD shows whether the promise was kept. For each stage, adherence is:

$$\text{SLA adherence} = \frac{\text{orders meeting the stage SLA}}{\text{orders processed}} \times 100\%$$

If 900 of 1,000 orders are packed within target, packing adherence is 90%. Below roughly 95%, bottlenecks begin to appear long before customers complain. Traffic-light dashboards track this: green is within SLA, amber is a falling trend (early warning), red is an active breach. When packing adherence fell to 88%, managers moved emergency staff to the packing lines and restored it to 94% before promises broke.

When a delivery fails, trace the order backwards through the stages rather than blaming the courier; a warehouse delay may have used up the courier's buffer.

### Finding the bottleneck
Total elapsed time can mislead. A 48-hour delivery looks like the longest block, but if its SLA is 48 hours it is on target. The measure is the SLA gap:

$$\text{SLA gap} = \text{actual average time} - \text{SLA target}$$

Zero or below is healthy; positive is an overrun. The stage with the largest positive gap is the primary bottleneck, since upstream or downstream fixes will not clear the queue until it is solved.

**Worked example: a flash sale.** A fashion retailer finds order processing, picking, dispatch and delivery all on target (gap 0 h). Packing averages 8 hours against 5, a gap of +3 hours (a 60% overrun). Packing is the bottleneck, so temporary staff are added. Three months later packing is back at 5 hours, but delivery has crept to 50 hours against 48, a new gap of +2 hours. Bottlenecks are dynamic: fixing one reveals the next, so monitoring must be continuous. Instead of replacing the whole logistics network, the team splits delivery data by carrier: four regional carriers are within target, and one partner in one zone averages 56 hours against 48. Renegotiating and rerouting that single territory avoids a costly overhaul.

**Putting a price on delay.** To win approval for a fix, express the delay in money. A 2-hour overrun on 1,000 daily orders delays about $2/24 \times 1{,}000 \approx 83$ shipments a day. If 15% of delayed customers cancel repeat purchases and lifetime value is \$200, the cost is about $83 \times 15\% \times \$200 \approx \$2{,}500$ a day.

**Bridge.** Fulfilment speed depends on having the goods. That is a question of inventory.

## Part 2: Having the right stock
### How fast does inventory move?
Two ratios describe movement.

- **Sell-through** is the share of available stock sold in a window: stock 500 chargers, sell 375, and sell-through is $375/500 = 75\%$. It shows whether the buy matched demand.
- **Inventory turnover** is annual capital velocity:

$$\text{Turnover} = \frac{\text{COGS}}{\text{average inventory value}}$$

A furniture retailer with COGS of 50 lakh and average inventory of 10 lakh turns stock $50/10 = 5$ times a year, so the average sofa sits $365/5 = 73$ days. High turnover frees cash but risks stock-outs; low turnover traps cash and risks obsolescence. Health is a balance of velocity and availability.

Turnover ignores profit, so add GMROI = turnover × gross margin. Product A turns 10 times at a 10% margin: GMROI $10 \times 10\% = 1.0$. Product B turns only 4 times at 45%: $4 \times 45\% = 1.8$, which is 80% more profit per rupee invested. A slower line with a strong margin can beat a fast, thin one.

### Why blended averages mislead
A home décor retailer reports a comfortable 5.5 turnover. By category, seasonal decorative items turn 18 times while heavy furniture turns 0.8 times, sitting for over a year. An apparel seller's blended 11 hides T-shirts at 24 (stock-out risk), dresses at 8 and winter coats at 1.2 (trapped capital). Always segment by category before reviewing the aggregate. The decision flow: monthly sell-through, annual turnover by category, GMROI, then move capital from low-GMROI to high-GMROI lines.

### Fast and slow movers need different rules
Imagine restocking everything every two weeks. Phone chargers selling 50 a day run out within a week; speciality adaptors selling three a month fill the store room with frozen capital. Velocity differs, so cadence and batch size must too.

| Class | Pattern | Replenishment stance |
| --- | --- | --- |
| Fast movers | High volume, low variability | Frequent, automated, tightly tracked |
| Slow movers | Low volume, high variability | Smaller batches, lightweight control, markdown triggers; protect those that complete a line or carry high margin |

ABC analysis ranks items by cumulative sales value (Pareto): class A is about 80% of revenue from 20% of items and gets tight control; class B gets periodic review; class C gets lightweight controls.

Three quantities turn demand data into orders:

- **Reorder point:** the stock level that triggers an order, covering demand during the supplier's lead time plus safety stock.
- **Safety stock:** a buffer above lead-time demand that absorbs unexpected variation.
- **Economic order quantity:** the order size at the minimum of the total cost curve. Large batches cut shipping per unit but raise storage and tie up capital; tiny batches do the opposite.

**Worked example** (lead time 14 days). Chargers: lead-time demand is $50 \times 14 = 700$ units, and the reorder point is 731, leaving about 31 units of safety stock. The order quantity is 955 units, about every 19 days ($955/50$). Adaptors: order quantity 42 units, about once a year, at a reorder point of 4 units. Modern systems also scale the next order up if the last three weeks show rising demand and down if it cools.

### Stock-outs: counting the real cost
A stock-out is when inventory reaches zero and the item cannot be bought while customer demand continues. The stock-out rate is:

$$\text{Stock-out rate} = \frac{\text{days out of stock}}{\text{days observed}} \times 100\%$$

Ten days out in a 100-day window is 10%. This treats every day and product equally, which is its limit: a 5% rate on an item selling 1 a day is trivial, and on one selling 20 a day it is large. Weight by demand:

$$\text{Lost units} = \text{typical daily demand} \times \text{days out},\qquad \text{Lost revenue} = \text{lost units} \times \text{unit price}$$

Typical daily demand comes from point-of-sale history in the 4 to 8 weeks before the outage.

| | Best seller | Slow mover | Best seller, promo weekend |
| --- | --- | --- | --- |
| Daily demand | 20 | 1.5 | 25 |
| Days out | 3 | 10 | 4 |
| Lost units | 60 | 15 | 100 |
| Lost revenue | \$2,700 | \$450 | \$4,500 |

(The prices of \$45 and \$30 are implied by the totals.) The 3-day outage costs six times the 10-day one ($2{,}700 / 450$). A stock-out heatmap of daily status against baseline demand ranks alerts so best-seller outages flash red first. Customers also may switch brands for good, which lowers lifetime value.

### Forecasting to prevent stock-outs
Four root causes drive stock-outs: demand spikes, supplier delays, poor replenishment timing and forecast errors. Static averages fail because a sudden rise drains the shelf before the order arrives. A two-factor forecast multiplies the baseline by a seasonal factor. A stationery retailer sells 15 notebooks a day; back-to-school has a seasonal factor of 1.67, so the forecast is $15 \times 1.67 \approx 25$ a day. With a 7-day lead time:

| | Baseline | Peak season |
| --- | --- | --- |
| Daily demand | 15 | 25 |
| Reorder point (demand × lead time) | 105 | 175 |

If the retailer keeps a fixed point of 105 at the peak, the order triggers too late; the 7-day delivery lag runs stock to zero and the store loses two full days. In quiet months the same fixed line over-orders and wastes capital. Dynamic reorder points follow the seasonal forecast, rising at peaks and falling in troughs.

Because even good forecasts miss random swings, add safety stock. Daily demand follows a bell curve: the forecast covers the centre and safety stock covers the upper tail. Holding cost rises in a line as safety stock grows, stock-out cost falls, so total cost is U-shaped; its minimum marks the best safety stock. The audit checklist: review past stock-outs, identify seasonal patterns, calculate baseline reorder points, adjust for seasonal factors, add safety stock, automate triggers (sales feed a rolling average and seasonal index into a reorder calculator) and recalibrate as trends shift.

**Bridge.** Stock arrives and orders ship. Some goods come back.

## Part 3: When orders come back
### Is the return rate bad?
$$\text{Return rate} = \frac{\text{units returned}}{\text{units sold}} \times 100\%$$

A merchant selling 10,000 units with 2,400 returns has a 24% rate. Whether that is alarming depends on category: electronics typically 8% to 12%, home goods 12% to 16%, apparel and activewear 20% to 28%. At 24% an activewear brand is normal. But a single rate puts every item in one denominator. Drilling to product level, a unisex hoodie returns at 45% while other items are under 20%.

### Why items come back
Split returns by reason code. Of 2,400 returns: 50% wrong size or fit (so $50\% \times 24\% = 12\%$ of all sales), 25% not as described, 17% shipping damage and 8% changed mind. Each points to a different fix: size guides, better photos and colour descriptions, sturdier packaging. For the hoodie, 85% of returns are wrong size; its size chart had no body measurements, an information design failure and not a manufacturing defect. Adding exact chest and length measurements, body-model photos and fit notes cut its return rate from 38% to 24% in eight weeks. (The course gives 45% as the hoodie's rate when found and 38% as its pre-fix rate.) Free-text comments, read with natural language processing, add detail (for example "looks mustard, not gold" suggests an undertone guide). Bracketing, ordering several sizes to return most, can be served by seamless exchanges. In another case, 87 of 218 logged returns on diagnostic cables cited incompatibility, caused by pin specifications published three years earlier.

### Reducing returns with a tested fix
Treat returns as diagnostic data. A footwear brand with an 18% return rate coded every return: 60% wrong size, 15% fit, 15% damage, 10% changed mind. Impact score = frequency × cost per return ranks the causes; wrong size is the biggest lever. The pipeline: collect and code returns, rank by impact, design a matched fix, deploy to a treatment group, compare with a control group, scale up.

The brand built a fit-prediction tool using customers' purchase histories across other shoe brands, and ran it on its top 20 best-selling styles, keeping 20 comparable styles as control for two months. Treated styles fell from 18% to 12%: a reduction of $(18-12)/18 = 33\%$. The control stayed at 18%, so the tool, not seasons or marketing, caused the fall. Other matched fixes: augmented-reality try-on for scale and shape, real customer photos on diverse bodies (cut "not as described" returns by 20%), better packaging for damage. When one cause is fixed, the next becomes the priority, so this is a loop.

**Bridge.** The last part returns to the start of the order: paying for it.

## Part 4: Getting paid safely
### Success rate by payment method
Five methods dominate Indian e-commerce: UPI, cards, net banking, wallets and cash on delivery (COD). Each runs on different rails and fails differently. A grocery app's overall checkout conversion of 75% looks healthy, but one number hides a split. Per method:

$$\text{Success rate} = \frac{\text{successful transactions}}{\text{attempted}} \times 100\%$$

In a month of 100,000 attempts (UPI 40,000; cards 30,000; net banking 15,000; wallets 10,000; COD 5,000), UPI succeeds at 96% (38,400) and net banking at 78% (11,700). Net banking alone loses $15{,}000 - 11{,}700 = 3{,}300$ transactions a month.

Inside net banking's 22% failures: 60% are portal timeouts on the external bank redirect, 20% bank declines, 15% network errors and 5% other. The main cause is a clunky redirect, not fraud or low balances. Payment mix varies by region (tier-one cities: UPI over 60% of volume; tier-three: COD 63%), but net banking success stays 78% to 88% everywhere, so the problem is structural. The fix was an in-app OTP (one-time password) flow in place of the redirect: timeouts fell from 60% to 20% of failures and net banking success rose from 78% to 87%, recovering $9\% \times 15{,}000 = 1{,}350$ orders a month. On the back end, smart routing reads live success data across bank gateways and diverts traffic from a failing one in milliseconds.

### Fraud risk scores and three lanes
Common attacks: stolen card fraud, chargebacks (forced bank refunds with merchant penalties), friendly fraud (a genuine buyer falsely claims non-receipt) and COD abuse (fake orders refused on arrival). Three warning signals: billing and shipping address mismatch, unusual order patterns, and account age risk. No single flag proves fraud; context decides. An ₹80,000 order with mismatched addresses from a two-hour-old account is high risk; the same order from a two-year-old account at festival time is far lower.

Rather than yes/no rules, platforms weight signals (address match, order size ratio, account age, card velocity, location) into a 0 to 100 score:

| Score | Lane | Action |
| --- | --- | --- |
| Under 30 | Green | Instant approval; about 95% of volume |
| 30 to 70 | Yellow | Soft verification (one-time password) or human review |
| Over 70 | Red | Automatic block; catches 98% of fraud attempts |

A repeat customer ordering ₹45,000 before Diwali scores 35, passes an SMS check and is approved. A new account making five orders in an hour scores 88 and is blocked. An electronics retailer cut fraud from 2.5% to 1.2% with strict rules but blocked 2% of genuine holiday shoppers; weighting account age brought false positives to 0.3% with fraud kept low. Fraud adapts, so thresholds need regular review.

## How the pieces connect
```mermaid
flowchart LR
  A["Payment passes fraud check"] --> B["Order fulfilled within SLAs"]
  B --> C["Stock available"]
  C --> D["Delivered"]
  D --> E["Return reasons analysed"]
  E --> C
```

Payment success and fraud scoring let a good order in; SLAs and bottleneck analysis get it out; inventory metrics ensure stock exists; return reasons feed back into listings, packaging and stocking. In each part the method is the same: compare with a target, split the average, fix the cause, and test it.

## Common mistakes
- Blaming the courier without tracing back to earlier stages.
- Fixing the longest stage instead of the one with the largest positive SLA gap.
- Judging health by one blended turnover, or by turnover without margin.
- Using one reorder cycle for fast and slow movers.
- Ranking stock-outs by days instead of lost revenue.
- Keeping a single reorder point all year.
- Judging a return rate against the wrong category, or trusting an aggregate that hides one bad SKU.
- Crediting a fix for fewer returns without a control group.
- Reading an overall payment conversion as healthy; blaming fraud for a redirect timeout.
- Treating one fraud flag as proof.

## Quick recall
**Q: Packing has a 4-hour SLA and takes 14; trucks leave every 48 hours. What happens?**
A: The 10-hour delay becomes a 48-hour one; trace back to packing.

**Q: Which stage is the bottleneck?**
A: The one with the largest positive SLA gap (packing +3 h, not delivery at 48 on 48).

**Q: Turnover and days in stock for COGS 50 lakh, inventory 10 lakh?**
A: 5 times; 73 days.

**Q: Cost of a 3-day outage of a 20-a-day item at \$45?**
A: 60 units, \$2,700.

**Q: Reorder point for 25 a day, 7-day lead time?**
A: 175 units (105 at baseline demand of 15).

**Q: Fit tool takes treated styles from 18% to 12%, control stays 18%.**
A: 33% reduction, caused by the tool.

**Q: What do scores of 35 and 88 do?**
A: 35 goes to yellow (verify); 88 goes to red (block).

## One-line summary
Operations analytics means measuring each stage, stock level, return reason and payment method against a target, splitting averages to find the real leak, and proving each fix.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-T-O-C-K** (Operations, Fulfillment & Inventory)
- **S**afety stock and reorder point: reorder point = daily demand × lead time (plus safety stock); raise it for peak season.
- **T**urnover by category: split fast and slow movers so cash is not trapped in dead stock; add margin through GMROI.
- **O**verrun per stage: the SLA gap (actual − target) finds the bottleneck; OTS, STD and OTD track warehouse, transit and promise kept.
- **C**ontrol group and reason codes: code every return, rank by frequency × cost, and test the fix against a control.
- **K**eep lanes: green, yellow, red fraud lanes balance false declines against fraud loss.

### Catchy Acronyms & Visual Hooks

| Hook | Stands For | Quick Memory Rule |
| :--- | :--- | :--- |
| **O-T-S / S-T-D / O-T-D** | Order to ship, ship to delivery, on-time delivery | "Warehouse, courier, promise kept" |
| **R-O-P** | Reorder point | "Lead-time demand plus safety cushion" |
| **Gap rule** | Actual − SLA target | "Late against target, not long on the clock" |
| **3-lane fraud** | Approve, verify, block | "Green, yellow, red" |
