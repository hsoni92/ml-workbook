# Week 5: Store Management

## Where this fits

Week 4 built the organisation: who does which task, and how people are hired and led. This week asks what those people actually manage once the store is open. A store has a fixed amount of space, a building that wears out, stock that has to be in the right place, theft to prevent, payments to accept and functions that might be better done by someone else. It also has the goods themselves, which have to be chosen, checked, reordered and, when customers send them back, recovered. Week 6 then turns outward to how the store communicates with customers.

The chapter is arranged as a path from the shell of the store to the goods flowing through it:

1. The physical store: its space, its upkeep and its energy use.
2. Protecting what is inside: visible stock, loss prevention, insurance, payments and outsourcing.
3. Choosing and checking merchandise: categories, receiving, vendor scores.
4. Keeping stock flowing: reordering and returns.

The running thread is a regional grocery store, the kind used in several of the source examples. Other examples (a bookstore, a clothing retailer, an electronics seller) appear where the source uses them, and are labelled.

## What you will learn

- Judge whether a store format and its space allocation earn their rent.
- Split a facilities budget across maintenance, energy savings and renovation.
- Explain inventory visibility and use ABC analysis, turnover and GMROI.
- Design loss prevention and compare in-house credit, card acceptance and outsourcing with numbers.
- Run category management and pick a receiving method and a vendor.
- Calculate a reorder point and an economic order quantity, and plan how to handle returns.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Operations blueprint | A list of every operating function, its characteristics and its timing | Receiving, stocking, checkout, cleaning |
| Prototype store | A uniform template for building new stores | Same layout and rules in every outlet |
| Sales per square foot | Revenue earned for each square foot of floor space | Measures how hard space works |
| Inventory turnover | How many times average inventory is sold and replaced in a year | Produce turning 50 times |
| Inventory visibility | Knowing the location, condition and allocation of every item (stock keeping unit, SKU) | System says 5 in stock; where are they? |
| GMROI | Gross margin return on inventory investment: gross profit per dollar of inventory at cost | Tests whether turnover makes up for thin margin |
| Shrink | Inventory lost to theft, error or damage | Employee theft and paperwork mistakes |
| Cannibalisation | A promotion on one item takes sales from its substitutes | A soda price cut hurts two other drinks |
| Lead time | Whole time from placing an order to having goods on the shelf | Supplier processing plus transit |
| Reorder point (ROP) | Stock level that triggers an order | 159 units for the T-shirt |
| Economic order quantity (EOQ) | Order size with the lowest ordering plus holding cost | About 427 units |
| Reverse logistics | The backward flow of returned goods | Customer returns, recalls |

## Part 1: The physical store

### Space: format, size and allocation

Rent is charged on every square foot whether it sells goods or not, so the decisions about format, size and layout are made before opening. Retailers start with an operations blueprint, which lists every function the store must perform, its characteristics and its timing. The blueprint guides store format: site, construction, size and internal layout. A growing chain has to choose between standard stores (cheap to build and quick to copy) and local customisation. Two tools sit at the standard end: a prototype store (a uniform physical template with standard layout and operating rules) and rationalised retailing (central control combined with strict operating procedures in all outlets). Both reduce construction cost and allow rapid replication, at the price of local flexibility, which is the same standardise-versus-flex trade-off seen for chains in Week 4.

Size does not decide performance. A Trader Joe's store of about 12,000 sq ft, curated and built on fast-selling private label items, earns exceptional sales per square foot. A Walmart supercenter of about 180,000 sq ft offers a deep range at low margins and has moderate sales density. To judge any space, use two measures together: sales per square foot (revenue density) and inventory turnover (how often stock is sold and replaced in a year). Together they show whether a category earns its rent.

Space is then divided by one of two approaches:

| Approach | Starts from | Works toward |
| --- | --- | --- |
| Top-down | Total store area, split into category percentages from corporate targets | Product layouts |
| Bottom-up | Each product's performance and the shelf space it needs | Category and store layout |

Mature retailers run both and reconcile them. If corporate planning gives a category 10% of the space but local transaction data shows only 4% is needed for the items customers actually buy, the 6-point gap is an inefficiency: investigate the underperformance or move slow items to the online channel.

**Worked example: an urban grocery format.** A national grocery chain's suburban stores average 40,000 sq ft at \$50 per square foot per year:

$$40{,}000 \times 50 = \$2{,}000{,}000 \text{ rent.}$$

In the city, parking is limited and customers want quick 20-minute trips, so an optimised 15,000 sq ft store is planned:

$$15{,}000 \times 50 = \$750{,}000 \text{ rent.}$$

Quick-response replenishment (explained in Part 4) lets the smaller store restock often, and curating fast sellers lifts sales density. A smaller store risks reducing choice, but with online fulfilment as an endless aisle the store can shrink further; checkout-free Amazon Go stores under 3,000 sq ft are cited with densities of up to \$2,000 per square foot. Size and performance have been decoupled.

A store is built; it must now be kept in working order, which draws on a limited budget.

### Upkeep: maintenance, energy and renovation

The store is a living asset, and three layers of spending compete for one capital budget:

| Layer | What it is | Accounting |
| --- | --- | --- |
| Maintenance | Continuous short-term work that preserves interior and exterior | Operating expense |
| Energy management | Optimising utility use, one of the largest controllable operating costs | Operating expense |
| Renovation | Periodic major investment that modernises the store | Capital expenditure: on the balance sheet and depreciated over its useful life |

Maintenance is value-preserving, not just cost. Painting, filter changes and timely repairs delay decay and avoid early capital outlay. The layers form a loop: clogged filters make systems work twice as hard, energy use and wear spike, and a neglected task becomes an energy crisis and then an unplanned renovation.

To decide what to do first, rate tasks by customer visibility and operational urgency. High-impact emergencies (a safety hazard, failed air conditioning) are handled now; high-impact preventive work (scheduled painting, lighting retrofits) is planned; low-impact items are triaged. Energy actions run from tactical (switch off idle equipment, smart temperature controls, change filters: little capital and quick payback, but savings erode if people stop complying) to strategic (building management systems, efficient refrigeration, solar: years to pay back but permanent, automated savings). A renovation follows six steps: diagnose condition and traffic; build a financial model of revenue gain or cost reduction; set scope (cosmetic refresh or structural redesign); plan business continuity (phased work while open or temporary closure); hold a capital reserve from a small share of annual revenue; set KPIs to track return on investment.

**Worked example: the regional grocery.** The manager has a compressor running constantly, a lighting bill up 15% year on year and worn, unsafe produce-aisle flooring, with a capital budget of 60,000 (the source gives no currency; dollars are assumed).

| Step | Spend | Result |
| --- | --- | --- |
| Tactical: deep-clean refrigeration coils, replace filters (\$500), motion-sensor lighting in stock rooms (\$2,000) | \$2,500 | Saves \$400 a month; payback $2{,}500 \div 400 = 6.25$ months |
| Strategic: the savings fund an energy audit, which finds the compressor near failure; buy a computerised building management system | \$12,000 | Saves a further \$500 a month (a 24-month payback, computed) |
| Renovation: cosmetic refresh of produce flooring, done in phases on off-peak nights | \$45,500 remaining ($60{,}000 - 2{,}500 - 12{,}000$) | Safer floor, no daytime disruption |

The quick wins generated the cash and knowledge that paid for the structural fixes. Space and building are set; the next concern is what sits inside the building.

## Part 2: Protecting what is inside

### Inventory visibility, ABC analysis and data accuracy

A customer orders online for same-day pickup and gets a confirmation, but the item is buried in a back warehouse where staff cannot reach it. Another customer finds the shelf empty. One afternoon, two lost sales and damaged trust: the system showed stock that was invisible or misallocated. This is why inventory management is more than counting. Visibility means knowing the location, physical state and allocation status of every SKU across the network. Without it, systems overstate available stock and replenishment goes wrong.

Stock moves from suppliers to distribution centres, to stores or fulfilment points and on to customers. Each location needs enough to cover demand during replenishment lead time: too little means stock-outs, too much raises holding cost. On the shop floor, too much stock cuts display space and raises damage; too much in the back room means frequent, labour-heavy restocking.

Because attention is limited, ABC analysis sorts items by their share of sales value, following the Pareto (80/20) pattern:

| Tier | Share of products | Share of sales | Control |
| --- | --- | --- | --- |
| A | About 20% | About 80% | Daily monitoring, high safety stock, automated rapid reordering; prime eye-level space |
| B | About 30% | About 15% | Moderate weekly control |
| C | About 50% | About 5% | Minimal monthly attention; kept for assortment depth, with little overhead |

Two measures test the result. Turnover is described above. GMROI is gross profit per dollar invested in inventory. The grocery illustration contrasts fresh produce (low margin, about 10%, but turning 50 times a year, GMROI about 5.56) with speciality items (higher margin, about 40%, turning only 4 times, GMROI about 2.67). Check: margin over cost times turns gives $0.10 \div 0.90 \times 50 \approx 5.56$ and $0.40 \div 0.60 \times 4 \approx 2.67$ (the margins and this check are computed here; the source states only the two results). High turnover can make up for thin margin.

All of this rests on accurate records. If the system does not match the shelves, reorders trigger late, EOQ calculations are wrong and online fulfilment fails. Leading retailers replace the disruptive annual physical count with continuous cycle counting: a small portion of stock counted on a rolling basis.

Knowing where stock is does not stop it leaving without payment.

### Loss prevention and insurance

Losses come from shoplifters, but also from employee theft, administrative errors and damage; the source says internal theft and errors make up over half of retail losses. A retailer losing \$50,000 of merchandise a year could prevent part of it by design choices made before opening. Three pillars work together, and weakness in any one weakens the whole:

| Pillar | Idea | Example |
| --- | --- | --- |
| Strategic design | Built into the floor plan before opening; hard to reverse | Entrances and exits in direct sightlines of checkout; uniform LED lighting with no shadows |
| Layered systems | Redundant measures so one backs up another | An alarm or alert cashier covers a bypassed security tag |
| Clear communication | A culture where consequences are explicit to staff, customers and vendors | Visible policies, consistently enforced |

Budgets are limited, so intensity varies by zone:

| Zone | Measures |
| --- | --- |
| Entrances, exits, point of sale | POS machines close to the cashier, security cables, unobstructed sightline for cashier and CCTV |
| Dressing rooms | Limited item counts, active attendants |
| Loading docks | Strict access control, background checks for new hires |

Security protects both merchandise and people. Insurance covers what is left: property damage, liability, employee injury, theft and business interruption. Without business-interruption cover, a fire could bankrupt a retailer even if its inventory is fully insured. Premiums are not fixed: non-slip flooring, documented maintenance and staff safety training lower the risk profile, and underwriters reward the documentation with lower premiums. So smart security spending pays twice, by preventing loss and by cutting insurance cost.

Stock and goods are protected. The next money question is how customers pay.

### Credit and payment management

Digital payments are rising, yet cash still needs strict handling, and every payment method carries fees, security cost and operational risk. Credit management is the deliberate system of assessing creditworthiness so credit is extended responsibly. Five decisions make up the plan: which forms of payment to accept; who administers credit, in-house or a third party; customer eligibility rules; credit terms and payment windows; how late payment and non-payment are handled.

Credit lifts sales but brings fees, administration, bad debts and fraud. Card fees typically run from 1.5% to 5% of sales: lower for high-volume businesses that negotiate, a real margin erosion for small ones. In-house credit means screening, managing and collecting yourself: you carry all bad-debt risk but keep fees low and keep control. A processor (such as Visa or a fintech platform) charges more per transaction but takes over the operations and the default risk. Eligibility screening uses credit scores, income verification and payment history to set risk tiers: lenient screening lifts sales but bad debts skyrocket; strict screening nearly eliminates bad debt but turns away good customers. The best setting depends on margins. In India, a study of micro, small and medium retail outlets reports 74% of transactions in the 29 largest cities as digital, with UPI and cards dominating groceries and personal grooming, but cash persists, so retailers support both.

**Worked example: a Bangalore grocer accepting cards.**

| Step | Working | Value |
| --- | --- | --- |
| Extra sales | Cards bring 20% more customers | \$20,000 a year |
| Gross profit | 10% of \$20,000 | \$2,000 |
| Processing fees | 3% of \$20,000 | \$600 |
| Net benefit | \$2,000 − \$600 | \$1,400 |

Accepting cards pays here. Counting the extra sales without deducting fees would overstate the gain.

### Outsourcing: who does the work

Each of the functions above (warehousing, payments, IT) can be done internally or handed to a specialist, the make-or-buy idea from Week 4. Owning everything gives full control but ties up capital in fixed costs, and the overhead stays when sales fall. Retailers therefore separate core functions (product design, brand strategy, customer experience: they differentiate and build loyalty) from non-core ones (warehousing, shipping, transaction processing: necessary, but not a source of difference) and outsource the latter, turning fixed cost into variable cost. A specialist is cheaper through scale: a retailer's own warehouse carries 100% of its fixed costs, whereas an independent logistics provider's public warehouse spreads them across, say, 30 retailers.

**Worked example (a mid-size clothing retailer with three stores and an online shop).**

| In-house | Cost | Outsourced | Cost |
| --- | --- | --- | --- |
| Warehouse rent | \$60,000 | Freight forwarder (warehousing and shipping) | \$250,000 |
| Logistics salaries | \$400,000 | Cloud provider (IT infrastructure) | \$30,000 |
| E-commerce servers | \$80,000 | | |
| Total | \$540,000 | Total | \$280,000 |

Saving: $540{,}000 - 280{,}000 = \$260{,}000$ a year. The parity problem tempers this. If a direct competitor uses the same forwarder, both cut costs and match delivery speed, and within months neither has an advantage. The saving should be reinvested in core areas such as customer experience or product innovation.

To decide what to outsource, rate each activity on strategic importance and operational complexity. Basic IT infrastructure (low importance, high complexity) is a good candidate; customer data analytics (high importance, high complexity) is kept in-house. Do it in phases: first basic physical infrastructure (servers, warehouses), then standardised support processes (transaction and tariff paperwork), then other non-core processes. Outsourcing transfers execution, never accountability: the retailer remains fully responsible for the customer experience and brand.

The store is built, kept up, protected and funded. Part 3 turns to what is on its shelves.

## Part 3: Choosing and checking merchandise

### Category management

Customers look for solutions, not single products. A beverage section has 20 products across eight brands, each variant a stock keeping unit (SKU). If Brand A's 12-ounce soda drops 20% in price, its units rise 20% as expected, but Brand B's soda and Brand C's cola, which customers see as substitutes, each lose 10%. The source reports category volume up 2.5% but category profit down \$68.40 (base figures not shown, so unchecked). That is cannibalisation: a win for one SKU is a loss for the category.

So the unit of analysis becomes the merchandise category, a set of items customers see as substitutes. A brand manager maximises one brand, even at competitors' expense. A category manager is a retailer employee who oversees all brands with no brand bias and optimises assortment, price and shelf space for total category sales and profit. The work follows an eight-step cycle, steps 1 to 5 planning and analysis, steps 6 to 8 execution and monitoring:

| Phase | Step | Cereal category (60 SKUs) |
| --- | --- | --- |
| Planning and analysis | 1 Vision | Be the preferred local store for healthy, convenient breakfast |
| | 2 Definition | All 60 SKUs, grouped as organic, kid-focused or family-sized |
| | 3 Role | A routine category with destination potential in health options |
| | 4 Assessment | Organic segment growing fast, but no affordable options |
| | 5 Scorecard | Measurable targets for category sales and gross margin |
| Execution and monitoring | 6 Strategies | Expand organic; put high-margin organic cereals at eye level |
| | 7 Tactics | Delist the five slowest traditional SKUs; add three private label organic cereals under \$5 |
| | 8 Review (90 days) | Sales up 12% (target 15%, so missed), gross margin up to 32%; results feed the next assessment |

Retailers often name a leading manufacturer category captain (for example Procter and Gamble for Kroger's household cleaners), which brings data and expertise but also a conflict of interest, since it favours its own brands. If a captain suggests delisting a competitor's generic pain reliever, test it against your category KPIs. If the generic's margin is 8% but it outsells the captain's branded product three to one, keeping it may maximise category profit. The captain advises; the retailer decides.

Once the assortment is chosen, goods start arriving, and each delivery has to be checked.

### Evaluating merchandise

Inspecting everything is rarely possible. A delivery of 1,000 fragile plates and 50 diamond rings shows why: checking every plate costs more than it earns, but skipping the rings risks a flawed or counterfeit stone. Match the checking effort to the economic risk of the product.

| Receiving method | When it fits | Example |
| --- | --- | --- |
| Inspection | 100% check of high-value, unique or fragile goods | 50 rings at \$8,000 to \$15,000 each, \$400,000 to \$750,000 in total; a gemmologist checks authenticity, clarity, settings |
| Sampling | High-volume, moderate-value, perishable or breakable goods: check a random sample, decide for the batch | A £10,000 weekly tomato shipment (the source's only non-dollar figure); sample 100, accept if fewer than five are defective |
| Description buying | Standardised product, flawless supplier: no physical inspection | 5,000 pairs of basic white socks at \$0.80 from a trusted supplier |

Three tools then close the loop. ABC analysis (Part 2) decides how closely each item is watched. Actual-to-plan compares actual with planned sales (the source also calls it sell-through analysis):

$$\text{Actual-to-plan} = \frac{\text{actual} - \text{planned}}{\text{planned}} \times 100$$

Milk planned at 500 units and sold at 650: $(650-500)\div 500 \times 100 = +30\%$, a sign to replenish. Speciality cheese planned at 50, sold 20: $(20-50)\div 50 \times 100 = -60\%$, a case to review stock and consider markdowns.

Multi-attribute vendor scoring picks suppliers: choose criteria (cost, delivery speed, quality), weight them by current needs so weights total 100%, score each vendor from 1 to 10 on each criterion, and sum weight times score:

$$\text{Vendor score} = \sum_i w_i \times \text{score}_i$$

For holiday goods with a very short selling window, speed is weighted 35%, quality 25% and cost 40%. Vendor A (cheap but slow, spotty quality) scores 7.35 and Vendor B (slightly dearer, fast, reliable) scores 8.73, so B wins. The individual 1-to-10 scores are not given in the source. The vendor scorecard then informs the next buying cycle, moving the manager from firefighting to planning.

Goods are chosen, checked and selling; they now need to be replaced at the right moment.

## Part 4: Keeping stock flowing, forward and back

### Reordering: when and how much

Replenishment is a tug of war. A water bottle selling at record pace has three days of stock left. Bulk ordering ties up capital and room; frequent small orders raise freight and admin cost. Order too much and holding costs spike; order too little and shelves go bare. Four factors matter: lead time (the entire time from ordering to goods on the shelf, including internal processing and supplier transit), turnover rate, financial outlays and the holding-versus-ordering trade-off. Holding cost includes rent, insurance, damage and obsolescence; ordering cost includes freight, customs and admin labour. A long lead time means ordering far ahead, and for a fast seller one day's delay can lose hundreds of sales.

Two answers cover the two questions. The reorder point says when:

$$\text{ROP} = (\text{average daily sales} \times \text{lead time}) + \text{safety stock}$$

Fast-moving bread with a five-day delivery window and slow speciality flour with a ten-day window have very different points. The economic order quantity says how much. Total annual cost is holding plus ordering cost: as order size rises, holding cost rises and ordering cost falls, so the total is a U-shaped curve and EOQ is its lowest point.

**Worked example: a T-shirt.** Sales 10 a day, ordering cost \$50 per order, holding cost \$2 per unit a year, 14-day lead time, daily demand standard deviation 3, 95% service level ($z = 1.65$).

| Quantity | Working | Result |
| --- | --- | --- |
| Annual demand | $10 \times 365$ | 3,650 |
| EOQ | $\sqrt{2 \times 3{,}650 \times 50 \div 2}$ | about 427 |
| Lead-time demand | $10 \times 14$ | 140 |
| Safety stock | $1.65 \times 3 \times \sqrt{14}$ | about 19 |
| Reorder point | $140 + 19$ | 159 |

The source states 427, 19 and 159; the formulas shown are computed checks. When stock drops to 159 units, order about 427.

Speed can lower cost. In the source's worked decision, an online retailer sells 50 units a day with seven-day standard shipping at \$40 an order. Overnight delivery costs \$8 more per shipment but cuts lead time to one day and average inventory to about 100 units, and total annual cost falls. The source's dollar figures are garbled, so only this structure is kept. Quick response delivery systems (QRDS) formalise it: sales and inventory data are shared with suppliers, who ship smaller, more frequent orders, which shortens lead times, reduces demand uncertainty and lowers average inventory and ordering cost, compared with weekly or monthly batch orders. At enterprise scale, strategy is segmented by sales velocity and holding cost:

| Segment | Strategy |
| --- | --- |
| High volume, high value (popular electronics) | Rapid regional hubs, frequent delivery, minimal safety stock |
| Low volume or customised, costly to hold | Ship directly from the manufacturer, accept longer lead time |
| Low volume, low holding cost | Consolidate into scheduled batches to cut ordering and transport effort |
| High volume, lower holding cost | Larger, less frequent orders |

Stock moves forward from supplier to customer. Some of it comes back.

### Reverse logistics: recovering value from returns

The forward supply chain is a predictable machine moving goods in one direction to many destinations. The reverse flow goes from many origins back to a few central points, is triggered by customers rather than planners (dissatisfaction, defects, overstock) and is hard to predict, which is why a forward network adapted for returns fails. Return rates are 5 to 10% in physical retail and 15 to 30% online, and the market is valued at \$768.59 billion in 2023 and projected to reach \$1.17 trillion by 2032, so it is a strategic system, not a minor cost.

Agree rules before returns happen, to avoid disputes between partners: return period, condition requirements, refund amounts and fees, who pays shipping, documentation, repair or replacement arrangements and employee authority. A retailer might allow 30-day returns while the manufacturer offers a 12-month warranty, with shipping paid first by the retailer and reimbursed by the manufacturer.

Then route each item to its highest-value outcome (product disposition), by condition, demand and repair cost:

| Condition | Disposition |
| --- | --- |
| Pristine, unopened | Resell as new |
| Minor damage, high demand | Refurbish and resell |
| Under warranty, cheap to fix | Repair |
| Low demand | Liquidate through a closeout firm |
| Negative salvage value | Recycle or dispose |

Three cases (the source's electronics and clothing examples):

| Case | Outcome |
| --- | --- |
| Unopened \$1,200 laptop returned in 15 days | Shipped back for \$15, restocked and sold at \$1,200: net loss \$15 |
| \$800 phone with a manufacturing defect | Replaced at once; defective unit returns under supplier terms and the manufacturer reimburses \$500 of wholesale cost: net loss \$15 of shipping |
| 2,000 winter coats costing \$60 (retail \$150), unsold after 60 days | No buyback; holding costs \$10,000 a quarter. A closeout firm offers \$30 a unit: $2{,}000 \times 30 = \$60{,}000$ against \$120,000 of cost, a 50% loss, still better than dead stock |

Speed matters. Company A takes 30 days and recovers 30% of value; Company B takes 5 days and recovers 85%. On \$1 million of returns:

$$0.85 \times 1{,}000{,}000 = \$850{,}000 \quad\text{versus}\quad 0.30 \times 1{,}000{,}000 = \$300{,}000,$$

a difference of \$550,000. Amazon uses centralised return centres and machine-learning routing; Apple runs a closed-loop trade-in that routes 35% of devices to resale, 40% to parts harvesting and 25% to recycling; fast-fashion brands such as Zara agree buyback terms with suppliers upfront.

## How the pieces connect

The store's shell comes first: space is judged by sales density, and upkeep is funded in a sequence of quick wins and structural fixes (Part 1). Inside it, stock must be visible and tiered by importance, theft and insurance limit losses, payment methods are costed, and non-core work goes to specialists whose cost savings must be reinvested (Part 2). The shelves are filled by category, checked in proportion to risk and sourced through weighted vendor scores (Part 3). Finally ROP and EOQ keep the shelves full economically and reverse logistics recovers value from what comes back (Part 4). Every decision trades cost against service, so each is quantified before it is made.

```mermaid
flowchart LR
  A["Space, upkeep"] --> B["Visible stock, security, credit, outsourcing"]
  B --> C["Categories, receiving, vendors"]
  C --> D["Reorder, returns"]
```

## Common mistakes

- Assuming a bigger store performs better, or using only top-down or only bottom-up space plans.
- Treating maintenance as a cost to minimise; neglect leads to unplanned renovation.
- Equating inventory management with counting stock, or running EOQ on inaccurate records.
- Treating security as shoplifting only, or securing every area with equal intensity.
- Counting extra card sales without deducting fees and other credit costs.
- Outsourcing a strategic function, or assuming accountability can be outsourced.
- Accepting a category captain's advice without checking it against category KPIs.
- Discontinuing every tier C item, or inspecting every delivery regardless of value.
- Ordering more to fix a stock-out, or less to fix overstock, without balancing both costs.
- Offering generous returns with no disposition routing, so margin is lost twice.

## Quick recall

**Q:** ROP formula? **A:** Average daily sales × lead time + safety stock.
**Q:** EOQ meaning? **A:** Order quantity that minimises ordering plus holding cost.
**Q:** Three loss-prevention pillars? **A:** Design, layered systems, communication.
**Q:** Outsourcing saving? **A:** \$540,000 − \$280,000 = \$260,000.
**Q:** Eight category steps? **A:** Vision, definition, role, assessment, scorecard, strategies, tactics, review.
**Q:** Card net benefit? **A:** \$20,000 × 10% − 3% × \$20,000 = \$1,400.
**Q:** Reverse recovery? **A:** 85% in 5 days against 30% in 30 days on the same returns.

## One-line summary

Store management balances rent and facilities against visible inventory and shrink, then feeds category-level buying, disciplined reorder math, and fast reverse flows that recover dollars instead of burying them in the back room.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: 8-Step Category Management (**V-D-R-A-S-S-T-R**, "Very Dedicated Retailers Always Score Strong Total Returns")
- **V**ision: role of the category in the store
- **D**efinition: which SKUs belong
- **R**ole: traffic, profit or image driver
- **A**ssessment: data and gap check
- **S**corecard: target KPIs
- **S**trategies: pricing, assortment, space
- **T**actics: promotions and displays
- **R**eview: loop back to assessment

### Vertical Acrostic: Reverse Logistics Disposition (**R-R-R-L-R**, "4Rs + L")
- **R**esell as new (untouched returns)
- **R**efurbish (repackage or light fix)
- **R**epair (fix the defect)
- **L**iquidate (closeout or outlet)
- **R**ecycle (salvage parts or scrap)

### Catchy Acronyms & Visual Hooks
| Concept | Hook | What it locks in |
| --- | --- | --- |
| 3 security pillars | **D-L-C** ("Design Locks Crime") | Strategic **D**esign, **L**ayered systems, **C**lear communication |
| Receiving methods | **I-S-D** | **I**nspection (high value), **S**ampling (perishables), **D**escription (trusted standard) |
| Upkeep layers | **M-E-R** | **M**aintenance (operating expense), **E**nergy (operating expense), **R**enovation (capital expenditure) |
| ABC inventory | **20% = 80%** | **A** = tight control (20% of items, 80% of sales); **C** = long tail, light touch |
| ROP and EOQ | **ROP = When, EOQ = How much** | ROP triggers the order; EOQ sizes it |
