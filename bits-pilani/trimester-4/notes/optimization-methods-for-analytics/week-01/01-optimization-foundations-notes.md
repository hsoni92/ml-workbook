# Week 1: Optimization Foundations

## What you will learn
- What optimization means in business: one objective, controllable decisions, hard limits.
- How to recognize LP vs nonlinear models and when binary (0-1) variables are required.
- Building models: variables, objective, constraints, parameters, and the Hormuz routing case.
- Expected-cost procurement when disruption and demand are uncertain.
- Feasibility before optimality, calculus for small models, and sensitivity of the optimum.

## What optimization is
**Simple idea:** Pick the best plan you are actually allowed to run, not the cheapest plan on paper.

**Analogy:** Choosing a school bus mix: you cannot hire negative buses or violate the driver limit; among legal mixes you want minimum cost.

- Guided by a single measurable goal: max profit, min cost, max efficiency.
- Decision variables: quantities you control (shipments, bus counts, order size $Q$).
- Constraints: budgets, capacities, deadlines, regulations, non-negativity.
- Linear if objective and constraints are linear in variables; nonlinear otherwise. Both still seek a best feasible choice.
- Core pipeline: understand context, set objective, name variables, write relationships, add constraints, solve, interpret.

| Hormuz route | Cost | Days | Status |
| --- | --- | --- | --- |
| 1 (Strait) | $1.20M | 18 | Infeasible (strait closed) |
| 2 (Cape) | $1.65M | 29 | Infeasible (deadline 25 days) |
| 3 (Multimodal) | $1.45M | 24 | Optimal (best feasible) |

Binary routing model: choose exactly one route with $x_1 + x_2 + x_3 = 1$, $x_i \in \{0,1\}$, minimize $Z = 1.2x_1 + 1.65x_2 + 1.45x_3$.

**Gotcha:** Optimization does not search for the globally cheapest imaginary plan; it searches for the best plan that satisfies every constraint.

## Classic applications (one skeleton)
**Simple idea:** Diet, blending, media mix, plant layout, and yes/no IT projects share the same anatomy.

**Analogy:** Meal planning: cheapest grain mix that still meets minimum protein and fibre.

| Application | Variables | Objective | Typical constraints |
| --- | --- | --- | --- |
| Diet | Grain quantities | Min cost | Nutrient minimums, stock |
| Blending | Ingredient mix % | Max profit / min cost | Quality bands, inventory |
| Media mix | Spend per channel | Max impact | Budget, segment reach |
| Plant space | $m^2$ per activity | Max profit | Floor area, minimum spaces |
| IT computerization | 0/1 per function | Max time saved | Budget, capacity, timeline |

- Continuous variables: any nonnegative amount (kg, rupees, square metres).
- Binary variables: irrevocable yes/no (route, project, computerize payroll or not).
- Qualification test: many alternatives, one measurable objective, constraints that exclude some options.

## Softa Sofa: variables, objective, constraints
**Simple idea:** Six shipment flows from two plants to three warehouses; minimize production plus freight.

Let $x_{ij}$ = sofas from plant $i$ to warehouse $j$.

Objective: $\min Z = \sum_i \sum_j c_{ij} x_{ij}$ (unit costs $c_{ij}$ include production at plant $i$ plus lane freight).

| Group | Mathematics | Meaning |
| --- | --- | --- |
| Plant capacity | $\sum_j x_{1j} \le 2000$, $\sum_j x_{2j} \le 2500$ | Cannot exceed production |
| Warehouse demand | $\sum_i x_{iA} = 1200$, etc. | Must fill orders exactly |
| Non-negativity | $x_{ij} \ge 0$ | No reverse shipments |

- Parameters: capacities, demands, unit costs (fixed inputs the solver reads).
- Decision variables represent choices, not measured historical data.

**Gotcha:** Demand is usually equality ($=$); capacity is inequality ($\le$); confusing them changes what "optimal" means.

## Refinery procurement and expected cost
**Simple idea:** Order crude before you know if Hormuz closes or what demand will be; minimize average cost over scenarios.

**Analogy:** Insurance: you pay a backup reservation fee in calm years to avoid ruin in a closure year.

Single supplier, decision $Q$:

$$\mathrm{TC}(Q) = m \cdot p \cdot \mathbb{E}[D] + (1-m)\,\mathbb{E}\big[s(Q-D)^+ + p(D-Q)^+\big]$$

- $m$ = disruption probability; $D$ = uncertain demand; $s$ = holding cost; $p$ = shortage penalty; $(x)^+ = \max(x,0)$.
- With backup: decisions $Q$ (primary) and $I$ (reserved backup capacity); add reservation $r$ and execution $e$; supply when disrupted is $\min(I,D)$.
- Case study: backup strategy cut expected procurement cost by about 34% versus single-source myopia.

Feasible region example: $0 \le Q \le 300$ (supplier cap). Optimal $Q^* = \arg\min \mathrm{TC}(Q)$ may be 250 while 280 is feasible but suboptimal.

## Feasibility, optimality, and calculus shortcuts
**Simple idea:** Step 1: throw out impossible plans. Step 2: among survivors, pick the best objective value.

```mermaid
flowchart LR
  A[Define variable and objective] --> B[Differentiate / solve LP]
  B --> C[Check feasibility]
  C --> D[Interpret for management]
```

- Every optimal solution is feasible; many feasible solutions are not optimal.
- Univariate pattern: set $f'(x)=0$ for candidates; check $f''(x)$ for min vs max (or sign change of $f'$).

| Mini problem | Key result | Lesson |
| --- | --- | --- |
| Pricing cuts $x$ | $x^*=4$ -> price $1.10$, 9000 units | Maximize profit, not margin or volume alone |
| Average cost $\bar C(q)$ | $q^*=500$, $\bar C=60$ | Check $d^2\bar C/dq^2 > 0$ |
| Factory rate $f(t)$ | Peak day 300, rate 101.33% | Calendar interpretation matters |
| Desert path $T(x)$ | $x^*/\sqrt{x^{*2}+b^2} = w/v$ | Minimize time, not distance |

**Gotcha:** A critical point with zero derivative is a candidate until second-order (or boundary) checks confirm it.

## Sensitivity and robust decisions
**Simple idea:** Change one parameter at a time and ask whether the recommended action moves.

| Change | Effect on pricing optimum |
| --- | --- |
| Variable cost $0.50 \to 0.70$ | Fewer price cuts; higher price |
| Automation lowers quadratic term | Optimal $q$ rises above 500 |
| Factory numerator 800 -> 1000 | Still day 300; rate improves (robust) |
| Faster sand speed | Leave road earlier ($x^*$ decreases) |

- Optimization + sensitivity + interpretation form a loop, not a one-shot spreadsheet.

## Quick recall
**Q:** Three parts every optimization model shares? **A:** Decision variables, single objective, constraints.
**Q:** Why was Route 1 not chosen in Hormuz routing? **A:** Infeasible (strait closed); Route 2 missed the deadline; Route 3 was best feasible.
**Q:** $x_{ij}$ in Softa Sofa? **A:** Sofas shipped from plant $i$ to warehouse $j$; objective minimizes $\sum c_{ij}x_{ij}$.
**Q:** Which are decisions vs parameters in refinery model ($m,p,Q,I$)? **A:** $Q,I$ decisions; $m,p$ parameters.
**Q:** Feasible vs optimal? **A:** Feasible satisfies all constraints; optimal is best objective among feasible.
**Q:** What does $(x)^+$ mean? **A:** $\max(x,0)$; cost applies only when excess or shortfall exists.
**Q:** Why 0-1 variables for IT computerization? **A:** Cannot partially computerize a function; yes/no only.
**Q:** After $d\bar C/dq=0$ at $q=500$, what else? **A:** Verify second derivative positive to confirm minimum.

## One-line summary
Optimization picks the best feasible decision by separating what you control from fixed parameters, honoring constraints first, then comparing objectives--and a numeric solution only becomes policy when interpreted and stress-tested.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **F.O.C.U.S.** (Core Optimization Pipeline)
- **F**easibility first — throw out impossible plans before comparing costs
- **O**bjective — one measurable goal ($\max$ profit or $\min$ cost)
- **C**hoice variables — quantities you control ($x_{ij}$, $Q$, $0/1$ binary)
- **U**nchanging parameters — fixed inputs ($c_{ij}$, capacities, $m$, $p$)
- **S**ensitivity — stress-test the optimum by nudging one parameter at a time

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **D-E-C** | **D**emand ($=$), **E**xcess/Capacity ($\le$), **C**utoff ($x \ge 0$) | Demand is exact ($=$); capacity is a ceiling ($\le$) |
| **$(x)^+$** | Positive part: $\max(x, 0)$ | "Only pay when it's **positive**" (overage or shortage) |
| **0/1 Binary** | Irrevocable Yes/No | Can't build half a route or computerize 30% of payroll |
| **F $\supset$ O** | **F**easible $\supset$ **O**ptimal | Every optimal plan is feasible; most feasible plans are not optimal |
