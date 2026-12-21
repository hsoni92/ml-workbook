# Week 12: Nonlinear and Convex Optimisation

## Where this fits
Week 11 ended with a penalised model, LASSO, and the remark that it can be solved to a global minimum because the objective is convex. This week explains what convexity is and why it carries that guarantee, then widens the scope from the problems seen so far to general nonlinear programmes: objectives or constraints that are curved. The question is: given a nonlinear model, how do we recognise whether a computed answer can be trusted, and how do we read it? The answer is a routine of classifying the model, checking every constraint, applying the optimality conditions, and matching the strength of the conclusion to the structure of the problem. This is the last note, so it also ties the course together (see "How the whole course fits together").

Two models run through the note. The first is a firm choosing safety stock under an exponential shortage-risk limit, used to learn convex sets and functions. The second is an investor's portfolio with a budget, a no-short-selling rule and a quadratic risk limit, used for constraints, KKT conditions and interpretation.

## What you will learn
- Test whether a set or function is convex, and say why a convex model has no false local minima.
- Classify a model as an LP, NLP, quadratic, QCQP, separable or convex problem.
- Recognise nonlinear constraints and check feasibility as a joint property.
- State the KKT conditions and use slack and complementary slackness to read which limits bind.
- Follow a formulate, classify, select, compute, verify and interpret workflow, and match the claim to the structure.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Convex set | Contains the whole line segment between any two of its points | A disk, a rectangle, a half-space |
| Convex function | Chord between two graph points lies on or above the graph | $x^2$, $e^x$, $\lvert x\rvert$ |
| Local minimum | Best feasible point in a small neighbourhood | A valley floor |
| Global minimum | No other feasible point is better | The lowest valley overall |
| NLP (nonlinear programme) | A model with a nonlinear objective, constraint, or both | Portfolio variance limit |
| QCQP | Quadratically constrained quadratic programme | Quadratic objective and quadratic constraints |
| Slack | Unused room in an inequality, $b_i-g_i(x)$ | Risk allowed minus risk taken |
| KKT conditions | Stationarity, primal feasibility, dual feasibility, complementary slackness | Optimality checklist |
| Hessian | Matrix of second derivatives; positive semidefinite (PSD) means $v^{\mathsf T}Hv\ge 0$ for all $v$ | $\nabla^2 f$ |

## Part 1: Convexity, the property that makes local answers global

### Convex sets
A set $S$ is convex if the segment joining any two points of $S$ lies entirely in $S$: for all $x,y\in S$ and $\lambda\in[0,1]$,
$$\lambda x+(1-\lambda)y\in S.$$
Here $\lambda=0$ gives $y$, $\lambda=1$ gives $x$, and values between trace the segment. The test must hold for every pair and the whole segment, not only the midpoint. A disk, a rectangle and a half-space are convex. One counterexample is enough to disprove convexity: the set $\{x:\lvert x\rvert\ge 1\}$ contains $-1$ and $1$ but not their midpoint $0$, so it is not convex.

Three facts let us build convex sets from pieces. The intersection of any collection of convex sets is convex, so adding convex constraints keeps the feasible region convex. An affine equality $Ax=b$ is convex, and a linear inequality $a^{\mathsf T}x\le b$ defines a convex half-space.

### Running example: safety stock
A firm picks stock levels $s_1,\dots,s_m$. Holding stock costs $h_i$ per unit, and more stock lowers shortage risk, so
$$\min\sum_i h_is_i\quad\text{s.t.}\quad\sum_i d_ie^{-\beta_is_i}\le\delta,\; s_i\ge 0,$$
where $d_i$ and $\beta_i$ are positive risk parameters and $\delta$ is the permitted total risk. The non-negativity region is an intersection of half-spaces. The risk constraint is a sublevel set (points where a function is at most a given value) of $\sum_id_ie^{-\beta_is_i}$, which is a positive weighted sum of exponentials. To see it is convex in one term, $\frac{d^2}{ds^2}\bigl(de^{-\beta s}\bigr)=d\beta^2e^{-\beta s}>0$. So the sublevel set is convex, and the feasible region, an intersection of convex sets, is convex. That settles the shape of the feasible region; the next step is the objective.

### Convex functions
A function $f$ is convex on a convex domain if for all $x,y$ and $\lambda\in[0,1]$
$$f\bigl(\lambda x+(1-\lambda)y\bigr)\le\lambda f(x)+(1-\lambda)f(y).$$
Geometrically the chord joining two graph points lies on or above the graph. Strict convexity needs strict inequality for $x\ne y$ and $0<\lambda<1$. An affine function gives equality, so it is both convex and concave.

Quick check for $f(x)=x^2$ with $x=0$, $y=2$, $\lambda=0.5$: the left side is $f(1)=1$, the right side is $0.5(0)+0.5(4)=2$, and $1\le 2$.

Two tests for differentiable functions:
- First order: $f(y)\ge f(x)+\nabla f(x)^{\mathsf T}(y-x)$, so the tangent is a global underestimator.
- Second order: $\nabla^2f(x)\succeq 0$ (PSD) throughout an open convex domain; in one variable, $f''(x)\ge 0$.

| Function | Convex? | Reason |
| --- | --- | --- |
| $3x+2$ | Convex and concave | Affine, equality in the definition |
| $x^2+bx+c$, $e^x$, $-\ln x$ ($x>0$) | Convex | Nonnegative second derivative |
| $\lvert x\rvert$ | Convex | Convex though not differentiable at 0 |
| Nonnegative weighted sum of convex functions | Convex | Operation preserves convexity |

The absolute value matters because it is the LASSO penalty from week 11, which is why LASSO is convex.

### Why this guarantees global optimality
Consider $\min f(x)$ subject to $g_i(x)\le 0$ and $Ax=b$. If $f$ and every $g_i$ are convex, the feasible region is convex and every local minimum is a global minimum: a locally optimal point cannot be worse than any other feasible point. For maximisation, the requirement is a concave objective over a convex set. So verifying convexity before choosing a method tells us how far to trust the answer. Next we look at what happens when convexity is absent or not yet established.

## Part 2: Nonlinear programmes and why they are harder

### From linear to nonlinear
An LP needs a linear objective and linear constraints. A nonlinear programme allows a nonlinear objective, nonlinear constraints or both, and one nonlinear piece is enough:
$$\min f(x)\quad\text{s.t.}\quad g_i(x)\le 0,\; i=1,\dots,m,\; x\in\mathbb{R}^n .$$
The safety-stock model is an NLP even though its objective is linear, because the risk constraint is exponential. Nonlinear objectives from the portfolio model: variance $x^{\mathsf T}Qx$ (with $x$ the allocation and $Q$ the covariance matrix of returns), standard deviation $\sqrt{x^{\mathsf T}Qx}$; and from facility location, total distance $\sum_i\lVert x-c_i\rVert$.

### Common structures
Classify the objective and every constraint separately before choosing an approach.

| Structure | Objective | Constraints |
| --- | --- | --- |
| General nonlinear | May be nonlinear | May be nonlinear |
| Unconstrained | Any | None |
| Linearly constrained | Nonlinear | Linear |
| Quadratic | Quadratic | Linear |
| QCQP | Quadratic | Quadratic |
| Separable | Sum of single-variable functions, $\sum_if_i(x_i)$ | As specified |
| Convex | Convex (for minimisation) | Convex inequalities, affine equalities |

The portfolio model $\max\mu^{\mathsf T}x$ s.t. $e^{\mathsf T}x=1$, $x^{\mathsf T}Qx\le\rho^2$, $x\ge 0$ has a linear objective and one quadratic constraint (here $\mu$ holds expected returns, $e$ is a vector of ones and $\rho$ is the risk limit on standard deviation).

```mermaid
flowchart TD
LP[Linear programming] --> NLP["Nonlinear if any objective or constraint is nonlinear"]
NLP --> C["Convex NLP: local minimum is global"]
NLP --> NC["Non-convex NLP: several local minima possible"]
```

### The challenges
Linear constraints give straight boundaries; nonlinear ones give curved or irregular boundaries. The feasible set is $F=\{x:g_i(x)\le 0\}$, and a point violating one constraint is infeasible.

A local minimum has no better feasible point in a small neighbourhood; a global minimum is no worse than any feasible point. In a non-convex NLP there can be several local minima and the starting point may decide which one a numerical method finds. In the convex case they coincide. So before accepting a numerical answer ask:

| # | Question | Why |
| --- | --- | --- |
| 1 | Is it feasible on every constraint? | A violating point cannot be a decision |
| 2 | Does it satisfy the optimality conditions? | KKT mixes feasibility and optimality |
| 3 | Is it local, or can global optimality be shown? | Only convexity upgrades local to global |
| 4 | How does it respond to input changes? | Costs, demand or risk limits may change |

Questions 1 and 2 need constraints and conditions to be written precisely, which is next.

## Part 3: Nonlinear constraints and the KKT conditions

### Types of constraints
In general $g_i(x)\le 0$ for $i=1,\dots,m$ and $h_j(x)=0$ for $j=1,\dots,p$. An inequality permits one side of a boundary; an equality requires exact equality. A constraint is nonlinear if its function is nonlinear in $x$. Form and linearity are separate: $e^{\mathsf T}x=1$ is an equality but is linear.

| Portfolio / inventory constraint | Form | Linear or nonlinear |
| --- | --- | --- |
| $e^{\mathsf T}x=1$, full investment | Equality | Linear |
| $x^{\mathsf T}Qx\le\rho^2$, risk limit | Inequality | Nonlinear (quadratic) |
| $x\ge 0$, no short selling | Inequality | Linear |
| $\sum_id_ie^{-\beta_is_i}\le\delta$, inventory risk | Inequality | Nonlinear (exponential) |

Other nonlinear forms are polynomials of degree above one, and products or ratios of variables. Feasibility is a joint property: a portfolio meeting the risk limit but breaking the budget is infeasible, and so is one meeting the budget but breaking the risk limit. Only feasible portfolios can be compared on return.

### Slack and multipliers
For $g_i(x)\le b_i$, slack is $b_i-g_i(x)\ge 0$. A binding constraint has zero slack; a nonbinding one has positive slack. Each inequality gets a multiplier $y_i\ge 0$ (the dual variable of week 10), and complementary slackness requires $y_i\,[b_i-g_i(\bar x)]=0$: positive slack forces a zero multiplier, a positive multiplier means the constraint binds, but a binding constraint can still have a zero multiplier.

### The KKT conditions
At a candidate $\bar x$ with multipliers $y_i$ the KKT (Karush-Kuhn-Tucker) conditions are:

| Condition | Statement | Checks |
| --- | --- | --- |
| Stationarity | $\nabla f(\bar x)+\sum_iy_i\nabla g_i(\bar x)=0$ | Objective and constraint gradients balance |
| Primal feasibility | $g_i(\bar x)-b_i\le 0$ | Original constraints hold |
| Dual feasibility | $y_i\ge 0$ | Multipliers are nonnegative |
| Complementary slackness | $y_i[b_i-g_i(\bar x)]=0$ | Nonbinding constraints have zero multiplier |

Equality constraints add multipliers with no sign restriction. For a convex problem under suitable regularity conditions they characterise an optimum, and convexity makes it global. For a non-convex problem they generally identify only a local candidate. These are the same checks as week 10's four stopping conditions, now stated for a finished answer.

## Part 4: Compute, verify, interpret

### Workflow
1. Formulate: variables, parameters, objective, constraints and bounds.
2. Classify: convexity, separability, constraint structure.
3. Select: KKT-based analysis, or a piecewise-linear LP approximation where applicable.
4. Compute a candidate solution or approximation.
5. Verify every original constraint, then read the objective and variables.

Piecewise-linear approximation applies to a separable convex objective $f(x)=\sum_if_i(x_i)$: choose breakpoints for each variable, evaluate $f_i$ there, replace each curve by segments and solve the resulting LP. It is an approximation whose quality depends on the range and spacing of breakpoints. For $f(x)=x^2$ on $[0,2]$ with breakpoints $0,1,2$ (values $0,1,4$), the approximation at $x=1.5$ is $\frac{1+4}{2}=2.5$ versus the true $2.25$, and at $x=0.5$ it is $0.5$ versus $0.25$. It overestimates between breakpoints (the chord lies above a convex graph), and adding breakpoints shrinks the error.

### Worked example: the portfolio
Two assets, expected returns $\mu=(0.10, 0.06)$, risk limit $\rho=0.15$ so $\rho^2=0.0225$, and covariance matrix (variances of the two assets; no covariance):

$$Q = \begin{pmatrix}0.04 & 0 \\ 0 & 0.01\end{pmatrix}.$$

Weights $x=(t, 1-t)$ satisfy the budget; $x\ge 0$ means $0\le t\le 1$.

Step 1, classify. $Q$ is diagonal with positive entries, so it is PSD and $x^{\mathsf T}Qx$ is convex; its sublevel set is convex. Return is linear, so maximising it is maximising a concave function over a convex set: a convex problem, and a KKT point will be global.

Step 2, the risk constraint along the budget line:
$$0.04t^2+0.01(1-t)^2=0.05t^2-0.02t+0.01\le 0.0225\;\Longrightarrow\; t^2-0.4t-0.25\le 0,$$
so $t\le\frac{0.4+\sqrt{0.16+1}}{2}=\frac{0.4+1.0770}{2}\approx 0.7385$.

Step 3, return is $0.06+0.04t$, increasing in $t$, so the best feasible point is $t\approx 0.7385$: $\bar x\approx(0.7385,\,0.2615)$, return $\approx 0.0895$.

Step 4, test candidates. $x=(0.9,0.1)$ has return $0.096$ but variance $0.0324+0.0001=0.0325>0.0225$, so it is infeasible and its higher return is meaningless. $x=(0.5,0.5)$ has variance $0.0125$, slack $0.0225-0.0125=0.01>0$, return $0.08$: feasible, not binding, and not optimal.

Step 5, verify and read slack. At $\bar x$: budget $0.7385+0.2615-1=0$; variance $=0.0225$, slack 0, so the risk limit binds; both weights positive, so the non-negativity multipliers are zero; standard deviation $=\sqrt{0.0225}=0.15$.

Step 6, KKT. Write the problem as $\min -\mu^{\mathsf T}x$, with multiplier $\nu$ for the budget and $y$ for the risk constraint $x^{\mathsf T}Qx-\rho^2\le 0$. Stationarity: $-\mu+\nu e+2yQ\bar x=0$, that is
$$-0.10+\nu+0.08\,y\,\bar x_1=0,\qquad -0.06+\nu+0.02\,y\,\bar x_2=0.$$
Subtract: $-0.04+y(0.08(0.7385)-0.02(0.2615))=0$, so $y=\frac{0.04}{0.05385}\approx 0.743$, then $\nu=0.06-0.743(0.02)(0.2615)\approx 0.0561$. Check the first equation: $-0.10+0.0561+0.743(0.08)(0.7385)=-0.10+0.0561+0.0439=0$. Also $y\ge 0$ and $y\cdot\text{slack}=0$. All four conditions hold; with convexity, this is the global optimum. The positive $y$ says the risk limit is what holds return down.

Interpretation: the weights are allocation proportions, $\mu^{\mathsf T}\bar x\approx 0.0895$ is the return implied by the model and its input estimates, and it has meaning only together with feasibility and risk.

### Matching the claim to the structure

| Model | KKT satisfied | Conclusion |
| --- | --- | --- |
| Convex objective, convex feasible region | Yes, under regularity conditions | An optimum; every local minimum is global |
| Non-convex | Yes | A local candidate only |
| Any model | A constraint violated | Infeasible, whatever the objective value |

## How the whole course fits together
The course ran in twelve steps, each solving a limit of the previous one.

| Weeks | Topic | What it added |
| --- | --- | --- |
| 1 | Optimization foundations | Variables, objective, constraints, feasibility |
| 2 to 3 | Linear programming, duality and sensitivity | Efficient solution of linear models; prices on constraints |
| 4 to 6 | Unconstrained optimisation, gradient descent, Newton's method | Iterative search using slope and curvature |
| 7 | Quadratic programming | Curved objectives with linear constraints |
| 8 to 9 | Gradient projection, reduced gradient | Keeping the search feasible under constraints |
| 10 | Primal-dual optimisation | Solving plan and prices together; residuals and merit functions |
| 11 | LASSO and regularisation | Complexity priced into the objective; tuned and evaluated on unseen data |
| 12 | Nonlinear and convex optimisation | Convexity, KKT, and how strong a conclusion a solution supports |

```mermaid
flowchart LR
A[LP and duality: shadow prices] --> B[Iterative search: gradient and Newton]
B --> C[Constrained methods: projection, reduced gradient]
C --> D[Primal-dual: residuals and merit]
D --> E[Penalised models: LASSO]
E --> F[Nonlinear and convex: classify, verify, claim]
```

Four threads run through all of it. Feasibility comes before the objective value. Multipliers and slack show which limits bind and what they cost. Convexity upgrades "the solver stopped" to "this is the global optimum". And a result is judged on more than one number: constraint residuals, optimality conditions and, for models fitted to data, performance on unseen data.

## Common mistakes
- Checking convexity of a set on one midpoint instead of all pairs.
- Treating a point as an answer when one constraint is violated.
- Reading KKT on a non-convex problem as a proof of global optimality.
- Calling a model linear because its objective is linear; one nonlinear constraint makes it an NLP.
- Assuming a binding constraint has a positive multiplier.
- Treating a piecewise-linear LP result as exact.
- Quoting the expected return before checking budget and risk.
- For maximisation, requiring a convex rather than a concave objective.

## Quick recall
**Q:** Convex set in words? **A:** Every segment between two points of the set stays in the set.
**Q:** Why is the inventory feasible set convex? **A:** Half-spaces intersected with a sublevel set of a convex exponential sum.
**Q:** Linear objective but still an NLP? **A:** A nonlinear constraint such as the exponential risk limit.
**Q:** QCQP versus quadratic programme? **A:** A QCQP has quadratic constraints too.
**Q:** Convex minimisation and a local minimum? **A:** It is global.
**Q:** Is a piecewise-linear LP exact? **A:** No, it approximates; accuracy depends on breakpoints.

## One-line summary
Classify nonlinear models, use convexity so local solutions are global, enforce every constraint before interpreting the objective, and read results with the same duality and validation discipline used throughout the course.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C-O-N-V-E-X** (Nonlinear & Convex Optimisation)
- **C**onvex sets contain every line segment between any two points in the set.
- **O**ne bowl, one bottom: for convex minimisation, every local minimum is global.
- **N**onlinear programmes (NLPs) can have curved objectives or constraints; watch for local traps.
- **V**erify feasibility first, then KKT (global only under convexity).
- **E**xploit structure: piecewise-linear LP approximates curves, but accuracy depends on breakpoints.
- **X**-ray the output: read the allocation, slack and multipliers, and the strength of the claim together.

### Quick Memory Hooks
| Concept | Hook |
| :--- | :--- |
| Convexity superpower | Local = global: no false valleys in convex minimisation |
| Piecewise-linear LP | Connect the dots: fast, but only as good as its breakpoints |
| Course arc | Foundations, LP and prices, search (gradient, Newton), QP, feasible methods (projection, reduced gradient), primal-dual, penalties (LASSO), convex NLP |
