# Optimization Methods – Quick Cheat Sheet

**LP · Simplex · Corner Points · Duality · Complementary Slackness · Strong Duality**

---

## 1. Linear Programming (LP)

**Objective:** Maximize profit or minimize cost.

General form:

$$
\text{Max/Min } Z = c_1x_1 + c_2x_2
$$

Subject to resource constraints:

$$
a_1x_1 + a_2x_2 \leq b
$$

$$
x_1, x_2 \geq 0
$$

- **Decision variables** = quantities to determine.
- **Objective function** = profit/cost.
- **Constraints** = resource limitations.
- **Slack** = unused resource.

Standard form:

$$
x_1 + x_2 + s_1 = 6
$$

Slack variables convert $\leq$ constraints into equations.

---

## 2. Simplex Method

| Step | Rule |
| :--- | :--- |
| 1 | Convert constraints into equations using slack variables |
| 2 | Initial BFS: decision variables = 0 |
| 3 | Entering variable: most negative objective-row coefficient (maximization convention used here) |
| 4 | Leaving variable: smallest positive RHS $\div$ pivot-column coefficient |
| 5 | Pivot and repeat |
| 6 | Stop when no negative objective-row coefficients remain |

**Example:**

$$
Z - 5x_1 - 4x_2 = 0
$$

- Entering variable = $x_1$.
- Ratio test: $8/2 = 4,\ 11/1 = 11$.
- Leaving variable = $s_1$.
- Pivot = $2$.

---

## 3. Corner-Point Method

**Core rule:** Evaluate the objective function at every feasible corner point.

**How to find corners:**

1. Set $x_1 = 0$ to find the Y-intercept.
2. Set $x_2 = 0$ to find the X-intercept.
3. Solve pairs of constraint equations to find intersections.
4. Check feasibility.
5. Calculate objective value at each feasible corner.
6. Select maximum/minimum as required.

**Handloom example:**

$$
Z = 2x_1 + 3x_2
$$

| Corner | Coordinates | Profit (₹ thousand) |
| :--- | :--- | :--- |
| A | $(0, 0)$ | 0 |
| B | $(6, 0)$ | 12 |
| C | $(3, 3)$ | 15 |
| D | $(0, 4)$ | 12 |

**Optimal:** $(3, 3)$, profit ₹15,000.

---

## 4. LP Solution Types

| Term | Meaning |
| :--- | :--- |
| Feasible | At least one solution satisfies all constraints |
| Infeasible | No solution satisfies all constraints |
| Unbounded | Objective can improve indefinitely |
| Multiple optimal | Multiple points give the same optimal value |
| Binding | LHS = RHS |
| Non-binding | Constraint has positive slack/surplus |

---

## 5. Duality

Primal Max $\rightarrow$ Dual Min (standard form).

**Golden rules:**

| Primal | Dual |
| :--- | :--- |
| Variables | Constraints |
| Constraints | Variables |
| Coefficient matrix $A$ | Transpose $A^T$ |
| RHS ($b$) | Objective coefficients |
| Objective coefficients ($c$) | Constraint RHS |
| $\leq$ | $\geq$ |
| $x \geq 0$ | Dual constraints $\geq$ |

**Most important counting rule:**

$$
\boxed{\text{Dual variables} = \text{Primal constraints}}
$$

$$
\boxed{\text{Dual constraints} = \text{Primal variables}}
$$

**Handloom example**

Primal:

$$
\text{Max } Z = 2x_1 + 3x_2
$$

$$
x_1 + x_2 \leq 6
$$

$$
x_1 + 3x_2 \leq 12
$$

Dual:

$$
\text{Min } W = 6y_1 + 12y_2
$$

$$
y_1 + y_2 \geq 2
$$

$$
y_1 + 3y_2 \geq 3
$$

$$
y_1, y_2 \geq 0
$$

---

## 6. Strong Duality

At optimality:

$$
\boxed{Z^* = W^*}
$$

**Handloom example:**

$$
Z = 15, \quad W = 15
$$

Therefore, Strong Duality is verified.

**Exam question says “Verify Strong Duality”:**

1. Find Primal optimum.
2. Calculate $Z^*$.
3. Find Dual optimum.
4. Calculate $W^*$.
5. Show $Z^* = W^*$.

---

## 7. Complementary Slackness

*Very important for exams.*

**Two equations:**

$$
\boxed{y_i(b_i - A_i x) = 0}
$$

$$
\boxed{x_j((A^T y)_j - c_j) = 0}
$$

**Remember these rules:**

| Condition | Conclusion |
| :--- | :--- |
| Primal constraint has positive slack | Corresponding dual variable = 0 |
| Primal variable is positive | Corresponding dual constraint is binding |
| Dual constraint has positive surplus | Corresponding primal variable = 0 |
| Dual variable is positive | Corresponding primal constraint is binding |

> **Caution:** Binding does not necessarily mean the corresponding dual variable is positive. It may be zero.

---

## 8. Shadow Prices

**Shadow price** = Marginal value of one additional unit of a resource.

**For our handloom example:**

| Resource | Dual variable | Shadow price |
| :--- | :--- | :--- |
| Weaving | $y_1 = 1.5$ | ₹1,500/hour |
| Finishing | $y_2 = 0.5$ | ₹500/hour |

**Purchase decision:**

$$
\text{Net Benefit} = \text{Shadow Price} - \text{Purchase Cost}
$$

- **Positive** $\rightarrow$ Worth purchasing.
- **Negative** $\rightarrow$ Not worth purchasing.
- **Zero** $\rightarrow$ Break-even.

*Assumes the current optimal basis remains valid.*

---

## 9. Unconstrained Optimization — Objective

Find the maximum or minimum of a function without constraints.

## 10. First-Order Condition (FOC)

Find stationary points by setting all first derivatives to zero.

For two variables:

$$
f_x = 0, \quad f_y = 0
$$

These equations give candidate optimum points.

## 11. Hessian Matrix

The Hessian captures second-order curvature.

$$
H =
\begin{bmatrix}
f_{xx} & f_{xy} \\
f_{yx} & f_{yy}
\end{bmatrix}
$$

For two variables, calculate:

$$
D = f_{xx}f_{yy} - (f_{xy})^2
$$

| Condition | Result |
| :--- | :--- |
| $D > 0$ and $f_{xx} > 0$ | Local minimum |
| $D > 0$ and $f_{xx} < 0$ | Local maximum |
| $D < 0$ | Saddle point |
| $D = 0$ | Inconclusive |

## 12. Hessian Eigenvalue Shortcut

| Eigenvalues | Hessian | Classification |
| :--- | :--- | :--- |
| All positive | Positive definite | Local minimum |
| All negative | Negative definite | Local maximum |
| Mixed signs | Indefinite | Saddle point |

For global convexity/concavity, the corresponding Hessian condition must hold throughout the domain.

## 13. Convex vs Concave

- **Convex:** Curves upward. Positive semidefinite Hessian.
- **Concave:** Curves downward. Negative semidefinite Hessian.

## 14. Gradient Descent

Used to find a minimum by moving opposite to the gradient.

$$
\boxed{x_{\text{new}} = x_{\text{old}} - \alpha \nabla f(x)}
$$

- $\alpha$ = learning rate.
- Too small $\rightarrow$ slow convergence.
- Too large $\rightarrow$ overshooting or divergence.
- Appropriate $\rightarrow$ steady convergence.

## 15. Newton's Method

Uses gradient + Hessian to account for curvature.

$$
\boxed{x_{\text{new}} = x_{\text{old}} - H^{-1} \nabla f(x)}
$$

| Gradient Descent | Newton's Method |
| :--- | :--- |
| First derivatives | First + second derivatives |
| Learning rate | Inverse Hessian |
| May need more iterations | Often faster near optimum |
| Simpler iteration | More computationally expensive |

## 16. Unconstrained Optimization — Exam-Solving Sequence

1. Calculate partial derivatives.
2. Set derivatives to zero.
3. Find stationary coordinates.
4. Calculate Hessian.
5. Classify the stationary point.
6. Substitute coordinates into the original function to find the optimum value.

**Most important memory lines:**

- Gradient = slope.
- Hessian = curvature.
- Positive definite = minimum.
- Negative definite = maximum.
- Indefinite = saddle.
- Gradient Descent = learning rate.
- Newton = inverse Hessian.

---

## Last-minute formula revision

**10 formulas / rules to remember:**

1. Profit: $Z = c_1x_1 + c_2x_2$
2. Slack: $\text{RHS} - \text{LHS}$ (for $\leq$ constraints)
3. Surplus: $\text{LHS} - \text{RHS}$ (for $\geq$ constraints)
4. Simplex ratio: $\text{RHS} \div \text{pivot-column coefficient}$
5. Transpose: $A \rightarrow A^T$
6. Dual variables: Number of primal constraints
7. Dual constraints: Number of primal variables
8. Strong Duality: $Z^* = W^*$
9. Complementary Slackness: $y_i \times \text{Slack}_i = 0$
10. Shadow price: Dual optimal variable value
