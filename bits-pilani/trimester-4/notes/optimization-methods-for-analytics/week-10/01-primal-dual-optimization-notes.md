# Week 10: Primal-Dual Optimisation

## What you will learn
- Primal vs dual views of one constrained problem; weak and strong duality.
- Complementary slackness and full LP optimality conditions.
- Primal-dual updates, residuals, merit functions, and three algorithm families.
- Fair comparison of primal, dual, and primal-dual approaches.

## One problem, two views
**Simple idea:** The primal picks the best plan; the dual prices how tight each limit is (shadow prices).

**Analogy:** A factory schedule (primal) vs what managers would pay to relax one hour of capacity (dual).

- **Primal:** decision variables $x$, objective $f(x)$, constraints (equalities and inequalities).
- **Dual:** one dual variable (multiplier) $\lambda_i$ per primal constraint; interprets marginal value of relaxing that limit.

| Idea | Statement (minimisation) |
| --- | --- |
| Weak duality | Feasible dual objective $\le$ feasible primal objective |
| Strong duality | Under suitable conditions, optimal primal value = optimal dual value |
| Shadow price | Estimated $\partial(\text{optimal cost})/\partial(\text{constraint limit})$ |

```mermaid
flowchart LR
P[Primal: choose x] -->|same problem| D[Dual: value constraints]
P --> W[Weak duality bounds]
D --> W
P --> S[Strong duality at optimum]
D --> S
```

**Gotcha:** A cheap primal plan that violates a capacity limit is not usable—feasibility comes before interpreting cost.

## Complementary slackness
**Simple idea:** If a constraint has leftover room (slack), its price at the optimum is zero; if the price is positive, the limit is fully used.

**Analogy:** Empty seats on a sold-out flight metaphor: unused capacity at the optimum means that extra seat has no marginal value *there*.

- Inequality $h(x) \le 0$ for minimisation; slack $s \ge 0$ (e.g. capacity minus use).
- Complementary slackness: $\lambda_i \cdot s_i = 0$ (equivalently $\lambda_i \cdot h_i(x) = 0$ with standard sign conventions).

| At optimum | Slack | Multiplier |
| --- | --- | --- |
| Room to spare | $s > 0$ | $\lambda = 0$ |
| Scarce resource | $s = 0$ | $\lambda > 0$ possible |
| Binding | $s = 0$ | $\lambda$ may still be **0** |

**LP optimality triad:** primal feasibility + dual feasibility + complementary slackness (plus sign rules for inequalities).

**Gotcha:** Binding $\ne$ valuable—A constraint can be tight yet have zero multiplier if it does not bite the objective at the margin.

## Primal-dual fundamentals
**Simple idea:** Update decisions and multipliers together using how far you are from feasibility and from stationarity.

**Analogy:** Thermostat plus bill: adjust usage (primal) while raising the "price" on violations (dual) until both balance.

- **Lagrangian:** $\mathcal{L}(x,\lambda) = f(x) + \lambda^{\mathsf T} h(x)$ (equalities illustrated; inequalities add $\mu \ge 0$ terms).
- **Primal residual:** constraint violation, e.g. $h(x)$ for $h(x)=0$.
- **Stationarity residual:** $\|\nabla_x \mathcal{L}(x,\lambda)\|$.

Basic illustrative update (equality $h(x)=0$):
$$x_{k+1} = x_k - \alpha \nabla_x \mathcal{L}(x_k,\lambda_k), \qquad \lambda_{k+1} = \lambda_k + \beta h(x_k)$$

| Stop only when | Checks |
| --- | --- |
| Primal residual | Constraints satisfied |
| Stationarity | $\nabla_x \mathcal{L} \approx 0$ |
| Inequalities | Multiplier signs OK |
| Complementarity | Slack and $\mu$ consistent |

**Gotcha:** A flat objective (unchanged electricity bill) can mean **stall**, not optimality—always read residuals.

## Direction, step, merit, frameworks
**Simple idea:** Propose a step, then score it with objective plus penalty for breaking constraints.

**Analogy:** GPS route: shorter path that drives through a wall gets rejected by a "merit" score that punishes violations.

- Update: $x_{k+1} = x_k + \alpha d_k$.
- **Merit function** example: $\Phi(x) = f(x) + \rho \|h(x)\|_1$ ($\rho$ = penalty weight).

| Framework | Constraint handling | Often suits |
| --- | --- | --- |
| Active-set | Work on binding / likely binding constraints | Structure with identifiable active sets |
| Newton-type | Linearised KKT / local quadratic model | Fast finish near solution; needs safeguards |
| Interior-point | Slack $p + s = K$, $s > 0$; barrier $-\mu\sum\log s$; reduce $\mu$ | Many inequalities, large scale |

```mermaid
flowchart TD
M[Merit: f + penalty on violation] --> A[Active-set]
M --> N[Newton on KKT]
M --> I[Interior-point + barrier]
```

**Gotcha:** No single framework wins every model—match structure, scale, and whether you need a schedule vs shadow prices.

## Convergence, efficiency, choosing an approach
**Simple idea:** Convergence = meet feasibility and optimality tolerances; efficiency = total time, memory, and evaluations to get there.

**Analogy:** Finishing a marathon (convergence) vs total training hours and gear cost (efficiency).

**Fair comparison order:**
1. Same model, hardware, tolerances, stopping rules.
2. Confirm every solution is **feasible**.
3. Then compare cost, iterations, runtime, memory, evaluations.
4. Inspect residuals; stress-test with price/demand changes.

| Approach | Works on | Strength | Limit |
| --- | --- | --- | --- |
| Primal | $x$, objective | Direct, interpretable plan | Feasibility may be costly |
| Dual | Multipliers | Values scarce capacity | Schedule may need recovery |
| Primal-dual | Both + residuals | Joint progress on structured problems | Heavier per-step algebra |

**Gotcha:** Fewer iterations $\ne$ more efficient if each step solves a large linear system.

## Quick recall
**Q:** Weak vs strong duality? **A:** Weak: dual $\le$ primal for feasible pairs; strong: optima equal under regularity.
**Q:** Unused capacity at optimum—multiplier? **A:** Zero, by complementary slackness.
**Q:** Binding constraint—positive multiplier? **A:** Not required; binding alone does not imply value.
**Q:** What does stationarity residual measure? **A:** Distance of $\nabla_x \mathcal{L}$ from zero.
**Q:** Why merit functions? **A:** Rank steps on fit **and** constraint violation together.
**Q:** Interior-point on $p \le K$? **A:** Slack $p+s=K$, $s>0$, log barrier, shrink $\mu$.

## One-line summary
Primal plans and dual prices describe the same limits; primal-dual methods improve both under residual checks, judged by feasibility-first comparison—not cost alone.


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **D-U-A-L-I-T-Y** (Primal-Dual Optimisation)
- **D**ual prices ($\lambda, \nu$) measure the marginal value of relaxing each constraint.
- **U**pdate **both** primal ($x, s$) and dual ($\lambda$) variables together in one coupled Newton step.
- **A**lign complementary slackness: $s_i \lambda_i = 0$ at optimum (or $= \mu \to 0$ along the central path).
- **L**og-barrier keeps slacks strictly positive ($s > 0$) in interior-point methods as $\mu \downarrow 0$.
- **I**nfeasibility & optimality are balanced by a **merit function** (fit + constraint violation).
- **T**est convergence using **primal residual, dual residual, and duality gap**.
- **Y**ield to **feasibility first** when comparing steps—lower cost means nothing if constraints are violated.

### Quick Memory Hooks
| Concept | Mnemonic / Visual Hook |
| :--- | :--- |
| **Primal vs Dual** | **Primal = Plan** (quantities); **Dual = Price** (shadow values). |
| **Interior-Point** | **Slack + Log + Shrink $\mu$**: $p + s = K,\ s > 0$, push $\mu \to 0$ along the central path. |
| **Merit Function** | **Two-gauge dashboard**: scores objective *and* constraint violation together. |
