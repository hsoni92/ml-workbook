# Week 7: Quadratic Programming and Least Squares

## What you will learn
- Standard QP form: quadratic objective, linear constraints, and feasible vs optimal questions.
- How definiteness of $H$ fixes bowl shape, convexity, and uniqueness.
- KKT conditions for constrained optima; OLS as an unconstrained convex QP.

## Fundamentals of quadratic programming
**Simple idea:** Keep linear constraints from LP, but let the objective **curve** — needed when risk, interaction, or squared error enters.

**Analogy:** Portfolio choice: expected return is linear in weights; **risk** depends on how assets move together (covariances) — inherently quadratic.

**Standard form (minimisation):**
$$ \min_x \;\frac{1}{2}x^\top H x + c^\top x \quad \text{s.t.}\quad Ax+b=0,\;\; Cx+d \le 0 $$

| Symbol | Typical meaning |
| --- | --- |
| $x$ | Decision vector (weights, production mix) |
| $H$ symmetric | Quadratic / curvature part (covariance, interaction) |
| $c$ | Linear term (expected returns, costs) |
| $A,b,C,d$ | Linear feasible region (same spirit as LP) |

Two questions stay **separate**:
- **Feasibility:** Does any $x$ obey all constraints?
- **Optimality:** Among feasible $x$, which minimises objective?

**Gotcha:** A feasible portfolio is not automatically optimal — rules satisfied $\neq$ best trade-off.

```mermaid
flowchart LR
  constr[Constraints] -->|define| region[Feasible region]
  obj[Objective f of x] -->|rank inside| region
  region -->|best point| xstar[x star]
```

## Quadratic objective properties
**Simple idea:** For $\frac{1}{2}x^\top Hx + c^\top x$, calculus is clean: $\nabla f(x) = Hx + c$, and $\nabla^2 f(x) = H$ **never changes** with $x$.

**Analogy:** The landscape is a fixed bowl (or saddle) — you learn the shape once, not at every step.

| $H$ property | Geometry | Unconstrained min |
| --- | --- | --- |
| $H \succ 0$ (positive definite) | Strict bowl | Unique global minimum |
| $H \succeq 0$ (semidefinite) | Convex, possible flat direction | Global min exists; may not be unique |
| Indefinite | Saddle / mixed directions | Stationary point may be saddle |

Unconstrained candidate from $\nabla f=0$:
$$ Hx + c = 0 \quad\Rightarrow\quad x = -H^{-1}c \quad (\text{if } H \text{ invertible}) $$

- Diagonal $H$: pure axis-aligned curvature (no $x_1 x_2$ cross term).
- Off-diagonal: coupling — portfolio covariances, joint production effects.

**Gotcha:** $Hx+c=0$ is **stationarity** only; whether it is a minimum needs definiteness of $H$.

## Convexity and solution characteristics
**Simple idea:** Convexity means "no hidden better valley elsewhere." For QP with $H \succeq 0$ and linear constraints, any **local** minimum is **global**.

**Analogy:** Single basin with no side pockets — rolling downhill cannot trap you away from the true bottom.

- Formal test (conceptual): chord between two points lies **above** the graph.
- For quadratics: convex $\Leftrightarrow$ $H \succeq 0$; strictly convex $\Leftrightarrow$ $H \succ 0$.
- Linear constraints define a convex feasible set (hyperplanes, half-spaces).

Three **independent** questions:
1. **Convex?** $\Rightarrow$ local $=$ global (shape).
2. **Unique?** $\Rightarrow$ strict definiteness vs flat directions.
3. **Exists feasible $x$?** $\Rightarrow$ constraints only — convex $f$ cannot fix empty feasible set.

Portfolio hook: covariance matrix $\Sigma$ is **positive semidefinite by construction**, so risk $\frac{1}{2}x^\top \Sigma x$ is convex before you assume anything.

```mermaid
flowchart TB
  Hsem[H semidefinite] -->|implies| convex[Convex objective]
  lin[Linear constraints] -->|implies| convSet[Convex feasible set]
  convex --> QP[Convex QP]
  convSet --> QP
```

## KKT optimality conditions
**Simple idea:** At a constrained optimum, the objective's push is balanced by constraint forces. Multipliers $\lambda,\mu$ price how tightly each rule binds.

For $\min \frac{1}{2}\omega^\top H\omega + c^\top\omega$ s.t. $A\omega+b=0$, $C\omega+d\le 0$:

1. **Stationarity:** $H\omega^\star + c + A^\top\lambda^\star + C^\top\mu^\star = 0$.
2. **Primal feasibility:** $A\omega^\star+b=0$, $C\omega^\star+d\le 0$.
3. **Dual feasibility:** $\mu^\star \ge 0$.
4. **Complementary slackness:** $\mu_i^\star(C_i\omega^\star+d_i)=0$.

| Condition | Plain reading |
| --- | --- |
| Stationarity | No improving move within feasible tangent directions |
| Primal | Constraints satisfied |
| Dual | Shadow prices have correct sign |
| Slackness | Inactive inequality $\Rightarrow$ multiplier $=0$ |

**Business read:** If an asset cap is **not** binding, $\mu=0$ — the cap is not shaping the portfolio. On the cap, $\mu>0$ is marginal value of relaxing it.

For **convex QP** (regularity), KKT $\Rightarrow$ **global** optimum.

**Gotcha:** Primal feasibility alone is just restating rules — no new optimisation content.

## Least squares as a QP
**Simple idea:** Regression chooses $\beta$ to minimise squared prediction error — a quadratic in $\beta$ with no constraints.

Model $y_i \approx x_i^\top \beta$. Objective:
$$ \min_\beta \;\frac{1}{2}\|y - X\beta\|^2 $$

Expand to standard form:
- $H = X^\top X$ (always $H \succeq 0$),
- $c = -X^\top y$,
- constant terms in $y$ do not move the minimiser.

Stationarity:
$$ \nabla_\beta \left(\frac{1}{2}\beta^\top X^\top X\beta - y^\top X\beta\right) = X^\top X\beta - X^\top y = 0 $$
$$ \Rightarrow \quad X^\top X\beta = X^\top y \quad \text{(normal equations)} $$

If $X^\top X$ invertible:
$$ \beta^\star = (X^\top X)^{-1}X^\top y $$

| Problem | Decision | $H$ | Constraints |
| --- | --- | --- | --- |
| Markowitz | weights $\omega$ | covariance | budget, bounds |
| OLS | coefficients $\beta$ | $X^\top X$ | none |

```mermaid
flowchart LR
  data[X and y fixed] -->|define| loss[SSE quadratic]
  loss -->|grad zero| normal[Normal equations]
  normal -->|solve| betastar[beta star]
```

## Regression objectives as modelling choices
**Simple idea:** Minimising SSE is a **design decision**, not a law of nature — it penalises large errors heavily because squaring grows fast.

**Analogy:** Inventory from demand forecasts: one huge miss may cost more than many small misses — squaring encodes that asymmetry of pain (when appropriate).

What lower SSE **does** say:
- Best fit **to this sample** under **squared** penalty.

What it **does not** say:
- Will generalise on unseen data (overfitting / distribution shift).
- Squared loss matches real asymmetric costs (under- vs over-forecast).
- Coefficients are the best **business** decision — only best for the stated maths.

Squared residuals:
$$ \mathrm{SSE}(\beta) = \sum_i (y_i - x_i^\top\beta)^2 $$

Optimisation delivers $\beta^\star$; analysts must ask whether that objective mirrors real decision consequences.

## Quick recall
**Q:** QP vs LP? **A:** Linear constraints; LP has linear objective, QP has quadratic objective.
**Q:** Why portfolio risk is quadratic? **A:** Covariances couple assets in $x^\top\Sigma x$.
**Q:** Gradient and Hessian of $\frac{1}{2}x^\top Hx+c^\top x$? **A:** $\nabla f=Hx+c$, $\nabla^2 f=H$ constant.
**Q:** $H\succ 0$ implies? **A:** Strict convexity; unique unconstrained minimiser.
**Q:** Convex QP local vs global? **A:** Local optimum is global optimum.
**Q:** Four KKT conditions? **A:** Stationarity, primal, dual, complementary slackness.
**Q:** Inactive inequality multiplier? **A:** Zero by complementary slackness.
**Q:** OLS in QP form? **A:** $H=X^\top X$, $c=-X^\top y$, unconstrained.
**Q:** Normal equations? **A:** $X^\top X\beta = X^\top y$ from $\nabla f=0$.

## One-line summary
Quadratic programming bends the objective while keeping linear feasible sets — matrix $H$ fixes geometry, KKT tests constrained optima, and OLS is the flagship unconstrained convex QP whose normal equations are stationarity.


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **Q-U-A-D-S** (Quadratic Programming Core)
- **Q**uadratic objective ($\frac{1}{2}x^\top H x + c^\top x$) + **L**inear constraints ($Ax \le b$).
- **U**nique global minimum when $H \succ 0$ (strictly convex bowl).
- **A**ctive constraints get $\lambda_i > 0$; inactive ones have $\lambda_i = 0$ (complementary slackness).
- **D**ual-feasible & stationarity: $\nabla f(x^*) + \sum \lambda_i \nabla g_i(x^*) = 0$ (KKT).
- **S**quare-loss OLS is an unconstrained convex QP: $H = X^\top X$, $c = -X^\top y$, $X^\top X \beta = X^\top y$.

### Quick Memory Hooks
| Concept | Mnemonic / Visual Hook |
| :--- | :--- |
| **Hessian $H$ Geometry** | **$H \succ 0$ = Happy Bowl** (unique min); **$H \succeq 0$ = Flat Valley** (convex, non-unique); **Indefinite = Saddle** (non-convex). |
| **KKT 4-Pack (P-D-C-S)** | **P**rimal feasible, **D**ual feasible ($\lambda \ge 0$), **C**omplementary slackness ($\lambda_i g_i = 0$), **S**tationarity ($\nabla L = 0$). |
| **OLS $\to$ QP** | **Normal Equations** = $\nabla f(\beta) = 0 \implies X^\top X\beta = X^\top y$. |
