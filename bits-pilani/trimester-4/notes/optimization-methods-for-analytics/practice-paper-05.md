# Practice Paper 05 — Full-Syllabus Application

## BITS Pilani — Optimization Methods for Analytics (MDS DF412)

| Field | Value |
|---|---|
| Maximum marks | 40 |
| Duration | 2 hours |
| Questions | 4 compulsory questions, 10 marks each |
| Coverage | Weeks 1–12, with emphasis on KKT, convexity, integer optimisation and integrated interpretation |
| Calculator | Basic scientific calculator |
| Instructions | Show all working. Round non-exact answers to 3 decimal places. |

**How to use:** Treat this as a fresh mock examination. Do not consult the solutions until you have attempted all four questions. Worked answers are in [Practice Papers 04–05 — Solutions](practice-papers-04-05-solutions.md).

---

## Q1. KKT Conditions with Multiple Inequality Constraints [10]

Consider the convex optimisation problem

$$
\min f(x, y) = (x - 4)^2 + (y - 3)^2
$$

subject to

$$
x + y \le 5, \qquad x \le 2.5, \qquad x \ge 0, \quad y \ge 0.
$$

Use the convention $g_i(x, y) \le 0$ and $L = f + \sum_i \lambda_i g_i$, with $\lambda_i \ge 0$.

### (a) Form the Lagrangian [2]
Write the inequality constraints in $g_i \le 0$ form and construct the Lagrangian. Include the non-negativity constraints in your feasibility checks.

### (b) Solve using KKT [5]
Find the optimum $(x^{\ast}, y^{\ast})$ and the multipliers for the first two constraints. Show:
- Stationarity (first-order partial derivatives of the Lagrangian set to zero).
- Primal feasibility.
- Dual feasibility.
- Complementary slackness.

### (c) Interpret the active constraints [2]
Identify which of the first two constraints bind. Explain why a binding constraint can, in general, have a zero multiplier.

### (d) Convexity conclusion [1]
Explain why a point satisfying KKT is a global minimum for this problem.

---

## Q2. Integer Programming — Branch and Bound [10]

Solve the integer programme:

$$
\max Z = 5x_1 + 4x_2
$$

subject to

$$
2x_1 + x_2 \le 8, \qquad x_1 + 2x_2 \le 8, \qquad x_1, x_2 \ge 0,
$$

where $x_1, x_2$ must be integers.

### (a) LP relaxation [3]
Ignore integrality, solve the intersection of the two resource constraints, and calculate the LP-relaxation objective value.

### (b) Branch [2]
Branch on the fractional value of $x_1$ using the floor and ceiling constraints.

### (c) Solve the branches [3]
For each branch, find its best feasible integer solution and objective value. Show how the constraints limit the other variable.

### (d) Incumbent and pruning [2]
Identify the best integer solution (incumbent). State the maximisation pruning rule and explain why the LP relaxation provides an upper bound.

---

## Q3. Convexity, Convex Sets and QCQP [10]

### (a) Convex function test [3]
For

$$
f(x, y) = x^2 - 4y^2,
$$

construct the Hessian and use its definiteness to decide whether the function is convex, concave, or neither.

### (b) Convex sets [3]
Classify each set as convex or non-convex, giving a brief reason:

1. $S_1 = \{(x, y) : x^2 + y^2 \le 25\}$.
2. $S_2 = \{(x, y) : x^2 + y^2 \ge 25\}$.
3. $S_3 = \{(x, y) : y \ge x^2, \quad x + y \le 2\}$.

### (c) QCQP recognition [2]
Consider minimising $x^2 + 2y^2$ subject to $x^2 + y^2 \le 9$ and $x + y \le 3$.
1. Explain why this is a QCQP.
2. State whether its objective is convex and whether each feasible constraint defines a convex set.

### (d) Local versus global [2]
State the condition under which a local minimum is guaranteed to be global in convex optimisation. Explain why an indefinite Hessian prevents you from claiming convexity.

---

## Q4. Integrated LP Duality, Sensitivity and Optimality Concepts [10]

A maximisation LP has an optimal dual solution $y^* = (2, 1)^T$. The two resource constraints have right-hand sides $b = (8, 8)^T$. A proposed new activity has profit coefficient $c_j = 1$ and resource-use column $a_j = (1, 1)^T$.

### (a) Shadow-price interpretation [3]
Assuming the current optimal basis remains valid:
1. Estimate the change in optimal profit if the first resource increases by 0.5 unit.
2. Estimate the change in optimal profit if the second resource increases by 1 unit.
3. If the extra unit of the second resource costs ₹1.2, should it be purchased?

### (b) Reduced cost [2]
For a maximisation problem, use

$$
\bar{c}_j = c_j - (y^*)^T a_j
$$

to calculate the new activity's reduced cost. Interpret the sign.

### (c) Weak duality [2]
State weak duality for a primal maximisation LP and its dual minimisation LP. What does it tell us about any feasible primal and dual objective values?

### (d) LP status diagnosis [3]
Identify the correct status for each situation and give a one-line reason:

1. Constraints $x \le 1$ and $x \ge 3$ must both hold.
2. Maximise $x$ subject only to $x \ge 0$.
3. A feasible LP has two distinct optimal corner points with the same objective value.

---

**End of Practice Paper 05.**
