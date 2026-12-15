# Week 9: Reduced Gradient Methods (GRG / RGM)

## Where this fits
Week 8 handled constraints by letting the gradient step wander and then projecting it back into the feasible region. This week uses the constraints instead of repairing after them. If an equation ties some variables to others, those variables are not really free: choose the others and the equation settles them. Searching over only the free ones is a smaller, simpler problem.

The week answers: **how can equality constraints reduce the number of variables we search over, and how do we still move downhill while never leaving the feasible set?** The tool is the reduced gradient, the slope of the objective measured only along moves the constraints allow. It extends to nonlinear problems as the Generalised Reduced Gradient (GRG) method. Week 10 moves on to primal-dual methods, which treat the constraint prices (multipliers) as unknowns alongside the variables.

## What you will learn
- Split variables into basic and nonbasic ones and explain why the search lives in a reduced space.
- Compute the reduced gradient as a direct effect plus an indirect effect through the basic variables.
- Derive $\mathrm{d}y/\mathrm{d}x = -B^{-1}N$ and use it to form $\nabla F$.
- Describe the full algorithm: feasible start, direction, bounded line search, re-solving the basic variables, change of basis.
- Choose stopping rules, count computational cost honestly, and read a case study without over-claiming.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Equality constraint $g_i(X) = 0$ | An equation the variables must always satisfy | $w_1 + w_2 = 1$ |
| Basic variables $y$ | Variables determined by the equality constraints once the others are chosen | $w_2 = 1 - w_1$ |
| Nonbasic variables $x$ | The independent variables; the search moves them | $w_1$ |
| Reduced space | The space of the nonbasic variables alone | One dimension instead of two |
| Reduced gradient | Slope of the objective along feasible moves | $\nabla F$ |
| Basis matrix $B$ | Derivative of the constraints with respect to the basic variables | $\partial g/\partial y$ |
| Nonsingular | Invertible; its determinant is not zero | Needed so $y$ depends on $x$ |
| Change of basis | Swapping a basic variable that hit a bound with a nonbasic one | See Part 3 |
| MAPE | Mean Absolute Percentage Error, a forecast-error measure | Steel price forecasts |
| Convex combination | Weighted average with non-negative weights summing to one | $w_1 f_1 + w_2 f_2$ |

## Part 1: Constraints reduce the number of free knobs

**Running example.** A firm that depends on steel has two price forecasts: one from an ARIMA-TF model (which captures linear dynamic relationships) and one from an Artificial Neural Network (ANN, which captures nonlinear relationships). The two carry different information, so a blend is useful. The question is how much weight to give each. In the restricted model the weights cannot be negative and must add up to one, and the firm wants to minimise a forecast-error measure such as MAPE. This is a constrained optimisation problem and it is the thread for the whole week.

The general problem is

$$ \min f(X) \quad \text{s.t.}\quad g_i(X) = 0,\; i = 1,\dots,m, \qquad \ell_i \le X_i \le u_i,\; i = 1,\dots,n, $$

where $X$ is the vector of all variables, $f$ the objective, $g_i$ the equality constraints and $\ell_i, u_i$ the bounds on variable $X_i$. The equalities create relationships among the variables, so some can be determined from the others. Think of two people on a seesaw with a fixed total: push one side down and the other must rise. You choose one side; the other follows.

| Role | Symbol | Job |
| --- | --- | --- |
| Basic variables | $y$ | Selected to satisfy the binding equalities; determined by the other variables |
| Nonbasic variables | $x$ | The independent degrees of freedom; the algorithm searches over these alone |

The effective dimension of the problem falls: the search runs in a **reduced space** over fewer variables.

**The steel weights as the simplest case.** With weights $w_1$ (ARIMA-TF) and $w_2$ (ANN), the model needs $w_1 + w_2 = 1$ and $w_1, w_2 \ge 0$. In the plane of all pairs $(w_1,w_2)$ only the segment between $(1,0)$ and $(0,1)$ is feasible. Choose $w_1$ as nonbasic and $w_2$ as basic. The constraint gives $w_2 = 1 - w_1$, so the algorithm searches over $w_1$ alone and $w_2$ follows. The bounds stop the search from passing 0 or 1. Two variables have become one search variable.

We know which variables to search over. Next we need to know the slope of the objective in that reduced space, because the ordinary gradient gives the wrong answer there.

## Part 2: The reduced gradient

The full gradient $\nabla f$ says how $f$ changes with each variable taken separately. But a nonbasic variable cannot change while the basic variables stay fixed: the basic variables must move to keep $g = 0$. The reduced gradient therefore combines two effects. For one nonbasic $x$ and one basic $y$,

$$ \nabla_R f = \nabla_x f + \left(\frac{\partial y}{\partial x}\right)^{\!\top}\nabla_y f. $$

| Term | Meaning |
| --- | --- |
| $\nabla_x f$ | Direct effect: how $f$ changes when $x$ moves with $y$ held fixed |
| $(\partial y/\partial x)^\top\nabla_y f$ | Indirect effect: how $f$ changes because $y$ must respond to keep the constraint true |

**Steel example.** With $y = w_2 = 1 - w_1$ we have $\partial y/\partial x = -1$. Writing $f(w_1, w_2)$ for MAPE, the reduced gradient is
$$ \nabla_R f = \frac{\partial f}{\partial w_1} - \frac{\partial f}{\partial w_2}. $$
Raising $w_1$ by a small amount also lowers $w_2$ by the same amount, and the formula accounts for both. If this is negative, increasing $w_1$ lowers MAPE.

Part 3 shows how to get $\partial y/\partial x$ when the constraint is not as simple as $w_1 + w_2 = 1$.

## Part 3: The algorithm

### The basis matrix and the formula for the reduced gradient
Write the constraints as $g(y, x) = 0$. Let $B = \partial g/\partial y$ (the basis matrix) and $N = \partial g/\partial x$. If $B$ is nonsingular, the implicit function theorem says $y$ can be treated locally as a function of $x$. The problem then becomes a reduced objective

$$ F(x) = f\big(y(x), x\big) \quad\text{subject only to the bounds on } x. $$

To find how $y$ responds, differentiate $g(y(x), x) = 0$ with respect to $x$:

$$ B\,\frac{\mathrm{d}y}{\mathrm{d}x} + N = 0 \quad\Rightarrow\quad \frac{\mathrm{d}y}{\mathrm{d}x} = -B^{-1}N. $$

The chain rule on $F$ gives the reduced gradient

$$ \nabla F(x) = \nabla_x f - N^\top (B^{-1})^\top \nabla_y f. $$

This is the formula of Part 2 with $\partial y/\partial x$ replaced by $-B^{-1}N$. It is the gradient of the reduced objective, not of the original one.

### Worked example
Minimise $f(x,y) = x^2 + y^2$ subject to $g(x,y) = x + y - 2 = 0$, starting at the feasible point $(2,0)$.
1. Basis: $B = \partial g/\partial y = 1$ (nonsingular), $N = \partial g/\partial x = 1$. So $\mathrm{d}y/\mathrm{d}x = -1$.
2. $\nabla_x f = 2x$, $\nabla_y f = 2y$. Reduced gradient: $\nabla F = 2x - (1)(1)(2y) = 2x - 2y$. At $(2,0)$ it is $4$.
3. Descent direction on $x$: $d = -\nabla F = -4$.
4. Move $x(\alpha) = 2 - 4\alpha$. Re-solve the constraint at each trial: $y(\alpha) = 2 - x(\alpha) = 4\alpha$.
5. Line search: $F(\alpha) = (2-4\alpha)^2 + (4\alpha)^2$, so $F'(\alpha) = -8(2-4\alpha) + 32\alpha = 64\alpha - 16 = 0$ gives $\alpha = \tfrac14$.
6. New point: $x = 1$, $y = 1$. Check: $\nabla F = 2(1) - 2(1) = 0$, so we stop. Both feasibility ($1 + 1 = 2$) and optimality hold.

Now suppose we also required $y \le 0.5$. In step 4, $y(\alpha) = 4\alpha$ reaches $0.5$ at $\alpha = 0.125$ (so $x = 1.5$), before the line-search optimum. A basic variable has hit a bound, which triggers the basis change described next.

### The full loop

| Step | Action |
| --- | --- |
| 1 | Start from a feasible point and a valid basic/nonbasic partition |
| 2 | Solve the equalities for the current basic variables |
| 3 | Compute the reduced gradient and a descent direction $d$ for the nonbasic variables |
| 4 | Do a bounded one-dimensional search for the step size $\alpha$ |
| 5 | Recalculate the basic variables; if one reaches a bound, change the basis |
| 6 | Test the point for optimality; repeat until the conditions hold |

```mermaid
flowchart TD
A[Feasible start and valid basis] --> B[Solve for basic y]
B --> C["Reduced gradient and descent direction d"]
C --> D["Line search: x = x + alpha d within bounds"]
D --> E[Re-solve equalities for y at each trial]
E --> F{Basic variable at a bound?}
F -->|yes| G[Change basis]
F -->|no| H{Stop?}
G --> B
H -->|no| B
H -->|yes| I[Report solution]
```

### Change of basis
From a feasible point the nonbasic variables move as $x(\alpha) = x + \alpha d$. If a basic variable reaches a bound, the partition may no longer give a valid reduced problem. That variable leaves the basis (becomes nonbasic), an admissible nonbasic variable not at a bound enters, and a new reduced objective and reduced gradient are built. This preserves feasibility as the active bounds change without abandoning the problem.

The steps above assumed that every trial point stays feasible. Part 4 says exactly how that is enforced.

## Part 4: Staying feasible at every step

A better objective value is only half the task; every new point must also satisfy the constraints. The idea is the opposite of Week 8: never repair a broken constraint after the step, only accept trial points that already satisfy the equalities and bounds. It is like a tightrope: each foot placement must balance, you do not step off and climb back up.

**Starting conditions.**
- A feasible starting point.
- A valid basis: $B$ nonsingular, so the reduced representation exists locally.
- A nondegeneracy assumption: basic variables sit away from their bounds so they can adjust as the nonbasic ones move.

**One iteration, protected at each stage.**

| Order | Stage | What it protects |
| --- | --- | --- |
| 1 | Start from a feasible point and a valid basis | A nonsingular $B$ |
| 2 | Choose a direction for the nonbasic variables | Movement only in the true degrees of freedom |
| 3 | Select a step that respects the nonbasic bounds | Nonbasic variables stay within limits |
| 4 | Solve the (possibly nonlinear) equalities for the basic variables | Every trial point satisfies the equalities |
| 5 | Check basic bounds, change basis if one is reached, test optimality | The search continues as active bounds change |

In the line search, each trial $\alpha$ requires solving $g(y(\alpha), x(\alpha)) = 0$ again for $y$, then checking all bounds. The search compares objective values only at feasible trial points, because a better objective at an infeasible point is useless for a constrained decision. If the equalities are nonlinear, the re-solve is itself a root-finding step (Newton's method from week 6 is the usual tool).

With a method that is always feasible, the remaining questions are when to stop and what it costs.

## Part 5: Convergence and computational cost

The method produces a sequence of feasible points $x_{k+1} = x_k + \alpha_k d_k$, with the basic variables recovered from the equalities. Two questions are asked together: **convergence** (are the iterations heading to a solution?) and **performance** (how much time and computation does each iteration take?). A method that converges reliably at excessive cost may be impractical; a fast but unreliable one may be unsuitable.

**Stopping evidence.** Near a solution the reduced gradient becomes small and the objective barely changes. Three measures are used, combined rather than relied on singly, plus a safeguard:

$$ \|\nabla F(x_k)\| \le \varepsilon_g, \qquad |F(x_{k+1}) - F(x_k)| \le \varepsilon_f, \qquad \|x_{k+1} - x_k\| \le \varepsilon_x, $$

and a maximum-iteration limit. Here $\varepsilon_g, \varepsilon_f, \varepsilon_x$ are tolerances chosen by the designer. Too strict wastes computation and runtime; too loose stops before the parameters have stabilised.

**Counting the real cost.** Iteration count alone misleads, because each iteration may evaluate the objective and its derivatives and solve for the basic variables, and a nearly singular basis causes numerical trouble.

| Check | Question |
| --- | --- |
| Solution quality | Is the final point feasible, and has the objective reached the desired level? |
| Iterations | How many were needed to meet the stopping criteria? |
| Evaluations | Function, gradient and constraint evaluations |
| Runtime | Overall effort, compared on the same hardware |

Implementation A may need 25 iterations and B only 15, yet B is not automatically cheaper if each of its iterations costs more. A good starting point can cut iterations, and a stable basis supports reliable progress.

## Part 6: Case study, combining steel price forecasts with GRG

Terregrossa and Sener (2023, *Cogent Economics and Finance*) combine two independently generated forecasts of monthly cold-rolled flat steel prices for Turkiye, February 2012 to November 2020. ARIMA-TF captures linear dynamics; the ANN models nonlinear relationships with iron ore, coking coal, capacity utilisation, CPI, GDP and industrial production. An in-sample regression (weighted least squares, WLS) showed both forecasts carry independent information (unrestricted coefficients about 0.365 and 0.642). The weights become GRG decision variables: minimise MAPE subject to $w_1 + w_2 = 1$ and $w_i \ge 0$, a convex combination. WLS regression is the conventional benchmark.

The data have 88 in-sample and 17 out-of-sample periods. Weights are estimated in sample (by WLS or by GRG minimising MAPE, with and without restrictions), applied out of sample, and judged by MAPE, Root Mean Squared Error (RMSE) and the Diebold-Mariano (DM), Harvey-Leybourne-Newbold (HLN) and Wilcoxon tests.

| Model (full-sample out-of-sample) | MAPE | RMSE | Weights (ARIMA-TF / ANN) |
| --- | --- | --- | --- |
| Constrained GRG | 6.13% | 43.66 | about 43% / 57% |
| Unrestricted GRG | 6.32% | 45.38 | about 38% / 62% |
| Constrained WLS | 6.52% | not reported | 0.375 / 0.625 (in sample) |
| ARIMA-TF alone | 6.68% | 42.68 | not applicable |
| ANN alone | 10.67% | 68.19 | not applicable |

In the second sub-segment, constrained GRG records a MAPE of 4.35%, and the weights change between sub-segments.

**What the evidence supports.** Constrained GRG has the lowest MAPE, but ARIMA-TF alone has the lower RMSE (42.68 against 43.66), so the measures disagree. The DM and HLN tests generally find ARIMA-TF similar to the combinations, ANN differs significantly from the others, and differences between GRG and WLS combinations are not statistically significant overall. GRG is an applicable method, not a universally dominant one. Lower numerical error is not automatically superior performance, and forecasts should be validated before they inform hedging decisions.

## How the pieces connect
Part 1 turns equalities into a partition of the variables. Part 2 defines the slope in the reduced space. Part 3 computes that slope from $B$ and $N$ and builds the loop. Part 4 explains how feasibility is kept at every trial, and Part 5 says when to stop and what the run costs. Part 6 applies it to the steel blend and shows why one error measure is never enough. Compared with week 8: projection repairs infeasible steps afterwards; reduced gradient methods never leave the feasible set in the first place.

## Common mistakes
- Using the plain gradient $\nabla_x f$ instead of the reduced gradient, forgetting that the basic variables must move.
- Forgetting that $B$ must be nonsingular for $y$ to be a function of $x$.
- Ignoring a basic variable that has hit a bound; the basis must change.
- Comparing objective values at infeasible trial points.
- Judging cost by iteration count only. Compare evaluations and runtime.
- Treating the lowest MAPE as proof of the best method; other measures and tests may disagree.

## Quick recall
**Q:** Why search over fewer variables than $n$? **A:** Equalities determine the basic variables from the nonbasic ones; only nonbasic variables are free.
**Q:** Why is $\nabla F \ne \nabla_x f$? **A:** The basic variables must move to keep $g = 0$, adding an indirect term through $\mathrm{d}y/\mathrm{d}x$.
**Q:** What must $B$ satisfy? **A:** It must be nonsingular so $y$ is locally a function of $x$.
**Q:** Sensitivity of the basics? **A:** $\mathrm{d}y/\mathrm{d}x = -B^{-1}N$.
**Q:** What if a basic variable hits a bound? **A:** Change the basis: swap basic and nonbasic roles and rebuild the reduced problem.
**Q:** Is 15 iterations always cheaper than 25? **A:** No; compare evaluations and runtime too.
**Q:** Constrained GRG had the lowest MAPE; is it the best method? **A:** Not necessarily; ARIMA-TF had the lower RMSE and the GRG/WLS differences were not significant.

## One-line summary
Partition the variables so the constraints fix the basic ones, optimise in the reduced space using the reduced gradient $\nabla F$, stay feasible at every trial step, and validate optimised results with more than one error measure.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **R-E-D-U-C-E** (Reduced Gradient / GRG)
- **R**esolve constraints by splitting variables into **basic** ($y$, dependent) and **nonbasic** ($x$, free).
- **E**liminate $y$ locally using $B^{-1}$ so you only steer $x$.
- **D**escent uses the **reduced gradient** $\nabla F = \nabla_x f - N^\top (B^{-1})^\top \nabla_y f$.
- **U**pdate $x$ downhill, then **restore feasibility** of $y$ at every trial step (root-finding if nonlinear).
- **C**hange basis if a basic variable hits its bound (swap it with a free nonbasic variable).
- **E**valuate cost by function evaluations and runtime, not iteration count alone, and validate forecasts on several error measures.

### Quick Memory Hooks
| Concept | Mnemonic / Visual Hook |
| :--- | :--- |
| **Variable split** | **B**asic = **B**ound by constraints; **N**onbasic = **N**avigators (free degrees of freedom). |
| **Feasibility rule** | **Never leave the surface**: every accepted GRG trial step is feasible. |
| **Evaluation trap** | **15 is not cheaper than 25** until you multiply iterations by evaluations per iteration. |
