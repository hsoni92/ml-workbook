# Week 1: Optimization Foundations

## Where this fits

This is the first note of the course, so it does two jobs. It introduces the central question of the whole course: given many possible decisions, how do we choose the best one that is actually allowed? And it gives you the vocabulary (decision variables, objective, constraints, parameters, feasible, optimal) that every later week reuses.

The course has twelve weeks. Weeks 1 to 3 build the basic language and the most important tractable model, the linear program. Weeks 4 to 6 move to problems with no constraints and the calculus-based methods that solve them. Weeks 7 to 10 add constraints back, one method at a time. Weeks 11 and 12 connect everything to regularized models in machine learning and to the general nonlinear and convex case.

| Week | Topic | What it adds |
| --- | --- | --- |
| 1 | Optimization foundations | The vocabulary, and how to turn a business problem into a model |
| 2 | Linear programming | Models where everything is linear; graphical method and simplex |
| 3 | Duality and sensitivity | The "shadow" problem behind every LP, and what prices mean |
| 4 | Unconstrained optimization | Optimality conditions when nothing limits the variables |
| 5 | Gradient descent | An iterative method that walks downhill |
| 6 | Newton's method | A faster iterative method that uses curvature |
| 7 | Quadratic programming | Quadratic objective with linear constraints |
| 8 | Gradient projection | Gradient steps that are pulled back into the feasible set |
| 9 | Reduced gradient methods | Eliminating equality constraints to reduce the problem |
| 10 | Primal-dual optimization | Solving a problem and its dual together |
| 11 | LASSO and regularization | Optimization inside machine-learning models |
| 12 | Nonlinear and convex optimization | The general setting and why convexity matters |

Week 2 will take the models built here and restrict them to the linear case, which is the case we can solve completely.

## What you will learn

- Describe optimization as choosing the best feasible decision, and say what "best" and "feasible" each mean.
- Recognize the same three parts (variables, objective, constraints) in diet, blending, advertising, space, project and logistics problems.
- Tell continuous decisions from yes/no (binary) decisions, and say why that matters for the type of model.
- Write a model from a word problem, using the Softa Sofa shipping problem and a refinery procurement problem as guides.
- Separate feasibility from optimality, and find an optimum for small problems with calculus.
- Test whether an optimal decision survives a change in the inputs (sensitivity analysis).

## Key terms

| Term | Plain meaning | Example in this note |
| --- | --- | --- |
| Optimization | Choosing the best option among many, in a systematic way | Choosing a shipping route |
| Decision variable | A quantity you are free to choose | Sofas shipped from plant $i$ to warehouse $j$, written $x_{ij}$ |
| Objective function | One formula that measures how good a decision is, to be maximized or minimized | Total cost $Z$ |
| Constraint | A limit that a decision must respect | Plant capacity 2,000 sofas |
| Parameter | A fixed input the model reads but never changes | Unit cost, capacity, demand |
| Feasible solution | A decision that satisfies every constraint | An order of 280 when the supplier limit is 300 |
| Feasible region | The set of all feasible decisions | $0 \le Q \le 300$ |
| Optimal solution | The feasible decision with the best objective value | $Q^*$ |
| Linear / nonlinear model | Objective and constraints are straight-line (linear) in the variables, or not | Cost = unit cost times quantity is linear |
| Binary variable | A variable that can only be 0 or 1 | Computerize payroll: 1 = yes, 0 = no |
| Expected cost | Cost averaged over uncertain outcomes, weighted by probability | Refinery cost over closure and demand scenarios |
| Sensitivity analysis | Re-solving after changing one input to see if the decision moves | Cost rises from \$0.50 to \$0.70 |

## Part 1: What optimization is, and where it is used

### The idea through one running case

A container ship carrying 10,000 tonnes from Mumbai to Rotterdam would normally go through the Strait of Hormuz, a narrow and busy sea passage. The strait is now closed. The company has three options, and the choice among them is an optimization problem. This case (the Hormuz case) is the thread of the note: we use it first for a tiny model, then for a bigger procurement model, and finally for interpretation.

Optimization is a systematic way of finding the best alternative. It has one measurable goal (maximize profit, minimize cost), some choices you control, and limits on those choices such as budgets, capacities, deadlines and regulations. A model is called linear when the objective and every constraint are linear in the variables, and nonlinear otherwise. Either way, the aim is the best feasible choice; that is why optimization sits underneath data science and machine learning.

Six steps take a business question to a decision: understand the environment, define the objective, identify the decision variables, write the relationships, add constraints and solve, and interpret the result.

### Step through the Hormuz routing case

| Route | Cost | Days | Verdict |
| --- | --- | --- | --- |
| 1. Through the strait | \$1.20 M | 18 | Eliminated: strait is closed |
| 2. Around the Cape of Good Hope | \$1.65 M | 29 | Infeasible: misses the 25-day deadline |
| 3. Multimodal via a regional port | \$1.45 M | 24 | Optimal: cheapest of the feasible routes |

Define $x_1, x_2, x_3$ as binary variables, where $x_i = 1$ means route $i$ is used and $x_i = 0$ means it is not. The cost of the plan is

$$Z = 1.2x_1 + 1.65x_2 + 1.45x_3 \quad (\text{in millions of dollars}),$$

where each coefficient is the cost of that route. The constraints are $x_1 + x_2 + x_3 = 1$ (exactly one route is chosen), $x_1 = 0$ (the strait is closed), delivery in at most 25 days, and $x_i \in \{0,1\}$.

Route 1 is the cheapest on paper, but it is not allowed. Route 2 is allowed by geography but misses the deadline. Only Route 3 satisfies everything, so $x_3 = 1$ and $Z = 1.45$. The lesson is that optimization does not find the cheapest imaginary plan; it finds the best plan that satisfies every constraint. A number only becomes a decision once someone interprets it.

### The same anatomy in many industries

The routing case is small, but the structure repeats everywhere. A problem is a candidate for optimization when it has many feasible alternatives, one measurable objective, and constraints that rule some alternatives out.

| Application | Decision variables | Objective | Typical constraints |
| --- | --- | --- | --- |
| Diet (feed mix) | Quantity of each grain | Minimize cost | Minimum protein, fibre, vitamins; stock |
| Blending (candy, medicine) | Ingredient proportions | Maximize profit or minimize cost | Quality bands, inventory, demand |
| Media mix | Spend per channel | Maximize advertising impact | Total budget; minimum reach to each segment |
| Plant space | Square metres per activity | Maximize plant profit | Floor area; minimum space per activity |
| IT computerization | 0/1 per function (payroll, inventory, ...) | Maximize turn-around time saved | Budget, computing capacity, training, timeline |
| Pharmaceutical mixing | Quantity of ingredients A, B, C | Maximize profit | C between 6% and 10%; B at least 10%; A under 65%; supply; 200,000-bottle demand cap |
| Utility wire purchase | Miles of copper and aluminium | Minimize cost | Transmission capacity, budget, man-hours, supplier minimums |
| Project selection | 0/1 per project | Maximize expected return | Capital; cap on high-risk and floor on low-risk projects |
| Textile cutting | Times each cutting pattern is used | Minimize trimming waste | Every order width met; limited master rolls |

Two kinds of variable appear in this table. Continuous variables can take any nonnegative amount (kilograms, rupees, miles); problems with only continuous variables and linear relations are linear programs. Binary variables are irrevocable yes/no choices (select a route, pick a project). You cannot computerize 40% of payroll, so those problems are called 0-1 integer programs. Knowing which kind you have decides which solution method applies later.

Optimization delivers three things to an organization: efficient use of scarce resources, a way to compare competing alternatives, and a best feasible answer reached systematically and numerically rather than by judgement alone.

The table lists many problems that look different. To work with them, we need to write each one down as mathematics. The next part does that with one concrete problem.

## Part 2: Building a model

### Variables and objective: the Softa Sofa company

Two plants supply three warehouses. Plant 1 can make 2,000 sofas at \$127 each; Plant 2 can make 2,500 at \$131. Warehouses A, B and C need 1,200, 1,600 and 1,000 sofas. Shipping cost per sofa is

| From \ To | A | B | C |
| --- | --- | --- | --- |
| Plant 1 | \$6 | \$12 | \$5 |
| Plant 2 | \$12 | \$4 | \$7 |

The choices are how many sofas go from each plant to each warehouse. Let $x_{ij}$ be the number of sofas shipped from plant $i$ to warehouse $j$. That gives six variables: $x_{1A}, x_{1B}, x_{1C}, x_{2A}, x_{2B}, x_{2C}$. Decision variables should represent decisions, not data: the six shipment counts are chosen by the model, while the costs are given.

The goal is minimum total production plus shipping cost. Let $c_{ij}$ be the cost of producing and shipping one sofa on lane $(i,j)$, that is, production cost at plant $i$ plus the shipping cost from plant $i$ to warehouse $j$. Then

$$\min Z = \sum_{i}\sum_{j} c_{ij}\,x_{ij},$$

where the double sum adds up cost times quantity over every lane. Here $c_{1A} = 127 + 6 = 133$, $c_{1B} = 139$, $c_{1C} = 132$, $c_{2A} = 143$, $c_{2B} = 135$, $c_{2C} = 138$.

The same two parts appear in the other problems. In the pharmaceutical mix, $x_i$ is the quantity of ingredient $i$ and profit is $Z = \sum (\text{selling price} - c_i)x_i$. In wire selection, $x_1, x_2$ are miles of copper and aluminium and cost is $Z = c_1x_1 + c_2x_2$. In project selection, $x_i = 1$ if project $i$ is chosen and $Z = \sum R_i x_i$ with $R_i$ the return of project $i$. In textile cutting, $x_i$ is how often pattern $i$ is used and $Z = \sum w_i x_i$ with $w_i$ the waste of pattern $i$.

Variables and objective alone would let the model ship nothing at zero cost. Constraints stop that.

### Constraints and parameters

Constraints turn real-world limits into mathematics. For Softa Sofa there are three groups:

| Group | Mathematics | Meaning |
| --- | --- | --- |
| Plant capacity | $x_{1A}+x_{1B}+x_{1C} \le 2000$, $x_{2A}+x_{2B}+x_{2C} \le 2500$ | A plant cannot make more than it can |
| Warehouse demand | $x_{1A}+x_{2A}=1200$, $x_{1B}+x_{2B}=1600$, $x_{1C}+x_{2C}=1000$ | Each warehouse receives exactly what it ordered |
| Non-negativity | $x_{ij} \ge 0$ | You cannot ship a negative number of sofas |

A capacity is an upper bound ($\le$), a demand is an equality ($=$), and non-negativity is a floor ($\ge 0$). Mixing these up changes what "optimal" means: writing demand as $\le$ would let the model ship nothing.

The fixed inputs (capacities 2,000 and 2,500, demands 1,200, 1,600, 1,000, and every unit cost) are parameters. The model reads them and never changes them. Only the $x_{ij}$ are chosen.

Other problems have the same groups. Wire selection has capacity $a_1x_1 + a_2x_2 \ge C$, budget $c_1x_1 + c_2x_2 \le B$, labour hours $l_1x_1+l_2x_2 \le L$, and supplier minimums $x_1 \ge M_1$, $x_2 \ge M_2$. Project selection has $\sum c_ix_i \le B$, high-risk spending at most $H_{\max}$, low-risk spending at least $L_{\min}$, and $x_i \in \{0,1\}$. Textile cutting has $\sum_j a_{ij}x_j \ge d_i$ for every order $i$, $x_j \ge 0$, and total rolls at most $R$.

### Feasible versus optimal on Softa Sofa

A plan is feasible if it meets every constraint at once. One feasible plan: $x_{1A}=1200$, $x_{1C}=800$, $x_{2C}=200$, $x_{2B}=1600$, others zero.

1. Plant 1 makes $1200 + 800 = 2000 \le 2000$. Plant 2 makes $200 + 1600 = 1800 \le 2500$.
2. Warehouse A gets 1,200, B gets 1,600, C gets $800 + 200 = 1000$.
3. Cost: $1200(133) + 800(132) + 200(138) + 1600(135) = 159{,}600 + 105{,}600 + 27{,}600 + 216{,}000 = \$508{,}800$.

This plan is feasible, and it is also the cheapest: Plant 1's limited capacity should go where it saves most over Plant 2 per sofa (\$10 on A, \$6 on C, \$4 on B), which is exactly what the plan does. A different feasible plan, for instance sending B's sofas from Plant 1 first, would also satisfy every constraint but cost more. That difference is the whole content of the next idea.

## Part 3: Feasibility, optimality and decisions under uncertainty

### Feasible first, then optimal

Feasibility asks "can this be done?" Optimality asks "is this the best that can be done?" The process has two steps: eliminate every decision that breaks a constraint, then pick the survivor with the best objective value. Every optimal solution is feasible; not every feasible solution is optimal.

```mermaid
flowchart LR
  A["All possible decisions"] --> B["Eliminate: break a constraint"]
  B --> C["Feasible region"]
  C --> D["Evaluate objective"]
  D --> E["Optimal solution"]
```

A one-variable example: a refinery orders $Q$ thousand barrels from a supplier whose maximum is 300, and demand is 250. A negative order is meaningless and the supplier cannot exceed 300, so the feasible region is $0 \le Q \le 300$. An order of 350 is infeasible however cheap it looks. An order of 280 is feasible, but the lowest expected cost occurs at $Q^* = 250$, written $Q^* = \arg\min_Q \mathrm{TC}(Q)$, the value of $Q$ that gives the smallest total cost $\mathrm{TC}$. So 280 is feasible and not optimal.

### The refinery problem: costs that depend on events not yet known

The refinery buys crude oil mainly from the Gulf, through the strait. If the strait closes, nothing arrives and production stops, which costs far more than whatever was saved by buying from the cheapest source. A backup supplier outside the disruption zone helps, but the refinery pays a reservation fee even in years it never uses the backup. The decisions must be made before the refinery knows whether a closure will occur or what demand will be. The refinery therefore cannot minimize the actual cost; it minimizes the expected cost, the average over the possibilities weighted by their probabilities.

Parameters (not chosen by the refinery): $m$, the probability of disruption; $D$, the uncertain demand; $p$, the shortage cost per unit; $s$, the holding cost per unit of excess stock; $r$, the backup reservation cost; $e$, the backup execution cost per unit drawn.

**Scenario 1: one supplier.** The one decision is $Q$, the quantity ordered from the primary supplier.

$$\mathrm{TC}(Q) = m\,p\,\mathbb{E}[D] + (1-m)\,\mathbb{E}\big[s(Q-D)^+ + p(D-Q)^+\big]$$

where $\mathbb{E}[\cdot]$ means the average over possible values, and $(x)^+ = \max(x, 0)$ keeps only the positive part. The first term is the disruption case, which happens with probability $m$: nothing arrives, so the whole expected demand $\mathbb{E}[D]$ is short and is charged at $p$ per unit. The second term is the normal year, probability $1-m$: if $Q$ exceeds demand, the excess $(Q-D)^+$ costs $s$ each; if demand exceeds $Q$, the shortfall $(D-Q)^+$ costs $p$ each. Only one of the two brackets is positive at a time, which is why $(x)^+$ is used.

A small illustration (not from the course data): suppose no disruption, demand is 200 or 300 with equal probability, $s = 1$ and $p = 4$ per unit. For $Q=200$: cost is 0 if $D=200$ and $100 \times 4 = 400$ if $D=300$, average 200. For $Q=300$: cost is $100 \times 1 = 100$ if $D=200$ and 0 if $D=300$, average 50. For $Q=250$: 50 and $50\times4=200$, average 125. Over-ordering is cheaper than under-ordering here because $p > s$, so the model prefers the larger order, up to the supplier limit.

**Scenario 2: a backup supplier.** There are now two decisions: $Q$ from the primary and $I$, the capacity reserved with the backup. If the primary fails, the refinery can receive only what it reserved, $\min(I, D)$, and any remaining shortfall costs $p$; if it delivers, shortfalls are first covered from the backup at $e$, and only demand beyond both suppliers costs $p$. The reservation cost $r$ is paid whether or not the backup is used.

A case study of crude-oil procurement through the Strait of Hormuz (Luo, Zhang and Yang, 2026, *Frontiers in Marine Science*) found that adding the backup cut expected procurement cost by about 34% compared with relying on a single source. The modelling lesson is that a richer decision made the model bigger, not different: the objective is still minimum expected cost, with one more variable and extra cost terms.

The refinery model is written. How do we actually find the best decision? For small problems, calculus does it.

## Part 4: Solving and interpreting with calculus

When there is one variable and no hard constraint other than staying in its sensible range, the derivative says where the objective stops rising or falling. Solve $f'(x) = 0$ to find candidate points (critical points), then confirm which are maxima or minima: a positive second derivative $f''(x) > 0$ at the point means a minimum, a negative one a maximum, or check that $f'$ changes sign. Four problems follow the same routine: define the variable, write the objective, differentiate, check, and read the answer back into the business.

**Problem 1: pricing.** At \$1.50 you sell 5,000 items, and each 10-cent cut sells 1,000 more. Fixed cost is \$2,000 and each item costs \$0.50 to make. Let $x$ be the number of 10-cent cuts. Price is $1.50 - 0.10x$, quantity is $5000 + 1000x$, and profit is

$$P(x) = (1.50 - 0.10x)(5000 + 1000x) - 2000 - 0.50(5000 + 1000x).$$

Set $dP/dx = 0$ and solve for $x$. The course reports $x = 4$, which means a price of $1.50 - 0.40 = \$1.10$ and $5000 + 4000 = 9000$ units sold. A check on the figures as printed here: expanding gives $P(x) = 3000 + 500x - 100x^2$ and $P'(x) = 500 - 200x$, which is zero at $x = 2.5$ (price \$1.25, 7,500 units). The two do not agree, so the inputs on the slide may differ slightly from those quoted (for example a lower unit cost). Use the method, not the digits: differentiate, set to zero, read back price and units. The qualitative point stands: the best price is neither the highest margin nor the highest volume, but the one that maximizes total profit.

**Problem 2: average cost.** Daily average cost is $\bar C(q) = 0.0001q^2 - 0.08q + 65 + 5000/q$ for $q > 0$, where $q$ is units produced per day. Then

$$\frac{d\bar C}{dq} = 0.0002q - 0.08 - \frac{5000}{q^2} = 0 \;\Rightarrow\; q = 500.$$

Check at $q = 500$: $0.1 - 0.08 - 0.02 = 0$. The second derivative $0.0002 + 10000/q^3$ is positive for all $q>0$, so it is a minimum. Then $\bar C(500) = 25 - 40 + 65 + 10 = \$60$ per unit. Too few units spread the fixed cost thinly; too many cause inefficiency.

**Problem 3: factory utilization.** The operating rate over $t = 0,\dots,365$ days is $f(t) = 100 + \dfrac{800t}{t^2 + 90000}$ per cent. Then $f'(t) = \dfrac{800(90000 - t^2)}{(t^2+90000)^2}$, which is zero when $t^2 = 90000$, so $t = 300$. The derivative is positive before 300 and negative after, so this is a maximum: $f(300) = 100 + 240000/180000 = 101.33\%$. Read as a calendar, Day 300 is when to have raw materials and labour ready and to avoid scheduling maintenance.

**Problem 4: route selection.** You are at D, a distance $a$ along a road from point C, and want to reach a point A across sand at distance $b$ from C. You move at speed $v$ on the road and a slower $w$ on sand. Leave the road at B, a distance $x$ from C. Total time is

$$T(x) = \frac{a - x}{v} + \frac{\sqrt{x^2 + b^2}}{w}.$$

Setting $T'(x) = -\dfrac1v + \dfrac{x}{w\sqrt{x^2+b^2}} = 0$ gives $\dfrac{x^*}{\sqrt{x^{*2}+b^2}} = \dfrac{w}{v}$. The turning point depends only on the ratio of the speeds, and since $w < v$ we get $0 < x^* < a$: stay on the road for a while, then cut across. The shortest route is not the fastest; optimization minimizes time, not distance.

The derivative is the rate at which the objective changes. Where it is positive the objective is still rising, where negative it is falling, and where zero it has momentarily stopped, which is where a maximum or minimum sits. A zero derivative only marks a candidate until a second-order check (or boundary check) confirms it.

These answers hold only for the numbers used. The last part asks how long they stay true.

## Part 5: Sensitivity and managerial insight

Every model rests on estimated parameters, and costs, demand and speeds change. Sensitivity analysis changes one parameter at a time and asks whether the optimal decision moves. Optimization, sensitivity and interpretation form a loop, not a one-time calculation.

| Problem | Change | Effect | Verdict |
| --- | --- | --- | --- |
| Pricing | Variable cost \$0.50 to \$0.70 | Profit curve shifts down; fewer price cuts, higher price, lower volume ($x^*_{\text{new}} < x^*_{\text{old}}$) | Decision changes |
| Average cost | Quadratic coefficient 0.0001 to 0.00008 (automation) | New condition $0.00016q - 0.08 - 5000/q^2 = 0$; at $q=500$ it is negative, so $q^*$ moves above 500 (about 590) | Decision changes |
| Factory | Numerator 800 to 1,000 | $t^*$ still 300; peak rises from 101.33% to $100 + 300000/180000 = 101.67\%$ | Robust |
| Route | Sand speed $w$ from 4 to 6 km/h | Crossing sand is cheaper, so leave the road earlier | Decision changes |

On the route problem, the course states $x^*_{\text{new}} < x^*_{\text{old}}$. Since $x$ is measured from C, the formula $x^*/\sqrt{x^{*2}+b^2} = w/v$ makes $x^*$ larger when $w$ rises, which is consistent with "leave the road earlier" (a larger $x$ means less road driven). The direction of the advice is the same either way.

A robust decision is one where the objective improves but the action stays the same, like the factory peak. A non-robust one should be revised, like the price after a cost increase. Sensitivity analysis is formalized for linear programs in Week 3.

## How the pieces connect

```mermaid
flowchart TD
  A["Business question"] --> B["Variables, objective, constraints, parameters"]
  B --> C["Feasible region"]
  C --> D["Optimal solution"]
  D --> E["Sensitivity analysis"]
  E --> F["Managerial decision"]
  F -->|"inputs change"| B
```

Part 1 showed that many problems share one anatomy. Part 2 wrote that anatomy as mathematics. Part 3 defined which decisions are allowed and which is best, and showed why uncertainty turns costs into expected costs. Part 4 found optima by calculus, and Part 5 tested them. Week 2 keeps the same anatomy but demands that everything be linear, which unlocks a complete solution method.

## Common mistakes

- Treating the cheapest option on paper as the answer: Route 1 was cheapest but infeasible.
- Treating data as decisions: capacities, demands and costs are parameters.
- Writing demand as $\le$ or capacity as $=$.
- Stopping at $f'(x) = 0$ without a second-order or sign check.
- Calling a feasible plan optimal. Feasible only means allowed.
- Using a fractional variable for a yes/no choice.
- Optimizing the margin or the volume when the objective is total profit.
- Treating the answer as permanent after parameters have changed.

## Quick recall

**Q:** Three parts every optimization model shares? **A:** Decision variables, a single objective, constraints.
**Q:** Why was Route 1 not chosen in Hormuz routing? **A:** Infeasible (strait closed); Route 2 missed the deadline; Route 3 was the best feasible.
**Q:** What is $x_{ij}$ in Softa Sofa? **A:** Sofas shipped from plant $i$ to warehouse $j$; the objective minimizes $\sum c_{ij}x_{ij}$.
**Q:** Which are decisions and which parameters in the refinery model ($m, p, Q, I$)? **A:** $Q, I$ are decisions; $m, p$ are parameters.
**Q:** Feasible versus optimal? **A:** Feasible satisfies all constraints; optimal is the best objective value among the feasible.
**Q:** What does $(x)^+$ mean? **A:** $\max(x, 0)$; a cost applies only when there is an excess or a shortfall.
**Q:** Why 0-1 variables for IT computerization? **A:** A function cannot be partly computerized; it is yes or no.
**Q:** After $d\bar C/dq = 0$ at $q = 500$, what else? **A:** Check that the second derivative is positive to confirm a minimum.

## One-line summary

Optimization picks the best feasible decision by separating what you control from fixed parameters, honoring constraints first, then comparing objectives, and a numeric solution only becomes policy when it is interpreted and stress-tested.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **F.O.C.U.S.** (Core Optimization Pipeline)
- **F**easibility first: throw out impossible plans before comparing costs
- **O**bjective: one measurable goal ($\max$ profit or $\min$ cost)
- **C**hoice variables: quantities you control ($x_{ij}$, $Q$, $0/1$ binary)
- **U**nchanging parameters: fixed inputs ($c_{ij}$, capacities, $m$, $p$)
- **S**ensitivity: stress-test the optimum by nudging one parameter at a time

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **D-E-C** | **D**emand ($=$), **E**xcess/Capacity ($\le$), **C**utoff ($x \ge 0$) | Demand is exact ($=$); capacity is a ceiling ($\le$) |
| **$(x)^+$** | Positive part: $\max(x, 0)$ | "Only pay when it's **positive**" (overage or shortage) |
| **0/1 Binary** | Irrevocable Yes/No | Can't build half a route or computerize 30% of payroll |
| **F $\supset$ O** | **F**easible $\supset$ **O**ptimal | Every optimal plan is feasible; most feasible plans are not optimal |
