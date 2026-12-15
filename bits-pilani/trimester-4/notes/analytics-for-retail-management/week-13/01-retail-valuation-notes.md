# Week 13: Retail Valuation

> BITS Pilani study notes. For enrolled learners' personal study only.

## Where this fits

Two stores can have the same revenue and the same foot traffic today and still be worth very different amounts to an investor. This week explains why, and how a retailer should spend its marketing money to be worth as much as possible.

Week 12 showed how to profile customers, estimate what each is worth (customer lifetime value, CLV), judge the risk and score who is still active. Week 13 takes the same ingredients, namely customer counts, loyalty rate, acquisition cost and margin per customer, and adds up what they mean for the value of the whole retailer. It is also the last week of the course, so the final part ties the 13 weeks together.

The note follows one thread: a retailer is worth the present value of the cash it will generate. Part 1 asks where cash comes from and what stock does to it. Part 2 builds cash flow from customers. Part 3 asks how to split spending between winning and keeping customers. Part 4 shows how every earlier week feeds that value.

## What you will learn

- Explain why a retailer is valued on discounted future cash and not on revenue or accounting profit.
- Show how inventory and working capital change cash flow, and why one year can mislead.
- Project a customer base and turn it into revenue, free cash flow and net present value.
- Estimate how loyalty and acquisition rates respond to spending using a curve with a ceiling.
- Set up and read a spending optimisation that maximises net present value, and see why maximum spend is rarely best.
- Connect the topics of Weeks 1 to 12 to retail value.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Net present value (NPV) | Future cash flows discounted to today and added up | \$4.35 million |
| Discount rate | Cost of capital and risk; the rate used to shrink future cash | 10% |
| Working capital | Current operating assets (mainly inventory) minus current liabilities | Cash tied up in coats on racks |
| Depreciation | A non-cash deduction from profit; added back when finding cash | \$200,000 |
| Cash flow | Spendable cash after operations and the change in working capital | \$1,362,500 |
| Inventory turnover | How many times a year stock is sold | 8 turns against 3 |
| Stock-out | A product not available when the customer wants it | 10% of the time |
| Safety stock | Extra stock kept to avoid stock-outs, at the price of working capital | |
| Loyalty rate | Share of existing customers who keep buying | 70% |
| Churn | Customers who end the relationship; 1 minus loyalty rate | 30% |
| Acquisition cost | Spend needed to win each new customer | \$20 |
| Customer-based valuation | Business value built from projected customers and their cash flows | |
| S-curve | Slow start, fast growth, then saturation | Adoption of a new retailer |
| Diminishing returns | Each extra dollar of spend gains less | |
| Response ceiling | The highest rate that extra spend cannot pass | 92% loyalty |
| Marginal return | The gain from the next dollar of spend | |

## Part 1: Value is future cash, and stock ties it up

### From revenue to cash

Take two stores with identical annual revenue and foot traffic. Store A keeps every shelf packed with deep stock. Store B runs with little stock on hand. Both look equally successful, yet investors value them differently. The reason is that value is the net present value of all the cash the business will generate, and revenue is only the top line. What matters is what is left after costs and after the investment the operation needs.

Follow revenue down to spendable cash:

1. Revenue minus operating expenses minus depreciation gives before-tax profit.
2. Multiply by $(1 - \text{tax rate})$ to get after-tax profit (net income).
3. Add back depreciation, because it is a deduction that never left the bank.
4. Subtract any increase in working capital, because cash locked in stock on the shelves is cash not available.

$$\text{cash flow} = \text{after-tax profit} + \text{depreciation} - \text{increase in working capital}$$

Working capital is current operating assets minus current liabilities, and inventory is its main variable. Buy more stock to keep shelves full and working capital rises, so cash falls. Accounting profit ignores that locked cash and includes the non-cash deduction, so it is not what an investor can spend.

For a quick use of the formula, after-tax profit of \$1,162,500 plus \$200,000 of depreciation gives \$1,362,500 (with no change in working capital). We will meet these figures again in Part 2.

### Two stock policies

Inventory pulls in two directions. High stock raises availability, which supports sales and satisfied repeat customers. The same stock traps capital, which cuts cash and present value. The aim is the point where total enterprise value peaks. Compare two policies in the course example.

| Item | Conservative | Aggressive |
| --- | --- | --- |
| Working capital as % of revenue | 15% | 25% |
| Stock-outs | 10% | 2% |
| Year-2 working capital drain | \$60,000 | \$250,000 |
| Year-2 cash flow | \$940,000 | \$900,000 |
| Five-year NPV at 10% | \$5.2 million | \$5.5 million |

In year two the aggressive policy earns more profit (\$1.1 million on \$5 million of revenue) but its larger working capital drain leaves less cash, so on that single year the conservative policy looks better. (The course quotes \$900,000; \$1.1 million less \$250,000 would be \$850,000, so the course figure does not follow from the numbers shown.) Over five years, discounted at 10%, the order reverses: \$5.5 million against \$5.2 million. Better availability keeps customers and lifts growth, and that gain outweighs the cash tied up in stock. A one-year view would have picked the wrong policy.

The customers behind that growth follow a simple identity:

$$\text{ending customers} = \text{beginning} + \text{new} - \text{lost}$$

A store that starts with 10,000 customers, wins 2,000 and keeps 90% (loses 1,000) ends with $10{,}000 + 2{,}000 - 1{,}000 = 11{,}000$.

### Profit is not value

A common myth says higher accounting profit means higher value. A store earning \$2 million of profit with a heavy working capital drain gives less spendable cash than a store earning less with lean inventory. Inventory turnover is the lever. In the course example, two retailers have identical revenue of \$10 billion and profit of \$800 million. One turns inventory eight times a year, like Amazon in the example, and needs little working capital; department stores turn theirs three times. The faster turner frees cash and earns a higher valuation (the course does not rebuild the \$800 million figure).

Two extremes destroy value. Zero safety stock removes the working capital drain but causes frequent stock-outs and lost customers. Overstock guarantees availability but traps capital. The best policy lies between, and finding it takes four steps: project customer loyalty and acquisition, derive revenue and operating profit, quantify the working capital change under each policy, and discount the cash flows and choose the highest NPV.

That framework starts with a customer projection, so the next part shows how to build it.

## Part 2: Customers are the assets

### Equal revenue, different futures

Two stores each earn \$1 million of revenue and each wins 200 new customers a year. Store A keeps 80% of its customers each year and store B keeps 60%. Today they look the same. But B loses twice as many customers each year and has to work twice as hard to stay the same size. Over five years the course shows A's base growing to over 1,300 and B's shrinking and settling near 700, because revenue follows customer numbers. Their cash flows part company, and A is worth much more. (If a base wins $N$ new customers a year and loses a share $L$ of its customers, it settles near $N/L$: 200/0.20 = 1,000 for A and 200/0.40 = 500 for B. The quoted counts therefore rest on other starting numbers.)

A customer-based valuation turns that idea into five stages, and an error in the first carries through all the others:

1. Customers: beginning count, plus acquisition, minus churn.
2. Revenue: customers times average spend.
3. Operating profit: revenue minus variable costs (which scale with customers) and fixed costs.
4. Free cash flow: subtract tax, add back depreciation, subtract the change in working capital.
5. NPV: discount each cash flow and add them up.

### Worked example: an online retailer over three years

Inputs: 1,000 customers to start, 500 new customers a year, 70% loyalty, revenue \$100 per customer, variable cost \$40 per customer, fixed cost \$20,000, tax 30%, discount rate 10%.

**Year 1**
1. Lost: $0.30 \times 1{,}000 = 300$. Ending: $1{,}000 - 300 + 500 = 1{,}200$.
2. Revenue: $1{,}200 \times 100 = \$120{,}000$.
3. Costs: variable $1{,}200 \times 40 = 48{,}000$ and fixed $20{,}000$, leaving $120{,}000 - 48{,}000 - 20{,}000 = \$52{,}000$.
4. After 30% tax: $52{,}000 \times 0.70 = \$36{,}400$.

**Years 2 and 3.** The customer base follows the same rule: year 2 loses $0.30 \times 1{,}200 = 360$ and ends at $1{,}200 - 360 + 500 = 1{,}340$; year 3 loses $0.30 \times 1{,}340 = 402$ and ends at $1{,}438$. The course uses cash flows of \$39,520 and \$42,672. (Repeating the year-1 steps with the inputs unchanged would give \$42,280 and \$46,396, so the course must also change a cost or price; the course figures are used below.)

**Discounting at 10%**

| Year | Customers | Cash flow | Present value |
| --- | --- | --- | --- |
| 1 | 1,200 | \$36,400 | $36{,}400 / 1.10 = 33{,}091$ |
| 2 | 1,340 | \$39,520 | $39{,}520 / 1.10^2 = 32{,}661$ |
| 3 | 1,438 | \$42,672 | $42{,}672 / 1.10^3 = 32{,}059$ |
| Total | | | \$97,811 |

The three-year business value is \$97,811.

### Loyalty is the most sensitive lever

Change one input and watch the value move. Keep the same retailer but raise loyalty from 70% to 80%, using the rule $\text{end} = \text{loyalty} \times \text{beginning} + 500$. The five-year customer counts become:

| Year | 70% loyalty | 80% loyalty |
| --- | --- | --- |
| 1 | 1,200 | 1,300 |
| 2 | 1,340 | 1,540 |
| 3 | 1,438 | 1,732 |
| 4 | 1,507 | 1,886 |
| 5 | 1,555 | 2,009 |

(The course quotes about 1,300 and 1,550 and a rise of 37%; the rule above gives 1,555 and 2,009, a rise of 29%.) Higher loyalty needs real investment. Suppose a customer success programme costing \$50,000 a year is needed. It raises fixed overhead and cuts short-term profit at once. Does the larger base repay it? The course answer: five-year NPV is \$185,000 at 70% loyalty and \$245,000 at 80% after deducting the \$50,000 a year, a net gain of $245{,}000 - 185{,}000 = \$60{,}000$. Loyalty is therefore a driver of enterprise value, not only a marketing measure. This is the same point Week 12 made with the CLV multiplier, now carried into the value of the whole business.

### Market value from nine inputs

Extending this gives a general model: market value equals the present value of all future cash flows from the customer base. It needs nine inputs in three groups.

| Group | Inputs |
| --- | --- |
| Customer dynamics | 1. Starting customers and new customers per period; 2. churn and loyalty rates; 3. acquisition cost per new customer |
| Unit profit and friction | 4. Profit per customer (from order frequency and margin); 5. revenue growth; 6. cost escalation; 7. tax rate |
| Financial discipline | 8. Discount rate (cost of capital and risk); 9. explicit forecast period |

Each period: lost = $(1 - \text{loyalty}) \times \text{beginning}$; ending = beginning + new - lost; revenue = ending customers times revenue per customer; acquisition cost = new customers times cost each, which is deducted in the period it is spent. The model then subtracts operating costs and depreciation, applies tax, adds back depreciation, adjusts for working capital and discounts.

**Worked example: retailer A against retailer B.** Both start with 100,000 customers, acquire 10,000 and earn \$50 per customer with a \$20 acquisition cost. A keeps 75% and B keeps 85%.

1. A loses $0.25 \times 100{,}000 = 25{,}000$ and ends at $100{,}000 - 25{,}000 + 10{,}000 = 85{,}000$.
2. B loses $0.15 \times 100{,}000 = 15{,}000$ and ends at $95{,}000$, ahead by 10,000 customers although both acquired the same number.
3. For A, $85{,}000 \times 50 = \$4{,}250{,}000$ (the course calls this revenue).
4. Subtract variable costs \$1,700,000, fixed costs \$800,000 and depreciation \$200,000: before-tax profit is \$1,550,000.
5. At 25% tax: $1{,}550{,}000 \times 0.75 = \$1{,}162{,}500$.
6. Add back depreciation: cash flow is \$1,362,500.

The course figure leaves out the acquisition cost of $10{,}000 \times 20 = \$200{,}000$, although the method says to deduct it. Higher loyalty scales this cash flow over time, because a kept customer needs no acquisition spend, while replacing a lost one drains profit. This is the leaky-bucket effect: the course contrasts two retailers that both start with 100,000 customers and are valued at \$10 million and \$100 million, one acquiring heavily but losing heavily, the other acquiring less and keeping nearly everyone. (Its quoted figure of 2,000 losses would give 118,000 customers rather than the stated 120,000, so treat the numbers as illustrative.)

### Why future cash is discounted

Why not add up the cash flows directly? A dollar received later is worth less than a dollar today, because money today can be invested and future customer cash carries risk. The discount rate is the cost of capital and the required return; higher risk means a higher rate.

$$\text{PV} = \sum_{T} \frac{\text{cash flow}_T}{(1+r)^T}$$

Example at 10%: cash flows of \$1.5, \$1.8 and \$2.0 million.

1. Year 1: $1.5 / 1.10 = 1.36$ million.
2. Year 2: $1.8 / 1.10^2 = 1.49$ million.
3. Year 3: $2.0 / 1.10^3 = 1.50$ million.
4. Sum: about \$4.35 million, against \$5.3 million undiscounted, a reduction of about \$950,000.

Value is sensitive to its assumptions. A tornado chart (bars ordered by how far each input moves the value) shows the discount rate and the loyalty rate swing value the most; the course states a 2-point rise in the discount rate can cut value by about 20%. Three pitfalls follow. More customers do not always mean more value, because unprofitable customers burn capital. The loyalty rate is not the growth rate: growth combines loyalty with new acquisitions. And value is future discounted cash, not current profit. Customer growth is also not a straight line. Adoption follows an S-curve (slow start, fast growth, then saturation), and a linear projection overvalues a business as its market matures.

The model now tells us what customer behaviour is worth. The remaining question is how much to spend to change that behaviour.

## Part 3: How to split spend between winning and keeping customers

### The economics

A customer base grows through two activities. Acquisition turns prospects into first-time buyers using advertising, promotions and outreach. Loyalty spending keeps existing customers through service, loyalty schemes and personalised offers. Three measures track them: the acquisition rate (share of prospects converted in a period), the loyalty rate and churn. The balance equation from Part 1 applies: a base of 5,000 that wins 1,200 and loses 800 ends at $5{,}000 + 1{,}200 - 800 = 5{,}400$, a net gain of 400. Growth depends equally on winning and on not losing, and both cost money now and pay back over several years.

Spending on either is justified only where the extra gross profit exceeds the extra cost. Chasing head counts or the highest loyalty rate at any price destroys value, since new customers may never earn back their cost and lavish perks may go to price-sensitive, low-value shoppers.

Five circumstances shape the right mix: customer profitability (valuable segments justify more), market potential (large untapped pools favour acquisition), relationship health (satisfied customers favour keeping), expenditure effectiveness (the response to each extra dollar) and competitive intensity (rivals and low switching costs force defence). Four realities limit it: diminishing returns, response ceilings, opportunity cost (a dollar spent on one side cannot fund the other) and a multi-year horizon. A disciplined budget follows four steps: understand customer response to spend, estimate customer value, compare spending alternatives and move money until marginal returns are equal across them.

To use the first step we need a model of how customers respond to spend.

### Response curves

If doubling spend doubled the result, the answer would be simple. It does not. In the course example, raising loyalty spend from \$50 to \$100 moves loyalty from 75% to 82%, a seven-point gain for \$50 more. Each added dollar buys less than the last, and loyalty would flatten near a fixed ceiling such as 90% rather than reach 100%. Think of filling a bathtub: it fills fast at first, then needs care, and never goes past the rim. Markets behave this way because audiences differ: an easy-to-reach group converts cheaply, a moderately responsive group needs more effort, and an unreachable group never converts. Early spend captures the first group, later spend reaches the second, and once only the third remains, extra dollars win nobody. Acquisition and loyalty each have their own curve; in the course illustration \$20,000 more on keeping customers might save 50, while the same money on acquisition might win ten.

The curve is modelled with an exponential:

$$\text{rate} = \text{ceiling} \times \left(1 - e^{-k \times \text{spend}}\right)$$

The responsiveness parameter $k$ sets how fast the rate approaches the ceiling: high $k$ reaches it at low spend, low $k$ needs more. Given today's spend and rate, solve for $k$:

$$k = \frac{-\ln\left(1 - \text{rate}/\text{ceiling}\right)}{\text{spend}}$$

**Worked example: a SaaS company.** It spends \$120 per customer a year, has 85% loyalty and a ceiling of 92%.

1. Ratio: $0.85 / 0.92 = 0.9239$.
2. One minus the ratio: $1 - 0.9239 = 0.0761$.
3. Natural log: $\ln(0.0761) = -2.576$.
4. $k = 2.576 / 120 = 0.0215$.

Now predict the rate at \$180.

5. $k \times \text{spend} = 0.0215 \times 180 = 3.87$.
6. $e^{-3.87} = 0.0209$.
7. Rate $= 0.92 \times (1 - 0.0209) = 90.1\%$.

A 50% rise in spend, from \$120 to \$180, adds only $90.1 - 85.0 = 5.1$ points. The same form applies to acquisition, with its own $k$ estimated from the current acquisition rate and spend per prospect. In a spreadsheet, enter current spend, current rate and ceiling, compute $k$, build a table of predicted rates at other spends and pick the spend that maximises profit. Two rules apply: linear models are dangerous because they predict rates above 100%, and $k$ and ceilings change as competitors and products change, so re-estimate them regularly.

### The optimisation model

With response curves in hand, put acquisition and loyalty together. Think of the market as a reservoir of prospects. Acquisition spend is an inflow pipe that turns prospects into customers; loyalty spend is a barrier against outflow (churn). The goal is not the biggest customer count but the highest NPV of profit after spending, because fewer profitable customers beat a large unprofitable base.

Baseline: 50,000 prospects in the market, 5,000 active customers, \$50 profit per customer a year before marketing, 10% discount rate. In each period:

| Quantity | Formula |
| --- | --- |
| Prospects not yet customers | Market size - beginning customers |
| New customers | Acquisition rate $\times$ those prospects |
| Kept customers | Loyalty rate $\times$ beginning customers |
| Ending customers | New + kept (this starts the next period) |
| Average customers | (Beginning + ending) / 2 |
| Net profit | Average customers $\times$ \$50 - acquisition cost - loyalty cost |
| Acquisition cost | Spend per prospect $\times$ beginning prospects |
| Loyalty cost | Spend per customer $\times$ beginning customers |

The average is used because customers enter and leave through the year, so neither the beginning nor the ending count gives a fair revenue base.

**Worked example: two plans over two years.** Plan one spends \$10 per prospect (5% acquisition rate) and \$5 per customer on loyalty (80% loyalty).

Year 1:
1. Prospects: $50{,}000 - 5{,}000 = 45{,}000$. New: $0.05 \times 45{,}000 = 2{,}250$.
2. Kept: $0.80 \times 5{,}000 = 4{,}000$. Ending: $2{,}250 + 4{,}000 = 6{,}250$.
3. Average: $(5{,}000 + 6{,}250)/2 = 5{,}625$. Gross profit: $5{,}625 \times 50 = 281{,}250$.
4. Acquisition cost: $10 \times 45{,}000 = 450{,}000$. Loyalty cost: $5 \times 5{,}000 = 25{,}000$.
5. Net profit: $281{,}250 - 450{,}000 - 25{,}000 = -\$193{,}750$.

Year 2 (from 6,250 customers): prospects 43,750; new 2,187.5; kept $0.8 \times 6{,}250 = 5{,}000$; ending 7,187.5; average 6,718.75; gross 335,937.5; acquisition cost 437,500; loyalty cost 31,250; net profit about -\$132,813.

NPV: $-193{,}750 / 1.10 + (-132{,}813) / 1.10^2 \approx -176{,}136 - 109{,}762 = -\$285{,}900$, which the course rounds to about -\$285,000.

Plan two triples loyalty spend to \$15 per customer and lifts loyalty to 95% (the course says "double"; \$5 to \$15 is triple). Year 1: kept $0.95 \times 5{,}000 = 4{,}750$; ending 7,000; average 6,000; gross \$300,000; loyalty cost $15 \times 5{,}000 = 75{,}000$; net profit $300{,}000 - 450{,}000 - 75{,}000 = -\$225{,}000$. Year 2 (7,000 customers): prospects 43,000, new 2,150, kept 6,650, ending 8,800, average 7,900, gross 395,000, costs 430,000 and 105,000, net profit -\$140,000. NPV $\approx -204{,}545 - 115{,}702 = -\$320{,}200$, about -\$320,000.

Plan two has the higher loyalty rate and the worse NPV. A \$50 profit per customer cannot pay for the extra spend; this is the marginal return falling below marginal cost.

Neither plan is good. Solver in Excel searches for a better one: the objective is total NPV (maximise), the decision variables are the acquisition and loyalty spend in each period and the constraints are budget ceilings and minimum loyalty rates. In the illustration Solver cuts acquisition to \$3 per prospect and sets loyalty spend near \$6, which makes NPV positive (the course does not give the value or the curves behind it). The best plan is rarely maximum spend on either side. Using the optimiser follows a framework: estimate response curves and unit profit from transaction logs, test sensitivity to discount rates, margins and market conditions, and re-optimise as conditions change.

```mermaid
flowchart LR
  P[Prospects] -->|acquisition spend| A[Active customers]
  A -->|churn| L[Lost]
  A -->|loyalty spend| A
  A --> PROF[Profit and NPV]
```

## Part 4: How the whole course ties together

A retailer's value is discounted future cash, and that cash comes from customers who buy goods in stores or online at prices that earn a margin. Every week of the course supports one link in that chain. The links below show how the weeks connect; the grouping is a summary, not extra theory.

| Stage of the value chain | Weeks | What they contribute |
| --- | --- | --- |
| Know the business and its strategy | 1, 2, 7 | Retail formats and consumer behaviour (Week 1); strategy, financial ratios and location (Week 2); keeping strategy aligned and measured with audits and KPIs (Week 7). These set what the margin and asset base can be. |
| Run the stock and the store | 3, 4, 5 | Merchandise, inventory turns and shrink (Week 3) set working capital and availability, the Part 1 trade-off. People and store operations (Weeks 4 and 5) decide service and the customer experience that drive loyalty. |
| Reach the customer | 6 | Image and promotion mix (Week 6) are what acquisition and loyalty spend buy. |
| Measure and decide with data | 8, 9, 10, 11 | Excel analytics and KPIs (Week 8); allocating effort and space by marginal return (Week 9); sales forecasts (Week 10) for the customer and revenue projection; pricing analytics (Week 11) for the margin per customer. |
| Understand customers and their worth | 12 | Profiles, segments, CLV, simulation and churn: the customer counts, loyalty rates and profit per customer used this week. |
| Add it up | 13 | Cash flow, NPV and the best split of spend. |

Three ideas run through all of it. Value is future cash, so every decision is judged by its effect on discounted cash flow. Customers are the assets, so loyalty, acquisition and margin per customer become cash flows. And the best allocation equalises marginal returns, the same principle as Week 9's effort and space allocation, applied here to acquisition and loyalty budgets.

```mermaid
flowchart LR
  ST[Strategy and stores<br/>Weeks 1 to 7] --> DA[Data and decisions<br/>Weeks 8 to 11]
  DA --> CV[Customer value<br/>Week 12]
  CV --> RV[Retail value<br/>Week 13]
  RV -->|"where to spend next"| ST
```

## How the pieces connect

Part 1 showed that value is discounted cash and that stock changes cash. Part 2 showed that cash flows come from a projected customer base, so loyalty and acquisition cost are valuation inputs. Part 3 asked how spending changes those inputs and found that curves flatten, so the best split equalises marginal returns and maximises NPV. Part 4 placed each earlier week inside that chain.

## Common mistakes

- Treating revenue or accounting profit as value instead of discounted free cash flow.
- Judging an inventory policy on one year when five-year discounting reverses it.
- Valuing a store on today's revenue and ignoring churn and acquisition.
- Adding undiscounted cash flows.
- Treating more customers as more value, or the loyalty rate as the growth rate.
- Projecting growth in a straight line and ignoring the S-curve.
- Using a linear response model that predicts rates above 100%.
- Maximising customer count or loyalty rate at any price; Solver maximises NPV, not volume.
- Fixing $k$ and ceilings once and never re-estimating them.

## Quick recall

**Q: What is the cash flow formula?** After-tax profit + depreciation - increase in working capital.

**Q: Why can the aggressive stock policy win?** Better availability keeps customers and lifts growth; over five years that outweighs the cash tied up (\$5.5 million against \$5.2 million).

**Q: What are the five stages of customer-based valuation?** Customers, revenue, operating profit, free cash flow, NPV.

**Q: What is the present value of \$1.8 million in year 2 at 10%?** $1.8 / 1.10^2 \approx \$1.49$ million.

**Q: What is $k$ for \$120 spend, 85% rate, 92% ceiling?** About 0.0215.

**Q: What does Solver maximise?** Total NPV of profit under the budget limits.

The Internal Rate of Return is named as a topic in the course outline but is not worked in any of the module's videos.

## One-line summary

A retailer is worth the present value of the cash its customers generate, so project the customer base, count the cash tied up in stock, and split spend between winning and keeping customers until marginal returns are equal.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **V-A-L-U-E**
- **V**alue is future cash: after-tax profit + depreciation - increase in working capital, discounted to today.
- **A**ssets are customers: project beginning + new - lost, then revenue, profit, free cash flow, NPV.
- **L**oyalty is the biggest lever: 70% to 80% added \$60,000 of NPV after a \$50,000-a-year programme.
- **U**se response curves: rate = ceiling $\times (1 - e^{-k \cdot \text{spend}})$.
- **E**qualise marginal returns: Solver maximises NPV; maximum spend is rarely best.

### Catchy hooks

| Concept | Hook | Quick meaning |
| --- | --- | --- |
| Cash flow | Profit, add back, subtract stock | Depreciation is added back; extra working capital is deducted |
| Nine inputs | Dynamics, unit profit, discipline | Customers and cost (3); profit, growth, cost escalation, tax (4); discount rate and horizon (2) |
| Stock | Not too thin, not too fat | Zero safety stock loses customers; overstock traps cash |
| Response | Bathtub | Fills fast, never passes the rim |
| Budget split | Equal bang per last dollar | Move spend until the marginal return is the same on both sides |
