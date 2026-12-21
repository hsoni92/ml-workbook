# Sample Question Paper

## BITS Digital Comprehensive Examination — Model Question Paper

| Field | Value |
|-------|-------|
| Course Title | Optimization Methods for Analytics |
| Nature of Exam | Closed Book (No Internet) |
| Total Marks | 100 |
| Duration | 2.5 Hours |
| Scope | Weeks 1-4: formulation and feasibility, LP and simplex, duality and sensitivity, unconstrained optimization |

Covers Weeks 1-4; attempt it under timed conditions (2.5 hours) with the answers covered, formulate first, check feasibility before optimising, show every step, and only then compare with the solution.

### Note to Students

1. Please follow all the Instructions to Candidates given on the cover page of the answer book.
2. Read each question carefully and write to-the-point answer.
3. All parts of a question should be answered consecutively. Each answer should start from a fresh page.
4. Assumptions made if any, should be stated clearly at the beginning of your answer.
5. Show all the calculations/derivations in fair and box/highlight the final answer.
6. Non-programmable calculators are allowed. Fractions may be left exact (for example $4/3$) or rounded to 2 decimals.

---

## Q.1

### Q.1.1 — Campus Transport: Formulation and Feasibility (10 Marks)

A university must transport $420$ students to a convention. It can hire large buses (60 seats, rent INR $9{,}000$ each) and small buses (35 seats, rent INR $5{,}000$ each). Only $10$ drivers are available (one per bus), at most $6$ large buses and at most $8$ small buses can be hired. Management wants the cheapest hiring plan that seats everybody.

- a. Define the decision variables and formulate the complete LP (objective and all constraints, in INR thousand). (4 marks)
- b. Test whether each plan $(x_1, x_2)$ = (large, small) is feasible, and give its cost if feasible: $(5,5)$, $(6,2)$, $(4,5)$, $(7,3)$. (2 marks)
- c. Find all corner points of the feasible region and identify the optimal LP solution. (3 marks)
- d. Can the LP optimum be implemented as is? Give the best whole-number plan and comment on rounding. (1 mark)

#### Answer

**(a) Formulation.** Let $x_1$ = number of large buses hired, $x_2$ = number of small buses hired (decisions; seats, costs, drivers are parameters).

$\min Z = 9x_1 + 5x_2 \quad (\text{INR thousand})$

subject to

| Constraint | Math | Meaning |
|------------|------|---------|
| Seating | $60x_1 + 35x_2 \ge 420$ | Everyone gets a seat |
| Drivers | $x_1 + x_2 \le 10$ | One driver per bus |
| Fleet limits | $x_1 \le 6$, $x_2 \le 8$ | Availability |
| Non-negativity | $x_1, x_2 \ge 0$ | Cannot hire negative buses |

**(b) Feasibility tests.**

| Plan | Seats | Drivers | Fleet | Verdict | Cost |
|------|-------|---------|-------|---------|------|
| $(5,5)$ | $475 \ge 420$ | $10 \le 10$ | ok | Feasible | $45 + 25 = 70$ |
| $(6,2)$ | $430 \ge 420$ | $8 \le 10$ | ok | Feasible | $54 + 10 = 64$ |
| $(4,5)$ | $415 < 420$ | $9$ | ok | Infeasible (5 students stranded) | - |
| $(7,3)$ | $525$ | $10$ | $7 > 6$ | Infeasible (fleet limit) | - |

One violated constraint is enough to make a plan infeasible, even when its cost looks attractive.

**(c) Corner points.** The optimum of an LP sits at a corner, so intersect the boundary lines pairwise and keep only the points that satisfy every constraint.

- Seating $\cap$ drivers (substitute $x_2 = 10 - x_1$ to get one unknown): $60x_1 + 35(10 - x_1) = 420 \Rightarrow 25x_1 = 70 \Rightarrow x_1 = 2.8$, $x_2 = 7.2$. Cost $= 25.2 + 36 = 61.2$.
- Seating $\cap$ $x_1 = 6$ (fix $x_1$ and solve for $x_2$): $360 + 35x_2 = 420 \Rightarrow x_2 = 12/7 \approx 1.714$. Cost $= 54 + 60/7 \approx 62.57$.
- Drivers $\cap$ $x_1 = 6$: $x_2 = 4$. Cost $= 54 + 20 = 74$.
- The axes and $x_2 = 8$ give no feasible corners, so I discard them (for example $x_2 = 8$ on the seating line gives $x_1 = 7/3$, and then $x_1 + x_2 = 10.33 > 10$).

| Corner $(x_1, x_2)$ | $Z$ (INR thousand) |
|---------------------|--------------------|
| $(2.8, 7.2)$ | $61.2$ (minimum) |
| $(6, 1.714)$ | $62.57$ |
| $(6, 4)$ | $74$ |

By the Fundamental Theorem of LP the optimum is at a corner: $x^* = (2.8, 7.2)$, $Z^* = 61.2$. Seating and drivers are binding; $x_2 \le 8$ has slack $0.8$ and $x_1 \le 6$ has slack $3.2$.

**(d) Implementation.** $2.8$ large and $7.2$ small buses cannot be hired, since buses are indivisible. Naive rounding fails: $(2,7)$ breaks seating ($385$ seats) and $(3,8)$ needs $11$ drivers. Checking the whole-number feasible plans near the LP corner (and by cost) gives $(3,7)$: seats $180 + 245 = 425 \ge 420$, drivers $10$, cost $27 + 35 = 62$. This is above the LP bound $61.2$, as expected, because a restricted problem cannot beat its relaxation. A true integer model needs integer variables (outside LP).

**Pro tip:** Formulation marks are for four things: variables with units, one objective, every constraint with the correct sign (demand-type seating is $\ge$, capacity-type is $\le$), and $x \ge 0$. Always test the given plans against all constraints before touching the objective. If the answer is fractional for an indivisible item, say so and give a feasible whole-number plan.

---

### Q.1.2 — Routing Decision with Binary Variables (6 Marks)

A shipper must send one consignment by exactly one of four routes. The deadline is $25$ days.

| Route | Cost (USD million) | Transit (days) | Status |
|-------|--------------------|----------------|--------|
| R1 Direct strait | 1.10 | 12 | Closed |
| R2 Cape of Good Hope | 1.55 | 27 | Open |
| R3 Rail-sea multimodal | 1.30 | 22 | Open |
| R4 Air-sea | 1.90 | 14 | Open |

- a. Formulate a binary model. (3 marks)
- b. Classify each route as feasible or infeasible and identify the optimal route. (2 marks)
- c. Why is this not an ordinary LP? (1 mark)

#### Answer

**(a)** Let $x_i = 1$ if route $R_i$ is chosen, $0$ otherwise.

$\min Z = 1.10x_1 + 1.55x_2 + 1.30x_3 + 1.90x_4$

subject to $x_1 + x_2 + x_3 + x_4 = 1$ (exactly one route), $12x_1 + 27x_2 + 22x_3 + 14x_4 \le 25$ (deadline), $x_1 = 0$ (strait closed), $x_i \in \{0,1\}$.

**(b)**

| Route | Why | Verdict |
|-------|-----|---------|
| R1 | Cheapest but closed | Infeasible |
| R2 | $27 > 25$ days | Infeasible |
| R3 | $22 \le 25$, open | Feasible, cost $1.30$ |
| R4 | $14 \le 25$, open | Feasible, cost $1.90$ |

Optimal: **R3** at USD $1.30$ million. It is the lowest-cost feasible route; R4 is feasible but not optimal.

**(c)** A route cannot be "40% chosen". The variables are yes/no, so the model is a 0-1 integer program, not a continuous LP.

**Pro tip:** The rule "every optimal solution is feasible, but not every feasible solution is optimal" is tested constantly. Cheapest on paper (R1) is not the answer if it breaks a constraint. Use $= 1$ for "choose exactly one" and $\le$ for "at most".

---

## Q.2

### Q.2.1 — Graphical Solution and Corner Points (8 Marks)

A workshop makes products A and B ($x$ and $y$ units per day). Labour: $2x + y \le 100$ hours. Machine: $x + 2y \le 80$ hours. Demand: $x \le 45$. Profit is INR $40$ per unit of A and INR $30$ per unit of B. Maximize profit.

- a. Is $(45,10)$ feasible? Is $(35,25)$ feasible? (2 marks)
- b. List all corner points of the feasible region with their profits. (3 marks)
- c. State the optimal plan and which constraints are binding, with slack for the others. (2 marks)
- d. Verify optimality by comparing the slope of the profit line with the slopes of the binding constraints. (1 mark)

#### Answer

Model: $\max Z = 40x + 30y$ s.t. $2x + y \le 100$, $x + 2y \le 80$, $x \le 45$, $x, y \ge 0$.

**(a)**
- $(45,10)$: labour $90 + 10 = 100 \le 100$, machine $45 + 20 = 65 \le 80$, $45 \le 45$. **Feasible** (profit $1800 + 300 = 2100$).
- $(35,25)$: labour $95 \le 100$, but machine $35 + 50 = 85 > 80$. **Infeasible**.

**(b)** Corners are intersections of boundary lines inside the region:

| Corner | How found | Profit |
|--------|-----------|--------|
| $(0,0)$ | Origin | $0$ |
| $(45,0)$ | $x = 45$ on the $x$-axis ($y = 0$ on labour would be $x = 50 > 45$, outside) | $1800$ |
| $(45,10)$ | $x = 45$ and labour: $y = 100 - 90$ | $2100$ |
| $(40,20)$ | Labour $\cap$ machine: $2x + y = 100$, $x + 2y = 80 \Rightarrow x = 40$, $y = 20$ | $2200$ |
| $(0,40)$ | Machine on the $y$-axis | $1200$ |

**(c)** Optimum: $(x,y) = (40,20)$, $Z^* = 2200$. Labour: $80 + 20 = 100$ (binding, slack $0$). Machine: $40 + 40 = 80$ (binding, slack $0$). Demand: $x = 40 \le 45$, slack $5$ (non-binding).

**(d)** The profit line $40x + 30y = k$ has slope $-4/3$. Labour has slope $-2$ and machine has slope $-1/2$. Since $-2 < -4/3 < -1/2$, the profit line sits between the two binding lines, so their intersection $(40,20)$ is the last corner it touches.

**Pro tip:** Draw the lines, shade, list every corner, evaluate $Z$ at each. Show the arithmetic for the intersection. Mention the Fundamental Theorem of LP in one line. Do not forget to say which constraint is slack, since that links straight to Week 3 shadow prices of zero.

---

### Q.2.2 — Simplex Method Iterations (14 Marks)

A paint company makes exterior paint ($x_1$) and interior paint ($x_2$), in tonnes per day, with profits INR $5$ and $4$ thousand per tonne. Raw material M1 (24 t/day) is used at 6 and 4 t per tonne of exterior and interior paint; raw material M2 (6 t/day) is used at 1 and 2 t; and market demand limits interior paint to at most $1$ tonne more than exterior paint.

$\max Z = 5x_1 + 4x_2$

$6x_1 + 4x_2 \le 24, \qquad x_1 + 2x_2 \le 6, \qquad -x_1 + x_2 \le 1, \qquad x_1, x_2 \ge 0$

- a. Convert to standard (slack) form and write the initial tableau and basic feasible solution. (3 marks)
- b. Perform Iteration 1: entering variable, minimum ratio test, leaving variable, pivot, new tableau. (4 marks)
- c. Perform Iteration 2 in the same way. (4 marks)
- d. State why the algorithm stops; give the optimal plan, $Z^*$, slacks, and binding resources. (3 marks)

#### Answer

**(a) Standard form.** Add slacks $s_1, s_2, s_3 \ge 0$ (unused M1, unused M2, unused demand room) and write $Z - 5x_1 - 4x_2 = 0$:

$6x_1 + 4x_2 + s_1 = 24$, $x_1 + 2x_2 + s_2 = 6$, $-x_1 + x_2 + s_3 = 1$.

**Initial tableau** (Basis: $s_1, s_2, s_3$; start by producing nothing):

| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | RHS |
|-------|-------|-------|-------|-------|-------|-----|
| $s_1$ | 6 | 4 | 1 | 0 | 0 | 24 |
| $s_2$ | 1 | 2 | 0 | 1 | 0 | 6 |
| $s_3$ | -1 | 1 | 0 | 0 | 1 | 1 |
| $Z$ | -5 | -4 | 0 | 0 | 0 | 0 |

BFS: $x_1 = x_2 = 0$, $s = (24, 6, 1)$, $Z = 0$.

**(b) Iteration 1.** The most negative $Z$-row entry is $-5$ (biggest profit gain per unit), so **$x_1$ enters**. Minimum ratio test (RHS divided by positive column entries, to keep every variable $\ge 0$): $24/6 = 4$, $6/1 = 6$, and row 3 has a negative entry ($-1$) so it gives no ratio. The minimum is $4$, so **$s_1$ leaves**; pivot element $6$.

Row operations (make the pivot $1$ and clear the rest of the $x_1$ column): $R_1 \leftarrow R_1/6$; $R_2 \leftarrow R_2 - R_1$; $R_3 \leftarrow R_3 + R_1$; $R_Z \leftarrow R_Z + 5R_1$.

| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | RHS |
|-------|-------|-------|-------|-------|-------|-----|
| $x_1$ | 1 | 2/3 | 1/6 | 0 | 0 | 4 |
| $s_2$ | 0 | 4/3 | -1/6 | 1 | 0 | 2 |
| $s_3$ | 0 | 5/3 | 1/6 | 0 | 1 | 5 |
| $Z$ | 0 | -2/3 | 5/6 | 0 | 0 | 20 |

Now $x_1 = 4$, $Z = 20$.

**(c) Iteration 2.** The $Z$ row still has $-2/3$, so profit can still rise and **$x_2$ enters**. Ratios (again only positive entries): $4/(2/3) = 6$, $2/(4/3) = 3/2$, $5/(5/3) = 3$. Minimum $3/2$, so **$s_2$ leaves**; pivot $4/3$.

Row operations (same idea, pivot to $1$ and clear the column): $R_2 \leftarrow \tfrac{3}{4}R_2$; $R_1 \leftarrow R_1 - \tfrac{2}{3}R_2$; $R_3 \leftarrow R_3 - \tfrac{5}{3}R_2$; $R_Z \leftarrow R_Z + \tfrac{2}{3}R_2$.

| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | RHS |
|-------|-------|-------|-------|-------|-------|-----|
| $x_1$ | 1 | 0 | 1/4 | -1/2 | 0 | 3 |
| $x_2$ | 0 | 1 | -1/8 | 3/4 | 0 | 3/2 |
| $s_3$ | 0 | 0 | 3/8 | -5/4 | 1 | 5/2 |
| $Z$ | 0 | 0 | 3/4 | 1/2 | 0 | 21 |

**(d)** No negative coefficient remains in the $Z$ row, so the current basis is optimal (no entering variable improves $Z$). Read the RHS:

$x_1^* = 3, \quad x_2^* = 1.5, \quad Z^* = 21 \text{ (INR thousand)}, \quad s_1 = 0,\ s_2 = 0,\ s_3 = 2.5.$

Check: $6(3) + 4(1.5) = 24$, $3 + 3 = 6$, $-3 + 1.5 = -1.5 \le 1$ (slack $2.5$), $Z = 15 + 6 = 21$. M1 and M2 are binding (fully used); the demand-balance limit has $2.5$ unused. (The $Z$-row entries $3/4$ and $1/2$ under $s_1, s_2$ are the shadow prices used in Q.3.2.)

**Pro tip:** Marks are per step, so label entering column, ratio list, leaving row, pivot, and the row operations every time. Ignore non-positive entries in the ratio test (write "-"). Slack columns in the final $Z$ row are free shadow prices. Verify the final $x$ in the original constraints in one line.

---

## Q.3

### Q.3.1 — Formulating and Solving a Dual (8 Marks)

A dietitian chooses units of food F1 (cost INR $3$ per unit; $2$ protein and $1$ fibre units) and F2 (cost INR $2$ per unit; $1$ protein and $2$ fibre units). The diet needs at least $8$ protein and $10$ fibre units. Minimize cost.

- a. Write the primal LP. (2 marks)
- b. Write the dual LP, naming what each dual variable means. (3 marks)
- c. Solve the dual graphically and verify strong duality against the primal optimum. (2 marks)
- d. Give the business reading (the "pharma company" view) of the dual solution. (1 mark)

#### Answer

**(a) Primal.** With $x_1, x_2$ = units of F1, F2:

$\min Z = 3x_1 + 2x_2 \quad \text{s.t. } 2x_1 + x_2 \ge 8,\ x_1 + 2x_2 \ge 10,\ x_1, x_2 \ge 0.$

Here $c = (3,2)^\top$, $b = (8,10)^\top$, $A = \begin{pmatrix} 2 & 1 \\\\ 1 & 2 \end{pmatrix}$.

**(b) Dual.** The primal is $\min c^\top x$, $Ax \ge b$, $x \ge 0$, so the dual is $\max b^\top y$, $A^\top y \le c$, $y \ge 0$. One dual variable per primal constraint: $y_1$ = price per protein unit, $y_2$ = price per fibre unit.

$\max W = 8y_1 + 10y_2 \quad \text{s.t. } 2y_1 + y_2 \le 3,\ y_1 + 2y_2 \le 2,\ y_1, y_2 \ge 0.$

Each dual constraint says the nutrients inside one unit of a food cannot be priced above that food's cost.

**(c)** The dual has two variables, so I solve it graphically by listing its corners and evaluating $W$: $(0,0)$: $W = 0$; $(1.5, 0)$: $W = 12$; $(0, 1)$: $W = 10$; intersection of both constraints: $2y_1 + y_2 = 3$, $y_1 + 2y_2 = 2 \Rightarrow y_1 = 4/3$, $y_2 = 1/3$: $W = 32/3 + 10/3 = 14$. Dual optimum $W^* = 14$.

Now the primal corners, to compare (the feasible region is unbounded, but costs are positive so the minimum is at a corner): $(0,8)$: $16$; $(10,0)$: $30$; $(2,4)$ from $2x_1 + x_2 = 8$, $x_1 + 2x_2 = 10$: $Z = 6 + 8 = 14$. Primal optimum $Z^* = 14 = W^*$, confirming strong duality $c^\top x^* = b^\top y^*$. Complementary slackness also holds: $x_1, x_2 > 0$, so both dual constraints are tight.

**(d)** A pill maker can charge INR $4/3$ per protein unit and INR $1/3$ per fibre unit, earning at most INR $14$, exactly the cost of the cheapest diet. A unit of extra protein requirement raises minimum diet cost by $4/3$ (shadow price).

**Pro tip:** Dual formation is a recipe: direction flips, $A \to A^\top$, $b$ and $c$ swap, constraints become variables. For a min primal with $\ge$ constraints the dual constraints are $\le$. Always finish with "optimal values match" as the check; examiners award the verification mark separately.

---

### Q.3.2 — Shadow Prices, Strong Duality and Procurement (10 Marks)

Use the paint LP of Q.2.2 (final tableau in Q.2.2(c)).

- a. State the shadow prices of M1, M2 and the demand limit from the final tableau. (2 marks)
- b. Write the dual of the paint LP and verify that your shadow prices are dual feasible and give the same objective as the primal. (3 marks)
- c. Use complementary slackness to explain the value of the dual variable of the demand limit. (2 marks)
- d. A supplier offers extra M1 at INR $0.6$ thousand per tonne (up to $4$ t) and extra M2 at INR $0.6$ thousand per tonne (up to $1$ t). Decide for each offer, stating the range over which the shadow price is valid. (3 marks)

#### Answer

**(a)** Shadow prices are the $Z$-row entries under the slack columns: $y_1 = 3/4$ (M1), $y_2 = 1/2$ (M2), $y_3 = 0$ (demand limit).

**(b) Dual.**

$\min W = 24y_1 + 6y_2 + 1y_3 \quad \text{s.t. } 6y_1 + y_2 - y_3 \ge 5,\ 4y_1 + 2y_2 + y_3 \ge 4,\ y \ge 0.$

At $y = (3/4, 1/2, 0)$: constraint 1: $4.5 + 0.5 - 0 = 5 \ge 5$ (tight); constraint 2: $3 + 1 + 0 = 4 \ge 4$ (tight). Dual feasible. Objective: $24(3/4) + 6(1/2) + 0 = 18 + 3 = 21 = Z^*$. By strong duality, both are optimal.

**(c)** The demand limit has slack $s_3 = 2.5 > 0$ at the optimum. Complementary slackness requires $y_3 s_3 = 0$, so $y_3 = 0$: an extra unit of unused demand room adds nothing. M1 and M2 have $s = 0$ and positive prices, consistent with $y_i s_i = 0$.

**(d) Ranging.** A shadow price holds only while the current basis stays feasible, so I check where the RHS stays $\ge 0$. From the $s_1$ column of the final tableau, raising M1 by $\Delta$ changes the RHS to $x_1 = 3 + \Delta/4$, $x_2 = 3/2 - \Delta/8$, $s_3 = 5/2 + 3\Delta/8$. All must stay $\ge 0$: $-20/3 \le \Delta \le 12$, i.e. M1 $\in [52/3, 36] \approx [17.33, 36]$ tonnes. Similarly, the $s_2$ column gives $x_1 = 3 - \Delta/2$, $x_2 = 3/2 + 3\Delta/4$, $s_3 = 5/2 - 5\Delta/4$, so $-2 \le \Delta \le 2$ and M2 $\in [4, 8]$ tonnes. Within these ranges the shadow prices are valid.

- **M1 offer:** $b_1 = 24 \to 28$ is inside $[17.33, 36]$. Profit rises by $4 \times 0.75 = 3$ for a cost of $4 \times 0.6 = 2.4$; net gain $0.6$. **Buy** (price $0.6 <$ shadow price $0.75$). Check: re-solving at $b_1 = 28$ gives $Z = 24$ with $x = (4, 1)$.
- **M2 offer:** $b_2 = 6 \to 7$ is inside $[4, 8]$. Gain $0.5$ per tonne versus cost $0.6$. **Do not buy** (price $0.6 >$ shadow price $0.5$). Check: at $b_2 = 7$, $Z = 21.5$, a rise of only $0.5$.

**Pro tip:** The two lines examiners love: "shadow price = the $Z$-row entry under the slack column" and "buy only if price $<$ shadow price". Quote $c^\top x^* = b^\top y^*$ for the verification and $y_i s_i = 0$ for any question mentioning a slack resource. Add one sentence that the shadow price is valid only within an RHS range.

---

### Q.3.3 — Reduced Cost and Range of Optimality (10 Marks)

Continue with the paint LP and its optimal solution (shadow prices $y = (3/4, 1/2, 0)$).

- a. A new product P3 earns INR $3$ thousand per tonne and uses $(2, 1, 1)$ units of (M1, M2, demand limit). A product P4 earns INR $2$ thousand and uses $(3, 1, 0)$. Compute the reduced cost of each, and decide whether it should enter the plan. State P4's break-even profit. (4 marks)
- b. Find the range of optimality of the exterior-paint profit $c_1$ (currently $5$). What happens at $c_1 = 5.5$ and at $c_1 = 7$? (4 marks)
- c. In one or two lines, distinguish what a shadow price tells a manager from what a reduced cost tells a manager. (2 marks)

#### Answer

**(a)** Reduced cost $\bar c_j = c_j - y^\top a_j$ (profit minus value of the resources consumed, at shadow prices).

- P3: $y^\top a_3 = \tfrac34(2) + \tfrac12(1) + 0(1) = 2$; $\bar c_3 = 3 - 2 = +1 > 0$. The product earns more than its resources are worth, so the current plan is **not** optimal and P3 should **enter**. (Re-solving gives $Z = 24$, $x = (3, 0, 3)$.)
- P4: $y^\top a_4 = \tfrac34(3) + \tfrac12(1) = 2.75$; $\bar c_4 = 2 - 2.75 = -0.75 < 0$. It is $0.75$ short, so P4 stays out (non-basic). Break-even profit: $c_4 = 2.75$ (at $2.75$ it ties; at $3$ it enters, as re-solving confirms).

**(b)** The plan stays optimal while the profit line's slope stays between the slopes of the two binding constraints (M1: $6x_1 + 4x_2$, M2: $x_1 + 2x_2$). With $c_2 = 4$ fixed, $c_1/c_2$ must lie between $1/2$ (M2) and $6/4 = 3/2$ (M1):

$2 \le c_1 \le 6.$

(Likewise $c_2 \in [10/3, 10]$ with $c_1 = 5$.)

- $c_1 = 5.5$: inside $[2, 6]$. The plan $(3, 1.5)$ is unchanged; only the value changes: $Z = 5.5(3) + 4(1.5) = 22.5$. No re-solve needed.
- $c_1 = 7$: outside the range. A new corner wins: $(4, 0)$ with $Z = 28$ (compare $7(3) + 6 = 27$ at the old corner). Must re-optimize.

**(c)** **Shadow price** values a *resource*: how much optimal profit rises per extra unit of a binding resource. **Reduced cost** judges a *product*: how far its unit profit is from paying for the resources it would consume, so whether it deserves a place in the plan.

**Pro tip:** Sign convention for a max problem: $\bar c_j = c_j - y^\top a_j$; negative (like P4 at $-0.75$) means "not competitive, its profit must rise by $|\bar c_j|$ to enter". For range of optimality questions, use the slope-between-binding-constraints argument, state the interval, and say "inside range: same plan, new $Z$; outside: re-solve".

---

## Q.4

### Q.4.1 — FOC, SOC and Global Optimality of a Marketing Budget (12 Marks)

A start-up has revenue $R(x) = 60\sqrt{x}$ and total cost $C(x) = 3x$ (both in INR lakh, with $x$ = marketing spend in INR lakh; financing cost is inside $C$). Profit is $P(x) = R(x) - C(x)$ for $x > 0$.

- a. Apply the first-order condition and interpret it economically. (3 marks)
- b. Apply the second-order condition at the stationary point. (2 marks)
- c. Prove that the stationary point is the global maximum, and give the maximum profit. (3 marks)
- d. For $f(x) = x^3 - 6x^2 + 9x + 2$, find and classify all stationary points and explain why neither is a global optimum. (4 marks)

#### Answer

**(a) FOC.** $P(x) = 60\sqrt{x} - 3x$, $P'(x) = \dfrac{30}{\sqrt{x}} - 3 = 0 \Rightarrow \sqrt{x} = 10 \Rightarrow x^* = 100$ lakh. Economically, $R'(x^*) = 30/10 = 3 = C'(x^*)$: marginal revenue equals marginal cost. For $x < 100$, $P' > 0$ (an extra rupee still pays); for $x > 100$, $P' < 0$.

**(b) SOC.** $P''(x) = -15x^{-3/2}$. At $x^* = 100$: $P'' = -15/1000 = -0.015 < 0$, so $x^* = 100$ is a **local maximum**.

**(c) Global argument (four steps).**
1. FOC: $P'(100) = 0$.
2. SOC: $P''(100) < 0$, local maximum.
3. Concavity: $P''(x) = -15x^{-3/2} < 0$ for every $x > 0$, so $P$ is concave on the whole domain (which is a convex set).
4. For a concave function, every local maximum is a global maximum. Hence $x^* = 100$ is the global optimum.

Maximum profit: $P(100) = 60(10) - 300 = 300$ lakh. Spot check: $P(64) = 288$ and $P(144) = 288$, both lower; $P(0) = 0$.

**(d)** $f'(x) = 3x^2 - 12x + 9 = 3(x-1)(x-3) = 0 \Rightarrow x = 1, 3$. $f''(x) = 6x - 12$.

| Stationary point | $f''$ | Type | $f$ |
|------------------|-------|------|-----|
| $x = 1$ | $-6 < 0$ | Local maximum | $6$ |
| $x = 3$ | $+6 > 0$ | Local minimum | $2$ |

Neither is global: $f(5) = 22 > 6$ and $f(-1) = -14 < 2$, since $f \to \pm\infty$. $f''$ changes sign at $x = 2$, so $f$ is neither convex nor concave and the local-to-global guarantee does not apply.

**Pro tip:** This is the module's signature question: FOC (candidate), SOC (local type), concavity everywhere (global). Skipping step 3 loses marks, since checking a few nearby spends (say $64$ and $144$) only shows the point beats those values, not every $x$. Also remember $P'' = 0$ is inconclusive (like $x^3$ at $0$), and "unconstrained" does not mean "free": costs sit inside $C(x)$.

---

### Q.4.2 — Stationary Points and Hessian Classification (12 Marks)

Consider $f(x,y) = x^3 + y^3 - 3xy$.

- a. Compute the gradient and find all real stationary points. (4 marks)
- b. Compute the Hessian and classify each stationary point. (5 marks)
- c. Is the local minimum also a global minimum? Justify. (3 marks)

#### Answer

**(a)** $\nabla f = (3x^2 - 3y,\ 3y^2 - 3x)$. Setting both to zero: $y = x^2$ and $x = y^2$. Substitute: $x = x^4 \Rightarrow x(x^3 - 1) = 0 \Rightarrow x = 0$ or $x = 1$ (real). Stationary points: $(0,0)$ and $(1,1)$.

**(b)** Hessian:

$H = \begin{pmatrix} 6x & -3 \\\\ -3 & 6y \end{pmatrix}.$

- At $(0,0)$: $H = \begin{pmatrix} 0 & -3 \\\\ -3 & 0 \end{pmatrix}$, $\det H = -9 < 0$ (eigenvalues $\pm 3$), indefinite. **Saddle point**, $f = 0$. (Check: $f(t,t) = 2t^3 - 3t^2 < 0$ for small $t > 0$ while $f(t,-t) = 3t^2 > 0$.)
- At $(1,1)$: $H = \begin{pmatrix} 6 & -3 \\\\ -3 & 6 \end{pmatrix}$, $f_{xx} = 6 > 0$ and $\det H = 36 - 9 = 27 > 0$ (eigenvalues $9, 3$), positive definite. **Local minimum**, $f(1,1) = 1 + 1 - 3 = -1$.

**(c)** **No.** Along $x = y = -t$: $f = -2t^3 - 3t^2 \to -\infty$ as $t \to \infty$, so $f$ is unbounded below and has no global minimum. Also $f_{xx} = 6x = -6t < 0$ at $(-t,-t)$ for $t > 0$, so the Hessian is not positive semidefinite there, $f$ is not convex on $\mathbb{R}^2$, and a local minimum carries no global guarantee.

**Pro tip:** Procedure: gradient $= 0$, Hessian at each point, then test (2-variable): $\det H > 0$ and $f_{xx} > 0$ means min; $\det H > 0$ and $f_{xx} < 0$ means max; $\det H < 0$ means saddle; $\det H = 0$ is inconclusive. The multivariable analogue of the $x^3$ inflection example is a saddle. Local does not mean global unless the function is convex everywhere.

---

### Q.4.3 — Convexity, Unique Minimizer and Concept Check (10 Marks)

A cost function is $g(x,y) = 2x^2 + 3y^2 + 2xy - 10x - 14y$.

- a. Show that $g$ is convex (Hessian test). (3 marks)
- b. Find the global minimizer and minimum value. (3 marks)
- c. State true or false with a one-line justification: (i) every point satisfying the FOC is a minimum; (ii) maximizing a concave profit function, any local maximum is global; (iii) $P''(x^*) = 0$ at a stationary point proves an inflection; (iv) an unconstrained model means resources are unlimited. (4 marks, 1 each)

#### Answer

**(a)** $\nabla g = (4x + 2y - 10,\ 6y + 2x - 14)$, $H = \begin{pmatrix} 4 & 2 \\\\ 2 & 6 \end{pmatrix}$, constant. Leading minors: $4 > 0$, $\det H = 24 - 4 = 20 > 0$. $H$ is positive definite (eigenvalues $5 \pm \sqrt{5} > 0$), so $g$ is **strictly convex** on $\mathbb{R}^2$.

**(b)** Solve $4x + 2y = 10$ and $2x + 6y = 14$. From the first, $y = 5 - 2x$; substitute: $2x + 30 - 12x = 14 \Rightarrow x = 1.6$, $y = 1.8$. By strict convexity this stationary point is the **unique global minimizer**:

$g(1.6, 1.8) = 5.12 + 9.72 + 5.76 - 16 - 25.2 = -20.6.$

**(c)**
- (i) **False.** FOC only finds candidates (min, max, or saddle/inflection, such as $x^3$ at $0$).
- (ii) **True.** For a concave function on a convex set, every local maximum is a global maximum.
- (iii) **False.** $P'' = 0$ is inconclusive; need higher derivatives or sign change of $P'$ ($x^4$ has $f'' = 0$ at $0$ yet is a minimum).
- (iv) **False.** Costs of resources (spend, interest) sit inside $C(x)$; the trade-off is priced, not removed.

**Pro tip:** For a quadratic, one line proves everything: constant Hessian positive definite means a single bowl, so FOC solves it exactly and the answer is global. Quote the pairing "minimize convex, maximize concave" and be ready to produce the $x^3$ counterexample for any "FOC is enough" statement.

---

## Likelihood map

| Topic | Why likely in the comprehensive exam |
|-------|--------------------------------------|
| Formulating an LP (variables, objective, $\le$/$\ge$/$=$ constraints, $x \ge 0$) | The bus, Softa Sofa and production examples recur in the Week 1 and 2 self-checks; formulation is the cheapest way to award method marks |
| Feasibility versus optimality (test a plan, binary routing) | The Hormuz routes and the "$(50,20)$ infeasible" plan test are direct self-check items; "every optimal is feasible, not every feasible is optimal" is a classic one-liner |
| Graphical method and corner points | Fundamental Theorem of LP and $(40,20)$ corner evaluation are standard Week 2 numericals and need no calculator-heavy work |
| Simplex iterations (entering, ratio test, pivot, stop rule) | Himalayan Orchards tableaux are the model worked example; examiners can change the numbers and mark each step |
| Dual formulation (max and min primal) | Pure mechanical recipe from Week 3 (transpose $A$, swap $b$ and $c$); easy to set, easy to mark |
| Shadow prices, strong duality, complementary slackness | The garment cotton example (INR $12$) and $c^\top x^* = b^\top y^*$ link tableau, dual and managerial interpretation in one question |
| Reduced cost and range of optimality | Premium Soda ($20$ versus $24$) and the Regular Soda $20 \to 26$ range are explicit self-check items; good for short numericals |
| FOC and SOC for single-variable profit | Marketing budget at INR $75$ lakh, three start-ups and $x^3$ appear in nearly every Week 4 summary; high chance of a calculus-plus-interpretation question |
| Global optimality via concavity (four-step argument) | Stated as the module's capstone; direct "prove this is global" prompt |
| Hessian classification (two variables) | Natural extension of SOC and the standard exam way to test saddle versus min/max, even though class examples are single-variable |
| Convexity and true/false concept checks | Cheap to set, cover common misconceptions (FOC sufficiency, unconstrained means free, $P''=0$) |
