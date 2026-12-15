# Sample Question Paper 03

## BITS Digital Comprehensive Examination — Model Question Paper (Weeks 9-12 focus)

| Field | Value |
|-------|-------|
| Course Title | Optimization Methods for Analytics |
| Nature of Exam | Closed Book (No Internet) |
| Coverage | Weeks 9-12 (Reduced Gradient / GRG, Primal-Dual Optimisation, LASSO and Regularisation, Nonlinear and Convex Optimisation) plus two short mixed questions on KKT and LP duality (Weeks 3, 8-12) |
| Total Marks | 100 |
| Duration | 2.5 Hours |

**How to use this paper:** It covers Weeks 9-12 (with Weeks 3 and 8 in Q.5). Attempt it timed in 2.5 hours with the answers covered; for each question first classify the problem (convex or not, LP or NLP), then check feasibility and the constraints, then apply the method, and only then compare with the answer.

### Note to Students

1. Please follow all the Instructions to Candidates given on the cover page of the answer book.
2. Read each question carefully and write to-the-point answers.
3. All parts of a question should be answered consecutively. Each answer should start from a fresh page.
4. Assumptions made, if any, should be stated clearly at the beginning of your answer.
5. Show all the calculations/derivations in fair and box/highlight the final answer.
6. Use of a basic scientific calculator is permitted; no other aids.

### Mark distribution

| Question | Topic | Marks |
|----------|-------|-------|
| Q.1 | Reduced gradient / GRG | 18 |
| Q.2 | Primal-dual optimisation and duality | 20 |
| Q.3 | LASSO and regularisation | 20 |
| Q.4 | Nonlinear and convex optimisation | 30 |
| Q.5 | Mixed: KKT and LP duality revisited | 12 |
| | **Total** | **100** |

---

## Q.1 — Reduced Gradient Methods (Week 9)

### Q.1.1 — One Reduced-Gradient Iteration with a Basic / Nonbasic Split (12 Marks)

Consider

$\min\; f(x) = x_1^2 + 2x_2^2 + 3x_3^2 \quad \text{s.t.}\quad g(x) = x_1^2 + x_2 + x_3 - 3 = 0,\quad x_1, x_2, x_3 \ge 0.$
The current feasible point is $x^{(0)} = (1,1,1)$. Take $x_3$ as the basic variable $y$ and $(x_1, x_2)$ as the nonbasic variables.

- a. Verify that $x^{(0)}$ is feasible and compute $f(x^{(0)})$. (1)
- b. Compute the basis matrix $B$, the matrix $N$, the sensitivity $\mathrm{d}y/\mathrm{d}x$, and the reduced gradient $\nabla F$ at $x^{(0)}$. (4)
- c. Take the steepest-descent direction in the reduced space, $d = -\nabla F$. Write $x(\alpha) = x^{(0)} + \alpha d$ on the nonbasic variables, re-solve the constraint for the basic variable, and find the largest step $\alpha_{\max}$ that keeps $x_3 \ge 0$. (3)
- d. Use the step $\alpha = 0.03$. Report the new point, confirm feasibility, compute $f$, and compute the new reduced gradient and its norm. (3)
- e. State what the algorithm must do if the step reaches $\alpha_{\max}$. (1)

#### Answer

**Assumption:** $B = \partial g / \partial y$ is evaluated at the current point; the basic variable can be solved from $g = 0$ explicitly because $g$ is linear in $x_3$.

**(a)** $g(1,1,1) = 1 + 1 + 1 - 3 = 0$ and all components are $\ge 0$, so the point is feasible.

$f(x^{(0)}) = 1 + 2 + 3 = 6.$
**(b)** Full gradient: $\nabla f = (2x_1,\, 4x_2,\, 6x_3) = (2, 4, 6)$ at $x^{(0)}$. Split into $\nabla_x f = (2,4)$ and $\nabla_y f = 6$.

Constraint derivatives:

$B = \frac{\partial g}{\partial x_3} = 1, \qquad N = \left[\frac{\partial g}{\partial x_1},\ \frac{\partial g}{\partial x_2}\right] = [2x_1,\ 1] = [2,\ 1].$
$B = 1$ is nonsingular, so $y$ is locally a function of $x$.

Sensitivity of the basic variable:

$\frac{\mathrm{d}y}{\mathrm{d}x} = -B^{-1}N = [-2,\ -1].$
Reduced gradient:

$\nabla F = \nabla_x f - N^{\mathsf T}(B^{-1})^{\mathsf T}\nabla_y f = \begin{pmatrix}2\\4\end{pmatrix} - \begin{pmatrix}2\\1\end{pmatrix}(6) = \begin{pmatrix}-10\\-2\end{pmatrix}.$
Note that $\nabla_x f = (2,4)$ would have pointed in a very different direction: the indirect effect through $x_3$ dominates.

**(c)** Direction: $d = -\nabla F = (10, 2)$. Trial points:

$x_1(\alpha) = 1 + 10\alpha,\qquad x_2(\alpha) = 1 + 2\alpha,\qquad x_3(\alpha) = 3 - (1+10\alpha)^2 - (1 + 2\alpha) = 1 - 22\alpha - 100\alpha^2.$
Setting $x_3(\alpha) = 0$ (the step stops where the basic variable hits its bound): $100\alpha^2 + 22\alpha - 1 = 0$, so

$\alpha_{\max} = \frac{-22 + \sqrt{22^2 + 400}}{200} = \frac{-11 + \sqrt{221}}{100} \approx 0.0387.$
Larger steps make $x_3 < 0$, so the trial point would be infeasible. (For example $\alpha = 0.05$ gives $x_3 = -0.35$.) The nonbasic variables stay positive for every $\alpha > 0$, so $x_3$ is the blocking bound.

**(d)** With $\alpha = 0.03$ (inside $[0, \alpha_{\max}]$, so $x_3$ stays positive), we re-solve $x_3$ from the constraint:

$x_1 = 1.3,\quad x_2 = 1.06,\quad x_3 = 3 - 1.69 - 1.06 = 0.25.$
Feasibility: $g = 1.69 + 1.06 + 0.25 - 3 = 0$ and all components positive.

$f = 1.3^2 + 2(1.06)^2 + 3(0.25)^2 = 1.69 + 2.2472 + 0.1875 = 4.1247 < 6.$
New gradient: $\nabla f = (2.6,\ 4.24,\ 1.5)$; $N = [2.6,\ 1]$, $B = 1$.

$\nabla F = \begin{pmatrix}2.6\\4.24\end{pmatrix} - \begin{pmatrix}2.6\\1\end{pmatrix}(1.5) = \begin{pmatrix}-1.30\\ 2.74\end{pmatrix},\qquad \|\nabla F\| \approx 3.03.$
The norm fell from $10.20$ to $3.03$, so progress was made. The second component is now positive, which shows the line has passed the point where moving $x_2$ further helps.

**(e)** At $\alpha_{\max}$ the basic variable $x_3$ reaches its lower bound $0$. The algorithm must **change the basis**: make $x_3$ nonbasic (fixed at its bound) and bring an admissible nonbasic variable that is not at a bound ($x_1$ or $x_2$) into the basis, provided the new $B$ is nonsingular. It then builds a new reduced objective and reduced gradient.

**Pro tip:** The exam recipe is fixed: (1) check feasibility, (2) write $B$ and $N$ as partial derivatives of the constraint with respect to basic and nonbasic variables, (3) $\nabla F = \nabla_x f - N^{\mathsf T}B^{-\mathsf T}\nabla_y f$, (4) move on $x$ only and **re-solve for $y$ at every trial**, (5) cap $\alpha$ by the first variable to hit a bound, (6) basis change if that variable is basic. Write the term $-N^{\mathsf T}B^{-\mathsf T}\nabla_y f$ explicitly; graders look for the indirect effect.

---

### Q.1.2 — Reduced Space for Forecast Weights (6 Marks)

Two forecasts are combined with weights $w_1 + w_2 = 1$, $w_i \ge 0$. A simplified smooth error objective is $f(w_1, w_2) = 3w_1^2 + w_2^2$.

- a. Treat $w_1$ as nonbasic and $w_2$ as basic. Write the reduced objective $F(w_1)$ and find the optimal weights and optimal value. (3)
- b. At $w_1 = 0.5$, compute the reduced gradient using $\nabla F = \nabla_x f - N^{\mathsf T}B^{-\mathsf T}\nabla_y f$ and confirm it equals $\mathrm{d}F/\mathrm{d}w_1$. (2)
- c. In the steel-price case study, constrained GRG had the lowest MAPE but not the lowest RMSE. State one reason not to declare GRG the best method. (1)

#### Answer

**(a)** The constraint gives $w_2 = 1 - w_1$ (so $B = \partial g / \partial w_2 = 1$, $N = \partial g / \partial w_1 = 1$, $\mathrm{d}w_2/\mathrm{d}w_1 = -1$). The feasible set is the segment from $(1,0)$ to $(0,1)$: two variables, one degree of freedom.

$F(w_1) = 3w_1^2 + (1-w_1)^2, \qquad F'(w_1) = 6w_1 - 2(1-w_1) = 8w_1 - 2.$
Setting $F' = 0$: $w_1^* = 0.25$, $w_2^* = 0.75$, both inside $[0,1]$, so the bounds are inactive.

$F^* = 3(0.0625) + 0.5625 = 0.75.$
$F'' = 8 > 0$, so this is the minimum.

**(b)** At $w_1 = 0.5$, $w_2 = 0.5$: $\nabla_x f = 6w_1 = 3$, $\nabla_y f = 2w_2 = 1$, $N = B = 1$.

$\nabla F = 3 - (1)(1)^{-1}(1) = 2.$
Direct check: $F'(0.5) = 8(0.5) - 2 = 2$. They agree. Positive gradient means decrease $w_1$.

**(c)** MAPE and RMSE penalise errors differently (percentage vs squared scale); ARIMA-TF alone had RMSE $42.68$ against $43.66$ for constrained GRG, and GRG vs WLS differences were typically not statistically significant. Lowest value on one metric is not dominance; validate with more than one measure and a significance test.

**Pro tip:** For a single equality $w_1 + w_2 = 1$ the reduced gradient is simply $\partial f/\partial w_1 - \partial f/\partial w_2$. At the optimum the two partials are equal ($1.5 = 1.5$ here). Case-study questions reward the phrase "applicable, not universally dominant".

---

## Q.2 — Primal-Dual Optimisation and Duality (Week 10)

### Q.2.1 — Lagrangian Dual Function and Duality Gap (12 Marks)

Consider the primal problem

$\min\; f(x) = x_1^2 + x_2^2 \quad \text{s.t.}\quad x_1 + 2x_2 \ge 4.$
- a. Write the constraint as $h(x) \le 0$, form the Lagrangian with multiplier $\mu \ge 0$, and derive the dual function $q(\mu) = \min_x \mathcal{L}(x,\mu)$. (3)
- b. Solve the dual problem $\max_{\mu \ge 0} q(\mu)$. (2)
- c. Solve the primal problem, and state the duality gap. Why does strong duality hold? (3)
- d. Verify weak duality using $\mu = 1$ and the feasible point $x = (2,1)$. (2)
- e. Interpret the optimal multiplier as a shadow price. (2)

#### Answer

**(a)** Constraint: $h(x) = 4 - x_1 - 2x_2 \le 0$. Lagrangian:

$\mathcal{L}(x,\mu) = x_1^2 + x_2^2 + \mu(4 - x_1 - 2x_2).$
For fixed $\mu$, $\mathcal{L}$ is a convex quadratic in $x$. Setting the gradient to zero: $2x_1 - \mu = 0$ and $2x_2 - 2\mu = 0$, so $x_1 = \mu/2$, $x_2 = \mu$. Substituting:

$q(\mu) = \frac{\mu^2}{4} + \mu^2 + 4\mu - \frac{\mu^2}{2} - 2\mu^2 = 4\mu - \frac{5}{4}\mu^2.$
**(b)** We use the Lagrangian dual to get a lower bound, and the maximum of $q$ is the best such bound. $q'(\mu) = 4 - \tfrac{5}{2}\mu = 0$ gives $\mu^* = 8/5 = 1.6 \ge 0$, and $q'' = -5/2 < 0$ so it is a maximum.

$q(\mu^*) = 4(1.6) - 1.25(2.56) = 6.4 - 3.2 = 3.2.$
**(c)** Primal minimiser from the Lagrangian at $\mu^*$: $x^* = (\mu^*/2, \mu^*) = (0.8, 1.6)$. Check feasibility: $0.8 + 3.2 = 4$, so the constraint is binding.

$f(x^*) = 0.64 + 2.56 = 3.2.$
Duality gap $= f(x^*) - q(\mu^*) = 3.2 - 3.2 = 0$.

Strong duality holds because the problem is convex (convex objective, affine constraint) and it has a strictly feasible point (Slater's condition, e.g. $(3,3)$). Complementary slackness also holds: $\mu^* \cdot h(x^*) = 1.6 \times 0 = 0$.

**(d)** For $\mu = 1$: $q(1) = 4 - 1.25 = 2.75$. For the feasible point $(2,1)$: $2 + 2 = 4 \ge 4$, and $f = 5$.

$q(1) = 2.75 \le 3.2 = f^* \le 5 = f(2,1).$
Weak duality holds: any dual value is a lower bound and any feasible primal value is an upper bound. The gap between these two particular bounds is $5 - 2.75 = 2.25$, which brackets $f^*$.

**(e)** If the right-hand side $b = 4$ is changed to $b$, the optimum is $f^*(b) = b^2/5$, so

$\frac{\mathrm{d}f^*}{\mathrm{d}b} = \frac{2b}{5} = 1.6 = \mu^* \text{ at } b = 4.$
Raising the requirement by one unit increases the optimal cost by about $1.6$. The multiplier is the marginal cost of tightening the constraint.

**Pro tip:** Sequence for dual-function questions: Lagrangian, minimise over $x$ (set gradient to zero), substitute to get $q(\mu)$, maximise over $\mu \ge 0$, recover $x^*$, then **compare values**. Always state the three verification facts: dual value $\le$ primal value (weak), equality here (strong, because convex plus Slater), and $\mu^*h(x^*) = 0$. Remember $\mu \ge 0$ for a $\le 0$ constraint written in minimisation form.

---

### Q.2.2 — Complementary Slackness in an LP (8 Marks)

Primal: $\min\; 2x_1 + 3x_2$ s.t. $x_1 + x_2 \ge 4$, $x_1 + 3x_2 \ge 6$, $x_1, x_2 \ge 0$.

- a. Write the dual. (2)
- b. A planner claims $x = (3,1)$ is optimal. Use complementary slackness to find the dual solution and confirm optimality. (3)
- c. Another planner proposes $x = (6,0)$ (cost $12$). Use complementary slackness to show it is not optimal. (3)

#### Answer

**(a)** One dual variable per primal constraint:

$\max\; 4y_1 + 6y_2 \quad \text{s.t.}\quad y_1 + y_2 \le 2,\quad y_1 + 3y_2 \le 3,\quad y_1, y_2 \ge 0.$
**(b)** At $x = (3,1)$: constraint 1 is $3 + 1 = 4$ (tight) and constraint 2 is $3 + 3 = 6$ (tight); both are primal feasible and the cost is $2(3) + 3(1) = 9$.

Both $x_1 > 0$ and $x_2 > 0$, so by complementary slackness both dual constraints must be tight:

$y_1 + y_2 = 2,\qquad y_1 + 3y_2 = 3 \;\Rightarrow\; y_2 = 0.5,\; y_1 = 1.5.$
Dual feasible ($y \ge 0$, both constraints hold with equality). Dual objective: $4(1.5) + 6(0.5) = 6 + 3 = 9$.

Primal feasible, dual feasible, complementary slackness, and equal objectives ($9 = 9$), so $x = (3,1)$ is optimal with shadow prices $y = (1.5, 0.5)$.

**(c)** At $(6,0)$: constraint 1 is $6 > 4$ (slack $2$), constraint 2 is $6 = 6$ (tight). Primal feasible, cost $12$.

- Slack in constraint 1 forces $y_1 = 0$.
- $x_1 = 6 > 0$ forces dual constraint 1 tight: $y_1 + y_2 = 2$, so $y_2 = 2$.
- Dual constraint 2 then reads $0 + 3(2) = 6 \le 3$, which is **false**.

No dual-feasible vector satisfies complementary slackness with $(6,0)$, so it is not optimal. Indeed its cost $12 > 9$.

**Pro tip:** CS questions are solved by a decision list: positive primal variable gives a tight dual constraint; slack primal constraint gives zero dual variable. Solve the resulting equalities, then check **dual feasibility**: a failed check disproves optimality. Equal objectives confirm it. The LP optimality triad is primal feasibility, dual feasibility, complementary slackness.

---

## Q.3 — LASSO and Regularisation (Week 11)

### Q.3.1 — Soft-Thresholding and Coordinate Descent (12 Marks)

For standardised, centred data, the LASSO objective is

$\min_\beta\; \frac{1}{2n}\|y - X\beta\|_2^2 + \lambda\|\beta\|_1 \;\;\equiv\;\; \min_\beta\; \tfrac12\beta^{\mathsf T}G\beta - c^{\mathsf T}\beta + \lambda\|\beta\|_1 + \text{const},$
with $G = \tfrac1n X^{\mathsf T}X$, $c = \tfrac1n X^{\mathsf T}y$. The coordinate update is $\beta_j \leftarrow S\!\left(c_j - \sum_{k \ne j}G_{jk}\beta_k,\ \lambda\right)$ because $G_{jj} = 1$, where $S(z,\lambda) = \mathrm{sign}(z)\max(\lvert z\rvert - \lambda, 0)$.

Given $G = \begin{pmatrix}1 & 0.5\\ 0.5 & 1\end{pmatrix}$ and $c = (1.6,\ 0.9)^{\mathsf T}$:

- a. Evaluate $S(2.4, 0.5)$, $S(-0.3, 0.5)$, $S(-1.2, 0.5)$ and $S(0.5, 0.5)$. (2)
- b. With $\lambda = 0.5$, start at $\beta = (0,0)$ and perform two full coordinate-descent sweeps. Then verify the optimality (subgradient) condition at the result. (5)
- c. Find the smallest $\lambda$ for which $\hat\beta = 0$. (2)
- d. With $\lambda = 0.1$, perform two sweeps from $(0,0)$ and then find the exact solution assuming both coefficients are positive. (3)

#### Answer

**(a)**

| $z$ | $S(z, 0.5)$ | Reason |
|-----|-------------|--------|
| $2.4$ | $1.9$ | $z > \lambda$, shrink by $0.5$ |
| $-0.3$ | $0$ | magnitude below $\lambda$ |
| $-1.2$ | $-0.7$ | shrink magnitude by $0.5$, keep sign |
| $0.5$ | $0$ | magnitude equal to $\lambda$ gives exactly zero |

**(b)** Sweep 1 (each update uses the latest value of the other coefficient):

- $\beta_1 = S(c_1 - 0.5\beta_2, 0.5) = S(1.6, 0.5) = 1.1$.
- $\beta_2 = S(c_2 - 0.5\beta_1, 0.5) = S(0.9 - 0.55, 0.5) = S(0.35, 0.5) = 0$.

Sweep 2:

- $\beta_1 = S(1.6 - 0, 0.5) = 1.1$ (unchanged).
- $\beta_2 = S(0.35, 0.5) = 0$ (unchanged).

Converged: $\hat\beta = (1.1,\ 0)$.

Optimality (subgradient) conditions at $\hat\beta$, with $r_j = c_j - \sum_k G_{jk}\hat\beta_k$:

- $j = 1$ (nonzero): $r_1 = 1.6 - 1.1 = 0.5 = \lambda\,\mathrm{sign}(\hat\beta_1)$. (holds with equality).
- $j = 2$ (zero): $r_2 = 0.9 - 0.5(1.1) = 0.35$, and $\lvert r_2\rvert = 0.35 \le \lambda = 0.5$. (holds)

So $\hat\beta = (1.1, 0)$ is the global minimiser (the problem is convex). Feature 2 is dropped even though $c_2 = 0.9 > \lambda$, because it is largely explained by feature 1 through the correlation $0.5$.

**(c)** At $\beta = 0$ the condition is $\lvert c_j\rvert \le \lambda$ for all $j$, so

$\lambda_{\max} = \max_j\lvert c_j\rvert = 1.6.$
For $\lambda \ge 1.6$ all coefficients are exactly zero.

**(d)** $\lambda = 0.1$:

- Sweep 1: $\beta_1 = S(1.6, 0.1) = 1.5$; $\beta_2 = S(0.9 - 0.75, 0.1) = S(0.15, 0.1) = 0.05$.
- Sweep 2: $\beta_1 = S(1.6 - 0.025, 0.1) = 1.475$; $\beta_2 = S(0.9 - 0.7375, 0.1) = S(0.1625, 0.1) = 0.0625$.

Exact solution with both coefficients positive: $G\beta = c - \lambda\mathbf{1} = (1.5,\ 0.8)$:

$\beta_1 + 0.5\beta_2 = 1.5,\quad 0.5\beta_1 + \beta_2 = 0.8 \;\Rightarrow\; \hat\beta = (1.4667,\ 0.0667) = \left(\tfrac{22}{15},\ \tfrac{1}{15}\right).$
Both are positive, so the assumption is consistent; the sweeps (1.475, 0.0625) are approaching this limit.

**Pro tip:** Soft-thresholding is the single most examinable LASSO formula. Memorise: magnitude below $\lambda$ gives exactly 0; otherwise shrink the magnitude by $\lambda$ and keep the sign. In coordinate descent always use the **partial residual** correlation $c_j - \sum_{k\ne j}G_{jk}\beta_k$ (not $c_j$ alone) and the **latest** value of the other coefficients. Verify with: nonzero coordinates have residual correlation $= \pm\lambda$; zero coordinates have magnitude $\le \lambda$. The 'smallest $\lambda$ giving all zeros' is $\max_j\lvert c_j\rvert$.

---

### Q.3.2 — Ridge versus LASSO (8 Marks)

For an orthonormal design ($G = I$) the unpenalised least-squares coefficients are $\hat\beta^{\mathrm{OLS}} = c = (2.0,\ 0.6,\ 0.2)$. Fit LASSO with penalty $\lambda\sum_j\lvert\beta_j\rvert$ and ridge with penalty $\lambda\sum_j\beta_j^2$, both with $\lambda = 0.5$ in the objective $\tfrac12\beta^{\mathsf T}\beta - c^{\mathsf T}\beta + \text{penalty}$.

- a. Compute the LASSO and ridge coefficients and tabulate them with OLS. (4)
- b. Explain, with the geometry of the constraint sets, why LASSO gives exact zeros and ridge does not. (2)
- c. State the effect of increasing $\lambda$ on bias and variance, and the role of cross-validation versus a holdout set. (2)

#### Answer

**(a)** Coordinatewise problems decouple when $G = I$:

- LASSO: $\hat\beta_j = S(c_j, \lambda)$.
- Ridge: the gradient is $\beta_j - c_j + 2\lambda\beta_j = 0$, so $\hat\beta_j = c_j/(1 + 2\lambda) = c_j/2$.

| Coefficient | OLS | LASSO ($\lambda = 0.5$) | Ridge ($\lambda = 0.5$) |
|-------------|-----|------------------------|-------------------------|
| $\beta_1$ | $2.0$ | $1.5$ | $1.0$ |
| $\beta_2$ | $0.6$ | $0.1$ | $0.3$ |
| $\beta_3$ | $0.2$ | $0$ | $0.1$ |

LASSO shrinks every coefficient by a **constant** $0.5$ and zeroes the small one; ridge shrinks by a **proportional** factor ($1/2$) and keeps all three nonzero. LASSO therefore produces a sparse model (one coefficient exactly zero, one nearly so); ridge keeps the full model.

**(b)** The L1 constraint set $\lVert\beta\rVert_1 \le t$ is a diamond with **corners on the coordinate axes**; the elliptical loss contours typically first touch the set at a corner, where some coordinates are exactly zero. The L2 set $\lVert\beta\rVert_2^2 \le t$ is a smooth circle with no corners, so the contact point generically has all coordinates nonzero. Algebraically, the L1 penalty has a kink at zero (subgradient interval $[-\lambda,\lambda]$), which absorbs small gradients; the ridge penalty has zero slope at zero, so it never holds a coefficient there.

**(c)** As $\lambda$ increases, **bias rises and variance falls**; $\lambda$ is chosen near the minimum of validation error. Cross-validation (inside the training data) tunes $\lambda$; the holdout set is used **once** to evaluate the final fixed model. Mixing the roles inflates performance.

**Pro tip:** Likely question forms are 'compute LASSO and ridge for given $c_j$ and $\lambda$' or 'why exact zeros?'. Keep the penalty convention explicit (ridge shrink factor depends on whether penalty is $\lambda\beta^2$ or $\tfrac{\lambda}{2}\beta^2$; state which you use). Mention correlated predictors: LASSO may keep one and drop the others, ridge shares the shrinkage. Do not call dropout an L2 penalty.

---

## Q.4 — Nonlinear and Convex Optimisation (Week 12)

### Q.4.1 — Convexity Checks via the Hessian (10 Marks)

Decide, with justification, whether each of the following is convex.

- a. $f_a(x,y) = 2x^2 + xy + y^2$ on $\mathbb{R}^2$. (2)
- b. $f_b(x,y) = x^2 + 4xy + y^2$ on $\mathbb{R}^2$. (2)
- c. $f_c(x,y) = e^{x} + y^4$ on $\mathbb{R}^2$. State whether it is strictly convex. (3)
- d. The set $C = \{(x,y) : x > 0,\ y > 0,\ xy \ge 1\}$. (3)

#### Answer

**(a)** Hessian:

$H_a = \begin{pmatrix}4 & 1\\ 1 & 2\end{pmatrix},\quad \det H_a = 8 - 1 = 7 > 0,\quad \mathrm{tr} = 6 > 0.$
Eigenvalues are $3 \pm \sqrt{2} > 0$ (about $4.41$ and $1.59$). $H_a$ is positive definite everywhere, so $f_a$ is **strictly convex**.

**(b)** Hessian:

$H_b = \begin{pmatrix}2 & 4\\ 4 & 2\end{pmatrix},\quad \det H_b = 4 - 16 = -12 < 0.$
Eigenvalues are $6$ and $-2$: indefinite, so $f_b$ is **not convex** (and not concave). Concretely, along the direction $(1,-1)$, $f_b(t,-t) = t^2 - 4t^2 + t^2 = -2t^2$ is concave.

**(c)** Hessian:

$H_c = \begin{pmatrix}e^{x} & 0\\ 0 & 12y^2\end{pmatrix}.$
Eigenvalues $e^x > 0$ and $12y^2 \ge 0$, so $H_c \succeq 0$ everywhere: $f_c$ is **convex**. The Hessian is not positive definite on the line $y = 0$ (second eigenvalue zero), so the Hessian test alone does not settle strict convexity. We argue directly instead: $e^x$ and $y^4$ are each strictly convex in their own variable, and a sum of functions strictly convex in separate variables is strictly convex on $\mathbb{R}^2$. So $f_c$ **is strictly convex**, even though $H_c$ is singular on $y = 0$ (strict convexity does not need a positive definite Hessian).

**(d)** The function $g(x,y) = 1 - xy$ has Hessian $\begin{pmatrix}0 & -1\\ -1 & 0\end{pmatrix}$ with eigenvalues $\pm 1$: **indefinite**, so $g$ itself is not convex and this description does not prove convexity of $C$.

But the same set can be written as $\ln x + \ln y \ge 0$, i.e. $h(x,y) = -\ln x - \ln y \le 0$ on $x, y > 0$. The Hessian of $h$ is $\mathrm{diag}(1/x^2,\ 1/y^2) \succ 0$, so $h$ is convex and $C$ is a **sublevel set of a convex function**, hence **convex**.

Conclusion: $C$ is convex even though the first algebraic description uses a non-convex function. Convexity of the set is a property of the set, and the constraint representation matters when applying convex-optimisation theory.

**Pro tip:** Hessian recipe in two lines: $2\times2$ symmetric $H$ is PSD iff $\det H \ge 0$ and $\mathrm{tr}\,H \ge 0$ (and PD iff $\det > 0$ and leading entry $> 0$). Indefinite means no convexity. Watch for 'PSD but not PD' (convex, maybe not strictly) and the **set versus function** trap: a convex set can be written with a non-convex function; rewrite with logs when you see $xy \ge k$.

---

### Q.4.2 — KKT Verification for a Convex NLP (12 Marks)

$\min\; f(x) = (x_1 - 3)^2 + (x_2 - 2)^2 \quad \text{s.t.}\quad g_1(x) = x_1^2 + x_2^2 \le 5,\quad g_2(x) = x_1 + 2x_2 \le 4.$
- a. Show the problem is convex. (2)
- b. Show that the unconstrained minimiser is infeasible and that the point on circle $g_1 = 5$ closest to it (the projection) violates $g_2$. (2)
- c. Verify that $\bar x = (2,1)$ satisfies all four KKT conditions and find the multipliers. (5)
- d. Conclude about global optimality, and give $f(\bar x)$. (1)
- e. A solver instead reports $(-0.4,\ 2.2)$, which also lies on both boundaries. Show that it is not a KKT point. (1)
- f. Estimate the change in optimal value if the right-hand side of $g_2$ rises from $4$ to $4.1$. (1)

#### Answer

**(a)** $\nabla^2 f = 2I \succ 0$, so $f$ is strictly convex. $\nabla^2 g_1 = 2I \succ 0$ so $g_1$ is convex; $g_2$ is linear. The feasible set (intersection of a disc and a half-plane) is convex. Convex objective + convex inequality constraints $\Rightarrow$ convex NLP, every local minimum is global, and KKT is sufficient.

**(b)** The unconstrained minimiser is $(3,2)$ with $g_1 = 13 > 5$: infeasible. Projecting onto the circle: $(3,2)\sqrt{5/13} \approx (1.86,\ 1.24)$ gives $g_2 = 1.86 + 2.48 = 4.34 > 4$: still infeasible. The projection onto the line $g_2 = 4$ alone is $(2.4,\ 0.8)$, which has $g_1 = 6.4 > 5$, also infeasible. Neither constraint can be active alone, so the optimum lies where both are active, i.e. on the intersection of the circle and the line.

Intersection: $x_1 = 4 - 2x_2$ into $x_1^2 + x_2^2 = 5$ gives $5x_2^2 - 16x_2 + 11 = 0$, so $x_2 = 1$ or $x_2 = 2.2$, giving the points $(2,1)$ and $(-0.4, 2.2)$.

**(c)** At $\bar x = (2,1)$:

- **Primal feasibility:** $g_1 = 4 + 1 = 5 \le 5$ (binding), $g_2 = 2 + 2 = 4 \le 4$ (binding). (holds)
- **Gradients:** $\nabla f = (2(x_1 - 3),\ 2(x_2 - 2)) = (-2,\ -2)$; $\nabla g_1 = (2x_1, 2x_2) = (4,\ 2)$; $\nabla g_2 = (1,\ 2)$.
- **Stationarity:** $\nabla f + \mu_1\nabla g_1 + \mu_2\nabla g_2 = 0$:

$-2 + 4\mu_1 + \mu_2 = 0,\qquad -2 + 2\mu_1 + 2\mu_2 = 0.$
The second gives $\mu_1 + \mu_2 = 1$; subtracting from the first ($4\mu_1 + \mu_2 = 2$) gives $3\mu_1 = 1$, so

$\mu_1 = \tfrac13,\qquad \mu_2 = \tfrac23.$
- **Dual feasibility:** $\mu_1, \mu_2 \ge 0$. (holds)
- **Complementary slackness:** $\mu_1(5 - g_1) = \tfrac13 \cdot 0 = 0$ and $\mu_2(4 - g_2) = \tfrac23 \cdot 0 = 0$. (holds)

All four KKT conditions hold.

**(d)** The problem is convex, so the KKT point is the **global minimum**:

$f(\bar x) = (2-3)^2 + (1-2)^2 = 2.$
**(e)** At $(-0.4,\ 2.2)$: $\nabla f = (-6.8,\ 0.4)$, $\nabla g_1 = (-0.8,\ 4.4)$, $\nabla g_2 = (1,\ 2)$. Stationarity requires $-6.8 - 0.8\mu_1 + \mu_2 = 0$ and $0.4 + 4.4\mu_1 + 2\mu_2 = 0$. Solving gives $\mu_1 = -7/3 < 0$ (and $\mu_2 = 74/15$). Dual feasibility fails, so it is **not** a KKT point. (It is feasible, but $f = 11.6 > 2$.)

**(f)** The multiplier on $g_2$ is the sensitivity: $\Delta f^* \approx -\mu_2\,\Delta b = -\tfrac23(0.1) \approx -0.067$, so the optimum falls from $2$ to about $1.93$. (This is a first-order estimate. Re-solving exactly with both constraints active gives $x \approx (1.9647,\ 1.0676)$ and $f^* \approx 1.941$, a drop of about $0.059$; the estimate is slightly high because $f^*$ is curved in $b$.) Likewise, relaxing $g_1$ from $5$ would lower $f^*$ at the rate $\mu_1 = 1/3$ per unit.

**Pro tip:** KKT verification is a **checklist question** with marks per condition. Always: (1) classify convexity first; (2) list gradients; (3) solve the stationarity equations for the multipliers; (4) check sign $\mu \ge 0$ for $\le$ constraints in minimisation; (5) check complementary slackness for each constraint; (6) conclude 'global' only because the problem is convex. A binding constraint can still have zero multiplier, so do not infer value from binding status. A negative multiplier at a candidate point rejects it.

---

### Q.4.3 — Conceptual: Classification and Interpretation of NLP Results (8 Marks)

State whether each statement is True or False and justify in one or two sentences. (2 marks each)

- a. A model with a linear objective and a constraint $\sum_i d_i e^{-\beta_i s_i} \le \delta$ is a linear programme.
- b. If a solver returns a point satisfying the KKT conditions for a non-convex NLP, the point is the global minimum.
- c. If a constraint is binding at the optimum, its multiplier must be strictly positive.
- d. Maximising $\mu^{\mathsf T}x$ subject to $e^{\mathsf T}x = 1$, $x^{\mathsf T}Qx \le \rho^2$, $x \ge 0$ with $Q \succeq 0$ is a convex problem.

#### Answer

**(a) False.** The exponential constraint is nonlinear, so the model is an NLP even though the objective is linear. (Because $\sum_i d_i e^{-\beta_i s_i}$ is a sum of convex functions and the constraint is a sublevel set, the feasible set is convex; it is a convex NLP.)

**(b) False.** On a non-convex problem, KKT only certifies a local (stationary) candidate; other local minima may be better. Only convexity upgrades a KKT point to a global optimum. Run multiple starts and check structure.

**(c) False.** A binding constraint may still have zero multiplier (degenerate case: it does not affect the objective at the margin). Complementary slackness requires only $\mu \cdot \text{slack} = 0$; zero slack allows any $\mu \ge 0$. Conversely, positive slack forces $\mu = 0$.

**(d) True.** Maximising a linear (hence concave) function is equivalent to minimising its negative, a linear convex function; the feasible set is the intersection of an affine set, the sublevel set $x^{\mathsf T}Qx \le \rho^2$ of a convex quadratic (since $Q \succeq 0$), and the non-negative orthant. It is a QCQP with convex structure, so a local solution is global. Note the problem is not an LP because of the quadratic risk constraint. After solving, verify budget, risk and non-negativity constraints before reporting $\mu^{\mathsf T}\bar x$.

**Pro tip:** The four traps recur every year: nonlinear constraint makes an NLP; KKT on non-convex is only local; binding does not imply positive multiplier; and for maximisation you need a concave objective over a convex set. Quote the sign convention and the word 'convex' in every justification.

---

## Q.5 — Mixed: KKT and Duality Revisited (Weeks 3, 8-12)

### Q.5.1 — LP Dual and Shadow Price (6 Marks)

A firm solves $\max\; 5x_1 + 4x_2$ s.t. $6x_1 + 4x_2 \le 24$ (resource 1), $x_1 + 2x_2 \le 6$ (resource 2), $x_1, x_2 \ge 0$. The optimal primal solution is $x^* = (3,\ 1.5)$.

- a. Write the dual and find its optimal solution using complementary slackness. (4)
- b. Interpret the dual values and predict the optimal profit if resource 1 rises from $24$ to $25$. (2)

#### Answer

**(a)** Dual: $\min\; 24y_1 + 6y_2$ s.t. $6y_1 + y_2 \ge 5$, $4y_1 + 2y_2 \ge 4$, $y_1, y_2 \ge 0$.

Primal optimum: $z^* = 5(3) + 4(1.5) = 21$. Both primal constraints are tight at $(3, 1.5)$ ($18 + 6 = 24$ and $3 + 3 = 6$), and both $x_1, x_2 > 0$ so both dual constraints must be tight:

$6y_1 + y_2 = 5,\qquad 4y_1 + 2y_2 = 4 \;\Rightarrow\; y_1 = 0.75,\; y_2 = 0.5.$
Dual objective: $24(0.75) + 6(0.5) = 18 + 3 = 21 = z^*$. Strong duality holds.

**(b)** $y_1 = 0.75$: one extra unit of resource 1 increases profit by $0.75$ (while the basis stays optimal); $y_2 = 0.5$ is the marginal value of resource 2. Predicted profit with resource 1 at $25$: $21 + 0.75 = 21.75$. (Re-solving the LP gives exactly $21.75$ at $x = (3.25,\ 1.375)$.)

**Pro tip:** This is the Week 3 bridge to Week 10: dual variables are shadow prices and complementary slackness identifies the dual solution. Say 'valid while the optimal basis does not change' whenever you extrapolate with a shadow price.

---

### Q.5.2 — KKT with an Active and an Inactive Constraint (6 Marks)

$\min\; f(x) = (x_1 - 2)^2 + (x_2 - 1)^2 \quad \text{s.t.}\quad x_1 + x_2 \le K,\quad x_1 \ge 0,\; x_2 \ge 0.$
- a. For $K = 2$, find the optimal point and the multiplier of the constraint $x_1 + x_2 \le K$ using KKT. (4)
- b. For $K = 4$, what are the optimal point and multiplier, and why? (2)

#### Answer

**(a)** The unconstrained minimiser $(2,1)$ has $x_1 + x_2 = 3 > 2$, so the constraint is active. Try $x_1 + x_2 = 2$ with $x_1, x_2 > 0$ (so the non-negativity multipliers are zero).

Stationarity: $\nabla f + \mu(1,1) = 0$ with $\nabla f = (2(x_1 - 2),\ 2(x_2 - 1))$:

$2(x_1 - 2) + \mu = 0,\qquad 2(x_2 - 1) + \mu = 0.$
Subtracting: $x_1 - 2 = x_2 - 1$, so $x_1 = x_2 + 1$. With $x_1 + x_2 = 2$: $x_2 = 0.5$, $x_1 = 1.5$. Then $\mu = -2(1.5 - 2) = 1 \ge 0$. (holds)

KKT checks: feasible ($1.5 + 0.5 = 2$, both positive), $\mu \ge 0$, complementary slackness (binding), and non-negativity multipliers are $0$ with positive variables. The problem is convex, so $x^* = (1.5,\ 0.5)$ is global with $f^* = 0.25 + 0.25 = 0.5$.

**(b)** For $K = 4$, the unconstrained minimiser $(2,1)$ has sum $3 < 4$: feasible. Hence $x^* = (2,1)$, $f^* = 0$, and the constraint has slack $1 > 0$, so complementary slackness forces $\mu = 0$.

**Pro tip:** When a question gives a parameter such as $K$, first test whether the unconstrained minimiser is already feasible; if it is, all multipliers are zero. Otherwise guess the active set, solve stationarity, and verify signs. For $K=2$ the multiplier $1$ equals $-\mathrm{d}f^*/\mathrm{d}K$, since $f^*(K) = (3-K)^2/2$ for $K \le 3$, giving slope $-1$ at $K = 2$.

---

## Likelihood map

| Topic | Question | Skill tested | Likelihood in comprehensive exam |
|-------|----------|--------------|----------------------------------|
| Reduced gradient, $B$, $N$, $\nabla F$ | Q.1.1, Q.1.2 | Compute reduced gradient, feasible step, basis change | Very high |
| Steel weights, MAPE vs RMSE | Q.1.2(c) | Interpret case-study evidence | Medium |
| Lagrangian dual function, duality gap | Q.2.1 | Derive $q(\mu)$, weak and strong duality | Very high |
| Complementary slackness (LP) | Q.2.2, Q.5.1 | CS verification, shadow prices | High |
| Soft-thresholding, coordinate descent | Q.3.1 | Compute update, subgradient check, $\lambda_{\max}$ | Very high |
| Ridge vs LASSO | Q.3.2 | Compare shrinkage, geometry, bias-variance | High |
| Hessian convexity, set vs function | Q.4.1 | PSD/PD tests, convex sets | High |
| KKT verification, convex NLP | Q.4.2, Q.5.2 | Four conditions, multipliers, global optimality | Very high |
| NLP classification, KKT pitfalls | Q.4.3 | True/false traps | High |
| Merit functions, interior-point, convergence cost | Not set as a numerical here | Short theory (Week 10 self-check items) | Medium |
| BIC / eBIC / stability selection | Not set as a numerical here | Short theory (Week 11 tuning) | Medium |
