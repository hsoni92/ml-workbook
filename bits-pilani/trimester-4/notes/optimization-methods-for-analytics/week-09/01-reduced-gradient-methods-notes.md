# Week 9: Reduced Gradient Methods (GRG / RGM)

## What you will learn
- How equality constraints shrink the true search space (basic vs nonbasic variables).
- The reduced gradient: direct plus indirect effects through basic variables.
- The full algorithm: basis matrix, line search, feasibility at every trial, basis change.
- Stopping, cost accounting, and the steel forecast combination case study.

## Constraints as degrees of freedom
**Simple idea:** If two things must always stay linked by an equation, you do not really have two free knobs—only one.

**Analogy:** Two people on a seesaw with a fixed total weight: push one down and the other must rise; you choose one side, the other follows.

- General form: minimise $f(X)$ subject to $g_i(X) = 0$, $i = 1,\ldots,m$, and bounds $l_i \le X_i \le u_i$.
- **Basic variables** $y$: chosen to satisfy binding equalities; determined by the rest.
- **Nonbasic variables** $x$: independent degrees of freedom; the search lives here.
- **Reduced space:** optimise over $x$ only; $y$ is implicit.

| Role | Variables | Job |
| --- | --- | --- |
| Basic | $y$ | Answer to constraints when $x$ moves |
| Nonbasic | $x$ | Carry the search direction |

**Gotcha:** The full gradient $\nabla f$ ignores how $y$ must move to keep $g=0$; improvement must use the **reduced** gradient along feasible moves.

## Steel weights: one equality, two weights
**Simple idea:** Combine two forecasts with weights $w_1 + w_2 = 1$, $w_i \ge 0$—search along a line segment, not the whole plane.

**Analogy:** Mixing two paints with fixed total volume: only the ratio is free; the second amount is whatever makes the cup full.

- Objectives like MAPE on combined forecast errors.
- Pick $w_1$ nonbasic, $w_2 = 1 - w_1$ basic; feasible set is segment from $(1,0)$ to $(0,1)$.
- Two variables, **one** effective degree of freedom.

For scalar pair $(x,y)$ with $g(x,y)=0$, reduced gradient (conceptually):
$$\nabla_R f = \nabla_x f + \left(\frac{\partial y}{\partial x}\right)^{\mathsf T} \nabla_y f$$

| Term | Meaning |
| --- | --- |
| $\nabla_x f$ | Direct effect of moving nonbasic $x$ |
| $(\partial y/\partial x)^{\mathsf T}\nabla_y f$ | Effect routed through basic $y$ |

## Basis matrix and the algorithm
**Simple idea:** Linearise constraints around the current point; solve for how basic variables must shift when nonbasic ones move.

**Analogy:** A marionette: nonbasic strings you pull; basic joints move so the puppet still obeys the wire geometry.

- Write $g(y,x)=0$; **basis matrix** $B = \partial g / \partial y$ must be **nonsingular**.
- Implicit function theorem: $B \,\mathrm dy/\mathrm dx + N = 0$ with $N = \partial g/\partial x$, so
  $$\frac{\mathrm dy}{\mathrm dx} = -B^{-1} N$$
- Reduced objective $F(x) = f(y(x), x)$; reduced gradient (standard form):
  $$\nabla F(x) = \nabla_x f - N^{\mathsf T}(B^{-1})^{\mathsf T} \nabla_y f$$

```mermaid
flowchart TD
A[Feasible start + valid basis] --> B[Solve for basic y]
B --> C[Compute reduced gradient / descent d]
C --> D[Line search: x <- x + alpha d within bounds]
D --> E[Re-solve equalities for y at each trial]
E --> F{Basic at bound?}
F -->|yes| G[Change basis]
F -->|no| H{Stop?}
G --> B
H -->|no| B
H -->|yes| I[Report solution]
```

| Step | Action |
| --- | --- |
| 1 | Feasible point, valid partition |
| 2 | Solve equalities for current $y$ |
| 3 | Reduced gradient and descent direction on $x$ |
| 4 | Bounded 1-D search for $\alpha$ |
| 5 | Update $y$; **change basis** if a basic variable hits a bound |
| 6 | Optimality test; repeat |

**Gotcha:** Hitting a basic bound invalidates the local reduced problem until you swap a basic variable out and bring a nonbasic one into the basis.

## Feasibility every iteration
**Simple idea:** Never "fix" a broken constraint after the step—only accept trial points that already satisfy equalities and bounds.

**Analogy:** Walking on a tightrope: each foot placement must balance; you do not step off and climb back up.

- Start **feasible**; keep **nonsingular** $B$ and usual nondegeneracy (basics not stuck on bounds).
- Trial: $x(\alpha) = x + \alpha d$ with $\alpha$ limited by nonbasic bounds.
- Each trial: solve $g(y(\alpha), x(\alpha)) = 0$ for $y$; check all bounds.
- Line search compares $f$ only at **feasible** trials.

**Gotcha:** A better objective at an infeasible point is useless for constrained decision-making.

## Convergence, cost, and the case study
**Simple idea:** Stop when feasible moves barely help; judge the run by total work, not iteration count alone.

**Analogy:** A taxi meter: fare is distance plus time, not "number of turns."

**Stopping (often combined):**
- $\|\nabla F(x_k)\| \le \varepsilon_g$
- $|F(x_{k+1}) - F(x_k)| \le \varepsilon_f$
- $\|x_{k+1} - x_k\| \le \varepsilon_x$
- Plus a max-iteration safeguard.

| Check | Question |
| --- | --- |
| Quality | Feasible? Objective at target? |
| Iterations | Enough to meet tolerances? |
| Evaluations | Functions, gradients, constraint solves |
| Runtime | Same hardware for fair compare |

**Terregrossa & Sener (2023) — steel prices (Turkiye):** minimise MAPE of convex combination $w_1 + w_2 = 1$, $w_i \ge 0$.

| Model (full sample OOS) | MAPE | RMSE | Notes |
| --- | --- | --- | --- |
| Constrained GRG | 6.13% | 43.66 | Weights ~43% / 57%; lowest MAPE |
| Unrestricted GRG | 6.32% | 45.38 | ~38% / 62% |
| Constrained WLS | 6.52% | — | ~0.375 / 0.625 in-sample |
| ARIMA-TF alone | 6.68% | **42.68** | Better RMSE than GRG |
| ANN alone | 10.67% | 68.19 | Weakest |

**Gotcha:** Lowest MAPE is not automatic dominance—ARIMA-TF wins RMSE; DM/HLN tests often do not separate GRG from WLS; validate before hedging decisions.

## Quick recall
**Q:** Why search over fewer variables than $n$? **A:** Equalities determine basics from nonbasics; only nonbasics are free.
**Q:** Why is $\nabla F \ne \nabla_x f$? **A:** Basics must move to preserve $g=0$; indirect term through $\mathrm dy/\mathrm dx$.
**Q:** What must $B$ satisfy? **A:** Nonsingular so $y$ is locally a function of $x$.
**Q:** What if a basic variable hits a bound? **A:** Change basis: swap basic/nonbasic roles and rebuild reduced problem.
**Q:** Is 15 iterations always cheaper than 25? **A:** No—compare evaluations and runtime per iteration.
**Q:** Constrained GRG had lowest MAPE—best method? **A:** Not necessarily; other metrics and tests disagree.

## One-line summary
Partition variables so constraints fix the basics, optimise in the reduced space with $\nabla F$, stay feasible at every trial step, and validate optimised forecasts with more than one error measure.


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **R-E-D-U-C-E** (Reduced Gradient / GRG)
- **R**esolve constraints by splitting variables into **Basic** ($x_B$, dependent) and **Non-basic** ($x_N$, free).
- **E**liminate $x_B$ locally using $B^{-1}$ so you only steer $x_N$.
- **D**escent uses the **reduced gradient** $\nabla F(x_N) = \nabla_{x_N} f - \nabla_{x_B} f \, B^{-1} N$.
- **U**pdate $x_N$ downhill, then **restore feasibility** of $x_B$ at every trial step (Newton/root-find if nonlinear).
- **C**hange basis if a basic variable hits its bound (swap it with a free non-basic).
- **E**valuate cost by **function evaluations & runtime**, not iteration count alone—and validate forecasts on multiple error metrics.

### Quick Memory Hooks
| Concept | Mnemonic / Visual Hook |
| :--- | :--- |
| **Variable Split** | **B**asic = **B**ound by constraints; **N**on-basic = **N**avigators (free degrees of freedom). |
| **Feasibility Rule** | **Never leave the surface**: every accepted GRG trial step is feasible. |
| **Evaluation Trap** | **15 $\ne$ cheaper than 25**: always multiply iterations $\times$ evaluations per iteration. |
