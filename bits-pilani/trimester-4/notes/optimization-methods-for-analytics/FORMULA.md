# Optimization Methods for Analytics Formula Sheet (Numericals Focus)

Use this as a quick solve sheet. Start from the question "what am I being asked to do?", jump to the section in the table below, and read the weekly note linked there when a formula is not clear. Each formula has a "Use when" line (the situation it fits and what the symbols mean) and, where it matters, a "Watch out" line (a condition of validity or a common slip). Section 13 is a method picker, Section 14 gives step-by-step recipes with small worked examples (all arithmetic checked), and Section 15 is a pre-solve checklist.

## When do I use this? (jump table)

| If the question asks you to... | Go to | Weekly note |
| --- | --- | --- |
| Turn a word problem into variables, objective, constraints; check feasibility | Section 1 | [Week 1](week-01/01-optimization-foundations-notes.md) |
| Solve a linear program graphically or with simplex tableaus | Section 2, recipe 14.1 | [Week 2](week-02/01-linear-programming-notes.md) |
| Form a dual, read shadow prices, reduced costs, or decide whether to re-solve | Section 3 | [Week 3](week-03/01-duality-and-sensitivity-notes.md) |
| Find and classify a maximum or minimum of a smooth function with no constraints | Section 4, recipe 14.9 | [Week 4](week-04/01-unconstrained-optimization-notes.md) |
| Run gradient descent steps or tune the step size | Section 5, recipe 14.3 | [Week 5](week-05/01-gradient-descent-notes.md) |
| Run Newton steps or compare Newton with gradient descent | Section 6, recipe 14.4 | [Week 6](week-06/01-newtons-method-notes.md) |
| Solve a quadratic program, apply KKT, or fit least squares | Section 7, recipe 14.2 | [Week 7](week-07/01-quadratic-programming-notes.md) |
| Project a point or a step onto the feasible set (bounds, hyperplane) | Section 8, recipe 14.5 | [Week 8](week-08/01-gradient-projection-notes.md) |
| Handle equality constraints by splitting variables into basic and nonbasic | Section 9, recipe 14.6 | [Week 9](week-09/01-reduced-gradient-methods-notes.md) |
| Update primal and dual variables together, or build a merit function | Section 10, recipe 14.8 | [Week 10](week-10/01-primal-dual-optimization-notes.md) |
| Fit LASSO or ridge, soft-threshold, pick lambda | Section 11, recipe 14.7 | [Week 11](week-11/01-lasso-and-regularization-notes.md) |
| Decide whether a problem is convex, or certify a convex NLP optimum with KKT | Section 12, recipe 14.2 | [Week 12](week-12/01-nonlinear-convex-optimization-notes.md) |
| Not sure which method fits | Section 13 | [Mind map](mind-map.md) |

## Symbols used throughout

| Symbol | Meaning |
| --- | --- |
| $x$ (also $w$, $\beta$ in learning problems) | Decision vector: the quantities you choose (or the model coefficients you fit) |
| $f(x)$ (also $J(w)$, $P(x)$, $Z$) | Objective: cost or loss to minimise, or profit to maximise |
| $\nabla f$ | Gradient: vector of first partial derivatives; points in the direction of steepest increase |
| $H=\nabla^2 f$ | Hessian: symmetric matrix of second partial derivatives (curvature) |
| $\alpha$ | Step size or learning rate (a positive number) |
| $A,\ b,\ c$ | In an LP: constraint matrix, right-hand-side (resource) vector, objective (profit or cost) vector |
| $s_i$ | Slack: unused amount of constraint $i$ |
| $y$, $\lambda$, $\mu$ | Dual variables or multipliers: $y$ for LP resource prices, $\lambda$ for equality constraints (any sign), $\mu$ for inequality constraints ($\ge 0$ in the minimisation convention). Week 3 and Week 10 use $y$ or $\lambda$ for the same idea of a price |
| $\Omega$ | Feasible set: all points satisfying every constraint |
| $\varepsilon$ | Tolerance used in stopping tests |
| $\succeq 0$, $\succ 0$ | Positive semidefinite (all eigenvalues $\ge 0$), positive definite (all eigenvalues $>0$) |
| $\lVert x\rVert$ | Euclidean length of a vector; $\lVert x\rVert_1$ is the sum of absolute values |

Other symbols are defined where they first appear in a section.

## 0) Conventions used in this course

- Minimisation is the default for NLP; LP examples in Weeks 2-3 are written as maximisation with $\le$ constraints.
- Maximising $f$ is the same as minimising $-f$; a maximisation problem needs a concave objective for the "local is global" guarantee.
- KKT sign convention (Weeks 7 and 12): write each inequality as $g(x)\le 0$ (or $Cx+d\le 0$); the stationarity equation then **adds** multiplier times constraint gradient, and inequality multipliers satisfy $\ge 0$.

## 1) Week 1: Foundations, modelling, feasibility

Explained in [Week 1 note](week-01/01-optimization-foundations-notes.md). Conditions: Modelling formulas need no special conditions; the calculus shortcut needs a differentiable one-variable function.

- General optimisation model: $\min\ \text{or}\ \max\ f(x)$ subject to constraints on $x$
  - Use when: translating a word problem. Decision variables $x$ are what you control; parameters (costs, capacities, demands) are fixed inputs.
  - Watch out: decision variables are choices, not measured historical data.
- Feasible set: $\Omega=\{x:\ \text{all constraints hold}\}$
  - Use when: checking a candidate plan. Every optimal solution is feasible; many feasible solutions are not optimal.
  - Watch out: one violated constraint makes the whole plan infeasible, however good the objective looks.
- Binary choice (exactly one option): $x_1+x_2+x_3=1,\ x_i\in\{0,1\}$
  - Use when: yes/no decisions (route choice, computerise a function or not). $x_i=1$ means option $i$ is chosen.
  - Watch out: 0-1 variables are required when partial choices are meaningless.
- Transportation-style objective: $\min Z=\sum_i\sum_j c_{ij}x_{ij}$
  - Use when: $x_{ij}$ is the flow from source $i$ to destination $j$ and $c_{ij}$ is the unit cost (production plus freight).
- Capacity constraint: $\sum_j x_{ij}\le \text{cap}_i$; demand constraint: $\sum_i x_{ij}=\text{demand}_j$; non-negativity $x_{ij}\ge 0$
  - Use when: supply side is a limit ($\le$) and demand must be met exactly ($=$).
  - Watch out: swapping $\le$ and $=$ changes what "optimal" means.
- Positive part: $(x)^+=\max(x,0)$
  - Use when: a cost applies only on excess or shortfall, for example $(Q-D)^+$ for leftover stock and $(D-Q)^+$ for unmet demand.
- Expected total cost, single supplier: $\mathrm{TC}(Q)=m\,p\,\mathbb{E}[D]+(1-m)\,\mathbb{E}\big[s(Q-D)^++p(D-Q)^+\big]$
  - Use when: ordering quantity $Q$ before disruption and demand are known. $m$ is disruption probability, $D$ demand, $s$ holding cost, $p$ shortage penalty.
  - Watch out: $Q,I$ (order, backup capacity) are decisions; $m,p,s$ are parameters. The optimum $Q^*=\arg\min \mathrm{TC}(Q)$ must also lie in the feasible range (for example $0\le Q\le 300$).
- Univariate calculus shortcut: solve $f'(x)=0$, then check $f''(x)$ ($>0$ minimum, $<0$ maximum)
  - Use when: small one-variable models (pricing, average cost, rate curves).
  - Watch out: a critical point is only a candidate until second-order or boundary checks confirm it.

## 2) Week 2: Linear programming and simplex

Explained in [Week 2 note](week-02/01-linear-programming-notes.md). Conditions: Valid for linear objective and linear constraints only. The starting-basis and ratio-test rules below assume a maximisation with $\le$ constraints and $b\ge 0$.

- LP model (maximisation form): $\max\ c^\top x$ s.t. $Ax\le b,\ x\ge 0$
  - Use when: objective and every constraint are linear in $x$. Template for Solver, `linprog`, simplex.
  - Watch out: the model is incomplete without $x\ge 0$.
- LP standard form (mind map): $\min\ c^\top x$ s.t. $Ax=b,\ x\ge 0$
  - Use when: a method needs equalities; convert each $\le$ with a slack variable.
- Slack variable: $a_i^\top x+s_i=b_i,\ s_i\ge 0$, so $s_i=b_i-a_i^\top x$
  - Use when: turning $\le$ into $=$. $s_i$ is the unused amount of resource $i$.
  - Watch out: $s_i=0$ means binding (fully used); $s_i>0$ means spare capacity.
- Feasibility test for a point: substitute into every constraint
  - Use when: for example $2x+y\le 100,\ x+2y\le 80$; the point $(50,20)$ uses $120$ and $90$, so it is infeasible.
- Corner (vertex) from two active constraints: solve the $2\times 2$ system
  - Use when: graphical method. For $2x+y=100,\ x+2y=80$ the corner is $(40,20)$.
- Fundamental Theorem of LP: if an optimum exists, one occurs at an extreme point (corner)
  - Use when: you only need to evaluate the objective at corners, not at interior points.
- Initial basis: with all products at zero, slacks equal the right-hand sides ($s_i=b_i$)
  - Use when: starting simplex on a $\le$ problem with $b\ge 0$.
- Objective row: $Z-c^\top x=0$ (so a maximisation objective $x_1+2x_2$ appears as $-1,\,-2$ in the $Z$ row)
- Entering variable (max problem): most negative coefficient in the $Z$ row; stop when none is negative
  - Use when: choosing which variable to increase.
- Minimum ratio test: leaving row $=\arg\min\ \dfrac{\text{RHS}_i}{a_{i,\text{pivot}}}$ over rows with $a_{i,\text{pivot}}>0$
  - Use when: choosing which basic variable leaves so no resource is exceeded.
  - Watch out: only positive pivot-column entries are eligible.
- Pivot: divide the pivot row by the pivot element, then clear the pivot column in all other rows (including the $Z$ row)
- Reading the tableau: basic variables take the RHS values, non-basic variables are $0$, the $Z$ row RHS is the objective value

## 3) Week 3: Duality and sensitivity (shadow prices)

Explained in [Week 3 note](week-03/01-duality-and-sensitivity-notes.md). Conditions: Shadow prices, reduced costs and ranges hold only while the current optimal basis stays optimal; strong duality needs a feasible, bounded LP.

- Dual of a max problem: primal $\max\ c^\top x,\ Ax\le b,\ x\ge 0$ pairs with dual $\min\ b^\top y,\ A^\top y\ge c,\ y\ge 0$
  - Use when: pricing resources. $y_i$ is the price of resource $i$; $A\to A^\top$, $b$ and $c$ swap roles.
  - Watch out: inequality directions depend on the primal form; derive from the template.
- Dual of a min problem: primal $\min\ c^\top x,\ Ax\ge b,\ x\ge 0$ pairs with dual $\max\ b^\top y,\ A^\top y\le c,\ y\ge 0$
  - Use when: diet-type (cost minimisation) models.
- Shadow price (practical estimate): $y_i\approx\dfrac{\Delta Z^*}{\Delta b_i}$
  - Use when: value of one more unit of resource $i$ (garment example: $\dfrac{10012-10000}{25-24}=12$ per kg cotton).
  - Watch out: valid only while the optimal corner (basis) stays the same; extra units of a non-binding resource are worth $0$.
- Procurement rule: buy more of resource $i$ only if unit cost $<y_i$
- Strong duality: $c^\top x^*=b^\top y^*$
  - Use when: checking an optimal primal-dual pair, or recovering the optimum from the prices.
  - Watch out: holds when both problems are feasible (primal optimal exists).
- Weak duality (min convention): any feasible dual objective $\le$ any feasible primal objective. For a max primal with its min dual, feasible primal value $\le$ feasible dual value.
- Complementary slackness: $y_i\,s_i=0$
  - Use when: linking tableau slacks to prices. Positive slack implies $y_i=0$; $y_i>0$ implies $s_i=0$.
  - Watch out: slack $=0$ does not force $y_i>0$ (degenerate or non-biting constraint).
- Resource value of a product: $\text{value consumed}=y^\top a_j$ ($a_j$ is the column of product $j$)
- Reduced cost: $\bar c_j=c_j-y^\top a_j$
  - Use when: judging a product not in the plan (non-basic, quantity $0$). It becomes competitive only when its unit profit $c_j$ reaches at least the value of the resources it uses, $y^\top a_j$.
  - Example: profit $20$, resources worth $24$ gives $\bar c_j=20-24=-4$; the course quotes this as a gap of $4$ per unit, so profit must rise to at least $24$.
  - Watch out: the course quotes the gap as a positive "4" while the formula evaluates to $-4$; read the sign convention from the context. Reduced costs judge products; shadow prices judge resources. Use both.
- Range of optimality: interval of $c_j$ in which the current corner stays optimal
  - Use when: deciding whether to re-solve after a price change (example: profit $20,22,24$ keep the corner; at $26$ a new corner wins).
  - Watch out: the course states ranges conceptually; read them from solver output rather than deriving by hand.

## 4) Week 4: Unconstrained optimality conditions and convexity

Explained in [Week 4 note](week-04/01-unconstrained-optimization-notes.md). Conditions: Needs a differentiable $f$ (twice for the second-order test) and no constraints.

- Profit: $P(x)=R(x)-C(x)$
  - Use when: unconstrained business models; financing and spending costs sit inside $C(x)$.
- First-order condition (FOC): $\nabla f(x^*)=0$, in one variable $P'(x)=0$
  - Use when: finding candidates. For profit it means $R'(x)=C'(x)$ (marginal revenue equals marginal cost).
  - Watch out: FOC only locates candidates. $f(x)=x^3$ has $f'(0)=0$ but $x=0$ is neither a max nor a min.
- Second-order condition (SOC), one variable at stationary $x^*$: $P''(x^*)<0$ local maximum; $P''(x^*)>0$ local minimum; $P''(x^*)=0$ inconclusive
  - Use when: classifying a stationary point.
  - Watch out: SOC proves only local quality.
- Several variables: classify the stationary point by the Hessian $H$ (see Section 6): positive definite is a minimum, negative definite a maximum, indefinite a saddle
- Convex set: $x,y\in S,\ \theta\in[0,1]\Rightarrow \theta x+(1-\theta)y\in S$
  - Use when: checking a feasible region has no holes (segment between feasible points stays feasible).
- Global optimality chain (maximise concave profit): (1) $P'(x^*)=0$; (2) $P''(x^*)<0$; (3) $P''(x)<0$ for all feasible $x$; (4) therefore the local maximum is global
  - Watch out: without step (3), comparing neighbours (for example 70, 75, 80 lakh) proves only local superiority.
- Shape rule: minimise a convex function, or maximise a concave function; then any local optimum is global

## 5) Week 5: Gradient descent and step size

Explained in [Week 5 note](week-05/01-gradient-descent-notes.md). Conditions: Needs a differentiable objective; convergence depends on a suitable step size.

- GD update (minimise): $w_{k+1}=w_k-\alpha\nabla J(w_k)$
  - Use when: iterative first-order search. $w_k$ current parameters, $\nabla J$ direction of steepest increase, $\alpha>0$ the step length (learning rate).
  - Watch out: subtract the gradient to minimise.
- GD update (maximise): $w_{k+1}=w_k+\alpha\nabla J(w_k)$
- Mean squared error loss: $J=\dfrac{1}{N}\sum_{i=1}^{N}(y_i-\hat y_i)^2$
  - Use when: regression training loss.
- Least-squares gradient: $\nabla_\beta\ \dfrac{1}{2n}\lVert y-X\beta\rVert_2^2=-\dfrac{1}{n}X^\top(y-X\beta)$
  - Use when: GD on linear regression ($X$ is the $n\times p$ design matrix).
- Step-size behaviour: very small $\alpha$ is stable but slow; moderate $\alpha$ descends smoothly; too large $\alpha$ oscillates or diverges
  - Watch out: diagnose oscillation by checking $\alpha$ before blaming the model.
- Symptom guide: loss oscillates, reduce $\alpha$; loss flat, raise $\alpha$ or check gradients; loss rises, $\alpha$ too large or gradient bug
- Convergence signals: $\lVert\nabla J\rVert\le\varepsilon$; $\lvert\Delta J\rvert\le\varepsilon$; iteration budget used; target metric reached
  - Watch out: steps shrink automatically as $\lVert\nabla J\rVert$ shrinks; the gradient computation dominates cost per iteration.
- Ways to pick $\alpha$: trial on a validation loss curve, decay schedule, adaptive optimisers (AdaGrad, RMSProp, Adam)

## 6) Week 6: Hessian and Newton's method

Explained in [Week 6 note](week-06/01-newtons-method-notes.md). Conditions: Needs a twice-differentiable $f$ and an invertible $H$ (positive definite for a guaranteed descent direction); quadratic convergence is local.

- Hessian entries: $H_{ij}=\dfrac{\partial^2 f}{\partial x_i\partial x_j}$ (symmetric)
  - Use when: measuring curvature. Diagonal entries are each variable's own bending; off-diagonal entries are interactions.
- Quadratic function: $f(x)=\tfrac12x^\top Hx+c^\top x\Rightarrow\nabla f=Hx+c,\ \nabla^2f=H$ (constant)
  - Use when: the objective is exactly quadratic; the Hessian never changes with $x$.
- Definiteness by eigenvalue signs: all positive (positive definite) is a bowl and minimum; all negative is a hill and maximum; mixed signs (indefinite) is a saddle (needs $n\ge 2$)
  - Watch out: same $\nabla f$ at two points does not imply the same good step; compare $H$.
- 1D Newton step: $\Delta x=-\dfrac{f'(x_k)}{f''(x_k)},\ x_{k+1}=x_k+\Delta x$
  - Use when: one variable. It solves $f'(x)=0$ using a quadratic (Taylor) model.
- Multi-dimensional Newton: $d_k=-H(x_k)^{-1}\nabla f(x_k),\ x_{k+1}=x_k+d_k$
  - Use when: curvature is available and $n$ is moderate.
  - Watch out: implement by solving $H\,d=-\nabla f$, not by forming $H^{-1}$.
- Convergence rates: linear $e_{k+1}\approx\rho\,e_k$ with $0<\rho<1$; quadratic (local) $e_{k+1}\lesssim C\,e_k^2$
  - Watch out: quadratic convergence is local; early iterates may crawl.
- Cost per Newton iteration: storing dense $H$ is $O(n^2)$; solving the linear system is about $O(n^3)$
  - Use when: comparing with GD, which costs $O(n)$ per gradient. Total cost is iterations times cost per iteration.
- Safeguards: damping, line search, or a modified Hessian if $H$ is ill-conditioned or the step is not a descent direction
- GD versus Newton: GD direction $-\nabla f$, often linear convergence, suits very large $n$; Newton direction $-H^{-1}\nabla f$, can be quadratic, suits moderate $n$ and smooth $f$

## 7) Week 7: Quadratic programming, KKT, least squares

Explained in [Week 7 note](week-07/01-quadratic-programming-notes.md). Conditions: Needs a quadratic objective with linear constraints; global-optimum claims need $H\succeq 0$.

- QP standard form: $\min_x\ \tfrac12x^\top Hx+c^\top x$ s.t. $Ax+b=0,\ Cx+d\le 0$
  - Use when: quadratic objective with linear constraints (risk, interaction, squared error). $H$ symmetric curvature matrix, $c$ linear term.
  - Watch out: feasibility and optimality are separate questions.
- Gradient and Hessian: $\nabla f=Hx+c,\ \nabla^2f=H$
- Unconstrained stationary point: $Hx+c=0\Rightarrow x=-H^{-1}c$ (if $H$ invertible)
  - Watch out: this is only stationarity; it is a minimum only if $H$ is positive (semi)definite.
- Convexity of a QP: $H\succeq 0$ convex, $H\succ 0$ strictly convex; linear constraints give a convex feasible set
  - Use when: deciding whether a local minimum is global. Convex QP gives local $=$ global. $H\succ 0$ gives a unique unconstrained minimiser; $H\succeq 0$ allows flat directions.
  - Watch out: convexity cannot repair an empty feasible set. A covariance matrix $\Sigma$ is positive semidefinite by construction.
- KKT for QP, stationarity: $H\omega^*+c+A^\top\lambda^*+C^\top\mu^*=0$
- KKT primal feasibility: $A\omega^*+b=0,\ C\omega^*+d\le 0$
- KKT dual feasibility: $\mu^*\ge 0$
- KKT complementary slackness: $\mu_i^*(C_i\omega^*+d_i)=0$
  - Use when: certifying or solving a constrained optimum. $\lambda$ are equality multipliers (sign free), $\mu$ inequality multipliers ($\ge 0$). An inactive inequality has $\mu_i=0$; on an active one $\mu_i>0$ is the marginal value of relaxing it.
  - Watch out: for a convex QP, KKT implies a global optimum; for non-convex problems it is only a local candidate.
- Equality-only KKT as one linear system: $\begin{bmatrix}H&A^\top\\\\A&0\end{bmatrix}\begin{bmatrix}x\\\\\lambda\end{bmatrix}=\begin{bmatrix}-c\\\\-b\end{bmatrix}$
  - Use when: all constraints are equalities (or after guessing the active set). This is just stationarity plus primal feasibility written in matrix form.
- Least-squares objective: $\min_\beta\ \tfrac12\lVert y-X\beta\rVert^2$, with $H=X^\top X\succeq 0$ and $c=-X^\top y$
  - Use when: OLS as an unconstrained convex QP.
- Normal equations: $X^\top X\beta=X^\top y$, so $\beta^*=(X^\top X)^{-1}X^\top y$ if $X^\top X$ is invertible
  - Watch out: lowest SSE is the best fit to this sample under squared penalty only; it does not guarantee generalisation.
- Sum of squared errors: $\mathrm{SSE}(\beta)=\sum_i(y_i-x_i^\top\beta)^2$

## 8) Week 8: Gradient projection (constrained, feasible-point methods)

Explained in [Week 8 note](week-08/01-gradient-projection-notes.md). Conditions: Needs a feasible starting point and a feasible set whose projection is easy to compute (box, simple polyhedron).

- General constrained form: $\min f(x)$ s.t. $g_i(x)=0,\ h_j(x)\le 0$, or bounds $\ell\le x\le u$
  - Use when: feasibility is mandatory. A primal method needs a feasible start $x_0\in\Omega$.
  - Watch out: an infeasible point with a low $f$ is not an admissible answer.
- Tangent (feasible) direction for active linear constraints with Jacobian $A$: $Ap=0$
- Projected tangent direction: $p=\big(I-A^\top(AA^\top)^{-1}A\big)s$, with $s=-\nabla f$
  - Use when: active linear equality-type constraints; the result satisfies $Ap=0$ so the move does not leave the active boundary.
- Box projection: $P_\Omega(y)_i=\max\big(\ell_i,\min(y_i,u_i)\big)$
  - Use when: bound constraints $\ell\le x\le u$; clip each coordinate independently.
- Gradient projection update: $x_{k+1}=P_\Omega\big(x_k-\alpha_k\nabla f(x_k)\big)$
  - Use when: simple feasible set. The gradient proposes a trial point $y_k=x_k-\alpha_k\nabla f(x_k)$; projection restores feasibility.
  - Watch out: trial points may be infeasible; only accepted iterates must be feasible.
- Projected path: $x(t)=P_\Omega\big(x-t\nabla f(x)\big)$ is piecewise linear in $t$ for box bounds
- Breakpoints for component $i$ with $g_i=(\nabla f)_i$: $t_i=\dfrac{x_i-u_i}{g_i}$ if $g_i<0$ ($u_i$ finite); $t_i=\dfrac{x_i-\ell_i}{g_i}$ if $g_i>0$ ($\ell_i$ finite); $t_i=\infty$ otherwise
  - Use when: finding where each variable first hits a bound along the path. Sort the positive breakpoints; the direction is constant between them.
- Quadratic model along a segment: $q(x(t))=\tfrac12x(t)^\top Gx(t)+c^\top x(t)$ (a 1D quadratic per segment)
  - Use when: the line search for a bound-constrained quadratic.
- Cauchy point: the first segment minimum lying strictly inside its interval; if the minimum is at a segment's right endpoint, move to the next segment
- Stop test: projected progress has ended (gradient component $=0$ or breakpoint $=0$ per coordinate) and the optimality signs hold (interior variable: zero gradient contribution; at a bound: gradient sign cannot give further feasible decrease)
  - Watch out: zero movement alone is not proof of optimality.
- Active set and subspace minimisation: variables fixed at bounds at the Cauchy point are the active set; optimise the free variables next

## 9) Week 9: Reduced gradient (GRG)

Explained in [Week 9 note](week-09/01-reduced-gradient-methods-notes.md). Conditions: Needs differentiable equality constraints and a nonsingular basis matrix $B$ at every iterate.

- Problem: $\min f(X)$ s.t. $g_i(X)=0\ (i=1..m)$ and bounds $l\le X\le u$
- Partition: basic variables $y$ (determined by the equalities) and nonbasic variables $x$ (free; the search lives here)
  - Use when: equalities remove degrees of freedom. Two weights with $w_1+w_2=1$ have only one free knob.
- Basis matrix: $B=\partial g/\partial y$ (must be nonsingular); $N=\partial g/\partial x$
- Implicit sensitivity: $\dfrac{dy}{dx}=-B^{-1}N$
  - Use when: how basics must move to keep $g=0$ when nonbasics move.
- Reduced gradient: $\nabla F(x)=\nabla_xf-N^\top(B^{-1})^\top\nabla_yf$, equivalently $\nabla_xf+\big(\tfrac{\partial y}{\partial x}\big)^\top\nabla_yf$
  - Use when: gradient of the reduced objective $F(x)=f(y(x),x)$. The first term is the direct effect; the second is the effect routed through $y$.
  - Watch out: the plain $\nabla_xf$ ignores how $y$ must move.
- Line-search move: $x(\alpha)=x+\alpha d$ with $\alpha$ limited by nonbasic bounds; at each trial re-solve $g(y(\alpha),x(\alpha))=0$ for $y$ and check all bounds
  - Watch out: compare $f$ only at feasible trials; if a basic variable hits a bound, change the basis (swap a basic and a nonbasic variable).
- Stopping (often combined): $\lVert\nabla F(x_k)\rVert\le\varepsilon_g$; $\lvert F(x_{k+1})-F(x_k)\rvert\le\varepsilon_f$; $\lVert x_{k+1}-x_k\rVert\le\varepsilon_x$; plus a maximum iteration cap
- Judge a run by quality, iterations, evaluations (functions, gradients, constraint solves) and runtime, not by iteration count alone

## 10) Week 10: Primal-dual methods

Explained in [Week 10 note](week-10/01-primal-dual-optimization-notes.md). Conditions: Strong duality and the KKT-based residual tests assume suitable regularity; the update formulas are illustrations, not guaranteed-convergent algorithms.

- Duality statements (minimisation): weak duality, feasible dual objective $\le$ feasible primal objective; strong duality, optimal values equal under suitable conditions
- Shadow price: $\lambda_i\approx\dfrac{\partial(\text{optimal cost})}{\partial(\text{constraint limit})}$
- Complementary slackness: $\lambda_i\,s_i=0$ (equivalently $\lambda_i\,h_i(x)=0$ with standard signs)
  - Use when: slack $s>0$ forces $\lambda=0$; $s=0$ allows $\lambda>0$ but does not force it.
  - Watch out: binding does not mean valuable; a tight constraint can have a zero multiplier.
- LP optimality triad: primal feasibility, dual feasibility, complementary slackness (with the sign rules for inequalities)
- Lagrangian (equality $h(x)=0$): $\mathcal L(x,\lambda)=f(x)+\lambda^\top h(x)$; inequalities add $\mu\ge 0$ terms
- Residuals: primal residual $h(x)$; stationarity residual $\lVert\nabla_x\mathcal L(x,\lambda)\rVert$
  - Use when: stopping tests. Stop only when primal residual, stationarity, multiplier signs and complementarity all hold.
  - Watch out: a flat objective can mean a stall, not optimality.
- Basic primal-dual update (illustrative): $x_{k+1}=x_k-\alpha\nabla_x\mathcal L(x_k,\lambda_k),\ \lambda_{k+1}=\lambda_k+\beta\,h(x_k)$
  - Use when: updating decisions and multipliers together; $\alpha,\beta$ are primal and dual step sizes.
- General step: $x_{k+1}=x_k+\alpha d_k$
- Merit function: $\Phi(x)=f(x)+\rho\lVert h(x)\rVert_1$
  - Use when: ranking trial steps on objective and constraint violation together; $\rho$ is the penalty weight.
- Interior-point ingredients: slack $p+s=K,\ s>0$; log barrier $-\mu\sum_t\log s_t$; reduce $\mu$ toward the solution
  - Use when: many inequalities, large scale. The barrier keeps $s$ away from zero.
- Framework choice: active-set (identifiable binding constraints), Newton-type (linearised KKT, fast finish, needs safeguards), interior-point (many inequalities)
- Fair comparison order: same model, hardware, tolerances; confirm every solution is feasible; then compare cost, iterations, runtime, memory, evaluations
  - Watch out: fewer iterations is not more efficient if each step solves a large linear system.

## 11) Week 11: LASSO, ridge, regularisation

Explained in [Week 11 note](week-11/01-lasso-and-regularization-notes.md). Conditions: Assumes predictors on a common scale (standardised) and $\lambda\ge 0$.

- OLS residual sum of squares: $\mathrm{RSS}(\beta)=\sum_i(y_i-\beta_0-x_i^\top\beta)^2$
- LASSO (penalised): $\min_{\beta_0,\beta}\ \dfrac{1}{2n}\sum_i(y_i-\beta_0-x_i^\top\beta)^2+\lambda\sum_j\lvert\beta_j\rvert$
  - Use when: many predictors, $p\gg n$, or when exact zeros (feature selection) are wanted. $\lambda\ge 0$ is the penalty weight; $\lambda=0$ gives OLS.
  - Watch out: the intercept is usually not penalised; too small $\lambda$ leaves complexity, too large underfits.
- General loss plus penalty: $\min\ \mathrm{Loss}(\beta)+\lambda\,\mathrm{Penalty}(\beta)$; L1 penalty $\lVert\beta\rVert_1=\sum_j\lvert\beta_j\rvert$
- LASSO (constrained twin): $\min\ \mathrm{Loss}(\beta)$ s.t. $\lVert\beta\rVert_1\le t$
  - Use when: same trade-off with a different dial; smaller $t$ means stronger regularisation (larger $\lambda$).
- Ridge (L2): $\min\ \mathrm{Loss}(\beta)+\lambda\sum_j\beta_j^2$; the penalty adds $2\lambda\beta$ to the gradient
  - Use when: shrinking all coefficients smoothly, correlated predictors. Zeros are rare.
  - Watch out: standardise predictors before penalising. Dropout in neural nets is not an L1 or L2 penalty.
- Ridge stationarity for $\lVert y-X\beta\rVert^2+\lambda\lVert\beta\rVert^2$ (derived by setting the gradient to zero): $(X^\top X+\lambda I)\beta=X^\top y$
  - Watch out: the factor in front of $\lambda$ depends on how the loss is scaled ($\tfrac{1}{2n}$ versus none), so keep one convention per problem.
- Subgradient of $\lambda\lvert\beta_j\rvert$: $\lambda\,\mathrm{sign}(\beta_j)$ if $\beta_j\neq 0$; the interval $[-\lambda,\lambda]$ at $\beta_j=0$
  - Use when: LASSO is convex but non-differentiable at zero.
- Soft-thresholding: $S(z,\lambda)=\mathrm{sign}(z)\max\big(\lvert z\rvert-\lambda,\,0\big)$
  - Use when: coordinate descent updates one coefficient at a time. If $\lvert z\rvert<\lambda$ the coefficient becomes exactly $0$; otherwise $z$ is shrunk toward $0$ by $\lambda$. Here $z$ is the coordinate's unpenalised signal.
  - Watch out: the course states the operator but not the full coordinate-descent bookkeeping for $z$.
- Selected set: $S(\lambda)=\{j:\hat\beta_j(\lambda)\neq 0\}$, size $\lvert S(\lambda)\rvert$
- K-fold cross-validation: $\mathrm{CV}(\lambda)=\dfrac{1}{K}\sum_k\sum_{i\in\text{fold }k}\big(y_i-x_i^\top\hat\beta_{(-k)}(\lambda)\big)^2$
  - Use when: choosing $\lambda$ inside the training data. $\hat\beta_{(-k)}$ is fitted without fold $k$.
- BIC: $N_1\log\!\big(\mathrm{RSS}(\lambda)/N_1\big)+\mathrm{df}(\lambda)\log N_1$, with $\mathrm{df}$ = number of nonzero coefficients
  - Use when: parsimony matters. eBIC adds an extra penalty for a large feature space (for example $\gamma=0.5,1.0$).
- Stability selection: inclusion frequency across bootstraps; keep features above a threshold (0.7 in the case study)
- Holdout predictive $R^2$: $R^2_{\mathrm{pred}}=1-\dfrac{\sum_{i\in H}(y_i-\hat y_i)^2}{\sum_{i\in H}(y_i-\bar y_H)^2}$
  - Use when: final evaluation on unseen holdout $H$. CV picks $\lambda$; holdout judges the model; never mix the roles.
  - Watch out: selected words are associations, not causes.
- Bias-variance direction: as $\lambda$ increases, variance typically falls and bias rises; underfit means high train and test error, overfit means low train error but much higher test error

## 12) Week 12: Nonlinear and convex optimisation

Explained in [Week 12 note](week-12/01-nonlinear-convex-optimization-notes.md). Conditions: KKT is sufficient for a global optimum only for convex problems; for non-convex ones it gives a local candidate.

- Convex set: $x,y\in S,\ \theta\in[0,1]\Rightarrow\theta x+(1-\theta)y\in S$; intersections of convex sets are convex
  - Use when: half-spaces $a^\top x\le b$, equalities $Ax=b$, and sublevel sets of convex functions are convex, so feasible regions built from them are convex.
  - Watch out: one segment leaving the set disproves convexity; the test is for all pairs.
- Convex function: $f(\theta x+(1-\theta)y)\le\theta f(x)+(1-\theta)f(y)$
  - Use when: the chord lies on or above the graph. Examples: $x^2$, $e^x$, $\lvert x\rvert$, $-\log x$ for $x>0$, nonnegative weighted sums of convex functions. Affine functions are both convex and concave.
- Tangent underestimator (first-order condition): $f(y)\ge f(x)+\nabla f(x)^\top(y-x)$
- Second-order test: $\nabla^2f(x)\succeq 0$ on an open convex domain
- Convex problem: $\min f(x)$ with $f$ convex, $g_i(x)\le 0$ convex, $Ax=b$ affine; then every local minimum is global
  - Watch out: for maximisation you need a concave objective over a convex set.
- NLP form: $\min f(x)$ s.t. $g_i(x)\le 0,\ x\in\mathbb R^n$
  - Use when: any nonlinear objective or constraint. Linear objective plus an exponential constraint is still an NLP.
  - Watch out: classify each objective term and each constraint separately before choosing a solver.
- Structure table: quadratic program (quadratic objective, linear constraints); QCQP (quadratic objective and constraints); separable $\sum_if_i(x_i)$; portfolio examples $x^\top Qx$ and risk cap $x^\top Qx\le\rho^2$
- Slack for $g_i(x)\le b_i$: $b_i-g_i(x)\ge 0$; binding if slack is zero
- KKT stationarity: $\nabla f(\bar x)+\sum_iy_i\nabla g_i(\bar x)=0$
- KKT primal feasibility: $g_i(\bar x)-b_i\le 0$
- KKT dual feasibility: $y_i\ge 0$
- KKT complementary slackness: $y_i\,[\,b_i-g_i(\bar x)\,]=0$
  - Use when: certifying a candidate $\bar x$ for a convex NLP with suitable regularity (constraint qualification).
  - Watch out: KKT on a non-convex problem certifies only a local KKT point; binding does not force $y_i>0$.
- Compute-verify-interpret checklist: (1) feasible on every original constraint; (2) KKT holds within tolerance; (3) local only, or global through convexity; (4) sensitive to inputs
  - Watch out: if a constraint is violated, ignore the objective value (for example expected return $\mu^\top\bar x$ is meaningless if budget or risk fails).
- Separable convex $f(x)=\sum_if_i(x_i)$ can be approximated by a piecewise-linear LP using breakpoints along each $x_i$; quality depends on range and breakpoint density

## 13) Method picker (problem type to method)

| Problem type | Method | Key output or check | Course week |
| --- | --- | --- | --- |
| Linear objective, linear constraints | Graphical (2 variables) or simplex / LP solver | Optimum at a corner; slacks show binding resources | 2 |
| Need prices of resources or whether to re-solve | Dual problem, shadow prices, reduced costs, ranges of optimality | $y_i$, $\bar c_j$, allowable ranges | 3 |
| Smooth, one or few variables, no constraints | FOC then SOC (set derivative or gradient to zero, check curvature) | Stationary point and its type | 4 |
| Smooth, unconstrained, very large $n$ | Gradient descent (tune $\alpha$) | $\lVert\nabla J\rVert$ small | 5 |
| Smooth, unconstrained, moderate $n$, Hessian available | Newton (solve $Hd=-\nabla f$) | Quadratic local convergence | 6 |
| Quadratic objective, linear constraints | QP with KKT (case split on active set) | $\mu\ge 0$, complementary slackness | 7 |
| Least squares regression | Normal equations $X^\top X\beta=X^\top y$ (or GD for huge data) | $\beta^*$ | 7 |
| Simple feasible set (box, polyhedron) | Gradient projection | Every accepted iterate feasible; Cauchy point | 8 |
| Many equalities, few bounds, nonlinear objective | Reduced gradient / GRG | $\nabla F$ in nonbasic space; basis change at bounds | 9 |
| Structured constrained problems needing multipliers | Primal-dual / active-set / Newton-type / interior-point | Residuals, merit function, barrier parameter reduced | 10 |
| Many predictors, sparsity wanted, $p\gg n$ | LASSO (soft-thresholding, coordinate descent), $\lambda$ by CV, BIC or stability | Holdout $R^2_{\mathrm{pred}}$, $\lvert S(\lambda)\rvert$ | 11 |
| Shrink all coefficients, correlated predictors | Ridge (L2) | $(X^\top X+\lambda I)\beta=X^\top y$ | 11 |
| General convex NLP (convex $f$, convex $g_i$, affine equalities) | Convex solver, then verify KKT | Local equals global | 12 |
| Non-convex NLP | Multiple starts, merit functions, verify structure | KKT gives only a local candidate | 12 |

## 14) Step-by-step recipes with worked numeric examples

### 14.1 One simplex iteration (maximisation, all $\le$ constraints)

Steps:

1. Add one slack per constraint; write the $Z$ row as $Z-c^\top x=0$.
2. Entering variable: most negative coefficient in the $Z$ row. If none is negative, stop (optimal).
3. Leaving variable: minimum ratio $\text{RHS}/\text{pivot-column entry}$ over positive entries.
4. Pivot: divide the pivot row by the pivot element; subtract multiples of it from every other row, including $Z$.
5. Read the solution: basic variables equal their RHS, non-basic are $0$, $Z$ equals the $Z$-row RHS. Repeat from step 2.

Worked example (Himalayan Orchards): $\max Z=x_1+2x_2$ s.t. $3x_1+2x_2\le 12,\ x_1+2.3x_2\le 6.9,\ x_1+1.4x_2\le 4.9,\ x_1,x_2\ge 0$.

| Basis | $x_1$ | $x_2$ | $s_1$ | $s_2$ | $s_3$ | RHS |
| --- | --- | --- | --- | --- | --- | --- |
| $s_1$ | 3 | 2 | 1 | 0 | 0 | 12 |
| $s_2$ | 1 | 2.3 | 0 | 1 | 0 | 6.9 |
| $s_3$ | 1 | 1.4 | 0 | 0 | 1 | 4.9 |
| $Z$ | -1 | -2 | 0 | 0 | 0 | 0 |

- Iteration 1: $x_2$ enters (coefficient $-2$). Ratios: $12/2=6,\ 6.9/2.3=3,\ 4.9/1.4=3.5$. Minimum is $3$, so $s_2$ leaves; pivot element $2.3$.
- New $x_2$ row: $(0.4348,\ 1,\ 0,\ 0.4348,\ 0,\ 3)$. Result: $x_2=3$, $Z=6$. $Z$ row becomes $(-0.1304,\ 0,\ 0,\ 0.8696,\ 0,\ 6)$, still one negative entry.
- Iteration 2: $x_1$ enters (coefficient $-0.1304$). Rows in that column: $s_1$: $2.1304$ (RHS $6$), $x_2$: $0.4348$ (RHS $3$), $s_3$: $0.3913$ (RHS $0.7$). Ratios: $6/2.1304=2.816,\ 3/0.4348=6.900,\ 0.7/0.3913=1.789$. Minimum is $1.789$, so $s_3$ leaves; pivot element $0.3913$.
- Final tableau: no negative entry in the $Z$ row. $x_1\approx 1.789,\ x_2\approx 2.222,\ s_1\approx 2.189,\ s_2=s_3=0,\ Z\approx 6.233$.
- Check by hand: solve the two binding constraints $x_1+2.3x_2=6.9$ and $x_1+1.4x_2=4.9$: subtracting gives $0.9x_2=2$, so $x_2=2.2222$; then $x_1=4.9-1.4(2.2222)=1.7889$. Labour used $3(1.7889)+2(2.2222)=9.8111$, so $s_1=12-9.8111=2.1889$. $Z=1.7889+2(2.2222)=6.2333$.

Reading the dual from the same result (links to Section 3): the $Z$-row entries under $s_2,s_3$ are $0.6667$ and $0.3333$, so $y=(0,\ \tfrac23,\ \tfrac13)$.

- Strong duality check: $b^\top y=6.9\cdot\tfrac23+4.9\cdot\tfrac13=4.6+1.6333=6.2333=Z^*$.
- Dual constraints are tight for both products: $3(0)+\tfrac23+\tfrac13=1=c_1$ and $2(0)+2.3\cdot\tfrac23+1.4\cdot\tfrac13=1.5333+0.4667=2=c_2$, so reduced costs $\bar c_1=\bar c_2=0$.
- Complementary slackness: $y_1s_1=0\times 2.1889=0$; $s_2=s_3=0$.
- Shadow price in action: machine time $6.9\to 7.0$ raises $Z$ from $6.2333$ to $6.3$, a gain of $0.0667=0.1\times\tfrac23$. Labour $12\to 14$ leaves $Z$ unchanged because $s_1=2.1889>2$ (positive slack, $y_1=0$).

### 14.2 Solve a QP or convex NLP with KKT

Steps:

1. Write constraints as $Ax+b=0$ and $Cx+d\le 0$ (or $g_i(x)\le 0$).
2. Write stationarity: $Hx+c+A^\top\lambda+C^\top\mu=0$.
3. Guess which inequalities are active (equality holds) and set $\mu_i=0$ for the others (complementary slackness).
4. Solve the resulting equations for $x$ and the multipliers.
5. Check primal feasibility of every constraint and $\mu\ge 0$. If a check fails, change the active-set guess.
6. If the problem is convex, a point passing all KKT conditions is the global optimum.

Worked example A: $\min\ \tfrac12(x_1^2+x_2^2)-2x_1-2x_2$ s.t. $x_1+x_2-2\le 0$. Here $H=I,\ c=(-2,-2),\ C=(1,\ 1),\ d=-2$.

- Guess inactive ($\mu=0$): stationarity gives $x=(2,2)$. Check: $2+2-2=2>0$, so the constraint is violated. Reject.
- Guess active: stationarity gives $x_1-2+\mu=0,\ x_2-2+\mu=0$, so $x_1=x_2=2-\mu$; the active constraint $x_1+x_2=2$ gives $2(2-\mu)=2$, so $\mu=1$ and $x=(1,1)$.
- Matrix form of the same system: $\begin{bmatrix}1&0&1\\\\0&1&1\\\\1&1&0\end{bmatrix}\begin{bmatrix}x_1\\\\x_2\\\\\mu\end{bmatrix}=\begin{bmatrix}2\\\\2\\\\2\end{bmatrix}$, solved by $(1,1,1)$.
- Verify: stationarity $1-2+1=0$ in both coordinates; feasibility $1+1-2=0\le 0$; $\mu=1\ge 0$; complementary slackness $\mu\cdot 0=0$. Objective: $\tfrac12(2)-2-2=-3$. $H\succ 0$, so this is the global minimum.
- If the limit were relaxed to $x_1+x_2-5\le 0$: the inactive guess $x=(2,2)$ gives $4-5=-1\le 0$, feasible, with $\mu=0$. The constraint does not bind.

Worked example B (equality only): $\min\ \tfrac12(x_1^2+x_2^2)$ s.t. $x_1+x_2-1=0$. Here $H=I,\ c=0,\ A=(1,\ 1),\ b=-1$.

- Linear system: $\begin{bmatrix}1&0&1\\\\0&1&1\\\\1&1&0\end{bmatrix}\begin{bmatrix}x_1\\\\x_2\\\\\lambda\end{bmatrix}=\begin{bmatrix}0\\\\0\\\\1\end{bmatrix}$ gives $x=(0.5,\ 0.5),\ \lambda=-0.5$. Check: $x_1+\lambda=0$ and $x_1+x_2=1$. (Equality multipliers may be negative.)

Worked example C (convex NLP in Week 12 form): $\min\ x_1^2+x_2^2$ s.t. $g(x)=-x_1-x_2\le b=-2$ (that is, $x_1+x_2\ge 2$).

- Stationarity: $(2x_1-y,\ 2x_2-y)=0$, so $x_1=x_2=y/2$. Active: $-x_1-x_2=-2$ gives $x_1+x_2=2$, so $x=(1,1)$ and $y=2$.
- Verify: $y=2\ge 0$; $g-b=-2-(-2)=0\le 0$; $y\,[b-g]=2\times 0=0$. $f$ has Hessian $2I\succeq 0$ and $g$ is linear, so the problem is convex and $x=(1,1)$ is global with $f=2$.

### 14.3 One gradient descent step

Steps:

1. Pick $w_0$, $\alpha$, and a stopping rule.
2. Compute $\nabla J(w_k)$.
3. Update $w_{k+1}=w_k-\alpha\nabla J(w_k)$.
4. Check $J$ decreased and $\lVert\nabla J\rVert$ or $\lvert\Delta J\rvert$ is below tolerance; otherwise repeat.

Worked example: $J(w)=w_1^2+4w_2^2$, so $\nabla J=(2w_1,\ 8w_2)$; start $w_0=(2,\ 1)$.

- $\nabla J(w_0)=(4,\ 8)$ and $J(w_0)=4+4=8$.
- $\alpha=0.1$: $w_1=(2-0.4,\ 1-0.8)=(1.6,\ 0.2)$, $J=2.56+0.16=2.72<8$. Good descent.
- $\alpha=0.25$: $w_1=(1,\ -1)$, $J=1+4=5<8$. Still descends, but $w_2$ has jumped past zero (overshoot).
- $\alpha=0.3$: $w_1=(0.8,\ -1.4)$, $J=0.64+7.84=8.48>8$. The loss increased, so $\alpha$ is too large.

### 14.4 One Newton step

Steps:

1. Compute $\nabla f(x_k)$ and $H(x_k)$.
2. Solve $H\,d_k=-\nabla f(x_k)$ (do not invert $H$).
3. Update $x_{k+1}=x_k+d_k$ (add damping or a line search if $H$ is ill-conditioned).
4. Stop when $\lVert\nabla f\rVert$ is small.

Worked example 1D: $f(x)=x^4-4x$, so $f'=4x^3-4,\ f''=12x^2$; start $x_0=2$.

- $f'(2)=32-4=28,\ f''(2)=48$. $\Delta x=-28/48=-0.5833$, so $x_1=1.4167$.
- Next step: $f'(1.4167)=7.3727,\ f''=24.083$, $\Delta x=-0.3061$, so $x_2=1.1105$, moving toward the minimiser $x=1$ (where $f'=0$, $f''=12>0$).

Worked example 2D (quadratic, one step is exact): $f(x)=\tfrac12x^\top Hx+c^\top x$ with $H=\begin{bmatrix}4&1\\\\1&3\end{bmatrix},\ c=\begin{bmatrix}-1\\\\-2\end{bmatrix}$; start $x_0=(0,0)$.

- Hessian check: trace $7$, determinant $4\cdot 3-1\cdot 1=11$; eigenvalues $\tfrac{7\pm\sqrt5}{2}=4.618,\ 2.382$, both positive, so $H\succ 0$ (bowl).
- $\nabla f(x_0)=Hx_0+c=(-1,\ -2)$. Solve $Hd=(1,\ 2)$: $4d_1+d_2=1,\ d_1+3d_2=2$. From the second, $d_1=2-3d_2$; then $8-12d_2+d_2=1$, so $d_2=7/11=0.6364,\ d_1=1/11=0.0909$.
- Check: $4/11+7/11=1$ and $1/11+21/11=2$. New gradient $Hd+c=(1-1,\ 2-2)=(0,0)$, so $x_1=(1/11,\ 7/11)$ is the exact minimiser.

Worked example (course Rosenbrock): at $(-1.2,\ 1)$, $\nabla f\approx(-215.6,\ -88)$ and $H\approx\begin{bmatrix}1330&480\\\\480&200\end{bmatrix}$. Solving $Hd=-\nabla f$ gives $d\approx(0.0247,\ 0.3807)$ and $x_1\approx(-1.1753,\ 1.3807)$. The direction is not $-\nabla f$; $H$ rotates and rescales it.

### 14.5 Projection onto a box, a hyperplane, and the tangent space

Box $\ell\le x\le u$ (clip each coordinate): $P(y)_i=\max(\ell_i,\min(y_i,u_i))$.

- Example: $\ell=(0,0,0),\ u=(3,3,3),\ y=(4,-1,2.5)$ gives $P(y)=(3,\ 0,\ 2.5)$. Only violating coordinates change.

Hyperplane $a^\top x=b$ (Euclidean projection of a point; the same idea as the course's tangent projector, written for a point): $P(y)=y-\dfrac{a^\top y-b}{a^\top a}\,a$.

- Example: $a=(1,2),\ b=4,\ y=(3,3)$. $a^\top y=9$, $a^\top a=5$, so $P(y)=(3,3)-\tfrac{9-4}{5}(1,2)=(3,3)-(1,2)=(2,\ 1)$. Check: $2+2(1)=4$.
- Example: $a=(1,1,1),\ b=3,\ y=(2,2,2)$. $a^\top y=6$, $a^\top a=3$, so $P(y)=y-\tfrac{6-3}{3}(1,1,1)=(1,1,1)$. Check: sum $=3$.
- Watch out: this formula is a standard extension. The course formula applies to directions with $Ap=0$ (the right-hand side is $0$).

Tangent direction for active constraints $Ap=0$: $p=\big(I-A^\top(AA^\top)^{-1}A\big)s$.

- Example: $A=(1,\ 1,\ 1)$ (one row), $s=(2,\ -1,\ 5)$. $As=6,\ AA^\top=3$, so $p=s-A^\top\tfrac{6}{3}=(2,-1,5)-(2,2,2)=(0,\ -3,\ 3)$. Check: $Ap=0-3+3=0$.

Projected gradient step with breakpoints (course examples):

- 1D: $\min\tfrac12x^2-4x$ on $[0,3]$ from $x_0=1$. $\nabla f=x-4=-3$; with $\alpha=1$ the trial point is $1+3=4$, and $P(4)=3$. This is the constrained optimum in one step.
- 2D: $\min\tfrac12(x_1-2)^2+\tfrac12(x_2-4)^2$ on $[0,3]^2$ from $(0,1)$ (gradient $(-2,-3)$, matching the class notes). With $\alpha=1$ the trial point is $(2,4)$; only $x_2>3$, so $P(2,4)=(2,\ 3)$.
- Breakpoints: $f=\tfrac12(x_1^2+x_2^2)-4x_1-x_2$, $x_1\le 2$, $x_2\ge 1$, at $(1,2)$. $\nabla f=(x_1-4,\ x_2-1)=(-3,\ 1)$, so the move direction is $(3,-1)$. $t_1=\dfrac{x_1-u_1}{g_1}=\dfrac{1-2}{-3}=\dfrac13$ and $t_2=\dfrac{x_2-\ell_2}{g_2}=\dfrac{2-1}{1}=1$. At $t=\tfrac13$ the point is $(2,\ 5/3)$; then $x_1$ stays at $2$ and the path reaches $(2,\ 1)$ at $t=1$.
- Step-size effect: $\min\tfrac12(x-4)^2$ on $[0,3]$ from $0$. With $\alpha=1$ one step reaches $3$. With $\alpha=0.25$ the update $x\leftarrow x+0.25(4-x)$ gives $0,\ 1,\ 1.75,\ 2.3125,\ 2.7344$ and then $3.05$ clipped to $3$ (the course counts six iterates). All iterates stay feasible.

### 14.6 One reduced-gradient (GRG) step

Steps:

1. Choose basic $y$ and nonbasic $x$ with $B=\partial g/\partial y$ nonsingular; start feasible.
2. Compute $\nabla F=\nabla_xf-N^\top(B^{-1})^\top\nabla_yf$.
3. Move $x\leftarrow x+\alpha d$ with $d=-\nabla F$ (respect nonbasic bounds), re-solve $g=0$ for $y$ at each trial, and check bounds.
4. If a basic variable hits a bound, change basis. Stop when $\lVert\nabla F\rVert$ is small.

Worked example (two forecast weights): $\min f=w_1^2+2w_2^2$ s.t. $g=w_1+w_2-1=0$; nonbasic $x=w_1$, basic $y=w_2=1-w_1$.

- $B=\partial g/\partial y=1,\ N=\partial g/\partial x=1,\ dy/dx=-1$.
- At $(w_1,w_2)=(0.4,\ 0.6)$: $\nabla_xf=2w_1=0.8,\ \nabla_yf=4w_2=2.4$. $\nabla F=0.8-1\cdot 1\cdot 2.4=-1.6$.
- Check by substitution: $F(x)=x^2+2(1-x)^2,\ F'(x)=2x-4(1-x)=6x-4,\ F'(0.4)=-1.6$.
- Step with $\alpha=0.1$, $d=1.6$: $w_1=0.4+0.16=0.56,\ w_2=0.44$ (sum $=1$, feasible). $F(0.4)=0.16+0.72=0.88$ and $F(0.56)=0.3136+0.3872=0.7008$, a decrease.
- Optimum: $F'=0\Rightarrow w_1=2/3,\ w_2=1/3,\ F^*=2/3$.

### 14.7 Soft-thresholding (LASSO coordinate update)

Steps:

1. Compute the coordinate's signal $z$ (the unpenalised update for that coefficient).
2. Compare $\lvert z\rvert$ with $\lambda$.
3. If $\lvert z\rvert\le\lambda$ set the coefficient to $0$; otherwise return $\mathrm{sign}(z)\,(\lvert z\rvert-\lambda)$.
4. Cycle through coordinates until the coefficients stop changing.

Worked example with $\lambda=1$: $S(z,\lambda)=\mathrm{sign}(z)\max(\lvert z\rvert-\lambda,0)$.

| $z$ | $\lvert z\rvert$ vs $\lambda$ | $S(z,1)$ |
| --- | --- | --- |
| $3$ | $3>1$ | $+(3-1)=2$ |
| $-2.5$ | $2.5>1$ | $-(2.5-1)=-1.5$ |
| $0.5$ | $0.5<1$ | $0$ |
| $-0.5$ | $0.5<1$ | $0$ |
| $1$ | $1=1$ | $0$ |

- Scalar sanity check: for $\min_\beta\ \tfrac12(\beta-z)^2+\lambda\lvert\beta\rvert$, the minimiser is $S(z,\lambda)$. With $z=3,\lambda=1$ the minimiser is $2$ (numerically confirmed).
- Ridge contrast (scalar, loss $\lVert y-X\beta\rVert^2+\lambda\beta^2$ with $X^\top X=4,\ X^\top y=6,\ \lambda=2$): OLS gives $6/4=1.5$, ridge gives $6/(4+2)=1$. Ridge shrinks but does not hit zero, while LASSO's thresholding can give exactly $0$.

### 14.8 Primal-dual update and merit check (illustration)

Steps:

1. Form $\mathcal L(x,\lambda)=f(x)+\lambda^\top h(x)$.
2. Update $x_{k+1}=x_k-\alpha\nabla_x\mathcal L(x_k,\lambda_k)$ and $\lambda_{k+1}=\lambda_k+\beta h(x_k)$.
3. Track the primal residual $h(x)$ and stationarity residual $\lVert\nabla_x\mathcal L\rVert$; accept steps by a merit function $\Phi=f+\rho\lVert h\rVert_1$.

Worked example: $\min x^2$ s.t. $h(x)=x-1=0$. $\mathcal L=x^2+\lambda(x-1)$, so stationarity is $2x+\lambda=0$ and $h=0$ gives $x^*=1,\ \lambda^*=-2$.

- One basic step from $x_0=0,\ \lambda_0=0$ with $\alpha=0.1,\ \beta=0.5$: $\nabla_x\mathcal L=2(0)+0=0$, so $x_1=0$; $\lambda_1=0+0.5(0-1)=-0.5$. Only one step is shown; the course does not claim this basic scheme converges in general.
- Merit with $\rho=10$: $\Phi(0)=0+10\lvert 0-1\rvert=10$ and $\Phi(1)=1+0=1$, so the feasible point $x=1$ ranks better.

### 14.9 Sensitivity and one-variable optimisation

Steps (FOC and SOC, one variable):

1. Define $P(x)$; differentiate; solve $P'(x)=0$.
2. Evaluate $P''(x^*)$: negative for a maximum, positive for a minimum, zero is inconclusive.
3. For a global claim, show $P''(x)<0$ for all feasible $x$ when maximising (concave).

Worked example (illustrative profit): $P(x)=150x-x^2$. $P'=150-2x=0$ gives $x^*=75$ (marginal benefit equals marginal cost); $P''=-2<0$ for every $x$, so $P$ is concave and $x^*=75$ is the global maximum with $P(75)=11250-5625=5625$.

Hessian classification example: $\begin{bmatrix}1&2\\\\2&1\end{bmatrix}$ has trace $2$ and determinant $1-4=-3$, so eigenvalues $1\pm 2=3,\ -1$ (mixed signs), which is indefinite (a saddle). Compare $\begin{bmatrix}4&1\\\\1&3\end{bmatrix}$ in 14.4, which is positive definite.

Expected-cost positive-part example: ordering $Q=250$ with demand $D=200$ gives $(Q-D)^+=50$ and $(D-Q)^+=0$ (holding cost applies, no shortage).

## 15) Quick checklist before solving

- Is the problem linear (simplex, duality) or nonlinear (gradient, Newton, KKT)? Classify each objective term and constraint.
- Are all constraints written in one consistent form ($\le 0$ for inequalities) before writing KKT?
- Maximise versus minimise: GD subtracts the gradient to minimise and adds it to maximise.
- Feasibility first: check every constraint before comparing objectives or quoting a "best" value.
- After a stationary point: confirm the type (SOC or Hessian signs) and ask whether convexity makes it global.
- For KKT: state which inequalities are active, check $\mu\ge 0$, check complementary slackness, then primal feasibility.
- Shadow prices and reduced costs are local to the current optimal basis; re-solve when a coefficient leaves its allowable range.
- Do not form $H^{-1}$ in Newton; solve $Hd=-\nabla f$.
- Regularisation: standardise predictors, tune $\lambda$ by CV on training data, report performance on a holdout set.
