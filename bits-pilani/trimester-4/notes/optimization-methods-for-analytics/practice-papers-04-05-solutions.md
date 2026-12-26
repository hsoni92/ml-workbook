# Practice Papers 04–05 — Worked Solutions

This file contains the answer key and full working for [Practice Paper 04](practice-paper-04.md) and [Practice Paper 05](practice-paper-05.md). Attempt each paper before using this file to cross-check.

---

# Solutions — Practice Paper 04

## Q1. Linear Programming, Simplex, Duality and Sensitivity [10]

### (a) Formulation and standard form [2]

Let:
- $x_1$ = units of Product A produced per day.
- $x_2$ = units of Product B produced per day.

Both profit and resource availability are measured in the units stated in the question.

$$
\max Z = 5x_1 + 4x_2
$$

subject to

$$
2x_1 + x_2 \le 8, \qquad x_1 + 2x_2 \le 8, \qquad x_1, x_2 \ge 0.
$$

Introduce slack variables $s_1, s_2 \ge 0$:

$$
2x_1 + x_2 + s_1 = 8
$$

$$
x_1 + 2x_2 + s_2 = 8.
$$

### (b) First simplex iteration [2]

Using $Z - 5x_1 - 4x_2 = 0$, the most negative objective-row coefficient is $-5$, so **$x_1$ enters**.

Minimum-ratio test in the $x_1$ column:

| Row | Ratio |
|---|---:|
| Machine: $8/2$ | 4 |
| Labour: $8/1$ | 8 |

The smallest non-negative ratio is 4, so **$s_1$ leaves**. The pivot element is 2.

### (c) Corner-point solution [2]

The feasible corner points are:

- $(0, 0)$
- $(4, 0)$, from $x_2 = 0, \quad 2x_1 = 8$
- $(0, 4)$, from $x_1 = 0, \quad 2x_2 = 8$
- Intersection of $2x_1 + x_2 = 8$ and $x_1 + 2x_2 = 8$.

At the intersection, subtracting the equations gives $x_1 = x_2$. Thus $3x_1 = 8$, so

$$
(x_1, x_2) = \left(\frac{8}{3}, \frac{8}{3}\right).
$$

Evaluate $Z = 5x_1 + 4x_2$:

| Corner | $Z$ |
|---|---:|
| $(0, 0)$ | $0$ |
| $(4, 0)$ | $20$ |
| $(0, 4)$ | $16$ |
| $(8/3, 8/3)$ | $40/3 + 32/3 = 24$ |

Therefore,

```math
\boxed{x_1^* = x_2^* = \frac{8}{3}, \quad Z^* = 24 \text{ thousand}}
```

Both resource constraints bind at the optimum.

### (d) Duality and sensitivity [4]

**Dual formulation.** Let $y_1$ be the machine-hour shadow price and $y_2$ the labour-hour shadow price.

$$
\min W = 8y_1 + 8y_2
$$

subject to

$$
2y_1 + y_2 \ge 5, \qquad y_1 + 2y_2 \ge 4, \qquad y_1, y_2 \ge 0.
$$

Since $x_1^*>0$ and $x_2^*>0$, complementary slackness says the corresponding dual constraints are equalities:

$$
2y_1+y_2=5,
\qquad
y_1+2y_2=4.
$$

**Solve the two equations.** Multiply the first equation by 2:

$$
4y_1+2y_2=10.
$$

Subtract the second equation $y_1+2y_2=4$:

$$
3y_1=6
\quad\Rightarrow\quad
y_1=2.
$$

Substitute $y_1=2$ into $2y_1+y_2=5$:

$$
4+y_2=5
\quad\Rightarrow\quad
y_2=1.
$$

Therefore,

$$
\boxed{y_1=2,\qquad y_2=1}.
$$

Strong duality check:

```math
W^* = 8(2) + 8(1) = 24 = Z^*.
```

**Shadow-price interpretation.** Locally, one extra machine-hour is worth ₹2 thousand and one extra labour-hour is worth ₹1 thousand, provided the current optimal basis remains valid.

For 0.5 extra machine-hour, the estimated objective improvement is

$$
\Delta Z \approx y_1 \Delta b_1 = 2(0.5) = 1 \text{ thousand}.
$$

The purchase costs $0.8(0.5) = 0.4$ thousand, so the estimated net gain is $1 - 0.4 = 0.6$ thousand. **Buy**, under the stated basis-validity assumption.

**Reduced cost of the proposed activity.** Its column is $a_j = (1, 1)^T$, and its profit is $c_j = 1$:

```math
\bar{c}_j = c_j - (y^*)^T a_j
= 1 - \begin{bmatrix} 2 & 1 \end{bmatrix} \begin{bmatrix} 1 \\ 1 \end{bmatrix}
= 1 - 3 = \boxed{-2}.
```

For a maximisation problem, a negative reduced cost means introducing this activity would not improve the objective at the current optimum. It is not attractive to introduce.

---

## Q2. Unconstrained Optimisation, Hessian, Gradient Descent and Newton [10]

### (a) First- and second-order conditions [4]

Given

$$
f(x, y) = x^2 + 2y^2 - 6x + 8y + 5.
$$

First derivatives:

$$
f_x = 2x - 6, \qquad f_y = 4y + 8.
$$

Set the gradient to zero:

```math
2x - 6 = 0 \Rightarrow x^* = 3,
\qquad
4y + 8 = 0 \Rightarrow y^* = -2.
```

Thus the stationary point is $(3, -2)$.

Second derivatives give

```math
H = \begin{bmatrix} 2 & 0 \\ 0 & 4 \end{bmatrix}.
```

Both eigenvalues are positive (equivalently, the leading principal minors are $2 > 0$ and $\det H = 8 > 0$). Hence $H$ is positive definite: the function is strictly convex, and the stationary point is its unique global minimum.

Function value:

$$
f(3, -2) = 9 + 2(4) - 18 - 16 + 5 = \boxed{-12}.
$$

### (b) Gradient Descent [3]

For $g(x, y) = x^2 + 2y^2$.

**Step 1 — Find the gradient.** Differentiate with respect to each variable separately. When differentiating with respect to $x$, treat $y$ as constant; when differentiating with respect to $y$, treat $x$ as constant.

$$
\frac{\partial g}{\partial x}=2x,
\qquad
\frac{\partial g}{\partial y}=4y.
$$

Put the two partial derivatives into a column vector:

```math
\nabla g(x,y)=
\begin{bmatrix}
2x\\
4y
\end{bmatrix}.
```

**Step 2 — Write the Gradient Descent update.** The general rule is

$$
\text{new point}=\text{old point}-\alpha\times\text{gradient}.
$$

Here the learning rate is $\alpha=0.1$, so

$$
(x,y)_{k+1}=(x,y)_k-0.1\,\nabla g(x,y)_k.
$$

Start at $(x,y)_0=(1,1)$.

**Iteration 1**

**Step 3 — Substitute the starting point into the gradient.**

```math
\nabla g(1,1)=
\begin{bmatrix}
2(1)\\
4(1)
\end{bmatrix}
=
\begin{bmatrix}
2\\
4
\end{bmatrix}
=(2,4).
```

**Step 4 — Substitute the gradient into the update formula.** Calculate each coordinate:

```math
\begin{aligned}
x_1&=1-0.1(2)=1-0.2=0.8,\\
y_1&=1-0.1(4)=1-0.4=0.6.
\end{aligned}
```

Therefore,

$$
\boxed{(x,y)_1=(0.8,0.6)}.
$$

To check the objective after the update, substitute $x=0.8$ and $y=0.6$ into the original function:

```math
\begin{aligned}
g(0.8,0.6)
&=(0.8)^2+2(0.6)^2\\
&=0.64+2(0.36)\\
&=0.64+0.72\\
&=\boxed{1.36}.
\end{aligned}
```

**Iteration 2**

**Iteration 2**

Repeat the same steps using the updated point $(0.8,0.6)$.

**Step 1 — Calculate the new gradient.**

```math
\nabla g(0.8,0.6)=
\begin{bmatrix}
2(0.8)\\
4(0.6)
\end{bmatrix}
=
\begin{bmatrix}
1.6\\
2.4
\end{bmatrix}
=(1.6,2.4).
```

**Step 2 — Apply the update formula coordinate by coordinate.**

```math
\begin{aligned}
x_2&=0.8-0.1(1.6)=0.8-0.16=0.64,\\
y_2&=0.6-0.1(2.4)=0.6-0.24=0.36.
\end{aligned}
```

Therefore,

$$
\boxed{(x,y)_2=(0.64,0.36)}.
$$

**Step 3 — Evaluate the objective at the new point.**

```math
\begin{aligned}
g(0.64,0.36)
&=(0.64)^2+2(0.36)^2\\
&=0.4096+2(0.1296)\\
&=0.4096+0.2592\\
&=\boxed{0.6688}.
\end{aligned}
```

The objective decreases, as expected for these steps.

### (c) Newton's Method [2]

For $g=x^2+2y^2$, Newton's update is

$$
x_{\text{new}}=x_{\text{old}}-H^{-1}\nabla g(x_{\text{old}}).
$$

**Step 1 — Find the gradient and Hessian.** The gradient contains the first derivatives:

```math
\nabla g=
\begin{bmatrix}
2x\\
4y
\end{bmatrix}.
```

The Hessian contains the second derivatives:

```math
H=
\begin{bmatrix}
\frac{\partial^2g}{\partial x^2}&\frac{\partial^2g}{\partial x\partial y}\\
\frac{\partial^2g}{\partial y\partial x}&\frac{\partial^2g}{\partial y^2}
\end{bmatrix}
=
\begin{bmatrix}
2&0\\
0&4
\end{bmatrix}.
```

**Step 2 — Find the inverse Hessian.** This is a diagonal matrix, so take the reciprocal of each non-zero diagonal entry; the zero entries stay zero.

```math
H^{-1}=
\begin{bmatrix}
1/2&0\\
0&1/4
\end{bmatrix}.
```

**Step 3 — Substitute the starting point $(1,1)$.**

```math
\nabla g(1,1)=
\begin{bmatrix}
2(1)\\
4(1)
\end{bmatrix}
=
\begin{bmatrix}
2\\
4
\end{bmatrix}.
```

**Step 4 — Multiply the inverse Hessian by the gradient.** Multiply each matrix row by the column vector:

```math
\begin{aligned}
H^{-1}\nabla g(1,1)
&=
\begin{bmatrix}
1/2&0\\
0&1/4
\end{bmatrix}
\begin{bmatrix}
2\\
4
\end{bmatrix}\\
&=
\begin{bmatrix}
(1/2)(2)+(0)(4)\\
(0)(2)+(1/4)(4)
\end{bmatrix}
=
\begin{bmatrix}
1\\
1
\end{bmatrix}.
\end{aligned}
```

**Step 5 — Apply Newton's update.**

```math
\begin{aligned}
x_{\text{new}}
&=
\begin{bmatrix}1\\1\end{bmatrix}
-
\begin{bmatrix}1\\1\end{bmatrix}\\
&=
\boxed{\begin{bmatrix}0\\0\end{bmatrix}}.
\end{aligned}
```

The minimiser is reached in one step because the objective is a strictly convex quadratic and its Hessian is constant.

### (d) Concept check [1]

A learning rate that is too large can overshoot the minimum, cause oscillation, or make the iterations diverge. Newton's method is more expensive for many variables because it must form/store the Hessian and solve a potentially large linear system at each iteration.

---

## Q3. Least Squares, Quadratic Programming and Gradient Projection [10]

### (a) Least Squares as a QP [6]

The model is $\hat y=\beta_0+\beta_1x$. The observations supplied in the question are $(x,y)=(0,1),(1,2),(2,2)$.

**Step 1 — Build the design matrix $X$.** For every observation, the model is

$$
\hat y_i=1\cdot\beta_0+x_i\cdot\beta_1.
$$

So each row of $X$ contains:
- a 1 for the intercept coefficient $\beta_0$;
- the observation's $x_i$ value for the slope coefficient $\beta_1$.

Using $x=0,1,2$:

```math
X=
\begin{bmatrix}
1&0\\
1&1\\
1&2
\end{bmatrix}.
```

**Step 2 — Build the observed-output vector $y$.** Stack the actual $y$ values in the same order as the rows of $X$:

```math
y=
\begin{bmatrix}
1\\
2\\
2
\end{bmatrix}.
```

**Step 3 — Define the unknown coefficient vector.**

```math
\beta=
\begin{bmatrix}
\beta_0\\
\beta_1
\end{bmatrix}.
```

This gives the compact model $\hat y=X\beta$. Least squares chooses $\beta$ to minimise the squared difference between actual values $y$ and predicted values $X\beta$.

**Step 4 — Transpose $X$.** Rows become columns:

```math
X^T=
\begin{bmatrix}
1&1&1\\
0&1&2
\end{bmatrix}.
```

**Step 5 — Calculate $X^TX$ by row-times-column multiplication.**

```math
\begin{aligned}
X^TX
&=
\begin{bmatrix}
1&1&1\\
0&1&2
\end{bmatrix}
\begin{bmatrix}
1&0\\
1&1\\
1&2
\end{bmatrix}\\
&=
\begin{bmatrix}
1(1)+1(1)+1(1)&1(0)+1(1)+1(2)\\
0(1)+1(1)+2(1)&0(0)+1(1)+2(2)
\end{bmatrix}\\
&=
\begin{bmatrix}
3&3\\
3&5
\end{bmatrix}
=H.
\end{aligned}
```

**Step 6 — Calculate $X^Ty$ the same way.**

```math
\begin{aligned}
X^Ty
&=
\begin{bmatrix}
1&1&1\\
0&1&2
\end{bmatrix}
\begin{bmatrix}
1\\2\\2
\end{bmatrix}\\
&=
\begin{bmatrix}
1(1)+1(2)+1(2)\\
0(1)+1(2)+2(2)
\end{bmatrix}\\
&=
\begin{bmatrix}
5\\6
\end{bmatrix}.
\end{aligned}
```

For the QP form $\frac12\beta^TH\beta+c^T\beta+\text{constant}$, the linear coefficient is $c=-X^Ty$:

```math
c=
-\begin{bmatrix}5\\6\end{bmatrix}
=
\begin{bmatrix}-5\\-6\end{bmatrix}.
```

The half-SSE expansion is

$$
\frac{1}{2}\|y - X\beta\|^2
= \frac{1}{2}\beta^T H \beta + c^T \beta + \frac{1}{2}y^T y.
$$

Here $\frac{1}{2}y^T y = \frac{1}{2}(1 + 4 + 4) = 4.5$.

**Step 7 — Form the normal equations.** At the least-squares minimum, the gradient of the squared-error objective is zero. This gives the normal-equation rule

$$
X^TX\beta=X^Ty.
$$

Substitute the matrices already calculated:

```math
\begin{bmatrix}
3&3\\
3&5
\end{bmatrix}
\begin{bmatrix}
\beta_0\\
\beta_1
\end{bmatrix}
=
\begin{bmatrix}
5\\
6
\end{bmatrix}.
```

**Step 8 — Convert the matrix equation into two ordinary equations.** Multiply each row by the coefficient column:

$$
3\beta_0+3\beta_1=5,
\qquad
3\beta_0+5\beta_1=6.
$$

**Step 9 — Eliminate $\beta_0$.** Subtract the first equation from the second:

$$
(3\beta_0+5\beta_1)-(3\beta_0+3\beta_1)=6-5.
$$

The $3\beta_0$ terms cancel:

$$
2\beta_1=1
\quad\Rightarrow\quad
\boxed{\beta_1=0.5}.
$$

**Step 10 — Substitute back to find $\beta_0$.** Use the first equation:

```math
\begin{aligned}
3\beta_0+3(0.5)&=5\\
3\beta_0+1.5&=5\\
3\beta_0&=3.5\\
\beta_0&=\frac{3.5}{3}=\frac{7}{6}\approx1.167.
\end{aligned}
```

Therefore,

$$
\boxed{\beta_0=\frac76\approx1.167,\qquad\beta_1=0.5}.
$$

Definiteness check:

$$
\Delta_1 = 3 > 0, \qquad \Delta_2 = \det(H) = 15 - 9 = 6 > 0.
$$

Thus $H$ is positive definite. The least-squares objective is strictly convex and has a unique minimiser.

### (b) Gradient Projection [4]

The gradient is the vector of first partial derivatives. For the objective in the question, these derivatives are $f_{x_1}=x_1-4$ and $f_{x_2}=x_2-2$.

**Step 1 — Write the gradient.**

```math
\nabla f(x_1,x_2)=
\begin{bmatrix}
x_1-4\\
x_2-2
\end{bmatrix}.
```

**Step 2 — Substitute the starting point $x^{(0)}=(1,1)$.**

```math
\nabla f(1,1)=
\begin{bmatrix}
1-4\\
1-2
\end{bmatrix}
=
\begin{bmatrix}
-3\\
-1
\end{bmatrix}.
```

**Step 3 — Take the ordinary gradient step before enforcing the bounds.** The update is $\tilde x^{(1)}=x^{(0)}-\alpha\nabla f(x^{(0)})$. Here $\alpha=1$:

```math
\begin{aligned}
\tilde x^{(1)}
&=(1,1)-1(-3,-1)\\
&=(1+3,1+1)\\
&=(4,2).
\end{aligned}
```

**Step 4 — Project the trial point onto the feasible box.** The bounds are $0\le x_1\le3$ and $0\le x_2\le3$. Keep a coordinate if it lies inside the bounds; otherwise replace it with the nearest bound.

- First coordinate: $4$ is above the upper bound $3$, so it becomes $3$.
- Second coordinate: $2$ is already between $0$ and $3$, so it stays $2$.

Therefore,

$$
\boxed{x^{(1)}=(3,2)}.
$$

At this point,

$$
\nabla f(3, 2) = (-1, 0).
$$

- $x_1 = 3$ is at its upper bound, so the condition is $f_{x_1} \le 0$. Here $-1 \le 0$, satisfied.
- $x_2 = 2$ is interior, so the condition is $f_{x_2} = 0$. Here it is $0$, satisfied.

The projected point satisfies the bound-optimality sign conditions.

---

## Q4. Reduced Gradient, Primal-Dual Methods and Regularisation [10]

### (a) Reduced Gradient [3]

The equality constraint gives

$$
w_2 = 1 - w_1.
$$

Substitute into the objective:

$$
V(w_1) = 2w_1^2 + (1 - w_1)^2 = 3w_1^2 - 2w_1 + 1.
$$

Differentiate:

$$
\frac{dV}{dw_1} = 6w_1 - 2.
$$

Equivalently, the reduced gradient is

$$
g_r = \frac{\partial V}{\partial w_1} - \frac{\partial V}{\partial w_2} = 4w_1 - 2w_2.
$$

At $(0.5, 0.5)$, $g_r = 2 - 1 = 1 > 0$. For minimisation, decrease $w_1$ (and increase $w_2$).

Set the reduced gradient to zero:

```math
6w_1 - 2 = 0 \Rightarrow w_1^* = \frac{1}{3}, \qquad w_2^* = \frac{2}{3}.
```

$$
V^* = 2\left(\frac{1}{9}\right) + \frac{4}{9} = \boxed{\frac{2}{3}}.
$$

### (b) Primal-Dual complementarity [3]

$$
x^T s = 2(0.1) + 1(0.2) + 3(0.1) = 0.2 + 0.2 + 0.3 = \boxed{0.7}.
$$

There are $n = 3$ components:

$$
\mu = \frac{0.7}{3} = \boxed{0.233333\ldots}.
$$

$$
\sigma\mu = 0.2\left(\frac{0.7}{3}\right) = \boxed{0.046667\ldots}.
$$

### (c) LASSO and Ridge [3]

1. $z = -5, \quad \lambda = 2$:

$$
\hat{\beta}_L = \mathrm{sign}(-5)\max(5 - 2, 0) = \boxed{-3}.
$$

2. $z = 1.5, \quad \lambda = 2$:

$$
\hat{\beta}_L = +1 \cdot \max(1.5 - 2, 0) = \boxed{0}.
$$

3. $z = 6, \quad \lambda = 2$:

$$
\hat{\beta}_R = \frac{6}{1 + 2} = \boxed{2}.
$$

### (d) Concept check [1]

LASSO's $L_1$ penalty can set coefficients exactly to zero, so it can perform feature selection. Ridge's $L_2$ penalty generally shrinks coefficients toward zero without making them exactly zero.

---

# Solutions — Practice Paper 05

## Q1. KKT Conditions with Multiple Inequality Constraints [10]

### (a) Form the Lagrangian [2]

First, rewrite every inequality constraint in the standard $g_i(x, y) \le 0$ form:

$$
g_1(x, y) = x + y - 5 \le 0, \qquad g_2(x, y) = x - 2.5 \le 0,
$$

$$
g_3(x, y) = -x \le 0, \qquad g_4(x, y) = -y \le 0.
$$

Next, apply the standard Lagrangian definition for a minimisation problem with inequality constraints:

$$
L(x, y, \lambda) = f(x, y) + \sum_{i=1}^{4} \lambda_i g_i(x, y), \qquad \lambda_i \ge 0.
$$

Substituting the objective $f(x, y) = (x - 4)^2 + (y - 3)^2$ and all four constraints gives the **full Lagrangian**:

$$
L = (x - 4)^2 + (y - 3)^2 + \lambda_1(x + y - 5) + \lambda_2(x - 2.5) + \lambda_3(-x) + \lambda_4(-y).
$$

Finally, simplify using complementary slackness ($\lambda_i g_i = 0$): at the optimum found in part (b), both $x^* > 0$ and $y^* > 0$, so $g_3 = -x^* < 0$ and $g_4 = -y^* < 0$ are strictly inactive (not binding). Therefore $\lambda_3 = 0$ and $\lambda_4 = 0$, so those last two terms drop out, leaving:

$$
L = (x - 4)^2 + (y - 3)^2 + \lambda_1(x + y - 5) + \lambda_2(x - 2.5).
$$

### (b) Solve using KKT [5]

The optimum is at the intersection of the two active boundaries:

$$
x + y = 5, \qquad x = 2.5.
$$

Thus

```math
\boxed{x^* = 2.5, \quad y^* = 2.5}.
```

**Stationarity:** Differentiate the Lagrangian with respect to both decision variables and set the first derivatives to zero:

$$
\frac{\partial L}{\partial x} = 2(x - 4) + \lambda_1 + \lambda_2 = 0,
$$

$$
\frac{\partial L}{\partial y} = 2(y - 3) + \lambda_1 = 0.
$$

Substitute $x = y = 2.5$:

$$
-3 + \lambda_1 + \lambda_2 = 0, \qquad -1 + \lambda_1 = 0.
$$

Therefore,

$$
\boxed{\lambda_1 = 1, \quad \lambda_2 = 2}.
$$

**Primal feasibility:**

$$
2.5 + 2.5 = 5 \le 5, \qquad 2.5 \le 2.5, \qquad x, y \ge 0.
$$

**Dual feasibility:** $\lambda_1 = 1 \ge 0$ and $\lambda_2 = 2 \ge 0$.

**Complementary slackness:**

$$
\lambda_1(x + y - 5) = 1(0) = 0,
$$

$$
\lambda_2(x - 2.5) = 2(0) = 0.
$$

All KKT conditions hold.

The objective value is

$$
f(2.5, 2.5) = (-1.5)^2 + (-0.5)^2 = 2.25 + 0.25 = \boxed{2.5}.
$$

### (c) Active constraints [2]

Both constraints $x + y \le 5$ and $x \le 2.5$ are binding. In general, a binding constraint can have a zero multiplier: binding means its slack is zero, while complementary slackness only requires the product of multiplier and slack to be zero. It does not force the multiplier to be positive.

### (d) Convexity conclusion [1]

The objective is strictly convex because its Hessian is

```math
H = \begin{bmatrix} 2 & 0 \\ 0 & 2 \end{bmatrix} \succ 0.
```

The feasible region is an intersection of half-spaces and non-negativity constraints, so it is convex. For this convex problem, a point satisfying KKT is a global minimum; strict convexity makes the minimiser unique.

---

## Q2. Integer Programming — Branch and Bound [10]

### (a) LP relaxation [3]

Ignore the integer restrictions and solve

$$
2x_1 + x_2 = 8, \qquad x_1 + 2x_2 = 8.
$$

Subtracting gives $x_1 = x_2$, so

$$
3x_1 = 8 \Rightarrow x_1 = x_2 = \frac{8}{3} \approx 2.667.
$$

The relaxed objective value is

$$
Z_{LP} = 5\left(\frac{8}{3}\right) + 4\left(\frac{8}{3}\right) = 9\left(\frac{8}{3}\right) = \boxed{24}.
$$

This solution is fractional, so it is not integer-feasible.

### (b) Branch [2]

Branch on $x_1 = 8/3$:

- Branch 1: $x_1 \le \lfloor 8/3 \rfloor = 2$.
- Branch 2: $x_1 \ge \lceil 8/3 \rceil = 3$.

### (c) Solve the branches [3]

**Branch 1: $x_1 \le 2$.** Since the objective has positive coefficients, test the largest feasible $x_1$, namely 2. The constraints give

$$
2(2) + x_2 \le 8 \Rightarrow x_2 \le 4,
$$

$$
2 + 2x_2 \le 8 \Rightarrow x_2 \le 3.
$$

Thus $x_2 = 3$ is the largest feasible integer value. The branch solution is

$$
(x_1, x_2) = (2, 3), \qquad Z = 5(2) + 4(3) = \boxed{22}.
$$

**Branch 2: $x_1 \ge 3$.** Test the smallest feasible integer $x_1 = 3$, since increasing $x_1$ consumes more of both resources. The constraints give

$$
6 + x_2 \le 8 \Rightarrow x_2 \le 2,
$$

$$
3 + 2x_2 \le 8 \Rightarrow x_2 \le 2.5.
$$

Hence the largest feasible integer value is $x_2 = 2$. The branch solution is

$$
(x_1, x_2) = (3, 2), \qquad Z = 5(3) + 4(2) = \boxed{23}.
$$

### (d) Incumbent and pruning [2]

The best integer-feasible solution is

```math
\boxed{(x_1^*, x_2^*) = (3, 2), \quad Z^* = 23}.
```

For maximisation, an LP-relaxation value is an upper bound on the best integer value in that branch. Prune a branch when its upper bound is less than or equal to the current incumbent (or when it is infeasible). Here the two branch optima are integer-feasible, with values 22 and 23; the incumbent is 23.

---

## Q3. Convexity, Convex Sets and QCQP [10]

### (a) Convex function test [3]

For

$$
f(x, y) = x^2 - 4y^2,
$$

the Hessian is

```math
H = \begin{bmatrix} 2 & 0 \\ 0 & -8 \end{bmatrix}.
```

Its eigenvalues are $2$ and $-8$, with mixed signs. Therefore the Hessian is indefinite, and the function is **neither convex nor concave** (it has a saddle shape).

### (b) Convex sets [3]

1. $S_1 = \{(x, y) : x^2 + y^2 \le 25\}$: **Convex.** It is the filled disk of radius 5; the line segment between any two points in the disk remains inside it.
2. $S_2 = \{(x, y) : x^2 + y^2 \ge 25\}$: **Non-convex.** It is the exterior of the disk including the boundary; two opposite points on the circle can have a midpoint at the origin, which is not in the set.
3. $S_3 = \{(x, y) : y \ge x^2, \quad x + y \le 2\}$: **Convex.** $y \ge x^2$ is the epigraph of the convex function $x^2$, and $x + y \le 2$ is a half-space. The intersection of convex sets is convex.

### (c) QCQP recognition [2]

The objective $x^2 + 2y^2$ is quadratic and both constraints include quadratic or linear expressions, so this is a quadratically constrained quadratic programme (QCQP).

The objective Hessian is

```math
H = \begin{bmatrix} 2 & 0 \\ 0 & 4 \end{bmatrix} \succ 0,
```

so the objective is strictly convex.

- $x^2 + y^2 \le 9$ is a filled disk, hence convex.
- $x + y \le 3$ is a half-space, hence convex.

The feasible region, their intersection, is convex.

### (d) Local versus global [2]

If the objective is convex and the feasible region is convex, every local minimum is a global minimum. An indefinite Hessian has both positive and negative curvature directions, so it cannot establish convexity; the function is neither convex nor concave in this example.

---

## Q4. Integrated LP Duality, Sensitivity and Optimality Concepts [10]

### (a) Shadow-price interpretation [3]

The shadow prices are $y_1^* = 2$ and $y_2^* = 1$.

For a small RHS change, assuming the current optimal basis remains valid,

$$
\Delta Z \approx y^T \Delta b.
$$

1. First resource increases by 0.5:

$$
\Delta Z \approx 2(0.5) = \boxed{1}.
$$

The optimal profit is estimated to increase by 1 objective unit.

2. Second resource increases by 1:

$$
\Delta Z \approx 1(1) = \boxed{1}.
$$

3. The extra second resource costs ₹1.2 per unit but is worth only 1 objective unit per unit. **Do not purchase it**; the cost exceeds the marginal value by ₹0.2 per unit. This assumes the objective and cost are expressed in the same units.

### (b) Reduced cost [2]

$$
\bar{c}_j = c_j - (y^*)^T a_j = 1 - [2(1) + 1(1)] = 1 - 3 = \boxed{-2}.
$$

The reduced cost is negative. For a maximisation problem, this proposed activity does not improve the objective at the current basis, so it should not enter the solution.

### (c) Weak duality [2]

For any primal-feasible solution to a maximisation LP and any dual-feasible solution to its minimisation dual,

$$
\boxed{Z_{\text{primal}} \le W_{\text{dual}}}.
$$

Thus every feasible dual objective value is an upper bound on every feasible primal objective value. If feasible primal and dual solutions have equal objective values, both are optimal (strong duality).

### (d) LP status diagnosis [3]

1. **Infeasible:** $x \le 1$ and $x \ge 3$ cannot both hold.
2. **Unbounded:** $x$ can increase without limit while remaining feasible, so the maximisation objective has no finite upper bound.
3. **Multiple optimal solutions:** Two distinct feasible corner points share the same optimal objective value; every point on the feasible edge between them is also optimal for a linear objective.

---

## Final self-check checklist

Before comparing your answers, confirm that you:

- Defined decision variables and units before writing an LP.
- Checked feasibility before evaluating an objective.
- Used the correct entering/leaving-variable and ratio-test rules.
- Distinguished primal slack from dual surplus.
- Set first derivatives to zero before classifying with the Hessian.
- Used the current gradient at every Gradient Descent iteration.
- Used the Hessian in Newton's update.
- Built $X^T X$ and $X^T y$ with consistent matrix dimensions.
- Projected only after taking the unconstrained gradient step.
- Eliminated basic variables before calculating the reduced gradient.
- Calculated $x^T s$, divided by $n$, then multiplied by $\sigma$.
- Used the correct LASSO and Ridge formulas for the stated simplified setting.
- Checked all four KKT conditions, including multiplier signs.
- Used an LP bound and incumbent correctly in Branch and Bound.
- Distinguished a filled disk from the non-convex exterior of a disk.
