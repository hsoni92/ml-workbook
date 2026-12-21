# Official Sample Question Paper (December 2026)

## BIRLA INSTITUTE OF TECHNOLOGY & SCIENCE, PILANI — Online Programmes

### COMPREHENSIVE TRIMESTER END EXAMINATION (December 2026) — SAMPLE QUESTION PAPER

| Field | Value |
|-------|-------|
| Course | Optimization Methods for Analytics (`MDS DF412`) |
| Maximum Marks | 40 |
| Time | 2 Hours |
| Set | Sample |

### General Instructions

1. The paper contains **FOUR** questions. All questions are compulsory. Each question carries **10 marks**.
2. Marks for each sub-part are shown in brackets `[ ]`.
3. This is a **CLOSED-BOOK**, computer-based examination. Type all answers directly into the system.
4. No diagrams are required. Show all working steps clearly using typed notation.
5. Where a numerical answer is not exact, round it to **three decimal places**.

---

## Q1. Optimisation Modelling, Linear Programming and Duality `[5 + 5 = 10]`

A handloom unit weaves scarves and shawls. Each scarf earns a profit of ₹2 thousand and each shawl ₹3 thousand. A scarf needs 1 weaving hour and 1 finishing hour; a shawl needs 1 weaving hour and 3 finishing hours. Each day 6 weaving hours and 12 finishing hours are available.

### (a) `[5]`

- **(i)** Define the decision variables and write the linear programming (LP) model. Convert it to standard form using slack variables, and identify the entering and the leaving variable in the first iteration of the simplex method. `[2]`
- **(ii)** Using the corner-point method, list all the corner points of the feasible region, find the optimal production plan and the maximum profit, and state which constraints are binding. `[3]`

### (b) `[5]`

- **(i)** Write the dual of the LP in (a). State how many variables and constraints the dual has, and explain why. `[2]`
- **(ii)** Using complementary slackness and the optimal plan from (a)(ii), find the shadow prices of both constraints and verify strong duality. Should the unit (1) buy one extra weaving hour at ₹1 thousand, (2) buy one extra finishing hour at ₹0.75 thousand? Justify. `[3]`

### Answer

#### (a)(i) LP Model, Standard Form, and First Simplex Iteration `[2]`

**Decision variables:**
- $x_1$ = number of scarves produced per day
- $x_2$ = number of shawls produced per day

**LP model:**
$$\max Z = 2x_1 + 3x_2 \quad (\text{in ₹ thousand})$$
subject to:
$$\begin{aligned}
x_1 + x_2 &\le 6 && \text{(weaving hours)} \\
x_1 + 3x_2 &\le 12 && \text{(finishing hours)} \\
x_1, x_2 &\ge 0
\end{aligned}$$

**Standard form** (introducing slack variables $s_1, s_2 \ge 0$):
$$\max Z = 2x_1 + 3x_2 + 0s_1 + 0s_2$$
subject to:
$$\begin{aligned}
x_1 + x_2 + s_1 &= 6 \\
x_1 + 3x_2 + s_2 &= 12 \\
x_1, x_2, s_1, s_2 &\ge 0
\end{aligned}$$

**First simplex iteration:**
- Initial basic feasible solution (BFS): $x_1 = 0, x_2 = 0, s_1 = 6, s_2 = 12$, with $Z = 0$.
- Objective row (written as $Z - 2x_1 - 3x_2 = 0$): the most negative coefficient is $-3$ (for $x_2$).
- **Entering variable:** $x_2$ (largest per-unit profit contribution, ₹3 thousand).
- **Minimum ratio test** (using RHS divided by positive coefficient of $x_2$):
  - Weaving row: $6 / 1 = 6$
  - Finishing row: $12 / 3 = 4$ (minimum)
- **Leaving variable:** $s_2$ (the finishing-hours slack variable).

#### (a)(ii) Corner-Point Method `[3]`

Intersect the boundary lines pairwise and keep only feasible points ($x_1 + x_2 \le 6$, $x_1 + 3x_2 \le 12$, $x_1 \ge 0$, $x_2 \ge 0$):

1. $x_1 = 0$ and $x_2 = 0 \implies (0, 0)$ (feasible)
2. $x_2 = 0$ and $x_1 + x_2 = 6 \implies (6, 0)$ (check finishing: $6 + 0 = 6 \le 12$, feasible)
3. $x_1 = 0$ and $x_1 + 3x_2 = 12 \implies (0, 4)$ (check weaving: $0 + 4 = 4 \le 6$, feasible)
4. $x_1 + x_2 = 6$ and $x_1 + 3x_2 = 12$: subtracting gives $2x_2 = 6 \implies x_2 = 3$, $x_1 = 3 \implies (3, 3)$ (feasible)

| Corner point $(x_1, x_2)$ | $x_1 + x_2$ ($\le 6$) | $x_1 + 3x_2$ ($\le 12$) | Profit $Z = 2x_1 + 3x_2$ (₹ thousand) |
|---------------------------|-----------------------|-------------------------|---------------------------------------|
| $(0, 0)$ | $0$ | $0$ | $0$ |
| $(6, 0)$ | $6$ | $6$ | $12$ |
| $(3, 3)$ | $6$ | $12$ | **$15$ (maximum)** |
| $(0, 4)$ | $4$ | $12$ | $12$ |

- **Optimal production plan:** $x_1^* = 3$ scarves and $x_2^* = 3$ shawls per day.
- **Maximum profit:** $Z^* = \mathbf{₹15\text{ thousand}}$ (₹15,000).
- **Binding constraints:** Both constraints are binding at $(3, 3)$:
  - Weaving: $3 + 3 = 6$ (slack $s_1^* = 0$)
  - Finishing: $3 + 3(3) = 12$ (slack $s_2^* = 0$)

#### (b)(i) Dual LP `[2]`

Let $y_1 \ge 0$ be the dual variable (shadow price) for weaving hours and $y_2 \ge 0$ for finishing hours.

$$\min W = 6y_1 + 12y_2$$
subject to:
$$\begin{aligned}
y_1 + y_2 &\ge 2 && \text{(scarves)} \\
y_1 + 3y_2 &\ge 3 && \text{(shawls)} \\
y_1, y_2 &\ge 0
\end{aligned}$$

The dual has **2 variables** and **2 constraints** because the primal has **2 functional constraints** (one dual variable per primal constraint) and **2 decision variables** (one dual constraint per primal variable).

#### (b)(ii) Complementary Slackness, Strong Duality, and Resource Decisions `[3]`

From (a)(ii), the optimal primal solution is $x_1^* = 3 > 0$ and $x_2^* = 3 > 0$. By **complementary slackness**, since both primal variables are strictly positive, both dual constraints must hold with equality:
$$\begin{aligned}
y_1^* + y_2^* &= 2 \\
y_1^* + 3y_2^* &= 3
\end{aligned}$$

Subtracting the first equation from the second:
$$2y_2^* = 1 \implies y_2^* = 0.5$$
Substituting back:
$$y_1^* = 2 - 0.5 = 1.5$$

- **Shadow prices:**
  - Weaving hours: $y_1^* = \mathbf{₹1.5\text{ thousand}}$ per hour.
  - Finishing hours: $y_2^* = \mathbf{₹0.5\text{ thousand}}$ per hour.

- **Strong duality check:**
  $$W^* = 6(1.5) + 12(0.5) = 9 + 6 = 15 = Z^*$$
  Since $W^* = Z^* = 15$, strong duality is verified.

- **Resource decisions:**
  1. **Buy one extra weaving hour at ₹1 thousand?** **Yes.** The shadow price is ₹1.5 thousand/hour, which exceeds the cost of ₹1 thousand/hour, giving a net profit gain of $1.5 - 1 = \text{₹0.5 thousand}$ (assuming the current basis stays feasible).
  2. **Buy one extra finishing hour at ₹0.75 thousand?** **No.** The shadow price is ₹0.5 thousand/hour, which is less than the cost of ₹0.75 thousand/hour, so buying it would reduce net profit by $0.75 - 0.5 = \text{₹0.25 thousand}$.

---

## Q2. Unconstrained Optimisation, Gradient Descent and Newton’s Method `[5 + 5 = 10]`

### (a) `[5]`

- **(i)** For $f(x, y) = x^2 + 3y^2 - 6x + 12y$, find the stationary point using the first-order condition, classify it using the Hessian matrix, and find the value of $f$ there. `[3]`
- **(ii)** A start-up’s profit (in ₹ lakh) from marketing spend $m$ (in ₹ lakh) is $P(m) = 90m - 0.5m^2 - 1500$. Find the optimal marketing spend and use concavity to justify that it is the global maximum. Give the maximum profit. `[2]`

### (b) `[5]`

- **(i)** Minimise $f(x, y) = 3x^2 + y^2$ by gradient descent, starting from $x^{(0)} = (1, 2)$ with learning rate $\alpha = 0.1$. Perform two iterations, reporting the point and the value of $f$ after each one. State what can go wrong if a very large learning rate is used. `[3]`
- **(ii)** Apply one iteration of Newton’s method to the same function from $(1, 2)$. Explain why Newton’s method reaches the minimiser in a single step here, and state one disadvantage of Newton’s method compared with gradient descent for problems with many variables. `[2]`

### Answer

#### (a)(i) Stationary Point and Hessian Classification `[3]`

**First-order condition** ($\nabla f(x, y) = 0$):
$$\frac{\partial f}{\partial x} = 2x - 6 = 0 \implies x^* = 3$$
$$\frac{\partial f}{\partial y} = 6y + 12 = 0 \implies y^* = -2$$

**Stationary point:** $(x^*, y^*) = \mathbf{(3, -2)}$.

**Hessian matrix:**
$$H = \begin{bmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{bmatrix} = \begin{bmatrix} 2 & 0 \\ 0 & 6 \end{bmatrix}$$

Leading principal minors:
- $\Delta_1 = 2 > 0$
- $\Delta_2 = \det(H) = (2)(6) - 0 = 12 > 0$

(Equivalently, both eigenvalues are $\lambda_1 = 2 > 0$ and $\lambda_2 = 6 > 0$.) Therefore $H$ is **positive definite**, so $(3, -2)$ is a **strict local (and global, since $f$ is strictly convex) minimum**.

**Function value at $(3, -2)$:**
$$f(3, -2) = 3^2 + 3(-2)^2 - 6(3) + 12(-2) = 9 + 12 - 18 - 24 = \mathbf{-21}$$

#### (a)(ii) Optimal Marketing Spend `[2]`

First-order condition:
$$P'(m) = 90 - m = 0 \implies m^* = \mathbf{₹90\text{ lakh}}$$

Second derivative:
$$P''(m) = -1 < 0 \quad \text{for all } m$$

Because $P''(m) < 0$ everywhere, $P(m)$ is **strictly concave** on its entire domain, which guarantees that the stationary point $m^* = 90$ is the unique **global maximum**.

**Maximum profit:**
$$P(90) = 90(90) - 0.5(90)^2 - 1500 = 8100 - 4050 - 1500 = \mathbf{₹2550\text{ lakh}}$$

#### (b)(i) Two Iterations of Gradient Descent `[3]`

For $f(x, y) = 3x^2 + y^2$, the gradient is:
$$\nabla f(x, y) = \begin{bmatrix} 6x \\ 2y \end{bmatrix}$$

Update rule: $x^{(k+1)} = x^{(k)} - \alpha \nabla f(x^{(k)})$ with $\alpha = 0.1$ and $x^{(0)} = (1, 2)$.

- **Iteration 1:**
  $$\nabla f(x^{(0)}) = \begin{bmatrix} 6(1) \\ 2(2) \end{bmatrix} = \begin{bmatrix} 6 \\ 4 \end{bmatrix}$$
  $$x^{(1)} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} - 0.1 \begin{bmatrix} 6 \\ 4 \end{bmatrix} = \begin{bmatrix} 0.4 \\ 1.6 \end{bmatrix}$$
  $$f(x^{(1)}) = 3(0.4)^2 + (1.6)^2 = 3(0.16) + 2.56 = 0.48 + 2.56 = \mathbf{3.04}$$

- **Iteration 2:**
  $$\nabla f(x^{(1)}) = \begin{bmatrix} 6(0.4) \\ 2(1.6) \end{bmatrix} = \begin{bmatrix} 2.4 \\ 3.2 \end{bmatrix}$$
  $$x^{(2)} = \begin{bmatrix} 0.4 \\ 1.6 \end{bmatrix} - 0.1 \begin{bmatrix} 2.4 \\ 3.2 \end{bmatrix} = \begin{bmatrix} 0.16 \\ 1.28 \end{bmatrix}$$
  $$f(x^{(2)}) = 3(0.16)^2 + (1.28)^2 = 3(0.0256) + 1.6384 = 0.0768 + 1.6384 = \mathbf{1.7152} \approx \mathbf{1.715}$$

**Effect of a very large learning rate:** The iterates can **overshoot** the minimum, oscillate back and forth across the valley, and **diverge** (with $f$ increasing instead of decreasing).

#### (b)(ii) One Iteration of Newton’s Method `[2]`

Hessian matrix (constant for this quadratic):
$$H = \begin{bmatrix} 6 & 0 \\ 0 & 2 \end{bmatrix}, \qquad H^{-1} = \begin{bmatrix} 1/6 & 0 \\ 0 & 1/2 \end{bmatrix}$$

At $x^{(0)} = (1, 2)$, $\nabla f(x^{(0)}) = \begin{bmatrix} 6 \\ 4 \end{bmatrix}$. Applying Newton’s update:
$$x^{(1)} = x^{(0)} - H^{-1} \nabla f(x^{(0)}) = \begin{bmatrix} 1 \\ 2 \end{bmatrix} - \begin{bmatrix} 1/6 & 0 \\ 0 & 1/2 \end{bmatrix} \begin{bmatrix} 6 \\ 4 \end{bmatrix} = \begin{bmatrix} 1 \\ 2 \end{bmatrix} - \begin{bmatrix} 1 \\ 2 \end{bmatrix} = \mathbf{\begin{bmatrix} 0 \\ 0 \end{bmatrix}}$$

With $f(0, 0) = 0$, the global minimiser is reached in one step.

- **Why one step suffices:** Newton’s method replaces $f$ with its second-order Taylor approximation. Since $f(x, y) = 3x^2 + y^2$ is already a strictly convex quadratic, the second-order Taylor approximation is **exact**, so minimising it gives the exact minimiser immediately.
- **Disadvantage with many variables:** For $n$ variables, Newton’s method requires computing and storing the $n \times n$ Hessian matrix ($O(n^2)$ memory) and solving a linear system / inverting it ($O(n^3)$ time per iteration), which is far more expensive than gradient descent’s $O(n)$ cost per iteration.

---

## Q3. Quadratic Programming, Gradient Projection and Reduced Gradient Methods `[5 + 5 = 10]`

### (a) `[5]`

- **(i)** An analyst fits the model $y = \beta_0 + \beta_1 x$ to the data points $(0, 1)$, $(1, 3)$ and $(2, 4)$ by least squares. Write the least-squares objective as a quadratic programme $\frac{1}{2}\beta^T H \beta + c^T \beta + \text{constant}$ by identifying $H = X^T X$ and $c = -X^T y$, and then solve the normal equations for $\beta_0$ and $\beta_1$. `[3]`
- **(ii)** For the quadratic programme: minimise $f(x) = \frac{1}{2}x^T H x + c^T x$ with $H = \begin{bmatrix} 4 & 1 \\ 1 & 2 \end{bmatrix}$ and $c = \begin{bmatrix} -6 \\ -5 \end{bmatrix}$, determine the definiteness of $H$, state what it implies about the minimiser, and find the minimiser and the minimum value. `[2]`

### (b) `[5]`

- **(i)** Minimise $f(x_1, x_2) = \frac{1}{2}\big((x_1 - 4)^2 + (x_2 + 2)^2\big)$ subject to $0 \le x_1 \le 3$, $0 \le x_2 \le 3$. Starting from $x^{(0)} = (1, 1)$ with step size $\alpha = 1$, perform one iteration of the gradient projection method, and show that the new point satisfies the optimality conditions for bound constraints. `[2]`
- **(ii)** Two demand forecasts are combined with weights $w_1, w_2 \ge 0$ and $w_1 + w_2 = 1$. The error variance of the combined forecast is $V(w_1, w_2) = 3w_1^2 + w_2^2$. Taking $w_2$ as the basic variable and $w_1$ as the nonbasic variable, derive the reduced gradient, evaluate it at $w_1 = w_2 = 0.5$ and state in which direction $w_1$ should move. Hence find the optimal weights and the minimum variance. `[3]`

### Answer

#### (a)(i) Least Squares as a Quadratic Programme `[3]`

Design matrix $X$, response vector $y$, and parameter vector $\beta$:
$$X = \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix}, \qquad y = \begin{bmatrix} 1 \\ 3 \\ 4 \end{bmatrix}, \qquad \beta = \begin{bmatrix} \beta_0 \\ \beta_1 \end{bmatrix}$$

Expanding $\frac{1}{2}\|y - X\beta\|_2^2 = \frac{1}{2}\beta^T (X^T X)\beta - (X^T y)^T \beta + \frac{1}{2}y^T y$:
$$H = X^T X = \begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{bmatrix} \begin{bmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \end{bmatrix} = \begin{bmatrix} 3 & 3 \\ 3 & 5 \end{bmatrix}$$
$$c = -X^T y = -\begin{bmatrix} 1 & 1 & 1 \\ 0 & 1 & 2 \end{bmatrix} \begin{bmatrix} 1 \\ 3 \\ 4 \end{bmatrix} = -\begin{bmatrix} 8 \\ 11 \end{bmatrix} = \begin{bmatrix} -8 \\ -11 \end{bmatrix}$$

Normal equations ($H\beta = -c$, i.e. $X^T X \beta = X^T y$):
$$\begin{aligned}
3\beta_0 + 3\beta_1 &= 8 \\
3\beta_0 + 5\beta_1 &= 11
\end{aligned}$$

Subtracting the first equation from the second:
$$2\beta_1 = 3 \implies \beta_1 = \frac{3}{2} = \mathbf{1.5}$$
Substituting into the first equation:
$$3\beta_0 + 4.5 = 8 \implies 3\beta_0 = 3.5 \implies \beta_0 = \frac{7}{6} \approx \mathbf{1.167}$$

#### (a)(ii) Definiteness and QP Solution `[2]`

For $H = \begin{bmatrix} 4 & 1 \\ 1 & 2 \end{bmatrix}$:
- Leading principal minor $\Delta_1 = 4 > 0$
- Leading principal minor $\Delta_2 = \det(H) = (4)(2) - (1)(1) = 7 > 0$

Thus $H$ is **positive definite**. This implies the objective $f(x)$ is **strictly convex**, so it has a **unique global minimiser** given by solving $Hx = -c$:
$$\begin{aligned}
4x_1 + x_2 &= 6 \\
x_1 + 2x_2 &= 5
\end{aligned}$$

From the second equation, $x_1 = 5 - 2x_2$. Substitute into the first:
$$4(5 - 2x_2) + x_2 = 6 \implies 20 - 7x_2 = 6 \implies x_2^* = \mathbf{2}$$
$$x_1^* = 5 - 2(2) = \mathbf{1}$$

**Minimiser:** $x^* = \mathbf{(1, 2)}$.

**Minimum value:**
$$f(x^*) = \frac{1}{2} (x^*)^T H x^* + c^T x^* = \frac{1}{2}(c^T (-x^*)) + c^T x^* = \frac{1}{2} c^T x^* = \frac{1}{2}\big((-6)(1) + (-5)(2)\big) = \frac{1}{2}(-16) = \mathbf{-8}$$

#### (b)(i) Gradient Projection Iteration `[2]`

Gradient:
$$\nabla f(x_1, x_2) = \begin{bmatrix} x_1 - 4 \\ x_2 + 2 \end{bmatrix}$$

At $x^{(0)} = (1, 1)$:
$$\nabla f(x^{(0)}) = \begin{bmatrix} 1 - 4 \\ 1 + 2 \end{bmatrix} = \begin{bmatrix} -3 \\ 3 \end{bmatrix}$$

Unconstrained steepest-descent step with $\alpha = 1$:
$$\tilde{x}^{(1)} = x^{(0)} - 1 \cdot \nabla f(x^{(0)}) = \begin{bmatrix} 1 \\ 1 \end{bmatrix} - \begin{bmatrix} -3 \\ 3 \end{bmatrix} = \begin{bmatrix} 4 \\ -2 \end{bmatrix}$$

Project onto the box $[0, 3] \times [0, 3]$ componentwise:
$$x^{(1)} = P_{[0,3]^2}\begin{bmatrix} 4 \\ -2 \end{bmatrix} = \mathbf{\begin{bmatrix} 3 \\ 0 \end{bmatrix}}$$

**Optimality conditions (bound constraints) at $x^{(1)} = (3, 0)$:**
$$\nabla f(x^{(1)}) = \begin{bmatrix} 3 - 4 \\ 0 + 2 \end{bmatrix} = \begin{bmatrix} -1 \\ 2 \end{bmatrix}$$
- For $x_1^{(1)} = 3$ (at its **upper bound**): we require $\frac{\partial f}{\partial x_1} \le 0$. Here $-1 \le 0$ — satisfied.
- For $x_2^{(1)} = 0$ (at its **lower bound**): we require $\frac{\partial f}{\partial x_2} \ge 0$. Here $2 \ge 0$ — satisfied.

(Equivalently, $\nabla f(x^{(1)})^T (x - x^{(1)}) = -(x_1 - 3) + 2x_2 \ge 0$ for all feasible $x \in [0, 3]^2$.) Hence $x^{(1)} = (3, 0)$ is optimal.

#### (b)(ii) Reduced Gradient Method `[3]`

With constraint $w_1 + w_2 = 1$, taking $w_2$ as basic and $w_1$ as nonbasic gives $w_2 = 1 - w_1$, so $\frac{\partial w_2}{\partial w_1} = -1$.

The reduced gradient with respect to the nonbasic variable $w_1$ is:
$$g_r = \frac{\partial V}{\partial w_1} - \frac{\partial V}{\partial w_2} = 6w_1 - 2w_2$$

Evaluating at $w_1 = w_2 = 0.5$:
$$g_r(0.5, 0.5) = 6(0.5) - 2(0.5) = 3 - 1 = \mathbf{2 > 0}$$

Since $g_r > 0$, increasing $w_1$ increases variance. To minimise $V$, **$w_1$ should decrease** (and correspondingly $w_2$ should increase).

Setting the reduced gradient to zero with $w_2 = 1 - w_1$:
$$6w_1 - 2(1 - w_1) = 0 \implies 8w_1 = 2 \implies w_1^* = \mathbf{0.25}, \quad w_2^* = \mathbf{0.75}$$

Both satisfy $w_1, w_2 \ge 0$.

**Minimum variance:**
$$V(0.25, 0.75) = 3(0.25)^2 + (0.75)^2 = 3(0.0625) + 0.5625 = 0.1875 + 0.5625 = \mathbf{0.75}$$

---

## Q4. Primal-Dual Methods, Regularisation, Convex and Integer Programming `[5 + 5 = 10]`

### (a) `[5]`

- **(i)** For a single standardised feature with ordinary least-squares estimate $z = 6$, the LASSO estimate is $\hat{\beta}_L = \operatorname{sign}(z)\max(|z| - \lambda, 0)$ and the ridge estimate is $\hat{\beta}_R = \frac{z}{1 + \lambda}$. Compute both estimates for $\lambda = 2$ and for $\lambda = 7$, and explain which penalty performs feature selection and why. `[3]`
- **(ii)** Is the set $S = \{(x, y) : y \ge x^2,\; x + y \le 2\}$ convex? Is the function $f(x, y) = x^2 + 6xy + 2y^2$ convex? Justify both answers. `[2]`

### (b) `[5]`

- **(i)** Solve the integer programme by branch and bound, branching first on $x_1$: maximise $Z = 5x_1 + 4x_2$ subject to $2x_1 + x_2 \le 8$, $x_1 + 3x_2 \le 11$, $x_1, x_2 \ge 0$ and integer. Give the LP relaxation solution at each of the three nodes and identify the optimal integer solution. `[3]`
- **(ii)** For the LP: minimise $c^T x$ subject to $Ax = b,\; x \ge 0$, with dual: maximise $b^T y$ subject to $A^T y + s = c,\; s \ge 0$, show that the duality gap equals $x^T s$. A primal-dual interior-point method is at the iterate $x = (4, 0.5, 2, 1)$, $s = (0.05, 0.6, 0.1, 0.3)$. Compute the duality gap, the average complementarity $\mu = x^T s / n$, and the target value of $\mu$ for the next iteration when the centring parameter is $\sigma = 0.2$. `[2]`

### Answer

#### (a)(i) LASSO vs. Ridge Estimates `[3]`

With $z = 6$:

| $\lambda$ | LASSO: $\hat{\beta}_L = \operatorname{sign}(6)\max(6 - \lambda, 0)$ | Ridge: $\hat{\beta}_R = \frac{6}{1 + \lambda}$ |
|-----------|--------------------------------------------------------------------|------------------------------------------------|
| $\lambda = 2$ | $\max(6 - 2, 0) = \mathbf{4}$ | $\frac{6}{3} = \mathbf{2}$ |
| $\lambda = 7$ | $\max(6 - 7, 0) = \mathbf{0}$ | $\frac{6}{8} = \mathbf{0.75}$ |

**Which penalty performs feature selection and why:**
**LASSO ($L_1$ penalty)** performs feature selection. Because of the soft-thresholding rule (geometrically, the $L_1$ constraint ball has sharp corners on the coordinate axes), any coefficient with $|z| \le \lambda$ is set to **exact zero** (as seen at $\lambda = 7$). **Ridge ($L_2$ penalty)** shrinks coefficients proportionally toward zero by the factor $\frac{1}{1+\lambda}$, which approaches zero as $\lambda \to \infty$ but never reaches exact zero for any finite $\lambda$.

#### (a)(ii) Convexity of Set and Function `[2]`

1. **Set $S = \{(x, y) : y \ge x^2,\; x + y \le 2\}$:** **Yes, convex.**
   - $y \ge x^2$ is the epigraph of the convex function $g(x) = x^2$ (since $g''(x) = 2 > 0$), so it is a convex set.
   - $x + y \le 2$ is a closed half-space, which is a convex set.
   - $S$ is the **intersection of two convex sets**, hence convex.

2. **Function $f(x, y) = x^2 + 6xy + 2y^2$:** **No, not convex.**
   - Hessian matrix:
     $$H = \begin{bmatrix} 2 & 6 \\ 6 & 4 \end{bmatrix}$$
   - Determinant: $\det(H) = (2)(4) - (6)(6) = 8 - 36 = -28 < 0$.
   - Since $\det(H) < 0$, $H$ is **indefinite** (it has one positive and one negative eigenvalue), so $H$ is not positive semidefinite and $f$ is not convex.

#### (b)(i) Branch and Bound `[3]`

**Node 0 (Root LP relaxation):** maximise $Z = 5x_1 + 4x_2$ s.t. $2x_1 + x_2 \le 8$, $x_1 + 3x_2 \le 11$, $x_1, x_2 \ge 0$.
- Intersection of $2x_1 + x_2 = 8$ and $x_1 + 3x_2 = 11$:
  Multiply the first by $3$: $6x_1 + 3x_2 = 24$. Subtract the second: $5x_1 = 13 \implies x_1 = 2.6$, $x_2 = 8 - 5.2 = 2.8$.
- Objective: $Z = 5(2.6) + 4(2.8) = 13 + 11.2 = \mathbf{24.2}$.
- Since $x_1 = 2.6$ is fractional, branch on $x_1$: **Node 1 ($x_1 \le 2$)** and **Node 2 ($x_1 \ge 3$)**.

**Node 1 ($x_1 \le 2$):**
- To maximise $Z$, set $x_1 = 2$. Then $2 + 3x_2 \le 11 \implies x_2 \le 3$ (and $2(2) + 3 = 7 \le 8$, feasible).
- Solution: $(x_1, x_2) = \mathbf{(2, 3)}$ (integer!), $Z = 5(2) + 4(3) = \mathbf{22}$.
- Incumbent solution updated to $(2, 3)$ with $Z = 22$. Node 1 is pruned (integer optimal).

**Node 2 ($x_1 \ge 3$):**
- To maximise $Z$, check $x_1 = 3$. Then $2(3) + x_2 \le 8 \implies x_2 \le 2$ (and $3 + 3(2) = 9 \le 11$, feasible).
- (At the other corner $x_2 = 0$, $x_1 = 4 \implies Z = 20 < 23$.)
- Solution: $(x_1, x_2) = \mathbf{(3, 2)}$ (integer!), $Z = 5(3) + 4(2) = \mathbf{23}$.
- Better than incumbent ($23 > 22$); update incumbent to $(3, 2)$ with $Z = 23$. Node 2 is pruned (integer optimal).

**Optimal integer solution:** $(x_1^*, x_2^*) = \mathbf{(3, 2)}$ with $Z^* = \mathbf{23}$.

#### (b)(ii) Duality Gap and Primal-Dual Interior-Point Iterate `[2]`

**Proof that duality gap $= x^T s$:**
Using primal feasibility $b = Ax$ and dual feasibility $c = A^T y + s$:
$$\text{Duality gap} = c^T x - b^T y = c^T x - (Ax)^T y = c^T x - x^T (A^T y) = x^T (c - A^T y) = \mathbf{x^T s}$$

**Numerical calculations** for $x = (4, 0.5, 2, 1)$, $s = (0.05, 0.6, 0.1, 0.3)$ ($n = 4$), and $\sigma = 0.2$:
- **Duality gap:**
  $$x^T s = 4(0.05) + 0.5(0.6) + 2(0.1) + 1(0.3) = 0.2 + 0.3 + 0.2 + 0.3 = \mathbf{1}$$
- **Average complementarity:**
  $$\mu = \frac{x^T s}{n} = \frac{1}{4} = \mathbf{0.25}$$
- **Target value of $\mu$ for next iteration:**
  $$\sigma \mu = 0.2 \times 0.25 = \mathbf{0.05}$$
