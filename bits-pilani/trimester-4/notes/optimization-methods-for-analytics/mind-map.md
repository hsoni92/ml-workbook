# Optimization Methods for Analytics — Revision Mind Map

> Weeks 1–12: model, solve, interpret, then ask what changes when data or costs shift.

## Course arc

```mermaid
flowchart TD
    W1["W1 Model building<br/>vars, objective, constraints"] --> W2["W2 LP and simplex<br/>corners, slack"]
    W2 --> W3["W3 Duality and sensitivity<br/>shadow prices, ranges"]
    W3 --> W4["W4 Unconstrained NLP<br/>FOC, SOC, convexity"]
    W4 --> W5["W5 Gradient descent<br/>iterative first-order"]
    W5 --> W6["W6 Newton<br/>Hessian, quadratic convergence"]
    W6 --> W7["W7 QP and KKT<br/>OLS as QP"]
    W7 --> W8["W8 Gradient projection<br/>stay feasible"]
    W8 --> W9["W9 Reduced gradient<br/>GRG on equalities"]
    W9 --> W10["W10 Primal-dual<br/>merit, IPM"]
    W10 --> W11["W11 LASSO<br/>sparsity, CV"]
    W11 --> W12["W12 Convex NLP<br/>KKT synthesis"]
```

| Week | Module | Core sentence |
| --- | --- | --- |
| 1 | Data analysis and optimization | Feasible plans first; then maximize or minimize the objective |
| 2 | Linear programming and simplex | Linear objective and constraints; optimum at a corner |
| 3 | Duality and post-optimality | Dual prices resources; sensitivity says when to re-solve |
| 4 | Unconstrained optimisation | Stationary points from FOC; SOC and concavity pick the type |
| 5 | Gradient descent | Walk downhill: $w_{k+1} = w_k - \alpha \nabla J$ |
| 6 | Newton's method | Use curvature: $d = -H^{-1}\nabla f$ |
| 7 | Quadratic programming | $\min \frac{1}{2}x^\top H x + c^\top x$ with linear constraints; KKT |
| 8 | Gradient projection | Step, then project back into the feasible set |
| 9 | Reduced gradient (GRG) | Partition basic/nonbasic; optimize in reduced space |
| 10 | Primal-dual methods | Couple primal and dual steps; merit for feasibility |
| 11 | LASSO and regularisation | L1 shrinks some coefficients to zero; pick $\lambda$ by CV |
| 12 | Nonlinear convex optimisation | Convex feasible set + convex $f$ implies local = global |

---

## Week 1: Foundations

- Triplet: decision variables, objective, constraints; parameters are fixed inputs
- LP if linear in variables; NLP if nonlinear; binary/integer for yes-no choices
- Feasible region; optimality only among feasible points
- Translate word problems (Hormuz routing, refinery procurement) to math
- Sensitivity: which constraint or cost move changes the optimal plan

## Week 2: Linear programming

- Standard form: minimize $c^\top x$ s.t. $Ax = b$, $x \ge 0$
- Graphical method: feasible polygon; optimum at a vertex
- Simplex: move along edges to improving corners; slacks = unused capacity
- Special cases: unbounded, infeasible, multiple optima
- Artificial variables / Big M (setup for Week 3)

## Week 3: Duality and sensitivity

- Primal–dual pairs; weak and strong duality; $c^\top x^* = b^\top y^*$
- Complementary slackness: $y_i s_i = 0$
- Shadow price (dual value): marginal value of relaxing constraint $i$
- Reduced cost: penalizes unused activity columns
- Ranges of optimality for objective coefficients and right-hand sides

## Week 4: Unconstrained optimisation

- Profit $P(x) = R(x) - C(x)$; maximize or minimize
- FOC: $\nabla f(x) = 0$ (stationary); SOC: Hessian sign
- Convex function: one bowl; concave profit $\Rightarrow$ local max is global
- Classification: max/min/saddle via second derivative or Hessian definiteness

## Week 5: Gradient descent

- Loop: forward, loss, backward (chain rule), update
- $w_{k+1} = w_k - \alpha \nabla J(w_k)$
- Learning rate: too small crawls, too large diverges
- Stopping: tolerance on $\|\nabla J\|$ or loss plateau; cost per iteration

## Week 6: Newton's method

- Hessian $H$ captures curvature; Newton direction solves $H d = -\nabla f$
- Quadratic convergence near root; expensive $O(n^3)$ per step
- Rosenbrock and ill-conditioning; when to prefer GD vs Newton
- Line search inside Newton for globalisation

## Week 7: Quadratic programming

- $\min \frac{1}{2} x^\top H x + c^\top x$ subject to linear constraints
- $H$ positive semidefinite $\Rightarrow$ convex QP; unique min on convex set
- KKT: stationarity, primal/dual feasibility, complementary slackness
- OLS: $H = X^\top X$, normal equations $X^\top X \beta = X^\top y$

## Week 8: Gradient projection

- $\min f(x)$ s.t. $x \in \Omega$; feasible iterate each step
- Update $x_{k+1} = P_\Omega(x_k - \alpha \nabla f(x_k))$
- Projection onto box or polyhedron; active constraints at optimum
- Cauchy point along projected direction; convergence when projected gradient small

## Week 9: Reduced gradient (GRG)

- Partition $x$ into basic $y$ and nonbasic $x$ with $Ay + Nx = b$
- Reduced gradient $\nabla F$ in nonbasic space
- Line search maintaining feasibility; basis change when a bound hit
- Applications: production planning with equalities; steel forecast case

## Week 10: Primal-dual

- Simultaneous updates on primal $x$ and dual $\lambda$
- Merit function balances optimality violation and constraint violation
- Active-set vs interior-point flavors; when dual information helps managers

## Week 11: LASSO and regularisation

- Bias–variance; overfitting when $p \gg n$
- Lasso: $\min \text{Loss} + \lambda \|\beta\|_1$; promotes sparsity
- Ridge (L2) shrinks all; elastic net mixes L1 and L2
- Soft thresholding; coordinate descent; choose $\lambda$ via CV / BIC / stability

## Week 12: Nonlinear convex and synthesis

- Convex set: line segment inside; convex $f$: chord above graph
- $H \succeq 0$ for convex $f$; KKT necessary/sufficient under constraint qualification
- NLP types: QCQP, separable, convex programs
- **Thread:** LP (corners) $\to$ sensitivity (dual) $\to$ smooth (GD/Newton) $\to$ constrained (projection, GRG, primal-dual) $\to$ statistical (LASSO) $\to$ general convex NLP

---

## Method picker

| Problem shape | Start here |
| --- | --- |
| Linear objective and constraints | Simplex / LP solver |
| Need shadow prices and ranges | Dual + sensitivity (Week 3) |
| Smooth unconstrained | GD (cheap) or Newton (few iterations) |
| Quadratic objective, linear constraints | QP + KKT |
| Simple feasible set (box, polyhedron) | Gradient projection |
| Many equalities, few bounds | GRG / reduced gradient |
| Penalized regression, sparsity | Lasso + CV |
| Convex NLP | Convex solver + verify KKT |

## Formula sheet

| Item | Formula |
| --- | --- |
| LP primal | $\min c^\top x$ s.t. $Ax = b$, $x \ge 0$ |
| Strong duality | $c^\top x^* = b^\top y^*$ (LP) |
| Complementary slackness | $y_i (b_i - a_i^\top x) = 0$ (inequality form) |
| FOC | $\nabla f(x^*) = 0$ |
| GD update | $w_{k+1} = w_k - \alpha \nabla J$ |
| Newton step | $H d = -\nabla f$ |
| QP objective | $\frac{1}{2} x^\top H x + c^\top x$ |
| Normal equations | $X^\top X \beta = X^\top y$ |
| Lasso | $\min \|y - X\beta\|^2 + \lambda \|\beta\|_1$ |
