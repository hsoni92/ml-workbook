# Week 8: Introduction to Retail Analytics

## Where this fits

Week 7 ended with a loop: plan, allocate, measure, adapt, audit, improve. It repeatedly said "measure against a standard", "find the root cause before you fix" and "do not trust one metric". It did not say how a manager gets trustworthy evidence from the thousands of records a store produces every day. That is the job of retail analytics, and this week starts the analytics half of the course: what analytics is, what data it works on, where the data comes from, how it is kept reliable, and how Excel turns it into charts a manager can act on. Weeks 9 to 13 then apply these foundations to allocation, forecasting, pricing, customers and valuation.

**Running thread.** The same flagship store. Weekend crowds are large, yet register receipts are falling; managers disagree about whether to add staff. The week follows how an analyst would settle that question: define it, gather and organise the data, check it for blind spots, protect its quality, and finally chart it.

## What you will learn

- Distinguish descriptive, diagnostic, predictive and prescriptive analytics, and follow the path from raw data to action.
- Organise transaction data along five dimensions and a merchandise hierarchy, and drill down to localise a problem.
- Choose data sources for a question, and state each source's blind spot.
- Explain how ETL, a warehouse, quality cycles and role-based access keep data usable.
- Pick the right Excel chart (column, stacked, pie, scatter, bubble, combo, pivot, histogram, Pareto) for a question and build it.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Retail analytics | Turning data into evidence for decisions | Using receipts to decide whether to add weekend staff |
| Descriptive / diagnostic / predictive / prescriptive | What happened / why / what is likely / what to do | Weekend sales up; premium buyers; forecast; restock plan |
| SKU (stock keeping unit) | The code that identifies one product | One model of blue LED lamp |
| Merchandise hierarchy | Products nested from SKU up to division | Lamp, table lamps, lighting, home furnishings, hard lines |
| Roll-up / drill-down | Move up to a summary / down to the detail | Division total, then one SKU |
| Market basket | Items bought together in one transaction | Paint with brushes |
| Internal / external data | From inside the firm / from the market around it | Till records / competitor prices |
| ETL (extract, transform, load) | Copying data from live systems, cleaning it, storing it in a warehouse | Nightly feed of tills into the warehouse |
| Data warehouse | Central store of cleaned data for analysis | One place holding sales, stock and loyalty history |
| RBAC (role-based access control) | Each role sees only the data it needs | Store manager sees local stock only |
| Pivot table / pivot chart | A summary of a large table without changing it / its linked chart | Sales by city and category |
| Histogram | Counts of numerical values grouped into intervals (bins) | How many purchases fall in each value range |

## Part 1: What analytics is for

### The value pipeline

At the flagship, weekend crowds stream in while receipts fall. Intuition says add cashiers, but intuition cannot say why shoppers leave empty-handed. Analytics replaces the guess with evidence. It reduces reliance on assumptions, though it does not remove judgement.

Value moves through a pipeline:

```mermaid
flowchart LR
  R[Raw data: receipts] --> I[Information: patterns] --> N[Insight: the reason] --> D[Decision] --> A[Action on the floor]
  A -.->|track the result| R
```

Raw receipts become information once structured (a weekend spike), insight once the cause is understood (why shoppers behave this way), a decision once managers act on the insight, and value only when the action happens. Tracking the result feeds new data back in, so models sharpen over time.

### Four types of analytics

Each type answers a different question. They complement one another, and not every problem needs all four.

| Type | Question | Illustration from the source |
| --- | --- | --- |
| Descriptive | What happened? | Weekend sales were \$50,000 |
| Diagnostic | Why did it happen? | Leisure shoppers buy premium goods |
| Predictive | What is likely to happen? | Forecast of about \$54,000 (8% above \$50,000), with uncertainty |
| Prescriptive | What should we do? | An optimisation model raises stock on chosen lines, weighing inventory cost and profit |

### Question first

Analytics must not begin with collecting data for its own sake. A sharp question, such as "why did foot traffic fall in particular regions?", points to the relevant data, prevents overload, picks the method and ties the result to a decision. A chain whose sales jump 40% every weekend still has to decide whether to order stock, add staff or run promotions; guessing means overstock or lost revenue.

### Two worked traces

| Step | Weekend surge | Loyalty management |
| --- | --- | --- |
| Descriptive | Saturday revenue up 43% | 30% of loyalty members have not bought in 60 days (churn risk) |
| Diagnostic | Weekend shoppers browse longer and buy premium goods | |
| Predictive | | Models score each customer's chance of returning |
| Prescriptive / decision | Restructure displays by Friday, senior staff at peak hours | Personalised offers to high-value shoppers |
| Result | 8% margin increase | 22% return within 30 days |

The source mentions both a 40% surge (the opening illustration) and 43% (the measured Saturday figure); they describe different examples.

### Matching depth to the decision

Analytics has to fit three organisational tiers: operational (store managers need real-time data to restock empty shelves), tactical (category managers use monthly trends to adjust promotions and pricing) and strategic (executives use multi-year forecasts for expansion and market entry). Analytics raises managerial judgement and does not replace it: algorithms give probabilities and recommendations, and managers weigh constraints, brand identity and market nuance.

**Bridge.** Analytics is only as good as the records beneath it. Part 2 looks at what those records contain and how they are organised.

## Part 2: The data behind the questions

### The transaction record and five dimensions

A modern retailer may record 50,000 transactions a day. Stored raw, this is an unreadable stream; the challenge is transformation, not collection. The atom is a single transaction record: transaction ID, date and time, store, SKU, quantity, unit price, discount and an optional customer ID.

Records are organised along five linked dimensions:

| Dimension | Holds |
| --- | --- |
| Product | What was bought (SKU) |
| Customer | Who bought, over time |
| Transaction | The financial and itemised detail of the event |
| Store or channel | Where, physical or digital |
| Time | When |

A daily revenue total shows how much entered the register and hides the drivers. With the five dimensions, analysts group by store, aggregate by category, filter by customer segment or compare periods.

### Hierarchy, baskets, customers and time

SKUs are nested in a merchandise hierarchy: SKU, subcategory, category, department, division. A blue LED lamp rolls up to table lamps, lighting, home furnishings and hard lines (durable non-apparel goods such as household equipment and appliances). **Roll-up** gives a divisional summary; **drill-down** isolates problem products.

A **market basket** (items bought in one transaction) shows cross-merchandising chances. When a loyalty ID is attached, purchases join into a customer timeline from which lifetime value, frequency and recency can be calculated.

**Time** needs care. A 10% rise over last week is misleading if last week was a holiday. Compare with comparable historical periods or multi-year rolling baselines.

### Worked drill-down: apparel down 8%

The department store sees total apparel sales fall 8%, which suggests no remedy. Drilling down the product hierarchy shows the fall is only in formal coats; casual wear is stable. Cutting by store channel shows it occurs only in northern stores. Cutting by time shows it began just after week three, which coincided with an unseasonal warm spell. A vague problem has become specific: adjust formal-coat inventory and promotions in northern stores.

### Sources of data and their blind spots

Revenue falls 20% in a month. Did interest vanish, did popular items sell out, or did poor service drive shoppers away? One sales figure cannot say, so the analyst combines sources.

| Source | Strength | Blind spot |
| --- | --- | --- |
| Point of sale (POS) | Accurate completed sales, exact values | No customer identity; cannot show unfulfilled demand |
| Inventory records | What was available | Say nothing about intent |
| Loyalty programme | Links purchases to individuals over time | Misses non-members |
| Digital logs (browsing, carts, abandoned checkouts) | Customer intent | Intent is not purchase |
| Reviews and service logs | Sentiment, quality complaints | Social media suffers self-selection bias |

The POS blind spot is the most important. When an item sells out, its transactions fall to zero, so strong demand looks like zero sales. Overlaying inventory on sales separates an availability problem from a real loss of interest. In the source scenario, trail-boot returns pile up while product pages get heavy browsing; high cart additions with low store inventory show that demand stayed strong and stock-outs halted sales.

Sources are also classed as **internal** (transaction logs, loyalty, inventory, service records: precise and immediately available) and **external** (demographic profiles, competitor prices, macroeconomic trends: the setting that shaped the results). Selection follows a question-first framework: state the precise question, decide the evidence needed, select only the sources that supply it. To diagnose a failed promotion, for example, combine POS response rates with competitor promotion data. Sources are then joined through unified customer and product keys: integration, not accumulation.

**Bridge.** With data organised and sources chosen, the next question is how analytics changes real decisions across the business.

## Part 3: Using analytics in decisions

### A network of functions

Week 7 treated six strategy areas as a network. Here retail operations are grouped into six functions: customer understanding, merchandise optimisation, store execution, supply chain management, marketing and growth strategy. A leak in one spreads: a uniform assortment in every store causes stock-outs in busy urban stores and excess stock in suburban ones.

Adding a new product line shows the chain of effects on four areas: customer demand (bigger baskets, more revenue), operations (shelf space, stock, resources), financial performance (inventory investment, carrying costs) and customer experience. If demand is more variable and inventory poorly managed, stock-outs and carrying costs can wipe out the benefit. Analytics lets managers compare benefits with costs before committing. Without it there are two failure modes: data silos (a campaign drives traffic while the warehouse is empty) and reactive decisions.

### Worked case: is demand weak?

A grocery retailer's store A (suburban) has lost sales steadily for six months; store B (urban) keeps growing. Descriptive reporting calls A a low-demand site and executives want to cut inventory investment. Analysts form a hypothesis and combine demographics, inventory, assortment and competition. Four findings:

1. A serves suburban families who buy bulk staples; B serves young professionals who buy convenience items.
2. Both stores carry the same assortment.
3. Inventory logs show severe stock-outs of family-pack items at A.
4. A family-focused competitor opened half a mile away four months ago.

The cause is an assortment mismatch worsened by stock-outs and competition, not weak demand. The fix: move 20% of floor space from speciality single-serve items to bulk family staples, and set safety stock and reorder points by weighing stock-out risk, holding cost and demand variability. Within three months sales rose 11% and stock-outs fell below 2%. A dashboard compares actual sales with the predicted trajectory and raises a diagnostic alert on deviation. This is the loop of predict, act, measure, refine, and it is the week 7 "measure and adapt" step in practice.

## Part 4: Keeping the data reliable

Decisions like store A's depend on records that can be trusted. Imagine 50,000 purchases containing duplicate transactions, missing product codes and ambiguous prices: volume without structure breeds broken orders and lost trust. A retail information system unifies collection, integration, quality checks and storage.

| Practice | What and why |
| --- | --- |
| Systematic collection | Continuous gathering builds a historical baseline that exposes seasonal patterns and early shifts; ad hoc collection after a problem leaves gaps |
| Record linking | Tills, stock and loyalty systems hold the same person under different keys; bridge them with verified email or loyalty tags, and map item codes to merchandise categories |
| ETL to a warehouse | A recurring extract, transform and load process standardises formats and loads clean data into a warehouse, so heavy analytical queries do not slow the checkouts |
| Quarterly cleansing | Data decays as customers move and product lines change; automated and manual checks find duplicates, outdated contacts, inactive accounts and field errors |
| RBAC and privacy | Store managers see detailed local inventory, category managers multi-store trends, compliance officers sensitive personal details |

Data freshness measures quality over time:

$$\text{Data freshness} = \frac{\text{recently validated records}}{\text{total records}}$$

Three misconceptions to avoid: more data is not better decisions (noise hides signal), system data is not flawless, and history matters. A three-month sales surge read alone suggests booming demand and heavy orders; a multi-year view shows a predictable annual seasonal peak.

**Bridge.** The data is now organised, selected and trustworthy. The last part is showing it, with the tool most managers already have.

## Part 5: Showing the data in Excel

### Why visualise, and why Excel

Rows of numbers hide patterns. Charts, heat maps and dashboards help leaders spot patterns, judge store performance, track inventory turnover and read buying behaviour quickly. Excel stays the backbone of day-to-day retail analytics because it is on almost every manager's workstation, needs no specialised development, is familiar, links through Power Query and Power Pivot to ERP systems (SAP, Oracle) and SQL databases, and needs no extra licences.

### Choosing the chart

Match the chart to the question:

| Question | Chart | Excel route |
| --- | --- | --- |
| Compare values across categories | Clustered column | Insert, Column or Bar, 2D Clustered |
| What makes up a total, and how that changes over time | Stacked column | Insert, Column, 2D Stacked |
| Each category's share of one total | Pie, pie of pie | Insert, Pie |
| How two numbers relate | Scatter | Insert, Scatter |
| Add a third variable | Bubble (size = third variable) | Insert, Scatter, Bubble |
| Series on very different scales | Combo with secondary axis | Insert, Combo |
| Slice a large table by fields | Pivot chart | Insert, PivotChart |
| Distribution of numbers; biggest groups first | Histogram, Pareto | Insert, Histogram or Pareto |

### Clustered column

The data must come first: clear headers (region in column A, quarterly sales in USD in B to E) with clean values below. Then:

1. Select the whole range, headers included, because Excel uses headers to label series.
2. Insert, Recommended Charts or Insert Column or Bar Chart, then 2D Clustered Column.
3. Format with three buttons: plus (chart elements such as title, labels, legend, trendline), paintbrush (styles and colours) and filter (series are the regions, categories are the quarters). Quick Layout in Chart Design reorganises elements.
4. If labels overlap, select them, Format Data Labels, Text Options, rotate text 270 degrees.

The chart follows the data: changing D3 from 44,000 to 20,000 lowers its column at once.

### Stacked and pie charts

A stacked column shows each period as one column divided by product (four quarters, three products, with the quarterly total in column E not plotted). Click a data label once to select the series, twice for one label. The 2D stacked option shows amounts that add up; the 100% stacked option makes every column the same height and shows shares only.

A pie shows each category's share of a total. Add labels, then Format Data Labels: tick Percentage, clear Value, clear Leader Lines if unwanted. A pie of pie draws the last three figures of the range in a smaller second pie, for a category with sub-parts such as three types of books. Set Second Plot Size near 60% (100% equals the first pie) to show it is a subset.

### Scatter, bubble, filled map and combo

Advertising spend on the x axis and sales revenue on the y axis in a scatter shows whether they move together. A bubble chart needs at least three variables; the third, such as customer rating, sets bubble diameter. A filled map shades places (states, countries, regions) by a value. When revenue dwarfs a margin percentage, the smaller series flattens; in a combo chart assign the percentage to a secondary axis and show it as a line, so both are readable.

### Pivot tables and pivot charts

A pivot table summarises thousands of rows without changing the source; a pivot chart is its visual form, and a change in either shows in the other. Choose Insert, then PivotChart alone or PivotChart and PivotTable, preferably on a new worksheet. The field pane has four areas: axis (categories), legend (series), values and filters. In the source example, store city goes on the axis, category in the legend and total sales in values:

| City | Electronics | Groceries | Total |
| --- | --- | --- | --- |
| Delhi | 6,499 | 720 | 7,219 |
| Mumbai | 2,998 | 140 | 3,138 |
| Ahmedabad | 2,398 | none | 2,398 |

Check: 6,499 + 720 = 7,219 and 2,998 + 140 = 3,138. Payment mode as a filter shows cash only, or card and UPI together. Putting zone above city groups the cities (East: Kolkata; North: Delhi; South: Bangalore, Chennai, Hyderabad; West: Ahmedabad, Mumbai, Pune). Value Field Settings, Show Values As, percentage of row total gives each category's share of its row:

$$\text{Delhi electronics} = \frac{6{,}499}{7{,}219} = 90.03\% \qquad \text{Delhi groceries} = \frac{720}{7{,}219} = 9.97\%$$

Slicers (PivotChart Analyse, Insert Slicer) turn fields such as zone, city, category and payment mode into buttons that filter chart and table together.

### Histogram and Pareto

A histogram groups numerical data into intervals (bins); bar height is the number of values in the bin, showing shape, spread and pattern. It differs from a bar chart:

| | Histogram | Bar chart |
| --- | --- | --- |
| Data | Numerical | Categorical |
| Groups | Intervals (bins) | Categories |
| Bars | Touch | Separated |
| Shows | Distribution | Comparison |

In the source example the values run from 503 to 981. Excel sets a bin width of 140, giving four bins (the axis runs to 1,063, where the last bin ends). Right-click the axis, Format Axis, Axis Options changes the width or the number of bins. Checking by hand, $(1{,}063 - 503) = 560$:

| Bin width | 560 divided by width | Bins |
| --- | --- | --- |
| 140 | 4 | 503-643, 643-783, 783-923, 923-1,063 |
| 70 | 8 | (the source speaks of seven) |
| 35 | 16 | 503-538, 538-573, 573-608, ... |

A bin includes its upper edge and starts above its lower edge, so 538 falls in the 503-538 bar.

A Pareto chart plots bars in descending order of frequency with a cumulative percentage line on a secondary axis, to show which groups matter most. In the example the 783-923 group (frequency 18) comes first, then 503-643.

## How the pieces connect

Ask a sharp question (Part 1), organise and choose data (Part 2), apply it to cross-functional decisions and keep monitoring (Part 3), keep the data reliable (Part 4) and show it (Part 5). The final step is the one that counts: interpret the output and act. Week 9 uses these tools to decide where to put resources.

```mermaid
flowchart LR
  Q[Sharp question] --> G[Gather sources]
  G --> P[Prepare and link]
  P --> S[Show in Excel]
  S --> A[Act and track]
  A --> Q
```

## Common mistakes

- Collecting data first and looking for a question later.
- Comparing this week with last week without checking the calendar.
- Reading zero sales as zero demand when the item was out of stock.
- Reading falling sales as weak demand without checking stock-outs, assortment and competition.
- Treating data cleaning as a one-off task.
- Leaving headers out of the selected chart range.
- Confusing stacked with 100% stacked, or plotting a percentage and a large money total on one axis.
- Using a bar chart for numerical distributions, or placing a boundary value in the wrong bin.

## Quick recall

**Q:** Four analytics types? **A:** Descriptive, diagnostic, predictive, prescriptive.
**Q:** Five dimensions of retail data? **A:** Product, customer, transaction, store or channel, time.
**Q:** POS blind spot? **A:** Unfulfilled demand when an item is out of stock.
**Q:** What does ETL do? **A:** Extracts, transforms and loads data into a warehouse, protecting checkout speed.
**Q:** Delhi pivot row shares? **A:** 90.03% electronics, 9.97% groceries.
**Q:** When is value created in the pipeline? **A:** When managers act and track the results.

## One-line summary

Retail analytics starts from a business question, structures transactions across five dimensions and integrated sources, keeps data reliable through ETL and quality cycles, and uses Excel charts and pivots to make patterns visible for decisions that are then monitored in a loop.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **D-D-P-P** (the four types)
- **D**escriptive: what happened?
- **D**iagnostic: why did it happen?
- **P**redictive: what is likely next?
- **P**rescriptive: what should we do?

### Catchy Acronyms & Visual Hooks

| Concept | Mnemonic / Hook | Quick meaning |
| --- | --- | --- |
| 4 analytics types | **D-D-P-P** ("Data Diagnoses, Predicts, Prescribes") | Descriptive, diagnostic, predictive, prescriptive |
| 5 data dimensions | **P-C-T-S-T** ("Products, Customers, Transactions, Stores, Time") | **P**roduct, **C**ustomer, **T**ransaction, **S**tore or channel, **T**ime |
| Data preparation | **GIGO** ("garbage in, garbage out") | Clean duplicates, missing values and bad fields before analysing |
| Chart choice | Compare = column, parts = stacked or pie, relation = scatter, spread = histogram | Match the chart to the question |
