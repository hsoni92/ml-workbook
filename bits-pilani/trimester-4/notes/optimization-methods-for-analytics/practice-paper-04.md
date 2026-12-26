# Practice Paper 04 — Full-Syllabus Revision

## BITS Pilani — Optimization Methods for Analytics (MDS DF412)

| Field | Value |
|---|---|
| Maximum marks | 40 |
| Duration | 2 hours |
| Questions | 4 compulsory questions, 10 marks each |
| Coverage | Weeks 1–12 |
| Calculator | Basic scientific calculator |
| Instructions | Show all working. Round non-exact answers to 3 decimal places. |

**How to use:** Attempt this paper without notes. Write the method/formula before substituting values. The worked solutions are in [Practice Papers 04–05 — Solutions](practice-papers-04-05-solutions.md).

---

## Q1. Linear Programming, Simplex, Duality and Sensitivity [10]

A workshop makes two products. Product A earns ₹5 thousand per unit and uses 2 machine-hours and 1 labour-hour. Product B earns ₹4 thousand per unit and uses 1 machine-hour and 2 labour-hours. The workshop has 8 machine-hours and 8 labour-hours available per day.

### (a) Formulation and standard form [2]
Define the decision variables, write the LP model, and convert its constraints to equality form using slack variables.

### (b) First simplex iteration [2]
Using the objective row convention $Z - 5x_1 - 4x_2 = 0$, identify the entering and leaving variables in the first iteration. Show the minimum-ratio test.

### (c) Corner-point solution [2]
Find the feasible corner points, evaluate the objective at each, and state the optimal production plan and maximum profit.

### (d) Duality and sensitivity [4]
1. Write the dual LP.
2. Use complementary slackness to find the optimal dual variables and verify strong duality.
3. Interpret both shadow prices. If the workshop can buy 0.5 additional machine-hour at ₹0.8 thousand per hour, should it buy it? Assume the current basis remains valid.
4. A proposed third product earns ₹1 thousand and uses 1 machine-hour and 1 labour-hour. Using the optimal dual prices, calculate its reduced cost for a maximisation problem and state whether it is attractive to introduce.

---

## Q2. Unconstrained Optimisation, Hessian, Gradient Descent and Newton [10]

Consider

$$
f(x,y) = x^2 + 2y^2 - 6x + 8y + 5.
$$

### (a) First- and second-order conditions [4]
1. Find the stationary point by setting the gradient to zero.
2. Construct the Hessian and classify the stationary point.
3. Calculate the function value at the stationary point. State why the result is a global optimum.

### (b) Gradient Descent [3]
For $g(x,y) = x^2 + 2y^2$, start at $(1,1)$ with learning rate $\alpha = 0.1$. Perform two gradient-descent iterations. Report each new point and objective value.

### (c) Newton's Method [2]
For the same $g(x,y)$, perform one Newton step from $(1,1)$. Show the gradient and Hessian used.

### (d) Concept check [1]
State one consequence of choosing a learning rate that is too large, and one computational disadvantage of Newton's method for a problem with many variables.

---

## Q3. Least Squares, Quadratic Programming and Gradient Projection [10]

### (a) Least Squares as a QP [6]

Fit the model $\hat{y} = \beta_0 + \beta_1 x$ to the data:

| $x$ | $y$ |
|---:|---:|
| 0 | 1 |
| 1 | 2 |
| 2 | 2 |

1. Write the design matrix $X$, response vector $y$, and parameter vector $\beta$.
2. Calculate $H = X^T X$ and $c = -X^T y$, so that the half-SSE objective is $\frac{1}{2}\beta^T H \beta + c^T \beta + \text{constant}$.
3. Solve the normal equations and report $\beta_0, \beta_1$.
4. State whether $H$ is positive definite and what that implies about the least-squares solution.

### (b) Gradient Projection [4]

Minimise

$$
f(x_1, x_2) = \frac{1}{2}\left[(x_1 - 4)^2 + (x_2 - 2)^2\right]
$$

subject to $0 \le x_1 \le 3$ and $0 \le x_2 \le 3$. Starting from $x^{(0)} = (1,1)$ with $\alpha = 1$:

1. Calculate the gradient and the unconstrained trial point.
2. Project the trial point onto the box constraints.
3. Check the bound-optimality sign conditions at the projected point.

---

## Q4. Reduced Gradient, Primal-Dual Methods and Regularisation [10]

### (a) Reduced Gradient [3]

Minimise

$$
V(w_1, w_2) = 2w_1^2 + w_2^2
$$

subject to $w_1 + w_2 = 1$, $w_1, w_2 \ge 0$. Take $w_2$ as the basic variable.

1. Eliminate $w_2$ and derive the reduced gradient with respect to $w_1$.
2. Evaluate it at $(w_1, w_2) = (0.5, 0.5)$ and state the descent direction for $w_1$.
3. Find the optimal weights and minimum variance.

### (b) Primal-Dual complementarity [3]

Given

$$
x = (2, 1, 3)^T, \qquad s = (0.1, 0.2, 0.1)^T, \qquad \sigma = 0.2,
$$

calculate:

1. The duality gap $x^T s$.
2. The average complementarity $\mu = x^T s / n$.
3. The next complementarity target $\sigma \mu$.

### (c) LASSO and Ridge [3]

For the simplified standardised single-feature formulas:

$$
\hat{\beta}_{\text{LASSO}} = \operatorname{sign}(z)\max(|z| - \lambda, 0),
\qquad
\hat{\beta}_{\text{Ridge}} = \frac{z}{1 + \lambda},
$$

calculate:
1. LASSO coefficient for $z = -5, \lambda = 2$.
2. LASSO coefficient for $z = 1.5, \lambda = 2$.
3. Ridge coefficient for $z = 6, \lambda = 2$.

### (d) Concept check [1]
State the key difference between LASSO and Ridge in terms of exact zero coefficients and feature selection.

---

**End of Practice Paper 04.**
