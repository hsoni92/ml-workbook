# Week 8: Conversion Rate Optimization (CRO)

## What you will learn
- Run CRO as diagnose → hypothesise → test → learn, not one-shot redesigns.
- Pull the friction, trust, and relevance levers deliberately.
- Decompose cart abandonment by funnel step, segment, and intent.
- Measure recovery lift with holdout controls, not headline recovery rates.
- Use heatmaps, scroll maps, and recordings to form testable hypotheses prioritised with ICE.

## What CRO is
**Simple idea:** Conversion rate is completed goal actions divided by visitors — e.g. 50 checkouts / 1000 visits = 5%. CRO improves that ratio without buying more traffic.

**Analogy:** Fixing leaks in a pipe instead of pumping more water — same inlet, more output.

$$\text{Conversion rate} = \frac{\text{conversions}}{\text{visitors}} \times 100$$

**Retailer contrast:** Eleven small tests with seven failures can still compound ~14% checkout lift over a year; one big opinion-driven redesign can ship flat.

```mermaid
flowchart LR
  D[Diagnose] --> H[Hypothesise]
  H --> T[Test]
  T --> L[Learn]
  L --> D
```

**Velocity principle:** More disciplined experiments per month beats one “perfect” test per year — learning compounds.

**Gotcha:** Manipulation and dark patterns erode trust and lifetime value — optimise friction and clarity, not deception.

## Three levers: friction, trust, relevance
**Simple idea:** Most checkout losses trace to extra effort, missing reassurance, or wrong offer for that visitor.

**Analogy:** A hospital procurement portal — mandatory account walls (friction), no compliance badges (trust), generic kits shown to ICU buyers (relevance).

| Lever | Examples |
| --- | --- |
| Friction | Long forms, surprise fees, forced registration |
| Trust | Reviews, guarantees, security badges, clear returns |
| Relevance | Right SKU, segment-specific layout, shipping logic |

Sustainable gains balance all three; fixing only one leaves revenue on the table.

## Measuring cart abandonment
**Simple idea:** Industry-level ~68% abandonment is a blurry average — stage-level funnels show where money leaves.

**Analogy:** “Hospital lost 68% of patients” is useless until you know whether they left at triage, billing, or pharmacy.

**Baseline:**

$$\text{Abandonment} = 1 - \frac{\text{completed purchases}}{\text{carts created}}$$

**Sequential decomposition (example skeleton):** 1000 carts → 650 shipping → 422 payment → 342 purchase exposes which step bleeds most.

| Filter | Why |
| --- | --- |
| Device | Mobile shipping step may abandon ~1.6$\times$ desktop |
| Customer type | e.g. clinics vs hospitals |
| Cart value | High-AOV friction differs |
| Intent-adjusted | Drop idle single-item carts held 7+ days (wishlist behaviour) |

**Impact matrix:** Plot step volume vs abandonment rate — high-high cells are urgent fixes (e.g. mobile shipping fees).

**Gotcha:** Aggregate abandonment confirms leakage somewhere, not where.

## Recovery tactics and true lift
**Simple idea:** “12% recovered by email” overstates impact if 9% would have returned without email.

**Analogy:** Medicine trial without placebo — you credit the pill for healing that would happen anyway.

$$\text{Incremental lift} = \text{recovery}_{\text{treatment}} - \text{recovery}_{\text{holdout}}$$

Example: 12% vs 9% → 3 percentage points attributable to the campaign.

Always run holdout or control; prune sequences that add zero incremental conversion.

## UX analytics tools
**Simple idea:** Analytics tell you that 850 of 1000 visitors did not buy; UX tools show where they looked, scrolled, and gave up.

**Analogy:** Security camera plus footfall counter — count plus behaviour.

| Tool | Reveals |
| --- | --- |
| Click heatmap | Attention clusters and dead zones |
| Scroll map | How far content is seen |
| Session recording | Hesitation, rage clicks, search-then-exit |

**Case pattern:** Clicks only above first product photo → ingredients and reviews never seen → move trust content into top ~85% viewport → A/B validate (e.g. 12% → 14.2% add-to-cart).

**Qual → quant:** One recording is a clue; event logs showing 38% hit the same mobile hurdle is a systemic fix ticket.

## Testable hypotheses
**Simple idea:** Replace “make checkout better” with observation + change + metric prediction.

**Template:**

Because [observed problem with data], if we [specific change], then [metric] will [expected direction/magnitude].

Example: Because 60% of mobile users leave without scrolling, if we move the buy button above the first photo, add-to-cart will rise.

**Pre-commit success criteria** before launch — avoids post-hoc celebrating 0.5% noise.

**Gotcha:** Team A aesthetic tweaks without isolation teach the organisation nothing; Team B’s single-variable test yields a clear verdict.

## ICE prioritisation
**Simple idea:** With limited sprint capacity, score each experiment on Impact, Confidence, Ease (1–10 each).

**Analogy:** Triage in an ER — treat high-impact, likely-to-work, quick fixes before multi-month rewrites.

$$\text{ICE score} = \text{Impact} + \text{Confidence} + \text{Ease}$$

Rank backlog; ship top ICE quick wins while parking low-ease platform bets unless impact dominates.

## Quick recall
**Q:** CRO loop stages? **A:** Diagnose, hypothesise, test, learn.
**Q:** Three levers? **A:** Friction, trust, relevance.
**Q:** Why step-level abandonment? **A:** Aggregate rate hides which checkout stage fails.
**Q:** True email recovery lift? **A:** Treatment recovery minus holdout recovery.
**Q:** Heatmap + scroll map show? **A:** Spatial attention vs vertical reach.
**Q:** ICE stands for? **A:** Impact, confidence, ease — prioritise experiments.

## One-line summary
CRO compounds small, controlled wins by diagnosing friction/trust/relevance gaps, decomposing abandonment, validating UX fixes with hypotheses and holdouts, and prioritising tests with ICE instead of guessing via grand redesigns.


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C-R-O-W-N** (Core CRO Loop)
- **C**onversion levers: **Friction, Trust, Relevance** — fix the leak before buying more traffic.
- **R**ecovery & true lift: Measure **incremental** lift via **holdout** groups, not raw email-click attribution.
- **O**bserve UX behavior: **Heatmaps** (spatial attention), **Scroll maps** (vertical reach), **Session replays** (rage clicks/errors).
- **W**rite testable hypotheses: *If [change], then [metric] improves because [mechanism].*
- **N**umber & rank with **ICE**: **I**mpact × **C**onfidence × **E**ase beats gut-feel redesigns.

### Catchy Acronyms & Visual Hooks

| Hook | Stands For | Quick Memory Rule |
| :--- | :--- | :--- |
| **F-T-R** | **F**riction, **T**rust, **R**elevance | *"Fix The Road"* — 3 levers of every checkout & landing page. |
| **I-C-E** | **I**mpact, **C**onfidence, **E**ase | *"ICE it before you slice it"* — score experiments before building. |
| **CAR** | **C**art **A**bandonment **R**ate | $1 - (\text{Completed} / \text{Carts Created})$ — decompose by step (shipping, login, payment). |
| **Holdout Rule** | True Lift vs. Raw Recovery | *"No holdout, no credit"* — separate organic finishers from promo-driven saves. |
