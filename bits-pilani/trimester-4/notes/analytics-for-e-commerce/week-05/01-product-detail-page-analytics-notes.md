# Week 5: Product Detail Page Analytics

## Where this fits

Week 4 built the data foundation: fact and dimension tables, clean events, governance. Week 5 puts that data to work on the smallest useful unit of an online store, the single product. The question is practical: "this product is not selling well" is a feeling, so how do you turn it into a diagnosis and an action? The chapter moves from one product page, to the signals shoppers give before they buy, to the search box that leads them to the product, and finally to the whole catalogue, where products are ranked and grouped. Week 6 zooms out further, to placements, shelves, categories and portfolios.

## What you will learn

- Diagnose a product page with views, bounce rate and add-to-cart rate read together.
- Tell an exposure failure from a persuasion failure, and audit a weak page against its peers.
- Build and read an engagement score and an engagement-to-sales ratio.
- Use search queries to find catalogue gaps and ranking mismatches.
- Judge products on sales, conversion and returns together, and segment the catalogue.

## Running example

One online store with a few thousand products. We start with one product page (a pair of fitness headphones), step back to ask what shoppers do before buying, follow them through the search box, and end by sorting the whole catalogue.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Product detail page (PDP) | The page for one product | Headphones page |
| Page views | Count of times the page was displayed: reach | 8,000 views |
| Bounce rate | Share of visitors who leave after seeing only this page | 55% |
| Add-to-cart rate | Unique add-to-cart actions per page view | 1.2% |
| Persuasion failure | Traffic arrives but does not buy | 8,000 views, 1.2% |
| Exposure failure | Page persuades but few see it | 2,000 views, 4.5% |
| Leading / lagging indicator | Leading signals point to future sales; lagging ones (sales) confirm what already happened | Wishlist saves vs orders |
| Engagement score | Weighted sum of behaviour signals | 1 x wishlist + 3 x reviews + 2 x repeat visits |
| Zero-result search | A query that returns nothing | "left-handed scissors" |
| Alignment gap | Absolute difference between a product's current search rank and its rank by conversion | 4 vs 1 gives 3 |
| Return rate | Returned units per unit sold | 22% |
| Pareto principle | A few products earn most revenue | 40 of 500 earn half |

## Part 1: Reading one product page

### Why one number is not enough

Two pages end a month with 96 and 90 cart additions. A busy manager calls them equal. Look at how each got there.

| Page | Views | Add-to-cart rate | Cart additions | Problem |
| --- | --- | --- | --- | --- |
| A | 8,000 | 1.2% | 8,000 x 0.012 = 96 | Persuasion failure: traffic, little conviction, marketing spend wasted |
| B | 2,000 | 4.5% | 2,000 x 0.045 = 90 | Exposure failure: persuasive but practically invisible |

Same outcome, opposite fixes: A needs page work (images, copy, price, reviews), B needs more traffic. So we always read three metrics together.

| Metric | Definition | What it tells you |
| --- | --- | --- |
| Page views | Count of page impressions | Reach and awareness |
| Bounce rate | Single-page visitors / total visitors x 100 | Whether the page is relevant on landing |
| Add-to-cart rate | Unique add-to-cart actions / page views x 100 | Persuasive power of images, description, price and social proof together |

Bounce filters the audience before add-to-cart can happen. Take 5,000 visitors with a 55% bounce rate: 2,750 leave, 2,250 stay. If 2.1% of those who stay add to cart, that is $2{,}250 \times 0.021 \approx 47$ additions.

### The PDP performance quadrant

With hundreds of pages, plot views (horizontal) against add-to-cart rate (vertical).

| Quadrant | Views | Add-to-cart | Action |
| --- | --- | --- | --- |
| Stars | High | High | Protect and amplify |
| Hidden gems | Low | High | Market them |
| Problem pages | High | Low | Audit the experience |
| Low priority | Low | Low | Avoid low-impact work |

A product with 10,000 views and a weak rate is a problem page. A product with 800 views and a 6.2% rate is a hidden gem. A page with 4,000 views, 68% bounce and 1.1% add-to-cart looks like bad design, but that pattern usually means the wrong audience or an ad message that does not match the page's hero message.

Checklist, in order: (1) are there enough views to conclude anything; (2) is the audience qualified, judged by bounce; (3) does the page persuade those who stay; (4) place the product in a quadrant and take its action.

### Diagnosing the cause: compare with peers

The quadrant says that a page is weak, not why. To find why, compare it with near-identical peers. Take six similar blenders at the same price for the same audience: five convert at 8% and one at 2.6%. The demand is evidently there; the gap is in presentation.

$$\text{absolute gap} = 8 - 2.6 = 5.4 \text{ points}, \qquad \text{relative gap} = \frac{5.4}{8} = 67.5\%$$

Audit four pillars against the peers:

| Pillar | A deficit means |
| --- | --- |
| Photography | Too few photos: weak visual trust |
| Information completeness | Short description leaves questions unanswered |
| Social proof | Few or no reviews |
| Technical performance | Slow loading causes abandonment |

The blender had one studio photo against five peer photos including a lifestyle shot, a 90-character description and fewer reviews. The largest gap was visual, so the team added four lifestyle photos within two weeks and conversion went from 2.6% to 7.8%, a relative gain of $(7.8 - 2.6)/2.6 = 200\%$.

Not every gap is a page problem. A men's T-shirt converting at 5.1% against about 7% showed no gap in photos, description or load time; the likely cause is colour preference, a product-level issue, so the baseline is accepted.

When many fixes compete, rank them by impact against ease: high impact and easy go first, high impact and difficult are scheduled, low impact and difficult are dropped. (The source does not say how to treat low-impact easy fixes.) Large teams run quarterly audits that score every page on a standard eight-point quality index and flag pages below a threshold.

**Bridge:** all of this reads a page after the fact through traffic and clicks. The next part asks what shoppers show before they buy.

## Part 2: Engagement before sales

### Leading and lagging signals

A new botanical serum sells 28 units in week one, a slow start. Reading only sales is like reading the scoreboard after the game. Meanwhile hundreds of visitors saved it to wishlists, came back to compare it and read the description. These are **engagement signals**: active, non-transactional interactions showing a customer is thinking about the product. They are **leading indicators**; sales are a **lagging indicator** because they confirm what was already decided. For the serum, engagement peaked about seven days before sales, and that gap is the opportunity window in which the team can act.

| Signal | Measures | Meaning |
| --- | --- | --- |
| Wishlist saves | Intent | "I want this but am not ready yet" |
| Reviews written | Advocacy | Deep investment; creates social proof |
| Repeat views | Deliberation | Returning across sessions to compare |
| Time on page | Depth of interest | Reading specifications, images, reviews |

Why do shoppers save and return? Psychologist Bluma Zeigarnik showed in 1927 that people stay preoccupied with unfinished tasks more than finished ones. A saved item or abandoned cart is an open loop that pulls the shopper back.

### Engagement-to-sales ratio

$$\text{ratio} = \frac{\text{wishlist saves} + \text{reviews} + \text{repeat views}}{\text{orders}} = \frac{340 + 12 + 90}{28} = \frac{442}{28} \approx 15.8$$

Nearly 16 high-intent interactions per purchase means customers want the serum but something stops them. Many saves and repeat views with only 12 reviews suggests a credibility gap. The team avoids a price cut: it moves the serum to a homepage slot and invites its first 28 buyers to review it for a small loyalty reward.

Lifecycle matters. For a new launch, sales are sparse, so early wishlist saves and repeat views carry the most weight. For a mature product, repeat purchases and review sentiment say more than raw engagement counts.

### One score to rank many products

With 2,000 products and five carousel slots, curators cannot weigh several metrics by gut. An **engagement score** compresses signals into one number. Each action is a weighted vote: a wishlist add is low effort, a review is high effort, so it counts more. Weights should reflect how strongly each signal predicted conversion in historical data.

$$\text{Score} = 1 \times \text{wishlist adds} + 3 \times \text{reviews} + 2 \times \text{repeat visits}$$

| Product | Wishlist | Reviews | Repeat visits | Working | Score |
| --- | --- | --- | --- | --- | --- |
| A | 10 | 1 | 3 | 10 + 3 + 6 | 19 |
| B | 4 | 4 | 2 | 4 + 12 + 4 | 20 |
| C | 6 | 2 | 9 | 6 + 6 + 18 | 30 |

Rank: C, B, A. B beats A with fewer wishlist adds because deeper actions weigh more. A homeware retailer that automated its homepage with this score saw selections convert 18% better within a quarter than previous gut-feel choices.

Four rules keep it useful: use 3 to 5 core signals; calibrate weights from historical conversion; audit weights quarterly (if video reviews replace text reviews, old weights drift and should be revised); keep the formula simple enough to explain. Over-engineering does not pay: a team won the \$1 million Netflix Prize for a 10% more accurate recommendation algorithm, yet Netflix never fully deployed it because engineering and maintenance costs outweighed the benefit.

**Bridge:** engagement happens on the page. A large share of shoppers arrive another way, through the search box.

## Part 3: Search as a window into demand

### Why search is special

A shopper who clicks through categories is exploring; a shopper who types a query states exactly what they want. Searchers typically convert at more than double the rate of pure browsers, so the search log is an unfiltered record of demand. Classify every query:

| Outcome | Meaning | Typical fix |
| --- | --- | --- |
| Zero-result | Nothing returned: unmet demand | Add synonyms or tags; or source stock |
| Low conversion | Results exist but rarely bought: ranking or presentation mismatch | Re-rank, improve thumbnails and copy |
| High conversion | Strong fit | Protect |

The **search abandonment rate** is the share of searches where the user views results but clicks nothing. It sits between the two failures: results exist but none is compelling, usually poor thumbnails, uncompetitive pricing or weak ranking relevance.

Prioritise by plotting frequency against conversion: high-frequency, low-conversion queries are top targets; high-frequency, high-conversion are strengths to protect; high-frequency zero-result queries are urgent unmet demand, while low-frequency ones can be monitored.

### The vocabulary gap, worked through

Customers describe problems ("shoes for flat feet"); catalogues tag technical attributes ("over pronation correction", "medial support columns"). A running-shoe store sees "running shoes for flat feet": 180 searches a month, 42 results (so not a zero-result failure), but 8% conversion against 18% for running-shoe searches overall. The stability shoes were never tagged "flat feet", so the engine fell back on a category search ranked by sales and put them on page three behind neutral shoes. The fix has three parts: add "flat feet" and "arch support" as synonyms on the stability SKUs; rank products matching both category and attribute above generic best sellers; update thumbnails and short descriptions. Two weeks later conversion was 15%.

### Zero-result searches as evidence

Zero-result searches are behavioural proof of demand, with no guesswork. A stationery retailer saw "left-handed scissors" over 400 times a month with zero results. It spent \$8,000 on a small range (scissors, rulers, notebooks), needing 12 hours of listing work. In month one that query converted at 22% against 15% sitewide and produced \$18,000 of revenue.

### Decision order for any query

1. Filter by query frequency, then check result count.
2. Zero results: decide whether it is a tagging gap or a true stock gap.
3. Results exist: check conversion. High: keep the ranking. Low: check abandonment.
4. High abandonment: improve thumbnails and top-three relevance. Low abandonment but low conversion: fix descriptions and price.

### Rank is not fit

Rank often follows keyword frequency and past popularity, not satisfaction. Two metrics expose the disconnect: click-through rate (initial interest) and conversion rate (satisfaction). For "gym bag", the top-ranked bag gets 70% click-through but converts at 2%; the fourth-ranked bag gets 16% of clicks and converts at 11%. Per 100 searches the first sells $70 \times 0.02 = 1.4$ times and the fourth $16 \times 0.11 \approx 1.8$ times. The first bag matches the broad words; the fourth has shoe compartments, wet-dry pockets and water resistance.

The journey is a four-stage pipeline: search term, result clicked, product viewed (time on page, scroll depth), outcome (bought, added to cart, or bounced back to search). A big drop between click and view suggests slow loading or weak images; a drop between view and outcome suggests the features or price do not match intent.

**Alignment gap** = |current rank - rank by conversion|. For "running shoes" (5,000 searches a week), the performance shoe is ranked 4th but has the highest conversion, rank 1, so the gap is $4 - 1 = 3$. At the top slot with 70% click-through:

- Clicks: $0.70 \times 5{,}000 = 3{,}500$.
- Conversions at 11%: $3{,}500 \times 0.11 = 385$ a week.
- The source states an increase of 315 purchases, a 5.5-fold lift, which implies about $385 / 5.5 = 70$ today (the table of current results is not given).

Reordering costs no new stock, marketing or design. Segment the data by context too: regional vocabulary, such as "sneakers" in Boston against "trainers" in London, signals distinct preferences.

**Bridge:** so far each product was judged on one stage. The last part judges a product on its whole performance, then sorts the entire catalogue.

## Part 4: Judging and sorting the catalogue

### The performance triad

Two dresses earn the same revenue. Dress A needs 10,000 viewers, Dress B needs 50,000. Revenue alone hides this, so read three KPIs together.

| KPI | Definition | Reveals |
| --- | --- | --- |
| Sales | Units or revenue (units x price) | Scale; lagging |
| Conversion rate | Purchases / unique viewers x 100 | Pre-purchase efficiency |
| Return rate | Returned units / units sold x 100 | Post-purchase satisfaction |

| | Dress A | Dress B |
| --- | --- | --- |
| Viewers | 10,000 | 50,000 |
| Conversion | 6%, 600 units | 1.2%, 600 units |
| Return rate | 4%, 24 returned | 22%, 132 returned |

Both sell 600 units, so revenue is the same. (The source computes B's returns as 220 of 1,000, which does not match 1.2% of 50,000; 22% of 600 is 132. The pattern is the same.) A is an efficient engine with satisfied buyers; B needs five times the traffic and loses nearly a quarter of sales.

Three decisions follow.

- A 22% return rate is a signal. If service logs show 60% of returns cite sizing, 25% thin material and 15% colour mismatch, it is a description problem; a corrected size chart and fabric videos should bring returns to a projected 8%.
- Choosing where to spend one lakh rupees of marketing: Product X (₹5 lakh, 8% conversion, 3% returns) against Product Y (₹6 lakh, 3% conversion, 8% returns). Promoting Y feeds an inefficient machine, so choose X.
- A ₹50,000 product converting at 12% with 2% returns is a niche product starving for traffic. At ten times the viewers sales would scale to ₹5 lakh, so invest rather than delete.

**Effective revenue** (contribution-adjusted view) = gross sales minus return costs (return shipping, restocking fees, damaged-goods write-offs). Dress A's margin stays intact; Dress B's may be unprofitable.

### Pareto: a few products carry the store

A store of 500 products earns \$1 million a month. Just 40 products (8%) earn half, \$500,000, the Pareto principle. About 100 products contribute almost nothing but take homepage space, photography and shelves. Those resources are finite, so equal treatment wastes them on laggards and starves the stars.

### Four segments

Sales alone mislead (high sales with high returns is a liability), so plot sales against quality (conversion rate, or one minus return rate) and set thresholds.

| Segment | Profile | Mandate |
| --- | --- | --- |
| Stars | High sales, high conversion, very low returns | Aggressive promotion, guaranteed stock, prime placement |
| Steady sellers | Consistent moderate to good sales, acceptable returns | Optimise and maintain |
| Underperformers | Low sales, poor conversion or excessive returns | Diagnose: salvage or remove |
| New or unproven | Fewer than 30 transactions | Monitor quietly |

```mermaid
quadrantChart
  title Product segmentation
  x-axis Low sales --> High sales
  y-axis Low quality --> High quality
  quadrant-1 Stars
  quadrant-2 Steady sellers
  quadrant-3 Underperformers
  quadrant-4 High sales, weak quality
```

New products sit outside the grid, since they lack data.

**Twelve laptops, 90 days.** Thresholds from category history: high sales at least 200 units, good conversion at least 7%, acceptable returns 5% or less, new means fewer than 30 transactions.

- Stars: A, B, F, K. Four of 12 models (33%) earn about 70% of category revenue, so protect them: maximise inventory and put them at the top of the category page.
- Steady seller: H, maintain.
- Underperformers: C, D, G, I, L. Diagnose, do not delete. L has an 18% return rate, pointing to a quality defect. D has 200 units but only 5% conversion, so its page needs better photography or a price change.
- New: E and J, too early to judge.

Re-segment every quarter: seasonality, trends and your own interventions move products between segments.

## How the pieces connect

```mermaid
flowchart LR
  A["One page: views, bounce, add-to-cart, peer audit"] --> B["Engagement: leading signals and score"]
  B --> C["Search: demand, tagging, rank vs fit"]
  C --> D["Catalogue: sales, conversion, returns, segments"]
```

The page tells you whether a product converts; engagement tells you where demand is heading; search tells you how shoppers find it; the triad and segmentation decide where to spend. Every step says read several metrics together, because any single number tells an incomplete story.

## Common mistakes

- Treating high views as success, or equal cart volumes as equal performance.
- Reading a bounce rate above 50% as failure on its own (luxury pages filter browsers).
- Concluding a low converter is unpopular, or optimising a page whose gap is product preference.
- Judging a new launch by sales alone.
- Treating all engagement signals as equal, or never revisiting the weights.
- Applying one fix to every search failure; tagging, stock, ranking and presentation gaps differ.
- Trusting rank as fit: high click-through can sit beside poor conversion.
- Judging a product by revenue alone and ignoring returns.
- Treating all products equally, or ranking on sales alone.

## Quick recall

**Q:** Three PDP metrics? **A:** Views (reach), bounce rate (landing fit), add-to-cart rate (persuasion).
**Q:** Hidden gem vs problem page? **A:** Low views and high add-to-cart vs high views and low add-to-cart.
**Q:** Blender gap? **A:** 8 - 2.6 = 5.4 points, 67.5% relative; fix gave +200%.
**Q:** Engagement-to-sales ratio for the serum? **A:** 442 / 28, about 15.8.
**Q:** Engagement score ranking? **A:** A 19, B 20, C 30: C, B, A.
**Q:** What does a high-frequency zero-result query mean? **A:** Unmet demand; tag or stock it.
**Q:** Alignment gap for the 4th-ranked best converter? **A:** 4 - 1 = 3.
**Q:** Pareto in this store? **A:** 40 of 500 products (8%) earn half the revenue.
**Q:** Segments? **A:** Stars, steady sellers, underperformers, new or unproven.

## One-line summary

Diagnose each product page with views, bounce and add-to-cart, add leading engagement and search signals, then judge sales, conversion and returns together and segment the catalogue so effort goes where it pays.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **V-B-A** (One Page, Three Numbers)
- **V**iews: are enough shoppers reaching the page? (exposure)
- **B**ounce rate: do they leave immediately? (relevance)
- **A**dd-to-cart: are they convinced? (persuasion)

### Vertical Acrostic: **P-D-P** (Diagnostic Loop)
- **P**lacement and traffic: low views, high add-to-cart means exposure failure
- **D**etail and persuasion: high views, low add-to-cart means persuasion failure
- **P**ost-purchase returns: high sales with high returns is a problem, not a win

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Exposure vs Persuasion** | **Empty Store vs Bad Pitch** | Low views and high add-to-cart: fix traffic. High views and low add-to-cart: fix the page. |
| **Engagement Score** | **Weighted Votes** | Effortful actions (reviews) count more than easy ones (wishlist). |
| **On-Site Search** | **Purest Intent** | Searchers state what they want; zero-result queries are catalogue gaps. |
| **Catalogue Pareto** | **Few Carry Many** | A small fraction of products earns most revenue; do not fund laggards equally. |
