# Week 6: Merchandising Analytics

## Where this fits

Week 5 analysed one product: its page, the signals shoppers give, the searches that lead to it, and where it sits in the catalogue. Merchandising decides where and how products are shown, so Week 6 widens the view in four steps: a placement (where a product is shown), the shelf (how its card looks beside competitors), the category (how a group of products behaves over the year), and the portfolio (how the whole assortment should be funded and pruned). At each step the same question applies: is this number a real signal or something that only looks alarming or impressive? Week 7 moves from products to the behaviour of shoppers.

## What you will learn

- Compare placements fairly with click-through rate, and prove that a placement caused extra sales.
- Audit a product card and benchmark it against competitors on the digital shelf.
- Read category KPIs without being fooled by a headline growth rate.
- Use same-period-last-year comparisons to separate seasonality from decline.
- Segment the portfolio, set budgets by segment, and prune or expand with scorecards.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Impressions | Times a placement was shown | 50,000 |
| Click-through rate (CTR) | Clicks as a share of impressions | 408 / 8,000 = 5.1% |
| Baseline | A placement's own historical CTR | Banner 1.2% |
| Cannibalisation | Gains taken from related products rather than new demand | Watch gain taken from trackers |
| Incremental lift | Extra sales caused by the placement | (200 - 195) / 195 |
| Holdout group | Small permanent control group that never sees placements | 5 to 10% of visitors |
| Digital shelf | Search results and category pages where product cards compete | Marketplace results page |
| Share of search | Share of relevant search terms where you rank in the top five | 3 of 8 = 37.5% |
| Share of voice | Share of the advertising conversation | Passive, media-driven |
| Category penetration | Unique category buyers as a share of active customers | Skincare 40% |
| Average order value (AOV) | Category revenue per order | \$125 |
| SPLY | Same period last year | Sept vs last Sept |
| Hero / long tail | Few top earners / many modest sellers | 25 SKUs earn 55% |
| SKU | Stock keeping unit: one sellable product variant | Blue medium T-shirt |

## Part 1: Placements and what they really earn

### Raw clicks reward exposure

Take one accent chair, same price and photo, shown in three places on a store. The home page banner collected the most clicks, so it looks best. But clicks depend on how many people saw the placement, and one slot may be shown to 50,000 people and another to 8,000. To judge quality, divide by exposure:

$$\text{CTR} = \frac{\text{clicks}}{\text{impressions}} \times 100$$

CTR answers: of every 100 people who saw it, how many clicked?

| Placement | Clicks | Impressions | CTR |
| --- | --- | --- | --- |
| Home page banner | 900 | 50,000 | 1.8% |
| Category top slot | 408 | 12,000 | 3.4% |
| "Recommended for you" carousel | 408 | 8,000 | 5.1% |

The carousel is about 2.8 times as effective per viewer as the banner ($5.1 / 1.8$) despite fewer raw clicks. (The lecture first describes the banner as 500 clicks, but its calculation uses 900; the calculation is followed here.)

### Compare each placement with its own baseline

Even CTR cannot be compared naively across placements. A home page banner reaches a broad, low-intent audience; a category page reaches people already browsing furniture. So compare each placement with its own history.

| Placement | Baseline | Test result | Verdict |
| --- | --- | --- | --- |
| Home page banner | 1.2% | 1.8% | Uplift |
| Category top slot | 4% | 3.4% | Decline, despite a higher raw rate |

The idea comes from supermarkets, where eye level is buy level and brands pay for middle shelves; the banner and top slot are the premium shelves of a website. The full routine: compute CTR; compare with the baseline; cross-check conversion so clicks turn into purchases; balance against placement cost and stock.

**Bridge:** a placement with a healthy CTR still has not proved it created sales. That is the next question.

### Did the placement cause the sales?

A featured smartwatch sells 30% more over two weeks and the banner gets the credit, yet neighbouring fitness trackers fell. The whole category grew only 4%, so most of the gain was **cannibalisation**: customers switching from other watches and trackers on the same site. The new share is category growth divided by product growth, $4/30 \approx 13\%$, so about 87% was redirected. Clicks and page views are vanity metrics here; only purchases that would not otherwise have happened count.

**Before and after is unreliable.** Comparing May with June mixes in seasons, holidays, campaigns and competitors. The better method is a simultaneous A/B test: split visitors at random, in the same period, into group A (sees the banner) and group B (control). Then

$$\text{lift} = \frac{\text{sales}_A - \text{sales}_B}{\text{sales}_B}$$

with B as the baseline.

**Worked example: an espresso machine.**

1. Run a two-week 50/50 test: group A averages 200 units a day, group B 195.
2. Lift = $(200 - 195)/195 \approx 2.56\%$.
3. Check the category (including other makers and accessories): it grew 1%.
4. New share = $1 / 2.56 \approx 39\%$, so about 60% of the gain was taken from other coffee appliances and about 40% is genuinely new.

For the long term, keep a **holdout group**: a permanent 5 to 10% of visitors who never see featured placements. Comparing the 90% who do with the holdout over months measures incremental value free of seasonal swings. Finally, a statistically real lift is not always worth having: 2.56% may not justify design cost on thin margins. So: ignore vanity metrics, use simultaneous tests, subtract cannibalisation, weigh lift against investment.

**Bridge:** placements decide who sees a product. Once it is seen, the product card itself has two or three seconds to work, which is the digital shelf.

## Part 2: The digital shelf

### The product card

Search results and category pages are the **digital shelf**, the online counterpart of eye-level shelves. Shoppers scrolling results give each card a first-impression window of 2 to 3 seconds. Identical products at the same price can differ ten to one in sales because most buyers never looked at the weaker card. A card has five parts that work as one system.

| Component | Role |
| --- | --- |
| Primary image | About 60% of the card: instant recognition, clutter-free, neutral background |
| Title | Precise, searchable string of brand, function and key specs, not a slogan |
| Rating and review count | Instant social proof, less purchase anxiety |
| Price | Transparent and clearly formatted |
| Stock status | Signals availability, can create urgency |

The audit is a binary checklist: clutter-free image? key specs in the title? rating visible? clear price? stock explicit? If any fails, the whole card's conversion is compromised.

**Worked examples.** Two phone chargers at \$39.99: A has a clean white-background shot, a title naming 65 watts and three ports, a 4.6-star rating and an in-stock indicator; B has a cluttered lifestyle photo, a vague title, no rating and unmarked stock. A captures 80% of clicks, purely on card quality. A premium ceramic cookware set with excellent reviews was outsold by a lower-rated rival; the audit found a confusing lifestyle shot and an emotional title, and a clean layout with a title saying "ten-piece oven-safe set" recovered share. Large brands automate this: scraping marketplaces every few hours and alerting on a vanished image or a competitor price drop.

### Benchmarking against competitors

A good card can still sit at rank seven. Visibility falls off sharply: position one captures about 30 to 40% of search clicks and position seven 5 to 10% (the lecture calls this a 6 to 8 fold loss; the ranges give roughly 3 to 8 times). Benchmarking measures your listing against direct competitors in the same results on four dimensions: rank, review volume and rating, price positioning, and share of search.

$$\text{share of search} = \frac{\text{relevant terms where you rank in the top five}}{\text{total relevant terms}} \times 100$$

**Worked example: a vitamin C serum.**

| Dimension | Your serum | Brand A | Reading |
| --- | --- | --- | --- |
| Rank | 7 | 1 | Six places behind |
| Reviews | 60, 4.8 stars | 5,200+, 4.7 stars | $5{,}200/60 \approx 86$ times the volume, despite a lower rating |
| Price | Static ₹899, no discount shown | Discount badge | Presentation gap, not necessarily quality |
| Share of search | 3 of 8 = 37.5% | 7 of 8 = 87.5% | Brand A visible across the journey |

Diagnosis: review volume is the primary gap (it drives rank and search share); price presentation is a secondary, easily fixed gap. Separating the levers avoids copying everything the leader does. A realistic six-month plan is 60 to 300 reviews, through automated emails to past buyers (20 to 40 a month) and post-purchase QR codes on packaging (10 to 20 a month), plus a quick win of changing the static price to a limited-time deal. Review volume is a visibility signal, not proof of quality (4.8 stars already shows the product is good), so do not buy fake reviews or slash prices. Share of search differs from share of voice, which is passive, expensive and media-driven; share of search shows how often you appear when customers are actively looking. Benchmark quarterly because rivals keep moving.

**Bridge:** shelf and placement work concerns single products. Managers need the next level up: the category.

## Part 3: Categories and the calendar

### Disaggregate the headline

A category is a portfolio, and an aggregate can hide a failing core. A home and kitchen category reports 18% year-over-year growth. Broken apart, three legacy lines each fell 20% (together -\$320,000) while two new lines launched from zero earned \$600,000 and \$520,000, a \$1.12 million inflow that masked the decline. The net change is $-320 + 600 + 520 = +\$800{,}000$. (The lecture's totals do not fully reconcile with the 18% figure; the lesson, to decompose, is unaffected.)

Category analysis is the middle layer between SKUs (overwhelming) and the whole company (too broad). Five KPIs describe it:

| KPI | Definition | Shows |
| --- | --- | --- |
| Category revenue | Sum of price x quantity | Size |
| Growth rate | Percentage change against a prior period | Trajectory |
| Category conversion | Unique category visitors who purchase | Merchandising quality |
| AOV | Category revenue / category orders | Spend per order |
| Penetration | Unique category buyers / active customers x 100 | Broad base or small loyal group |

**Worked example.** Skincare and supplements each earn \$500,000 a year, but their profiles differ.

| | Skincare | Supplements |
| --- | --- | --- |
| Growth | 12% | 8% |
| Conversion | 8% | 3% |
| AOV | \$65 | \$125 |
| Penetration | 40%: broad but shallow | 10%: narrow but committed |
| Play | Penetration is already high, so optimise conversion: 8% to 10% yields \$13,000 | Expand penetration: 10% to 15% unlocks \$62,500 |

(The two dollar figures are the lecture's; the working is not shown.) Equal revenue, opposite investments.

### Seasonality and same-period-last-year

Even a clean category view can mislead if the calendar is ignored. Rainwear earns \$100,000 in July and \$30,000 in September, which looks like collapse. But last year was \$100,000 and \$31,000, so September against last September is \$30,000 vs \$31,000, about 3.2% lower: stable for the end of the monsoon. Think of the daily temperature: comparing today's 6 a.m. with yesterday's 2 p.m. says the planet is freezing; compare 6 a.m. with 6 a.m.

Retail seasonality is a predictable cycle tied to the calendar. In India the lecture describes the monsoon from June to September (rainwear, outdoor gear), the festive season of October and November around Diwali (gifting and apparel), and a winding-down December. Raincoats concentrate sales in the monsoon, while socks are flat staples. Highly seasonal categories need same-period analysis; low-seasonality ones can use month-over-month.

**Worked example: winter wear.** Sales are \$50,000 in October, \$200,000 in November, \$300,000 in December and \$80,000 in January, a fall of $80/300 - 1 \approx -73\%$. Last January was \$75,000, so this January is up $80/75 - 1 \approx 6.7\%$ year over year.

The cycle should shape operations: procure 4 to 6 months ahead (during the low season of August and September) from same-period forecasts; concentrate marketing in August and September for pre-season awareness, peak it in the festive window, and cut to clearance-only in January. For longer horizons, **seasonal decomposition** splits a time series into trend (is the category really growing or shrinking?), seasonal pattern (predictable annual swings) and noise (random fluctuation), so you can see the true trajectory.

**Bridge:** categories show what happens to groups of products. The last part decides how to fund and edit the whole assortment.

## Part 4: The portfolio

### Concentration and segments

Spreading a budget evenly across 800 SKUs treats every item as equal, yet 25 hero styles earn 55% of revenue and the bottom 300 products earn 8%. Two measures reveal this: an SKU's revenue contribution (its annual revenue / total portfolio revenue) and the cumulative contribution down the ranked list. The cumulative curve shows where extra products add little.

| Segment | Profile | Management |
| --- | --- | --- |
| Hero | 3 to 10% of SKUs, 50 to 80% of revenue | Constant stock protection, strong marketing |
| Long tail | 40 to 60% of SKUs, 15 to 35% of revenue; not low value, it provides breadth of choice that keeps customers loyal | Low-cost storage, monthly or quarterly replenishment, lower safety stock |
| Seasonal | Over 70% of annual sales in four months or less | Ramp up before the window, clear straight after |
| Discontinuation candidates | Bottom 10 to 20% of SKUs, under 2% of value | Do not remove blindly: check margin, link to customer lifetime value, and whether they are accessories to heroes |

Online, under the "infinite shelf" idea popularised by Chris Anderson, low storage and fulfilment costs let platforms profitably carry thousands of niche items whose combined revenue can rival a few blockbusters.

**Worked example: a footwear brand with 800 SKUs and a \$500,000 marketing budget.** A uniform split gives each SKU $500{,}000/800 = \$625$, useless. Segmented, 60% (\$300,000) goes to the 25 heroes (\$12,000 each), 30% (\$150,000) to the long tail and 10% (\$50,000) to the rest. Supply follows: heroes get safety stock at a 99% service level and two-week replenishment; the long tail runs monthly or quarterly cycles; candidates go to a pull-only model or are run down to free warehouse space. Segments are a snapshot: a long-tail product can become a hero, and a hero can decline into the tail and then into a candidate, so rebalance quarterly.

### Pruning and expanding

More products do not mean more sales: a bloated assortment dilutes focus and ties up capital, and underperformers still take homepage slots, photography, copywriting, holding costs and marketing. Three tools guide the edit.

| Tool | How it works |
| --- | --- |
| Composite pruning score | Average percentile ranks of conversion, margin, repeat purchase rate and search volume (not sales alone, which biases against high-margin or niche items). Bottom quartile for two or more consecutive quarters: flag for pruning |
| Gap priority score | Search volume x (1 - fulfilment rate), where fulfilment rate is how often a search leads to a product view or purchase. High value means a critical assortment gap |
| Portfolio balance matrix | Search volume (horizontal) against conversion (vertical), split at the catalogue medians: stars (protect), niche products (steady margins), high volume with low conversion (fix or prune), low volume with low conversion (prime pruning candidates) |

**Worked example.** A homeware retailer with 250 products flags 12 underperformers (conversion below 1%, returns above 20%, over three quarters). Search logs show 2,400 searches for antimicrobial kitchen towels with zero results, a gap priority of $2{,}400 \times (1 - 0) = 2{,}400$. A supplier quotes \$3 per unit for a \$12 retail price. (The lecture calls this a 65% gross margin; $(12-3)/12$ is 75%.) At a conservative 5% conversion of the 2,400 searchers, that is 120 units a month: \$1,440 revenue and \$1,080 contribution. The retailer prunes the 12 (the lecture says 4%; 12 of 250 is 4.8%), launches eight products including the towels, and revenue rises 11% over two quarters.

Make this a routine, not an emergency clean-up. A platform with 5,000 active products runs a 13-week cycle: weeks 1 and 2 collect data and score; weeks 3 and 4 decide and validate across teams; weeks 5 to 13 execute and monitor. For perspective: when Steve Jobs returned to Apple in 1997 he cut more than a dozen overlapping models to four core products on a two-by-two grid, simplifying engineering and marketing, and the company returned to profit within two years.

## How the pieces connect

```mermaid
flowchart LR
  A["Placement: CTR, baseline, lift"] --> B["Shelf: product card, benchmark"]
  B --> C["Category: KPIs, SPLY"]
  C --> D["Portfolio: segments, prune, expand"]
```

Each level zooms out one step, and each asks whether a number is real. A placement CTR needs a baseline; a sales jump needs a control and a category check; a category total needs decomposition; a seasonal dip needs last year; a long tail needs a segment, not a verdict.

## Common mistakes

- Awarding the best placement to the one with the most raw clicks, or comparing CTR across placements without baselines.
- Crediting a banner for a sales jump without a control group or category check.
- Writing slogan titles or using a confusing hero image.
- Copying every competitor tactic, buying reviews or cutting prices to chase rank.
- Judging a category by aggregate growth alone.
- Using month-over-month drops as alarms in a highly seasonal category.
- Treating all products equally, or writing off the long tail as low value.
- Pruning on one metric such as sales, or running assortment clean-ups only in emergencies.

## Quick recall

**Q:** Fair placement metric? **A:** CTR = clicks / impressions x 100, compared with the placement's own baseline.
**Q:** Cannibalisation check? **A:** Featured product up but category barely up: 4 / 30 means about 87% redirected.
**Q:** Lift formula? **A:** (A - B) / B, for example (200 - 195) / 195 = 2.56%.
**Q:** Holdout purpose? **A:** A permanent 5 to 10% with no placements gives a natural-demand baseline.
**Q:** Product card components? **A:** Image, title, rating and reviews, price, stock.
**Q:** Share of search? **A:** Relevant terms where you rank top five / relevant terms; 3 of 8 = 37.5%.
**Q:** When use SPLY? **A:** Highly seasonal categories; compare September with last September.
**Q:** Budget by segment? **A:** 60% heroes, 30% long tail, 10% rest, not equal slices.
**Q:** Gap priority score? **A:** Search volume x (1 - fulfilment rate).

## One-line summary

Merchandising analytics normalises placement CTR, proves incremental lift with controls, keeps the product card competitive, reads categories through disaggregation and same-period-last-year, and concentrates spend on heroes while pruning and expanding the portfolio on a schedule.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-H-E-L-F** (Digital Shelf & Merchandising)
- **S**lot and placement: normalise **CTR** by exposure and by the slot's own baseline
- **H**oldout and incrementality: prove lift with **A/B tests or holdouts**, not raw attribution
- **E**valuate the card and rivals: image, title, ratings, price, stock; rank, reviews, share of search
- **L**ook back with **SPLY**: Same Period Last Year for seasonal categories
- **F**ocus on heroes: concentrate budget on top SKUs, not a uniform spread

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Placement CTR** | **Rate, not Count** | Divide clicks by impressions before declaring a banner a winner. |
| **Attribution** | **Lift > Last-Click** | Use controls and holdouts, and subtract cannibalisation, to measure true incremental sales. |
| **Seasonality** | **SPLY > MoM** | In seasonal categories, same period last year prevents false month-over-month panic. |
| **Portfolio Split** | **Feed the Heroes** | Concentrate promo and ad spend on heroes; run the tail lean; prune with a scorecard. |
