# Week 8: Constrained Optimisation and Gradient Projection

## Where this fits
Week 7 put linear constraints back and let the objective curve, and the resulting quadratic programme still had a clean closed-form test (KKT). This week keeps the constraints and gives up the closed form: we want an iterative algorithm, like the gradient descent of week 5, that works while obeying the constraints. The obstacle is simple. The negative gradient points downhill, but it has no reason to stay inside the feasible region.

The week answers: **how do we use gradient steps when we are only allowed to stand on feasible points, and how do we know when to stop?** The answer is gradient projection: take the gradient step, then project the result back into the feasible region. Week 9 (reduced gradient methods) handles the same family of problems by a different route, eliminating variables so that constraints stay satisfied by construction.

## What you will learn
- Explain why an infeasible point is not a "worse answer" but no answer, and what a constraint changes about a gradient step.
- Project a point onto simple bounds and a direction onto the tangent space of active linear constraints.
- Run the projected gradient update and describe the five-stage loop.
- Compute breakpoints, follow the piecewise path, and find the Cauchy point by line search on segments.
- Decide when to stop using projected progress plus an optimality check, and work the numerical examples.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Feasible region $\Omega$ | All points that satisfy every constraint | $0 \le x \le 3$ |
| Feasible point | A point inside $\Omega$ | $x = 2$ |
| Active constraint | A constraint holding with equality at the current point | $x = 3$ sitting on the upper bound 3 |
| Primal method | A method that searches over the original decision vector $x$ and stays feasible | Gradient projection |
| Projection $P_\Omega$ | Maps a point to the nearest feasible point | $P(4) = 3$ for $0 \le x \le 3$ |
| Trial point | The proposal from a gradient step, allowed to be infeasible | $x - \alpha\nabla f(x)$ |
| Step parameter ($\alpha$ or $t$) | How far we march along $-\nabla f$ before correcting | $t = 1$ |
| Breakpoint | The value of $t$ at which a variable first meets a bound | $t = 1/3$ |
| Piecewise linear path | A path made of straight pieces that bends at breakpoints | The projected path |
| Cauchy point | First minimum along the projected path that lies strictly inside a segment | See Part 4 |
| Active set | Variables fixed at their bounds at the current point | $x_1$ at its upper bound |

## Part 1: Why constraints break the gradient step

**Running example.** Throughout, picture a quantity $x$ that must stay inside a box, for instance a production level that must lie between 0 and 3 units while the cost surface wants it at 4. The gradient says "go to 4"; the box says "stop at 3". Each part below adds one tool for handling that conflict.

A general constrained problem is

$$ \min_x f(x) \quad \text{s.t.}\quad g_i(x)=0,\;\; h_j(x)\le 0 \quad \text{(or simple bounds } \ell \le x \le u). $$

Here $x$ holds the decision variables, $f$ is the quantity to minimise, the $g_i$ are equality constraints (must hold exactly), the $h_j$ are inequality constraints (an allowed side of a boundary), and $\ell, u$ are lower and upper bounds. A point is **feasible** only if every restriction holds at once, and the set of feasible points is the feasible region $\Omega$. The unconstrained minimum may lie outside $\Omega$, which is exactly why this is a different problem.

The key distinction: **an infeasible point is not a worse answer than a feasible one; it is not an answer.** A worse feasible point can still be compared with the current one; an infeasible point cannot be adopted whatever its objective value.

| | Effect of adding constraints |
| --- | --- |
| Unchanged | How $\nabla f$ is computed, and what it points at (steepest local decrease) |
| Unchanged | The update rule $x_{k+1} = x_k - \alpha_k\nabla f(x_k)$; projection wraps around it |
| Changed | Whether you may follow $-\nabla f$. A direction that lowers $f$ is now necessary but not sufficient |
| Changed | The start: a primal search needs a point that already satisfies every restriction |

**Feasible directions.** When a constraint is active, its boundary locally defines a surface the search has to follow, so the direction must be tangent to that surface. If the rows of $A$ are the gradients of the active constraints, a direction $p$ is tangent when

$$ Ap = 0, $$

meaning $p$ does not move through the active boundary. Think of walking down a corridor with a compass: the bearing (the gradient) is still right, but where the wall blocks it you slide along the wall instead.

```mermaid
flowchart LR
  grad[Gradient step] -->|may leave| outside[Infeasible trial point]
  outside -->|project| inside[Feasible x]
```

We now know the gradient step may be unavailable. The next part names the strategy for handling that: keep working in $x$ and repair each step.

## Part 2: Primal methods and projection

A **primal method** keeps the original decision vector $x$ at the centre of the search. The problem is written $\min f(x)$ subject to $x \in \Omega$, and at every iteration the objective and gradient are evaluated at feasible values of $x$. This has practical advantages:

- Feasibility is checked right after each move, not confirmed at the end.
- The method starts from a feasible point, so a valid decision exists before iteration one.
- For simple bounds, enforcing $\ell \le x \le u$ is done one component at a time, with no coupling between variables.

The repair operation is **projection**: map a proposed point $y$ to the closest feasible point,

$$ P_\Omega(y) = \arg\min_{x\in\Omega}\|x - y\|^2. $$

Here $\|x-y\|^2$ is the squared distance. For bounds the calculation splits into components and becomes a clip:

$$ P_\Omega(y)_i = \max\big(\ell_i,\; \min(y_i,\; u_i)\big). $$

A component below its lower bound becomes the lower bound, above its upper bound becomes the upper bound, and inside is unchanged. Example: project $y = 7$ onto $[2,5]$: $\min(7,5) = 5$, then $\max(2,5) = 5$.

For active linear constraints, projection instead removes the part of a direction that would cross the boundary. With $s = -\nabla f(x)$,

$$ p = \big(I - A^\top(AA^\top)^{-1}A\big)s, \qquad Ap = 0. $$

Here $I$ is the identity matrix and the bracket is the matrix that strips from $s$ its component along the constraint normals.

**Worked example (tangent direction).** One active constraint $x_1 + x_2 = \text{const}$, so $A = [1\;\;1]$, and $s = (3,-1)$.
1. $AA^\top = 2$, and $As = 3 - 1 = 2$.
2. The crossing component is $A^\top (AA^\top)^{-1} A s = (1,1)\cdot\tfrac{2}{2} = (1,1)$.
3. $p = s - (1,1) = (2,-2)$. Check: $Ap = 2 - 2 = 0$.

The gradient information is not discarded, it is adapted. Next we use this repair inside an algorithm.

## Part 3: The gradient projection algorithm

The idea is a division of labour: the gradient decides the intended improvement, the projection enforces feasibility. The update is

$$ x_{k+1} = P_\Omega\big(x_k - \alpha_k\nabla f(x_k)\big), $$

where $x_k$ is the current point, $\alpha_k > 0$ is the step size and $\nabla f(x_k)$ the gradient there.

| Stage | What happens |
| --- | --- |
| 1. Feasible start | $x_0 \in \Omega$. Nothing later can repair a start that was never allowed |
| 2. Gradient | Compute $\nabla f(x_k)$. The only stage unchanged from ordinary gradient descent |
| 3. Trial point | $y_k = x_k - \alpha_k\nabla f(x_k)$. It may be infeasible because it is a proposal, not a decision |
| 4. Projection | $x_{k+1} = P_\Omega(y_k)$. This is also where the path stops being straight |
| 5. Line search and check | Choose the step along the path, then run the convergence test; the accepted point starts the next iteration |

Only accepted iterates must be feasible. Trial points may be infeasible on purpose.

For a bound-constrained quadratic, treat the step as a parameter $t$ and trace the whole projected path
$$ x(t) = P_\Omega\big(x - t\nabla f(x)\big). $$
A variable moves freely until it reaches a limit, then sticks there while the others continue. So the path is **piecewise linear**: it bends at each **breakpoint**. Between two breakpoints the direction is fixed, and a quadratic restricted to a straight segment is a one-dimensional quadratic, which is easy to minimise exactly. That is what makes line search tractable. The next part computes where the bends happen.

## Part 4: Step size, breakpoints and the Cauchy point

Let $g = \nabla f(x) = Gx + c$ be the gradient of the quadratic model $q(x) = \tfrac12 x^\top Gx + c^\top x$ ($G$ its Hessian, $c$ its linear term). The step parameter $t$ controls how far we attempt to move along $-g$ before projection. Too short a step wastes iterations; a step that ignores the bounds lands outside $\Omega$. Step choice and projection therefore happen together.

For each component $i$, with $g_i$ the $i$-th gradient entry, the breakpoint (the $t$ at which variable $i$ reaches a bound) is

$$ t_i = \begin{cases} (x_i - u_i)/g_i & g_i < 0 \text{ and } u_i \text{ finite} \\ (x_i - \ell_i)/g_i & g_i > 0 \text{ and } \ell_i \text{ finite} \\ \infty & \text{otherwise.} \end{cases} $$

Reason: with $g_i<0$ the variable increases at speed $-g_i$, so it needs $t = (u_i - x_i)/(-g_i)$ to reach $u_i$, which equals the formula. Sort the positive breakpoints from smallest upwards, dropping zeros and duplicates. Between consecutive breakpoints the direction is constant.

On each segment the objective is a one-dimensional function, $q(x(t)) = \tfrac12 x(t)^\top G\,x(t) + c^\top x(t)$, restricted to the segment's interval of $t$.

- If the minimum is at the right endpoint, the search is not finished; move to the next segment.
- If the minimum lies strictly inside the segment, that is the **Cauchy point**: the first genuine minimum along the projected path.

| Quantity | Role |
| --- | --- |
| Step $t$ or $\alpha$ | How far the method attempts to move before any correction |
| Projection | How much of that attempt survives (a clip, bound by bound) |
| Breakpoint $t_i$ | The $t$ at which variable $i$ meets a bound |
| Cauchy point | First genuine minimum along the projected path |

**Worked example (breakpoints and segments).** Minimise $f(x) = \tfrac12(x_1^2 + x_2^2) - 4x_1 - x_2$ with $x_1 \le 2$ and $x_2 \ge 1$, starting from $(1,2)$.
1. Gradient: $(x_1 - 4,\; x_2 - 1) = (-3, 1)$, so the move direction $-g$ is $(3,-1)$.
2. Breakpoint for $x_1$ (upper bound 2, $g_1 < 0$): $t_1 = (1-2)/(-3) = \tfrac13$.
3. Breakpoint for $x_2$ (lower bound 1, $g_2 > 0$): $t_2 = (2-1)/1 = 1$.
4. Segment 1, $t \in [0,\tfrac13]$: $x(t) = (1+3t,\; 2-t)$. Then $\tfrac{d}{dt}q = 3(1+3t) - (2-t) - 12 + 1 = 10t - 10$, which is zero at $t=1$, beyond $\tfrac13$. The minimum is at the right endpoint, so continue. At $t = \tfrac13$ the point is $(2, \tfrac53)$.
5. Segment 2, $t \in [\tfrac13, 1]$: $x_1$ is stuck at 2, so $x(t) = (2, 2-t)$ and $\tfrac{d}{dt}q = -(2-t) + 1 = t - 1$, zero at $t = 1$, again the endpoint. The point there is $(2,1)$.
6. After $t=1$ both variables sit on bounds and the path does not move. The minimum along the path is $(2,1)$.

Check: $g(2,1) = (-2, 0)$. At the upper bound $x_1 = 2$ the gradient is negative, so lowering $f$ would need $x_1$ larger, which is blocked. At the lower bound $x_2 = 1$ the gradient is 0. This is optimal, a fact Part 5 turns into a rule.

```mermaid
flowchart LR
  t0["t = 0"] -->|segment 1| bp1["Breakpoint"]
  bp1 -->|segment 2| bp2["Breakpoint"]
  bp2 -->|minimum on path| cpt["Cauchy point"]
```

The path and its minimum are computed. The remaining question is when the whole algorithm may stop.

## Part 5: Convergence and practice

One iteration is not convergence. The method starts feasible and at each iteration tests the current point against the optimality conditions. If they hold, it stops. If not, a projected search yields a Cauchy point, and the constraints active there define a subspace for further minimisation. The resulting feasible point starts the next iteration.

**The signal that progress has ended.** Ask whether projection can still advance the point. Component by component, it cannot when either the gradient component is zero (no local descent) or the breakpoint is zero (a bound is already active and blocks motion). This is only a signal. Not moving does not prove optimality: a point can satisfy every bound and still have room to improve.

**The verification.** For bound-constrained QP the optimality conditions relate the gradient to the active bounds:

| Where the variable sits | Condition |
| --- | --- |
| Interior (strictly between bounds) | Gradient component $= 0$ |
| On lower bound $\ell_i$ | Gradient component $\ge 0$ (going lower is blocked, going up does not help) |
| On upper bound $u_i$ | Gradient component $\le 0$ |

If these fail, the projection and active-set loop runs again. This prevents stopping at a point that is feasible but not optimal.

```mermaid
flowchart TB
  prog[Projected progress ended?] -->|no| loop[Continue search]
  prog -->|yes| opt[Optimality conditions hold?]
  opt -->|no| loop
  opt -->|yes| stop[Stop]
```

**Implementation choices.**
- Start from a feasible point, since the search is built around the permitted region.
- Order the breakpoints so the line search follows the segments in sequence.
- The **active set** at the Cauchy point is the set of variables fixed at their bounds. **Subspace minimisation** then optimises over the remaining free variables. It need not be exact: truncated conjugate gradients is enough, and it may stop early when a free variable reaches a bound, which changes the active set and starts another cycle.

Now we put numbers on all of this.

## Part 6: Numerical examples and performance

**Example 1: one dimension, a step that overshoots.** Minimise $\tfrac12x^2 - 4x$ with $0 \le x \le 3$. The unconstrained minimum is 4, outside the interval. From $x_0 = 1$: the gradient is $x - 4 = -3$, so with step 1 the trial point is $1 + 3 = 4$. This breaks the upper bound, and $P(4) = 3$. Since the constrained optimum is at the bound, one projected step lands on it. A step that looks too large can reach the active boundary at once and still be correct.

**Example 2: two dimensions, partial correction.** Minimise $\tfrac12(x_1-2)^2 + \tfrac12(x_2-4)^2$ with $0\le x_1, x_2\le 3$, from $(0,1)$. The unconstrained target is $(2,4)$.
1. Gradient: $(x_1 - 2,\; x_2 - 4) = (-2,-3)$.
2. $t = \tfrac12$: trial $(0 + 1,\; 1 + 1.5) = (1, 2.5)$, already feasible, so projection leaves it alone.
3. $t = 1$: trial $(2, 4)$. Only $x_2 = 4$ breaks its upper bound 3, so $P(2,4) = (2,3)$.
4. Projection touched only the offending coordinate. $(2,3)$ is the constrained optimum.

**Example 3: a breakpoint and a bending path.** This is the worked example of Part 4: the first breakpoint is $t = \tfrac13$ at $(2,\tfrac53)$, after which $x_1$ stays at 2 while $x_2$ continues, reaching $(2,1)$ at $t = 1$.

**Example 4: what step size costs.** Minimise $\tfrac12(x-4)^2$ with $0\le x\le 3$, from $x_0 = 0$. The gradient is $x - 4$.
- Step $\alpha = 1$: trial $0 + 4 = 4$, projected to 3. One iteration to the optimum.
- Step $\alpha = \tfrac14$: $x_{k+1} = x_k + 0.25(4 - x_k)$. The iterates are $0 \to 1 \to 1.75 \to 2.3125 \to 2.734375 \to 3$ (the last trial value $3.05$ is clipped to 3). That is six points including the start (the course counts this as six iterations), steady progress, and every iterate feasible.

The largest step is not automatically best. A long step can overshoot into a boundary and change the direction of everything after it. Performance means progress, feasibility and stable behaviour near the solution, measured together.

| Example | What it shows |
| --- | --- |
| 1 | $P(4) = 3$; a large step can hit an active bound at once |
| 2 | $P(2,4) = (2,3)$; projection corrects only the offending coordinate |
| 3 | Breakpoints $t = \tfrac13$ and $t = 1$; the path bends |
| 4 | $\alpha = 1$: one step; $\alpha = \tfrac14$: six; both stay feasible |

## How the pieces connect
Part 1 shows constraints remove the right to follow the gradient. Part 2 repairs a step by projection. Part 3 wraps projection around the gradient update into a loop. Part 4 explains the shape of the resulting path and how to line-search along it. Part 5 says when to stop, and Part 6 checks everything on numbers. Week 9 reaches the same constrained problems by eliminating variables rather than projecting.

## Common mistakes
- Treating an infeasible low-$f$ point as an answer.
- Thinking projection replaces the gradient; it only edits the step afterwards.
- Clipping every coordinate when only the violating ones need it.
- Accepting a segment minimum at the right endpoint as the Cauchy point; the search must continue.
- Stopping when the iterate stops moving without checking the gradient signs at the bounds.
- Assuming the biggest step is the best step.

## Quick recall
**Q:** Infeasible point with low $f$? **A:** Not an admissible solution.
**Q:** Tangent condition $Ap = 0$? **A:** The direction does not cross the active constraint boundary.
**Q:** Box projection formula? **A:** $P(y)_i = \max(\ell_i, \min(y_i, u_i))$.
**Q:** Projected update? **A:** $x_{k+1} = P_\Omega(x_k - \alpha_k\nabla f(x_k))$.
**Q:** Breakpoint for $g_i < 0$ with upper bound $u_i$? **A:** $t_i = (x_i - u_i)/g_i$.
**Q:** Cauchy point? **A:** First minimum strictly inside a segment of the projected path.
**Q:** Why is stillness not optimality? **A:** The gradient-sign conditions at the bounds must also hold.
**Q:** Purpose of the active set? **A:** It identifies fixed coordinates; the rest are optimised in a subspace.
**Q:** $P(2,4)$ with $u_2 = 3$? **A:** $(2,3)$.

## One-line summary
Gradient projection takes the downhill step and then maps it into the feasible set: the projected path is piecewise linear, line search over breakpoint segments finds the Cauchy point, and optimality checks separate "cannot move" from "optimal".

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **P-R-O-J-E-C-T** (Gradient Projection)
- **P**ush downhill along $-\nabla f(x)$ (steepest descent).
- **R**eturn to the feasible set via projection $P_\Omega(x - \alpha \nabla f(x))$.
- **O**nly violating coordinates get clipped (e.g., $x_i > u_i \Rightarrow u_i$).
- **J**oints in the piecewise-linear path are **breakpoints** where variables hit bounds.
- **E**xact line search along the path finds the **Cauchy point** (first minimum on the projected path).
- **C**heck gradient signs: $g_i \ge 0$ at lower bound $\ell_i$, $g_i \le 0$ at upper bound $u_i$.
- **T**wo-stage payoff: the active set fixes bounded variables, then the free subspace is optimised.

### Quick Memory Hooks
| Concept | Mnemonic / Visual Hook |
| :--- | :--- |
| **Step then project** | **Walk then wall-hug**: step $-\nabla f$, then snap back onto $\Omega$. |
| **Cauchy point** | **First valley on the kinked path**: guarantees decrease without solving the full subproblem. |
| **Blocked vs optimal** | **Sign test**: if the gradient pushes *into* the bound, you are optimal on that coordinate; if it pulls *away*, release it. |
