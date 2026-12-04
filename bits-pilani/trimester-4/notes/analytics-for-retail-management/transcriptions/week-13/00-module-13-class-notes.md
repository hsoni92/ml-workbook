# Module 13: Retail Valuation

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
GETTING ORIENTED
How to use these notes
Key terms and formulas at a glance
- **Part A.** Lesson 1 · Determining the Value of a Retailer
  - **1.** How investors value product availability and inventory management
  - **2.** Using customer value to value a business
  - **3.** Using customer value to estimate a retailer's market value
- **Part B.** Lesson 2 · Optimising Customer Acquisition and Loyalty Spending
  - **4.** Customer acquisition and loyalty: economics and trade-offs
  - **5.** Modelling the relationship between spending and customer response
  - **6.** A basic model for optimising acquisition and loyalty spending
CONSOLID AT ION
Module summary, by learning objective
Concept map, glossary and self-check
This module describes how investors value a retail business and the role of customers in it. It also gives an idea
of how to increase business value by optimising spending between winning new customers and keeping existing
ones.
The Introduction names seven topics: valuing the retail business from future cash flows, connecting inventory and
working capital to financial value, estimating value with net present value and the internal rate of return, modelling
customer acquisition and loyalty paths, understanding spending response curves, optimising acquisition and
loyalty spending and using Excel Solver for data-backed spending decisions. It lists seven outcomes: to explain
how a retailer can be valued from expected future cash flows, to see how inventory and working capital affect net
cash flows, to calculate business value with net present value and the internal rate of return, to model acquisition
and loyalty rates against marketing spend, to project a customer base under different investment scenarios, to
analyse response curves with their ceilings and diminishing returns and to judge spending allocations by the net
present value of profits. The internal rate of return is named in the Introduction but is not worked in any of the
videos. The COD gives two module objectives, used below. The Module Summary closes with five principles:
availability and inventory set working capital and cash flows, customer value is linked to future revenue, profit and
cash flow, value is the net present value of those cash flows, balanced acquisition and loyalty efforts drive the
customer base and valuation must put long-term future value above raw customer counts.
Learning Objectives
By the end of this module, you will be able to:
  - **1.** Understand how a retail business is valued.
  - **2.** Explain how expenditure should be made between acquiring new customers and keeping existing ones.
Three Ideas the Module Keeps Returning To
IDEA 1 IDEA 2 IDEA 3
Value Is Future Cash                     Customers Are the Assets                Spend Until Returns Equalise
Discounted cash, not revenue or           Customer numbers, loyalty and cost turn   Response curves flatten, so the best
accounting profit, sets what a retailer is     into cash flows and a present value.    split is rarely maximum spend on one
worth.                                                                                   side.
Topic Map
Topic        What it covers                                                                                  Lesson       Serves
  - **1.** Profit to cash; working capital; two stock policies; turnover; the myth of accounting           1            LO 1
profit
  - **2.** Two stores with equal revenue; the five-stage model; a three-year valuation; loyalty as         1            LO 1
the most sensitive lever
  - **3.** The nine inputs; the customer mechanics; two retailers; present value; sensitivity,             1            LO 1
pitfalls and the S-curve
  - **4.** Acquisition and loyalty; the balance equation; five circumstances; four realities; a four-      2            LO 2
step decision
  - **5.** Diminishing returns and ceilings; the exponential model; estimating k; a worked                 2            LO 2
example
  - **6.** The customer transition model; the NPV objective; Solver; two spending plans; the               2            LO 1, 2
decision framework
Beyond the Videos
Activity                              What it involves                                                                Time
Practice quizzes                      A short quiz after each lesson video                                            2–5 mins
each
Reading 1 (Lesson 1)                  How To Value a Retail Business: 11 Key Tips                                     10–15 mins
Reading 2 (Lesson 2)                  E-retail factors for customer activation and loyalty: an empirical study        10–12 mins
from Indian e-commerce customers
Excel examples                        Examples discussed live in class for inventory valuation, the customer-         —
based market value and the spending models; the customer-value and the
optimisation demonstrations are still to be shared
Experiential learning lab             To be confirmed                                                                 —
Discussion prompt                     Open-ended peer discussion                                                      10–15 mins
Staff graded assignment               Take-home, based on Weeks 1 to 10; two weeks                                    90–120 mins
(estimated)
Live session                          Name to be confirmed                                                            60 mins
Signature project                     VastraBazaar Analytics Dashboard: a portfolio artefact, cumulative over         —
Weeks 6 to 10
Final exam                            Proctored exam, under the integrity framework                                   To be
confirmed
Key Terms and Formulas at a Glance
Working capital                                                          Cash flow
Current assets less current liabilities.                                 Profit plus depreciation less working capital.
Inventory turnover                                                       Net present value
How often stock is sold in a year.                                       Discounted sum of future cash flows.
Customer-based valuation                                                 Loyalty rate
Value from projected customers.                                          Share of customers who stay.
Churn                                                                    Acquisition cost
Customers who end the relationship.                                      Spend to win each new customer.
Discount rate                                                            S-curve
Cost of capital and risk.                                                Slow start, fast growth, saturation.
Customer lifetime value                                                  Response ceiling
Total expected profit from a customer.                                   The rate extra spend cannot pass.
Diminishing returns                                                      Marginal return
Each extra dollar gains less.                                            Gain from the next dollar.
The Formulas Worth Memorising
Result                           Formula                                                      Worked instance
Cash flow                        after-tax profit + depreciation − increase in working        1,162,500 + 200,000 = 1,362,500 (no
capital                                                      working capital change given)
Ending customers                 beginning + new − lost                                       5,000 + 1,200 − 800 = 5,400
Customers lost                   (1 − loyalty rate) × beginning                               0.25 × 100,000 = 25,000
Present value                    Σ cash flowT ÷ (1 + r)T                                      1.8 ÷ 1.102 = 1.49 million
Acquisition cost                 spend per prospect × beginning prospects                     $10 × 45,000 = $450,000
Average customers                (beginning + ending) ÷ 2                                     (5,000 + 6,250) ÷ 2 = 5,625
Net annual profit                average customers × profit − acquisition cost −              281,250 − 450,000 − 25,000 = −193,750
loyalty cost
Response curve                   ceiling × (1 − e−k × spend)                                  0.92 × (1 − e−0.0215 × 180) = 90.1%
Responsiveness k                 −ln(1 − rate ÷ ceiling) ÷ spend                              2.576 ÷ 120 = 0.0215
$97,811                              $60,000                            90.1%                              −$285,000
three-year value of the              net value added by raising         predicted loyalty rate when        two-year NPV of the first
online retailer in the               loyalty from 70% to 80%            spend rises from $120 to           spending plan in the
example                                                                 $180                               example

## Inventory and Value

### Part A: Lesson 1 · Determining the Value of a Retailer
How Investors Value Product Availability and Inventory
Management
*Topic 1 of 6 · Serves learning objective 1*
IN ONE LINE
A retailer is worth the net present value of its future cash, and every dollar of stock on the shelf is cash locked
up, so the best inventory policy balances product availability against capital tied up.

### Why This Matters
In a retailer's flagship store, heavy winter coats crowd the display racks, holding hundreds of thousands of dollars
in tied-up working capital, while customer demand for sold-out trail running shoes goes unmet. The two staff
must balance product availability against the capital locked on the shelves to protect future cash flows. The
contrast between cash trapped in coats and unmet demand for performance footwear exposes a weakness in
valuation. Imagine two stores with identical annual revenue and identical foot traffic. Store A keeps every shelf
packed with deep stock. Store B runs with minimal stock on hand. To an untrained observer both look equally
successful, yet equity investors value them very differently. Why does inventory strategy change value? At its core,
business valuation measures the net present value of all the cash a business will generate in the future. Revenue
is simply the top-line cash coming through the door; value depends on what is left after paying expenses and the
investments the operation needs. This framework turns abstract accounting profit into tangible, discounted
shareholder wealth.
> *FROM REVENUE TO CASH, AND TWO INVENTORY POLICIES*
From revenue to spendable cash                                                   Two inventory policies, year two and five years
revenue                                                                                                                                              Conservative                      Aggressive
Working capital, % of revenue                 15%                               25%
− operating expenses − depreciation
Stock-outs                                    10%                               2%
= before-tax profit
Working capital drain, year 2                 $60,000                           $250,000
× (1 − tax rate)
= after-tax profit (net income)
Cash flow, year 2                             $940,000                          $900,000
+ depreciation                                                                                         Five-year NPV at 10%                          $5.2 million                      $5.5 million
a non-cash deduction: add it back
the aggressive policy earns more profit in year two ($1.1 million on $5
− increase in working capital                                                                                          million of revenue) but its cash flow is lower, so it looks worse at first
cash locked in stock on the shelves
over five years discounting reverses the view: better availability keeps
= cash flow                                                                                                          customers and lifts growth, which outweighs the working capital penalty
the spendable cash that valuation discounts
working capital = current operating assets − current liabilities; inventory is                  the video's $900,000 does not equal $1.1 million less $250,000, which is
$850,000; the conservative profit is not given (QA note)
its main variable, so more stock means a larger working capital and less cash
accounting profit is not cash: it ignores capital tied up in unsold stock                    the customer base identity: ending = beginning + acquired − lost; 10,000 +
and includes non-cash deductions such as depreciation                                            2,000 − 1,000 (10% lost) = 11,000 active customers
cash flow = after-tax profit + depreciation − increase in working capital
*Figure 1.1 The profit-to-cash chain, the two policies, the 15% and 25%, the 10% and 2%, the $60,000 and $250,000, the $940,000 and $900,000 and*
the $5.2 million and $5.5 million are the video's; the 11,000 recomputes.

## Inventory and Value

### The Core Tension
Inventory is product sitting on the shelves before a customer buys it. Buying it needs cash up front, which locks
funds into working capital. Higher inventory makes sure products are in stock, but it leaves less liquid cash for
shareholders today. Stock decisions therefore decide financial liquidity. Picture a balanced pipeline. On one side,
high inventory raises availability, which drives sales and keeps satisfied customers. On the other side, the same
inventory traps capital, which drains net cash flow and lowers present value. The goal is the point where total
enterprise value peaks.

### From Revenue to Cash Flow
Trace how operating revenue turns into cash. Start with revenue and subtract operating costs and non-cash
depreciation: this gives before-tax profit, which equals revenue minus operating expenses minus depreciation and
isolates pure operating performance. Tax takes a direct slice: multiplying before-tax profit by one minus the
corporate tax rate gives after-tax profit, the official net income. But accounting profit is not spendable cash. It
ignores capital tied up in unsold stock and includes non-cash deductions such as depreciation. Working capital is
current operating assets minus current liabilities, and inventory is the main variable among the current assets.
When a retailer builds up stock to keep availability high, working capital rises, and any rise in working capital is
cash pulled out of the bank and locked on the shelves. To get net cash flow we add back depreciation to after-tax
profit, because depreciation never leaves the bank as cash, and then subtract the increase in working capital: cash
flow = after-tax profit + depreciation − increase in working capital. This isolates the cash that can really be spent.

### Customers and Two Inventory Strategies
Customer loyalty drives retail performance directly. The customers at the end of a period equal those at the start
plus new customers less those lost to churn. If a store starts with 10,000 customers, acquires 2,000 and keeps
90%, it ends with 11,000 active customers, which expands baseline revenue. Now compare two inventory
strategies. The conservative strategy holds working capital at 15% of revenue and risks 10% stock-outs. The
aggressive strategy holds working capital at 25% and cuts stock-outs to 2%; it has a heavier working capital drain,
but better availability keeps customers and speeds up top-line growth. In year two the aggressive strategy earns
$5 million of revenue and $1.1 million of profit, but has a $250,000 working capital drain and so a cash flow of
$900,000 (the video's figure; $1.1 million less $250,000 is $850,000). The conservative strategy earns less profit,
but its small $60,000 drain gives a cash flow of $940,000. On that single year the conservative strategy looks
better. Discounting five years of cash flows at 10% reverses the view: the aggressive strategy has a net present
value of $5.5 million against $5.2 million for the conservative one. The higher revenue growth from better
availability ends up outweighing the working capital penalty and so maximises enterprise value.

### A Myth and the Role of Turnover
A dangerous retail myth says that higher accounting profit automatically creates higher business value. In reality
investors value cash generation, not paper profit. A store earning $2 million of profit with a heavy working capital
drain provides less spendable cash than a store earning less profit with very lean inventory. Working capital is not
fixed: inventory turnover gives strategic leverage. Take two competing retailers with identical revenues of $10
billion and net profits of $800 million. Amazon, the video's example, turns its inventory eight times a year and
needs little working capital; department stores turn theirs three times. The video says Amazon frees $800 million
more cash and so earns a higher valuation (the figure is not rebuilt). Strategic inventory optimisation avoids two
value-destroying extremes. Zero safety stock removes the working capital drain but causes frequent stock-outs,
which destroy customer loyalty and future revenue. Excess overstock guarantees availability but traps large
amounts of capital. Maximum net present value lies at the balance point between the risk of stock-outs and the
cost of capital.

## Inventory and Value
> *THE TRADE-OFF, TURNOVER AND A FRAMEWORK*
The inventory and cash trade-off                                                          Turnover, the extremes and a framework
Same $10 billion revenue, $800 million profit                              Turns a year
High inventory                                             But it traps capital
goods always in stock:                                       cash locked on shelves:   Amazon (the video's example)                                               8
more sales, satisfied                                        less spendable cash,
Department stores                                                          3
customers, repeat buying                                        lower present value
faster turnover needs less working capital: the video says Amazon frees $800
million more cash and so earns a higher valuation (not rebuilt)
the goal is the point where total enterprise value peaks: two stores
with identical revenue and traffic can be worth very different amounts                          Zero safety stock                                          Overstock
no working capital drain                               availability guaranteed
valuation is the net present value of all future cash, not top-line
but frequent stock-outs,                                 but massive capital
revenue: value depends on what is left after expenses and working capital
lost customers                                            tied up
1 project customer loyalty and acquisition
A dangerous myth
higher accounting profit does not mean higher value: a store with
2 derive revenue and operating profit
$2 million of profit and a heavy working capital drain gives less
spendable cash than a lower-profit store with lean inventory
3 quantify working capital under each stock policy
4 discount the cash flows; choose the highest NPV
*Figure 1.2 The two sides of the pipeline, the myth, the eight and three turns, the $10 billion and $800 million, the two extremes and the four steps are*
the video's.

### A Four-Step Framework
Retail executives follow a systematic framework. First, project customer loyalty and acquisition. Second, derive
revenue and operating profit. Third, quantify the changes in working capital under each candidate inventory policy.
Fourth, calculate the discounted cash flows and choose the inventory strategy that maximises net present value.
◈ KEY IDEA
Retail valuation reflects future liquid cash and not reported revenue. Unsold stock locks up vital capital, depreciation
is added back to profit, expanding inventory drains working capital and cuts spendable cash and higher availability
protects customer loyalty and future revenue; discounting the annual cash flows shows which policy maximises net
present value.
⚠ COMMON PITFALL
Believing higher accounting profit means higher value, or judging an inventory policy on one year when discounting
five years reverses it.
◎ EXAM POINTER
Project customers, derive revenue and profit, quantify the working capital change for each policy, discount the cash
flows and pick the highest net present value.
◍ IN PRACTICE
The aggressive policy looked worse in year two ($900,000 against $940,000) but won over five years ($5.5 million
against $5.2 million).

## Inventory and Value
QUICK RECAP · TOPIC 1
Value is the net present value of future cash, not revenue or accounting profit.
Cash flow = after-tax profit + depreciation − increase in working capital; stock is the main working capital item.
Ending customers = beginning + new − lost: 10,000 + 2,000 − 1,000 = 11,000.
Aggressive stock (25% working capital, 2% stock-outs) beats conservative (15%, 10%) on five-year NPV: $5.5 million
against $5.2 million.
Avoid zero safety stock and overstock; faster turnover (eight against three) frees cash.

### 2       Using Customer Value to Value a Business
*Topic 2 of 6 · Serves Learning Objective 1*
IN ONE LINE
A customer-based model projects customer numbers first, then revenue, profit and free cash flow, and
discounts them, showing that equal revenue today can hide very different values and that customer loyalty is
the most sensitive lever.

### Why This Matters
Promo codes bring a rush of shoppers to a retailer's tills and a brief spike in seasonal revenue. But operating data
show that 90% of these new shoppers never return for a second purchase. The two staff see that long-term
business value depends on building a recurring customer base and not on temporary store traffic. Updated cash
flow projections that reflect the low repeat revenue show that the flash sale strategy creates only small, short-
lived enterprise value. Imagine two stores that look the same on paper today. Both earn exactly $1 million of
annual revenue, and traditional financial measures treat them as equals because conventional balance sheets
capture only current performance. This hides how their customer bases are behaving. Both stores acquire 200
new customers every year, but store A keeps 80% of its existing customers each year while store B keeps only
60%. Store B loses twice as many customers every year and has to work twice as hard just to keep its size.
> *TWOSTORESANDTHEFIVE - S TA GEPIPELINE*
Identical today, worlds apart tomorrow                                                           A five-stage customer-based valuation
Store A Store B1 customers
beginning volume, acquisition and churn
$1 million revenue                                            $1 million revenue
200 new customers a year                                      200 new customers a year
keeps 80% each year                                         keeps only 60% each year    2 revenue
customers × average spend each
3 operating profit
video: over five years A grows to over 1,300 customers while B shrinks
revenue − variable costs (scale with customers) − fixed costs
and settles near 700, because revenue follows customer numbers
B loses twice as many customers a year and works twice as hard just to                4 free cash flow
stand still: cash flows decouple, so A is worth far more today
− tax + depreciation − change in working capital
with 200 new customers a year, steady states would be 200 ÷ 0.20 = 1,000
for A and 200 ÷ 0.40 = 500 for B (derived): the video's counts need
5 net present value
discount each cash flow and add them up
other starting numbers (QA note)
if the customer projection is wrong, every later figure is wrong; operating
leverage depends on the mix of fixed and customer-driven costs
current revenue misleads: customer dynamics reveal the true enterprise
value
a dollar in five years carries risk and delay: hence discounting
*Figure 2.1 The $1 million, the 200 new customers, the 80% and 60%, the over 1,300 and near 700 and the five stages are the video's; the steady*
states of 1,000 and 500 are derived.

## Customer Value

### A Customer-Based Valuation Model
Projecting these loyalty rates over five years shows a wide divergence. In the video, store A's 80% loyalty lets new
customers stack on a stable core and its base grows steadily to over 1,300, while store B's heavy leakage makes
its base shrink and settle near 700. Since revenue follows customer volume, their cash flows part company: A's
growing base gives accelerating cash flow while B's revenue collapses. A customer-based valuation model
captures this path and shows that store A is worth much more today. Current revenue misled us; customer
dynamics reveal the true enterprise value. (With 200 new customers a year the bases would level off at 200
divided by the loss rate, 1,000 for A and 500 for B, so the video's counts need other starting numbers; see the QA
note.) Building the model takes a disciplined five-stage pipeline. Stage one projects the customer count from the
beginning volume, acquisition and churn. Stage two turns the counts into revenue by applying the average spend
per customer; if the customer projection is wrong, every later figure is flawed. Stage three subtracts operating
expenses to find operating profit. Expenses split into variable costs, which scale with the number of customers,
and fixed costs, which stay constant whatever the customer value, and operating leverage depends on this
balance.
Stage four turns operating profit into free cash flow: deduct income tax, add back depreciation as a non-cash
entry and subtract the change in working capital, the funds tied up in assets such as inventory and receivables.
Stage five converts the future cash flows into a value today by net present value: a dollar received in five years
carries risk and delay, so each cash flow is discounted at a discount rate, and the sum of the discounted cash
flows is the customer-based value of the enterprise.
> *ATHREE - YEAR VA LU AT IONANDTHE VA LUEOF LO YA LT Y*
A three-year valuation of an online retailer                                                       Loyalty is the most sensitive lever
Input                                                        Value                                    Five-year view                                 Video                            Derived
Start; new customers a year                                  1,000; 500                               Customers at 70% loyalty                       1,300                            1,555
Loyalty rate; revenue each                                   70%; $100                                Customers at 80% loyalty                       1,550                            2,009
Variable cost; fixed cost                                    $40 each; $20,000                        Increase                                       37%                              29%
Tax rate; discount rate                                      30%; 10%                                                   a 10-point rise in loyalty needs a $50,000-a-year customer success
year 1: 1,000 − 300 lost + 500 = 1,200 customers; revenue 120,000;                                programme, which raises fixed overhead and cuts short-term profit
less 48,000 and 20,000 = 52,000; after 30% tax: 36,400

### Five-year NPV                                      Value
Year                       Customers                    Cash flow                     Present value

### Baseline (70%)                                     $185,000
> *1                          1,200                        36,400                        33,091*
80% after the $50,000 a year                       $245,000
> *2                          1,340                        39,520                        32,661*
Net gain                                           $60,000
> *3                          1,438                        42,672                        32,059*
so loyalty is a driver of enterprise value, not just a marketing metric:
Total                                                                                 97,811                                     discounted cash flow can justify the programme
the PVs recompute from the cash flows (36,400 ÷ 1.10; 39,520 ÷ 1.102;
42,672 ÷ 1.103) and sum to $97,811; the transcript prints year 1 as                          the derived counts follow end = 0.7 × beginning + 500; the video's 1,300

### and 1,550 do not match (QA note); the 37% cannot be reproduced
"6,400" and year 3 customers as "4438", read as 36,400 and 1,438
*Figure 2.2 The inputs, the 1,200, 1,340 and 1,438 customers, the cash flows, the present values and the $97,811, the $50,000 programme and the*
$185,000 and $245,000 are the video's; the derived counts are recomputed.

## Customer Value

### Worked Example: an Online Retailer over Three Years
Take an online retailer starting with 1,000 customers. It acquires 500 new customers each year and keeps 70% in
year one, so 30% churn away, which loses 300 customers; adding 500 new customers leaves an ending base of
1,200. At $100 of revenue per customer, year-one revenue is $120,000. Variable costs of $40 a customer total
$48,000 and fixed costs are $20,000, which leaves $52,000; after 30% tax the year-one cash flow is $36,400 (the
transcript says "$6,400"). In year two, starting with 1,200 customers, churn loses 360 and adding 500 gives 1,340
customers and a cash flow of $39,520; in year three the base reaches 1,438 (printed "4438"), with a cash flow of
$42,672. (With the stated inputs held constant the cash flows would be $42,280 and $46,396, so the video must
also change a cost or a price; see the QA note.) To find the enterprise value, each year's cash flow is discounted at
10%: year one gives $33,091, year two $32,661 and year three $32,059. The sum of the present values is a three-
year business value of $97,811.

### Loyalty as the Most Sensitive Lever
The loyalty rate is the most sensitive lever in a customer-based valuation. In the video the base business at 70%
loyalty grows to about 1,300 customers over five years, and raising loyalty by ten points to 80% lifts the base to
1,550, an increase the video puts at 37% (the recursion in the example gives 1,555 and 2,009, a 29% rise; see the
QA note). Higher loyalty needs real investment. Suppose lifting loyalty from 70% to 80% needs a customer
success programme costing $50,000 a year. This raises fixed overhead and at once cuts short-term operating
profit. Management must decide whether the cash flows from the larger customer base outweigh the added
expense, and the valuation model gives the answer. Over five years the baseline scenario has a net present value
of $185,000. The higher-loyalty scenario, even after deducting the $50,000 a year, has a net present value of
$245,000. The loyalty gain creates $60,000 of net enterprise value. So customer loyalty is not just an operating or
marketing metric but a basic driver of business value: by linking loyalty to future cash flows through discounted
cash flow analysis, executives can justify investments in customer success that conventional financial tools fail to
recognise.
◈ KEY IDEA
Identical current earnings often hide different customer behaviour. Sustained customer loyalty builds the true base
of enterprise value, so physical customer numbers are projected before operating profit, discounting the cash flows
gives fair worth and the net present value uplift justifies up-front spending on customer success.
⚠ COMMON PITFALL
Valuing a store on today's revenue, or treating a loyalty programme only as a cost when it raises discounted cash
flow.
◎ EXAM POINTER
Project customers, convert to revenue, subtract variable and fixed costs, build free cash flow (tax, depreciation,
working capital) and discount at the discount rate.
◍ IN PRACTICE
A $50,000-a-year programme that lifted loyalty from 70% to 80% raised five-year NPV from $185,000 to $245,000.

## Customer Value
QUICK RECAP · TOPIC 2
Equal revenue can hide different values: store A keeps 80% of customers a year and store B 60%.
Five stages: customers, revenue, operating profit, free cash flow, net present value.
Online retailer: 1,200, 1,340 and 1,438 customers; cash flows $36,400, $39,520 and $42,672; value $97,811.
Loyalty is the most sensitive lever: 70% to 80% with a $50,000-a-year programme adds $60,000 of NPV.
Customer loyalty is a driver of valuation, not just a marketing metric.

### 3       Using Customer Value to Estimate a Retailer's Market Value
*Topic 3 of 6 · Serves Learning Objective 1*
IN ONE LINE
A retailer's market value is the present value of all the cash flows its customer base will generate, built from
nine inputs, discounted at the cost of capital and checked for sensitivity and for saturation.

### Why This Matters
At an annual valuation review, investors focus on customer adoption trends. The first wave of store expansion
brought rapid growth, but customer acquisition is now levelling off along a classic S-curve. The two staff must
project cash flows from both current loyal customers and future adopters to justify the company's market value.
As saturation pressure builds, they revise the cash flow models for a slowing acquisition pipeline, extend the
forecast horizon and stress test several loyalty scenarios to see how plateau decisions compound over time.
Imagine two competing retailers that each start with 100,000 customers and each expect 120,000 next year Yet
analysts value one at $10 million and the other at $100 million Why does the same headcount give such different
valuations? The secret lies below the surface Retailer A acquires 40,000 new customers but suffers heavy churn
and loses 20,000 Retailer B acquires only 20,000 but keeps its customers so well that it loses just 2,000 (which
would give 118,000, not 120,000; see the QA note) A leaky bucket needs continuous, costly acquisition just to
keep its growth Customers are not just numbers on a ledger: they generate streams of cash over time, and well-
kept customers buy again with no extra acquisition spend, whereas replacing lost customers drains profit So
retailer B generates far more cumulative cash flow over five years.

### The Nine Inputs
This brings us to the core of customer-centred valuation: a retailer's total financial market value equals the
present value of all the future cash flows its customer base generates. Traditional valuation looks backwards at
accounting records and treats stock and property as the main assets. Customer-centred valuation turns the view
around and treats repeat customer relationships as the true cash-generating assets. A forward-looking model
needs nine inputs across customer behaviour, unit economics and corporate finance. The first cluster covers
customer dynamics: the starting customer count and new acquisitions in each period (one), the churn and loyalty
rates that model customer decay (two) and the customer acquisition cost, the up-front marketing spend needed
to bring each new buyer through the door (three). The second cluster covers unit profit and corporate friction:
profit per customer, worked out from order frequency and margin (four), revenue growth and cost escalation over
time (five and six) and the corporate tax rate, which turns before-tax operating profit into net cash for the owners
(seven). The third cluster supplies financial discipline: the discount rate, which reflects the cost of capital and
business risk (eight), and the explicit forecast period (nine). Together the nine inputs feed the model and give a
present value for the whole retail enterprise.

## Market Value
THE NINE INPUTS AND THE MECHANICS
Nine inputs in three clusters                                                        The mechanics, in seven steps
Item                             Formula

### Customer dynamics
1 starting customers and new acquisitions a period; 2 churn and                                Customers lost                   (1 − loyalty rate) × beginning
loyalty rates; 3 customer acquisition cost
Ending customers                 beginning + new − lost
Revenue                          ending × revenue per customer

### Unit profit and corporate friction
4 profit per customer (order frequency, margin); 5 revenue growth; 6                           Acquisition cost                 new customers × cost each
cost escalation; 7 tax rate
project customers; lost and acquired; revenue; subtract operating costs and
depreciation; apply tax and add back depreciation; adjust for working
Financial discipline                                                                                                    capital; discount the net cash flows to present value
8 discount rate (cost of capital and risk); 9 explicit forecast period
acquisition cost is deducted in the current period: new customers × cost
each, taken from the customers' cash flows to give the net cash flow
traditional valuation looks back at accounting assets such as stock and                     the video says the pipeline runs across seven steps but lists them as a
property; customer-centric valuation treats repeat customer relationships                             flowing sentence: the notes number them as above
as the cash-generating assets
together the nine inputs give a present value for the retail enterprise
*Figure 3.1 The nine inputs in three clusters, the customer identities and the seven-step pipeline are the video's.*

### The Mechanics of Customer Dynamics and Cash
The customer base evolves period by period. Customers lost equal one minus the loyalty rate times the beginning
customers, and ending customers equal beginning customers plus new acquisitions minus customers lost.
Repeating this period after period gives the customer path over the forecast horizon. Once the customer counts
are projected, a waterfall turns them into cash flow. Multiply the ending customers by the revenue per customer to
get total revenue. Subtract variable operating costs and depreciation to find before-tax profit, then subtract tax
and add back non-cash depreciation, adjusting for changes in working capital. Customer acquisition costs must
be counted explicitly, because acquiring customers needs up-front marketing outlays: in the current period the
total acquisition cost, new acquisitions times the acquisition cost per customer, is deducted from the customers'
cash flows to give the net cash flow of that cohort. The whole pipeline runs in seven steps: project the customer
base, work out customers lost and acquired, calculate revenue, subtract operating costs, apply tax, adjust for
working capital and depreciation and discount all future net cash flows to present value, which gives the total
market value of the enterprise.

### Worked Example: Retailer A against Retailer B
Take two retailers that start at 100,000 customers and 10,000 new acquisitions. Retailer A keeps 75% of its
customers and retailer B keeps 85%. Both earn $50 of profit per customer with a $20 acquisition cost. How does
the 10-point gap affect year one? First, project the ending customers. Retailer A loses 25,000 customers and so
ends with 85,000. Retailer B loses only 15,000 and ends with 95,000, a 10,000-customer advantage in one year
although both acquired the same number of new buyers. Next, find retailer A's year-one cash flow. Multiplying
85,000 customers by $50 gives $4.25 million (the video calls it revenue). Subtract $1.7 million of variable costs,
$800,000 of fixed costs and $200,000 of depreciation to leave $1.55 million of before-tax profit. At a 25% tax rate,
after-tax profit is $1.163 million. Adding back $200,000 of non-cash depreciation gives a year-one cash flow of
$1.363 million. (The $200,000 acquisition cost, 10,000 times $20, is not taken out in this figure, although the
method says it should be.) Higher loyalty scales this cash flow much higher over time.

## Market Value
TWORE TA ILERS , YEARONE
Same start, a 10-point loyalty gap, year one                                                                               Reading the example
Retailer                  Loyalty                    Lost                           Ending customers

### Two things to note
A                         75%                        25,000                         85,000                                             the 85,000 × $50 is called revenue although $50 is profit per
customer; and the $200,000 acquisition cost (10,000 × $20) is not
> *B                         85%                        15,000                         95,000*
taken out of the year-one figure, though the method says to
both start with 100,000 customers and acquire 10,000, earning $50 profit a
customer; B ends 10,000 customers ahead
higher loyalty scales cash flow much higher over time: a customer kept
Retailer A, year one                                                            $                                                needs no acquisition spend, while replacing a lost one drains profit
Revenue: 85,000 × $50                                                           4,250,000
two retailers, each at 100,000 customers and 120,000 next year, may be
Variable costs                                                                  1,700,000
valued at $10 million and $100 million: A adds 40,000 and loses 20,000;
Fixed costs                                                                     800,000                                       B adds 20,000 and loses "2,000", which would give only 118,000 (QA note)
Depreciation                                                                    200,000
Before-tax profit                                                               1,550,000
a leaky bucket needs costly acquisition just to keep its size; a loyal
After 25% tax                                                                   1,162,500                                          base produces recurring purchases at no extra acquisition cost
+ depreciation: cash flow                                                       1,362,500
stated as $4.25 million, $1.55 million, $1.163 million and $1.363 million
*Figure 3.2 The 100,000 customers, the 10,000 acquired, the 75% and 85%, the $50 and $20, the $4.25 million, $1.7 million, $800,000, $200,000, $1.55*
million, 25% tax, $1.163 million and $1.363 million are the video's.
> *DISCOUNTING , PIT FA LLSANDTHES - CURVE*
Why future cash flows are discounted                                                                                 Pitfalls and the S-curve
present value = sum over T of cash flowT ÷ (1 + r)T                                  more customers do not always mean more value: unprofitable ones burn capital
loyalty rate is not growth rate: growth adds new customers
Year                      Cash flow                                 Present value at 10%
1                         $1.5 million                              $1.36 million                                 value is future discounted cash flow, not current accounting profit
2                         $1.8 million                              $1.49 million
3                         $2.0 million                              $1.50 million
saturation
Total                     $5.3 million                              $4.35 million
fast growth
discounting cuts the value by $950,000 (5.3 − 4.35); the video says $1.48
million for year two, and 1.8 ÷ 1.21 = 1.49
a dollar today can be invested, and future customer cash flows carry risk;
the discount rate is the cost of capital and required return: higher risk,
slow start
higher rate
time (an illustrative S-curve of customer adoption)
a tornado chart shows the discount rate and the loyalty rate swing value the
most: a 2-point rise in the discount rate can cut value by 20% (video)                                   linear models assume endless expansion and overvalue a business as
its market matures; realistic adoption follows an S-curve
customer acquisition levels off as the market saturates
*Figure 3.3 The $1.5 million, $1.8 million and $2.0 million, the 10%, the $4.35 million, $5.3 million and $950,000, the 2-point and 20% claim, the three*
pitfalls and the S-curve are the video's; the S-curve drawing is illustrative.

## Market Value

### Why We Discount
Why can we not just add up ten years of cash flows? Because a dollar received five years from now is worth less
than a dollar today: money today can be invested to earn a return, and future customer cash flows carry risk.
Discounting translates uncertain future cash flows into today's equivalent value. The present value formula
compresses the future cash flows: the present value equals the sum, over each year T, of the cash flow in year T
divided by one plus the discount rate r, raised to the power T. The discount rate is the retailer's cost of capital and
required rate of return, and higher risk needs a higher discount rate. Take a retailer projecting customer cash flows
of $1.5 million in year one, $1.8 million in year two and $2 million in year three, with a 10% discount rate. Year one
discounts to $1.36 million, year two to $1.49 million (the video says $1.48 million) and year three to $1.50 million,
and the sum is a present value of $4.35 million. The nominal sum of $5.3 million is reduced by $950,000 by
discounting, and the present value is the true market value of these three customer cash flow streams.

### Sensitivity, Pitfalls and the S-Curve
Valuation is highly sensitive to its assumptions. A tornado sensitivity chart shows that small changes in the
discount rate and the loyalty rate cause the largest swings in enterprise value: a 2-point rise in the discount rate
can cut the total valuation by 20% (the video's figure), so financial assumptions matter as much as customer
operating measures. Three pitfalls should be corrected. First, more customers do not always mean higher value:
acquiring unprofitable customers burns capital and destroys wealth. Second, the loyalty rate is not the growth
rate: loyalty measures customer faithfulness, while growth combines loyalty with new acquisitions. Third,
valuation is not current accounting profit but future discounted cash flow. When projecting customer growth,
linear models often fail by assuming endless expansion. In reality, acquisition follows an S-curve: slow initial
adoption, accelerating mid-phase expansion and eventual market saturation. Realistic S-curves prevent
overvaluing a retailer as it reaches a mature market. In summary, business valuation is not a static snapshot of
past revenue but a dynamic projection of customer lifetime economics, built by modelling customer loyalty,
acquisition costs, unit margins and present value discounting, which bridges operating customer metrics and
total financial market value.
◈ KEY IDEA
Historical accounting assets do not define business worth. True enterprise value comes from future cash flows
generated by loyal customers: project the kept customer cohorts, subtract acquisition costs, discount every net
cash flow to present value, watch sensitivity to the loyalty rate and the discount rate and use realistic saturation
curves so that future acquisition is not overvalued.
⚠ COMMON PITFALL
Adding up undiscounted cash flows, treating more customers as more value or projecting endless linear growth.
◎ EXAM POINTER
List the nine inputs, project customers, build the cash flow waterfall including acquisition cost, discount at the cost
of capital and test the loyalty and discount rates.
◍ IN PRACTICE
Two retailers with the same 120,000 customers can be worth $10 million and $100 million because of loyalty and
acquisition cost.

## Market Value
QUICK RECAP · TOPIC 3
Market value is the present value of all future cash flows from the customer base.
Nine inputs in three clusters: customer dynamics, unit profit and friction, financial discipline.
Lost = (1 − loyalty rate) × beginning; ending = beginning + new − lost; deduct acquisition cost = new × cost each.
A (75%) ends with 85,000 and B (85%) with 95,000; A's year-one cash flow is about $1.363 million.
PV of $1.5, $1.8 and $2.0 million at 10% is $4.35 million; the S-curve limits growth; loyalty and the discount rate drive
sensitivity.

### Part B: Lesson 2 · Optimising Customer Acquisition and Loyalty Spending
Customer Acquisition and Loyalty: Economics and Trade-
offs
*Topic 4 of 6 · Serves learning objective 2*
IN ONE LINE
Customer growth equals customers won less customers lost, both cost money and both pay back over years,
so extra spend on either is justified only where the extra gross profit exceeds the extra cost.

### Why This Matters
Introductory promotional campaigns have brought thousands of first-time shoppers into a retailer's European
stores. Yet rising defection soon hollows out the customer base, while costly loyalty perks subsidise shoppers
whose lifetime margins never cover what it cost to win them. Recent customer cohorts show acquisition costs
above projected lifetime value: enterprise profitability is eroded although the customer count is growing.
Expanding gross acquisition without weighing churn and marginal profitability risks draining corporate capital and
shareholder value.
The two staff must balance the economics of acquiring and of keeping customers to protect profit Retailers grow
through two basic activities: customer acquisition and customer loyalty Customer acquisition is attracting
prospective shoppers and turning them into first-time buyers, which widens the customer base served Loyalty
spending keeps existing relationships and encourages continued patronage, driving repeat purchases and
continuity Good customer management needs a balanced focus on winning new shoppers and nurturing valuable
existing ones.

## Acquisition and Loyalty
HOWACUSTOMERBASEEVO LV ES
How a customer base evolves                                                                           Two activities, three metrics
ending customers = beginning + new customers − customers lost                                          Acquisition                                         Loyalty spending
attract prospects, make                                 keep existing shoppers:
first-time buyers: ads,                               service, loyalty schemes,
Year (example)                                            Customers
promotions, outreach                                     personalised offers
Beginning                                                 5,000
Acquired                                                  +1,200
Lost to defection                                         −800                                          Metric                              Measures
Ending                                                    5,400 (net gain 400)                          Acquisition rate                    share of prospects converted in a period
the transcript says the ending base "equals 5000"; 5,000 + 1,200 − 800 is
Loyalty rate                        share of existing customers who keep buying
5,400, a net gain of 400, as the next sentence says
Churn                               customers who end the relationship
growth depends equally on winning new shoppers and preventing loss;
both cost money now and pay back over several periods
a base is never static: it changes as shoppers enter and leave, so managers
track all three metrics
customer lifetime value (CLV) is the total expected profit a shopper
gives over the whole relationship with the retailer                                            (the videos call the loyalty rate by another name; see the QA note)
*Figure 4.1 The balance equation, the 5,000, 1,200 and 800, the two activities and the three metrics are the video's; the 5,400 recomputes.*

### Three Metrics and the Balance Equation
A retailer's customer base is never static. It changes all the time as new shoppers enter and existing ones leave,
and to track this managers use three metrics. The acquisition rate is the share of prospective leads converted in a
given period. The loyalty rate (the video's term for it is replaced here, see the QA note) is the share of existing
customers who keep buying. Defection or churn is the loss of customers who end the relationship, the direct
opposite of loyalty. The basic accounting of customer growth is a balance equation: the customers at the end of a
period equal the beginning count plus the new customers acquired minus the existing customers lost. For
example, a retailer starts the year with 5,000 customers, acquires 1,200 new shoppers and loses 800 to defection.
The ending base is 5,000 + 1,200 − 800 = 5,400 (the transcript says 5,000, but the next sentence gives the net gain
of 400). Growth depends equally on winning new shoppers and preventing loss. Both acquisition and loyalty need
heavy marketing spend, but their payback unfolds over many later periods. This brings us to customer lifetime
value (CLV), the total expected profit a shopper generates over the whole relationship with the retailer. Acquisition
spending covers initial advertising, promotional discounts and outreach to widen the customer base. Loyalty
spending pays for customer service, loyalty programmes and personalised offers, to protect and raise long-term
lifetime value.

## Acquisition and Loyalty
> *FIVECIRCUMS TA NCES , FOURREALITIESANDADECISIONPROCESS*
Five circumstances and four realities                                                             Realities and a decision process
1 customer profitability                                                                            diminishing returns
high-value segments justify more spend                                                              each extra dollar gains less
2 market potential                                                                                  response limits
large untapped pools favour acquisition                                                             loyalty hits a ceiling: some churn is inevitable
3 relationship health                                                                               opportunity cost
satisfaction and loyalty favour keeping                                                             a dollar spent on one cannot fund the other
long horizon
4 expenditure effectiveness
returns run for years, not quarters
the marginal response to each dollar
5 competitive intensity                                                                                                            Four steps to a disciplined budget
rivals and low switching costs force defence
1 understand customer response to spend
the right mix between acquiring and keeping depends on these five
2 estimate customer value
circumstances, not on a fixed equal split
extra spend is justified only when the extra gross profit exceeds the           3 compare spending alternatives
extra spend: acquire and keep profitable customers, not head counts
4 optimise: equalise marginal returns
*Figure 4.2 The five circumstances, the four realities and the four decision steps are the video's.*

### The Pitfall of Volume at All Costs
A common retail pitfall is to chase customer volume, or high loyalty rates, at any cost. Maximising customer
counts does not necessarily maximise profit. In acquisition, new shoppers may bring too little margin ever to
recover what they cost to win. In loyalty spending, lavish resources may be used on low-value, price-sensitive
shoppers. Spending efficiency says that extra spend is justified only when the extra gross profit exceeds the extra
spending. Retailers must focus on acquiring and keeping profitable customers and not on head counts alone.

### Five Circumstances and Four Realities
The right marketing mix between acquisition and loyalty depends on five business circumstances. First, customer
profitability: high-value segments justify more investment. Second, market potential: large pools of untapped
shoppers favour acquisition. Third, the health of existing relationships: high satisfaction and loyalty point to
strong opportunities for keeping customers. Fourth, expenditure effectiveness: the marginal response to each
marketing dollar. Fifth, competitive intensity: rival offers and low switching barriers force more defensive
spending to keep customers. Effective budget allocation also rests on four economic realities. First, diminishing
returns: extra spending gives smaller and smaller gains in acquisition or loyalty. Second, response limits: loyalty
rates meet practical ceilings, since some churn is inevitable. Third, opportunity cost: every dollar committed to
acquisition cannot also fund loyalty. Fourth, a long-term horizon: the returns on both reach far beyond the current
quarter into multi-year customer lifetime value, and the aim is to maximise long-term shareholder value.

### A Four-Step Decision Process
Retail leaders should move from intuitive customer management to disciplined spending optimisation, in four
steps. First, understand customer response: measure how spending affects acquisition and loyalty rates. Second,
estimate customer value: calculate the expected future financial contribution. Third, compare spending
alternatives: judge which channel gives the higher marginal return. Fourth, optimise the budget: allocate capital
until marginal returns are equal across the activities. The objective is always to maximise total enterprise value.

## Acquisition and Loyalty
◈ KEY IDEA
Marketing spend does not scale in a straight line: customer response slows and approaches a fixed market ceiling,
exponential functions capture this non-linear behaviour and response models feed financial formulas that compare
the marginal gains of acquisition and loyalty spending to direct capital where profit is highest.
⚠ COMMON PITFALL
Chasing customer counts or loyalty rates at any cost, or spending a lot to keep low-value, price-sensitive shoppers.
◎ EXAM POINTER
Measure response to spend, estimate customer value, compare alternatives and move money until marginal returns
are equal.
◍ IN PRACTICE
A base of 5,000 that wins 1,200 and loses 800 grows to 5,400: growth needs both winning and keeping.
QUICK RECAP · TOPIC 4
Ending customers = beginning + new − lost: 5,000 + 1,200 − 800 = 5,400.
Metrics: acquisition rate, loyalty rate and churn; CLV is total expected profit over the relationship.
Extra spend is justified only if extra gross profit exceeds extra spend; acquire and keep profitable customers.
Five circumstances shape the mix; four realities: diminishing returns, ceilings, opportunity cost, long horizon.
Four steps: understand response, estimate value, compare alternatives, equalise marginal returns.
5       Modelling the Relationship between Spending and

### Customer Response
*Topic 5 of 6 · Serves Learning Objective 2*
IN ONE LINE
Acquisition and loyalty rates rise with spending but flatten towards a ceiling, an exponential curve with a
responsiveness parameter k that can be estimated from today's spend and rate and used to predict the rate at
any spend.

### Why This Matters
A retailer has poured thousands of extra dollars into local advertising, yet new customer sign-ups barely move: the
rate has hit a ceiling of diminishing returns. Meanwhile, existing app members drop away because spending on
keeping them is negligible. The two staff must model the exact relationship between marketing spend, loyalty
rates and acquisition ceilings. Charting past acquisition spend against the conversion response across regional
campaigns, and the churn data alongside, shows the same pattern: dollars spent climb while customer loyalty
slips, which shows that the ceiling has been reached.

## Response Curves
Imagine doubling annual spending on keeping each customer, from $50 to $100 Does the loyalty rate double?
Linear intuition says twice the spend should give twice the result But real markets follow different rules In
practice, raising spending to $100 moves loyalty from 75% to 82%: the extra $50 yields only a seven-point gain
More spending keeps raising loyalty, but each added dollar yields less than the last If we kept raising spending
without limit, loyalty would not reach 100%: it would flatten near a fixed boundary, such as 90%, whatever capital
is deployed, because market saturation, competitor lock-in and inevitable churn set a ceiling that does not yield.
ARESPONSECURVEANDTHEB AT HTUB
Response flattens towards a ceiling                                                                 The bathtub and the three audiences
ceiling 92%   Easy to reach
$180: 90.1%                         converts with little effort: early spend captures them cheaply
$120: 85.0%
Moderately responsive
loyalty                                                                                              needs more frequency or discounts: fewer wins a dollar
rate
Unreachable
never converts or renews whatever the spend: the ceiling
like filling a bathtub: it fills quickly at first, then needs precision, and it
spend per customer ($)
can never exceed its rim
the SaaS example of the video: a fitted curve from $120 and 85% with a
spend efficiency decays as penetration rises: avoid the flat region, where
92% ceiling (drawn from the recomputed parameter, illustrative)
extra dollars win almost nobody
doubling spend from $50 to $100 lifts loyalty only from 75% to 82%;
it never reaches 100% but flattens near a ceiling such as 90%                                   an illustration: $20,000 more on keeping customers might save 50, while
the same on acquisition might win only ten new prospects
a linear model would double the gain and eventually predict rates
above 100%: dangerous
*Figure 5.1 The $50 and $100, the 75% and 82%, the 90% ceiling, the SaaS example, the three audiences and the $20,000 illustration are the video's;*
the curve is drawn from the recomputed parameter.

### A Finite Budget and Why Curves Flatten
Every company has a finite marketing budget, split between two competing priorities: acquiring new customers to
grow the business and keeping existing ones to protect current revenue. Without quantitative models, allocating
funds between the two is pure guesswork. Teams often fall back on simple equal splits or straight-line
projections. This ignores the fact that $20,000 of extra spending on keeping customers might save 50 of them,
while the same money spent on acquisition might win only ten new prospects. Acquisition turns potential
prospects into active buyers across the whole addressable market, while loyalty spending preserves customers in
the installed base. Because the two audiences respond very differently to spending, each channel needs its own
response model; with response models for both, leaders can calculate exact marginal returns and move dollars to
whichever channel gives the higher return until total profit is maximised. To see why response curves flatten, think
of filling a bathtub. When the tub is empty, opening the tap fills it fast, but as the water nears the rim, adding more
needs great care to avoid an overflow, and you can never fill it beyond its rim. Customer markets behave the same
way. A market has distinct audience segments: an easy-to-reach segment that converts with little marketing
effort, a moderately responsive segment that needs more frequent ads or discounts and an unreachable segment
that will never convert or renew whatever the spend.
Early spending captures the highly responsive audience cheaply; as that group is used up, further spend reaches
less responsive prospects and yields fewer conversions per dollar; once all the responsive segments are engaged,
extra dollars yield no new customers, which defines the market ceiling. Spending efficiency therefore decays as
penetration rises, and a business cannot spend its way to 100% of the market. Knowing your ceiling and decay
rate keeps capital out of the flat part of the curve, where returns approach zero.

## Response Curves

### The Exponential Response Model
The non-linear response is modelled with an exponential decay function. The fraction of customers kept equals
the ceiling rate times one minus e to the power of minus k times the spending per customer: loyalty rate = ceiling
× (1 − e−k × spend). The formula guarantees that the rate starts at zero and approaches its ceiling smoothly. The
parameter k sets how quickly the rate approaches the ceiling: a high k gives a steep curve that reaches the ceiling
at low spending, and a low k gives a gradual curve that needs larger investment for the same rate. We can
estimate k directly from current performance. Rearranging the formula with natural logarithms gives k = −ln(1 −
current rate ÷ ceiling) ÷ current spend per customer. Customer acquisition has the same structure: acquisition
rate = ceiling × (1 − e−kacq × spend per prospect), where kacq is estimated from the current acquisition rate and spend
per prospect against the acquisition ceiling.
ESTIM AT INGKANDPREDICTINGTHER AT E
The exponential response model                                                         A SaaS company: $120 a customer, 85%, ceiling 92%
Step                          Working                                      Result
loyalty rate = ceiling × (1 − e−k × spend per customer)
> *k = −ln(1 − current rate ÷ ceiling) ÷ current spend                          Ratio                         0.85 ÷ 0.92                                  0.9239*
> *1 − ratio                     1 − 0.9239                                   0.0761*
it starts at zero and approaches the ceiling smoothly; a high k hits the
Natural log                   ln 0.0761                                    −2.576
ceiling at low spend, a low k needs larger investment
k                             2.576 ÷ 120                                  0.0215
acquisition has the same form, with its own k found from today's rate
and spend per prospect against the acquisition ceiling                       At $180                       0.0215 × 180                                 3.87
> *Factor                        e−3.87                                       0.0209*
k for the loyalty curve is the video's "k sub rate"; k for acquisition is
"k sub AQ"                                           Loyalty rate                  0.92 × (1 − 0.0209)                          90.1%
raising spend 50%, from $120 to $180, adds only 5.1 points: 85% to 90.1%
(diminishing returns); then compare the acquisition channel for the better
Use in a spreadsheet                                                                                         next dollar
enter current spend, current rate and the ceiling; compute k with the
logarithm formula; build a spend table of predicted rates; pick the                               the ratio, factor and result recompute (0.0761 and 0.0209 are the video's
spend that maximises profit; feed the rates into lifetime value                                  0.076 and 0.0208); linear models are dangerous and k and the ceilings
change over time, so re-estimate them regularly
the video says six steps but describes four or five (QA note)
*Figure 5.2 The $120, 85%, 92%, the $180, the 90.1% and the 5.1 points are the video's; the 0.9239, 0.0761, 0.0209 and the recomputed steps are*
shown as worked.

### Worked Example: a SaaS Company
Take a software-as-a-service company spending $120 a year per customer on keeping them and achieving an 85%
loyalty rate. Leadership estimates the highest achievable rate, the ceiling, at 92%. We must estimate k and predict
the rate if spending rises to $180. First, 0.85 ÷ 0.92 = 0.9239 (the transcript says 0.9241); one minus that is
0.0761; the natural log of 0.0761 is −2.576; dividing by 120 gives k = 0.0215. Next, predict the rate at $180: 0.0215
× 180 = 3.87; e−3.87 is 0.0209; and one minus that, times 92%, gives a projected loyalty rate of 90.1%. Notice the
diminishing returns: a 50% rise in spending, from $120 to $180, buys only a 5.1-point rise in the loyalty rate.
Comparing this with an expansion of the acquisition channel shows where the next marketing dollar produces the
higher customer lifetime value.

## Response Curves

### Using the Models, and Two Rules
Spending models are not used alone. They are direct inputs to multi-period customer value models: plugging
predicted acquisition and loyalty rates into lifetime value formulas lets a business project long-term revenue
growth and choose the spending that maximises net profit. In a spreadsheet the work follows a simple process
(the video says six steps but describes four or five): enter the current spending, the current rate and the ceiling
estimate; compute the parameter k with the logarithm formula; and generate a spending table that shows the
predicted rates, from which the spending level that maximises profit is chosen. Two rules apply when using these
models. First, linear models are dangerous, because they predict impossible rates above 100%. Second, the
parameter k and the market ceilings change over time as competition and products change, so they must be re-
estimated regularly. Mastering these models turns marketing allocation from intuition into quantitative science:
they model diminishing returns, estimate responsiveness and link customer rates to financial results, so that each
marketing dollar goes where it gives the most profitable growth.
◈ KEY IDEA
Customer response rates scale non-linearly with marketing spend. Natural market ceilings stop returns expanding
indefinitely, exponential functions capture the saturation, responsiveness can be estimated directly from baseline
data and linking the models to lifetime value moves finite budgets to channels with higher marginal returns.
⚠ COMMON PITFALL
Using a straight line that predicts rates above 100%, or leaving k and the ceiling unchanged as the market moves.
◎ EXAM POINTER
Enter the current spend, rate and ceiling, compute k = −ln(1 − rate ÷ ceiling) ÷ spend, tabulate predicted rates at
other spends and pick the spend that maximises profit.
◍ IN PRACTICE
Raising spend 50%, from $120 to $180, lifted the loyalty rate only from 85% to 90.1%.
QUICK RECAP · TOPIC 5
Response rises with spend but flattens near a ceiling: $50 to $100 lifts loyalty only from 75% to 82%.
Three audiences: easy, moderately responsive, unreachable; efficiency decays as penetration rises.
Loyalty rate = ceiling × (1 − e^(−k × spend)); k = −ln(1 − rate ÷ ceiling) ÷ spend; acquisition uses the same form.
SaaS case: k = 2.576 ÷ 120 = 0.0215; at $180 the rate is 90.1%, a gain of 5.1 points.
Linear models predict rates above 100%; re-estimate k and the ceilings regularly.

## Optimising Spend
6          A Basic Model for Optimising Acquisition and Loyalty

### Spending
*Topic 6 of 6 · Serves Learning Objectives 1, 2*
IN ONE LINE
A customer transition model with response curves gives annual profit and its net present value, and Solver
finds the split of spend that maximises it, which is rarely the maximum spend on either side.

### Why This Matters
The executive team faces a hard question: put marketing dollars into aggressive acquisition campaigns, or put
loyalty programmes for existing high-value customers first? One manager presents steady profit measures from
repeat customers, while another argues that winning new prospects drives rapid revenue growth. The second
launches Excel Solver, sets the net present value of cash flows as the objective under a strict total marketing
budget and lets the engine cycle through thousands of candidate allocations until it settles on an answer: the
video says $2.18 million for acquiring prospects and $3.02 million for VIP loyalty. (The working example below
does not derive this. The session aims and the closing summary of this video describe loss distributions for
market, credit and operational risk and copulas, which belong to another course; they are left out and flagged in
the QA note.) Imagine managing an enterprise marketing budget of $1 million a quarter. Leadership wants growth
while the finance chief wants profit. Should you pour capital into winning new customers or into keeping existing
ones? Most managers split budgets by guesswork or arbitrary past rules. But acquisition costs money up front
while loyalty spending protects long-term revenue, and the wrong balance destroys enterprise value.
THE CUSTOMER TRANSITION MODEL
The customer transition model                                                                     The profit and the objective

### Item                                    Formula
Prospects                                                Active customers
50,000 in the market                                            start with 5,000   Gross operating profit                  average customers × $50
Acquisition cost                        spend per prospect × beginning prospects
acquisition spend is an inflow converting prospects into customers; loyalty
Loyalty cost                            spend per customer × beginning customers
spend is a barrier against outflow (churn)
Net annual profit                       gross − acquisition − loyalty cost
Quantity                                 Formula                                                    NPV                                     sum of profit ÷ (1 + r)t
Uncapped prospects                       market size − beginning customers                                         responsiveness follows diminishing-returns curves: acquisition and loyalty
rates approach a ceiling, and 95% loyalty costs far more than 80%
New customers                            acquisition rate × uncapped prospects
Kept customers                           loyalty rate × beginning customers                                             optimisation finds the point where extra spend equals extra return
inside these curves
Ending customers                         new + kept
Average customers                        (beginning + ending) ÷ 2
maximising customer count does not maximise profit: low-value customers
add top-line growth but drain cash; fewer profitable customers beat
customers enter and leave all year, so revenue uses the average, not just                                                a large unprofitable base
the beginning or ending count; the ending count starts the next period
a retailer's baseline: 50,000 prospects, 5,000 customers, $50 profit a
customer a year before marketing, a 10% discount rate
*Figure 6.1 The reservoir idea, the 50,000 prospects, the 5,000 customers, the $50 profit, the 10% rate and the formulas are the video's.*

## Optimising Spend

### The Customer Flow System and a Common Myth
To judge the choice we must see customer dynamics as a continuous flow system. Think of the market as a
reservoir of potential customers, an untouched pool. Acquisition spending is an inflow pipe that turns prospects
into active customers. Loyalty spending is a barrier that prevents outflow, or churn. The total customer volume in
any period decides gross revenue, and the aim is to tune both dials to maximise long-term cash flow. A dangerous
industry myth assumes that maximising the customer count maximises profit. It does not. Acquiring low-value
customers through aggressive spending creates top-line growth while draining net cash flow, and heavy loyalty
spending can also be wasteful if profit margins are small. True optimisation maximises the net present value of
net profit, after spending costs and the time value of money; fewer, highly profitable customers always beat a
large unprofitable base. Before building the equations we set the baseline: an enterprise in an addressable market
of 50,000 potential prospects, starting with 5,000 active customers. Each customer earns $50 of profit a year
before marketing spend. Decisions are judged over several years, with a 10% discount rate to value future cash
flows today.

### The Transition Model and the Objective
Build the customer transition model for a period. The uncapped addressable market equals the total market size
minus the beginning active customers. New customers acquired equal the acquisition conversion rate times
these beginning prospects. At the same time, kept customers equal the loyalty rate times the starting customer
base. Adding the new customers to the kept ones gives the ending customer base, and this immediately becomes
the beginning base for the next period. Customers do not appear at the period boundaries; they enter and leave all
year round. So working out annual revenue from only the beginning or the ending count distorts the projection.
Instead we compute the average customers served during the period, (beginning + ending) ÷ 2. Multiplying
average customers by the profit per customer gives gross operating revenue, and subtracting the total marketing
spend gives net profit. How does spending turn into rates? Marketing response follows diminishing-returns
curves. Early spending per prospect gives fast gains in the acquisition rate; as spending grows, market saturation
sets in and the rate approaches a ceiling. Loyalty spending behaves the same way: keeping 95% of customers
costs far more than keeping 80%. Optimisation finds the exact point on the curves where extra spend equals extra
financial return. The complete objective is built in steps. Total acquisition cost equals spending per prospect
times the beginning potential customers. Total loyalty cost equals spending per customer times the beginning
active customers.
Subtracting both from gross revenue gives net annual profit. Finally, each year's profit is discounted by dividing by
one plus the discount rate to the power of the year, and the sum of the discounted profits over the horizon is the
net present value, the metric the system maximises.

## Optimising Spend
> *TWOSPENDINGPLANSANDTHESO LV ERSET - UP*
Two spending plans over two years                                                                   Solver and the decision framework
Year one, 45,000 prospects                                      $5 loyalty                   $15 loyalty   Solver set-up                  Choice
Loyalty rate                                                    80%                          95%           Objective                      maximise total NPV
New customers (5% of 45,000)                                    2,250                        2,250
Variables                      acquisition and loyalty spend each period
Ending customers                                                6,250                        7,000
Constraints                    budget ceilings; minimum loyalty rate
Revenue                                                         281,250                      300,000
Acquisition cost ($10 each)                                     450,000                      450,000       1 estimate response curves and unit profit from transaction logs
Loyalty cost                                                    25,000                       75,000
2 test sensitivity: discount rates, market conditions, margins
Net profit, year one                                            −193,750                     −225,000
3 re-optimise the budget split as conditions change
Two-year NPV at 10%                          −285,000 (video)                       −320,000 (video)
Rebuilt                                      −285,897                               −320,248
allocation is not a one-off choice but a continuing analysis that links
year two (derived): profit −132,813 against −140,000; the video says                                         customer flows to long-term financial performance
"double" the loyalty spend to $15, but $5 to $15 is triple
the opening scene quotes a Solver result of $2.18 million for acquisition and

### the dearer plan lifts loyalty to 95% but lowers NPV: $50 of profit a
$3.02 million for VIP loyalty, but the working example does not derive it
customer cannot pay for the extra spend
(a $1 million quarterly budget is also used for illustration)
Solver then cuts acquisition to $3 a prospect and sets loyalty spend at $6,
which turns NPV positive (the value is not given); optimal is rarely maximum spend
*Figure 6.2 The $10 and 5%, the $5 and 80%, the 45,000 prospects, the $450,000, $281,000 and loss of nearly $194,000, the NPVs of −$285,000 and −*
$320,000, the $15 and 95% and the $3 and $6 are the video's; the year-by-year working is derived.

### Solver and a Worked Scenario
To find the best spending, the model is built in a computational tool such as Excel Solver. The objective cell is
total NPV, set to maximise. The decision variables are the acquisition and loyalty spending amounts for each
planning period. Realistic operating constraints are added, such as budget ceilings or minimum acceptable loyalty
rates, and Solver then evaluates combinations systematically to find the global maximum. Take a numerical
scenario. A retailer spends $10 per prospect on acquisition, achieving a 5% conversion rate, and $5 per customer
on loyalty, achieving an 80% loyalty rate in year one. The high up-front acquisition cost across 45,000 prospects
(50,000 less 5,000 customers) totals $450,000, while revenue is only about $281,000: 2,250 new customers and
4,000 kept customers give 6,250 at the end, an average of 5,625 and 5,625 × $50 = $281,250. After $25,000 of
loyalty spending, year one is a net loss of $193,750, which the video calls nearly $194,000. Discounting the losses
over two years gives a negative NPV of about −$285,000. What if loyalty spending is raised to $15 per customer?
The video says "double" it, but $5 to $15 is triple. The loyalty rate rises to 95%, but total loyalty costs surge and the
model shows the NPV worsens to −$320,000, because the $50 profit per customer cannot cover the extra loyalty
cost.
When Solver optimises the allocation, however, it lowers acquisition spending to $3 per prospect and tunes loyalty
spending to $6, and this balance turns the NPV positive (the video does not give its value or the response curves
behind it). The optimal strategy is rarely maximum spending.

### The Decision Framework
To apply optimisation well, managers follow a clear framework. First, estimate the response curves and unit profit
margins accurately from real transaction logs. Second, run sensitivity analysis across different discount rates and
market conditions, such as margins or acquisition costs. Third, re-optimise the budget split dynamically as
conditions change. Marketing allocation is not a static one-time choice but a continuous analytical process that
lines up customer flows with long-term financial performance.

## Optimising Spend
◈ KEY IDEA
The best financial solution is rarely to maximise acquisition spend, loyalty spend or raw customer volume. Annual
profit depends on the average active customer base, profit per customer and the total acquisition and loyalty spend,
and the aim is the highest net present value of profits over the whole planning period.
⚠ COMMON PITFALL
Believing that maximising the customer count maximises profit, or that more loyalty spend always helps when
margins are small.
◎ EXAM POINTER
Set up the transition model, link spend to rates through response curves, build profit and NPV, run Solver with
budget and loyalty constraints and re-run as conditions change.
◍ IN PRACTICE
Tripling loyalty spend from $5 to $15 raised loyalty to 95% but pushed NPV from −$285,000 to −$320,000.
QUICK RECAP · TOPIC 6
Customer flow: prospects flow in through acquisition spend; loyalty spend holds customers back from churn.
Uncapped prospects = market − customers; new = rate × prospects; kept = loyalty rate × beginning; average =
(beginning + ending) ÷ 2.
Net profit = average customers × $50 − acquisition cost − loyalty cost; NPV = discounted sum.
Plan one: −$193,750 in year one and NPV about −$285,000; plan two ($15, 95%) NPV about −$320,000.
Solver (maximise NPV under budget limits) cut acquisition to $3 and set loyalty at $6: a positive NPV.

### Module Summary, by Learning Objective
Organised the way the exam will test you, rather than in topic sequence.
LO           What you should now be able to do                                             Where it was covered
1          Understand how a retail business is valued                                    Topics 1 to 3 and 6 · Figs 1.1 to
3.3, 6.1, 6.2
2          Explain how expenditure should be made between acquiring new                  Topics 4 to 6 · Figs 4.1 to 6.2
customers and keeping existing ones
WEEK 13 · CONSOLIDATION

### The Module in Brief
Retail valuation reflects future liquid cash and not reported revenue. Unsold inventory locks up vital capital on the
shelves, depreciation is added back to net profit and expanding inventory drains working capital and cuts
spendable cash, while higher stock availability protects customer loyalty and future revenue; discounting the
annual cash flows reveals which policy maximises net present value. Identical current earnings often hide
different customer behaviour. Sustained customer loyalty builds the true foundation of enterprise value, so
physical customer numbers are projected before operating profit, discounting the cash flows establishes fair
business worth, net present value quantifies the future revenue gains and the uplift justifies up-front spending on
customer success. Historical accounting assets do not define business worth: true enterprise value comes from
the future cash flows generated by loyal customers. We project the kept customer cohorts, subtract acquisition
expenses and discount every remaining net cash flow to present value; the loyalty rate drives large swings in
sensitivity analysis, and realistic saturation curves then prevent overvaluing future customer acquisition.
Marketing spending does not scale in a straight line: customer response rates slow down and approach a fixed
market ceiling. Exponential functions capture this non-linear saturation, and rearranging the formula algebraically
lets responsiveness be estimated directly from current performance data. These response models feed straight
into the financial formulas, which compare the marginal gains of acquisition and loyalty spending and direct
capital towards the highest profit; connecting them to lifetime value moves finite budgets to the channels that
offer higher marginal returns. (The summary at the end of the optimisation video describes an unrelated risk topic

### and is not used; see the QA note.)
The Module Summary adds the applied picture. Data let us see how product availability and inventory
management change working capital and net financial value, estimate future customer revenue, operating profit
and discounted cash flows, judge the financial contribution of individual customers and segments to total
business value, and model acquisition and loyalty rates under different levels of marketing investment and Solver
finds the budget split between acquisition and loyalty. Five principles should be kept in mind when evaluating a
retail business. First, product availability and inventory management directly decide working capital needs and
cash flows, which govern business value. Second, customer value is fundamentally linked to the future streams of
revenue, operating profit and cash flow those customers produce. Third, overall retail business value can be
evaluated as the net present value of these expected future cash flows. Fourth, balanced acquisition and loyalty
efforts are critical drivers of the growth path of the customer base. Fifth, valuation must always put long-term
future financial value ahead of raw customer counts. Targeted acquisition spend decides how many brand-new
customers are added, and targeted loyalty spend decides how many existing customers carry into the next period;
both rates rise with more spending but keep approaching their ceilings, so extra dollars give smaller and smaller
gains. Every retailer has limited funds to split between acquisition and loyalty, annual operating profit depends on
the average active customer base, profit per customer and both spends and the primary aim is always to
maximise the net present value of profits over the whole planning period: the optimal solution rarely means blindly
maximising acquisition spend, loyalty spend or raw customer volume.
THEMODULE AT AGLANCE
From stock and customers to the value of a retailer
Cash                            Customers                                   Response                    Optimise
inventory and working             customer numbers, loyalty                    spend lifts acquisition    Solver splits the budget
capital decide spendable           and cost give cash flows                     and loyalty towards a      to maximise total NPV
cash and value                         and NPV                                      ceiling
valuation rewards future cash, not raw revenue, profit or customer counts
The best split of spend is rarely maximum acquisition or maximum loyalty
Figure M1 Cash, customers, response and optimisation: four steps from stock and customers to the value of a retailer.
WEEK 13 · CONSOLIDATION
Glossary and Self-Check
Term                                   Definition                                                                 Topic
Acquisition cost                       The up-front marketing spend needed to win each new customer               3
Acquisition rate                       The share of prospective leads converted in a period                       4
Churn                                  The loss of customers who end the relationship                             2, 4
Customer lifetime value                The total expected profit a customer gives over the whole relationship     4
Customer-based valuation               Business value from the discounted cash flows of the projected customer    2, 3
base
Depreciation                           A non-cash deduction, added back when finding cash flow                    1
Diminishing returns                    Each extra dollar of spend gives a smaller gain                            4, 5
Term                                   Definition                                                                 Topic
Discount rate                          The cost of capital and required return, reflecting risk                   3
Exponential response curve             Rate = ceiling × (1 − e−k × spend)                                         5
Inventory turnover                     How many times a year stock is sold; faster turnover needs less working    1
capital
Loyalty rate                           The share of existing customers who keep buying                            2 to 6
Marginal return                        The gain from the next dollar of spend                                     4, 5
Net present value                      The sum of future cash flows discounted to today                           1 to 3, 6
Response ceiling                       The highest rate that extra spending cannot pass                           5
Term                                   Definition                                                                 Topic
Responsiveness parameter               How fast a rate approaches its ceiling as spend rises                      5
(k)
S-curve                                Slow initial adoption, fast mid-phase growth, then saturation              3
Safety stock                           Extra stock kept to avoid stock-outs, at the price of working capital      1
Solver                                 The Excel tool that finds the decision values that maximise an objective   6
Stock-out                              A product being unavailable when a customer wants it                       1
Transition model                       The period-by-period rule for new, kept and ending customers               6
Working capital                        Current operating assets minus current liabilities                         1
WEEK 13 · CONSOLIDATION

### Self-Check
Ungraded practice. Answer from memory first, then check.
**Q1.** After-tax profit is $1,162,500 and depreciation $200,000. Find the cash flow, ignoring working capital, and say why
> depreciation is added back.
> $1,362,500. Depreciation is a non-cash deduction: it never left the bank.
**Q2.** Why can the aggressive stock policy create more value although its year-two cash flow is lower?
> Better availability keeps customers and lifts growth. Over five years the discounted gain ($5.5 million against $5.2 million)
> outweighs the working capital penalty.
**Q3.** A base of 5,000 customers wins 1,200 and loses 800. Find the ending base.
> 5,400. 5,000 + 1,200 − 800, a net gain of 400.
**Q4.** A retailer with 100,000 customers keeps 75% and acquires 10,000. Find the customers lost and the ending base.
> 25,000 lost; 85,000. 0.25 × 100,000; 100,000 − 25,000 + 10,000.
**Q5.** Find the present value of $1.8 million received in year two at a 10% discount rate.
> About $1.49 million. 1.8 ÷ 1.102.
**Q6.** Name the five stages of the customer-based valuation model and what raising loyalty from 70% to 80% added to NPV
> after a $50,000-a-year programme.
> Customers, revenue, operating profit, free cash flow, net present value; a net $60,000 ($245,000 against $185,000).
**Q7.** Spend is $120, the loyalty rate 85% and the ceiling 92%. Find k.
> About 0.0215. −ln(1 − 0.85 ÷ 0.92) ÷ 120 = 2.576 ÷ 120.
**Q8.** Using that k, predict the loyalty rate at $180 and comment on the gain.
> 90.1%. A 50% rise in spend adds only 5.1 points: diminishing returns.
**Q9.** With 45,000 prospects at $10 each, 5,000 customers kept at 80% for $5 each, a 5% acquisition rate and $50 profit a
> customer, find year-one net profit.
> −$193,750. Revenue 5,625 × $50 = $281,250, less $450,000 and $25,000.
**Q10.** Why is maximum spending rarely optimal, and what does Solver maximise?
> Returns diminish towards a ceiling, so extra spend can cost more than it earns. Solver maximises the total net present value of
> profits under the budget limits.
