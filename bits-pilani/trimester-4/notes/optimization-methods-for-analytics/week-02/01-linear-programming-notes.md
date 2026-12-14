# Week 2: Linear Programming

## What you will learn
- The six building blocks of LP and why linearity keeps problems tractable.
- Translating business rules into standard form for solvers.
- Drawing feasible regions, testing plans, and exploiting corner-point optimality.
- Simplex mechanics: slack variables, entering/leaving rules, pivot, optimality.
- Reading final tableaux and lightweight sensitivity on RHS and objective coefficients.

## LP fundamentals
**Simple idea:** Allocate limited linear resources to one linear goal; the solver compares corners instead of guessing.

**Analogy:** School excursion buses: seat 400 students, use at most 9 drivers, minimize rental cost.

| Block | Role |
| --- | --- |
| Decision variables | $x_1$ large buses, $x_2$ small buses |
| Objective | Min total rental cost |
| Constraints | Seating, drivers, availability |
| Parameters | Seat capacities, costs, limits |
| Feasible region | All $(x_1,x_2)$ satisfying every inequality |
| Optimal solution | Best objective inside the region |

- LP assumes linear relationships: objective and each constraint are linear in variables.
- Used in production, transport, scheduling, finance, healthcare supply chains.

**Gotcha:** "Linear" refers to the math in the variables, not necessarily to straight-line economics in the real world--you only model what you write.

## Standard form (school bus example)
**Simple idea:** Software reads mathematics, not English. Write variables, then objective, then every rule as an inequality.

Let $x_1$ = large buses, $x_2$ = small buses, costs $C_L$, $C_B$ per bus.

$$\min Z = C_L x_1 + C_B x_2$$

subject to:

| Constraint | Math | Story |
| --- | --- | --- |
| Seating | $50x_1 + 40x_2 \ge 400$ | All students transported |
| Drivers | $x_1 + x_2 \le 9$ | Nine drivers available |
| Availability | $x_1 \le 10$, $x_2 \le 8$ | Fleet limits |
| Non-negativity | $x_1, x_2 \ge 0$ | Cannot hire negative buses |

- Complete LP standard form always includes $x \ge 0$.
- Same template feeds Excel Solver, LINGO, Python `linprog`, etc.

## Feasible region and constraint checking
**Simple idea:** Shade the set of production plans that respect both labour and machine hours before talking about profit.

Production example: $x$ units of A, $y$ of B.

- Labour: $2x + y \le 100$
- Machine: $x + 2y \le 80$
- $x,y \ge 0$

For $\le$ constraints, feasible points lie on the "below the line" side plus the nonnegative quadrant.

| Plan $(x,y)$ | Labour used | Machine used | Verdict |
| --- | --- | --- | --- |
| (20,20) | 60 | 60 | Feasible |
| (40,20) | 100 | 80 | Feasible (corner) |
| (10,30) | 50 | 70 | Feasible |
| (50,20) | 120 | 90 | Infeasible |

- Intersection of labour and machine tight constraints: solve $2x+y=100$ and $x+2y=80$ -> $(40,20)$.

**Gotcha:** One violated constraint makes the entire plan infeasible, even if profit looks excellent.

## Graphical optimality and the fundamental theorem
**Simple idea:** Among infinitely many feasible points, an optimum (if it exists) sits on a corner of the polygon.

**Analogy:** Stretch a profit "string" across the feasible polygon; the last corner it touches wins.

Corner construction:

| Corner | How to find | Example coords |
| --- | --- | --- |
| Origin | Axes | $(0,0)$ |
| On $x$-axis | Set $y=0$ in binding constraint | $(50,0)$ from labour |
| On $y$-axis | Set $x=0$ | $(0,40)$ from machine |
| Interior corner | Two constraints active | $(40,20)$ |

- Fundamental Theorem of LP: optimum (when it exists) occurs at an extreme point.
- Evaluate objective at each corner; $(40,20)$ gave max profit \$2,600 in the module example.

```mermaid
flowchart TD
  F[Draw constraints] --> R[Identify corners]
  R --> E[Evaluate objective at corners]
  E --> O[Pick best corner]
```

## Simplex logic
**Simple idea:** When you cannot draw the region, walk from corner to better corner until the objective row has no negative coefficients (max problem).

Himalayan Orchards:

$$\max Z = x_1 + 2x_2$$

$$3x_1 + 2x_2 \le 12,\quad x_1 + 2.3x_2 \le 6.9,\quad x_1 + 1.4x_2 \le 4.9,\quad x_1,x_2 \ge 0$$

Slack conversion ($s_i$ = unused resource):

$3x_1 + 2x_2 + s_1 = 12$, etc.

| Step | Rule (maximization) |
| --- | --- |
| Entering variable | Most negative coefficient in $Z$ row |
| Leaving variable | Minimum ratio: RHS / positive pivot-column entry |
| Pivot | Normalize pivot row; eliminate other entries in pivot column |
| Stop | No negative $Z$ row coefficients |

- Start: produce nothing; all slack = full resource availability (basic feasible solution).
- Final example: $x_1 \approx 1.79$, $x_2 \approx 2.22$, $Z \approx 6.23$; machine and material slacks 0, labour slack 2.19.

**Gotcha:** Zero slack at optimum means binding resource; positive slack means buying more of that resource alone may not help profit.

## Solving, reading tableaux, sensitivity
**Simple idea:** The tableau tells what to make now; sensitivity asks what changes without rebuilding from scratch.

| Perturbation | Where it enters | Typical effect |
| --- | --- | --- |
| Juice profit $1 \to 1.5$ | Objective row only | Mix may shift |
| Labour RHS $12 \to 14$ | Relax constraint | Feasible region expands |
| Material RHS $4.9 \to 4.2$ | Tighten constraint | Region shrinks |

- Rebuild initial tableau with new RHS / coefficients and re-run simplex when needed.
- Binding constraints are the strategic levers; non-binding ones are spare capacity.

## Quick recall
**Q:** School bus seating and driver constraints? **A:** $50x_1+40x_2 \ge 400$; $x_1+x_2 \le 9$.
**Q:** Why require $x \ge 0$? **A:** Negative decision quantities are meaningless; model incomplete without it.
**Q:** Is $(50,20)$ feasible for $2x+y \le 100$, $x+2y \le 80$? **A:** No; exceeds both limits.
**Q:** Why check only corners? **A:** Fundamental Theorem of LP.
**Q:** Slack variable meaning? **A:** Unused amount that turns $\le$ into $=$.
**Q:** Entering variable in initial $Z$ row $(-1,-2)$? **A:** $x_2$ (most negative); leaving via min ratio on pivot column.
**Q:** Simplex termination signal? **A:** No negative coefficients in objective row.
**Q:** Which resource to expand first from final tableau? **A:** Binding resource (zero slack), not the one with spare hours.

## One-line summary
Linear programming turns resource limits into a feasible polygon (or high-dimensional polytope), proves the answer lies at a corner, and simplex walks corners algebraically while slacks reveal which limits actually matter.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C.O.R.N.E.R.** (LP & Simplex Essentials)
- **C**onstraints — linear inequalities ($\le, \ge, =$) plus $x \ge 0$
- **O**bjective — single linear function to $\max$ or $\min$
- **R**egion — feasible polygon formed by all constraints together
- **N**egative $Z$-row — most negative coefficient picks the **entering** variable (max)
- **E**xtreme point — Fundamental Theorem: optimum always sits at a corner
- **R**atio test — $\min(\text{RHS} / \text{positive pivot})$ picks the **leaving** variable

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **S.L.A.C.K.** | **S**pare **L**eftover **A**mount **C**onverting $\le$ to **K**nown ($=$) | $s_i = 0$ $\Rightarrow$ **binding** (buy more!); $s_i > 0$ $\Rightarrow$ **spare** |
| **E-L-P** | **E**nter (most negative $Z$) $\to$ **L**eave (min ratio) $\to$ **P**ivot | Stop when $Z$-row has **zero negatives** |
| **Profit String** | Visual analogy for graphical LP | Stretch a line across the polygon; the **last corner** it touches wins |
