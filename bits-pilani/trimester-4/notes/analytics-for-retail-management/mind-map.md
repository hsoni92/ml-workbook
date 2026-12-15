# Analytics for Retail Management: Revision Mind Map

> One-page story of weeks 1 to 13. Weeks 1 to 7 explain how a retailer works; weeks 8 to 13 supply the numbers to check and improve it. Each week starts from a question the previous week left open.

## Course arc

```mermaid
flowchart TD
    W1["W1 What is retailing?<br/>ownership, format, channel, buyer"] --> W2["W2 Strategy<br/>diagnose, finance, location, technology, loyalty"]
    W2 --> W3["W3 Merchandise<br/>what to buy, how much, at what price"]
    W3 --> W4["W4 People<br/>org chart, hiring, training"]
    W4 --> W5["W5 Running the store<br/>space, stock, loss, returns"]
    W5 --> W6["W6 Communication<br/>image, promotion"]
    W6 --> W7["W7 Control<br/>plan, measure, audit"]
    W7 --> W8["W8 Data and Excel<br/>question, data, charts"]
    W8 --> W9["W9 Allocation<br/>baskets, RFM, response curves"]
    W9 --> W10["W10 Forecasting<br/>how much demand"]
    W10 --> W11["W11 Pricing<br/>best price, bundles, markdowns"]
    W11 --> W12["W12 Customers<br/>groups, lifetime value, churn"]
    W12 --> W13["W13 Valuation<br/>what the retailer is worth"]
```

| Week | Question it answers | One line |
| --- | --- | --- |
| 1 | What is retailing and who buys? | Ownership, format and channel shape the business; behaviour models explain the buyer |
| 2 | How should a retailer decide? | Diagnose, check the money, pick a location, wire the systems, keep customers |
| 3 | What goes on the shelf? | Buying cycle, dollar budget, stock measures, price |
| 4 | Who does the work? | Design tasks and jobs first, then hire, train, pay and supervise |
| 5 | How is the store run day to day? | Space, upkeep, stock protection, categories, reordering, returns |
| 6 | What do customers see? | Image built by atmosphere and promoted by four tools |
| 7 | Is it all working together? | One loop: plan, allocate, measure, adapt, audit, improve |
| 8 | How do we get reliable evidence? | Business question, transaction data, Excel charts |
| 9 | Where should limited effort and space go? | Basket lift, RFM targeting, response curves |
| 10 | How much will sell? | Forecast methods and honest error measurement |
| 11 | What price earns most? | Demand curve, Solver, bundles, skimming, markdowns |
| 12 | What is each customer worth? | Profiles, segments, lifetime value, risk, churn |
| 13 | What is the retailer worth? | Present value of customer cash; split spend between winning and keeping |

---

## Management half (weeks 1 to 7)

## Week 1: Introduction to retailing
*Question: what is retailing and who is the buyer?*
Retailing is selling goods and services to the end consumer. A retailer sits at the end of the supply chain and also sorts goods into the assortment customers want. How it is owned (independent, chain, franchise), what kind of store it runs (format) and how it reaches shoppers (store, online, mixed; the channel) define the business. The buyer comes last: needs become demand, outside and personal influences shape the choice, and decision models (routine to deliberate) describe how the purchase is made.
**Leads to:** week 2, how to choose a position among these options.

## Week 2: Retailing strategy
*Question: how does a retailer choose in a disciplined way?*
Start with where the business stands (SWOT: strengths, weaknesses, opportunities, threats; PESTLE: political, economic, social, technological, legal, environmental forces). Then test whether it can make money (the DuPont identity splits return into margin, asset use and leverage; profit is not cash; unit economics asks if one sale pays). Then choose where to trade (trading area, location versus site), what technology to run (unified commerce, which joins all channels into one view of stock and customer) and how to keep customers (loyalty, personalisation that respects privacy).
**Leads to:** week 3, turning the strategy into goods.

## Week 3: Merchandise and inventory
*Question: what to buy, how much, at what price?*
Merchandise is what a retailer buys to resell; inventory is what it holds. The note follows one chain: the buying organisation and eight-step buying cycle; moving and valuing stock; a dollar plan (open-to-buy is the budget still free to spend); control measures (inventory turnover is how many times stock sells per year, GMROI is gross margin earned per dollar of inventory, reorder point and economic order quantity say when and how much to reorder); and finally price, where cost meets what customers will pay.
**Leads to:** week 4, the people who run the store.

## Week 4: Human resources and managing the store
*Question: how are work and people organised so the strategy happens?*
Design the work before counting staff: list tasks, decide who performs them, group them into jobs, then draw the chart. The shape of the chart changes with scale (small independent, department store, chain, diversified group). Then comes the people cycle: recruit, select, train, compensate and supervise. Retail turnover is high by nature, so the cycle is built to cope with it.
**Leads to:** week 5, what those people manage inside the store.

## Week 5: Store management
*Question: what is actually managed once the doors open?*
Read it from the shell inward. The physical store (space, upkeep, energy), then protecting what is inside (inventory visibility, loss prevention or shrink, which means loss from theft and error, insurance, payments, outsourcing), then choosing and checking merchandise (category management, vendor scores), then keeping stock flowing: reordering forward and reverse logistics, which recovers value from returns.
**Leads to:** week 6, how the store speaks to customers.

## Week 6: Communicating with the customer
*Question: how does a retailer shape and communicate the impression customers form?*
Retail image is the impression customers hold; positioning is the one the retailer intends, and the gap between them matters. Atmosphere in the store and on the website builds image across touchpoints. Four promotion tools (advertising, public relations, personal selling, sales promotion) broadcast it. A five-stage promotion loop (objectives, budget, mix, implement, review) makes the spending measurable.
**Leads to:** week 7, checking that everything fits together.

## Week 7: Integrating and controlling retail strategy
*Question: do all the decisions work together, and how do we know?*
Planning is continuous. Test new ideas for fit (opportunity analysis, sales opportunity grid), spend at the level the strategy needs (productivity means the right amount, not the lowest), read several measures against standards (a performance gap is expected minus actual), rehearse futures (scenario analysis), and audit (horizontal scan, then vertical deep dive). Findings feed the next plan.
**Leads to:** week 8. The "measure" step now needs proper data and tools.

---

## Analytics half (weeks 8 to 13)

## Week 8: Introduction to retail analytics
*Question: how do we get trustworthy evidence from daily records?*
Analytics turns data into decisions. Four types: descriptive (what happened), diagnostic (why), predictive (what next), prescriptive (what to do). Begin with the business question, then the data: each transaction has five dimensions, and sources have blind spots. ETL (extract, transform, load) moves data into one clean store and quality cycles keep it reliable. Excel charts, pivot tables, histograms and Pareto charts then make patterns visible.
**Leads to:** week 9, using the data to prescribe.

## Week 9: Retail analytics and resource allocation
*Question: where should limited money, effort and space go?*
First, what sells together: market baskets, with support (how often items appear together), confidence and lift (whether together beats chance). Then who to target: RFM (recency, frequency, monetary value) scores and direct mail results. Then how effort becomes sales: a response curve shows diminishing returns (each extra unit earns less), and effort moves until the next unit earns the same everywhere, applied to sales calls and shelf space.
**Leads to:** week 10, since allocation needs a demand estimate.

## Week 10: Forecasting sales
*Question: how much will sell?*
A forecast is a reasoned estimate for a set period. Define the decision, read the history (level, trend, seasonality, noise), choose a method: regression (sales explained by price, advertising, promotion), moving average, exponential smoothing, or trend plus seasonality. Then measure error (its sign and size, through four metrics), test on unseen data and look for root causes.
**Leads to:** week 11, since demand can now be tied to price.

## Week 11: Retail pricing analytics
*Question: which price earns the most profit?*
Describe the demand curve and elasticity (how strongly units react to price). Price for profit, not revenue: profit forms an inverted U and Excel Solver finds the top; SolverTable repeats it across many products. One price still leaves value unclaimed, so use bundles, price skimming (high launch price, then cuts) and displays. Last, handle uncertainty and ageing stock: protection limits keep stock for later, higher-paying buyers, and markdowns clear what remains.
**Leads to:** week 12, from the price of a product to the value of the buyer.

## Week 12: Managing customer base and customer value
*Question: who are the customers and what is each worth?*
Profile customers, use conjoint analysis (which features they value) and K-means clustering (group similar customers). Then value them: customer lifetime value (CLV) is the discounted profit from one customer over the relationship, adjusted for loyalty. Monte Carlo simulation and Markov chains show the range of outcomes, and churn (customers leaving) with activity probability weights the value by who is still active.
**Leads to:** week 13, adding customer value up for the whole firm.

## Week 13: Retail valuation
*Question: what is the retailer worth, and how should it spend to grow?*
Value is the present value of future cash: cash is not profit, and stock ties cash up as working capital. A customer base is the asset: customers won minus lost each year, with loyalty the most sensitive lever, discounted into a market value. Spend is then split between winning and keeping customers using response curves, moving money until marginal returns are equal. The final part ties all 13 weeks to this value.

---

## Common threads
- Measure against a standard, then investigate gaps before fixing (weeks 7, 8, 10).
- Diminishing returns recur: promotion, effort, shelf space, spend (weeks 6, 9, 13).
- Profit is not the same as revenue or cash (weeks 2, 11, 13).
- Customers sit at the centre: buyer (1), loyalty (2), image (6), RFM (9), CLV (12), valuation (13).
