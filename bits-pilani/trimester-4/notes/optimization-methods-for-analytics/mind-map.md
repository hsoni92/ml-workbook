# Optimization Methods for Analytics: Revision Mind Map

> One question runs through all twelve weeks: given many possible decisions, how do we pick the best one that is allowed, and how do we know we have found it?

## How to read this page

The course moves in four stages. Weeks 1 to 3 build the language and solve the one fully tractable model, the linear program. Weeks 4 to 6 drop the constraints and study smooth problems, first on paper and then with algorithms that improve a guess step by step. Weeks 7 to 10 put constraints back and give one method for each way of respecting them. Weeks 11 and 12 connect the machinery to machine learning and to the general convex case, where the guarantees come from. Each weekly story below says what the week adds, why it was needed after the week before, and what it hands to the next one. Jargon is explained where it first appears.

## Course arc

```mermaid
flowchart TD
    W1["W1 Model building<br/>variables, objective, constraints"] --> W2["W2 LP and simplex<br/>corners, slack"]
    W2 --> W3["W3 Duality and sensitivity<br/>shadow prices, ranges"]
    W3 --> W4["W4 Unconstrained NLP<br/>FOC, SOC, convexity"]
    W4 --> W5["W5 Gradient descent<br/>iterative, first-order"]
    W5 --> W6["W6 Newton<br/>Hessian, quadratic convergence"]
    W6 --> W7["W7 QP and KKT<br/>least squares as a QP"]
    W7 --> W8["W8 Gradient projection<br/>stay feasible"]
    W8 --> W9["W9 Reduced gradient<br/>GRG on equalities"]
    W9 --> W10["W10 Primal-dual<br/>merit function, interior point"]
    W10 --> W11["W11 LASSO<br/>sparsity, cross-validation"]
    W11 --> W12["W12 Convex NLP<br/>KKT synthesis"]
```

| Week | Module | Core sentence |
| --- | --- | --- |
| 1 | Optimization foundations | Describe the problem first: what you choose, what you want, what limits you |
| 2 | Linear programming and simplex | Linear objective and constraints put the optimum at a corner |
| 3 | Duality and sensitivity | The dual prices the resources; sensitivity says when to re-solve |
| 4 | Unconstrained optimisation | The first-order condition finds candidates; the second-order condition and convexity classify them |
| 5 | Gradient descent | Walk downhill: $w_{k+1} = w_k - \alpha \nabla J(w_k)$ |
| 6 | Newton's method | Use curvature as well as slope: $H d = -\nabla f$ |
| 7 | Quadratic programming | Curved objective, linear constraints; recognise the optimum with KKT |
| 8 | Gradient projection | Take a gradient step, then project back into the feasible set |
| 9 | Reduced gradient (GRG) | Let equalities fix some variables; search only over the rest |
| 10 | Primal-dual methods | Move the plan and the prices together; judge progress with a merit function |
| 11 | LASSO and regularisation | Add a price on complexity; L1 sets some coefficients exactly to zero |
| 12 | Nonlinear convex optimisation | Convex problem: local equals global, and KKT certifies the answer |

---

## Week by week

### Week 1: Foundations

Every later method needs a problem written in a standard form, so the course starts there. A model has **decision variables** (what you control), an **objective** (the quantity to minimise or maximise) and **constraints** (the limits); **parameters** are fixed inputs such as costs and capacities. A **feasible** point satisfies every constraint, and an **optimal** point is the best feasible one, so a plan that breaks a constraint is never an answer however good its objective looks.

- If everything is linear the model is a linear program (LP); if anything is curved it is a nonlinear program (NLP); yes/no choices use binary variables.
- Word problems (shipping routes, refinery procurement) are translated into this triplet before any solving.
- A quick calculus pass on small one-variable models previews Week 4, and sensitivity asks which input change would alter the best plan.
- Hands to Week 2: the most important special case, all-linear models.

### Week 2: Linear programming

When the objective and every constraint are linear, the feasible region is a polygon (a polyhedron in many variables) with flat sides, and the best point sits at a corner. That is why the problem can be solved completely.

- Standard form: minimise $c^\top x$ subject to $Ax = b$, $x \ge 0$; a **slack variable** turns each "at most" limit into an equality and measures unused capacity.
- With two variables, draw the region and compare corners (graphical method).
- With more variables, **simplex** moves from corner to neighbouring better corner using a tableau (a table of the equations) until no move improves.
- Special cases: unbounded, infeasible, several optima. Artificial variables and Big M handle starting points that are not obvious.
- Hands to Week 3: the final tableau contains numbers we have not yet interpreted.

### Week 3: Duality and sensitivity

The unused numbers in the final tableau are prices. Every LP has a companion **dual** problem whose variables price the resources the plan consumes.

- **Weak and strong duality:** any feasible dual value bounds the primal, and at the optimum they are equal, $c^\top x^* = b^\top y^*$.
- **Shadow price:** the extra objective value from one more unit of a resource. **Complementary slackness** ($y_i s_i = 0$) says a resource with spare capacity has price zero.
- **Reduced cost:** how far a product that is not being made falls short of paying for the resources it would use.
- **Ranges of optimality** say how far a cost or limit can move before the plan must be re-solved.
- Hands to Week 4: constraints were central here; next we remove them.

### Week 4: Unconstrained optimisation

With nothing limiting the variables, calculus decides everything. The **first-order condition (FOC)** says the gradient (the vector of slopes) is zero at a candidate. The **second-order condition (SOC)** looks at curvature, the Hessian (the matrix of second derivatives), to say whether the candidate is a maximum, a minimum or a saddle.

- For profit $P(x) = R(x) - C(x)$ the FOC says marginal revenue equals marginal cost.
- A **convex** function curves like a bowl (any local minimum is global); a **concave** one like a hill. A concave profit with a local maximum therefore has a global maximum.
- Hands to Week 5: this works on paper only while the equations can be solved by hand.

### Week 5: Gradient descent

For large models the FOC cannot be solved symbolically, so we start from a guess and improve it repeatedly using local slope only.

- Loop: compute the loss, compute the gradient (the chain rule in neural networks), then update $w_{k+1} = w_k - \alpha \nabla J(w_k)$.
- The **learning rate** $\alpha$ is the step length: too small crawls, too large oscillates or diverges.
- Stop when the gradient is small, the loss stops changing, or the iteration budget is used. Each iteration is cheap.
- Hands to Week 6: one step size cannot suit regions with different curvature.

### Week 6: Newton's method

Newton's method adds the missing information, curvature, so the step is shaped by the surface instead of a tuned constant.

- The Newton step solves $H d = -\nabla f$, with $H$ the Hessian.
- Near a solution it converges very fast (**quadratic convergence**: the error roughly squares each step), but each step costs about $O(n^3)$ for $n$ variables.
- Tough surfaces such as the Rosenbrock function (a curved narrow valley) show why: gradient descent zig-zags, Newton cuts across. A line search or damping keeps Newton safe far from the answer.
- Hands to Week 7: the objective whose Hessian is constant, the quadratic.

### Week 7: Quadratic programming

Constraints return, kept linear, while the objective curves: $\min \tfrac{1}{2} x^\top H x + c^\top x$. Everything depends on the matrix $H$.

- If $H$ is positive semidefinite (no negative curvature), the QP is **convex**: any local minimum is global.
- **KKT conditions** (named after Karush, Kuhn and Tucker) recognise a constrained optimum: stationarity, primal feasibility, dual feasibility ($\mu \ge 0$) and complementary slackness.
- Ordinary least squares is an unconstrained QP with $H = X^\top X$, giving the normal equations $X^\top X \beta = X^\top y$.
- Hands to Week 8: KKT tells us what the answer looks like but not how to walk to it.

### Week 8: Gradient projection

To use gradient steps while staying inside the feasible set $\Omega$, take the step and then **project**, meaning move to the nearest feasible point: $x_{k+1} = P_\Omega(x_k - \alpha \nabla f(x_k))$.

- Projection onto a box is clipping each coordinate; onto a hyperplane it is a short formula.
- Along the projected path the direction changes at breakpoints where a variable hits a bound; the **Cauchy point** is the first segment minimum, and the variables stuck at bounds form the active set.
- Stop when the projected gradient is small.
- Hands to Week 9: projection repairs a violated constraint after the fact; next we use the constraints up front.

### Week 9: Reduced gradient (GRG)

Equality constraints mean some variables are not free. Split $x$ into **basic** variables $y$ (settled by the equations) and **nonbasic** variables $x$ (free), with $Ay + Nx = b$ in the linear case.

- The **reduced gradient** is the slope of the objective along moves that keep the constraints true, so we search only the nonbasic space.
- A line search re-solves the equations at each trial; if a basic variable hits a bound, swap which variables are basic.
- The generalised version (GRG) handles nonlinear equalities. The steel-price forecast case mixes forecasts under a weights-sum-to-one equality.
- Hands to Week 10: we have used only the primal variables; constraint prices can be used too.

### Week 10: Primal-dual methods

A constrained problem has a plan (primal) and prices for its limits (dual, the multipliers). Primal-dual methods update both together.

- The **Lagrangian** combines objective and constraints; a **merit function** adds the objective and a penalty on constraint violation so steps are ranked on both.
- Families: active-set (guess which constraints bind), Newton-type (linearise KKT), interior-point (stay strictly inside with a barrier that is reduced to zero).
- A run is judged on feasibility, cost, iterations, runtime and memory, not iterations alone.
- Hands to Week 11: the same trade of objective against a penalty appears in prediction models.

### Week 11: LASSO and regularisation

A model that fits training data too well (**overfitting**) predicts badly on new data, especially when predictors $p$ outnumber observations $n$. **Regularisation** adds a price on complexity.

- LASSO: minimise $\text{Loss} + \lambda \lVert\beta\rVert_1$. The L1 penalty (sum of absolute coefficients) sets some coefficients exactly to zero, so it also selects features; ridge (L2, squared coefficients) shrinks all but rarely reaches zero; elastic net mixes both.
- **Soft thresholding** is the one-coefficient update that zeroes small signals; coordinate descent applies it one coefficient at a time.
- Choose the weight $\lambda$ with cross-validation (CV), BIC or stability selection, and judge the final model on a holdout set.
- Hands to Week 12: LASSO is solvable to a global minimum because it is convex; why that matters is the last topic.

### Week 12: Nonlinear convex optimisation and synthesis

A **convex set** contains the segment between any two of its points; a **convex function** has its chord above its graph, equivalently $H \succeq 0$. A convex problem has one valley, so local equals global.

- General NLPs include quadratic programs, QCQPs (quadratic objective and constraints), separable problems and portfolio models.
- KKT conditions certify a candidate; they are sufficient for a global optimum only when the problem is convex, and need a constraint qualification (a regularity condition) to be necessary.
- Compute, verify every constraint, check KKT, say whether the answer is local or global, and test sensitivity.
- **Thread of the course:** LP (corners) $\to$ duality (prices) $\to$ smooth unconstrained (GD, Newton) $\to$ constrained (QP, projection, GRG, primal-dual) $\to$ statistical (LASSO) $\to$ general convex NLP.

---

## Method picker

| Problem shape | Start here | Why |
| --- | --- | --- |
| Linear objective and constraints | Simplex or an LP solver (Week 2) | Optimum at a corner |
| Need resource prices or want to know when to re-solve | Dual and sensitivity (Week 3) | Shadow prices, reduced costs, ranges |
| Smooth, no constraints, small problem | FOC and SOC (Week 4) | Solve by hand and classify |
| Smooth, no constraints, very large | Gradient descent (Week 5) | Cheap iterations |
| Smooth, no constraints, moderate size | Newton (Week 6) | Few, expensive iterations |
| Quadratic objective, linear constraints | QP with KKT (Week 7) | Constant Hessian, convexity check |
| Simple feasible set (box, polyhedron) | Gradient projection (Week 8) | Projection is cheap |
| Many equalities, few bounds | Reduced gradient / GRG (Week 9) | Fewer free variables |
| Constraints with prices needed, large scale | Primal-dual or interior point (Week 10) | Uses plan and prices together |
| Penalised regression, sparsity, $p \gg n$ | LASSO with CV (Week 11) | Fit and select together |
| Convex NLP | Convex solver, then verify KKT (Week 12) | Local equals global |

## Formula sheet (short form)

Full list, symbols and conditions are in [FORMULA.md](FORMULA.md); these are the ones to know cold.

| Item | Formula | Valid when |
| --- | --- | --- |
| LP standard form | $\min c^\top x$ s.t. $Ax = b$, $x \ge 0$ | Linear objective and constraints |
| Strong duality | $c^\top x^* = b^\top y^*$ | Primal and dual both feasible |
| Complementary slackness | $y_i s_i = 0$ | At an optimal primal-dual pair |
| FOC | $\nabla f(x^*) = 0$ | $f$ differentiable, no constraints |
| GD update | $w_{k+1} = w_k - \alpha \nabla J(w_k)$ | Minimising a differentiable $J$ |
| Newton step | $H d = -\nabla f$ | $H$ invertible, near the solution |
| QP objective | $\tfrac{1}{2} x^\top H x + c^\top x$ | Linear constraints |
| Normal equations | $X^\top X \beta = X^\top y$ | $X^\top X$ invertible |
| LASSO | $\min \lVert y - X\beta\rVert^2 + \lambda \lVert\beta\rVert_1$ | $\lambda \ge 0$, standardised predictors |
