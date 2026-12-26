# Optimization Methods: Master Mind Map and Exam-Solving Guide

**Goal:** see a question, name the topic from its keywords, write the formula, follow the steps, interpret the answer.

For the course story see [mind-map.md](mind-map.md). For the full formula list see [FORMULA.md](FORMULA.md). For shortcuts see [EXAM-TRICKS.md](EXAM-TRICKS.md).

---

## 1. The Map

```mermaid
flowchart TD
    O["OPTIMIZATION<br/>best solution under given conditions"]
    O --> A["1. Linear<br/>Weeks 1-3<br/>LP, Simplex, Duality, Sensitivity"]
    O --> B["2. Unconstrained<br/>Weeks 4-6<br/>Calculus, Gradient Descent, Newton"]
    O --> C["3. Quadratic<br/>Weeks 7-9<br/>Least Squares, QP, Projection, Reduced Gradient"]
    O --> D["4. Advanced<br/>Weeks 10-12<br/>Primal-Dual, LASSO, Convexity, KKT, B&B, QCQP"]
```

| Block | Weeks | Topics | Core idea |
| --- | --- | --- | --- |
| Linear | 1-3 | LP, Simplex, Duality, Sensitivity | The optimum is at a corner; the dual gives prices |
| Unconstrained | 4-6 | Calculus, Gradient Descent, Newton | Gradient finds candidates; Hessian classifies them |
| Quadratic | 7-9 | Least Squares, QP, Gradient Projection, Reduced Gradient | Curved objective; handle constraints by projecting or eliminating |
| Advanced | 10-12 | Primal-Dual, LASSO/Ridge, Convexity, KKT, B&B, QCQP | Convexity makes local = global; KKT certifies the answer |

---

## 2. Keyword Decision Table (start here)

Read the question, find the keyword, jump to the section.

| Question contains | Topic | Section |
| --- | --- | --- |
| Profit, resources, production, maximize/minimize with limits | LP / Simplex | 3 |
| Dual, shadow price, slack, binding, sensitivity range | Duality | 3 |
| Stationary point, Hessian, classify, saddle | Unconstrained | 4 |
| Learning rate, iterations, step size $\alpha$ | Gradient Descent | 4 |
| Inverse Hessian, quadratic convergence | Newton | 4 |
| SSE, regression coefficients, normal equations | Least Squares | 5 |
| Matrix $Q$, quadratic objective, linear constraints | QP | 5 |
| Bounds, box, projection, feasible region | Gradient Projection | 6 |
| Equality constraint, eliminate variable, basic/nonbasic | Reduced Gradient | 6 |
| Primal, dual, duality gap, complementarity, $\mu$, $\sigma$, interior point | Primal-Dual | 7 |
| L1, L2, $\lambda$, shrinkage, feature selection, overfitting | LASSO / Ridge | 8 |
| Convex, concave, eigenvalues of Hessian | Convexity | 9 |
| Lagrangian, multipliers, complementary slackness | KKT | 9 |
| Integer variables, fractional answer, incumbent | Branch & Bound | 9 |
| Quadratic constraints, circle, disk | QCQP | 9 |

---

## 3. Linear Programming and Duality (Weeks 1-3)

**Trigger:** profit, production, resources, constraints, maximize/minimize, dual, shadow price.

### Steps

1. Define decision variables (with units).
2. Write the objective: $\max/\min\ Z = c^Tx$.
3. Write constraints: $Ax \le b$, $x \ge 0$.
4. Solve: corner points (2 variables) or Simplex.
5. Identify binding constraints and slack.
6. If asked, build the dual and read shadow prices.

**Sign rule:** "available / at most / capacity" gives $\le$; "required / at least / demand" gives $\ge$; "total equals" gives $=$.

### Corner-point method (2 variables)

1. Intersect boundary lines in pairs.
2. Discard any point that breaks even one constraint.
3. Evaluate $Z$ at the survivors; pick the best.

### Simplex (cycle until done)

| Step | Rule |
| --- | --- |
| Entering variable | Most negative entry in the $Z$-row (max problem, row written $Z - c^Tx = 0$) |
| Leaving variable | Minimum ratio $\text{RHS}/a_{ij}$ over rows with $a_{ij} > 0$ |
| Pivot | Make the pivot 1, clear the rest of the column |
| Stop | No negative entries left in the $Z$-row |

### Primal to dual

| Primal (max) | Dual (min) |
| --- | --- |
| $\max\ c^Tx$ | $\min\ b^Ty$ |
| $Ax \le b$ | $A^Ty \ge c$ |
| $x \ge 0$ | $y \ge 0$ |
| $m$ constraints, $n$ variables | $m$ variables, $n$ constraints |

### Must-remember

- Slack: $s = b - Ax$
- Strong duality: $Z^* = W^*$ (if they differ, recheck arithmetic)
- Complementary slackness: $y_i \cdot (\text{primal slack}_i) = 0$ and $x_j \cdot (\text{dual surplus}_j) = 0$

### Interpretation

| Result | Meaning |
| --- | --- |
| Slack $= 0$ | Binding (resource fully used) |
| Slack $> 0$ | Non-binding (shadow price is 0) |
| $x_j^* > 0$ | The $j$-th dual constraint holds with equality |
| Shadow price $y_i$ | Value of one extra unit of resource $i$, valid only within its sensitivity range |
| Buy extra resource? | Yes if $y_i >$ cost per unit; net gain $= y_i - \text{cost}$ |

### Worked example

$\max\ 3x+2y$ subject to $x+y \le 4$, $x+3y \le 6$, $x,y \ge 0$.

- Corners: $(0,0)\to 0$, $(4,0)\to 12$, $(3,1)\to 11$, $(0,2)\to 4$. Optimum $(4,0)$, $Z^*=12$.
- Constraint 1: $4 \le 4$, slack 0, binding. Constraint 2: $4 \le 6$, slack 2, non-binding.
- Dual: $\min\ 4y_1+6y_2$, $y_1+y_2 \ge 3$, $y_1+3y_2 \ge 2$.
- Complementary slackness: $x>0$ so $y_1+y_2=3$; constraint 2 has slack so $y_2=0$. Hence $y_1=3$, $W^*=12=Z^*$. ✓

---

## 4. Unconstrained Optimization (Weeks 4-6)

**Trigger:** stationary point, maximum/minimum, gradient descent, Newton's method.

### Steps

1. Gradient $\nabla f$. Set $\nabla f = 0$ to find stationary points.
2. Hessian $H$.
3. Classify (below).
4. Substitute the point into $f$ for the optimal value.

$$
\nabla f=\begin{bmatrix} f_x \\ f_y \end{bmatrix},\qquad
H=\begin{bmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{bmatrix},\qquad
D=f_{xx}f_{yy}-(f_{xy})^2
$$

| Condition | Answer |
| --- | --- |
| $D > 0$ and $f_{xx} > 0$ | Local minimum |
| $D > 0$ and $f_{xx} < 0$ | Local maximum |
| $D < 0$ | Saddle point |
| $D = 0$ | Inconclusive |

One variable: $f'(x^*)=0$; $f''>0$ minimum, $f''<0$ maximum.

If $f$ is convex (or concave), the stationary point is the global minimum (or maximum).

### Iterative methods

| Method | Update | Needs |
| --- | --- | --- |
| Gradient descent | $x_{new}=x_{old}-\alpha\nabla f(x_{old})$ | Learning rate $\alpha$ |
| Newton | $x_{new}=x_{old}-H^{-1}\nabla f(x_{old})$ | Hessian (solve $Hd=-\nabla f$, then $x+d$) |

**Remember:** GD uses a learning rate; Newton uses the Hessian. For a quadratic $f$, Newton lands on the minimum in one step.

### Worked examples

**Classify.** $f=x^2+xy+y^2-3x$. $\nabla f=(2x+y-3,\ x+2y)=0$ gives $(2,-1)$.

$$
H=\begin{bmatrix}2 & 1 \\ 1 & 2\end{bmatrix}
$$

$D=3>0$, $f_{xx}=2>0$, so minimum. $f(2,-1)=4-2+1-6=-3$.

**Gradient descent.** $f=x^2$, $x_0=3$, $\alpha=0.1$. $\nabla f=2x=6$. $x_1=3-0.1(6)=2.4$.

---

## 5. Least Squares and Quadratic Programming (Week 7)

**Trigger:** regression, prediction error, SSE, quadratic objective, matrix $Q$.

### Least squares

$$
\text{SSE}=\sum_i (y_i-\hat y_i)^2,\qquad \boxed{X^TX\beta=X^Ty}
$$

Steps: build $X$ (column of 1s for the intercept) and $y$; compute $X^TX$ and $X^Ty$; solve for $\beta$; compute errors and SSE if asked.

**Example.** Points $(1,1),(2,2),(3,2)$.

$$
X^TX=\begin{bmatrix}3 & 6 \\ 6 & 14\end{bmatrix},\qquad
X^Ty=\begin{bmatrix}5 \\ 11\end{bmatrix},\qquad
\det=6
$$

$$
\beta=\frac{1}{6}\begin{bmatrix}14 & -6 \\ -6 & 3\end{bmatrix}\begin{bmatrix}5 \\ 11\end{bmatrix}=\begin{bmatrix}2/3 \\ 1/2\end{bmatrix}
$$

So $\hat y=0.667+0.5x$.

### Quadratic programming

$$
\min\ \tfrac12 x^TQx + c^Tx \quad \text{subject to } Ax \le b
$$

Unconstrained stationarity: $Qx+c=0$.

### Check $Q$ by eigenvalues

| Eigenvalues | Meaning |
| --- | --- |
| All $> 0$ | Positive definite (strictly convex) |
| All $\ge 0$ | Positive semidefinite (convex) |
| Mixed signs | Indefinite (saddle) |
| All $< 0$ | Negative definite (concave) |

For minimization, PSD $Q$ gives a convex QP (local = global); PD $Q$ gives a unique minimizer. Constrained QP is solved with KKT (Section 9).

---

## 6. Gradient Projection and Reduced Gradient (Weeks 8-9)

**Trigger:** bounds, feasible region, equality constraints, dependent variables.

### Gradient projection

1. Gradient step: $\tilde x = x-\alpha\nabla f(x)$.
2. Check bounds.
3. Project back: $x_{new}=P_{\text{feasible}}(\tilde x)$.

For box bounds $l_i \le x_i \le u_i$, clip each coordinate:

$$
x_i^{new}=\min\big(u_i,\ \max(l_i,\ \tilde x_i)\big)
$$

**Example.** $f=(x-3)^2$, bounds $[0,2]$, $x_0=1$, $\alpha=0.5$. $\nabla f=-4$, $\tilde x=1+2=3$, clipped to $x_1=2$.

### Reduced gradient

1. Use the equality constraint to write the dependent variable in terms of the independent one.
2. Substitute into the objective to get a reduced objective.
3. Differentiate, set to 0, solve.
4. Check bounds on all variables.

**Example.** $\min\ x^2+y^2$ s.t. $x+y=1$. $y=1-x$, $V(x)=x^2+(1-x)^2$, $V'=4x-2=0$, so $x=y=0.5$, $f^*=0.5$.

For general equalities $g(y,x)=0$ with basic $y$ and nonbasic $x$, the reduced gradient accounts for how $y$ must move when $x$ moves (using $B=\partial g/\partial y$, which must be nonsingular).

---

## 7. Primal-Dual Optimization (Week 10)

**Trigger:** primal, dual, gap, complementarity, interior-point method.

### Steps

1. Identify primal and dual variables.
2. Check primal and dual feasibility.
3. Compute the duality gap.
4. Compute the average complementarity $\mu$.
5. Compute the next target $\sigma\mu$.

### Formulas

| Quantity | Formula |
| --- | --- |
| Gap (objective values) | $\lvert Z-W\rvert$ |
| Gap (variables) | $x^Ts$ (dot product of the primal variable and dual slack vectors) |
| Average complementarity | $\mu=\dfrac{x^Ts}{n}$ |
| Next target | $\sigma\mu$, with centering parameter $0<\sigma<1$ |

**Example.** $x=(2,1,3)$, $s=(1,2,1)$. $x^Ts=2+2+3=7$, $n=3$, $\mu=7/3$. With $\sigma=0.5$ the next target is $7/6$.

Other pieces to know: merit function $\Phi(x)=f(x)+\rho\lVert h(x)\rVert_1$; log barrier $-\mu\sum\log s_t$ with $\mu$ reduced toward 0; stop only when primal residual, stationarity, multiplier signs and complementarity all hold.

---

## 8. LASSO and Ridge (Week 11)

**Trigger:** regularization, overfitting, coefficient shrinkage, feature selection.

| | LASSO (L1) | Ridge (L2) |
| --- | --- | --- |
| Penalty | $\lambda\sum\lvert\beta_j\rvert$ | $\lambda\sum\beta_j^2$ |
| Single-feature update | $\hat\beta=\text{sign}(z)\max(\lvert z\rvert-\lambda,\ 0)$ | $\hat\beta=\dfrac{z}{1+\lambda}$ |
| Effect | Can set coefficients exactly to 0 | Shrinks, rarely exactly 0 |
| Use | Feature selection | Correlated predictors |
| Closed form (matrix) | none (soft-thresholding / coordinate descent) | $(X^TX+\lambda I)\beta=X^Ty$ |

The Ridge $z/(1+\lambda)$ form is the simplified single-feature standardized case used in the course exercises. Keep one loss-scaling convention per problem. The intercept is usually not penalized. Choose $\lambda$ by cross-validation.

**Example.** $z=0.8$, $\lambda=0.5$: LASSO gives $0.3$; Ridge gives $0.8/1.5=0.533$. With $z=0.3$, LASSO gives exactly $0$.

---

## 9. Convexity, KKT, Branch & Bound, QCQP (Week 12)

### A. Convexity

| Hessian over the whole domain | Conclusion |
| --- | --- |
| PSD | Convex |
| PD | Strictly convex |
| NSD | Concave |
| Mixed eigenvalue signs | Neither |

**Key property:** a local minimum of a convex objective over a convex feasible set is global.

### B. KKT (follow in order)

Memory trick: **Lagrangian, Differentiate, Set zero, Feasibility, Multipliers.**

1. Write the objective $f(x)$.
2. Convert constraints to $g_i(x)\le 0$.
3. Lagrangian: $L=f+\sum_i\lambda_i g_i$.
4. Stationarity: $\nabla_xL=0$.
5. Primal feasibility: $g_i(x)\le 0$.
6. Dual feasibility: $\lambda_i\ge 0$.
7. Complementary slackness: $\lambda_i g_i(x)=0$.

**Solving by cases:** for each inequality choose active ($g_i=0$, $\lambda_i\ge0$) or inactive ($\lambda_i=0$, $g_i<0$), solve, and keep the case where all conditions hold. For equality constraints the multiplier has any sign.

**Example.** $\min\ x^2$ s.t. $x\ge 1$, i.e. $g=1-x\le 0$. $L=x^2+\lambda(1-x)$, $2x-\lambda=0$. Inactive ($\lambda=0$) gives $x=0$, infeasible. Active gives $x=1$, $\lambda=2\ge 0$ ✓. Optimum $x^*=1$, $f^*=1$.

For a convex problem KKT is sufficient for a global optimum; otherwise it only gives a local candidate.

### C. Branch & Bound

1. Solve the LP relaxation (ignore integrality).
2. Pick a fractional variable $x_j=v$.
3. Branch: $x_j\le\lfloor v\rfloor$ and $x_j\ge\lceil v\rceil$.
4. Solve each branch.
5. Update the incumbent (best integer solution found).
6. Prune a branch if it is infeasible, integer (record it), or cannot beat the incumbent.

| Problem | Prune when |
| --- | --- |
| Maximization | Upper bound $\le$ incumbent |
| Minimization | Lower bound $\ge$ incumbent |

**Example.** $\max\ 5x+4y$ s.t. $6x+4y\le 24$, $x+2y\le 6$, integers.

- Relaxation: $(3,1.5)$, $Z=21$. Branch on $y$.
- $y\ge 2$: $(2,2)$, $Z=18$, integer, incumbent $=18$.
- $y\le 1$: $(3.33,1)$, $Z=20.67>18$, keep. Branch on $x$.
  - $x\ge 4$: $(4,0)$, $Z=20$, integer, incumbent $=20$.
  - $x\le 3$: $(3,1)$, $Z=19\le 20$, prune.
- Optimum $(4,0)$, $Z=20$.

### D. QCQP

Quadratic objective plus quadratic constraints.

- $x^2+y^2\le 25$ is a filled disk: convex.
- Outside a circle ($x^2+y^2\ge 25$) is generally non-convex.
- Convex QCQP needs a convex objective and every $\le$ constraint function convex.

---

## 10. Exam Procedure

1. Identify the topic from the keywords (Section 2).
2. Write the relevant formula before substituting numbers.
3. Follow that topic's numbered steps.
4. Show intermediate calculations, not only the final answer.
5. Interpret the result: optimum, binding constraint, convexity, coefficient, or gap.
6. Sanity-check: constraints satisfied? $Z^*=W^*$? Hessian sign consistent with min/max?

### Pre-solve checklist

- Min or max? Signs of constraints correct?
- Are variables defined with units?
- Is the point feasible before claiming optimal?
- Did I state the convention (KKT with $g\le 0$, $\lambda\ge 0$)?

---

## 11. Revision Priority

Spend time on the numerical procedures not yet mastered independently, in this order:

1. Simplex tableau and sensitivity analysis.
2. Gradient Descent and Newton iterations.
3. Least Squares matrix calculations and QP.
4. Gradient Projection and Reduced Gradient.
5. Complete KKT numerical problems.
6. Complete Branch & Bound problem.
7. Primal-Dual and LASSO/Ridge numericals.

Then work through the [official sample paper](sample-paper-official.md) topic by topic, attempting each question before reading the solution.
