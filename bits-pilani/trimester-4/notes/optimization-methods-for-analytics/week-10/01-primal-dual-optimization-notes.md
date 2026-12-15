# Week 10: Primal-Dual Optimisation

## Where this fits
Weeks 2 and 3 introduced linear programmes and their duals, and weeks 4 to 9 built iterative methods (gradient descent, Newton's method, gradient projection, reduced gradient) for finding good points. This week joins the two threads. The question is: when a constrained problem has a plan (the primal) and a price for every limit on that plan (the dual), how can an algorithm use both at once, and how do we know it has finished and was worth running? It matters because most real constrained solvers work this way. Week 11 moves to regularised regression, where constraints appear as a penalty, and week 12 returns to constrained nonlinear problems in general.

The running example is a small factory that must buy electricity for a day, with a cheap hour that has limited capacity. Every section returns to it.

## What you will learn
- State the primal and dual views of one problem and the link between them (weak and strong duality).
- Read a multiplier as a shadow price, and use complementary slackness to tell which limits matter.
- Write a basic primal-dual update and measure progress with residuals.
- Describe the direction, step size and merit function, and three frameworks (active-set, Newton-type, interior-point).
- Separate convergence from efficiency and compare primal, dual and primal-dual approaches fairly.

## Key terms

| Term | Plain meaning | Factory example |
| --- | --- | --- |
| Primal problem | The original decision problem: variables, objective, constraints | Choose electricity use in each hour to minimise cost |
| Dual problem | A companion problem that gives every primal constraint a price | The value of one more unit of cheap-hour capacity |
| Multiplier (dual variable) | The price attached to one constraint | $\lambda$ on the capacity limit |
| Shadow price | How much the best objective changes if a limit is relaxed slightly | Saving per extra unit of cheap capacity |
| Slack | Unused room in an inequality | Capacity $K$ minus use $p$ |
| Binding constraint | A constraint that holds with equality at the solution | Use exactly equals capacity |
| Lagrangian | Objective plus constraints weighted by multipliers | $f(x)+\lambda^{\mathsf T}h(x)$ |
| Residual | A measure of how far a condition is from being satisfied | Size of the constraint violation |
| Merit function | One score that combines objective and constraint violation | Cost plus a penalty for breaking a limit |
| Iterate | One candidate solution in the sequence an algorithm produces | The schedule after step $k$ |

## The running example
A factory must use 10 units of electricity in total over two hours. Let $p_1$ and $p_2$ be the units used in hour 1 and hour 2. Hour 1 costs 2 per unit but the supply line allows at most 6 units. Hour 2 costs 3 per unit with no limit. The primal problem is

$$\min\; 2p_1+3p_2 \quad\text{subject to}\quad p_1+p_2=10,\; p_1\le 6,\; p_1,p_2\ge 0.$$

Here $p_1,p_2$ are the decisions, $2p_1+3p_2$ is the cost, $p_1+p_2=10$ is the production requirement and $p_1\le 6$ is the capacity limit. The best plan uses the cheap hour fully: $p_1=6$, $p_2=4$, cost $2(6)+3(4)=24$. That is the primal answer, but it does not say what the capacity limit is worth. The dual does.

## Part 1: Two views of one problem

### Primal and dual
The primal is the decision task. The dual is derived from it by giving each primal constraint a dual variable, often read as a shadow price. For a linear programme the derivation is systematic: the coefficient matrix is transposed, and the roles of the objective coefficients and the resource limits are swapped, with signs set by the standard form.

For the factory, let $y$ be the price of the requirement $p_1+p_2=10$ and $w\ge 0$ the price of the capacity limit. The dual is

$$\max\; 10y-6w \quad\text{subject to}\quad y-w\le 2\;(\text{for }p_1),\quad y\le 3\;(\text{for }p_2),\quad w\ge 0.$$

Each dual constraint belongs to one primal variable, and its right-hand side is that variable's cost. Solving: take $y=3$, $w=1$. Check feasibility: $3-1=2\le 2$ and $3\le 3$. Dual value: $10(3)-6(1)=24$, equal to the primal value.

Shadow price check: raise the capacity from 6 to 7. Then $p_1=7$, $p_2=3$, cost $14+9=23$, a saving of 1, which is exactly $w=1$.

### How the two are connected

| Idea | Statement (for minimisation) | In the factory |
| --- | --- | --- |
| Weak duality | Any feasible dual value is at most any feasible primal value | Dual point $y=2,w=0$ is feasible and gives $20\le 24$ |
| Strong duality | Under suitable conditions the optimal values are equal | Both optima are 24 |
| Shadow price | Estimated change of the optimal cost per unit change of a limit | $w=1$ per unit of capacity |

Weak duality gives a cheap way to judge a candidate: a feasible dual value is a lower bound, so if a feasible plan costs 24 and a dual point gives 24, nothing cheaper exists. The next section asks which limits actually carry a price.

```mermaid
flowchart LR
P[Primal: choose the plan] -->|same problem| D[Dual: price the limits]
P --> W[Weak duality: dual value is at most primal value]
D --> W
P --> S[Strong duality: equal at the optimum]
D --> S
```

## Part 2: Complementary slackness

### The rule
For an inequality written $h(x)\le 0$ in a minimisation problem, the slack $s\ge 0$ is the room left. With multiplier $\lambda\ge 0$, complementary slackness says

$$\lambda\, s=0\qquad(\text{equivalently }\lambda\,h(x)=0),$$

so slack and multiplier cannot both be strictly positive. In words: a limit with room to spare has no marginal value at the optimum, and a limit with positive value must be fully used. For the capacity limit, $h(p)=p-K\le 0$, the slack is $s=K-p$ and the condition is $\lambda(K-p)=0$.

### Three cases for the factory's capacity limit
Keep the requirement at 10 units and change only the capacity $K$.

| Capacity $K$ | Optimal plan | Slack $K-p_1$ | Multiplier $w$ | Reading |
| --- | --- | --- | --- | --- |
| 6 | $p_1=6,p_2=4$, cost 24 | 0 | 1 | Binding and valuable |
| 12 | $p_1=10,p_2=0$, cost 20 | 2 | 0 | Room to spare, so no value |
| 10 | $p_1=10,p_2=0$, cost 20 | 0 | 0 | Binding but worth nothing at the margin |

Check $K=12$: with $w=0$ the dual constraint $y-w\le 2$ gives $y=2$ at best, and $10(2)-0=20$ matches the primal cost. Check $K=10$: the same plan and the same duals work, so the constraint holds with equality yet a bit more capacity would not lower the cost.

The same logic applies to the other pairs in the problem. In the $K=6$ case $p_1>0$, so its dual constraint must be tight: $y-w=3-1=2$. Also $p_2>0$, so $y\le 3$ must be tight: $y=3$. Both hold.

### The optimality conditions
Complementary slackness is not a stand-alone test. For a linear programme, a primal-dual pair is optimal when three things hold together:
1. Primal feasibility: the plan obeys all primal constraints.
2. Dual feasibility: the multipliers obey the dual constraints and sign rules.
3. Complementary slackness: each slack and multiplier pair has product zero, and each primal variable with its dual constraint slack likewise.

When all three hold, the primal and dual values meet. Always confirm feasibility before declaring optimality. These conditions describe the answer; the next part turns them into steps an algorithm can take.

## Part 3: Primal-dual algorithms

### Residuals and a basic update
Instead of solving for the plan and reading prices afterwards, a primal-dual method updates the plan $x$ (the primal step) and the multipliers $\lambda$ (the dual step) together, and tracks two residuals.

For an equality constraint $h(x)=0$, the Lagrangian is
$$\mathcal{L}(x,\lambda)=f(x)+\lambda^{\mathsf T}h(x),$$
where $f$ is the objective, $h$ the vector of constraint functions and $\lambda$ the multipliers.
- Primal residual: $h(x)$, the constraint violation. Its size and sign are known.
- Stationarity residual: $\nabla_x\mathcal{L}(x,\lambda)$, how far the Lagrangian gradient is from zero.

A basic illustrative update, with step sizes $\alpha$ (for $x$) and $\beta$ (for $\lambda$):
$$x_{k+1}=x_k-\alpha\nabla_x\mathcal{L}(x_k,\lambda_k),\qquad \lambda_{k+1}=\lambda_k+\beta\,h(x_k).$$
This is an illustration; advanced methods use Newton systems, quadratic subproblems or interior-point updates.

### Worked example (illustrative)
Take $f(x)=x^2$ with $h(x)=x-1$, so the answer is $x=1$ and $\lambda=-2$ (since $\nabla_x\mathcal{L}=2x+\lambda=0$ at $x=1$). Use $\alpha=0.25$, $\beta=0.5$, start at $x_0=0$, $\lambda_0=0$, and compute both updates from the old values.

| $k$ | $x_k$ | $\lambda_k$ | $h(x_k)=x_k-1$ | $\nabla_x\mathcal{L}=2x_k+\lambda_k$ | $x_{k+1}$ | $\lambda_{k+1}$ |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | $-1$ | 0 | $0-0.25(0)=0$ | $0+0.5(-1)=-0.5$ |
| 1 | 0 | $-0.5$ | $-1$ | $-0.5$ | $0-0.25(-0.5)=0.125$ | $-0.5+0.5(-1)=-1$ |
| 2 | 0.125 | $-1$ | $-0.875$ | $-0.75$ | $0.125+0.1875=0.3125$ | $-1+0.5(-0.875)=-1.4375$ |

Both $x$ and $\lambda$ move towards $1$ and $-2$, and both residuals shrink over time. Neither is zero yet, so the method must keep going.

### Inequalities and when to stop
Capacity is written $p-K\le 0$ with $\mu\ge 0$ (a nonnegative multiplier) and complementary slackness linking it to unused capacity. A lower bill is encouraging but not sufficient. The method stops only when all four checks pass within tolerance:

| Check | Question |
| --- | --- |
| Primal residual | Are the constraints satisfied? |
| Stationarity | Is $\nabla_x\mathcal{L}\approx 0$? |
| Multiplier signs | Do inequality multipliers obey their sign rules? |
| Complementarity | Is each multiplier consistent with its slack? |

A bill that stops changing may mean the method has stalled, not that it has solved the problem. Step sizes and scaling affect both stability and speed. We now know what to measure; the next part covers how each move is chosen.

## Part 4: Choosing each move

### Direction, step and merit
A search direction $d_k$ proposes how $x$ should change, and the step size $\alpha$ says how far:
$$x_{k+1}=x_k+\alpha\,d_k.$$
A large step may break a constraint; a small one wastes time. A merit function scores a candidate on cost and violation together:
$$\Phi(x)=f(x)+\rho\,\lVert h(x)\rVert_1,$$
where $\rho>0$ is the penalty weight and $\lVert h(x)\rVert_1$ is the sum of absolute violations. If a candidate scores badly the method shortens the step or picks another direction. In the factory, moving use into the cheap hour lowers $f$, but beyond 6 units $h$ grows, and $\Phi$ rejects that move.

### Three frameworks

| Framework | How it handles constraints | Often suits |
| --- | --- | --- |
| Active-set | Concentrates on constraints that are binding or likely to bind; the active set changes as other limits are reached | Problems where the binding constraints are easy to identify |
| Newton-type | Uses derivatives and curvature to build a local quadratic model, often by linearising the optimality conditions | Fast finish near a solution; needs safeguards against poor scaling |
| Interior-point | Keeps the search strictly inside the feasible region with slack variables and a barrier | Many inequalities, large problems |

For interior-point on the factory, write $p+s=K$ with slack $s>0$ and add the logarithmic barrier $-\mu\sum_t\log s_t$, where $t$ indexes the hours and $\mu>0$ is the barrier parameter. The barrier grows without bound as $s\to 0$, so $s$ stays positive. Reducing $\mu$ as the method nears the solution lets $s$ approach 0 where the optimum is binding. Primal, dual and slack variables are updated together.

```mermaid
flowchart TD
M["Merit: cost plus penalty on violation"] --> A[Active-set]
M --> N[Newton on optimality conditions]
M --> I[Interior-point with barrier]
```

No framework is best for every model. Choose by structure and scale, and stop on residuals, not on cost changes. With a method and stopping rule in hand, the last part asks how to judge the result.

## Part 5: Convergence, efficiency and choosing

### Convergence versus efficiency
An algorithm generates a sequence of iterates. Convergence means they approach a solution or meet stopping tolerances: equality residuals near zero, stationarity within tolerance, and for inequalities correct multiplier signs and complementarity. Efficiency is a different question: how much total resource was used (iterations, gradient and constraint evaluations, linear-system work, runtime, memory).

Fewer iterations do not mean higher efficiency. A simple update is cheap per step but may need many; a Newton-type step may solve a large linear system each time, so a lower iteration count can still cost more in time and memory.

### A fair comparison
1. Use the same model, hardware, tolerances and stopping rules for every method.
2. Confirm every schedule satisfies production and capacity requirements.
3. Only then compare cost, iterations, runtime, memory and evaluations.
4. Inspect residuals and test sensitivity to prices and demand.

A cheap schedule that breaks a limit cannot be used.

### Primal, dual and primal-dual approaches
These are three ways to organise the search for one solution, not three problems.

| Approach | Works with | Strength | Limitation |
| --- | --- | --- | --- |
| Primal | The schedule and its cost | Direct and easy to explain | Depends on how hard feasibility is to maintain |
| Dual | Multipliers on constraints | Values scarce capacity, useful for investment | The schedule may still need to be recovered or checked |
| Primal-dual | Both, through primal and dual residuals | Joint progress on structured problems | Heavier calculations per step |

Use the primal view when you need a usable plan, the dual when managers must value scarce capacity, and primal-dual when both must be solved together. These are tendencies, not rules.

## How the pieces connect
Duality (Part 1) gives each limit a price and bounds the answer. Complementary slackness (Part 2) says which prices are zero and defines optimality. Primal-dual algorithms (Part 3) turn those conditions into residuals to drive to zero. Direction, step, merit and a framework (Part 4) decide each move. Convergence and fair comparison (Part 5) tell us whether the result can be trusted.

## Common mistakes
- Treating a cheap plan as good without checking that it is feasible.
- Assuming a binding constraint must have a positive multiplier (the $K=10$ case has $w=0$).
- Stopping because the objective stopped changing; read the residuals.
- Calling a method with fewer iterations more efficient without counting per-step work.
- Comparing methods with different tolerances or stopping rules.
- Treating dual values as the schedule; the plan may still need recovering.

## Quick recall
**Q:** Weak vs strong duality? **A:** Weak: a feasible dual value is at most a feasible primal value. Strong: the optima are equal under regularity conditions.
**Q:** Unused capacity at the optimum, what multiplier? **A:** Zero, by complementary slackness.
**Q:** Binding constraint, must the multiplier be positive? **A:** No.
**Q:** What does the stationarity residual measure? **A:** How far $\nabla_x\mathcal{L}$ is from zero.
**Q:** Why use a merit function? **A:** To rank steps on cost and constraint violation together.
**Q:** Interior-point on $p\le K$? **A:** Slack $p+s=K$, $s>0$, log barrier, shrink $\mu$.

## One-line summary
Primal plans and dual prices describe the same limits; primal-dual methods improve both under residual checks and are judged feasibility first, not on cost alone.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **D-U-A-L-I-T-Y** (Primal-Dual Optimisation)
- **D**ual prices (multipliers) measure the marginal value of relaxing each constraint.
- **U**pdate both the primal variables and the multipliers together.
- **A**lign complementary slackness: slack times multiplier is zero at the optimum (or equals $\mu\to 0$ along the interior-point path).
- **L**og-barrier keeps slacks strictly positive as $\mu$ is reduced.
- **I**nfeasibility and optimality are balanced by a merit function.
- **T**est convergence on primal residual, stationarity residual, signs and complementarity.
- **Y**ield to feasibility first when comparing results.

### Quick Memory Hooks
| Concept | Hook |
| :--- | :--- |
| Primal vs Dual | Primal = plan (quantities); Dual = price (shadow values) |
| Interior-point | Slack + log + shrink $\mu$: $p+s=K$, $s>0$ |
| Merit function | Two-gauge dashboard: scores cost and violation together |
