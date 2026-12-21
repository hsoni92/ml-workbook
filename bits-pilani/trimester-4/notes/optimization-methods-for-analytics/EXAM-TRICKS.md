# Exam Tricks — Weeks 1 to 12

Quick, confusion-proof shortcuts for solving each type of problem in **Optimization Methods for Analytics (MDS DF412)**.

---

## Week 1 — Optimization Foundations

- **Always define variables with units first** (e.g., "number of scarves/day", not just "scarves").
- **Sign rule for constraints:**
  - "Available / at most / budget / capacity" $\to \le$
  - "Required / at least / demand / minimum" $\to \ge$
  - "Mix / total equals" $\to =$
- **Feasibility before optimality:** When asked to test candidate points, plug into constraints first; stop as soon as *one* constraint fails and mark infeasible.

## Week 2 — Linear Programming & Simplex

- **Corner-point shortcut (2 variables):** Intersect boundary lines pairwise, discard any point failing *even one* constraint, then evaluate $Z$ only on survivors.
- **First simplex step:**
  - *Entering variable:* Most negative coefficient in the $Z$-row (written as $Z - c^T x = 0$), i.e. largest profit coefficient in a standard max problem.
  - *Leaving variable:* Minimum positive ratio $\text{RHS} / a_{ij}$ (ignore $0$ and negative denominators).
- **Binding vs. non-binding:** Substitute the optimum into each constraint — if LHS = RHS (slack = 0), it is **binding**; otherwise non-binding.

## Week 3 — Duality & Sensitivity

- **Count check:** Primal has $m$ constraints, $n$ variables $\implies$ Dual has $m$ variables, $n$ constraints.
- **Complementary slackness shortcut:**
  - Primal variable $x_j^* > 0 \implies$ $j$-th dual constraint holds with **equality** (`=`).
  - Primal constraint has slack $s_i^* > 0$ (non-binding) $\implies$ dual variable $y_i^* = 0$.
  - This instantly turns the dual into a small system of linear equations (no simplex needed).
- **Strong duality sanity check:** $Z^* = W^*$. If they do not match, check your arithmetic.
- **Buy extra resource rule:** Buy iff **shadow price $y_i^* >$ extra unit cost**. Net gain per unit $= y_i^* - \text{cost}$.

## Week 4 — Unconstrained Optimization

- **Stationary point:** Solve $\nabla f = 0$.
- **2×2 Hessian classification in 5 seconds** (using $D = f_{xx} f_{yy} - f_{xy}^2$):
  - $D > 0$ and $f_{xx} > 0 \implies$ **local min** (global min if $f$ is convex / quadratic).
  - $D > 0$ and $f_{xx} < 0 \implies$ **local max** (global max if $f$ is concave).
  - $D < 0 \implies$ **saddle point**.
  - $D = 0 \implies$ inconclusive.
- **1D concavity shortcut:** If $f''(x) < 0$ everywhere, any stationary point is automatically the **unique global max**.

## Week 5 — Gradient Descent

- **Always compute in the exact order:** $\nabla f(x^{(k)}) \to x^{(k+1)} = x^{(k)} - \alpha \nabla f(x^{(k)}) \to f(x^{(k+1)})$.
- **Sign sanity check:** $f(x^{(k+1)})$ should be **smaller** than $f(x^{(k)})$. If it increases, check for a sign error (or $\alpha$ is too large).
- **Large $\alpha$ answer:** Overshoots the minimum, oscillates, and can diverge.

## Week 6 — Newton’s Method

- **Update rule:** $x^{(k+1)} = x^{(k)} - H^{-1}\nabla f(x^{(k)})$. For diagonal $H$, just divide each gradient entry by its diagonal entry (no matrix inversion needed).
- **Quadratic guarantee:** On any strictly convex quadratic, Newton reaches the exact minimiser in **1 step** because the 2nd-order Taylor expansion is exact.
- **Disadvantage vs. GD:** Computing/storing the $n \times n$ Hessian is $O(n^2)$ memory and solving/inverting it is $O(n^3)$ per step (vs. $O(n)$ for GD).

## Week 7 — Quadratic Programming & Least Squares

- **Least squares to QP:** For $\frac{1}{2}\|y - X\beta\|^2$, remember $H = X^T X$ and $c = -X^T y$, and the normal equations are $H\beta = -c$.
- **Definiteness check (2×2):** Check $\Delta_1 = h_{11} > 0$ and $\Delta_2 = \det(H) > 0 \implies$ positive definite $\implies$ unique global minimiser.
- **Minimum value shortcut:** At $Hx^* = -c$, skip expanding $\frac{1}{2}x^T H x + c^T x$ and compute:
  $$f(x^*) = \frac{1}{2} c^T x^*$$

## Week 8 — Gradient Projection

- **Box projection trick:** Take the unconstrained step $\tilde{x} = x^{(k)} - \alpha \nabla f(x^{(k)})$, then **clamp each coordinate** to its interval $[l_i, u_i]$ (`max(l_i, min(u_i, val))`).
- **Bound-constraint optimality check (3 cases):**
  - At lower bound ($x_i = l_i$): need $\partial f / \partial x_i \ge 0$ (gradient pushes below the wall).
  - At upper bound ($x_i = u_i$): need $\partial f / \partial x_i \le 0$ (gradient pushes past the wall).
  - Strictly inside ($l_i < x_i < u_i$): need $\partial f / \partial x_i = 0$.

## Week 9 — Reduced Gradient Methods

- **For $x_1 + x_2 = 1$** ($x_2$ basic, $x_1$ nonbasic):
  $$g_r = \frac{\partial f}{\partial x_1} - \frac{\partial f}{\partial x_2}$$
- **Direction rule (for minimisation):**
  - $g_r > 0 \implies$ **decrease** nonbasic variable $x_1$.
  - $g_r < 0 \implies$ **increase** nonbasic variable $x_1$.
  - $g_r = 0 \implies$ optimal (if bounds hold).

## Week 10 — Primal-Dual Interior-Point Methods

- **Duality gap proof (1 line):**
  $$c^T x - b^T y = c^T x - (Ax)^T y = x^T(c - A^T y) = x^T s$$
- **Three numbers in 10 seconds:**
  1. Gap $= x^T s = \sum x_i s_i$ (dot product).
  2. Average complementarity $\mu = (x^T s) / n$.
  3. Next target $= \sigma \mu$.

## Week 11 — LASSO & Regularisation

- **Single standardised feature ($z$):**
  - LASSO: $\hat\beta_L = \operatorname{sign}(z)\max(|z| - \lambda, 0)$ (exact **0** whenever $|z| \le \lambda$).
  - Ridge: $\hat\beta_R = \frac{z}{1 + \lambda}$ (never exact 0 for finite $\lambda$).
- **Exam explanation:** LASSO performs feature selection because its $L_1$ ball has corners on the axes (soft-thresholding sets small coefficients to exact 0). Ridge shrinks smoothly toward 0 without eliminating features.

## Week 12 — Convexity & Integer Programming (Branch and Bound)

- **Quick convexity checks:**
  - *Sets:* Half-spaces ($a^T x \le b$), epigraphs of convex functions ($y \ge x^2$), and **intersections** of convex sets are convex.
  - *Functions:* If $\det(H) < 0$ for a 2×2 Hessian, it is **indefinite $\implies$ not convex**.
- **Branch & Bound checklist:**
  1. Solve root LP relaxation $\to$ pick a fractional variable $x_i = v$.
  2. Branch into $x_i \le \lfloor v \rfloor$ and $x_i \ge \lceil v \rceil$.
  3. At each node: if integer, update incumbent (if better) and **prune**; if LP bound $\le$ current incumbent (for max), **prune**; if infeasible, **prune**.
