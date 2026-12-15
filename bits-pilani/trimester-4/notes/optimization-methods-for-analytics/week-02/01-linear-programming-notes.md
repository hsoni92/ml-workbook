# Week 2: Linear Programming

## Where this fits

Week 1 gave the vocabulary of optimization (decision variables, objective, constraints, parameters, feasible, optimal) and showed models of many shapes. This week fixes one shape: the linear program (LP), where the objective and every constraint are straight-line relationships in the variables. That restriction is what lets us solve problems completely, and it leads to two methods. For two variables we can draw the problem and read the answer from a corner of a picture. For more variables, the simplex method does the same corner-hunting with algebra. Week 3 will then ask what the solution of an LP tells us beyond the optimum itself: what each resource is worth, and what happens when the inputs change.

## What you will learn

- State what makes a problem a linear program and name its six building blocks.
- Turn a business description into the standard form that a solver reads.
- Draw a feasible region, test whether a plan is feasible, and find its corner points.
- Use the Fundamental Theorem of Linear Programming to find the optimum from the corners.
- Run the simplex method by hand: slack variables, entering and leaving variables, pivot, stopping rule.
- Read a final tableau and see which resources are binding.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Linear program (LP) | Optimize a linear objective under linear constraints | Minimize bus rental cost |
| Linear | Each variable appears only multiplied by a constant and added up; no squares, products or ratios of variables | $50x_1 + 40x_2$ |
| Standard form | The fixed written layout a solver accepts: variables, objective, constraints, non-negativity | The school bus model |
| Feasible region | All points that satisfy every constraint | The shaded polygon |
| Corner (extreme) point | A feasible point where two constraint boundaries meet | $(40, 20)$ |
| Binding constraint | A constraint met with equality at the solution; the resource is fully used | Machine hours at the optimum |
| Slack variable | The unused amount of a resource in a $\le$ constraint | Unused labour hours $s_1$ |
| Basic variable | A variable currently allowed to be nonzero in a tableau | Slacks at the start |
| Tableau | A table holding the equations and objective row used by simplex | Three tableaux below |
| Pivot | One simplex step: swap one variable into the basis and one out | Entering $x_2$, leaving $s_2$ |

## Part 1: What a linear program is

### The running example: a school excursion

Four hundred students need transport. The company offers large buses (50 seats) and small buses (40 seats), has at most 10 large and 8 small buses, and only nine drivers, so at most nine buses can run. How many of each should the school hire to minimize rental cost? Trying all combinations by hand is slow and unreliable; a model handles it directly.

Linear programming is one of the most widely used techniques in decision science. It finds the best decision when resources are limited: one objective (minimize cost, maximize profit) under a set of operating constraints, with every relationship linear. Linearity keeps the problem mathematically tractable, which is why it can be solved exactly and quickly, including for very large problems in airline scheduling, manufacturing, supply chains, finance and healthcare.

The six building blocks are the ones from Week 1, now in LP setting:

| Block | Role | Bus problem |
| --- | --- | --- |
| Decision variables | The choices | $x_1$ large buses, $x_2$ small buses |
| Objective function | The goal | Minimize total rental cost |
| Constraints | The limits | Seats, drivers, fleet |
| Parameters | The given numbers | 50 and 40 seats, 400 students, 9 drivers |
| Feasible region | Every plan that satisfies all constraints | All $(x_1, x_2)$ that fit |
| Optimal solution | The best plan in that region | Least-cost plan |

"Linear" describes the mathematics in the variables. You only get a linear model if you write every relationship as a straight line; the real world is not required to behave that way.

### Standard form

Software cannot read a business statement, so each decision and rule is written mathematically in a fixed order: variables, objective, constraints.

1. Decision variables: $x_1$ = number of large buses, $x_2$ = number of small buses.
2. Objective: $\min Z = C_L x_1 + C_B x_2$, where $C_L$ and $C_B$ are the rental costs per large and small bus. Each bus type contributes its cost times the number hired.
3. Constraints:

| Rule | Mathematics | Reading |
| --- | --- | --- |
| Seating | $50x_1 + 40x_2 \ge 400$ | Seats supplied must cover 400 students |
| Drivers | $x_1 + x_2 \le 9$ | At most nine buses can run |
| Availability | $x_1 \le 10,\ x_2 \le 8$ | Fleet limits |
| Non-negativity | $x_1, x_2 \ge 0$ | A negative bus is meaningless |

A complete LP always includes the non-negativity restriction. This layout is the input to Excel Solver, LINGO or a Python library.

To see the model work, take illustrative rental costs (not given in the course) $C_L = \$500$ and $C_B = \$350$. The feasible region has three corners: $(8, 0)$, where 8 large buses seat exactly 400; $(9, 0)$; and $(4, 5)$, where the driver line meets the seating line (solve $x_1 + x_2 = 9$ and $50x_1 + 40x_2 = 400$: substituting $x_2 = 9 - x_1$ gives $10x_1 + 360 = 400$, so $x_1 = 4$, $x_2 = 5$). Costs: $(8,0)$: $4000$; $(9,0)$: $4500$; $(4,5)$: $2000 + 1750 = 3750$. The cheapest plan is 4 large and 5 small buses. You will recognize the comparison of corners below as the main idea of the week.

Standard form tells us what the problem is. The next two parts show how to find its best plan, first by drawing it.

## Part 2: The graphical method (two variables)

### The feasible region

A new example, because it draws more cleanly. A factory makes $x$ units of Product A and $y$ units of Product B. Product A takes 2 labour hours and 1 machine hour; Product B takes 1 labour hour and 2 machine hours. There are 100 labour hours and 80 machine hours. The constraints are

$$2x + y \le 100 \ (\text{labour}),\qquad x + 2y \le 80 \ (\text{machine}),\qquad x, y \ge 0.$$

Because both use $\le$, feasible points lie on or below each line and in the quadrant where both variables are nonnegative. The shaded area is every plan the factory can run. To test a particular plan, substitute it into every constraint; one violation makes it infeasible, however profitable it looks.

| Plan $(x, y)$ | Labour used | Machine used | Verdict |
| --- | --- | --- | --- |
| (20, 20) | $40+20 = 60 \le 100$ | $20+40 = 60 \le 80$ | Feasible |
| (40, 20) | $80+20 = 100 \le 100$ | $40+40 = 80 \le 80$ | Feasible, a corner |
| (10, 30) | $20+30 = 50 \le 100$ | $10+60 = 70 \le 80$ | Feasible |
| (50, 20) | $100+20 = 120 > 100$ | $50+40 = 90 > 80$ | Infeasible |

The region holds infinitely many feasible plans, so we cannot check each one. The next idea removes that problem.

### The Fundamental Theorem of Linear Programming

If an optimal solution to an LP exists, it occurs at one or more corner points (extreme points) of the feasible region. Corners are where two constraint boundaries meet, or where a constraint meets an axis. Picture sliding a line of constant profit across the polygon: the last point it touches is a corner. So we only compare corners.

| Corner | How it is found | Coordinates |
| --- | --- | --- |
| O | Origin: produce nothing | $(0, 0)$ |
| A | Labour line meets the $x$-axis: $y = 0$, $2x = 100$ | $(50, 0)$ |
| C | Machine line meets the $y$-axis: $x = 0$, $2y = 80$ | $(0, 40)$ |
| B | Both constraints at once: $2x + y = 100$, $x + 2y = 80$ | $(40, 20)$ |

For B: from $2x + y = 100$, $y = 100 - 2x$; substituting gives $x + 200 - 4x = 80$, so $x = 40$ and $y = 20$.

The course reports that B gives the maximum profit of \$2,600, with both resources fully used. The profit per unit is not stated, so here is an illustration consistent with that figure: if A earns \$50 and B earns \$30, the objective is $Z = 50x + 30y$, and the corners give $O$: 0, $A$: 2500, $C$: 900, $B$: $2000 + 600 = 2600$. B wins.

```mermaid
flowchart TD
  F["Draw the constraints"] --> R["Find the corners"]
  R --> E["Evaluate the objective at each corner"]
  E --> O["Pick the best corner"]
```

The graph only works for two variables; add a third product and the region cannot be drawn. The corner principle, though, carries over unchanged to any number of variables. Simplex exploits it algebraically.

## Part 3: The simplex method (many variables)

### The idea

Simplex starts at a feasible corner, then moves to a neighbouring corner with a better objective value, and repeats until no neighbour is better. At that point the current corner is optimal. Each move involves two choices: which variable to increase (the entering variable), and which basic variable has to drop to zero to keep the plan feasible (the leaving variable).

### The model: Himalayan Orchards

A firm makes bottled juice ($x_1$, profit ₹1 per unit) and canned apples ($x_2$, profit ₹2 per unit):

$$\max Z = x_1 + 2x_2$$

$$3x_1 + 2x_2 \le 12 \ (\text{labour}),\quad x_1 + 2.3x_2 \le 6.9 \ (\text{machine}),\quad x_1 + 1.4x_2 \le 4.9 \ (\text{material}),\quad x_1, x_2 \ge 0.$$

### Slack variables

Simplex needs equalities. A slack variable is the unused part of a resource: if 12 labour hours are available and 10 are used, the slack is 2. Add one slack to each $\le$ constraint:

$$3x_1 + 2x_2 + s_1 = 12,\qquad x_1 + 2.3x_2 + s_2 = 6.9,\qquad x_1 + 1.4x_2 + s_3 = 4.9.$$

The objective is written as $Z - x_1 - 2x_2 = 0$. At the start nothing is produced, so every resource is unused: $s_1 = 12$, $s_2 = 6.9$, $s_3 = 4.9$. The slacks therefore form the first basis (the set of variables allowed to be nonzero), and this starting point is feasible. At the end, a slack of zero means that resource is completely used (binding); a positive slack means spare capacity.

### The tableau and the three rules

The tableau lists each constraint row, the right-hand-side (RHS) resource limits, and the objective row. The rules for a maximization problem:

| Step | Rule |
| --- | --- |
| Entering variable | The most negative coefficient in the $Z$ row (raising that variable raises profit most per unit) |
| Leaving variable | Minimum ratio test: RHS divided by the positive entries of the entering column; the smallest ratio picks the row |
| Pivot | Divide the pivot row by the pivot element; use row operations to make the rest of that column zero |
| Stop | No negative coefficient remains in the $Z$ row |

The minimum ratio test keeps the plan feasible: it finds the resource that runs out first as the entering variable grows.

### Iteration by iteration

**Initial tableau** (nothing produced, $Z = 0$):

| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | RHS |
| --- | --- | --- | --- | --- | --- | --- |
| $s_1$ | 3 | 2 | 1 | 0 | 0 | 12 |
| $s_2$ | 1 | 2.3 | 0 | 1 | 0 | 6.9 |
| $s_3$ | 1 | 1.4 | 0 | 0 | 1 | 4.9 |
| $Z$ | -1 | -2 | 0 | 0 | 0 | 0 |

The most negative entry is $-2$, so $x_2$ enters. Ratios: $12/2 = 6$, $6.9/2.3 = 3$, $4.9/1.4 = 3.5$. The smallest is 3 in the $s_2$ row, so $s_2$ leaves and the pivot element is 2.3.

**After pivot 1.** Divide the $s_2$ row by 2.3, then clear the $x_2$ column in the other rows:

| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | RHS |
| --- | --- | --- | --- | --- | --- | --- |
| $s_1$ | 2.1304 | 0 | 1 | -0.8696 | 0 | 6.0 |
| $x_2$ | 0.4348 | 1 | 0 | 0.4348 | 0 | 3.0 |
| $s_3$ | 0.3913 | 0 | 0 | -0.6087 | 1 | 0.7 |
| $Z$ | -0.1304 | 0 | 0 | 0.8696 | 0 | 6.0 |

Now $x_2 = 3$ and $Z = 6$. The $x_1$ coefficient is still negative ($-0.1304$), so the solution is not optimal and $x_1$ enters. Ratios: $6/2.1304 = 2.816$, $3/0.4348 = 6.900$, $0.7/0.3913 = 1.789$. The smallest is in the $s_3$ row, so $s_3$ leaves; the pivot is 0.3913.

**Final tableau:**

| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | RHS |
| --- | --- | --- | --- | --- | --- | --- |
| $s_1$ | 0 | 0 | 1 | 2.44 | -5.44 | 2.19 |
| $x_2$ | 0 | 1 | 0 | 1.11 | -1.11 | 2.22 |
| $x_1$ | 1 | 0 | 0 | -1.56 | 2.56 | 1.79 |
| $Z$ | 0 | 0 | 0 | 0.67 | 0.33 | 6.23 |

No negative coefficient remains, so we stop. The basis column names the nonzero variables and RHS holds their values: bottled juice $x_1 \approx 1.79$, canned apples $x_2 \approx 2.22$, maximum profit $Z \approx$ ₹6.23. Slacks: $s_1 = 2.19$ (labour left over), $s_2 = s_3 = 0$ (machine time and material fully used, so those two constraints are binding).

A direct check: the optimum is where the machine and material lines meet. Subtracting $x_1 + 1.4x_2 = 4.9$ from $x_1 + 2.3x_2 = 6.9$ gives $0.9x_2 = 2$, so $x_2 = 2.222$ and $x_1 = 4.9 - 3.111 = 1.789$. Labour use is $3(1.789) + 2(2.222) = 9.81 \le 12$, leaving $2.19$, and $Z = 1.789 + 4.444 = 6.23$. This agrees with the tableau.

The tableau finishes the calculation, but a manager wants to know what happens when the numbers change. That is the last part.

## Part 4: What if the inputs change?

The optimal plan holds for the numbers used. Suppose juice profit rises from ₹1 to ₹1.5, labour rises from 12 to 14 hours, or material falls from 4.9 to 4.2 units. Each change enters the model in a different place.

| Change | Where it enters | Effect on the region or mix |
| --- | --- | --- |
| Juice profit $1 \to 1.5$ | Objective only: $Z = 1.5x_1 + 2x_2$; the $x_1$ coefficient in the $Z$ row becomes $-1.5$ | Juice is more attractive; the mix may change |
| Labour $12 \to 14$ | RHS of row 1 becomes 14 | Region expands |
| Material $4.9 \to 4.2$ | RHS of row 3 becomes 4.2 | Region shrinks |

To answer fully, rebuild the initial tableau with the new values and rerun simplex. Working these through for this example:

- Labour 14: labour was not binding (2.19 hours spare), so extra labour changes nothing. The optimum stays at $(1.79, 2.22)$.
- Material 4.2: material was binding, so the plan has to change. The optimum moves to $(0, 3)$ with $Z = 6$; juice drops out.
- Juice profit 1.5: the optimum moves to the corner where labour and material meet, $x_1 = 3.18$, $x_2 = 1.23$, with $Z \approx 7.23$. Check: solving $3x_1 + 2x_2 = 12$ and $x_1 + 1.4x_2 = 4.9$ gives $x_2 = 2.7/2.2 = 1.227$, $x_1 = 4.9 - 1.718 = 3.182$, and machine use is $3.182 + 2.823 = 6.00 \le 6.9$. Then $Z = 1.5(3.182) + 2(1.227) = 7.23$, which beats $1.5(1.789) + 2(2.222) = 7.13$ at the old optimum.

The pattern for management: binding constraints (zero slack) decide whether extra resources raise profit at all, and non-binding ones are spare capacity. Evaluating scenarios before committing reduces uncertainty. The next week turns this "what if" reasoning into exact numbers: the value of one more unit of each resource.

## How the pieces connect

```mermaid
flowchart LR
  A["Business problem"] --> B["Standard form"]
  B --> C["Feasible region"]
  C --> D["Corner points"]
  D --> E["Simplex: move corner to corner"]
  E --> F["Final tableau"]
  F --> G["Binding resources and what-if changes"]
```

Standard form is the common input. The region is the set of allowed plans, the corner theorem shrinks an infinite search to a finite one, and simplex walks that finite set efficiently when the picture is impossible. The slacks and final tableau tell which limits matter, and that sets up duality in Week 3.

## Common mistakes

- Omitting $x \ge 0$; the standard form is then incomplete.
- Calling a plan feasible after testing only one of the constraints.
- Picking the entering variable with the largest coefficient instead of the most negative one in the $Z$ row (maximization).
- Taking the largest ratio, or dividing by a zero or negative entry, in the ratio test.
- Reading a positive slack as binding: positive slack means spare resource, zero slack means binding.
- Expecting extra of a non-binding resource to raise profit.

## Quick recall

**Q:** School bus seating and driver constraints? **A:** $50x_1+40x_2 \ge 400$; $x_1+x_2 \le 9$.
**Q:** Why require $x \ge 0$? **A:** Negative decision quantities are meaningless; the model is incomplete without it.
**Q:** Is $(50,20)$ feasible for $2x+y \le 100$, $x+2y \le 80$? **A:** No; it exceeds both limits.
**Q:** Why check only corners? **A:** Fundamental Theorem of LP: an optimum, if it exists, is at a corner.
**Q:** What is a slack variable? **A:** The unused amount that turns $\le$ into $=$.
**Q:** Entering variable for $Z$ row $(-1,-2)$? **A:** $x_2$ (most negative); the leaving variable comes from the minimum ratio.
**Q:** When does simplex stop? **A:** When the objective row has no negative coefficients (maximization).
**Q:** Which resource should be expanded first? **A:** A binding one (zero slack), not the one with spare hours.

## One-line summary

Linear programming turns resource limits into a feasible polygon (or higher-dimensional polytope), proves the answer lies at a corner, and simplex walks the corners algebraically while the slacks reveal which limits actually matter.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C.O.R.N.E.R.** (LP & Simplex Essentials)
- **C**onstraints: linear inequalities ($\le, \ge, =$) plus $x \ge 0$
- **O**bjective: single linear function to $\max$ or $\min$
- **R**egion: feasible polygon formed by all constraints together
- **N**egative $Z$-row: most negative coefficient picks the **entering** variable (max)
- **E**xtreme point: the Fundamental Theorem says the optimum sits at a corner
- **R**atio test: $\min(\text{RHS} / \text{positive pivot})$ picks the **leaving** variable

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **S.L.A.C.K.** | **S**pare **L**eftover **A**mount **C**onverting $\le$ to **K**nown ($=$) | $s_i = 0$ $\Rightarrow$ **binding** (buy more!); $s_i > 0$ $\Rightarrow$ **spare** |
| **E-L-P** | **E**nter (most negative $Z$) $\to$ **L**eave (min ratio) $\to$ **P**ivot | Stop when the $Z$-row has **zero negatives** |
| **Profit String** | Visual analogy for graphical LP | Stretch a line across the polygon; the **last corner** it touches wins |
