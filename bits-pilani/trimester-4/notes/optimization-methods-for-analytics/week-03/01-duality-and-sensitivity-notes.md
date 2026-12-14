# Week 3: Duality and Sensitivity

## What you will learn
- Primal vs dual: two views of the same allocation problem.
- Mechanical dual construction from standard-form primal.
- Shadow prices as marginal values of scarce resources.
- Strong duality and complementary slackness tying slack to worth.
- Reduced costs, resource valuation, and ranges of optimality after solving.

## Primal and dual problems
**Simple idea:** The primal chooses quantities; the dual prices the resources those quantities consume.

**Analogy:** Dietitian minimizes food cost meeting nutrition mins; pharma firm maximizes nutrient pill prices capped by food delivery cost--same economy, opposite hats.

Max primal:

$$\max \; c^\top x \quad \text{s.t. } Ax \le b,\; x \ge 0$$

Dual companion:

$$\min \; b^\top y \quad \text{s.t. } A^\top y \ge c,\; y \ge 0$$

| Primal object | Dual object |
| --- | --- |
| Constraint $i$ | Dual variable $y_i$ (resource price) |
| Variable $x_j$ | Dual constraint column |
| Coefficient matrix $A$ | Transpose $A^\top$ |
| RHS $b$ (availabilities) | Dual objective coefficients |
| Objective $c$ | Dual RHS |

- Dual variables $y$ are shadow prices: worth of one more unit of resource $i$.
- Duality supports optimality checks and economic interpretation of LP solutions.

**Gotcha:** Primal and dual look like different stories but optimal objective values match (strong duality) when both are feasible.

## Formulating the dual
**Simple idea:** Follow a recipe--flip minimize/maximize, swap roles of constraints and variables, transpose $A$, swap $b$ and $c$.

Three steps:

1. Write primal in standard form (objective, $A$, $b$, $c$).
2. Apply transformation table (direction, variables <-> constraints, $A \to A^\top$, exchange $b$ and $c$).
3. Write dual explicitly.

Min-cost diet primal $\min c^\top x$ s.t. $Ax \ge b$, $x \ge 0$ pairs with dual $\max b^\top y$ s.t. $A^\top y \le c$, $y \ge 0$ (sign pattern follows primal form).

**Gotcha:** Inequality direction in the dual depends on primal form; always derive from the standard-form template, not memory of a single pattern.

## Economic meaning of dual variables
**Simple idea:** Shadow price = how much optimal profit increases if you gain one more unit of a binding resource (while pattern stays).

Garment example (styles $x_1,x_2$; cotton, dacron, linen caps):

- Solve with 24 kg cotton: max profit INR 10,000.
- Solve with 25 kg cotton, all else fixed: profit INR 10,012 -> $y_1 = 12$ per kg cotton.

| Signal | Slack $s_i = b_i - \text{used}_i$ | Shadow $y_i$ | Action |
| --- | --- | --- | --- |
| Scarce | 0 (binding) | Positive | Buy if price < $y_i$ |
| Abundant | Positive | 0 | Extra units add no profit |

- Procurement rule: purchase only when unit cost < shadow price.

## Strong duality and complementary slackness
**Simple idea:** Total resource value at shadow prices equals max profit; a resource cannot be both idle and valuable.

Strong Duality Theorem:

$$c^\top x^* = b^\top y^*$$

Complementary slackness (per resource $i$):

$$y_i \, s_i = 0$$

| Case | Slack | Shadow price | Interpretation |
| --- | --- | --- | --- |
| Fully used | 0 | $>0$ | Worth buying more (if cheap enough) |
| Leftover | $>0$ | 0 | Not limiting |

- Links algebra (tableau slacks and duals) to capital budgeting and procurement prioritization.

**Gotcha:** Shadow prices are local to the current optimal basis; they change when the production mix changes corners.

## Reduced cost and resource valuation
**Simple idea:** For products not in the plan, reduced cost measures how many rupees short they are of paying for their resources.

Resource valuation for product $j$ with column $a_j$:

$$\text{value consumed} = y^\top a_j$$

Reduced cost (non-basic product):

$$\bar c_j = c_j - y^\top a_j$$

Premium Soda example: profit $c_j = 20$, resources worth $y^\top a_j = 24$ -> $\bar c_j = -4$ gap (need +4 to enter plan).

- Basic variables (in solution): produced, quantity $>0$.
- Non-basic: excluded at zero; reduced cost explains why.

**Gotcha:** Reduced cost judges products; shadow prices judge resources--use both for a full economic reading.

## Post-optimality and sensitivity
**Simple idea:** After solving once, ask how far a coefficient can move before the current corner stops winning.

```mermaid
flowchart LR
  S[Solved optimum] --> P[Change one parameter]
  P --> R{Still same corner?}
  R -->|yes| K[Keep plan]
  R -->|no| V[Re-optimize]
```

- Post-optimality analysis: evaluate scenario without full remodel when possible.
- Sensitivity analysis: responsiveness of optimal plan to profit coefficients, RHS, costs.
- Range of optimality: interval for an objective coefficient where current basis stays optimal (e.g., Regular Soda profit rises $20 \to 22 \to 24$ still same corner; at $26$ a new corner wins).

| Technique | Question answered |
| --- | --- |
| Shadow price | Value of one more resource unit |
| Reduced cost | Improvement needed for dormant product |
| Allowable range | When must we re-solve? |

## Quick recall
**Q:** Dual of $\max c^\top x$, $Ax \le b$, $x \ge 0$? **A:** $\min b^\top y$, $A^\top y \ge c$, $y \ge 0$.
**Q:** What is shadow price? **A:** Increase in optimal objective per extra unit of resource $i$.
**Q:** Strong duality in words? **A:** Max primal profit equals total resource value at optimal dual prices.
**Q:** Complementary slackness? **A:** $y_i s_i = 0$; no simultaneous leftover capacity and positive price.
**Q:** Reduced cost formula? **A:** $\bar c_j = c_j - y^\top a_j$.
**Q:** Premium Soda $20$ profit, $24$ resource value? **A:** $\bar c_j = -4$; needs +4 to enter.
**Q:** Positive slack implies shadow price? **A:** Zero (resource not scarce).
**Q:** Profit rises inside range of optimality? **A:** Plan unchanged; re-solve only when coefficient exits range.

## One-line summary
Duality turns an LP production plan into a price list for scarce inputs--shadow prices and reduced costs say where to spend next, and sensitivity ranges say when the current corner answer still holds.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S.H.A.D.O.W.** (Duality & Sensitivity)
- **S**trong duality — $c^\top x^* = b^\top y^*$ (max profit = total resource value)
- **H**orizontal-to-vertical — transpose $A \to A^\top$, swap $b \leftrightarrow c$, flip $\max \leftrightarrow \min$
- **A**llowable range — interval where the current corner stays optimal
- **D**ual variable $y_i$ — marginal worth of 1 extra unit of resource $i$
- **O**nly buy if — unit cost $<$ shadow price $y_i$
- **W**asted slack — $y_i s_i = 0$ (complementary slackness: idle $\Rightarrow$ $y_i = 0$)

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **$y_i s_i = 0$** | Complementary Slackness | A resource **cannot** be both leftover ($s_i > 0$) and valuable ($y_i > 0$) |
| **$\bar c_j = c_j - y^\top a_j$** | Reduced Cost (Product Gap) | **Shadow prices** judge *resources*; **reduced costs** judge *products* |
| **P.R.I.M.A.L.** | **P**roduction quantities ($x$) | **D.U.A.L.** = **D**ollar **U**nit **A**sset **L**evels ($y$) |
