# Optimization Methods for Analytics — Story-Based Learning
## From Dispatch Ledger to Certified Optimum: The Complete Mental Model

---

> *"The cheapest route on a map is worthless if the strait is closed or the driver count is zero. Optimization is the dispatch office that legalizes the plan first, then fights for the best number on the ledger."*

---

**Running world:** You work at **Meridian Analytics & Supply Co.** — a single war room that starts with Hormuz routing on a whiteboard (Week 1), graduates to corner-polygon LP and shadow-price procurement (Weeks 2–3), walks profit hills without and with walls (Weeks 4–8), partitions tightrope equality constraints (Week 9), couples planners with price-setters (Week 10), sparsifies noisy forecasts (Week 11), and closes by stamping **convex certificates** on nonlinear portfolios (Week 12). Every concept is the same desk: variables you control, rules you cannot break, one objective worth optimizing.

---

# PART 1: THE DISPATCH LEDGER OPENS (Week 1)
*Model the world before you solve it*

---

## What Optimization Is — The Closed Strait

**The Story:** Meridian must move crude through Hormuz. Route 1 is cheap on paper but **infeasible** (strait closed). Route 2 is open but misses the **25-day deadline**. Route 3 costs more than Route 1 yet wins because it is the **best feasible** plan. Optimization never hunts the globally cheapest imaginary route; it hunts the best route that satisfies every rule.

**Key mechanics:**
- One measurable objective: max profit, min cost, max efficiency
- **Decision variables:** quantities Meridian controls (shipments, order size $Q$, route picks)
- **Constraints:** capacities, deadlines, regulations, non-negativity
- **Linear** if objective and constraints are linear in variables; **nonlinear** otherwise
- Pipeline: context → objective → variables → relationships → constraints → solve → interpret

| Hormuz route | Cost | Days | Status |
| --- | --- | --- | --- |
| Strait | $1.20M | 18 | Infeasible (closed) |
| Cape | $1.65M | 29 | Infeasible (deadline) |
| Multimodal | $1.45M | 24 | **Optimal feasible** |

**Exam Tip:** Picking the lowest cost row without checking feasibility — infeasible plans are not candidates, even if the objective looks best

> **What Optimization Is** = Feasible plans first; then maximize or minimize the objective among survivors

---

## Binary and Classic Model Skeletons — Yes-or-No Switches

**The Story:** Some dispatch choices are **continuous** (kg of grain, rupees on ads) and some are **binary** (computerize payroll yes/no, pick exactly one Hormuz mode). Meridian's routing uses $x_1+x_2+x_3=1$ with $x_i\in\{0,1\}$ and objective $\min Z = 1.2x_1 + 1.65x_2 + 1.45x_3$. Diet blending, media mix, and plant layout share the same skeleton: alternatives, one objective, constraints that kill bad options.

**Key mechanics:**
- Continuous variables: nonnegative amounts (kg, $m^2$, spend)
- Binary / integer variables: irrevocable yes-no or indivisible counts
- Qualification test: many alternatives, measurable goal, binding limits
- Same anatomy across diet, blending, scheduling, IT portfolio cases

| Application | Variables | Objective | Typical constraints |
| --- | --- | --- | --- |
| Diet | Food quantities | Min cost | Nutrient floors, stock |
| Blending | Mix percentages | Max profit | Quality bands |
| Routing | 0/1 per mode | Min cost | Pick one path, deadlines |

**Exam Tip:** Using continuous variables for an all-or-nothing IT project — partial "0.3 computerize" is meaningless; use binary

> **Binary and Classic Model Skeletons** = Decision variables + single objective + constraints; LP vs NLP vs 0–1 follows from how relationships are written

---

## Softa Sofa Transportation — Flows on the Map

**The Story:** Two plants feed three warehouses. Meridian lets $x_{ij}$ denote sofas from plant $i$ to warehouse $j$. The ledger minimizes $\min Z = \sum_i\sum_j c_{ij}x_{ij}$ where $c_{ij}$ folds production at $i$ plus lane freight. Plant caps are **$\le$** inequalities; warehouse demand is usually **$=$** equality — confusing them redefines "optimal."

**Key mechanics:**
- $x_{ij}$ are **decisions**; capacities, demands, unit costs are **parameters**
- Plant: $\sum_j x_{1j}\le 2000$, $\sum_j x_{2j}\le 2500$
- Warehouse: $\sum_i x_{iA}=1200$, etc.
- Non-negativity: $x_{ij}\ge 0$ (no reverse logistics)

| Group | Math | Meaning |
| --- | --- | --- |
| Capacity | $\sum_j x_{ij} \le \text{cap}_i$ | Cannot ship more than built |
| Demand | $\sum_i x_{ij} = d_j$ | Must fulfill orders exactly |
| Signs | $x_{ij}\ge 0$ | Physically meaningful flows |

**Exam Tip:** Treating demand as $\le$ when the contract says "exactly 1200" — slack demand changes the economics of the optimum

> **Softa Sofa Transportation** = Minimize $\sum c_{ij}x_{ij}$ subject to supply caps and demand equalities

---

## Refinery Procurement Under Uncertainty — Insurance on the Ledger

**The Story:** Meridian orders crude **before** knowing if Hormuz closes. Expected total cost blends normal years against disruption scenarios. With single supplier and order $Q$, a stylized form is $\mathrm{TC}(Q) = m\cdot p\cdot\mathbb{E}[D] + (1-m)\,\mathbb{E}[s(Q-D)^+ + p(D-Q)^+]$ where $(x)^+=\max(x,0)$, $m$ is disruption probability, and $s,p$ are holding and shortage costs. Backup capacity $I$ with reservation fees can slash expected cost versus single-source myopia.

**Key mechanics:**
- $(x)^+$ charges only when surplus or shortfall exists
- $Q$, backup $I$ are **decisions**; $m$, unit prices are **parameters**
- Feasible band example: $0\le Q\le 300$; optimal $Q^*$ may be interior
- Scenario averaging: optimize **expected** cost, then stress single scenarios

| Symbol | Role |
| --- | --- |
| $Q$, $I$ | Procurement decisions |
| $m$, $p$, $s$ | Fixed scenario parameters |
| $(\cdot)^+$ | One-sided penalty (max with zero) |

**Exam Tip:** Confusing parameters with decision variables on exam word problems — ask "can Meridian change this before the solve?"

> **Refinery Procurement Under Uncertainty** = Minimize expected cost over disruption and demand; backup strategies buy optionality

---

## Feasibility, Optimality, and Calculus Shortcuts — Two-Step Desk Ritual

**The Story:** The dispatch ritual is always two steps: (1) throw out impossible plans, (2) pick the best objective among survivors. Every optimum is feasible; many feasible plans are mediocre. For tiny univariate models Meridian still uses $f'(x)=0$ for candidates and $f''(x)$ sign for min vs max — pricing cuts, average cost, and desert-shortest-time problems all follow that pattern.

**Key mechanics:**
- Univariate: critical points from $f'(x)=0$; confirm with $f''>0$ for minimum
- Boundary optima matter when domains are capped (compare corners too)
- Calendar and unit interpretation: peak **day** vs peak **rate** are different answers
- Desert path: minimize **time**, not distance — optimal split uses speed ratio

| Mini lesson | Takeaway |
| --- | --- |
| Pricing cuts | Maximize profit, not margin or volume alone |
| Average cost | $q^*=500$ needs $d^2\bar C/dq^2>0$ |
| Critical point with $f'=0$ | Candidate until SOC or boundary check |

**Exam Tip:** Stopping at $f'(x)=0$ without second-order or boundary verification — inflection points like $x^3$ at 0 fool first-order tests

> **Feasibility, Optimality, and Calculus Shortcuts** = Feasible region first; calculus shortcuts only on small smooth submodels

---

## Sensitivity Before the Truck Rolls — One-Knob Stress Test

**The Story:** Before Meridian signs contracts, analysts nudge one parameter: variable cost rises → fewer price cuts; faster sand transport → leave the paved road earlier. Optimization plus sensitivity plus interpretation is a **loop**, not a one-shot spreadsheet dump.

**Key mechanics:**
- Change **one** parameter at a time when possible
- Ask whether the recommended **action** (not just the objective value) moves
- Robust decisions: optimum stable under plausible shifts (e.g., factory numerator change)
- Link back to Hormuz and procurement: which constraint move triggers a re-solve?

| Stress | Typical qualitative shift |
| --- | --- |
| Higher variable cost | Less aggressive price discounting |
| Lower quadratic automation cost | Optimal production rate rises |
| Faster off-road speed | Earlier exit from highway segment |

**Exam Tip:** Reporting only the optimal number without "what if cost +20%?" — exams reward sensitivity narrative, not a single float

> **Sensitivity Before the Truck Rolls** = Optimal plan plus one-parameter stress tests before management commits

---

# PART 2: THE FEASIBLE POLYGON ON THE WALL (Week 2)
*Linear goals, linear walls, corner answers*

---

## LP Building Blocks — The Seat-and-Driver Puzzle

**The Story:** Meridian charters buses for 400 students with at most nine drivers. Blocks are explicit: variables (large vs small buses), linear objective (rental cost), linear constraints (seating, drivers, fleet caps), parameters (seat counts, costs), feasible region (all pairs obeying inequalities), and the optimum (best cost inside the region). LP stays tractable because everything is **linear in the variables**.

**Key mechanics:**
- LP: linear objective and each constraint linear in decision variables
- Used in production, transport, scheduling, finance, healthcare supply
- "Linear" means algebra in $x$, not that the real world is always linear economics
- Software expects mathematics, not English prose

| Block | Role |
| --- | --- |
| Decision variables | Quantities Meridian chooses |
| Objective | Single linear goal |
| Constraints | Resource and policy limits |
| $x\ge 0$ | Non-negativity is part of standard form |

**Exam Tip:** Forgetting $x\ge 0$ in standard form — negative buses are meaningless and models look incomplete to solvers

> **LP Building Blocks** = Linear objective + linear constraints + nonnegative variables → corner optimum theorem applies

---

## Standard Form Translation — Solver-Ready English

**The Story:** Let $x_1$ be large buses, $x_2$ small buses. Meridian writes $\min Z = C_L x_1 + C_B x_2$ subject to $50x_1+40x_2\ge 400$, $x_1+x_2\le 9$, fleet caps, and $x_1,x_2\ge 0$. The same template feeds Excel Solver, LINGO, and `linprog`.

**Key mechanics:**
- Minimize or maximize — pick one convention and stay consistent
- Every rule becomes an inequality or equality in variables
- Parameters $(C_L,C_B)$, seat counts enter coefficients and RHS
- Complete models always declare non-negativity

| Constraint | Math | Story |
| --- | --- | --- |
| Seating | $50x_1+40x_2\ge 400$ | Transport everyone |
| Drivers | $x_1+x_2\le 9$ | Staff limit |
| Non-negativity | $x_1,x_2\ge 0$ | No negative fleets |

**Exam Tip:** Reversing $\ge$ vs $\le$ when shading the feasible region — one flipped inequality can empty or inflate the polygon wrongly

> **Standard Form Translation** = Name variables, write linear objective, list every constraint and $x\ge 0$

---

## Feasible Region and Corner Theorem — Shade Before You Optimize

**The Story:** For production mix $(x,y)$ with labour $2x+y\le 100$ and machine $x+2y\le 80$, Meridian shades the polygon. Plan $(50,20)$ violates both limits — **infeasible** regardless of profit. The **Fundamental Theorem of LP** says an optimum (when it exists) lies at a **vertex** of that polygon.

**Key mechanics:**
- For $\le$ constraints in 2D, feasible points lie below lines plus $x,y\ge 0$
- Intersection of binding lines gives interior corners: solve $2x+y=100$, $x+2y=80$ → $(40,20)$
- Graphical method: evaluate objective at every corner
- One violated constraint disqualifies the entire plan

| Plan $(x,y)$ | Verdict |
| --- | --- |
| $(20,20)$ | Feasible |
| $(40,20)$ | Feasible corner |
| $(50,20)$ | Infeasible (labour) |

**Exam Tip:** Checking only one constraint when testing a candidate point — feasibility requires **all** constraints simultaneously

> **Feasible Region and Corner Theorem** = Optimum at an extreme point of the feasible polytope (when optimum exists)

---

## Simplex Walk on the Corners — Slack as Spare Capacity

**The Story:** In high dimensions Meridian cannot draw the polygon. **Simplex** starts at a corner (all resources slack = full unused capacity), enters the variable with most negative reduced cost in the $Z$ row (max problem), leaves via minimum ratio test on the pivot column, pivots, repeats until no improving corner remains. Slack $s_i$ turns $a^\top x\le b$ into $a^\top x+s=b$ — unused resource.

**Key mechanics:**
- Himalayan orchards style: $\max Z=x_1+2x_2$ with resource rows plus slacks
- Entering: most negative $Z$-row coefficient (max)
- Leaving: min $\mathrm{RHS}/$ positive pivot column entry
- Zero slack at optimum ⇒ **binding** constraint; positive slack ⇒ spare capacity

| Step | Maximization rule |
| --- | --- |
| Enter | Most negative $Z$ coefficient |
| Leave | Minimum ratio test |
| Stop | No negative $Z$ row entries |

**Exam Tip:** Expanding a binding resource with positive slack at optimum — buying more of a non-binding resource may not change profit

> **Simplex Walk on the Corners** = Algebraic corner hopping; slacks reveal which caps actually bite

---


# PART 3: THE PRICE BOARD ON THE WALL (Week 3)
*Dual voices, shadow prices, ranges*

---

## Primal Chooses, Dual Prices — Two Hats, One Economy

**The Story:** The **primal** dispatch picks quantities $x$. The **dual** procurement desk posts **resource prices** $y$. For $\max c^\top x$ s.t. $Ax\le b$, $x\ge 0$, the dual is $\min b^\top y$ s.t. $A^\top y\ge c$, $y\ge 0$. Each primal row becomes a dual variable; each primal column becomes a dual constraint.

**Key mechanics:**
- Primal constraint $i$ ↔ dual variable $y_i$ (shadow price candidate)
- Matrix $A$ transposes to $A^\top$; RHS $b$ and objective $c$ swap roles
- Dual variables interpret marginal value of resources
- Weak duality: dual objective $\le$ primal for feasible pairs
- Recipe: standardize primal → flip min/max → transpose $A$ → swap $b$ and $c$ → align inequality signs

| Primal object | Dual object |
| --- | --- |
| Constraint $i$ | Variable $y_i$ |
| Variable $x_j$ | Constraint column $j$ |
| RHS $b$ | Dual objective coefficients |

**Exam Tip:** Memorizing one inequality pattern without deriving from standard form — min-cost primal with $Ax\ge b$ pairs to a **max** dual with different inequality directions

> **Primal Chooses, Dual Prices** = Same allocation problem: quantities vs resource valuation

---


## Shadow Prices — When to Buy One More Ton

**The Story:** Garment cotton at 24 kg yields max profit INR 10,000; at 25 kg profit rises to INR 10,012 ⇒ shadow price $y_1=12$ per kg. **Buy** extra cotton only if unit price **< 12**. Positive slack ⇒ zero shadow price (resource not scarce at optimum).

**Key mechanics:**
- Shadow price = improvement in optimal objective per extra unit of resource $i$ (holding basis pattern locally)
- Binding constraint: slack $s_i=0$, shadow may be $>0$
- Abundant resource: $s_i>0$, shadow $y_i=0$

| Signal | Slack | Shadow | Action |
| --- | --- | --- | --- |
| Scarce | 0 | $>0$ | Buy if price $< y_i$ |
| Abundant | $>0$ | 0 | Ignore marginal purchases |

**Exam Tip:** Treating shadow price as universal forever — it is **local** to the current optimal corner; large RHS shifts can change the basis

> **Shadow Prices** = Dual optimal $y_i$ values marginal worth of resource $i$ at the optimum

---

## Strong Duality and Complementary Slackness — No Idle Gold

**The Story:** At LP optimum, **strong duality** gives $c^\top x^* = b^\top y^*$: total resource value at shadow prices equals primal optimum. **Complementary slackness** $y_i s_i=0$ — you cannot simultaneously have leftover cotton **and** a positive cotton price at optimum.

**Key mechanics:**
- Weak duality bounds; strong duality equates optima (both feasible)
- Complementary slackness links tableau slacks to dual positives
- Economic story: unused capacity is free at the margin; scarce capacity is priced

| Case | Slack | Shadow | Reading |
| --- | --- | --- | --- |
| Fully used | 0 | may be $>0$ | Worth relaxing if cheap enough |
| Leftover | $>0$ | 0 | Not limiting now |

**Exam Tip:** Claiming positive shadow price implies positive slack — complementary slackness forbids both from being positive together

> **Strong Duality and Complementary Slackness** = $c^\top x^*=b^\top y^*$ and $y_i s_i=0$ tie algebra to procurement logic

---

## Reduced Costs — Why a Product Sits Off the Truck

**The Story:** For non-basic product $j$, reduced cost $\bar c_j = c_j - y^\top a_j$ measures how many rupees short its profit is of paying for its resource cocktail. Premium soda profit 20 with resource imputed value 24 ⇒ $\bar c_j=-4$: need +4 to enter the plan.

**Key mechanics:**
- Basic variables: in solution at positive level (for nondegenerate case)
- Non-basic at zero: reduced cost explains exclusion
- Shadow prices value **resources**; reduced costs judge **activities**

**Exam Tip:** Using reduced cost to price a **constraint** — reduced cost is for **columns/activities**, shadow price for **rows/resources**

> **Reduced Costs** = $\bar c_j = c_j - y^\top a_j$ scores dormant products against imputed input cost

---

## Ranges of Optimality — When the Corner Still Wins

**The Story:** After solving once, Meridian tracks how far a profit coefficient can move before another corner overtakes. Inside the **range of optimality**, the production mix stays; outside, re-optimize. Post-optimality is cheaper than rebuilding models from zero when parameters drift slightly.

**Key mechanics:**
- Sensitivity on objective coefficients and RHS
- Same corner ⇒ keep dispatch plan; different corner ⇒ full re-solve
- Shadow prices and reduced costs feed capital budgeting prioritization

| Technique | Question |
| --- | --- |
| Shadow price | Value of +1 resource |
| Reduced cost | Gap for excluded product |
| Allowable range | When to re-solve? |

**Exam Tip:** Thinking profit rose so the plan must change — inside allowable range, objective value changes but **mix** can stay fixed

> **Ranges of Optimality** = Interval where current optimal basis remains optimal

---

# PART 4: THE OPEN HILL OUTSIDE THE WAREHOUSE (Week 4)
*No explicit walls, marginal economics, curvature*

---

## Unconstrained Does Not Mean Unlimited — Costs Inside the Objective

**The Story:** Meridian drops the line "marketing spend $\le$ 50L" but keeps financing cost inside $C(x)$. The problem $\max_x P(x)=R(x)-C(x)$ still punishes overspending through diminishing returns — trade-offs move **inside** revenue and cost curves.

**Key mechanics:**
- Decision vector $x$ (spend, volume, mix)
- Explicit constraints absent; economic limits live in $R$ and $C$
- Many algorithms (GD, Newton, ML losses) start from unconstrained smooth objectives
- Constrained framing asks "allowed?"; unconstrained asks "worth it?"

| Framing | Question |
| --- | --- |
| Constrained | What is permitted? |
| Unconstrained objective | What is economically optimal? |

**Exam Tip:** Saying unconstrained means infinite budget — financing and convex costs still cap sensible spend

> **Unconstrained Does Not Mean Unlimited** = Trade-offs folded into $R(x)-C(x)$

---

## Stationary Points and MB = MC — Where Slope Flattens

**The Story:** Stationary points satisfy $P'(x)=R'(x)-C'(x)=0$ ⇒ **marginal revenue equals marginal cost**. Sign of $P'$ tells whether extra spend still pays: positive ⇒ rise; negative ⇒ fall. Shapes include peaks, valleys, and saddles/inflections — FOC alone does not pick winners.

**Key mechanics:**
- $P'(x)>0$: profit increasing in $x$
- $P'(x)=0$: stationary candidate
- $P'(x)<0$: profit decreasing
- Pitfall: $f(x)=x^3$ has $f'(0)=0$ but no extremum

**Exam Tip:** Declaring MB=MC point a maximum without curvature check — FOC locates candidates only

> **Stationary Points and MB = MC** = $R'(x)=C'(x)$ at interior candidates for profit extrema

---

## FOC and SOC — Investigate, Then Classify Curvature

**The Story:** Meridian's three-move dance: define $P(x)$, solve $P'(x)=0$, then read $P''(x^*)$. Two startups can share FOC at 75L spend yet one is peak ($P''<0$), one valley ($P''>0$); $x^3$ at 0 has $f'=0$ but no extremum. Multivariate analog later: $\nabla f=0$ plus Hessian sign.

**Key mechanics:**
- FOC generates candidates (include boundaries on capped domains)
- SOC: $P''<0$ local max profit; $P''>0$ local min cost; $P''=0$ inconclusive
- SOC proves **local** quality until global concavity/convexity extends

| $P''(x^*)$ | Classification |
| --- | --- |
| $<0$ | Local maximum |
| $>0$ | Local minimum |
| $=0$ | Need higher-order or local inspection |

**Exam Tip:** Stopping at MB=MC without SOC — and claiming global max without concavity on the whole domain

> **FOC and SOC** = $P'=0$ locates candidates; $P''$ (or Hessian) classifies them

---

## Convex Sets and Convex/Concave Functions — One Bowl, One Peak

**The Story:** Convex feasible sets: chord between two legal points stays legal. Convex **cost** functions are bowls (one bottom); **concave profit** curves are single-peaked tents. For minimizing convex $f$, any local min is global; for maximizing concave $P$, any local max is global.

**Key mechanics:**
- Convex set: $\lambda x+(1-\lambda)y$ in set for $\lambda\in[0,1]$
- Convex $f$: chord above graph; concave $f$: chord below (profit style)
- Non-convex landscapes: multiple hills; algorithms may stick locally

| Shape | Optimization | Global guarantee |
| --- | --- | --- |
| Convex $f$ | Minimize | Local min = global min |
| Concave $P$ | Maximize | Local max = global max |

**Exam Tip:** Maximizing a convex function over a box — interior optimum may be a **minimum** of the convex shape; match objective sense to curvature

> **Convex Sets and Convex/Concave Functions** = Geometry that upgrades local certificates to global ones

---

## Four-Step Global Argument — Stop Shopping Alternate Budgets

**The Story:** To certify global max at marketing spend $x^*$: (1) FOC $P'(x^*)=0$, (2) SOC $P''(x^*)<0$, (3) $P''(x)<0$ for all relevant $x$ (concavity), (4) conclude global maximum. Desired properties: feasible, stationary, unique, stable, globally optimal.

**Key mechanics:**
- Step 3 is what promotes local to global
- Without concavity, comparing neighbors 70L/75L/80L proves local only
- Stability: small parameter noise should not flip decision wildly

| Property | Meaning |
| --- | --- |
| Stationary | Found via $P'=0$, not guesswork |
| Globally optimal | No better $x$ anywhere in domain |

**Exam Tip:** Omitting step 3 on concave profit curves — exams often explicitly ask for the global promotion argument

> **Four-Step Global Argument** = FOC + SOC + global concavity ⇒ global maximum for profit

---

# PART 5: THE RADIO DIAL IN THE FOG (Week 5)
*Iterative first-order search*

---

## Why Iterate — No Closed Form at Million-Dimensional Desks

**The Story:** Meridian cannot solve $\nabla J=0$ symbolically when $J$ has millions of weights. **Iterative optimization** initializes, evaluates loss, nudges along improving direction, repeats until marginal gain vanishes — like tuning a radio dial until static clears.

**Key mechanics:**
- Loop: initialize → evaluate $J$ or $\nabla J$ → improve → update → stop
- Local information only at current point scales to large $n$
- Four knobs: cost $J$, gradient supply, step size $\alpha$, stopping rule

**Exam Tip:** Assuming Week 4 calculus always applies — high-dimensional models need iterative first-order methods

> **Why Iterate** = Scalable search uses local slope, not global closed-form roots

---

## Gradient Points Uphill — Walk the Other Way to Minimize

**The Story:** $\nabla J(w)$ points steepest **ascent** on loss. To **minimize**, Meridian steps **against** it: $w_{k+1}=w_k-\alpha\nabla J(w_k)$. To maximize profit, flip sign. First-order means gradient only — no Hessian.

**Key mechanics:**
- Direction from $\nabla J$; magnitude tells remaining steepness
- Minimization update uses minus sign
- Magnitude $\|\nabla J\|\approx 0$ near stationarity

| Goal | Update |
| --- | --- |
| Minimize loss | $w_{k+1}=w_k-\alpha\nabla J$ |
| Maximize $f$ | $w_{k+1}=w_k+\alpha\nabla f$ |

**Exam Tip:** Adding gradient for minimization — classic sign error; loss descent subtracts

> **Gradient Points Uphill** = Minimize by stepping opposite $\nabla J$

---

## Training as Optimization — Forward, Loss, Backward, Update

**The Story:** Predictive models treat weights $w$ as decisions. Forward pass builds $\hat y$; loss $J$ scores error; **backprop** delivers $\nabla J$ via chain rule; update moves $w$. Large $\|\nabla J\|$ ⇒ still far from flat region.

**Key mechanics:**
- $J$ quantifies prediction gap (MSE, cross-entropy, etc.)
- Backprop: forward → loss → backward partials → gradient vector
- Convergence signals: small $\|\nabla J\|$, small $\Delta J$, iteration budget

**Exam Tip:** Calling backprop a separate optimizer — it is a **gradient computation** engine feeding GD-style updates

> **Training as Optimization** = Same Meridian loop: measure error, compute slope, nudge parameters

---

## Learning Rate $\alpha$ — Distance, Not Direction

**The Story:** $\alpha$ controls step **length**. Too small: safe but slow bill. Too large: oscillation or divergence past the bowl bottom. Practical fixes: grid search on validation loss, schedules decaying $\alpha$, adaptive methods (AdaGrad, RMSProp, Adam).

**Key mechanics:**
- $\alpha$ does not change descent direction, only step size
- Oscillation often diagnosed by lowering $\alpha$ first
- Steps shrink naturally as $\|\nabla J\|$ shrinks if $\alpha$ is moderate

| Regime | Behavior |
| --- | --- |
| Tiny $\alpha$ | Stable, many iterations |
| Too large | Overshoot / diverge |

- Stopping: iteration cap, small $|\Delta J|$, small $\|\nabla J\|$, or target metric; gradient compute dominates cost per step

**Exam Tip:** Blaming architecture when loss oscillates — inspect $\alpha$ before redesigning the model

> **Learning Rate $\alpha$** = Step length knob paired with gradient direction; pair with explicit stopping rules

---


# PART 6: THE CURVATURE COMPASS (Week 6)
*Newton and the Hessian*

---

## Why Second Order — Same Slope, Different Valley Width

**The Story:** Two trail points share $\nabla f$ but one sits in a wide basin, one in a narrow gorge. Fixed $\alpha$ steepest descent **zig-zags** across tight valleys. Second-order methods read **curvature** to scale steps — highway vs hairpin.

**Key mechanics:**
- First-order: direction from $\nabla f$, distance from tuned $\alpha$
- Curvature: how fast slope changes (second derivative / Hessian)
- Narrow valleys cause inefficient GD paths

| Information | Answers |
| --- | --- |
| $\nabla f$ | Which way |
| Hessian $H$ | How slope bends |

**Exam Tip:** Assuming identical gradient ⇒ identical good step — compare $H$ at the two points

> **Why Second Order** = Curvature informs step scale beyond steepest descent

---

## The Hessian Matrix — Mattress Coupling

**The Story:** For multivariate $f$, symmetric $H_{ij}=\partial^2 f/\partial x_i\partial x_j$. Diagonal terms are own-variable bending; off-diagonal coupling moves one corner of the mattress when another is pressed. For quadratic $\frac{1}{2}x^\top Hx+c^\top x$, $H$ is constant and $\nabla^2 f=H$.

**Key mechanics:**
- $H\succ 0$: bowl (min); $H\prec 0$: hill (max); indefinite: saddle (only in $n\ge 2$)
- Eigen-signs summarize shape
- Mem shorthand: **gradient → move; Hessian → bend**

**Exam Tip:** Declaring Hessian positive definite without checking — indefinite $H$ yields saddle, not minimum

> **The Hessian Matrix** = Organized second partials encoding local surface shape

---

## Newton Step — Solve $Hd=-\nabla f$

**The Story:** Newton fits a local quadratic, jumps toward its minimizer. 1D: $\Delta x=-f'/f''$. Multi-D: $d_k=-H(x_k)^{-1}\nabla f(x_k)$, implemented by solving $H d=-\nabla f$ without explicit inverse. Target: $\nabla f(x^\star)=0$.

**Key mechanics:**
- Update $x_{k+1}=x_k+d_k$
- Solve linear systems for numerical stability
- Line search can globalize raw Newton steps

**Exam Tip:** Forming $H^{-1}$ explicitly on exams — state **solve** $Hd=-\nabla f$

> **Newton Step** = Curvature-scaled correction toward stationary point

---

## Choosing GD vs Newton — Dimension and Smoothness

**The Story:** Pick **GD** for very large $n$, cheap gradients, ill-conditioned Hessians impractical (deep learning default). Pick **Newton** for moderate smooth problems needing few high-precision solves. Safeguards: damping, modified Hessian, line search.

**Key mechanics:**
- Newton: $-H^{-1}\nabla f$ direction; Rosenbrock shows $H$ rotates step off raw $-\nabla f$
- GD: $-\nabla f$ with $\alpha$; often linear convergence vs local quadratic for Newton
- Per-step cost: $O(n)$ gradient vs $O(n^3)$ dense solve; total work = iterations $\times$ step cost

| Prefer GD | Prefer Newton |
| --- | --- |
| Millions of parameters | Small/medium $n$, smooth $f$ |
| No reliable $H$ | Accurate derivatives |

**Exam Tip:** Using full Newton in deep learning without saying impractical — cite $O(n^3)$ and memory

> **Choosing GD vs Newton** = Match algorithm bill to dimension and derivative quality

---

# PART 7: THE CURVED BOWL WITH FENCES (Week 7)
*Quadratic programming and KKT*

---

## QP Standard Form — Linear Fences, Curved Floor

**The Story:** Meridian keeps **linear** constraints from LP but lets the objective curve: $\min_x \frac{1}{2}x^\top Hx + c^\top x$ s.t. $Ax+b=0$, $Cx+d\le 0$. Portfolio risk $\frac{1}{2}x^\top\Sigma x$ is the flagship — covariances couple assets.

**Key mechanics:**
- $H$ symmetric: quadratic part; $c$ linear term
- Feasibility question separate from optimality
- Feasible portfolio $\neq$ optimal portfolio

| Symbol | Typical meaning |
| --- | --- |
| $H$ | Covariance / interaction matrix |
| $c$ | Expected returns / linear costs |

**Exam Tip:** Declaring QP because constraints are quadratic — QP standard form here has **linear** constraints, **quadratic** objective

> **QP Standard Form** = $\min \frac{1}{2}x^\top Hx + c^\top x$ with linear constraints

---

## Gradients Fixed by $H$ — Stationarity at $Hx+c=0$

**The Story:** For $\frac{1}{2}x^\top Hx+c^\top x$, gradient $\nabla f(x)=Hx+c$ constant in curvature sense; Hessian $\nabla^2 f=H$ everywhere. Unconstrained candidate: $Hx+c=0$ ⇒ $x=-H^{-1}c$ if invertible. Definiteness of $H$ decides min vs saddle.

**Key mechanics:**
- $H\succ 0$: strict bowl, unique unconstrained min
- $H\succeq 0$: convex, possibly flat directions
- Indefinite $H$: stationary point may be saddle

| $H$ | Unconstrained geometry |
| --- | --- |
| Positive definite | Unique global minimum |
| Indefinite | Saddle risk |

**Exam Tip:** Solving $Hx+c=0$ and stopping — with constraints you need **KKT**, not only stationarity in $\mathbb{R}^n$

> **Gradients Fixed by $H$** = $\nabla f=Hx+c$, $\nabla^2 f=H$ constant for pure quadratic objective

---

## Convex QP — Local Min Equals Global

**The Story:** If $H\succeq 0$ and feasible set from linear constraints is convex, any **local** minimum is **global**. Covariance matrices $\Sigma$ are PSD by construction — risk bowls are convex before extra assumptions.

**Key mechanics:**
- Convex feasible set: intersections of half-spaces and hyperplanes
- Convex QP: trustworthy global min at KKT point (regularity)
- Empty feasible set still possible — convex $f$ cannot fix infeasibility

**Exam Tip:** Asserting global optimum without verifying $H\succeq 0$ — indefinite $H$ breaks global certificate

> **Convex QP** = $H\succeq 0$ plus linear constraints ⇒ local optimum is global

---

## KKT Four Conditions — Forces Balance at the Fence

**The Story:** At constrained optimum, objective push balances constraint forces. Multipliers $\lambda$ (equalities) and $\mu\ge 0$ (inequalities) price binding rules. Conditions: **stationarity**, **primal feasibility**, **dual feasibility**, **complementary slackness** $\mu_i(C_i\omega+d_i)=0$.

**Key mechanics:**
- Stationarity: $H\omega^\star+c+A^\top\lambda^\star+C^\top\mu^\star=0$
- Inactive inequality ⇒ $\mu_i=0$
- Binding cap with $\mu>0$ ⇒ marginal value of relaxing cap

| Condition | Plain reading |
| --- | --- |
| Stationarity | No improving feasible direction |
| Complementary slackness | No price on non-binding inequalities |

**Exam Tip:** Listing primal feasibility only as "optimization" — KKT stationarity carries economic balance content

> **KKT Four Conditions** = Stationarity + primal + dual + complementary slackness

---

## OLS as Unconstrained QP — Normal Equations Desk

**The Story:** Regression minimizes $\frac{1}{2}\|y-X\beta\|^2$ — quadratic in $\beta$ with $H=X^\top X$, $c=-X^\top y$. Stationarity gives **normal equations** $X^\top X\beta=X^\top y$, solution $\beta^\star=(X^\top X)^{-1}X^\top y$ when invertible.

**Key mechanics:**
- OLS is flagship unconstrained convex QP
- $X^\top X\succeq 0$ always
- Squared loss penalizes large errors heavily — modeling choice

| Problem | $H$ | Constraints |
| --- | --- | --- |
| Markowitz | $\Sigma$ | Budget, bounds |
| OLS | $X^\top X$ | None |

**Exam Tip:** Confusing OLS with constrained LASSO — OLS has no $\ell_1$ penalty; sparsity comes in Week 11

> **OLS as Unconstrained QP** = Normal equations are $\nabla f=0$ for squared error

---


# PART 8: HALLWAY WALLS AND CLIPPED STEPS (Week 8)
*Gradient projection*

---

## Constrained Means Feasible Competitors Only — Compass Meets Wall

**The Story:** Minimize $f(x)$ for $x\in\Omega$. Gradient still points downhill, but Meridian may not walk through walls. Infeasible $x$ with low $f$ is **invalid**. Primal methods need **feasible start** $x_0\in\Omega$ and respect active constraints shaping tangent directions $Ap=0$ for linear actives.

**Key mechanics:**
- Feasible region $\Omega$ from equalities, inequalities, bounds
- Active constraint: holds with equality at current $x$
- $\nabla f$ computation unchanged; **feasible direction** selection changes

**Exam Tip:** Reporting best objective among infeasible trials — only $\Omega$ points compete

> **Constrained Means Feasible Competitors Only** = Feasibility filters candidates before objective comparison

---

## Box Projection and Tangent Directions — Clip the Budget Line

**The Story:** For bounds $\ell\le x\le u$, coordinate projection $P_\Omega(y)_i=\max(\ell_i,\min(y_i,u_i))$. For active linear equalities, remove normal component from raw descent to stay tangent: $p=(I-A^\top(AA^\top)^{-1}A)s$ so $Ap=0$. Path **kinks** at breakpoints when a variable hits a bound.

**Key mechanics:**
- Feasible-direction methods update $x$ directly
- Piecewise linear search paths with bounds
- Each keystroke on budget within caps — operations story

**Exam Tip:** Applying box projection formula to equality constraints — use tangent projector instead

> **Box Projection and Tangent Directions** = Clip coordinates or null-space step to preserve feasibility

---

## Projected Gradient Update — Step, Then Legalize

**The Story:** Core update $x_{k+1}=P_\Omega(x_k-\alpha_k\nabla f(x_k))$. Five stages: feasible start → gradient → trial step → project → line search/stop. Gradient proposes; projection enforces rules.

**Key mechanics:**
- Trial point may be infeasible by design
- Accepted iterates must lie in $\Omega$
- For QP with bounds, $x(t)=P_\Omega(x-t\nabla f)$ piecewise linear in $t$

| Stage | Role |
| --- | --- |
| Trial | $x_k-\alpha\nabla f$ |
| Project | Map into $\Omega$ |

**Exam Tip:** Shrinking $\alpha$ until trial feasible without projection — projection is the defining operator, not optional

> **Projected Gradient Update** = $x_{k+1}=P_\Omega(x_k-\alpha\nabla f(x_k))$

---

## Breakpoints and Cauchy Point — Kinks Along the Ray

**The Story:** Along ray $x-t\nabla f$, breakpoint times $t_i$ mark when coordinate $i$ hits a bound. Sort breakpoints; on each segment the projected direction is fixed; minimize 1D quadratic along segment. **Cauchy point** is first segment interior minimum that is valid.

**Key mechanics:**
- For $g_i=(\nabla f)_i$, hitting upper bound from below: $t_i=(x_i-u_i)/g_i$ when $g_i<0$
- Minimum only at segment right endpoint ⇒ march to next segment
- Cauchy point ≠ full Newton on free subspace but guides progress

| Quantity | Role |
| --- | --- |
| Breakpoint | First bound contact time |
| Cauchy point | First genuine interior minimum along projected path |

**Exam Tip:** Taking full unconstrained step length on a bounded QP — must respect breakpoint schedule

> **Breakpoints and Cauchy Point** = Piecewise linear projected path + segment-wise line search

---

## Convergence Signs — Stillness Is Not Optimality

**The Story:** Stop when **projected progress** ends **and** bound KKT-like signs hold: interior coordinates have zero gradient contribution; on lower bound gradient cannot push decrease through that coordinate. Zero movement alone can trap at non-optimal faces.

**Key mechanics:**
- Active set: variables stuck on bounds
- Subspace minimization refines free coordinates (often approximate CG)
- Combine progress test with optimality signs

**Exam Tip:** Stopping when $x_{k+1}=x_k$ only — verify multipliers/sign conditions for bound constraints

> **Convergence Signs** = Projected stationarity plus bound optimality checks

---


# PART 9: THE MARIONETTE EQUALITY (Week 9)
*Reduced gradient / GRG*

---

## Equalities Shrink Degrees of Freedom — Seesaw Weights

**The Story:** Constraints $g_i(x)=0$ link variables. **Basic** variables $y$ adjust to keep equalities satisfied; **nonbasic** $x$ carry the search. Steel forecast blend: $w_1+w_2=1$, $w_i\ge 0$ ⇒ one effective degree of freedom on a segment, not the full plane.

**Key mechanics:**
- Partition $x$ into basic $y$ and nonbasic $x$
- Reduced space optimization over $x$ only
- Full $\nabla f$ ignores required motion in $y$

| Role | Job |
| --- | --- |
| Nonbasic $x$ | Search direction |
| Basic $y$ | Answer to equalities |

**Exam Tip:** Optimizing all variables independently when equalities tie them — true search lives in reduced dimension

> **Equalities Shrink Degrees of Freedom** = Basics determined by nonbasics along $g=0$

---

## Reduced Gradient — Direct Plus Indirect Slope

**The Story:** Moving nonbasic $x$ forces basics $y(x)$ to wiggle. Reduced gradient for linearized $Ay+Nx=b$:
$\nabla F(x)=\nabla_x f - N^\top(B^{-1})^\top\nabla_y f$ with basis $B=\partial g/\partial y$ nonsingular. Conceptual scalar form adds $(\partial y/\partial x)^\top\nabla_y f$ to $\nabla_x f$.

**Key mechanics:**
- $B$ must be nonsingular for implicit sensitivity $dy/dx=-B^{-1}N$
- $\nabla F$ measures feasible improvement, not raw partials
- MAPE objectives on steel blends use this machinery

**Exam Tip:** Using $\nabla_x f$ alone under equalities — forgets indirect coupling through $y(x)$

> **Reduced Gradient** = $\nabla F$ accounts for basic adjustments preserving constraints

---

## GRG Algorithm Loop — Basis Changes at Bounds

**The Story:** Start feasible with valid basis → solve for $y$ → compute $\nabla F$ and descent on $x$ → bounded line search updating $x$ → re-solve $g(y,x)=0$ for $y$ each trial → if basic hits bound, **change basis** → stop on small $\|\nabla F\|$ or objective/plateau tolerances.

**Key mechanics:**
- Feasibility at **every** accepted trial — no fix-up after step
- Basis swap when basic variable hits bound (degeneracy caveats)
- Line search compares $f$ only on feasible trials

**Exam Tip:** Accepting lower $f$ at infeasible point — constrained decision-making rejects it outright

> **GRG Algorithm Loop** = Partition, reduce, line search, re-solve, pivot basis on bound hits

---

## Steel Forecast Case — MAPE vs RMSE Verdict

**The Story:** Terregrossa & Sener steel combination: constrained GRG hit lowest MAPE (~6.13%) with weights ~43%/57%; ARIMA alone had higher MAPE but better RMSE. Statistical tests may not separate GRG from WLS — **validate** before hedging bets on one error metric.

**Key mechanics:**
- Objective: minimize MAPE of convex forecast combination
- Compare iterations **and** function evaluations and runtime
- Lowest MAPE $\neq$ automatic dominance across metrics

| Model | MAPE (illustrative) | Note |
| --- | --- | --- |
| Constrained GRG | 6.13% | Lowest MAPE in study |
| ARIMA alone | 6.68% | Better RMSE |

**Exam Tip:** Declaring winner on one metric only — report RMSE / tests when stakes are high

> **Steel Forecast Case** = GRG finds feasible weights; multi-metric validation still required

---

# PART 10: TWO DESKS, ONE THERMOSTAT (Week 10)
*Primal-dual optimization*

---

## Primal Plan, Dual Price — Factory Schedule vs Capacity Invoice

**The Story:** **Primal** Meridian picks schedules $x$ minimizing cost. **Dual** posts multipliers $\lambda_i$ on each capacity equation — shadow **prices** for relaxing limits. Weak duality: feasible dual value $\le$ feasible primal cost. Strong duality (regularity): optima **equal**.

**Key mechanics:**
- One constraint ↔ one dual variable (in standard counting)
- Feasible primal violations make plan unusable regardless of cheap cost
- Dual answers "what is an hour of capacity worth at optimum?"

**Exam Tip:** Optimizing cost while violating a supply constraint — primal feasibility precedes dual interpretation

> **Primal Plan, Dual Price** = Two views; strong duality equates optimal values

---

## Complementary Slackness — Empty Seat, Zero Fare

**The Story:** For inequality $h(x)\le 0$ with slack $s\ge 0$, optimum satisfies $\lambda_i s_i=0$. Leftover capacity ⇒ zero marginal price. **Binding** constraint may still have $\lambda=0$ if tightening would not improve objective at margin.

**Key mechanics:**
- Scarce resource pattern: $s=0$, $\lambda$ may be $>0$
- Binding $\neq$ automatically valuable
- LP triad: primal feas + dual feas + complementarity

| At optimum | Slack | Multiplier |
| --- | --- | --- |
| Room to spare | $>0$ | $0$ |
| Tight | $0$ | may be $0$ or $>0$ |

**Exam Tip:** Asserting positive multiplier whenever constraint binds — binding without marginal value happens

> **Complementary Slackness** = $\lambda_i s_i=0$ links slacks to duals

---

## Coupled Updates and Residuals — Thermostat and Bill Together

**The Story:** Primal-dual methods update $x$ and $\lambda$ jointly from **primal residual** (constraint violation) and **stationarity residual** $\|\nabla_x\mathcal{L}\|$. Illustrative equalities-only update: $x_{k+1}=x_k-\alpha\nabla_x\mathcal{L}$, $\lambda_{k+1}=\lambda_k+\beta h(x_k)$ for $h(x)=0$. Flat objective with violated constraints means **stall**, not success.

**Key mechanics:**
- Lagrangian $\mathcal{L}(x,\lambda)=f(x)+\lambda^\top h(x)$ (+ $\mu$ terms for inequalities)
- Stop only when residuals small, signs correct, complementarity satisfied
- Read both progress on $f$ and feasibility

**Exam Tip:** Stopping because objective flat while $h(x)\neq 0$ — check primal residual first

> **Coupled Updates and Residuals** = Joint primal-dual moves driven by KKT residuals

---

## Merit Functions and Three Frameworks — Penalize Wall Crashes

**The Story:** **Merit** $\Phi(x)=f(x)+\rho\|h(x)\|_1$ ranks steps that improve fit **and** reduce violation. Families: **active-set** (work binding constraints), **Newton on KKT** (fast local finish), **interior-point** (slacks $p+s=K$, log barrier, shrink $\mu$).

**Key mechanics:**
- Proposed step $x_{k+1}=x_k+\alpha d_k$ accepted if merit improves
- Interior-point keeps strict inequalities with barrier
- Match algorithm to problem shape and scale
- Fair comparison: same tolerances → confirm feasibility → compare runtime/evaluations (not iteration count alone)

| Approach | Strength | Limit |
| --- | --- | --- |
| Primal | Interpretable $x$ | Hard feasibility |
| Dual | Shadow prices | Plan indirect |
| Primal-dual | Balanced residuals | Costly steps |

**Exam Tip:** Claiming interior-point ignores feasibility — it maintains $s>0$ via barrier until tolerance tightens

> **Merit Functions and Three Frameworks** = Score steps on objective plus constraint violation

---


# PART 11: THE SPARSE FORECAST DESK (Week 11)
*LASSO and regularization*

---

## Bias–Variance and $p\gg n$ — Memorizing Noise Routes

**The Story:** Underfit: high train and test error (**bias**). Overfit: low train, much higher test (**variance**). When predictors swamp samples ($p\gg n$), OLS chases spurious word–outcome links. **LASSO** adds L1 penalty to shrink some coefficients to **exact zeros**.

**Key mechanics:**
- OLS minimizes RSS only
- LASSO: $\min_{\beta_0,\beta}\frac{1}{2n}\sum_i(y_i-\beta_0-x_i^\top\beta)^2+\lambda\sum_j|\beta_j|$
- $\lambda=0$ ⇒ OLS; larger $\lambda$ ⇒ sparser models
- Intercept typically unpenalized

| Pattern | Train | Test | Issue |
| --- | --- | --- | --- |
| Overfit | Low | High | Variance |
| Underfit | High | High | Bias |

**Exam Tip:** Citing great training accuracy after high-dimensional fit — demand holdout / CV evidence

> **Bias–Variance and $p\gg n$** = Penalty trades deliberate bias for lower variance

---

## Loss Plus Penalty — Complexity Tax on the Ledger

**The Story:** General form $\mathrm{Loss}(\beta)+\lambda\,\mathrm{Penalty}(\beta)$. LASSO uses $\|\beta\|_1$. **Constrained twin**: minimize loss s.t. $\|\beta\|_1\le t$ — smaller $t$ equals larger $\lambda$ rhetoric.

**Key mechanics:**
- $\lambda\uparrow$: variance down, bias up (typical)
- Purpose of optimization shifts from fit alone to fit+simplicity
- Pick $\lambda$ near minimum validation error, not minimum training loss

**Exam Tip:** Choosing $\lambda$ minimizing training loss — penalty too small resurrects overfit

> **Loss Plus Penalty** = Explicit price on coefficient magnitude

---

## L1 vs L2 Geometry — Diamond vs Circle Cage

**The Story:** **LASSO** (L1) constraint set is a **diamond** with corners on axes — optima often hit corners (zeros). **Ridge** (L2) is a **circle** — smooth shrinkage, rarely exact zeros. Correlated predictors: LASSO may pick one; ridge shares shrinkage.

**Key mechanics:**
- Ridge adds $2\lambda\beta$ to gradient (smooth)
- Standardize predictors before penalizing
- Dropout $\neq$ L2 — different regularization mechanism in neural nets

| Penalty | Zeros | Correlated $X$ |
| --- | --- | --- |
| L1 | Common | May select one |
| L2 | Rare | Shared shrinkage |

**Exam Tip:** Calling dropout an $\ell_2$ penalty — compare methods fairly on same validation protocol

> **L1 vs L2 Geometry** = L1 sparsity from corner solutions; L2 dense shrinkage

---

## Soft Thresholding and Coordinate Descent — Noise Gate at Zero

**The Story:** L1 is non-smooth at 0; subgradient at $\beta_j=0$ is interval $[-\lambda,\lambda]$. **Soft-thresholding** $S(z,\lambda)=\mathrm{sign}(z)\max(|z|-\lambda,0)$: if $|z|<\lambda$, coefficient becomes **0**; else shrink toward 0 by $\lambda$.

**Key mechanics:**
- LS gradient $\nabla_\beta\frac{1}{2n}\|y-X\beta\|^2=-\frac{1}{n}X^\top(y-X\beta)$
- Coordinate descent cycles coordinates with closed-form updates
- Regularization accepts bias to cut variance — goal is holdout performance

| Case | Update |
| --- | --- |
| $|z|<\lambda$ | Set $\beta_j=0$ |
| $|z|\ge\lambda$ | $\mathrm{sign}(z)(|z|-\lambda)$ |

**Exam Tip:** Expecting smooth gradient at $\beta_j=0$ for L1 — use subgradient / soft-threshold logic

> **Soft Thresholding and Coordinate Descent** = Convex nonsmooth L1 solved by coordinate-wise thresholding

---

## Tuning $\lambda$ — CV Inside, Holdout Verdict Outside

**The Story:** **K-fold CV** scores $\lambda$ without peeking at final holdout. **BIC/eBIC** favour parsimony; **stability selection** tracks inclusion frequency. Employee review case: lasso-min CV kept ~171 words with high predictive $R^2$; BIC/ssmb kept ~8 words — **goal** picks the winner.

**Key mechanics:**
- Selected set $S(\lambda)=\{j:\hat\beta_j\neq 0\}$
- Holdout $R^2_{\mathrm{pred}}=1-\frac{\sum_{i\in H}(y_i-\hat y_i)^2}{\sum_{i\in H}(y_i-\bar y_H)^2}$
- Report complexity $|S(\lambda)|$ with accuracy

| Criterion | Emphasis |
| --- | --- |
| CV min error | Prediction |
| BIC / eBIC | Parsimony |
| Stability | Robust inclusion |

**Exam Tip:** Using holdout to pick $\lambda$ then reporting same holdout $R^2$ without shame — that's double dipping; CV tunes, holdout judges once

> **Tuning $\lambda$** = Validation chooses penalty; holdout certifies generalization

---

# PART 12: THE CONVEX STAMP ON NONLINEAR MAPS (Week 12)
*Synthesis and general NLP*

---

## Convex Sets — Rubber Band on the Bowl

**The Story:** Set $S$ is **convex** if every chord between two feasible points stays feasible: $\lambda x+(1-\lambda)y\in S$. Intersections of convex sets remain convex. Half-spaces $a^\top x\le b$ and equalities $Ax=b$ are convex building blocks. Inventory feasible set mixing $s_i\ge 0$ with convex exponential risk constraint stays convex.

**Key mechanics:**
- One counterexample segment leaving $S$ disproves convexity
- Sublevel sets of convex functions are convex
- Nonlinear **constraints** can still yield convex feasible regions

**Exam Tip:** Checking only one midpoint for convexity — definition requires **all** pairs and $\lambda\in[0,1]$

> **Convex Sets** = Chord test; intersections preserve convexity

---

## Convex Functions and Global Min — Marble in One Bowl

**The Story:** Convex $f$ satisfies $f(\lambda x+(1-\lambda)y)\le \lambda f(x)+(1-\lambda)f(y)$ — chord above graph. Twice differentiable: $\nabla^2 f(x)\succeq 0$ on open convex domain. Minimize convex $f$ over convex feasible set ⇒ **local min = global min**. Maximize requires **concave** objective.

**Key mechanics:**
- Examples: $x^2$, $e^x$, $\|x\|$, $-\log x$ on $x>0$
- Nonnegative sum of convex functions stays convex
- Sign of problem (min vs max) pairs with curvature

| Example | Convex for minimization? |
| --- | --- |
| $x^2$ | Yes |
| Affine $3x+2$ | Both convex and concave |

**Exam Tip:** Maximizing a convex function — need concave objective for single-peak global max story

> **Convex Functions and Global Min** = Convex $f$ + convex feasible set ⇒ global minimum at any local minimum

---

## NLP Taxonomy — One Nonlinear Ingredient Changes the World

**The Story:** NLP: $\min f(x)$ s.t. $g_i(x)\le 0$. Linear objective with exponential constraint is still NLP. Structures: unconstrained, linearly constrained, quadratic objective (QP), **QCQP** (quadratic constraints too), separable sums $\sum f_i(x_i)$, **convex programs** (convex $f$, convex inequalities, affine equalities).

**Key mechanics:**
- Classify **each** term separately before solver choice
- Portfolio variance $x^\top Qx$ and risk cap $x^\top Qx\le\rho^2$ are nonlinear pieces
- Non-convex NLP admits multiple local minima

**Exam Tip:** Labeling a model LP because objective is linear — one nonlinear constraint makes it NLP

> **NLP Taxonomy** = Structure table picks algorithm and optimality certificate

---

## Local vs Global and Verification Checklist — Fog on Multiple Hills

**The Story:** Non-convex landscapes trap iterative methods in nearby valleys. **Convex** case upgrades solver output to global optimum. Before trusting $\bar x$: (1) feasible on all constraints, (2) KKT within tolerance, (3) convex certificate or admit **local** only, (4) sensitivity to inputs.

**Key mechanics:**
- Feasible set $F=\{x:g_i(x)\le 0\}$ — one violation ⇒ reject
- KKT on non-convex point ⇒ local stationarity, not global proof
- Starting point matters for non-convex numerical methods

| Check | Pass implies |
| --- | --- |
| Convex + KKT | Global optimum |
| Non-convex + KKT | Local candidate |
| Violated constraint | Ignore objective value |

**Exam Tip:** Presenting KKT satisfaction as global proof without convexity assumptions — state local certificate only

> **Local vs Global and Verification Checklist** = Feasibility verify, then optimality claim matched to convexity

---

## Nonlinear Constraints and KKT Portfolio — Three Locks

**The Story:** Maximize $\mu^\top x$ s.t. $e^\top x=1$, $x^\top Qx\le\rho^2$, $x\ge 0$. Budget linear; risk cap quadratic; shorts ban linear. Slack $b_i-g_i(x)\ge 0$; complementary slackness $y_i[b_i-g_i(x)]=0$. KKT stationarity $\nabla f(\bar x)+\sum_i y_i\nabla g_i(\bar x)=0$ plus primal/dual feas and complementarity.

**Key mechanics:**
- Binding constraint does not force $y_i>0$
- Multipliers interpret marginal value of relaxing constraints (when positive)
- Nonlinear $g_i$ still fits KKT template with gradients $\nabla g_i$

| Constraint | Type |
| --- | --- |
| $e^\top x=1$ | Linear equality |
| $x^\top Qx\le\rho^2$ | Quadratic inequality |

**Exam Tip:** Forgetting $x\ge 0$ in portfolio KKT — sign conditions on multipliers pair with inequality directions

> **Nonlinear Constraints and KKT Portfolio** = Full KKT with nonlinear $g_i$ when regularity holds

---

## Compute, Verify, Interpret — Meridian Closing Ritual

**The Story:** Workflow: formulate → classify convexity/separability → pick method (KKT, interior-point, projection, GRG, piecewise-linear LP for separable convex costs) → compute $\bar x$ → **verify every constraint** → read economics ($\mu^\top\bar x$, risk $\sqrt{\bar x^\top Q\bar x}$, slacks, multipliers). Piecewise-linear approximations trade accuracy for LP tractability.

**Key mechanics:**
- Expected return meaningless if risk or budget constraints fail
- Convex separable costs approximated by breakpoints along each $x_i$
- Interpretation layer equals Week 1 sensitivity discipline at NLP scale

| Model | KKT + convex | Conclusion |
| --- | --- | --- |
| Convex NLP | Yes | Global optimum |
| General non-convex | Yes | Local only |

**Exam Tip:** Skipping constraint substitution check after solver — numerical NLP often slightly violates nonlinear inequalities

> **Compute, Verify, Interpret** = Solver output is a proposal until feasibility and economics are confirmed

---

## Whole-Course Map — Twelve Weeks on One Desk

**The Story:** Meridian's year arc: **W1** model triplet and feasibility mindset → **W2** LP corners and simplex → **W3** dual prices and ranges → **W4** smooth hills FOC/SOC/concavity → **W5** GD radio dial → **W6** Newton curvature → **W7** QP + KKT + OLS → **W8** projection along walls → **W9** GRG equalities → **W10** primal-dual coupling → **W11** LASSO sparsity → **W12** convex NLP stamp and synthesis.

**Key mechanics:**
- Thread A: **feasibility before bragging** about objective values
- Thread B: **dual/multipliers** explain binding limits (capacity, risk, time)
- Thread C: **convexity** promotes local certificates to global claims
- Thread D: **validation** beyond one metric (MAPE vs RMSE; $R^2$ vs model size)
- Method picker: linear ⇒ simplex; shadows ⇒ dual; smooth unconstrained ⇒ GD/Newton; QP ⇒ KKT; box/polyhedron ⇒ projection; equalities ⇒ GRG; sparsity ⇒ LASSO+CV; convex NLP ⇒ convex solver + KKT check

```mermaid
flowchart LR
  W1[W1 Model triplet] --> W2[W2 LP corners]
  W2 --> W3[W3 Dual prices]
  W3 --> W4[W4 Smooth FOC SOC]
  W4 --> W5[W5 Gradient descent]
  W5 --> W6[W6 Newton Hessian]
  W6 --> W7[W7 QP KKT OLS]
  W7 --> W8[W8 Projection]
  W8 --> W9[W9 Reduced gradient]
  W9 --> W10[W10 Primal-dual]
  W10 --> W11[W11 LASSO]
  W11 --> W12[W12 Convex NLP]
```

| Week | Meridian desk metaphor | One formula anchor |
| --- | --- | --- |
| 1 | Dispatch ledger legality | Feasible before optimal |
| 2 | Polygon on the war-room wall | $\min c^\top x$ s.t. $Ax\le b$, $x\ge 0$ |
| 3 | Price board for cotton hours | $c^\top x^*=b^\top y^*$ |
| 4 | Open profit hill | $R'(x)=C'(x)$ |
| 5 | Radio dial in fog | $w_{k+1}=w_k-\alpha\nabla J$ |
| 6 | Curvature compass | $Hd=-\nabla f$ |
| 7 | Curved bowl with fences | $\min \frac{1}{2}x^\top Hx+c^\top x$ |
| 8 | Hallway wall clip | $x_{k+1}=P_\Omega(x_k-\alpha\nabla f)$ |
| 9 | Marionette equalities | $\nabla F=\nabla_x f-N^\top(B^{-1})^\top\nabla_y f$ |
| 10 | Thermostat + invoice | $\mathcal{L}=f+\lambda^\top h$ |
| 11 | Sparse word forecast | $\min\|y-X\beta\|^2+\lambda\|\beta\|_1$ |
| 12 | Convex certification stamp | $\nabla^2 f\succeq 0$, KKT, verify |

**Exam Tip:** Reaching for Newton on a pure LP — classify problem shape first; corners and simplex live in Week 2, not Week 6

| If the problem looks like… | Start with… |
| --- | --- |
| Linear objective and constraints | Simplex / LP solver + dual sensitivity |
| Unconstrained smooth loss | Gradient descent (maybe Newton if small $n$) |
| Quadratic objective, linear constraints | QP + KKT |
| Bounds or simple polyhedron | Gradient projection |
| Equality coupling + bounds | Reduced gradient (GRG) |
| Need sparsity in regression | LASSO + cross-validation |
| Convex nonlinear objective/constraints | Convex NLP solver + KKT verify |

**Exam Tip:** Open with feasibility ("nonempty feasible set; optimum among feasible") before formulas — then match method to problem shape (table above)

> **Whole-Course Map** = Legal routes first; corners and dual prices; gradients/Hessians/projections; holdout validation and convex certificates — Meridian W1–W12

---
