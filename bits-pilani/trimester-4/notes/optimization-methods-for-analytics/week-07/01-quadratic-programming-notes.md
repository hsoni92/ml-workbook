# Week 7: Quadratic Programming and Least Squares

## Where this fits
Weeks 4 to 6 removed the constraints. The objective was a surface, an algorithm walked downhill on it, and nothing stopped the walk anywhere. Real decisions rarely look like that: money must add up to a budget, quantities cannot be negative, caps apply. This week puts the constraints back, keeps them linear exactly as in Linear Programming (week 2), and lets the objective curve. A curved (quadratic) objective over a linear feasible region is called a Quadratic Programme (QP).

The week answers one question: **what can we say about a QP before we solve it, and how do we recognise its optimum when we see one?** Almost everything turns on one symmetric matrix, $H$. The week ends with an unexpected case: ordinary regression is itself a QP with no constraints. Week 8 then takes up the harder problem of actually moving toward the optimum while staying inside the constraints.

## What you will learn
- Write a QP in standard form and keep the questions "is it allowed?" and "is it best?" separate.
- Compute the gradient and Hessian of a quadratic and read the shape of the surface from the definiteness of $H$.
- Say what convexity guarantees (local is global) and what it does not (uniqueness, existence of a feasible point).
- Check the four Karush-Kuhn-Tucker (KKT) conditions on a small problem and read the multipliers as prices.
- Derive the normal equations of least squares as the stationarity condition of an unconstrained QP, and explain why the squared-error objective is a modelling choice.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Quadratic Programme (QP) | Quadratic objective, linear constraints | Choose portfolio weights to balance return and risk |
| Feasible region | The set of points that satisfy every constraint | Weights that sum to 1 and are not negative |
| Gradient $\nabla f$ | Vector of slopes; zero at a flat point | $Hx + c$ for a quadratic |
| Hessian $\nabla^2 f$ | Matrix of curvatures | $H$ for a quadratic, the same everywhere |
| Positive definite ($H \succ 0$) | Curves upward in every direction | A strict bowl |
| Positive semidefinite ($H \succeq 0$) | Curves upward or stays flat, never down | A bowl with a flat floor |
| Convex | A straight line between two points never dips below the surface | Single basin, no side valleys |
| KKT conditions | Four checks that identify a constrained optimum | Stationarity, primal, dual, slackness |
| Multiplier ($\lambda$, $\mu$) | The price of a constraint: gain from relaxing it slightly | Value of raising an asset cap |
| Active constraint | An inequality that holds with equality at the point | A weight sitting exactly on its cap |
| Residual | Observed value minus predicted value | Actual sales minus forecast |
| Sum of squared errors (SSE) | Total of squared residuals | The regression objective |

## Part 1: What a QP is and why it needs a curved objective

**The running example.** An investor splits capital across assets. Expected return is linear in the weights: double a weight and you double its contribution. Risk is different. It depends on how asset returns move together, which the covariance matrix records, so it contains products of weights. Return minus a risk penalty therefore contains a quadratic term, and no linear programme can carry it. That is why QP exists.

In a QP the constraints stay linear and only the objective gains a quadratic term. The standard minimisation form is

$$ \min_x \;\frac{1}{2}x^\top H x + c^\top x \quad \text{subject to}\quad Ax+b=0,\;\; Cx+d \le 0 $$

| Symbol | Meaning | In the portfolio |
| --- | --- | --- |
| $x$ | Decision vector, the unknowns | The weights |
| $H$ | Symmetric matrix carrying the quadratic (curvature) part | Covariances |
| $c$ | Vector carrying the linear part | Expected returns, costs |
| $A, b$ | Equality constraints $Ax + b = 0$ | Weights sum to one |
| $C, d$ | Inequality constraints $Cx + d \le 0$ | No weight below its floor or above its cap |

The $\tfrac{1}{2}$ is a convenience: it makes the derivative come out clean (Part 2). The problem is nonlinear but highly structured, and that structure keeps it solvable.

Two questions must stay apart throughout:

- **Feasibility:** does any $x$ obey all the constraints? This is decided by the constraints alone. A point outside the feasible region is no answer, whatever its objective value.
- **Optimality:** among the feasible points, which has the lowest objective? This is decided by the objective.

A portfolio that obeys every budget and diversification rule is feasible, and so are countless others. Obeying the rules says nothing about being the best.

```mermaid
flowchart LR
  constr[Constraints] -->|define| region[Feasible region]
  obj["Objective f(x)"] -->|rank points inside| region
  region -->|lowest value| xstar["Optimum x*"]
```

Solving follows a fixed sequence: name the variables, write the objective, state the constraints, confirm at least one point satisfies all of them, then choose a method. Active-set methods work from the binding constraints; interior-point methods approach from inside the region.

That sets the frame. The next question is what the curved objective looks like, because its shape decides how much we can trust a solution.

## Part 2: The shape of a quadratic objective

For $f(x) = \tfrac{1}{2}x^\top H x + c^\top x$ with $H$ symmetric,

$$ \nabla f(x) = Hx + c, \qquad \nabla^2 f(x) = H. $$

Here $\nabla f$ is the gradient (vector of slopes) and $\nabla^2 f$ is the Hessian (matrix of curvatures). The gradient changes with $x$, but the Hessian is the constant matrix $H$. A general nonlinear function must have its curvature re-measured at every point. A quadratic does not, so its shape is fixed before any iteration runs.

**Definiteness decides the shape.**

| $H$ | Objective | Unconstrained minimum |
| --- | --- | --- |
| Positive definite, $H \succ 0$ | Strictly convex: a strict bowl | Exactly one global minimum |
| Positive semidefinite, $H \succeq 0$ | Convex, with possible flat directions | Local minima are global, but several points can tie |
| Indefinite | Up in some directions, down in others | A stationary point may be a saddle |

Definiteness gives uniqueness; semidefiniteness gives convexity without it.

**Reading $H$ entry by entry.** The diagonal entries are each variable's own curvature (in a portfolio, the asset variances). The off-diagonal entries are interactions: they create cross terms such as $x_1 x_2$ (the covariances). Two small cases:

- Two small cases:

  $$H = \begin{bmatrix}4&0\\0&2\end{bmatrix}$$

  gives $\tfrac{1}{2}x^\top Hx = 2x_1^2 + x_2^2$. No cross term, so the surface curves along each axis independently.
- And:

  $$H = \begin{bmatrix}4&2\\2&3\end{bmatrix}$$

  gives $2x_1^2 + 2x_1x_2 + 1.5x_2^2$. The cross term tilts the geometry.

$H$ itself has no fixed business meaning: it is a covariance matrix in a portfolio, an interaction or increasing-cost effect in production, and the Hessian of a loss in machine learning.

**Stationarity is only half an answer.** Setting the gradient to zero gives $Hx + c = 0$, so if $H$ is invertible the candidate is $x = -H^{-1}c$. Whether that candidate is a minimum depends on $H$: positive definite makes it the unique global minimum, semidefinite allows a minimum that may not be unique, indefinite allows a saddle. The one-variable lesson from week 4 (zero slope is not enough, read the curvature) now appears in matrix form.

**Worked example.** Take $f(x) = 2x_1^2 + x_2^2 - 4x_1 - 2x_2$. This has:

$$H = \begin{bmatrix}4&0\\0&2\end{bmatrix}, \quad c = (-4, -2).$$

1. Gradient: $Hx + c = (4x_1 - 4, 2x_2 - 2)$.
2. Set to zero: $x_1 = 1$, $x_2 = 1$, so the candidate is $(1,1)$.
3. Both diagonal entries (4 and 2) are positive, so $H \succ 0$. The point $(1,1)$ is the unique global minimum, with $f = 2 + 1 - 4 - 2 = -3$.

We reuse this function below. Next we ask when we can trust a minimum found on a constrained problem.

## Part 3: Convexity and what it does and does not promise

A function is convex if for any two points $x, y$ and any $\theta \in [0,1]$,

$$ f(\theta x + (1-\theta)y) \le \theta f(x) + (1-\theta)f(y). $$

Here $\theta$ is a weight between the two points. In words: join two points on the graph with a straight line, and the function never rises above that line. For a quadratic the test reduces to $H$: $H \succeq 0$ gives convexity, $H \succ 0$ gives strict convexity. Linear constraints separately guarantee a convex feasible region, since hyperplanes and half-spaces are convex.

A convex objective over a convex region is a single basin. No separate valley exists where a search could stop while a better point sits elsewhere, so **a local optimum is a global optimum**.

Convexity answers only one of three independent questions:

| Question | Decided by | Answer |
| --- | --- | --- |
| Is local optimal also global? | $H \succeq 0$ (convexity) | Yes if convex |
| Is the optimum unique? | Definiteness of $H$ | $H \succ 0$ gives one answer; singular $H \succeq 0$ allows flat directions |
| Does any feasible point exist? | The constraints | A convex objective cannot repair an infeasible system |

**Why the portfolio is convex without assuming anything.** A covariance matrix $\Sigma$ is positive semidefinite by construction, so the risk term $\tfrac{1}{2}x^\top \Sigma x$ is convex. The portfolio problem maximises expected return minus a risk penalty (equivalently minimises a risk-adjusted loss) with weights summing to one and non-negative, where a parameter sets how heavily risk is penalised. Linear constraints supply the convex region, so the problem is a convex QP.

```mermaid
flowchart TB
  Hsem["H positive semidefinite"] -->|implies| convex[Convex objective]
  lin[Linear constraints] -->|implies| convSet[Convex feasible set]
  convex --> QP[Convex QP]
  convSet --> QP
```

In practice, check $H$ first (convex?), then definiteness (unique?), then separately confirm the constraints admit a point. All of this is known before deriving any optimality condition.

Knowing the problem is well behaved tells us a found optimum can be trusted. It does not yet tell us how to recognise one. That is the job of the KKT conditions.

## Part 4: Recognising a constrained optimum (KKT conditions)

At a constrained optimum the objective's pull is balanced by forces from the constraints. The Karush-Kuhn-Tucker (KKT) conditions state this balance. Write the problem with decision vector $\omega$:

$$ \min_\omega \tfrac{1}{2}\omega^\top H\omega + c^\top\omega \quad \text{s.t.}\quad A\omega + b = 0,\; C\omega + d \le 0. $$

Here $\lambda$ is the vector of multipliers for the equalities and $\mu$ the vector for the inequalities; a star marks the candidate optimum.

| Condition | Statement | What it catches |
| --- | --- | --- |
| Stationarity | $H\omega^\star + c + A^\top\lambda^\star + C^\top\mu^\star = 0$ | A feasible point the objective would still prefer to leave |
| Primal feasibility | $A\omega^\star + b = 0$, $C\omega^\star + d \le 0$ | Nothing new: the constraints restated |
| Dual feasibility | $\mu^\star \ge 0$ | A price pointing the wrong way |
| Complementary slackness | $\mu_i^\star (C_i\omega^\star + d_i) = 0$ | A price on a rule that has room to spare |

Here $C_i$ and $d_i$ are the $i$-th row of $C$ and entry of $d$. For a convex QP, satisfying all four is sufficient for global optimality under the usual regularity conditions, so a judgement becomes a set of checks.

**Complementary slackness as a business statement.** If an inequality is inactive ($C_i\omega^\star + d_i < 0$), slack remains and its multiplier is forced to zero: the rule is not shaping the answer. If it is active ($=0$), the multiplier may be positive, and it measures what relaxing the rule would be worth. A cap on one asset weight has $\mu = 0$ below the cap and may have $\mu > 0$ exactly on it. The same reading covers turnover limits and every other inequality.

**Dual feasibility is more than a sign rule.** Each multiplier is the marginal effect of relaxing its restriction, a shadow value. Requiring $\mu \ge 0$ checks that this value points the right way for an inequality written "at most zero". So the conditions do two jobs: they test optimality, and they show which restrictions drive the decision and what each is worth.

**Worked example.** Reuse $f(x) = 2x_1^2 + x_2^2 - 4x_1 - 2x_2$ and add a budget cap $x_1 + x_2 \le 1$, written $x_1 + x_2 - 1 \le 0$ (so $C = [1 1]$, $d = -1$, no equalities).

1. The unconstrained minimum $(1,1)$ has $x_1 + x_2 = 2 > 1$. It is infeasible, so the cap must bind. Guess it is active: $x_1 + x_2 = 1$.
2. Stationarity: $4x_1 - 4 + \mu = 0$ and $2x_2 - 2 + \mu = 0$. So $x_1 = 1 - \mu/4$, $x_2 = 1 - \mu/2$.
3. Impose the active cap: $(1 - \mu/4) + (1 - \mu/2) = 1$, so $2 - \tfrac{3}{4}\mu = 1$ and $\mu = \tfrac{4}{3}$.
4. Then $x_1 = 1 - \tfrac13 = \tfrac23$ and $x_2 = 1 - \tfrac23 = \tfrac13$.
5. Check: primal feasible ($\tfrac23 + \tfrac13 = 1$), dual feasible ($\mu = \tfrac43 \ge 0$), slackness holds (the constraint is active). $H \succ 0$, so this is the global optimum, with $f = \tfrac89 + \tfrac19 - \tfrac83 - \tfrac23 = -\tfrac73$.

The multiplier $\tfrac43$ says that raising the cap slightly lowers the minimum at about that rate per unit. If instead the cap were $x_1 + x_2 \le 3$, the point $(1,1)$ would satisfy it with slack, and slackness would force $\mu = 0$.

So far the decision variables were weights. The next part shows the same machinery applies to something that looks unrelated: fitting a regression.

## Part 5: Least squares is a QP

In the Markowitz portfolio model the unknowns are weights $\omega$ and $H$ is a covariance matrix. In regression the unknowns are the coefficients $\beta$ (intercept included), and the aim is predictions as close as possible to the observed outcomes. The data $y$ and $X$ are fixed inputs, parameters rather than choices, just as the covariance matrix was. Instead of minimising portfolio risk, least squares minimises squared prediction error.

Model $y_i \approx x_i^\top\beta$, where $y_i$ is the $i$-th outcome, $x_i$ the vector of explanatory variables for that observation and $X$ the matrix stacking the $x_i^\top$ as rows (the design matrix). The five steps:

| Step | What happens |
| --- | --- |
| 1. Variables | The coefficients $\beta$ are the unknowns |
| 2. Objective | $\tfrac12\sum_i (y_i - x_i^\top\beta)^2$; each residual is linear in $\beta$, so its square is quadratic |
| 3. Matrix form | $\tfrac12\|y - X\beta\|^2$; expanding gives a quadratic term, a linear term and a term in $y$ alone |
| 4. Read off | The $y$-only term is constant in $\beta$ and cannot move the minimiser. $H = X^\top X$ and $c = -X^\top y$ |
| 5. Solve | $\nabla f = 0$ gives the normal equations |

$X^\top X$ is always positive semidefinite, so the objective is convex. The gradient and the result are

$$ \nabla_\beta\!\left(\tfrac12\beta^\top X^\top X\beta - y^\top X\beta\right) = X^\top X\beta - X^\top y = 0 \;\Rightarrow\; X^\top X\beta = X^\top y, $$

$$ \beta^\star = (X^\top X)^{-1}X^\top y \quad \text{if } X^\top X \text{ is invertible.} $$

The conceptual gain: the coefficients are the optimal solution of a convex QP, and the normal equations are its stationarity condition. Because the problem is convex, a stationary point is automatically a global minimum.

| | Portfolio | Regression |
| --- | --- | --- |
| Decision | Weights $\omega$ | Coefficients $\beta$ |
| $H$ | Covariance matrix | $X^\top X$ |
| Constraints | Budget, bounds | None (ordinary least squares) |

```mermaid
flowchart LR
  data["X and y fixed"] -->|define| loss["SSE, quadratic in beta"]
  loss -->|gradient = 0| normal[Normal equations]
  normal -->|solve| betastar["beta*"]
```

**Worked example (illustrative data).** Three observations with an intercept: $(x,y) = (1,1), (2,2), (3,2)$. Then:

$$X = \begin{bmatrix}1&1\\1&2\\1&3\end{bmatrix}, \quad y = (1,2,2)^\top.$$

1. Normal matrix and right-hand side:

   $$X^\top X = \begin{bmatrix}3&6\\6&14\end{bmatrix}, \quad X^\top y = (5, 11)^\top.$$

2. Determinant: $3 \cdot 14 - 6 \cdot 6 = 6$, so:

   $$(X^\top X)^{-1} = \tfrac16\begin{bmatrix}14&-6\\-6&3\end{bmatrix}.$$

3. $\beta^\star = \tfrac16(14\cdot5 - 6\cdot11, -6\cdot5 + 3\cdot11) = \tfrac16(4, 3) = (\tfrac23, \tfrac12)$.
4. Predictions: $\tfrac76, \tfrac53, \tfrac{13}{6}$. Residuals: $-\tfrac16, \tfrac13, -\tfrac16$. They sum to zero, as the normal equations require when an intercept is present.
5. $\mathrm{SSE} = \tfrac1{36} + \tfrac4{36} + \tfrac1{36} = \tfrac16$.

The solution is exact, but is it the right thing to have minimised? That is the last question.

## Part 6: The objective is a choice

Minimising SSE,

$$ \mathrm{SSE}(\beta) = \sum_i (y_i - x_i^\top\beta)^2, \qquad \beta^\star = \arg\min_\beta \mathrm{SSE}(\beta), $$

is a modelling decision, not a law. Squaring makes a large miss cost disproportionately more than a small one, because the penalty curve steepens as the error grows. That suits cases such as demand forecasts that drive inventory and production commitments, where one large error is expensive. It suits less well when several small misses matter more than one large one, or when under-forecasting and over-forecasting carry different consequences.

| A lower SSE tells you | A lower SSE does not tell you |
| --- | --- |
| The fit to this data is better | It will predict better on unseen data |
| That holds under this penalty on error | Squared error is the right penalty for this decision |
| You are at the minimiser of this criterion | The minimiser is the best business answer |

The coefficients $\beta^\star$ summarise how predictors are associated with the outcome within the model and support forecasting, allocation, pricing and planning. Their significance depends on whether the objective reflects the real consequences of error. Optimisation supplies a formulation of regression and a test of it: the formulation produces $\beta^\star$, and the test asks whether the minimised objective matches what the business faces.

## How the pieces connect
Part 1 fixes the problem class (curved objective, linear constraints). Part 2 shows one matrix $H$ settles the shape. Part 3 turns shape into guarantees (local is global). Part 4 gives the checks that recognise the optimum and the prices attached to constraints. Parts 5 and 6 show regression is the constraint-free special case and that its objective is a choice. Week 8 asks how to move toward a constrained optimum while staying feasible.

## Common mistakes
- Treating a feasible point as optimal. Feasibility only says the rules are met.
- Stopping at $Hx + c = 0$ without checking the definiteness of $H$; the point could be a saddle.
- Assuming convexity guarantees a unique answer or a feasible point. It guarantees neither.
- Giving a positive multiplier to an inactive constraint. Complementary slackness forces it to zero.
- Counting primal feasibility as an optimality test with new content; it only restates the constraints.
- Reading lower SSE as "better predictor" or "better decision".

## Quick recall
**Q:** QP vs LP? **A:** Both have linear constraints; LP has a linear objective, QP a quadratic one.
**Q:** Why is portfolio risk quadratic? **A:** Covariances couple assets in $x^\top\Sigma x$.
**Q:** Gradient and Hessian of $\tfrac12 x^\top Hx + c^\top x$? **A:** $\nabla f = Hx + c$, $\nabla^2 f = H$ (constant).
**Q:** What does $H \succ 0$ imply? **A:** Strict convexity and a unique unconstrained minimiser.
**Q:** Convex QP, local vs global? **A:** A local optimum is global.
**Q:** Four KKT conditions? **A:** Stationarity, primal feasibility, dual feasibility, complementary slackness.
**Q:** Multiplier of an inactive inequality? **A:** Zero.
**Q:** OLS in QP form? **A:** $H = X^\top X$, $c = -X^\top y$, no constraints.
**Q:** Normal equations? **A:** $X^\top X\beta = X^\top y$, from $\nabla f = 0$.

## One-line summary
Quadratic programming bends the objective while keeping linear feasible sets: the matrix $H$ fixes the geometry, KKT tests a constrained optimum, and ordinary least squares is the flagship unconstrained convex QP whose normal equations are its stationarity condition.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **Q-U-A-D-S** (Quadratic Programming Core)
- **Q**uadratic objective ($\frac{1}{2}x^\top H x + c^\top x$) with **L**inear constraints.
- **U**nique global minimum when $H \succ 0$ (strictly convex bowl).
- **A**ctive constraints may have $\mu_i > 0$; inactive ones have $\mu_i = 0$ (complementary slackness).
- **D**ual feasibility ($\mu \ge 0$) and stationarity ($H\omega + c + A^\top\lambda + C^\top\mu = 0$) are the KKT core.
- **S**quare-loss OLS is an unconstrained convex QP: $H = X^\top X$, $c = -X^\top y$, $X^\top X \beta = X^\top y$.

### Quick Memory Hooks
| Concept | Mnemonic / Visual Hook |
| :--- | :--- |
| **Hessian $H$ geometry** | **$H \succ 0$ = Happy Bowl** (unique min); **$H \succeq 0$ = Flat Valley** (convex, non-unique); **Indefinite = Saddle** (non-convex). |
| **KKT 4-Pack (P-D-C-S)** | **P**rimal feasible, **D**ual feasible ($\mu \ge 0$), **C**omplementary slackness ($\mu_i(C_i\omega + d_i) = 0$), **S**tationarity. |
| **OLS to QP** | **Normal equations** = $\nabla f(\beta) = 0 \Rightarrow X^\top X\beta = X^\top y$. |
