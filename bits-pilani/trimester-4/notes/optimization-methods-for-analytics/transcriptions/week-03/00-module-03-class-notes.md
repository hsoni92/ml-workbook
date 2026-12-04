# Module 3: Duality & Post-Optimality Analysis

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Six topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** Foundations of duality — Lesson 1
  - **1.** Introduction to primal and dual problems
  - **2.** Formulating the dual of a linear programming problem
- **Part B.** Duality theory and interpretation — Lesson 2
  - **3.** Economic meaning of dual variables
  - **4.** Strong duality and complementary slackness
- **Part C.** Shadow prices and sensitivity analysis — Lesson 3
  - **5.** Understanding reduced cost and resource valuation
  - **6.** Post-optimality analysis and parameter changes

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
This module introduces duality and post-optimality analysis in linear programming — the economic and
managerial reading of an optimisation model. It covers the relationship between primal and dual problems,
how a dual is constructed, and what dual variables say about the value of scarce resources.
It then turns to shadow prices as a basis for strategic decisions, and to how changes in model parameters affect
the optimal solution — assessing robustness and sensitivity. One thread runs through all six topics: the primal
decides what to make; the dual says what each resource is worth, and together they tell a manager where the
next rupee should go.

### Learning objectives
By the end of this module, you will be able to:
1. Formulate the dual of a linear programming problem and explain the relationship between primal and dual models.
2. Interpret dual variables and shadow prices in the context of resource allocation and managerial decision- making.
3. Analyse optimisation solutions using duality theory to assess feasibility, optimality, and economic significance.
4. Apply post-optimality and sensitivity analysis techniques to evaluate the impact of parameter changes on optimal solutions.
5. Utilise insights from duality and sensitivity analysis to support data-driven decision-making in logistics, finance, marketing, operations, and analytics.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Introduction to primal and dual problems | 1 · Foundations | LO 1 |
| 2 | Formulating the dual | 1 · Foundations | LO 1 |
| 3 | Economic meaning of dual variables | 2 · Theory and interpretation | LO 2, 3, 5 |
| 4 | Strong duality and complementary slackness | 2 · Theory and interpretation | LO 3, 5 |
| 5 | Reduced cost and resource valuation sensitivity | 3 · Shadow prices and | LO 2, 3 |
| 6 | Post-optimality analysis and parameter changes sensitivity Optimization Methods for Analytics \| Class Notes                                                                        03 | 3 · Shadow prices and | LO 3, 4 |

## Introduction to Primal and Dual Problems

### Part A: Foundations of Duality — Lesson 1
*Topic 1 of 6 · Serves learning objective 1*
Supplements or diet?
A dietitian wants a meal plan that meets every nutritional requirement at the lowest cost, choosing among
available foods. A pharmaceutical company sells the same nutrients as pills and wants the highest price per
nutrient that keeps pills no dearer than food. They look like different problems, but they analyse the same decision
from opposite sides.

### Every LP has a companion
Every linear programming problem has two related models: the primal, the original decision problem, and the dual,
constructed directly from it. They appear to solve different problems, yet they are mathematically linked and yield
the same economic interpretation — the dietitian minimises cost, the company maximises the value of nutrients.

### The relationship, written down
For a maximising primal — max cᵀx subject to Ax ≤ b, x ≥ 0 — the dual is min bᵀy subject to Aᵀy ≥ c, y ≥ 0. The
coefficient matrix is transposed and the roles of variables and constraints are exchanged: every primal constraint
generates a dual variable, every primal variable becomes a dual constraint.
> *ONEDECISION , TWOVIEWPOINTS — THEDIETITIANANDTHEPHARMACEUTICALCOM PA NY*
PRIMAL · the original decision                                                                    DUAL · built directly from the primal
max cᵀx                                                                                           min bᵀy
s.t. Ax ≤ b, x ≥ 0                                                                                s.t. Aᵀy ≥ c, y ≥ 0
⇄
x: how much to produce, at profit c per unit,                                                     y: the worth of each resource; bᵀy is the total value of
using resources A per unit, from b available                                                      all resources; each unit’s resources must be worth ≥ its profit
Dietitian: least-cost foods that meet every nutrient need                                         Pharma: highest nutrient prices that still undercut food
Te r m              In the primal                                                                  In the dual
x                   decision variables — quantities to produce                                     each primal variable becomes a dual constraint
y                   not present                                                                    dual variables — the shadow price of each resource
c                   objective coefficients, profit per unit                                        right-hand side of the dual constraints
b                   available resources, right-hand side                                           coefficients of the dual objective
A                   how each variable consumes resources                                           appears transposed, Aᵀ — rows and columns swap
Every primal constraint generates a dual variable; every primal variable generates a dual constraint.
*Figure 1.1 The primal and the dual side by side, and what each symbol means in each.*

### What the symbols mean
In the primal, x says how much to produce at profit c per unit, consuming resources A per unit from an available b.
In the dual, y is the worth of each resource, so bᵀy is the total economic value of everything available, and Aᵀy ≥ c
says the resources needed for one unit must be worth at least that unit's contribution. The dual variables are the
shadow prices.

### Why study duality
The primal asks what the best allocation is; the dual asks what the resources behind it are worth. That second
answer tells managers which resources are scarce, what they are worth, and where to invest. Duality also
underpins sensitivity analysis and lets the dual solution verify that the primal solution is optimal.
Optimization Methods for Analytics | Class Notes                                                                                                                              04

## Formulating the Dual of a Linear Programming Problem
*Topic 2 of 6 · Serves Learning Objective 1*

### From the dietitian's model to the company's
Both organisations analyse the same decision, but their models are not identical. Converting one into the other
does not mean building a new model from scratch. A systematic set of transformation rules — dual formulation —
exchanges objectives, variables, constraints and coefficients according to fixed mathematical rules.

### Step 1: write the primal in standard form
Identify the objective, the decision variables, the constraint matrix and the right-hand side. For the diet problem:
minimise the cost of foods while meeting every requirement. x is the food quantities, c the cost of each food, A
the nutrient content of each food and b the minimum nutrient levels, giving min cᵀx subject to Ax ≥ b, x ≥ 0.

### Step 2: apply the transformation rules
The optimisation direction switches between maximisation and minimisation. Decision variables become
constraints and constraints become decision variables. The coefficient matrix is transposed, and the right-hand-
side values and objective coefficients exchange positions. The same rules apply to every LP in standard form.
> *THREESTEPSTOTHEDUAL — WRITETHEPRIMAL , APP LY THERULES , WRITETHEDUAL*
STEP 1 STEP 2 STEP 3
Write the primal in standard form                        Apply the transformation rules                               Write the dual model
identify objective, variables,                           swap every component                                         the same economic system,
constraint matrix A and RHS b                            according to the table                                       seen from resource valuation
> *THE RULES THEDIETPROBLEM , B OT HW AY S*
Primal                               Dual
Primal
Maximise                         →   Minimise                                      min cᵀx s.t. Ax ≥ b, x ≥ 0
Variables x                      →   Variables y                                   x food quantities · c food costs · A nutrient content · b minimum needs
Constraints                      →   Decision variables
Dual
Matrix A                         →   Matrix Aᵀ

### max bᵀy s.t. Aᵀy ≤ c, y ≥ 0
RHS b                            →   Objective coefficients                        y nutrient prices · a nutrient cannot be priced above what food delivers it for

### Objective coefficients c         →   RHS values
Different objectives, the same optimal economic decision
*Figure 2.1 The three-step procedure, the rule table, and the diet problem written both ways.*

### Step 3: write the dual model
Objective coefficients and right-hand sides have swapped places and the constraint matrix is transposed. A
maximising primal, max cᵀx, becomes a minimising dual, min bᵀy — the same optimisation problem seen from the
perspective of resource valuation. For the diet problem, the primal maximises the nutrient value of foods under
nutrient requirements; the dual minimises food cost and nutrient prices under food-price constraints.

### Why the procedure matters
Both models describe one economic system and lead to equivalent optimal decisions. Duality is therefore not a
theoretical curiosity but a structured analytical tool: a mechanical transformation that turns a production plan into
a statement about what its inputs are worth.
Optimization Methods for Analytics | Class Notes                                                                                                                                  05

## Economic Meaning of Dual Variables

### Part B: Duality Theory and Interpretation — Lesson 2
*Topic 3 of 6 · Serves learning objectives 2, 3 and 5*
How much is an extra kilogram of thread worth?
A garment manufacturer has already found the maximum-profit schedule for two shirt styles from its inventory of
cotton, dacron and linen thread. Now it wants to do better. Which resource would add most to profit if there were
more of it, and what is the most it should pay a supplier? The primal variables cannot answer that; they only say
what to produce.

### The garment problem
Style I uses 200 g of cotton, 300 g of dacron and 300 g of linen and earns ₹19.50; Style II uses 200 g, 200 g and
100 g and earns ₹15.90. Inventory is 24 kg of cotton, 26 kg of dacron and 22 kg of linen. Maximising profit within
that inventory is the primal; x₁ and x₂ are the shirts of each style.

### The dual variables
One dual variable belongs to each resource: y₁ for cotton, y₂ for dacron, y₃ for linen. Each measures the increase in
maximum profit if one more kilogram of that resource were available. These are the shadow prices — the
economic value of a scarce resource.
> *HOWMUCHISANEXTRAKI LO GRAMOFTHREADWO RT H ? — THEGARMENTMANU FA CTURER*
THE PRIMAL · maximise profit THEDUAL VA RIABLES · whateachresourceisworth
Style I              Style II              Inventory
y₁     value of one extra kilogram of cotton
Cotton                      200 g                200 g                 24 kg
y₂     value of one extra kilogram of dacron
Dacron                      300 g                200 g                 26 kg
Linen                       300 g                100 g                 22 kg                             y₃     value of one extra kilogram of linen
Profit                      ₹19.50               ₹15.90
these are the SHADOW PRICES — the rise in maximum profit per extra unit
x₁, x₂ = shirts of each style · the primal says what to make
> *ASHADOWPRICE , MEASURED BY SO LV INGTWICE*
cotton 24 kg · dacron 26 · linen 22
+1 kg
cotton 25 kg · dacron 26 · linen 22                                            y₁ = ₹12
max profit ₹10,000                                                                        max profit ₹10,012                                                   per kg of cotton
the marginal value
DECISION RULE                  buy more thread only if purchase price < shadow price — below ₹12 a kilogram, extra cotton adds to profit
slack = available − used: zero means the resource is fully used (binding); positive means capacity to spare
*Figure 3.1 The garment problem, its dual variables, and a shadow price measured by solving the model twice.*

### A shadow price, measured
Solve with 24 kg of cotton and the maximum profit is ₹10,000. Add one kilogram of cotton, change nothing else,
solve again: ₹10,012. The extra kilogram raised profit by ₹12, so the shadow price of cotton is y₁ = 12 — the
marginal contribution of one more unit to the objective, valid while the current production pattern holds.

### The procurement rule, and slack
Buy more cotton only if the supplier's price is below ₹12 a kilogram; above that, buying reduces profit. Alongside
the shadow price sits the slack — available minus used. Zero slack means the resource is fully utilised and its
constraint is binding; positive slack means capacity to spare and a resource that is not limiting production.
Optimization Methods for Analytics | Class Notes                                                                                                                                                                 06

## Strong Duality and Complementary Slackness
*Topic 4 of 6 · Serves Learning Objectives 3 and 5*
Coincidence, or theorem?
The manufacturer now holds two results: an optimal production plan from the primal and shadow prices from the
dual. They seem unrelated — one about decisions, the other about valuations. Yet the total value of all resources
at their shadow prices equals the maximum profit of the production plan. That equality is guaranteed by the
Strong Duality Theorem.
The symbols
c holds the profit per shirt and x* the optimal quantities, so cᵀx* is the maximum total profit. b holds the available
cotton, dacron and linen and y* their shadow prices, so bᵀy* is the total economic value of all available resources.

### Strong duality
If both primal and dual have feasible optimal solutions, cᵀx* = bᵀy*. The maximum profit from the plan equals the
value assigned to the resources needed to achieve it. The primal decides what to produce and the dual values
each resource, and both reach the same optimal objective value — the foundation of duality theory.
> *TWOTHEOREMSTH AT TIETHEPRIMALTOTHEDUAL*
STRONG DUALITY
cᵀx*
maximum profit from the optimal production plan
=                                              bᵀy*
total economic value of all available resources
c profit per shirt · x* optimal quantities                                                         b thread on hand · y* shadow prices
COMPLEMEN TA RYSLACKNESS Slack sᵢ Shadow price yᵢ Meaning
yᵢ · sᵢ = 0                                         0            positive            fully utilised — scarce and valuable;
more of it would raise profit
for every resource i
unused capacity — abundant;
a resource cannot both have unused capacity                       positive          0
and a positive economic value                                                              buying more adds nothing
*Figure 4.1 Strong duality equates the two objectives; complementary slackness links each resource's slack to its shadow price.*

### Complementary slackness
For every resource, the product of its dual variable and its slack is zero: yᵢsᵢ = 0. A resource cannot at once have
unused capacity and a positive economic value. Either it is fully utilised and carries a positive shadow price, or it
has capacity to spare and its shadow price is zero.

### What a manager does with it
A fully used resource usually has a positive shadow price, because more of it would raise profit. A resource with
slack has a shadow price of zero, so buying more brings no benefit. That is the rule for prioritising investment in
scarce resources over abundant ones — moving from a mathematical optimum to decisions about procurement
and operational planning.
Optimization Methods for Analytics | Class Notes                                                                                                                         07

## Understanding Reduced Cost and Resource Valuation

### Part C: Shadow Prices and Sensitivity Analysis — Lesson 3
*Topic 5 of 6 · Serves learning objectives 2 and 3*
Why is Premium Soda not being made?
A soda manufacturer has its optimal production plan, yet Premium Soda is absent from it even though demand is
rising. The optimisation report explains why through a quantity the manager has not met before: the reduced cost.
It says exactly how far short the product falls, and what would have to change for it to earn a place.

### Resource valuation
Every product consumes labour hours, machine time and raw materials that are already used efficiently in the
current plan, so giving them to a new product carries an opportunity cost. With y the vector of shadow prices and
aⱼ the resources one unit of product j requires, the product yᵀaⱼ is the total economic value of the resources one
unit consumes — its resource valuation. A product must at least compensate for that value.

### What a reduced cost is
After solving, every product is either produced or excluded; excluded products are non-basic variables with
quantity zero. For each, the model reports a reduced cost, c̄ ⱼ = cⱼ − yᵀaⱼ: the unit profit minus the value of the
resources used. The bar marks it as different from the original unit profit — it measures how competitive the
product is against the current optimum.
> *WHYISPREMIUMSODAN OT PRODUCED ? — REDUCEDCOSTASTHEGAPTOC LO SE*
> *AFTERSO LV ING , EVERYPRODUCTISONEOFTWOKINDSRESOURCE VA LU AT ION*
BASIC                                       NON-BASIC                                yᵀaⱼ             y = shadow prices of the resources
aⱼ = resources used by one unit of product j
produced, quantity > 0                        not produced, quantity = 0
earns its resources                           reports a reduced cost                       the economic value of everything one unit of j consumes — its opportunity cost
REDUCED COST
c̄ ⱼ = cⱼ − yᵀaⱼ
unit profit of the product minus the value of the resources it would consume
unit profit cⱼ                                                      resources worth yᵀaⱼ                                                  reduced cost
₹20                                     −                                ₹24                                      →                    ₹4 short
Premium Soda enters the plan only once its unit profit reaches ₹24 — by a higher price, lower cost, or cheaper inputs
*Figure 5.1 Reduced cost compares a product's unit profit with the shadow-price value of the resources it consumes.*

### The Premium Soda numbers
Premium Soda earns ₹20 a unit but consumes resources worth ₹24 at their shadow prices. Producing it would
lower total profit, and the ₹4 gap is the reduced cost. The unit profit must rise to at least ₹24 — through a higher
price, lower manufacturing cost, better process efficiency or cheaper raw materials — before the product
becomes competitive.

### Reduced costs and shadow prices together
Reduced costs let managers judge a new product, a needed price rise or a cost cut without re-solving the model.
Shadow prices value scarce resources; reduced costs say whether a product earns enough to justify consuming
them. Together they give a complete economic reading of the optimal solution.
Optimization Methods for Analytics | Class Notes                                                                                                                                                  08

## Post-Optimality Analysis and Parameter Changes
*Topic 6 of 6 · Serves Learning Objectives 3 and 4*

### One week later
Premium Soda was excluded because its reduced cost was ₹4 a unit. A week on, its selling price rises, labour
availability improves and raw material costs fall. Does the plan still hold, or must the whole model be solved
again? Linear programming answers that quickly through post-optimality analysis and sensitivity analysis.

### Post-optimality analysis
Post means after: post-optimality analysis examines changes that occur after the optimal solution has been
found, and asks whether they alter the existing plan or leave the current solution the best available. It saves
computational effort and managerial time by letting alternative scenarios be judged without a fresh solve.

### Sensitivity analysis and parameters
Sensitivity analysis, its most widely used technique, asks how responsive the optimal solution is to a change in a
parameter — any number that defines the problem, such as a unit profit, the labour available or a constraint's right-
hand side. It does not ask whether a change occurs but how much change the current solution can absorb before
it stops being valid.
> *HOW FA RCANAPROFITCHANGEBEFORETHEPLANCHANGES ? — THERANGEOFOPTIMALITY*
> *UNIT PROFIT OF REGUL AR SODA · WH AT H APPENS TO THE PL AN*
₹20           current                        optimal — no change
₹26, outside the range
₹22           small rise                     still optimal
₹22–24, still optimal
₹24           larger rise                    still optimal — at the edge of the range
₹20 line
x₂ diet soda
₹26           beyond the range               RE-OPTIMISE — a different corner now wins
current optimal corner
POS T- OPTIMALITYANA LY SIS
post = after. Evaluate a change after the optimum is known, before
new corner at ₹26              deciding whether the model must be solved again.
SENSITIVITYANA LY SIS
x₁ regular soda
its most used form: how much can a parameter move before the current
the profit line rotates as the coefficient changes;
optimum stops being optimal? That range is the range of optimality.
the same corner wins until the line leaves the range
*Figure 6.1 The range of optimality: small rotations of the profit line keep the same corner; a large one moves the optimum.*

### The range of optimality
With Regular Soda on the horizontal axis and Diet Soda on the vertical, the objective is a total profit line whose
slope depends on the unit profits. Regular Soda currently earns ₹20. At ₹22 or ₹24 the line rotates but still
touches the same corner, so the plan stays optimal and no re-solve is needed. At ₹26 it rotates beyond the
allowable range, a different corner earns more, and the model must be solved again.

### Why managers use it
The allowable range tells a manager whether the existing plan survives a change in market conditions or whether
a new optimisation is required. Rather than rebuilding the model for every small movement, the organisation
adapts with confidence and keeps using the plan it has.
Optimization Methods for Analytics | Class Notes                                                                                                                                       09

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *MODULE3ONONE PA GE — FROMTHEDUALTOADECISIONABOUTRESOURCES*
DUALIT Y
the same decision seen from the value of its resources
PA RT A · FOUND AT IONSOFDUALITY
> *TOPIC 1                                                                                        TOPIC 2*
Primal and dual                                                                                Formulating the dual
primal: max cᵀx, Ax ≤ b · dual: min bᵀy, Aᵀy ≥ c                                               write the primal in standard form
constraints ↔ variables, A ↔ Aᵀ, b ↔ c                                                         apply the transformation rules
dietitian minimises cost; pharma maximises value                                               write the dual — same system, other viewpoint
> *PA RT B · DUALITYTHEO RY ANDINTERPRE TAT ION*
> *TOPIC 3                                                                                        TOPIC 4*
Economic meaning of dual variables                                                             Strong duality, complementary slackness
shadow price = rise in max profit per extra unit                                               cᵀx* = bᵀy* — profit equals resource value
cotton 24 → 25 kg: ₹10,000 → ₹10,012, y₁ = ₹12                                                 yᵢ sᵢ = 0 — no resource is both idle and valuable
buy only if price < shadow price                                                               zero slack: scarce · positive slack: abundant
> *PA RT C · SHADOWPRICESANDSENSITIVITY*
> *TOPIC 5                                                                                        TOPIC 6*
Reduced cost and resource valuation                                                            Post-optimality and sensitivity
yᵀaⱼ = value of what one unit of j consumes                                                    evaluate a change after solving, before re-solving
c̄ ⱼ = cⱼ − yᵀaⱼ                                                                               range of optimality: ₹20, 22, 24 keep the corner
Premium Soda: ₹20 profit against ₹24 of resources                                              ₹26 rotates the profit line to a new corner
needs ₹4 more before it enters the plan                                                        re-optimise only when a parameter leaves its range
> *THREETHREADSTH AT RUNTHROUGHALLSIXTOPICS*
THE PRIMAL DECIDES, THE DUAL VALUES
x says what to make; y says what each resource is worth. Read together they explain not just the plan but why it is
the plan.
ZERO IS A SIGNAL
A slack of zero means a binding, valuable resource. A reduced cost above zero means a product not yet worth its
inputs. Both point to where money moves the answer.
> *CHANGE FIRST, RE-SOLVE ONLY IF NEEDED*
Shadow prices, reduced costs and ranges of optimality let a manager test a change without rebuilding the model — and
tell them when rebuilding is unavoidable.
Optimization Methods for Analytics | Class Notes                                                                                                               10

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Primal problem | The original decision problem — for example, maximise profit cᵀx subject to Ax ≤ b, x ≥ 0 | 1 |
| Dual problem | The companion model built from the primal — minimise bᵀy subject to Aᵀy ≥ c, y ≥ 0 | 1 |
| Dual variable (y) | One per primal constraint; the worth of one unit of that resource | 1, 3 |
| Dual formulation | Fixed rules that swap objective direction, variables and constraints, and transpose the matrix | 2 |
| Transpose (Aᵀ) | The coefficient matrix with rows and columns exchanged, used in the dual constraints | 2 |
| Shadow price | The increase in the optimal objective from one more unit of a resource; the value of a dual variable | 3 |
| Slack | Available minus used; zero when a resource is fully utilised, positive when capacity is spare | 3 |
| Binding constraint | A constraint with zero slack at the optimum, whose resource limits production | 3, 4 |
| Strong Duality Theorem | If both problems have optimal solutions, cᵀx* = bᵀy*: maximum profit equals the value of the resources | 4 |
| Complementary slackness | yᵢsᵢ = 0 for every resource — a resource cannot have both slack and a positive shadow price | 4 |
| Resource valuation (yᵀaⱼ) | The total shadow-price value of the resources one unit of product j consumes | 5 |
| Non-basic variable | A product excluded from the optimal plan, with production quantity zero | 5 |
| Reduced cost (c̄ ⱼ) | cⱼ − yᵀaⱼ: how much a non-basic product's unit profit must improve before it enters the plan | 5 |
| Post-optimality analysis | Assessing changes that occur after the optimum is found, without re- solving the model | 6 |
| Sensitivity analysis | How responsive the optimal solution is to a change in a model parameter | 6 |
| Parameter | Any numerical value defining the problem — a unit profit, a resource quantity, a right-hand side | 6 |
| Range of optimality | The interval an objective coefficient can move within while the current plan stays optimal | 6 |
| Optimization Methods for Analytics \| Class Notes | 11 | 11 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** The primal is max cᵀx subject to Ax ≤ b, x ≥ 0. Write its dual.
> min bᵀy subject to Aᵀy ≥ c, y ≥ 0. Each primal constraint gives a dual variable; each primal variable gives a dual constraint.
> Topic 1
**Q2.** In the diet problem, who is the primal decision-maker and who is the dual?
> The dietitian minimising food cost is the primal; the pharmaceutical company maximising nutrient prices, with pills no
> dearer than food, is the dual. Topic 1
**Q3.** Name the three steps for formulating a dual.
> Write the primal in standard form; apply the transformation rules; write the dual model. The rules swap direction, variables
> and constraints, transpose A, and exchange b and c. Topic 2
**Q4.** Profit is ₹10,000 with 24 kg of cotton and ₹10,012 with 25 kg. What is the shadow price, and what does it tell
> procurement?
> y₁ = 12. Buy more cotton only if a supplier charges under ₹12 a kilogram; above that, buying reduces profit. Topic 3
**Q5.** A resource has positive slack. What is its shadow price, and why?
> Zero, by complementary slackness (yᵢsᵢ = 0). Capacity is spare, so one more unit adds nothing to profit and is not worth
> buying. Topics 3 and 4
**Q6.** State the Strong Duality Theorem in words.
> cᵀx* = bᵀy* — when both problems have optimal solutions, the maximum profit of the plan equals the total value of the
> resources at their shadow prices. Topic 4
**Q7.** Premium Soda earns ₹20 a unit and uses resources worth ₹24. What is its reduced cost, and what must
> change?
> ₹4 (c̄ ⱼ = cⱼ − yᵀaⱼ). Its unit profit must reach at least ₹24 — via price, cost, efficiency or materials — before it enters the plan.
> Topic 5
**Q8.** How do shadow prices and reduced costs divide the work of interpretation?
> Shadow prices value resources; reduced costs judge products — whether a product earns enough to justify consuming
> those resources. Topic 5
**Q9.** Regular Soda's profit rises from ₹20 to ₹24, then to ₹26. What happens to the plan in each case?
> At ₹24 it stays optimal — the profit line stays within the range of optimality. At ₹26 a new corner wins and the model must
> be re-solved. Topic 6
> Optimization Methods for Analytics | Class Notes                                                                                             12
