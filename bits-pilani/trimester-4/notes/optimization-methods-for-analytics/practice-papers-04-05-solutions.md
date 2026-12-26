# Practice Papers 04–05 — Worked Solutions

This file contains the answer key and full working for [Practice Paper 04](practice-paper-04.md) and [Practice Paper 05](practice-paper-05.md). Attempt each paper before using this file to cross-check.

---

# Solutions — Practice Paper 04

## Q1. Linear Programming, Simplex, Duality and Sensitivity [10]

### (a) Formulation and standard form [2]

Let:
- \(x_1\) = units of Product A produced per day.
- \(x_2\) = units of Product B produced per day.

Both profit and resource availability are measured in the units stated in the question.

\[

\max Z=5x_1+4x_2

\]

subject to

\[

2x_1+x_2\le8,\q\quad x_1+2x_2\le8,\q\quad x_1,x_2\ge0.

\]

Introduce slack variables \(s_1,s_2\ge0\):

\[

2x_1+x_2+s_1=8

\]
\[

x_1+2x_2+s_2=8.

\]

### (b) First simplex iteration [2]

Using \(Z-5x_1-4x_2=0\), the most negative objective-row coefficient is (-5), so **\(x_1\) enters**.

Minimum-ratio test in the \(x_1\) column:

| Row | Ratio |
|---|---:|
| Machine: (8/2) | 4 |
| Labour: (8/1) | 8 |

The smallest non-negative ratio is 4, so **\(s_1\) leaves**. The pivot element is 2.

### (c) Corner-point solution [2]

The feasible corner points are:

- ((0,0))
- ((4,0)), from \(x_2=0, 2x_1=8\)
- ((0,4)), from \(x_1=0, 2x_2=8\)
- Intersection of \(2x_1+x_2=8\) and \(x_1+2x_2=8\).

At the intersection, subtracting the equations gives \(x_1=x_2\). Thus \(3x_1=8\), so

\[
\(x_1,x_2\)=\left(rac83,rac83ight).
\]

Evaluate \(Z=5x_1+4x_2\):

| Corner | (Z) |
|---|---:|
| ((0,0)) | 0 |
| ((4,0)) | 20 |
| ((0,4)) | 16 |
| ((8/3,8/3)) | (40/3+32/3=24) |

Therefore,

\[

oxed{x_1^*=x_2^*=rac83,\quad Z^*=24	ext{ thousand}}

\]

Both resource constraints bind at the optimum.

### (d) Duality and sensitivity [4]

**Dual formulation.** Let \(y_1\) be the machine-hour shadow price and \(y_2\) the labour-hour shadow price.

\[

\min W=8y_1+8y_2

\]

subject to

\[

2y_1+y_2\ge5,\q\quad y_1+2y_2\ge4,\q\quad y_1,y_2\ge0.

\]

Since both primal variables are positive at the optimum, complementary slackness says both dual constraints bind:

\[

2y_1+y_2=5,\q\quad y_1+2y_2=4.

\]

Solving gives

\[

oxed{y_1=2,\quad y_2=1}.

\]

Strong duality check:

\[

W^*=8(2)+8(1)=24=Z^*.

\]

**Shadow-price interpretation.** Locally, one extra machine-hour is worth ₹2 thousand and one extra labour-hour is worth ₹1 thousand, provided the current optimal basis remains valid.

For 0.5 extra machine-hour, the estimated objective improvement is

\[

\Delta Z\approx y_1\Delta b_1=2(0.5)=1	ext{ thousand}.

\]

The purchase costs (0.8(0.5)=0.4) thousand, so the estimated net gain is (1-0.4=0.6) thousand. **Buy**, under the stated basis-validity assumption.

**Reduced cost of the proposed activity.** Its column is (a_j=(1,1)^T), and its profit is \(c_j=1\):

\[

ar c_j=c_j-\(y^*\)^Ta_j
=1-(2,1)egin{bmatrix}1\1\end{bmatrix}
=1-3=oxed{-2}.

\]

For a maximisation problem, a negative reduced cost means introducing this activity would not improve the objective at the current optimum. It is not attractive to introduce.

---

## Q2. Unconstrained Optimisation, Hessian, Gradient Descent and Newton [10]

### (a) First- and second-order conditions [4]

Given

\[

f(x,y)=x^2+2y^2-6x+8y+5.

\]

First derivatives:

\[

f_x=2x-6,\q\quad f_y=4y+8.

\]

Set the gradient to zero:

\[

2x-6=0\Rightarrow x^*=3,
\q\quad
4y+8=0\Rightarrow y^*=-2.

\]

Thus the stationary point is ((3,-2)).

Second derivatives give

\[

H=egin{bmatrix}2&0\0&4\end{bmatrix}.

\]

Both eigenvalues are positive (equivalently, the leading principal minors are (2>0) and (det H=8>0)). Hence (H) is positive definite: the function is strictly convex, and the stationary point is its unique global minimum.

Function value:

\[

f(3,-2)=9+2(4)-18-16+5=oxed{-12}.

\]

### (b) Gradient Descent [3]

For (g(x,y)=x^2+2y^2),

\[

abla g(x,y)=egin{bmatrix}2x\4y\end{bmatrix},
\q\quad
(x,y)_{k+1}=(x,y)_k-0.1
abla g(x,y)_k.

\]

Start at ((1,1)).

**Iteration 1**

\[

abla g(1,1)=(2,4),

\]
\[

(x,y)_1=(1,1)-0.1(2,4)=oxed{(0.8,0.6)}.

\]

\[

g(0.8,0.6)=0.8^2+2(0.6)^2=0.64+0.72=oxed{1.36}.

\]

**Iteration 2**

\[

abla g(0.8,0.6)=(1.6,2.4),

\]
\[

(x,y)_2=(0.8,0.6)-0.1(1.6,2.4)=oxed{(0.64,0.36)}.

\]

\[

g(0.64,0.36)=0.4096+2(0.1296)=oxed{0.6688}.

\]

The objective decreases, as expected for these steps.

### (c) Newton's Method [2]

For \(g=x^2+2y^2\),

\[

abla g=egin{bmatrix}2x\4y\end{bmatrix},
\q\quad
H=egin{bmatrix}2&0\0&4\end{bmatrix},
\q\quad
H^{-1}=egin{bmatrix}1/2&0\0&1/4\end{bmatrix}.

\]

At ((1,1)), the gradient is ((2,4)^T). Therefore,

\[

egin{aligned}
x_{	ext{new}}
&=egin{bmatrix}1\1\end{bmatrix}
-egin{bmatrix}1/2&0\0&1/4\end{bmatrix}
egin{bmatrix}2\4\end{bmatrix}\
&=egin{bmatrix}1\1\end{bmatrix}
-egin{bmatrix}1\1\end{bmatrix}
=oxed{egin{bmatrix}0\0\end{bmatrix}}.
\end{aligned}

\]

The minimiser is reached in one step because the objective is a strictly convex quadratic and its Hessian is constant.

### (d) Concept check [1]

A learning rate that is too large can overshoot the minimum, cause oscillation, or make the iterations diverge. Newton's method is more expensive for many variables because it must form/store the Hessian and solve a potentially large linear system at each iteration.

---

## Q3. Least Squares, Quadratic Programming and Gradient Projection [10]

### (a) Least Squares as a QP [6]

The model is \(\hat y=eta_0+eta_1x\). Therefore,

\[

X=egin{bmatrix}1&0\1&1\1&2\end{bmatrix},
\quad
y=egin{bmatrix}1\2\2\end{bmatrix},
\quad
eta=egin{bmatrix}eta_0\eta_1\end{bmatrix}.

\]

Calculate

\[

X^TX=
egin{bmatrix}3&3\3&5\end{bmatrix}=H

\]

and

\[

X^Ty=
egin{bmatrix}5\6\end{bmatrix},
\q\quad
c=-X^Ty=egin{bmatrix}-5\-6\end{bmatrix}.

\]

The half-SSE expansion is

\[

rac12|y-Xeta|^2
=rac12eta^THeta+c^Teta+rac12y^Ty.

\]

Here (rac12y^Ty=rac12(1+4+4)=4.5).

The normal equations are

\[

egin{bmatrix}3&3\3&5\end{bmatrix}
egin{bmatrix}eta_0\eta_1\end{bmatrix}
=
egin{bmatrix}5\6\end{bmatrix}.

\]

That is,

\[

3eta_0+3eta_1=5,\q\quad
3eta_0+5eta_1=6.

\]

Subtracting gives \(2eta_1=1\), so \(eta_1=0.5\). Then

\[

3eta_0+1.5=5\Rightarrow
oxed{eta_0=rac76\approx1.167,\quadeta_1=0.5}.

\]

Definiteness check:

\[

\Delta_1=3>0,\q\quad
\Delta_2=det(H)=15-9=6>0.

\]

Thus (H) is positive definite. The least-squares objective is strictly convex and has a unique minimiser.

### (b) Gradient Projection [4]

\[

abla f\(x_1,x_2\)=
egin{bmatrix}x_1-4\x_2-2\end{bmatrix}.

\]

At (x^{(0)}=(1,1)),

\[

abla f(x^{(0)})=egin{bmatrix}-3\-1\end{bmatrix}.

\]

Unconstrained trial step:

\[

	ilde x^{(1)}
=(1,1)-1(-3,-1)=(4,2).

\]

Project onto \(0\le x_1,x_2\le3\):

\[

oxed{x^{(1)}=(3,2)}.

\]

At this point,

\[

abla f(3,2)=(-1,0).

\]

- \(x_1=3\) is at its upper bound, so the condition is \(f_{x_1}\le0\). Here (-1le0), satisfied.
- \(x_2=2\) is interior, so the condition is \(f_{x_2}=0\). Here it is 0, satisfied.

The projected point satisfies the bound-optimality sign conditions.

---

## Q4. Reduced Gradient, Primal-Dual Methods and Regularisation [10]

### (a) Reduced Gradient [3]

The equality constraint gives

\[

w_2=1-w_1.

\]

Substitute into the objective:

\[

V\(w_1\)=2w_1^2+\(1-w_1\)^2
=3w_1^2-2w_1+1.

\]

Differentiate:

\[

rac{dV}{dw_1}=6w_1-2.

\]

Equivalently, the reduced gradient is

\[

g_r=rac{\partial V}{\partial w_1}
-rac{\partial V}{\partial w_2}
=4w_1-2w_2.

\]

At ((0.5,0.5)), \(g_r=2-1=1>0\). For minimisation, decrease \(w_1\) (and increase \(w_2\)).

Set the reduced gradient to zero:

\[

6w_1-2=0\Rightarrow w_1^*=rac13,
\q\quad w_2^*=rac23.

\]

\[
V^*=2\left(rac19ight)+rac49
=oxed{rac23}.
\]

### (b) Primal-Dual complementarity [3]

\[

x^Ts=2(0.1)+1(0.2)+3(0.1)=0.2+0.2+0.3=oxed{0.7}.

\]

There are (n=3) components:

\[

\mu=rac{0.7}{3}=oxed{0.233333ldots}.

\]

\[
sigma\mu=0.2\left(rac{0.7}{3}ight)
=oxed{0.046667ldots}.
\]

### (c) LASSO and Ridge [3]

1. \(z=-5,\lambda=2\):

\[

\hateta_L=\operatorname{sign}(-5)\max(5-2,0)=oxed{-3}.

\]

2. \(z=1.5,\lambda=2\):

\[

\hateta_L=+1\cdot\max(1.5-2,0)=oxed{0}.

\]

3. \(z=6,\lambda=2\):

\[

\hateta_R=rac{6}{1+2}=oxed{2}.

\]

### (d) Concept check [1]

LASSO's \(L_1\) penalty can set coefficients exactly to zero, so it can perform feature selection. Ridge's \(L_2\) penalty generally shrinks coefficients toward zero without making them exactly zero.

---

# Solutions — Practice Paper 05

## Q1. KKT Conditions with Multiple Inequality Constraints [10]

### (a) Form the Lagrangian [2]

Write the first two inequalities as

\[

g_1(x,y)=x+y-5\le0,\q\quad
g_2(x,y)=x-2.5\le0.

\]

The non-negativity conditions are (-xle0) and (-yle0).

For the optimum found below, (x,y>0), so their multipliers are zero. The Lagrangian for the first two constraints is

\[

L=(x-4)^2+(y-3)^2
+\lambda_1(x+y-5)+\lambda_2(x-2.5).

\]

### (b) Solve using KKT [5]

The optimum is at the intersection of the two active boundaries:

\[

x+y=5,\q\quad x=2.5.

\]

Thus

\[

oxed{x^*=2.5,\quad y^*=2.5}.

\]

**Stationarity:** Differentiate the Lagrangian with respect to both decision variables and set the first derivatives to zero:

\[

rac{\partial L}{\partial x}=2(x-4)+\lambda_1+\lambda_2=0,

\]
\[

rac{\partial L}{\partial y}=2(y-3)+\lambda_1=0.

\]

Substitute (x=y=2.5):

\[

-3+\lambda_1+\lambda_2=0,
\q\quad -1+\lambda_1=0.

\]

Therefore,

\[

oxed{\lambda_1=1,\quad\lambda_2=2}.

\]

**Primal feasibility:**

\[

2.5+2.5=5\le5,\quad 2.5\le2.5,\quad x,y\ge0.

\]

**Dual feasibility:** \(\lambda_1=1\ge0\) and \(\lambda_2=2\ge0\).

**Complementary slackness:**

\[

\lambda_1(x+y-5)=1(0)=0,

\]
\[

\lambda_2(x-2.5)=2(0)=0.

\]

All KKT conditions hold.

The objective value is

\[

f(2.5,2.5)=(-1.5)^2+(-0.5)^2
=2.25+0.25=oxed{2.5}.

\]

### (c) Active constraints [2]

Both constraints (x+yle5) and (xle2.5) are binding. In general, a binding constraint can have a zero multiplier: binding means its slack is zero, while complementary slackness only requires the product of multiplier and slack to be zero. It does not force the multiplier to be positive.

### (d) Convexity conclusion [1]

The objective is strictly convex because its Hessian is

\[

H=egin{bmatrix}2&0\0&2\end{bmatrix}\succ0.

\]

The feasible region is an intersection of half-spaces and non-negativity constraints, so it is convex. For this convex problem, a point satisfying KKT is a global minimum; strict convexity makes the minimiser unique.

---

## Q2. Integer Programming — Branch and Bound [10]

### (a) LP relaxation [3]

Ignore the integer restrictions and solve

\[

2x_1+x_2=8,\q\quad x_1+2x_2=8.

\]

Subtracting gives \(x_1=x_2\), so

\[

3x_1=8\Rightarrow
x_1=x_2=rac83\approx2.667.

\]

The relaxed objective value is

\[
Z_{LP}=5\left(rac83ight)+4\left(rac83ight)
=9\left(rac83ight)=oxed{24}.
\]

This solution is fractional, so it is not integer-feasible.

### (b) Branch [2]

Branch on \(x_1=8/3\):

- Branch 1: \(x_1lelfloor8/3floor=2\).
- Branch 2: \(x_1gelceil8/3ceil=3\).

### (c) Solve the branches [3]

**Branch 1: \(x_1\le2\).** Since the objective has positive coefficients, test the largest feasible \(x_1\), namely 2. The constraints give

\[

2(2)+x_2\le8\Rightarrow x_2\le4,

\]
\[

2+2x_2\le8\Rightarrow x_2\le3.

\]

Thus \(x_2=3\) is the largest feasible integer value. The branch solution is

\[

\(x_1,x_2\)=(2,3),\q\quad Z=5(2)+4(3)=oxed{22}.

\]

**Branch 2: \(x_1\ge3\).** Test the smallest feasible integer \(x_1=3\), since increasing \(x_1\) consumes more of both resources. The constraints give

\[

6+x_2\le8\Rightarrow x_2\le2,

\]
\[

3+2x_2\le8\Rightarrow x_2\le2.5.

\]

Hence the largest feasible integer value is \(x_2=2\). The branch solution is

\[

\(x_1,x_2\)=(3,2),\q\quad Z=5(3)+4(2)=oxed{23}.

\]

### (d) Incumbent and pruning [2]

The best integer-feasible solution is

\[

oxed{\(x_1^*,x_2^*\)=(3,2),\quad Z^*=23}.

\]

For maximisation, an LP-relaxation value is an upper bound on the best integer value in that branch. Prune a branch when its upper bound is less than or equal to the current incumbent (or when it is infeasible). Here the two branch optima are integer-feasible, with values 22 and 23; the incumbent is 23.

---

## Q3. Convexity, Convex Sets and QCQP [10]

### (a) Convex function test [3]

For

\[

f(x,y)=x^2-4y^2,

\]

the Hessian is

\[

H=egin{bmatrix}2&0\0&-8\end{bmatrix}.

\]

Its eigenvalues are (2) and (-8), with mixed signs. Therefore the Hessian is indefinite, and the function is **neither convex nor concave** (it has a saddle shape).

### (b) Convex sets [3]

1. (S_1={(x,y):x^2+y^2le25}): **Convex.** It is the filled disk of radius 5; the line segment between any two points in the disk remains inside it.
2. (S_2={(x,y):x^2+y^2ge25}): **Non-convex.** It is the exterior of the disk including the boundary; two opposite points on the circle can have a midpoint at the origin, which is not in the set.
3. (S_3={(x,y):yge x^2, x+yle2}): **Convex.** \(y\ge x^2\) is the epigraph of the convex function \(x^2\), and (x+yle2) is a half-space. The intersection of convex sets is convex.

### (c) QCQP recognition [2]

The objective \(x^2+2y^2\) is quadratic and both constraints include quadratic or linear expressions, so this is a quadratically constrained quadratic programme (QCQP).

The objective Hessian is

\[

H=egin{bmatrix}2&0\0&4\end{bmatrix}\succ0,

\]

so the objective is strictly convex.

- \(x^2+y^2\le9\) is a filled disk, hence convex.
- (x+yle3) is a half-space, hence convex.

The feasible region, their intersection, is convex.

### (d) Local versus global [2]

If the objective is convex and the feasible region is convex, every local minimum is a global minimum. An indefinite Hessian has both positive and negative curvature directions, so it cannot establish convexity; the function is neither convex nor concave in this example.

---

## Q4. Integrated LP Duality, Sensitivity and Optimality Concepts [10]

### (a) Shadow-price interpretation [3]

The shadow prices are \(y_1^*=2\) and \(y_2^*=1\).

For a small RHS change, assuming the current optimal basis remains valid,

\[

\Delta Z\approx y^T\Delta b.

\]

1. First resource increases by 0.5:

\[

\Delta Z\approx2(0.5)=oxed{1}.

\]

The optimal profit is estimated to increase by 1 objective unit.

2. Second resource increases by 1:

\[

\Delta Z\approx1(1)=oxed{1}.

\]

3. The extra second resource costs ₹1.2 per unit but is worth only 1 objective unit per unit. **Do not purchase it**; the cost exceeds the marginal value by ₹0.2 per unit. This assumes the objective and cost are expressed in the same units.

### (b) Reduced cost [2]

\[
ar c_j=c_j-\(y^*\)^Ta_j
=1-\left[2(1)+1(1)ight]
=1-3=oxed{-2}.
\]

The reduced cost is negative. For a maximisation problem, this proposed activity does not improve the objective at the current basis, so it should not enter the solution.

### (c) Weak duality [2]

For any primal-feasible solution to a maximisation LP and any dual-feasible solution to its minimisation dual,

\[

oxed{Z_{	ext{primal}}\le W_{	ext{dual}}}.

\]

Thus every feasible dual objective value is an upper bound on every feasible primal objective value. If feasible primal and dual solutions have equal objective values, both are optimal (strong duality).

### (d) LP status diagnosis [3]

1. **Infeasible:** (xle1) and (xge3) cannot both hold.
2. **Unbounded:** (x) can increase without limit while remaining feasible, so the maximisation objective has no finite upper bound.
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
- Built \(X^TX\) and \(X^Ty\) with consistent matrix dimensions.
- Projected only after taking the unconstrained gradient step.
- Eliminated basic variables before calculating the reduced gradient.
- Calculated \(x^Ts\), divided by (n), then multiplied by \(\sigma\).
- Used the correct LASSO and Ridge formulas for the stated simplified setting.
- Checked all four KKT conditions, including multiplier signs.
- Used an LP bound and incumbent correctly in Branch and Bound.
- Distinguished a filled disk from the non-convex exterior of a disk.
