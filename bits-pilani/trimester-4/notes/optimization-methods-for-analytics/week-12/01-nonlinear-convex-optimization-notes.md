# Week 12: Nonlinear and Convex Optimisation

## What you will learn
- Convex sets and functions; why local minima are global in convex problems.
- NLP structures (quadratic, QCQP, separable, convex) and nonlinear challenges.
- Nonlinear constraints, slack, KKT conditions, and feasibility checks.
- Compute--verify--interpret workflow; how this module closes the course arc.

## Convex sets
**Simple idea:** A set is convex if every straight shortcut between two inside points stays inside.

**Analogy:** A rubber band stretched between two nails on a bowl—if it never lifts off the surface, the feasible region is convex.

- Definition: $S$ convex iff for all $x,y \in S$, $\lambda \in [0,1]$: $\lambda x + (1-\lambda)y \in S$.
- **Intersection** of convex sets is convex—stacking convex constraints keeps convexity.
- Linear equality $Ax=b$ and inequality $a^{\mathsf T}x \le b$ (half-space) are convex.
- **Inventory example:** $\min \sum_i h_i s_i$ s.t. $\sum_i d_i e^{-\beta_i s_i} \le \delta$, $s_i \ge 0$.
  - Non-negativity: intersection of half-spaces.
  - Risk constraint: **sublevel set** of convex $\sum d_i e^{-\beta_i s_i}$ $\Rightarrow$ feasible region convex.

**Gotcha:** One segment leaving the set disproves convexity—you need the test for **all** pairs, not just midpoints.

## Convex functions and global optima
**Simple idea:** A convex function curves upward like a bowl; any valley you find is the lowest valley in a convex feasible region.

**Analogy:** Marble in a mixing bowl—no false side pockets if the bowl and the allowed floor are both convex.

- $f$ convex on convex domain iff $f(\lambda x + (1-\lambda)y) \le \lambda f(x) + (1-\lambda)f(y)$.
- Chord lies on or above the graph; tangent is global **underestimator** (first-order condition).
- Twice differentiable: $\nabla^2 f(x) \succeq 0$ on open convex domain (PSD Hessian).

| Example | Convex? |
| --- | --- |
| Affine $3x+2$ | Convex **and** concave (equality in definition) |
| $x^2$, $e^x$, $\|x\|$, $-\log x$ (for $x>0$) | Yes |
| Nonnegative weighted sum of convex $f_i$ | Convex |

**Minimisation:** convex $f$ + convex inequalities $g_i(x)\le 0$ + affine equalities $Ax=b$ $\Rightarrow$ **every local minimum is global**.

**Gotcha:** For **maximisation**, you need a **concave** objective over a convex set—sign of the problem matters.

## Nonlinear programmes and structures
**Simple idea:** One nonlinear ingredient—objective or any constraint—makes it an NLP, not an LP.

**Analogy:** A spreadsheet where one formula uses `EXP` or `x^2`—the whole model leaves the purely linear world.

- NLP: $\min f(x)$ s.t. $g_i(x) \le 0$, $x \in \mathbb{R}^n$.
- Linear objective + exponential constraint (inventory) is still NLP.

| Structure | Objective | Constraints |
| --- | --- | --- |
| General NLP | Nonlinear possible | Nonlinear possible |
| Unconstrained | Any | None |
| Linearly constrained | Nonlinear | Linear |
| Quadratic | Quadratic | Linear |
| QCQP | Quadratic | Quadratic |
| Separable | $\sum_i f_i(x_i)$ | As specified |
| Convex problem | Convex (min) | Convex ineq., affine eq. |

**Examples:** portfolio variance $x^{\mathsf T}Qx$; risk cap $x^{\mathsf T}Qx \le \rho^2$; facility cost $\sum_i \|x - c_i\|$.

```mermaid
flowchart TD
LP[Linear programming] --> NLP[Nonlinear if any f or g nonlinear]
NLP --> C[Convex NLP: local = global]
NLP --> NC[Non-convex: multiple local minima]
```

**Gotcha:** Classify **each** objective term and **each** constraint separately before picking a solver.

## Challenges: feasibility, local vs global
**Simple idea:** Nonlinear boundaries can curve; algorithms may stop at a nearby valley that is not the lowest valley worldwide.

**Analogy:** Hiking in fog in a mountain range vs in a single convex crater—starting point matters only in the range case.

- Feasible set $F = \{x : g_i(x) \le 0\}$—one violated constraint makes $x$ **infeasible**.
- **Local** minimum: best in a neighbourhood; **global**: best over all feasible $x$.
- Non-convex NLP: several local minima; start point can steer numerical methods.
- Convex case: local $\Leftrightarrow$ global for minimisation.

**Before accepting a numerical solution:**

| # | Question |
| --- | --- |
| 1 | Feasible on **every** original constraint? |
| 2 | KKT / optimality conditions satisfied (within tolerance)? |
| 3 | Local only, or global certificate via convexity? |
| 4 | Sensitive to inputs (demand, costs, $\rho$, $\delta$)? |

**Gotcha:** KKT on a non-convex problem certifies a **local** KKT point, not global optimality.

## Nonlinear constraints and KKT
**Simple idea:** Budget, risk, and non-negativity must **all** hold; slack tells which inequalities are tight.

**Analogy:** Three locks on a gate—all keys must turn; slack is how much each lock is still unused.

**Portfolio:** maximise $\mu^{\mathsf T}x$ s.t. $e^{\mathsf T}x = 1$, $x^{\mathsf T}Qx \le \rho^2$, $x \ge 0$.

| Constraint | Form | Linear? |
| --- | --- | --- |
| Full investment | $e^{\mathsf T}x = 1$ | Yes |
| Risk limit | $x^{\mathsf T}Qx \le \rho^2$ | No (quadratic) |
| No short sales | $x \ge 0$ | Yes |

- Slack for $g_i(x) \le b_i$: $b_i - g_i(x) \ge 0$; **binding** if zero slack.
- **Complementary slackness:** $y_i[b_i - g_i(x)] = 0$; binding does not force $y_i > 0$.

**KKT (convex inequalities + suitable regularity):**

| Condition | Statement |
| --- | --- |
| Stationarity | $\nabla f(\bar x) + \sum_i y_i \nabla g_i(\bar x) = 0$ |
| Primal feasibility | $g_i(\bar x) - b_i \le 0$ |
| Dual feasibility | $y_i \ge 0$ |
| Complementary slackness | $y_i[b_i - g_i(\bar x)] = 0$ |

## Compute, verify, interpret
**Simple idea:** Formulate and classify first; approximate or solve; **verify** constraints; then read economics into the numbers.

**Workflow:**

1. **Formulate** variables, parameters, $f$, constraints, bounds.
2. **Classify** convexity, separability, QCQP vs general NLP.
3. **Select** method: KKT analysis, interior/active-set style solvers, or piecewise-linear LP for separable convex $f(x)=\sum f_i(x_i)$.
4. **Compute** candidate $\bar x$.
5. **Verify** all constraints; compute $\mu^{\mathsf T}\bar x$, risk $\sqrt{\bar x^{\mathsf T}Q\bar x}$, slacks and multipliers.

**Piecewise-linear LP:** breakpoints along each $x_i$ approximate convex separable $f_i$—quality depends on range and breakpoint density.

| Model type | KKT satisfied | Safe conclusion |
| --- | --- | --- |
| Convex objective + convex feasible | Yes (regularity) | Global optimum |
| Non-convex | Yes | Local candidate only |
| Any | Constraint violated | Infeasible—ignore objective value |

**Gotcha:** Expected return $\mu^{\mathsf T}\bar x$ is meaningless if budget or risk constraints fail.

## Course synthesis: LP to nonlinear to constrained analytics
**Simple idea:** Early weeks linearise or structure problems with known geometry; later weeks add curvature, penalties, and rich constraints; always end with feasibility and the right optimality claim.

**Analogy:** Start with flat maps (LP), add hills and fences (NLP + constraints), then learn when the map is a single bowl (convex) so one hike suffices.

```mermaid
flowchart LR
LP2[LP / simplex insight] -->|shadow prices| Dual[Dual + KKT ideas]
Dual --> PD[Primal-dual + reduced gradient on structure]
PD --> Pen[Penalised models e.g. LASSO]
Pen --> NLP2[General NLP]
NLP2 --> CVX[Convex NLP: trust local solution]
```

| Layer | Representative ideas | Guarantees |
| --- | --- | --- |
| Linear programming | Feasible polyhedron, dual bounds | Strong duality (LP) |
| Constrained nonlinear | GRG/RGM, projection, primal-dual | Feasibility-first search |
| Penalised regression | $\mathrm{Loss} + \lambda\|\beta\|_1$ | Convex; global minimum |
| Convex NLP | $x^{\mathsf T}Qx$, exp constraints in inventory | Local = global |
| General non-convex NLP | Multiple starts, merit functions | Verify + structure-dependent |

**Threads to keep:**
- **Feasibility before objective bragging** (schedules, portfolios, forecasts).
- **Dual/multipliers** explain which limits bind (electricity, capacity, risk).
- **Convexity** upgrades "solver output" to "global optimum."
- **Validation** beyond one metric (steel MAPE vs RMSE; LASSO $R^2$ vs model size).

## Quick recall
**Q:** Convex set in words? **A:** Segment between any two points in $S$ stays in $S$.
**Q:** Why inventory feasible set convex? **A:** Half-spaces $\cap$ sublevel of convex exp sum.
**Q:** Linear objective but NLP? **A:** Exponential (or any nonlinear) constraint.
**Q:** QCQP vs quadratic programme? **A:** QCQP has quadratic **constraints** too.
**Q:** Convex minimisation—local min? **A:** It is global.
**Q:** Piecewise-linear LP exact? **A:** Approximation; depends on breakpoints.

## One-line summary
Classify nonlinear models, exploit convexity so local solutions are global, enforce every constraint before interpreting objectives, and read results with the same duality and validation discipline as LP and penalised analytics.


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C-O-N-V-E-X** (Nonlinear & Convex Optimisation)
- **C**onvex sets contain every line segment between any two points in the set.
- **O**ne bowl, one bottom: for convex minimisation, **every local minimum is global**.
- **N**onlinear programmes (NLPs) can have curved objectives and/or curved constraints—watch for local traps.
- **V**erify **feasibility** first, then **KKT** conditions (necessary for smooth NLPs, sufficient under convexity).
- **E**xploit structure: piecewise-linear LP approximates curves, but accuracy depends on **breakpoints**.
- **X**-ray the output: interpret primal solution, dual/shadow prices, and out-of-sample behaviour together.

### Quick Memory Hooks
| Concept | Mnemonic / Visual Hook |
| :--- | :--- |
| **Convexity Superpower** | **Local = Global**: no false valleys in convex minimisation. |
| **Piecewise-Linear LP** | **Connect-the-dots**: fast LP approximation, but only as good as its breakpoints. |
| **Course Arc (LP $\to$ NLP)** | **Lines (LP) $\to$ Bowls (QP) $\to$ Bounds (GP/GRG) $\to$ Prices (Primal-Dual) $\to$ Penalties (LASSO) $\to$ Curves (NLP)**. |
