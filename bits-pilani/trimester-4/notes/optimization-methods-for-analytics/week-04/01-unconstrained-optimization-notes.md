# Week 4: Unconstrained Optimization

## What you will learn
- Why "unconstrained" still prices resources inside the objective.
- Profit as $P(x)=R(x)-C(x)$ and stationary points where slope is zero.
- First-order condition (FOC): find candidates; second-order condition (SOC): classify them.
- Convex sets, convex/concave shapes, and local vs global optima.
- Four-step argument proving a marketing budget is globally best.

## Unconstrained problems
**Simple idea:** No constraint line under the problem--but borrowing and advertising costs sit inside $C(x)$, so spending still hurts when returns fade.

**Analogy:** Replacing "spend at most INR 50 lakh" with "each extra rupee has a financing cost" asks what is worth spending, not what is permitted.

$$\max_x P(x) = R(x) - C(x)$$

- $x$ = decision vector (e.g., marketing spend).
- $C(x)$ includes cash spend plus interest on funds raised.
- Many algorithms (gradient descent, Newton methods, ML training losses) start from this form.

| Framing | Question asked |
| --- | --- |
| Constrained | What is allowed? |
| Unconstrained objective | What is economically worth it? |

**Gotcha:** Absence of explicit constraints is not absence of trade-offs; they are folded into $R$ and $C$.

## Objective functions and stationary points
**Simple idea:** Follow the slope of profit; where slope hits zero, one more rupee neither helps nor hurts on the margin.

$$P'(x) = R'(x) - C'(x)$$

Setting $P'(x)=0$ gives **marginal revenue equals marginal cost**:

$$R'(x) = C'(x)$$

| Sign of $P'(x)$ | Profit trend | Managerial reading |
| --- | --- | --- |
| $>0$ | Rising | Extra spend still pays |
| $=0$ | Stationary | MB = MC |
| $<0$ | Falling | Costs dominate |

Stationary point shapes (need more than FOC):

- Local maximum (peak)
- Local minimum (valley)
- Flat inflection / saddle (not an optimum)

**Gotcha:** MB = MC locates a candidate only; curvature decides if it is a peak or trap.

## First-order condition (FOC)
**Simple idea:** Three moves--define objective, differentiate, solve $P'(x)=0$.

Example narrative: derivative vanishes at INR 75 lakh marketing budget.

| Start-up | Same $P'(x)=0$ at 75L | True nature |
| --- | --- | --- |
| A | Yes | Maximum (good spend) |
| B | Yes | Minimum (worst spend) |
| C | Yes | Inconclusive / inflection |

Classic pitfall: $f(x)=x^3$ has $f'(x)=3x^2=0$ at $x=0$ but no maximum or minimum (function rises on both sides).

**Gotcha:** FOC answers "where to investigate," not "stop here."

## Second-order condition (SOC)
**Simple idea:** Second derivative checks bowl direction at the candidate.

At stationary $x^*$:

| $P''(x^*)$ | Classification |
| --- | --- |
| $<0$ | Local maximum (inverted bowl) |
| $>0$ | Local minimum (bowl) |
| $=0$ | Inconclusive--higher-order test or local inspection |

- Start-up A: $P''<0$ at 75L -> approve budget as local peak.
- Start-up B: $P''>0$ at 75L -> same FOC point is worst nearby spend.
- Start-up C: $P''=0$ -> need more analysis.

**Gotcha:** SOC proves local quality, not global--unless shape (convexity/concavity) extends across the whole feasible range.

## Convex sets and convex functions
**Simple idea:** A convex feasible set has no holes; a convex function is a single bowl with one bottom; concave is one peak--perfect for profits with diminishing returns.

Convex set: segment between any two feasible points stays feasible (e.g., budgets between INR 40L and 90L).

Convex function: line between graph points stays above the curve (cost-like).

Concave function: inverted bowl (profit rises, peaks once, then falls).

```mermaid
flowchart TD
  C[Convex feasible set] --> F[Function shape]
  F --> M[Min convex / max concave]
  M --> G[Local optimum = global]
```

| Shape | Typical use | Global guarantee |
| --- | --- | --- |
| Convex | Minimize cost | Any local min is global min |
| Concave | Maximize profit | Any local max is global max |
| Non-convex | Multiple hills | Algorithms may stick on wrong hill |

**Gotcha:** Marketing profit with diminishing returns is modeled concave; verify concavity before trusting a single peak.

## Global optimality and solution quality
**Simple idea:** Chain FOC + SOC + global concavity to stop searching alternate budgets.

Four steps (maximize concave profit):

1. FOC: $P'(x^*)=0$ (e.g., $x^*=75$ lakh).
2. SOC: $P''(x^*)<0$ -> local maximum.
3. Concavity: $P''(x)<0$ for all feasible $x$.
4. Conclusion: local maximum is global maximum.

Five desirable solution properties:

| Property | Meaning |
| --- | --- |
| Feasible | Respects problem assumptions |
| Stationary | Found via $P'=0$, not guesswork |
| Unique | No tie between equally good budgets |
| Stable | Small perturbations do not flip decision wildly |
| Globally optimal | No better feasible $x$ anywhere |

**Gotcha:** Without step 3, comparing only neighbours (70L, 75L, 80L) proves local, not global, superiority.

## Quick recall
**Q:** Unconstrained means unlimited budget? **A:** No--financing and spend costs live inside $C(x)$.
**Q:** Stationary point economically? **A:** Where $R'(x)=C'(x)$ (MB = MC).
**Q:** FOC three steps? **A:** Define objective, differentiate, set derivative zero.
**Q:** $f(x)=x^3$ at $x=0$? **A:** Derivative zero but not optimum (inflection).
**Q:** $P''>0$ at stationary point? **A:** Local minimum (valley).
**Q:** Convex set definition? **A:** Line segment between feasible points remains feasible.
**Q:** Concave profit curve implication? **A:** Single peak; maximizing finds global best if concave throughout.
**Q:** Four steps to global max at 75L? **A:** FOC, SOC ($P''<0$), concavity everywhere, hence global.

## One-line summary
Unconstrained optimization finds where marginal benefit meets marginal cost, uses second derivatives to separate peaks from valleys, and uses concavity to promote a verified local peak to the one globally best marketing spend.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **P.E.A.K.** (4-Step Global Optimality)
- **P**rime ($P'(x^*) = 0$) — **FOC**: find stationary candidates where $R'(x) = C'(x)$
- **E**xamine curvature ($P''(x^*)$) — **SOC**: $< 0$ peak, $> 0$ valley, $= 0$ inconclusive
- **A**ll-$x$ shape — verify concavity ($P''(x) < 0$ everywhere) or convexity
- **K**ing of the hill — local optimum is promoted to **global** optimum

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **Sad vs Happy** | $P'' < 0$ ($\cap$ frown) vs $P'' > 0$ ($\cup$ smile) | **Frown** = maximum (peak); **Smile** = minimum (valley) |
| **MB = MC** | $R'(x) = C'(x)$ | FOC says *where to look*, **not** *stop here* (watch $x^3$!) |
| **F.U.S.S.G.** | **F**easible, **U**nique, **S**tationary, **S**table, **G**lobally optimal | Five hallmarks of a high-quality solution |
