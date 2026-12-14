# Week 11: Retail Pricing Analytics

> BITS Pilani study notes. For enrolled learners' personal study only.

## What you will learn
- How demand curves turn price into a volume forecast.
- Why profit, not revenue, peaks at an interior price.
- How Excel Solver and SolverTable scale across a catalogue.
- When bundles, skimming, displays and markdowns earn their keep.
- How scenario probabilities and protection limits manage uncertain demand.

## Demand curves and elasticity
**Simple idea:** $Q = D(P)$ maps each price to expected units; the curve slopes down because higher price shrinks buying incentive.

Linear local model: $Q = a - bP$ (elasticity changes along the line). Power model: $Q = A P^E$ (constant elasticity, never hits zero at positive price).

$$\text{Elasticity} = \frac{\%\Delta Q}{\%\Delta P}$$

Above 1: elastic (cut price can raise revenue). Below 1: inelastic (raise price can raise revenue).

Two-point linear fit: 800 units at ₹50 and 600 at ₹100 gives $Q = 1{,}000 - 4P$.

**Gotcha:** Correlation is not causation; rivals, season and marketing may share the blame for a volume move.

## Profit maximisation with Solver
**Simple idea:** Profit is margin per unit times volume: $(P - C) \times Q$. Price enters twice, so the profit curve is an inverted U, not a straight line.

Illustrative table (unit cost ₹50): revenue peaks at ₹80 (1,200 units) but profit peaks near ₹100–110 (₹45,000). Solver on fitted demand $Q = 2{,}400 - 15P$ yields optimum ₹105, 825 units, profit ₹45,375 (+26% vs ₹80).

Vertex formula (linear demand): $P^* = (a + bC) / (2b)$.

```mermaid
flowchart LR
  D[Fit demand from data] --> P["Profit = (P - C) x Q"]
  P --> S[Solver maximize]
  S --> X[Constraints: floor, cap, margin]
```

Solver setup: objective = profit cell; variable = price; constraints $P \geq C$, $P \leq$ price where $Q=0$; use `MAX(0, demand formula)`; method GRG Nonlinear.

**Gotcha:** Highest revenue or volume price is rarely the profit maximum.

## SolverTable for many SKUs
**Simple idea:** Portfolio profit is the sum of each product's contribution; loop Solver per SKU when each has its own quadratic or linear demand.

Three-product classroom example: optimised portfolio profit ₹10,500 beats uniform mark-up rules. Refresh when costs move.

## Bundle pricing
**Simple idea:** Bundles work when segments value items differently and products complement each other; profit is margin times expected volume, with purchase probability falling as bundle price rises.

| Approach | Trade-off |
| --- | --- |
| Separate | Maximum choice |
| Pure bundle | Simple ops, less choice |
| Mixed | Flexibility: alone or together |

Telecom triple play: ₹1,500 at 70% → ₹3.85M; ₹1,800 at 50% → ₹4.25M (higher margin wins despite fewer buyers).

Expected volume $= N \times \text{purchase probability}$. Cannibalisation: if 60% would buy mouse anyway, a laptop+mouse discount may destroy net profit.

Five checks before launch: complementary fit, data-backed demand, incremental profit vs separate sales, competitive response, operational feasibility.

## Price skimming
**Simple idea:** Charge early adopters a high launch price, then step down on a schedule to harvest each segment's willingness to pay.

Segments at \$400, \$250, \$100: one price \$250 earns \$500 from two buyers; skimming \$400 → \$250 → \$100 earns \$750 (+50% vs best single price).

**Analogy:** Harvesting fruit from the top of the tree first, then middle, then windfall for bargain hunters.

Planned price steps are strategy, not panic discounting. Needs IP protection, inelastic early segment and credible quality story.

Conditions that favour skimming: innovation lead, few close substitutes, high switching cost early, capacity to serve adopters at premium service levels. Risks: fast imitation, bad reviews at high price, or a large price-sensitive mass market arriving before costs fall.

| Alternative | When it fits better |
| --- | --- |
| Penetration pricing | Scale and network effects matter more than early margin |
| Competitive parity | Commodity categories with transparent reference prices |

## Visual merchandising
**Simple idea:** Same SKU at same price earns different sales depending on attention, placement and anchors.

Zones: eye level for margin heroes, checkout for impulse, clusters for complements. Anchor display (₹199 coffee beside ₹599 target) reframes perceived value.

Coffee case: eye-level placement with anchor signage lifted unit sales ~45% at full price in four weeks.

Measure conversion, turnover and margin per display square foot against a baseline and control.

Seven-step pipeline (video): select target SKUs → pick zone → design display with anchors → record baseline metrics → run timed test with control → analyse lift vs display-only noise → scale winners and retire discount-trained displays.

**Gotcha:** Constant promotion displays teach customers to wait; perceived value should come from presentation as well as price.

## Uncertain demand and protection limits
**Simple idea:** Model demand as scenarios with probabilities; reserve stock for later, higher-paying buyers using a protection limit.

Scenarios: 30% → 500 units, 50% → 800, 20% → 1,200. Expected demand $= 0.3(500) + 0.5(800) + 0.2(1200) = 790$.

With 300 units: protect 50 → expected total 11,600; protect 100 → 13,200 (better despite fewer early sales).

| Term | Role |
| --- | --- |
| Protection limit | Stock held for late high-paying segment |
| Booking limit | Capacity open to early buyers |

Update scenario weights as early sales arrive; perfection is not required.

## Markdown pricing
**Simple idea:** Planned cuts clear stock before carrying cost and obsolescence eat the investment; staged cuts beat one deep cut when willingness to pay differs by time.

Profit $= (P - \text{cost}) \times Q$, not revenue alone.

Coat example (video): single cut vs sequence (\$120 then \$100) claims \$71,000 vs \$55,000 profit on 600 units left.

Sector habits: fast fashion shallow frequent cuts; grocery steep near expiry; seasonal deep post-holiday.

Framework: compare overstock to season left, estimate elasticity and weekly carrying cost, sequence prices, monitor sell-through.

## Week 11 cheat sheet
| Pitfall | Fix |
| --- | --- |
| Price for revenue | Solver on contribution profit |
| Bundle discount = win | Margin × probability vs separate baseline |
| One forecast demand | Scenarios plus expected profit |
| Single markdown | Sequence by elasticity over time |
| Demand curve = decision | Always pair with unit cost |


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **P-R-I-C-E-S**
- **P**rice **E**lasticity ($E$) — $|E| > 1$ is **E**lastic (sensitive: cut price $\rightarrow$ revenue up); $|E| < 1$ is **I**nelastic (raise price $\rightarrow$ revenue up)
- **R**evenue $\neq$ **P**rofit — Always maximise $(P - C) \times Q$, not $P \times Q$
- **I**ntegrate **B**undles — Bundling works best when customer valuations are **negatively correlated**
- **C**apture **S**kimming — Start **high** for innovators, then step down for price-sensitive segments
- **E**xpect **U**ncertainty — Use **protection limits** (save seats/units for high-margin late buyers)
- **S**alvage with **M**arkdowns — Clear seasonal stock before value drops to zero, using dynamic markdowns

### Catchy Acronyms & Visual Hooks

| Concept | Mnemonic / Hook | Quick Meaning |
|---|---|---|
| **Elasticity Rule** | **E**lastic = **E**asy to lose buyers ($\|E\| > 1$) | Lower price to boost revenue; **I**nelastic ($\|E\| < 1$) $\rightarrow$ raise price |
| **Bundle Magic** | **N**egative correlation = **N**ice bundle | Pure bundling smooths out opposite willingness-to-pay |
| **Skimming vs Penetration** | **S**kim = **S**tart high, **P**enetrate = **P**rice low | Skim early adopters; penetrate for fast market share |
| **Protection Limit** | *Protect the high-fare, cap the discount* | Never sell a low-margin unit if expected high-margin demand > remaining capacity |
