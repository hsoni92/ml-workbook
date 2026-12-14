# Week 8: Constrained Optimisation and Gradient Projection

## What you will learn
- Why unconstrained gradient steps can leave the feasible set — and why infeasible points are invalid answers.
- Primal feasible-direction search, projection onto bounds and active linear constraints.
- Projected gradient updates, breakpoints, Cauchy points, convergence checks, and worked numerics.

## Introduction to constrained optimisation
**Simple idea:** minimise $f(x)$ only among $x$ that obey rules. The gradient still points downhill, but you may not be allowed to go that way.

**Analogy:** Navigation with walls: the compass bearing is fine, but the hallway ends — you slide along the wall instead of walking through it.

**General form:**
$$ \min_x f(x) \quad \text{s.t.}\quad g_i(x)=0,\; h_j(x)\le 0 \quad \text{or bounds } \ell \le x \le u $$

| Idea | Detail |
| --- | --- |
| Feasible region $\Omega$ | All $x$ satisfying every constraint |
| Infeasible $x$ | Not a candidate, regardless of low $f(x)$ |
| Active constraint | Holds with equality at current $x$ — shapes local movement |

What constraints change:
- **Not changed:** how $\nabla f$ is computed.
- **Changed:** whether you may follow $-\nabla f$; start point must be feasible for primal methods.

**Tangent condition** (active linear constraints with Jacobian $A$): feasible direction $p$ satisfies $Ap=0$.

**Gotcha:** "Worse objective" vs "infeasible" — only feasible points compete.

```mermaid
flowchart LR
  grad[Gradient step] -->|may leave| outside[Infeasible trial]
  outside -->|project| inside[Feasible x]
```

## Primal methods and feasible directions
**Simple idea:** Work directly in decision space $x\in\Omega$. After each move, check feasibility immediately — never treat feasibility as an afterthought.

**Analogy:** Editing a budget line item that must stay between caps: each keystroke is checked against min/max.

- Require **feasible start** $x_0\in\Omega$.
- Descent direction $s = -\nabla f(x)$ when unconstrained; with active constraints, use tangent feasible direction.
- For **box bounds** $\ell \le x \le u$, projection clips each coordinate:
  $$ P_\Omega(y)_i = \max(\ell_i,\;\min(y_i,\;u_i)) $$
- For active linear constraints, remove normal component:
  $$ p = (I - A^\top(AA^\top)^{-1}A)\,s \quad \text{so } Ap=0 $$

Resulting search path with bounds is **piecewise linear** — it bends when a variable hits a limit (**breakpoint**).

```mermaid
flowchart TB
  xk[Feasible x_k] -->|minus alpha grad| trial[Trial point]
  trial -->|clip or tangent| xk1[Feasible x_k plus 1]
```

## Gradient projection algorithm
**Simple idea:** Take an ordinary gradient step, then **project** back into $\Omega$. Gradient proposes improvement; projection enforces legality.

**Core update:**
$$ x_{k+1} = P_\Omega\!\left(x_k - \alpha_k \nabla f(x_k)\right) $$

**Five-stage loop:**
1. Start feasible $x_0$.
2. Compute $\nabla f(x_k)$.
3. Form trial $y_k = x_k - \alpha_k \nabla f(x_k)$ (may be infeasible).
4. Project $x_{k+1} = P_\Omega(y_k)$.
5. Line search / convergence test; repeat.

For bound-constrained **quadratic** models, projection traces a **piecewise linear path** in parameter $t$:
$$ x(t) = P_\Omega(x - t\nabla f) $$

Between breakpoints the direction is fixed — objective along a segment is 1D quadratic $\Rightarrow$ tractable line search.

**Division of labour:** gradient = improvement intent; projection = feasibility edit.

## Step size, breakpoints, and Cauchy point
**Simple idea:** Parameter $t$ is how far you march along $-\nabla f$ before clipping. Each time a coordinate hits a bound, the path **kinks** — order those kink times as breakpoints.

For component $i$ with $g_i = (\nabla f)_i$ at current feasible $x$:

$$ t_i = \begin{cases} (x_i - u_i)/g_i & g_i < 0,\; u_i \text{ finite} \\ (x_i - \ell_i)/g_i & g_i > 0,\; \ell_i \text{ finite} \\ \infty & \text{otherwise} \end{cases} $$

- Sort positive breakpoints ascending; between consecutive values the projected direction is constant.
- On each segment minimise $q(x(t)) = \frac{1}{2}x(t)^\top G x(t) + c^\top x(t)$.
- **Cauchy point:** first segment minimum that lies **strictly inside** the interval.
- Minimum only at segment **right endpoint** $\Rightarrow$ continue to next segment.

| Quantity | Role |
| --- | --- |
| Step $t$ or $\alpha$ | Attempted movement before correction |
| Projection | Surviving feasible part after clip |
| Breakpoint $t_i$ | Where variable $i$ touches a bound |
| Cauchy point | First genuine minimum along projected path |

**Gotcha:** Trial points may be infeasible on purpose — only **accepted** iterates must be feasible.

```mermaid
flowchart LR
  t0 -->|segment 1| bp1[Breakpoint]
  bp1 -->|segment 2| bp2[Breakpoint]
  bp2 -->|Cauchy| cpt[Cauchy point]
```

## Convergence and practice
**Simple idea:** Stopping when "nothing moves" is unsafe. You need (1) loss of projected progress and (2) **optimality conditions** for bound-constrained QPs.

**Loss of projected progress** (per coordinate): either
- gradient component $=0$ (no local descent), or
- breakpoint $=0$ (already on a bound blocking further motion).

**Optimality check (bounds):**
- Interior variable: corresponding gradient contribution $=0$.
- On lower bound: gradient cannot push further decrease through that coordinate (sign consistent with feasibility).
- On upper bound: symmetric sign condition.

**Active set:** variables fixed at bounds at Cauchy point; **subspace minimisation** optimises free variables (often approximate, e.g. truncated CG).

| Signal | Meaning |
| --- | --- |
| Zero movement only | Not proof of optimum |
| Progress ended + KKT-like signs | Legitimate stop |

```mermaid
flowchart TB
  prog[Projected progress ended?] -->|no| loop[Continue search]
  prog -->|yes| opt[Optimality OK?]
  opt -->|no| loop
  opt -->|yes| stop[Stop]
```

## Numerical examples and performance
**Simple idea:** Projection corrects only offending coordinates; step size trades iteration count against path shape — largest step is not automatically best overall.

**1D:** $\min \frac{1}{2}x^2 - 4x$, $0 \le x \le 3$. Unconstrained min at $4$; from $x_0=1$, step $1$ gives trial $4$, clip to $3$ = constrained optimum in one projected step.

**2D:** $\min \frac{1}{2}(x_1-2)^2 + (x_2-4)^2$, box $[0,3]^2$. From $(0,1)$, full step reaches $(2,4)$; only $x_2$ violates $\Rightarrow$ $P(2,4)=(2,3)$.

**Breakpoints:** at $(1,2)$ with direction $(3,-1)$, $x_1$ hits upper bound at $t=1/3$ first — path bends; further motion may fix $x_1$ at $2$ while $x_2$ moves.

**Step size trade:** same 1D problem from $0$: $\alpha=1$ reaches $3$ in one iteration; $\alpha=0.25$ needs six — all iterates feasible, different convergence speed.

**Performance read:** count iterations **and** respect feasibility **and** stability near solution — not raw step length alone.

## Quick recall
**Q:** Infeasible point with low $f$? **A:** Not an admissible solution.
**Q:** Tangent condition $Ap=0$? **A:** Direction does not pierce active constraint boundary.
**Q:** Box projection formula? **A:** $P(y)_i=\max(\ell_i,\min(y_i,u_i))$.
**Q:** Projected update? **A:** $x_{k+1}=P_\Omega(x_k-\alpha\nabla f)$.
**Q:** Breakpoint when $g_i<0$ and upper bound $u_i$? **A:** $t_i=(x_i-u_i)/g_i$.
**Q:** Cauchy point? **A:** First segment interior minimum along projected path.
**Q:** Why stillness $\neq$ done? **A:** Need optimality signs, not just zero movement.
**Q:** Active set purpose? **A:** Identifies fixed coordinates; optimise remaining subspace.
**Q:** $P(2,4)$ with $u_2=3$? **A:** $(2,3)$ — clip only violating coordinate.

## One-line summary
Gradient projection takes the downhill step then maps it into the feasible set — piecewise linear projected paths, breakpoint line searches to the Cauchy point, and dual tests separate "cannot move" from "optimal."


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **P-R-O-J-E-C-T** (Gradient Projection)
- **P**ush downhill along $-\nabla f(x)$ (unconstrained steepest descent).
- **R**eturn to the feasible box/set via Euclidean projection $P_\Omega(x - \alpha \nabla f(x))$.
- **O**nly violating coordinates get clipped (e.g., $x_i > u_i \implies u_i$).
- **J**umps along the piecewise-linear projected path hit **breakpoints** where variables hit bounds.
- **E**xact line search along the path stops at the **Cauchy point** (first local min on the projected arc).
- **C**heck dual/KKT signs: $\nabla f_i \ge 0$ at lower bound $l_i$, $\nabla f_i \le 0$ at upper bound $u_i$.
- **T**wo-stage payoff: active set identifies fixed bounds, then optimise the free subspace.

### Quick Memory Hooks
| Concept | Mnemonic / Visual Hook |
| :--- | :--- |
| **Step $\to$ Project** | **Walk then Wall-hug**: step $-\nabla f$, then snap back onto $\Omega$. |
| **Cauchy Point** | **First valley on the kinked path**: guarantees sufficient decrease without solving the full subproblem. |
| **Blocked vs Optimal** | **Sign test**: if the gradient pushes *into* the bound, you're optimal on that coordinate; if it pulls *away*, release it. |
