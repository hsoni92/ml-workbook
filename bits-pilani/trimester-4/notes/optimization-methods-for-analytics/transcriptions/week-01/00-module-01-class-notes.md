# Module 1: Data Analysis and Optimization

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Eight topics in three parts, following the four lessons of the module. Each part assumes the one before it.
- **Part A.** What optimisation is — Lesson 1
  - **1.** Introduction to optimisation and decision making
  - **2.** Applications of optimisation in business and industry
- **Part B.** Building the model — Lessons 2 and 3
  - **3.** Decision variables and objective functions
  - **4.** Constraints and modelling assumptions
  - **5.** Translating real-world problems into mathematical models
  - **6.** Feasibility and optimality in optimisation problems
- **Part C.** Solving and interpreting the model — Lesson 4
  - **7.** Solution analysis and interpretation
  - **8.** Sensitivity analysis and managerial insights

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
This module introduces the foundations of optimisation and its role in data-driven decision-making across
business and operational contexts: how real-world problems are translated into models using objective
functions, decision variables and constraints, and how feasibility, optimality and trade-offs decide what
those models can recommend.
The module applies these ideas to a contemporary logistics and supply chain challenge — the Hormuz Strait
Crisis case study — and closes with the calculus of solving and interpreting a model. One thread runs through all
eight topics: optimisation does not find the cheapest answer, it finds the best feasible one, and a number
becomes a decision only once it is interpreted.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the fundamental concepts and theories of optimisation and their applications in diverse business and operational settings.
2. Identify and interpret the key elements of optimisation models, including decision variables, objective functions, and constraints.
3. Formulate real-world decision problems as algebraic optimisation models.
4. Analyse optimisation solutions in terms of feasibility, optimality, and sensitivity to changing conditions.
5. Apply optimisation tools to evaluate alternative decisions and support evidence-based problem solving.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Introduction to optimisation and decision making | 1 · Introduction | LO 1 |
| 2 | Applications in business and industry | 1 · Introduction | LO 2, 3 |
| 3 | Decision variables and objective functions | 2 · Components | LO 2, 3 |
| 4 | Constraints and modelling assumptions | 2 · Components | LO 2, 3 |
| 5 | Translating real-world problems into models | 3 · Formulation | LO 2, 3, 5 |
| 6 | Feasibility and optimality | 3 · Formulation | LO 3, 4, 5 |
| 7 | Solution analysis and interpretation | 4 · Solving | LO 2, 4, 5 |
| 8 | Sensitivity analysis and managerial insights Optimization Methods for Analytics \| Class Notes                                                                        03 | 4 · Solving | LO 1, 4, 5 |

## Introduction to Optimisation and Decision Making

### Part A: What Optimisation Is — Lesson 1
*Topic 1 of 8 · Serves learning objective 1*

### A navigation problem that is really an optimisation problem
A container ship carrying billions of dollars of goods from Asia to Europe would normally pass through the Strait
of Hormuz, one of the world's busiest maritime chokepoints. Geopolitical tension suddenly makes the strait
unsafe. Wait, reroute around the Cape of Good Hope, or accept higher insurance and operating costs? Choosing
among those alternatives is optimisation.

### What optimisation is
Optimisation is a systematic framework for identifying the best possible solution among multiple alternatives.
Every problem is guided by a single objective — maximise profit, minimise cost, improve efficiency — while
determining the optimal values of the decision variables, subject to constraints such as budgets, capacities, time,
regulations and resource availability.

### Linear or nonlinear, and why it matters for analytics
A model is linear or nonlinear depending on the mathematical relationships between the objective, the variables
and the constraints. Either way the outcome is an optimal, evidence-based choice, which is why optimisation is a
foundational tool in data science, analytics and machine learning.
> *SIX STEPS FROM A BUSINESS QUESTION TO A DECISION — THE HORMUZ ROUTING CASE*
> *1 UNDERSTAND 2 DEFINE 3 IDENTIFY 4 DEVELOP 5 CONSTRAIN 6 INTERPRET*
the environment                  the objective                decision variables               the relationships                and solve                         the result
routes differ in cost,              minimise total                which route:                   Z = 1.2x₁ + 1.65x₂              one route · Hormuz                a solution becomes
time, fuel, risk                 transport cost              x₁, x₂, x₃ ∈ {0,1}                   + 1.45x₃                    closed · ≤ 25 days                    a decision
> *THE THREE CANDIDATE ROUTES, MUMBAI TO ROTTERDAM · 10,000 TONNES*
ROUTE 1 · Strait of Hormuz                                      ROUTE 2 · Cape of Good Hope                                      ROUTE 3 · multimodal via regional port
$1.20 M                       18 days                           $1.65 M                    29 days                               $1.45 M                   24 days
ELIMINATED             strait closed                          INFEASIBLE            misses 25-day deadline                       OPTIMAL              lowest feasible cost
Min Z = 1.2x₁ + 1.65x₂ + 1.45x₃                                            subject to x₁ + x₂ + x₃ = 1 · x₁ = 0 (closed) · delivery ≤ 25 days · xᵢ ∈ {0, 1}
Each coefficient is the transport cost of that route; the binary variables force exactly one route to be chosen.
*Figure 1.1 The six-step workflow, worked through the Hormuz routing case from problem environment to managerial decision.*

### The case, step by step
A shipping company must move 10,000 tonnes from Mumbai to Rotterdam with the strait closed. The objective is
minimum transport cost; the decision is which of three routes to take, expressed as binary variables so that
exactly one is chosen. Route 1 costs $1.20 million over 18 days, Route 2 $1.65 million over 29 days, Route 3 $1.45
million over 24 days, giving Z = 1.2x₁ + 1.65x₂ + 1.45x₃.

### Why the cheapest route is not the answer
Route 1 is eliminated because the strait is closed. Route 2 misses the 25-day delivery deadline. Route 3 is the
lowest feasible cost at $1.45 million and arrives in 24 days, so it is optimal. Interpretation closes the loop: a
mathematical solution becomes a managerial decision only when its practical implications are understood.
Optimization Methods for Analytics | Class Notes                                                                                                                                                      04

## Applications of Optimisation in Business and Industry
*Topic 2 of 8 · Serves Learning Objectives 2 and 3*
How do you know a problem is an optimisation problem?
Optimisation has been applied to product mix, media selection, retail space, petroleum blending, portfolio
selection and far more. The test is always the same: the problem must offer many feasible alternatives, a single
measurable objective, and constraints that rule some alternatives out. Where those three are present, the method
applies.

### The Diet Problem: a cost-minimisation model
A feed mill mixes two grains, each supplying different nutrients at a different cost. The decision variables are the
quantities of each grain; the objective is to minimise total cost, summing quantity times unit cost across grains.
The cheapest grain alone will not do — the feed must meet minimum protein, fibre, vitamin and mineral levels
within available stock.

### The Blending Problem: profit under quality limits
A confectioner produces two candy mixes from raisins, peanuts, almonds and chocolate-coated sweets. The
variables are ingredient proportions per mix; the objective is maximum gross profit (or, with fixed price and
volume, minimum ingredient cost). Constraints hold proportions within advertised quality limits, quantities within
inventory, and output at customer demand.
> *ONESTRUCTUREUNDERNE AT HEVERYAPPLIC AT ION*
> *DECISION VARIABLES                                          OBJECTIVE FUNCTION                                                CONSTRAINTS*
What you control                                    What you want, as one measure                                        What limits you
- quantities of each grain                                    • minimise feed cost                                        • nutrient minimums
- proportions in a blend                                      • maximise blend profit                                     • quality limits, inventory, demand
- money per media channel                                     • maximise advertising impact                               • total budget, segment reach
- square metres per activity                                  • maximise plant profit                                     • floor area, minimum spaces
- 0 / 1: computerise or not                                   • maximise turn-around saved                                • budget, time, computing
Diet · Blending · Media mix · Space · Accounting                     always maximise or minimise                                plus non-negativity, almost always
> *CONTINUOUS VARIABLES                                                                       BINARY 0–1 VARIABLES*
Any quantity or proportion: grain, ingredients, rupees,                                    A yes-or-no choice: computerise payroll, select a project,
square metres, miles of wire, fabric patterns.                                             pick a route. You cannot computerise 40% of payroll.
Linear programming                                                                         0–1 integer programming
*Figure 2.1 Five classic applications share one anatomy — and divide into continuous and binary decisions.*

### Media mix and plant space: allocating a fixed resource
With a fixed advertising budget across television, radio, newspapers and digital, the variables are the amount
spent per channel, the objective is maximum impact — reach, impressions, expected sales — and constraints cap
total spend and require minimum exposure to segments such as young adults or graduates. Plant space
allocation follows the same shape, with square metres in place of money.
Optimization Methods for Analytics | Class Notes                                                                                                                                   05

## Applications of Optimisation in Business and Industry

### Accounting computerisation: when decisions are yes or no
An organisation cannot afford to computerise payroll, inventory, receivables, payables and reporting all at once.
Each function is either computerised (1) or stays manual (0) — you cannot computerise 40% of a payroll system —
so the variables are binary. The objective is maximum turn-around time saved, within budget, computing capacity,
training and timeline limits. Because the variables take only the values 0 or 1, this is a 0–1 integer programming
model.
Four more scenarios, one structure
Scenario                    Decision variables               Objective               Constraints
Pharmaceutical             Quantity of ingredients A, B, C   Maximise profit or      C between 6% and 10%; B at least
mixing                     in the medicine                   minimise cost           10%; A under 65%; limited supply;
demand capped at 200,000 bottles at
$1.29
Electric utility wire      Miles of copper and of            Minimise material and   Required transmission capacity;
aluminium                         installation cost       budget; rigging man-hours; minimum
purchases under supplier contracts
Project selection          Select each project, 0 or 1       Maximise expected       Available capital; maximum on high-
return                  risk projects; minimum on low-risk
projects
Textile cutting            Times each cutting pattern is     Minimise trimming       Every order width satisfied; available
used                              waste                   master rolls

### Why each of them qualifies
The pharmaceutical firm has many formulations that make the same medicine but only one that is most profitable
within regulation. The utility trades copper's higher price against aluminium's heavier gauge and extra poles.
Management has more candidate projects than capital, each with a different return and risk. The textile plant has
many cutting patterns that fill the orders, each wasting a different amount.

### What all nine examples have in common
Despite the different industries, every problem has decision variables that can be controlled, an objective to
maximise or minimise — profit, cost, time or waste — and constraints that represent limited resources or
operating requirements. The model then searches among all feasible solutions for the one that best achieves the
objective.

### What optimisation delivers to an organisation
It allocates scarce resources efficiently, evaluates trade-offs among competing alternatives, and identifies the
best feasible solution systematically and quantitatively. That is what makes it evidence-based decision making
rather than judgement dressed up in numbers.
Optimization Methods for Analytics | Class Notes                                                                                06

## Decision Variables and Objective Functions

### Part B: Building the Model — Lessons 2 and 3
*Topic 3 of 8 · Serves learning objectives 2 and 3*

### The Softa Sofa Company
Two plants supply three warehouses. Plant 1 can make 2,000 sofas at $127 each; Plant 2 can make 2,500 at
$131. Warehouses A, B and C need 1,200, 1,600 and 1,000 sofas respectively. Distribution cost per sofa differs by
route: from Plant 1, $6 to A, $12 to B and $5 to C; from Plant 2, $12 to A, $4 to B and $7 to C.

### Two components emerge from the question
The decision variable is the number of sofas shipped from each plant to each warehouse — the controllable
choices that represent decisions. The objective is to minimise total production and transportation cost, written as
an objective function: a mathematical expression that defines the goal of the problem.
> *THESOF TA SO FA COM PA NY — TWOPLANTS , THREEWAREHOUSES , SIXDECISIONS*
DECISION VARIABLES: xᵢⱼ = sofas shipped from plant i to warehouse j
x₁A x₁B x₁C x₂A x₂B x₂C
WAREHOUSE A
demand 1,200
> *PLANT 1                                   $6*
capacity 2,000
cost $127 / sofa                             $12                           $12
$5
WAREHOUSE B
demand 1,600
$4
PLANT 2
capacity 2,500
cost $131 / sofa
> *$7                                   WAREHOUSE C*
demand 1,000
OBJECTIVE · minimise Z = Σᵢ Σⱼ cᵢⱼ xᵢⱼ                                  production plus distribution cost over all six routes · arc labels are distribution cost per sofa
*Figure 3.1 Six decision variables, one objective: the Softa Sofa network with capacities, demands and distribution costs.*

### Writing them mathematically
Let xᵢⱼ be the number of sofas shipped from Plant i to Warehouse j, giving six variables: x₁A, x₁B, x₁C, x₂A, x₂B, x₂C.
The objective function is minimise Z = Σᵢ Σⱼ cᵢⱼ xᵢⱼ — it computes the cost of every possible route and adds them
together.

### The same two components in the four classic problems
Pharmaceutical mixing: xᵢ is the quantity of ingredient i, and profit is maximised as Z = Σ(selling price − cᵢ)xᵢ. Wire
selection: x₁ and x₂ are miles of copper and aluminium, with cost minimised as Z = c₁x₁ + c₂x₂. Project selection: xᵢ
= 1 if project i is chosen, maximising Z = Σ Rᵢxᵢ. Textile cutting: xᵢ is the times pattern i is used, minimising waste Z
= Σ wᵢxᵢ.

### Decisions, not data
Decision variables should represent decisions, not data. The objective function expresses mathematically what
the organisation wants to achieve, and it may minimise or maximise. Once these two are correctly defined, what
remains is to add the real-world limitations as constraints — the subject of the next topic.
Optimization Methods for Analytics | Class Notes                                                                                                                                        07

## Constraints and Modelling Assumptions
*Topic 4 of 8 · Serves Learning Objectives 2 and 3*

### Limits the objective has to live with
Softa Sofa now has its variables and its objective, but production and distribution are not free to take any value.
Plant 1 cannot produce more than 2,000 sofas and Plant 2 more than 2,500; Warehouses A, B and C must receive
exactly 1,200, 1,600 and 1,000; and shipments cannot be negative. These limitations are constraints.

### Three groups, three kinds of inequality
Plant capacity constraints say x₁A + x₁B + x₁C ≤ 2,000 and x₂A + x₂B + x₂C ≤ 2,500. Warehouse demand
constraints say x₁A + x₂A = 1,200, x₁B + x₂B = 1,600 and x₁C + x₂C = 1,000. Non-negativity requires every xᵢⱼ ≥ 0. A
capacity is an upper bound, a demand is an equality, and non-negativity is a floor.
> *CONSTRAINTSTURNAWISHINTOAMODEL — THETHREEGROUPSFORSOF TA SO FA*
> *PLANT CAPACITY                                          WAREHOUSE DEMAND                                                   NON-NEGATIVITY*
≤ cannot make more than                                      = must receive exactly                                     ≥ cannot ship less than nothing
x₁A + x₁B + x₁C ≤ 2,000                                        x₁A + x₂A = 1,200                                              xᵢⱼ ≥ 0 for every i, j
x₂A + x₂B + x₂C ≤ 2,500                                        x₁B + x₂B = 1,600
x₁C + x₂C = 1,000
FEASIBLE           satisfies every constraint at once — violate one and the solution is out
OPTIMAL            the best feasible solution — lowest cost among those that are possible
DECISION VARIABLES — chosen by the model                                                      PARAMETERS — fixed inputs the model never changes
the six shipment quantities xᵢⱼ. They represent decisions,                                    capacities 2,000 and 2,500 · demands 1,200, 1,600, 1,000 ·
not data.                                                                                     every unit cost. They describe the environment.
*Figure 4.1 The three constraint groups for Softa Sofa, and the line between what the model chooses and what it is given.*

### Constraints in the four classic problems
Pharmaceutical mixing: ingredient C between 6% and 10% of the mix, A at least 10% and at most 65%, B at least
10%; each xᵢ capped by availability Aᵢ; total production at most 200,000 units. Wire selection: a₁x₁ + a₂x₂ ≥ C for
capacity, c₁x₁ + c₂x₂ ≤ B for budget, l₁x₁ + l₂x₂ ≤ L for labour hours, and x₁ ≥ M₁, x₂ ≥ M₂ under supplier contracts.

### And the two discrete ones
Project selection: Σ cᵢxᵢ ≤ B for the budget, high-risk investment at most Hmax, low-risk investment at least Lmin,
and each xᵢ ∈ {0, 1}. Textile cutting: Σ aᵢⱼxⱼ ≥ dᵢ so every order i is met, xⱼ ≥ 0, and total rolls used at most R where
roll supply is limited.

### What the vocabulary now means
Constraints capture real-world limitations. Parameters are fixed inputs. An optimisation model evaluates many
feasible alternatives at once; a solution is feasible only if it satisfies all constraints, and the optimal solution is the
best feasible one.
Optimization Methods for Analytics | Class Notes                                                                                                                                 08

## Translating Real-World Problems Into Mathematical Models
*Topic 5 of 8 · Serves Learning Objectives 2, 3 and 5*

### The Hormuz case again, from the buyer's side
Picture the procurement manager of a European refinery that sources nearly all its crude from the Persian Gulf,
every shipment passing through the Strait of Hormuz. If the strait closes, no crude arrives and production stops.
Idle facilities, contractual penalties and unmet demand quickly outweigh whatever was saved by buying from the
cheapest supplier.

### Cheap in normal times, dangerous in a disruption
A refinery with a backup supplier outside the disruption zone pays a reservation fee even when it never draws on
the contract. But if the primary supplier fails, the backup delivers at once and production continues. The challenge
is how much to order from the primary and how much backup capacity to reserve — balancing cost against
resilience.

### Decisions made before the facts are known
The objective is a procurement strategy that minimises expected total cost while ensuring business continuity.
Decisions must be made before knowing whether a disruption will occur or what demand will be. Too little
inventory risks costly shortages; too much raises storage and excess-inventory costs; the backup adds
reservation and execution costs of its own.

### Parameters: what the refinery cannot control
Parameters are the known inputs of the model — not chosen by the decision maker but describing the
environment in which decisions are made. The refinery cannot set the purchase price of crude, the probability of a
closure, the holding cost of excess stock, the shortage cost or the demand distribution. They are known or
estimated before solving, and the algorithm never changes them.
> *CRUDE OIL THROUGH THE STRAIT OF HORMUZ — THE MODEL WITH AND WITHOUT A BACKUP SUPPLIER*
> *SCENARIO 1 · SINGLE SUPPLIER                                                                           SCENARIO 2 · WITH BACKUP SUPPLIER*
One decision: Q, barrels ordered from the primary supplier                                             Two decisions: Q from the primary, I reserved with the backup
TC(Q) = m·p·E(D)                                                                        TC(Q, I) = m[ e·E(min(I, D)) + p·E(D − I)⁺ ]
+ (1 − m)·E[ s(Q − D)⁺ + p(D − Q)⁺ ]                                                            + (1 − m)·E[ holding + backup draw + shortage ]
Three costs balanced at once:                                                                          What the backup adds:
≈34%
- shortage when the strait closes (probability m)                                        lower         • reservation cost r, paid whether or not it is used
- holding cost s when Q exceeds demand                                                                 • execution cost e when barrels are actually drawn
- shortage cost p when demand exceeds Q                                                                • supply is capped at what was reserved: min(I, D)
(x)⁺ = max(x, 0): only the positive part counts                                                        Resilience costs something even in a normal year
PARAMETERS — known inputs the refinery cannot control
m     probability of disruption                  D   uncertain market demand                      w   primary purchase cost                      r   backup reservation cost
e    backup execution cost                      s   inventory holding cost                       p   shortage cost per unit
Luo, Zhang and Yang (2026), Frontiers in Marine Science — the case study behind Lesson 3
*Figure 5.1 The single-supplier and backup-supplier models side by side, with the parameter vocabulary they share.*
Optimization Methods for Analytics | Class Notes                                                                                                                                          09

## Translating Real-World Problems Into Mathematical Models

### Scenario 1: one supplier, one decision
With a single decision variable Q, the objective function is TC(Q) = m·p·E(D) + (1 − m)·E[s(Q − D)⁺ + p(D − Q)⁺]. The
first term is the expected cost when a disruption occurs: m is the disruption probability, p the shortage cost per
unit and E(D) expected demand. The second term is the expected cost when there is no disruption.

### Reading the second term
Demand is uncertain, so two things can happen in a normal year. Order more than actual demand and excess
inventory carries a holding cost s; order less and the shortfall carries a penalty p. The notation (x)⁺ = max(x, 0)
keeps only the positive part, so each cost applies only when its situation arises. The model balances all three
costs at once rather than minimising purchase price alone.

### Scenario 2: a backup supplier adds a second decision
Now the refinery holds a contract with a backup supplier who can deliver whenever the primary is disrupted. There
are two decision variables: Q, the quantity ordered from the primary, and I, the capacity reserved with the backup.
Reserving more gives more protection against disruption but raises reservation cost.

### The richer cost structure
The parameters now include r, the reservation cost paid whether or not the backup is used, and e, the execution
cost when crude is actually bought from it. When the primary fails, the refinery can receive only what it reserved —
the actual supply is min(I, D) — and any remaining shortfall is charged at p. When the primary delivers, excess
stock is held at s, a shortfall is first covered from the reserved backup at e, and only demand beyond both
suppliers is charged at p.

### What the case study showed
The model determines the best balance between ordering from the primary and reserving with the backup,
minimising expected total cost under uncertain demand and possible disruption. Introducing a backup supplier
reduced expected procurement cost by approximately 34% — the value of proactive risk management, and of
optimisation as a way of trading efficiency against resilience on evidence rather than instinct.

### Why the objective is an expected cost
Neither model can minimise the actual cost, because the actual cost depends on whether the strait closes and on
what demand turns out to be — neither of which is known when the order is placed. What can be minimised is the
cost averaged over those possibilities, weighted by their probabilities. That is what the E[·] notation and the m and
(1 − m) weights do.

### What the two scenarios teach about modelling
Adding a backup supplier did not change the objective — it is still minimum expected cost — but it added a
decision variable and three cost terms. That is the general pattern: a richer decision is a bigger model, not a
different kind of model. The framework of variables, parameters, objective and constraints absorbed the change
without being rewritten.

### Where this case comes from
Luo, Zhang and Yang (2026), Backup supply strategies under supply disruptions and stochastic demand: a case
study of crude oil procurement via the Strait of Hormuz, Frontiers in Marine Science — the reference behind both
Lesson 3 videos.
Optimization Methods for Analytics | Class Notes                                                                   10

## Feasibility and Optimality in Optimisation Problems
*Topic 6 of 8 · Serves Learning Objectives 3, 4 and 5*
Is every procurement decision acceptable?
Return to the single-supplier scenario. Ordering too much raises inventory cost; ordering too little risks shutting
the refinery down. Clearly not every ordering decision is equally good, and some are impossible or unacceptable
outright. That observation introduces two fundamental ideas: feasibility and optimality.

### Feasible: satisfies every constraint
A feasible solution satisfies every single constraint of the problem; violate one and it is infeasible. Suppose
demand is 250,000 barrels and the primary supplier's maximum capacity is 300,000. Any order above 300,000
barrels is physically impossible to fulfil, so every such order is infeasible whatever it would cost.

### The feasible region, written down
With Q the quantity ordered, a negative order is meaningless and the supplier cannot exceed 300, so the
constraint is 0 ≤ Q ≤ 300. That interval is the feasible region; any Q inside it is a mathematically feasible solution,
and the model considers nothing outside it.
> *FEASIBLE : " CANTHISBEDONE ? " · OPTIMAL : " ISTHISTHEBESTTH AT CANBEDONE ? "*
Q* = 250 · lowest expected cost
supplier capacity 300
> *FEASIBLE REGION · 0 ≤ Q ≤ 300                                                              INFEASIBLE*
> *0                                       100                                      200                   250                300                         400*
Q, thousand barrels ordered from the primary supplier
market demand 250
> *STEP 1 · ELIMINATE                                                                            STEP 2 · EVALUATE*
discard every order that breaks a constraint — anything                                       among what remains, pick the one with the best objective
over 300 cannot physically be fulfilled                                                       value: Q* = arg min TC(Q)
Every optimal solution is feasible. Not every feasible solution is optimal.
Optimisation does not search for the cheapest solution; it searches for the best feasible one.
*Figure 6.1 The feasible region on one line, the optimum inside it, and the two-step process that separates the two ideas.*

### Optimal: the best of the feasible
Among all feasible solutions, the goal is the one that minimises expected total cost TC(Q). That order quantity is
Q*, and Q* = arg min TC(Q) is the formal way of saying Q* is the value of Q that gives the lowest expected cost.
Several plans satisfy the constraints; ordering 250,000 barrels gives the lowest cost among them, so it is optimal.

### The sentence to remember
Every optimal solution must be feasible, but not every feasible solution is optimal. Optimisation is a two-step
process — first eliminate every decision that violates a constraint, then evaluate the rest and pick the one that best
serves the objective. Feasibility asks whether a decision can be implemented; optimality asks whether it is the
best feasible one.
Optimization Methods for Analytics | Class Notes                                                                                                                          11

## Solution Analysis and Interpretation

### Part C: Solving and Interpreting the Model — Lesson 4
*Topic 7 of 8 · Serves learning objectives 2, 4 and 5*

### A model is only the first step
The previous lessons formulated problems by identifying variables, objectives, constraints and parameters. The
real value of optimisation lies in what follows: solving the model, analysing the results, and translating a
mathematical solution into a meaningful business decision. Four problems from marketing, manufacturing,
operations and logistics show the same workflow.

### Problem 1 · Pricing: lower the price, sell more items
At $1.50 you sell 5,000 items, and every 10-cent cut below that sells another 1,000. Fixed costs are $2,000 and
each item costs $0.50 to make. The decision variable is x, the number of 10-cent reductions; profit is P(x) =
Revenue − Cost. Setting dP/dx = 0 gives x = 4: an optimal price of $1.10, at which 9,000 units are sold.

### Why the highest price is not the best price
Lowering the price reduces the profit earned on each unit, but the increase in volume more than compensates.
The optimal strategy is not the highest margin, nor the highest volume, but the price that maximises total profit —
the objective function, not either of its components.

### Where the pricing numbers come from
With x price cuts, the price is $1.50 − 0.10x and the quantity sold is 5,000 + 1,000x, so revenue is their product and
cost is $2,000 plus $0.50 per unit. Setting the derivative of profit to zero is what fixes x at 4; everything else — the
$1.10 price and the 9,000 units — is read straight back from those two expressions.
> *FORMUL AT E → SO LV E → ANA LY SE → INTERPRET : THESAMEFOURMOVESONFOURPROBLEMS*
> *1 · MARKETING · PRICING                                                                   2 · MANUFACTURING · AVERAGE COST*
DECISION VA RIABLEx = number of $0.10 price cuts below $1.50 DECISION VA RIABLEq = units produced per day
O B J E CT I V E                  P(x) = Revenue − Cost                                   O B J E CT I V E                  C̄ (q) = 0.0001q² − 0.08q + 65 + 5000/q
S O LV E                          dP/dx = 0 → x = 4                                       S O LV E                          dC̄ /dq = 0, d²C̄ /dq² > 0 → q* = 500
ANSWER              price $1.10 · 9,000 units                                              ANSWER             minimum average cost $60 / unit
> *3 · OPERATIONS · FACTORY UTILISATION                                                      4 · LOGISTICS · ROUTE SELECTION*
DECISION VA RIABLEt = day of the 365-day period DECISION VA RIABLEx = distance from C to the turning point B
O B J E CT I V E                  f(t) = 100 + 800t / (t² + 90,000)                       O B J E CT I V E                  T(x) = (a − x)/v + √(x² + b²)/w
S O LV E                          f′(t) = 0 → 90,000 − t² = 0 → t = 300                   S O LV E                          T′(x) = 0 → x*/√(x*² + b²) = w/v
ANSWER              peak operating rate 101.33% on Day 300                                 ANSWER             leave the road before the closest point: 0 < x* < a
A critical point is not enough on its own.
Check the second derivative (or the sign change of the first) to confirm a minimum or maximum — problems 2 and 3 both required it.
*Figure 7.1 Four problems, one method: define the variable, write the objective, differentiate, check, and read the answer back into the business.*

### Problem 2 · Manufacturing: the most economical production level
Too few units spread fixed costs thinly and push average cost up; too many bring operational inefficiency. The
daily average cost is C̄ (q) = 0.0001q² − 0.08q + 65 + 5000/q for q > 0. Differentiating and setting dC̄ /dq = 0.0002q
− 0.08 − 5000/q² = 0 gives the critical point q = 500.
Optimization Methods for Analytics | Class Notes                                                                                                                                   12

## Solution Analysis and Interpretation

### A critical point is not yet an answer
Finding where the derivative is zero locates a candidate, not a conclusion — it could be a maximum or a minimum.
The second derivative is positive for every positive q, so the curve is convex and the point is a minimum.
Substituting q = 500 back in gives a minimum average cost of $60 per unit: produce 500 units a day.
Problem 3 · Operations: when does the factory peak?
The operating rate over a 365-day period is f(t) = 100 + 800t / (t² + 90,000) per cent. Differentiating gives f′(t) =
800(90,000 − t²) / (t² + 90,000)², which is zero when 90,000 − t² = 0, so t = 300. The derivative changes from
positive to negative there, confirming a maximum, and f(300) = 100 + 240,000/180,000 = 101.33%.

### What Day 300 is for
The result identifies the period when the factory runs at peak capacity. Managers can schedule preventive
maintenance before or after it, allocate labour to it, and make sure inventory and raw materials are in place for the
highest-production phase. The number is useful only once it is read as a calendar.

### Problem 4 · Logistics: where to leave the road
Point A lies across the sand at distance b from the closest road point C; you are at D, a distance a along the road,
moving at speed v on the road and a slower w on sand. With x the distance from C to the turning point B, total
time is T(x) = (a − x)/v + √(x² + b²)/w. Setting T′(x) = −1/v + x / (w√(x² + b²)) = 0 gives the optimal turning point x*.

### The shortest route is not the fastest
The condition x*/√(x*² + b²) = w/v shows the turning point depends only on the ratio of the two speeds. Because
w < v, the solution satisfies 0 < x* < a: you stay on the fast road for a while, then cut across. Optimisation
minimises travel time, not distance, and the most direct path is not the best one.

### What differentiating actually does
The derivative is the rate at which the objective changes as the decision moves. Where it is positive the objective
is still rising; where negative it is already falling; where it is zero the objective has stopped changing — which is
exactly where a maximum or a minimum sits. That is why every one of the four solutions begins with the same
instruction.

### The same framework every time
In each problem the decision variable is the quantity under control — x, q, t or x again — the objective is the
expression to optimise, the parameters are the fixed coefficients, and the constraints define the feasible region,
such as q > 0 or 0 ≤ t ≤ 365. Differentiate, check the second derivative, and the optimum inside that region follows.

### From number to decision
Whether the answer is a selling price, a production quantity, a maintenance date or a turning point, the goal is not
merely to compute a value but to support better, evidence-based decision-making. Interpretation is the last step of
the workflow, not an afterthought.
Optimization Methods for Analytics | Class Notes                                                                        13

## Sensitivity Analysis and Managerial Insights
*Topic 8 of 8 · Serves Learning Objectives 1, 4 and 5*

### Optimal today, not necessarily tomorrow
Every model rests on assumptions and estimated parameters, and in practice those change with market
conditions, demand, costs and operating constraints. Sensitivity analysis asks how sensitive the optimal decision
is to such changes — so that managers can trust the model, and also know when a decision should be revised.

### Pricing: a cost increase moves the optimum
If the variable cost rises from $0.50 to $0.70 per unit, the cost function becomes C′(x) = 2000 + 0.70Q(x) and the
whole profit curve shifts downward. The original price is no longer optimal: the company makes fewer price cuts
and charges more, so x*new < x*old. Pricing should be dynamic, reviewed whenever production costs change.

### Manufacturing: automation justifies more output
The 500-unit optimum holds only for the current cost structure. If automation reduces the quadratic coefficient
from 0.0001 to 0.00008, differentiating 0.00016q − 0.08 − 5000/q² = 0 gives a new optimum above 500 units. The
extra units are now cheaper to make, so the model supports expanding production before the investment is
committed.
> *SENSITIVITYANA LY SIS — CHANGEONE PA RAMETER , THENASKWHETHERTHEDECISIONMOVED*
> *PROBLEM                                   PARAME TER CH ANGE                          EFFECT ON THE OPTIMUM                                  VERDICT*
variable cost $0.50 → $0.70                 fewer price cuts · higher price · lower demand
> *Pricing                                                                                                                                       DECISION CHANGES*
coefficient 0.0001 → 0.00008 (automation)   q* rises above 500 units per day
Manufacturing                                                                                                                                 DECISION CHANGES
numerator 800 → 1,000 (efficiency)          peak still on Day 300 · rate 101.33% → 101.67%
Factory utilisation                                                                                                                               ROBUST
sand speed w = 4 → 6 km/h                   x* smaller — leave the road earlier
Route selection                                                                                                                               DECISION CHANGES
> *THE DECISION CHANGES                                                                 THE DECISION IS ROBUST*
revise the plan: new price, new volume, new turning point                            the objective improves but the action stays the same
*Figure 8.1 One parameter changed in each problem. Three decisions move; one stays put while its objective improves.*

### Factory: a robust optimum
Raising the numerator from 800 to 1,000 through efficiency gains leaves the critical point at t = 300 but lifts the
peak rate from 101.33% to 101.67%. The timing is unchanged, only the level improves — some parameter changes
improve performance without changing the decision at all. That is what a robust solution looks like.

### Route: faster sand means leaving the road earlier
If walking speed on sand improves from 4 to 6 km/h, the sand crossing costs less time and the new turning point
satisfies x*new < x*old. The same logic drives GPS navigation, logistics planning and emergency routing, where
changing conditions are handled without rebuilding the model.

### A continuous process, not a one-time exercise
Together, optimisation, sensitivity analysis and interpretation form a complete decision-support framework.
Costs, demand and resource availability keep changing; sensitivity analysis tells you whether the optimum
survives those changes, and managerial insight says what the answer means in practice.
Optimization Methods for Analytics | Class Notes                                                                                                                          14

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *MODULE1ONONE PA GE — FROMABUSINESSQUESTIONTOAROBUSTDECISION*
OPTIMISATION
the best feasible decision, found systematically
PA RT A · WH AT OPTIMIS AT IONIS
> *TOPIC 1                                                                                             TOPIC 2*
Optimisation and decision making                                                                    Applications across business
six steps: understand, objective, variables,                                                        diet, blending, media mix, space, accounting
relationships, constraints and solve, interpret                                                     continuous quantities against 0–1 choices
Hormuz routing: Route 3, $1.45 M, 24 days                                                           always: variables, an objective, constraints
PA RT B · BUILDINGTHEMODEL
TOPIC 3 TOPIC 4 TOPIC 5
Variables and objective                                            Constraints and assumptions                                        Real problems to models
xᵢⱼ = sofas from plant i                                           capacity ≤ · demand = · x ≥ 0                                      crude oil via Hormuz: Q, or Q and I
to warehouse j                                                     parameters are fixed inputs                                        expected cost under disruption m
min Z = Σ cᵢⱼ xᵢⱼ                                                  feasible: satisfies all                                            and uncertain demand D
decisions, not data                                                optimal: best feasible                                             backup supplier ≈ 34% cheaper
TOPIC 6
Feasibility and optimality
a feasible solution satisfies every constraint (0 ≤ Q ≤ 300); the optimal one, Q* = arg min TC(Q), is the best of those. Every optimal solution is feasible;
not every feasible solution is optimal. Optimisation eliminates first, then evaluates.
PA RT C · SO LV INGANDINTERPRETING
> *TOPIC 7                                                                                             TOPIC 8*
Solution analysis and interpretation                                                                Sensitivity and managerial insight
differentiate, set to zero, check the second derivative                                             change one parameter, watch the optimum
pricing $1.10 and 9,000 units · q* = 500 at $60                                                     cost $0.50 → $0.70: price rises, demand falls
peak on Day 300 at 101.33% · x*/√(x*²+b²) = w/v                                                     automation: q* rises above 500
the shortest route is not always the fastest                                                        800 → 1,000: Day 300 unchanged, 101.67% — robust
a number becomes a decision only when interpreted                                                   optimisation is continuous, not a one-off
> *THREETHREADSTH AT RUNTHROUGHALLEIGHTTOPICS*
DECISIONS, NOT DATA
A decision variable is something you control. Costs, capacities, demand and probabilities are parameters — the model
reads them but never changes them.
FEASIBLE BEFORE OPTIMAL
Constraints are applied first. Only then is the objective evaluated, so the answer is the best of what is possible,
not the best imaginable.
A SOLUTION IS NOT A DECISION
A number becomes a managerial decision only when it is interpreted, and it stays a good decision only while the
parameters behind it hold.
Optimization Methods for Analytics | Class Notes                                                                                                                                       15

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Optimisation | A systematic framework for identifying the best possible solution among multiple alternatives, guided by one objective and subject to constraints | 1 |
| Decision variable | A controllable choice the model determines — a quantity, a proportion, or a 0/1 selection; a decision, not data | 3 |
| Objective function | The mathematical expression of what the organisation wants to achieve, always maximised or minimised | 3 |
| Constraint | A real-world limitation written as an inequality or equality: capacity ≤, demand =, non-negativity ≥ | 4 |
| Parameter | A known, fixed input describing the environment — costs, capacities, demand, probabilities — which the model never changes | 4, 5 |
| Feasible solution | A solution that satisfies every constraint; violating even one makes it infeasible | 6 |
| Feasible region | The set of all feasible solutions, such as 0 ≤ Q ≤ 300 for the refinery order | 6 |
| Optimal solution | The feasible solution with the best objective value; Q* = arg min TC(Q) | 6 |
| Binary (0–1) variable | A variable that can only be 0 or 1, used for yes-or-no choices such as selecting a route or a project | 1, 2 |
| Linear programming | An optimisation model in which the objective and all constraints are linear in the decision variables | 2 |
| 0–1 integer programming | A model whose decision variables take only the values 0 or 1, as in accounting computerisation | 2 |
| Diet Problem | The classic cost-minimisation model: mix ingredients to meet nutritional minimums at least cost | 2 |
| Blending Problem | Choose ingredient proportions to maximise profit or minimise cost within quality limits and inventory | 2 |
| Media Mix Problem | Allocate a fixed advertising budget across channels to maximise impact, with segment-reach minimums | 2 |
| Expected total cost, TC(Q) | The refinery's procurement cost averaged over disruption probability m and uncertain demand D | 5 |
| (x)⁺ | max(x, 0) — only the positive part counts, so a holding or shortage cost applies only when it arises | 5 |
| Critical point | A value where the first derivative is zero; a candidate optimum that still needs a second-derivative or sign check | 7 |
| Sensitivity analysis | Examining how changes in parameters affect the optimal decision, to tell a robust optimum from one that must be revised | 8 |
| Optimization Methods for Analytics \| Class Notes | 16 | 16 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** In the Hormuz routing case, Route 1 is the cheapest at $1.20 million. Why is it not chosen, and why is Route 2
> not chosen either?
> Route 1 is infeasible because the strait is closed; Route 2 is infeasible because 29 days misses the 25-day deadline. Route
> 3 is the lowest-cost feasible route at $1.45 million and 24 days. Topic 1
**Q2.** Name the three elements every optimisation problem shares.
> Decision variables that can be controlled, an objective to maximise or minimise, and constraints representing limited
> resources or operating requirements. Topic 2
**Q3.** Why is the accounting computerisation problem a 0–1 integer model rather than a linear programme?
> Because you cannot computerise 40% of payroll. Each function is either computerised (1) or manual (0), so fractional
> decisions are meaningless and the variables must be binary. Topic 2
**Q4.** For Softa Sofa, write the objective function and say what xᵢⱼ means.
> Minimise Z = Σᵢ Σⱼ cᵢⱼ xᵢⱼ, where xᵢⱼ is the number of sofas shipped from Plant i to Warehouse j — six variables in all. Topic 3
**Q5.** Warehouse B needs 1,600 sofas. Is that constraint written with ≤, = or ≥, and why?
> Equality: x₁B + x₂B = 1,600. Demand must be received exactly; plant capacities are the ≤ constraints and non-negativity is
> the ≥ one. Topic 4
**Q6.** In the refinery model, which of m, Q, p and I are decision variables and which are parameters?
> Q and I are decisions — the primary order and the backup reservation. m and p are parameters — the disruption probability
> and the shortage cost, which the refinery cannot control. Topic 5
**Q7.** The supplier can deliver at most 300,000 barrels and demand is 250,000. Is an order of 280,000 feasible? Is it
> optimal?
> Feasible, yes — it lies in 0 ≤ Q ≤ 300. Optimal, no — 250,000 gives the lowest expected cost. Every optimal solution is
> feasible; not every feasible solution is optimal. Topic 6
**Q8.** Setting dC̄ /dq = 0 gave q = 500. What must be done before calling that the minimum-cost output?
> Check the second derivative. It is positive for all q > 0, so the curve is convex and 500 is a minimum, with average cost $60
> per unit. Topic 7
**Q9.** Efficiency gains raise the factory's numerator from 800 to 1,000. What changes, and what does that tell a
> manager?
> The peak rate rises from 101.33% to 101.67% but the day stays at 300. The decision is robust: performance improves
> without the action changing. Topic 8
> Optimization Methods for Analytics | Class Notes                                                                                       17
