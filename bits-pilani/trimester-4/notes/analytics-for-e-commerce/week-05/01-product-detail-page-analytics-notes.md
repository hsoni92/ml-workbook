# Week 5: Product Detail Page Analytics

## What you will learn
- Diagnose a single product page with views, bounce rate, and add-to-cart rate together.
- Separate exposure failures (invisible but persuasive) from persuasion failures (traffic but weak conversion).
- Build a weighted engagement score that predicts demand before sales lag.
- Mine on-site search for catalogue gaps and ranking mismatches.
- Rank the catalogue with sales, conversion, return rate, and quadrant segmentation.

## Zoom in: one page, three numbers
**Simple idea:** A product detail page (PDP) is a small sales machine. Views measure how many people walk by; bounce rate measures how many leave immediately; add-to-cart rate measures how many decide to buy.

**Analogy:** A shop window with huge footfall but nobody picking up the item is not a hit product — it is a broken display or the wrong crowd.

| Metric | Formula (concept) | What it tells you |
| --- | --- | --- |
| Page views | Count of impressions | Reach and awareness |
| Bounce rate | Single-page exits / visitors $\times 100$ | Relevance at landing |
| Add-to-cart rate | Unique add-to-cart / pageviews $\times 100$ | Persuasive power of the page |

Two pages can end with 90 vs 96 cart adds while one needed 8,000 views at 1.2% and the other 2,000 views at 4.5%. Same outcome, opposite fixes.

```mermaid
flowchart LR
  V[Visitors] --> B{Bounce?}
  B -->|yes| X[Leave]
  B -->|no| E[Engaged session]
  E --> C[Add to cart]
```

**Gotcha:** High views alone are not success. Identical cart volumes can hide totally different problems.

## PDP performance quadrant
**Simple idea:** Plot every SKU on a grid: traffic on the x-axis, add-to-cart rate on the y-axis. Four boxes tell you what to do next.

**Analogy:** A talent scout sorting athletes by fame vs skill — stars, hidden gems, problem pages, and low priority.

| Quadrant | Views | Add-to-cart | Action |
| --- | --- | --- | --- |
| Star | High | High | Protect and scale |
| Hidden gem | Low | High | Marketing and placement |
| Problem page | High | Low | UX and content audit |
| Low priority | Low | Low | Diagnose or deprioritise |

A page with 68% bounce and 1.1% add-to-cart is often a traffic-quality or ad-message mismatch, not only bad design.

**Diagnostic checklist:** (1) Enough traffic for signal? (2) Qualified audience after bounce? (3) Persuasion for those who stay? (4) Map to quadrant.

**Gotcha:** Bounce above 50% is not always failure — luxury pages filter browsers. Never treat bounce in isolation.

## Exposure vs persuasion failure
**Simple idea:** Low sales can mean the page cannot convince anyone, or that almost nobody sees a page that would convince them.

**Analogy:** A great chef in a hidden alley (exposure) vs a flashy restaurant with bad food (persuasion).

- **Persuasion failure:** Marketing spend drives views; add-to-cart stays weak → fix images, copy, price, reviews.
- **Exposure failure:** Strong conversion on thin traffic → invest in visibility, not another redesign.

Exposure problems need campaigns; persuasion problems need on-page quality fixes (missing photos, thin descriptions, no social proof).

## Engagement beyond sales
**Simple idea:** Sales are lagging outcomes. Wishlists, repeat visits, reviews, and time on page are leading signals — especially for new launches.

**Analogy:** Wishlist saves are people bookmarking a homework problem their brain has not finished (Zeigarnik effect) — they often come back.

| Signal | Role |
| --- | --- |
| Wishlist adds | Intent and open loops |
| Repeat views | Deliberation across sessions |
| Reviews | Advocacy and social proof |
| Time on page | Depth of consideration |

**Lifecycle rule:** New products — weight intent (wishlist, repeats). Mature products — weight sales history and review sentiment.

### Engagement score
Weighted linear score (example weights from coursework):

$$\text{Score} = (\text{wishlist} \times 1) + (\text{repeat visits} \times 2) + (\text{reviews} \times 3)$$

Deeper actions get higher weights because they predict conversion better. Product B can beat product A on total score with fewer wishlists but more reviews.

**Gotcha:** Revisit weights when customer behaviour or channel mix shifts — not a set-and-forget formula.

## On-site search as intent channel
**Simple idea:** Searchers state what they want in their own words and typically convert at roughly twice the rate of passive browsers.

**Analogy:** The search box is customers dictating a purchase order to your inventory system.

| Outcome | Meaning | Fix |
| --- | --- | --- |
| Zero results | Unmet demand or tagging gap | Synonyms, procurement |
| Low conversion, results exist | Ranking or PDP mismatch | Thumbnails, top-3 relevance, copy, price |
| High conversion | Strong fit | Protect ranking |

**Operational loop:** Filter by query frequency → check result count → if zero, tagging vs true stock gap → if results exist, check conversion → high abandonment → visuals and ranking; low abandonment but low conversion → PDP and pricing.

**Gotcha:** Customers search problems (“shoes for flat feet”); catalogues tag specs (“medial post support”). Synonym and attribute expansion bridges the gap.

## Core product KPIs
**Simple idea:** Revenue twins can hide opposite operations — one dress needs 10k views at 6% conversion and 4% returns; another needs 50k views at 1.2% with 22% returns.

**Analogy:** Two restaurants with the same nightly revenue — one full and efficient, one emptying tables through the back door (returns).

| KPI | Role |
| --- | --- |
| Sales (units or revenue) | Scale — lagging |
| Conversion rate | Traffic efficiency |
| Return rate | Post-purchase satisfaction |

**Contribution-adjusted view:** Subtract return handling (shipping, restock, damaged goods) from gross revenue for true margin. High-return “stars” can be profit sinks.

## Ranking and segmenting the catalogue
**Simple idea:** ~8% of SKUs often drive ~50% of revenue (Pareto). Finite homepage, budget, and warehouse space demand prioritisation.

**Analogy:** A sports team roster — protect stars, grow hidden gems, diagnose underperformers before cutting.

Plot **sales** (horizontal) vs **quality** (conversion or $1 - \text{return rate}$):

```mermaid
quadrantChart
  title Product portfolio
  x-axis Low sales --> High sales
  y-axis Low quality --> High quality
  quadrant-1 Stars
  quadrant-2 Steady sellers
  quadrant-3 Underperformers
  quadrant-4 New unproven
```

- **Stars:** High sales, healthy conversion/returns — defend share.
- **Underperformers:** Diagnose (18% returns → quality defect; high sales + low conversion → PDP or price).
- **New/unproven:** Insufficient history — use engagement score.
- Re-segment quarterly; seasonality and fixes move SKUs between quadrants.

## Quick recall
**Q:** Three PDP metrics together? **A:** Views (reach), bounce (landing fit), add-to-cart (persuasion).
**Q:** Hidden gem vs problem page? **A:** Low views + high add-to-cart vs high views + low add-to-cart.
**Q:** Engagement score example formula? **A:** Wishlist$\times$1 + repeats$\times$2 + reviews$\times$3.
**Q:** Zero-result search means? **A:** Unmet demand or catalogue/tagging gap — high frequency is urgent.
**Q:** Why compare identical revenue dresses? **A:** Traffic, conversion, and return rate reveal efficiency vs operational disaster.
**Q:** Pareto in catalogues? **A:** Small SKU fraction drives most revenue; do not fund laggards equally.

## One-line summary
Treat each PDP as a machine diagnosed by views, bounce, and add-to-cart on a quadrant grid, enriched by weighted engagement and search intent, then roll up to sales-conversion-return segmentation for portfolio decisions.


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **V-B-A** (One Page, Three Numbers)
- **V**iews — are enough shoppers reaching the PDP? (**Exposure**)
- **B**ounce Rate — do they leave immediately? (**Relevance / Speed**)
- **A**dd-to-Cart (ATC) — are they convinced to buy? (**Persuasion**)

### Vertical Acrostic: **P-D-P** (Diagnostic Loop)
- **P**lacement & Traffic — check if it's an **exposure** failure (low views, high ATC)
- **D**etail & Persuasion — check if it's a **persuasion** failure (high views, low ATC)
- **P**ost-purchase Returns — high sales + high returns = operational disaster, not a win

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Exposure vs Persuasion** | **Empty Store vs Bad Pitch** | **Low Views + High ATC** = Exposure problem (fix traffic); **High Views + Low ATC** = Persuasion problem (fix PDP). |
| **Engagement Score** | **Weighted Actions** | Combine scroll depth, image zoom, size-guide clicks, and reviews—not just raw time-on-page. |
| **On-Site Search** | **Purest Intent** | Searchers know what they want; **zero-result searches** = instant merchandising/catalogue gaps. |
| **Catalogue Pareto** | **80/20 Hero Rule** | A small fraction of SKUs drives most revenue—don't fund laggards equally. |
