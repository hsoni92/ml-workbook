# Week 3: Duality and Sensitivity

## Where this fits

Week 2 solved linear programs. The final simplex tableau for Himalayan Orchards gave a production plan, and it also contained numbers we did not use: the coefficients under the slack columns in the $Z$ row (0, 0.67, 0.33). This week explains what those numbers are. Every LP has a companion problem, the dual, whose variables are prices for the resources the plan consumes. The dual lets us answer questions the plan alone cannot: what is one more hour of machine time worth, why is a product not being made, and how far can a profit figure move before the plan must be recomputed. Week 4 then leaves linear programming and starts unconstrained optimization with calculus tools.

## What you will learn

- Write the dual of a linear program from its primal using the transformation rules.
- Interpret a dual variable as a shadow price and use it for buy-or-not decisions.
- State strong duality and complementary slackness and use them to check a solution.
- Compute a reduced cost and say what it tells you about a product left out of the plan.
- Use post-optimality and range-of-optimality ideas to decide when to re-solve.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Primal | The original LP: what to produce | Max profit from juice and apples |
| Dual | The companion LP built from the primal: what the resources are worth | Min total value of labour, machine, material |
| Shadow price $y_i$ | Rise in the best profit if one more unit of resource $i$ were available | Cotton: ₹12 per kg |
| Slack $s_i$ | Available minus used amount of resource $i$ | Labour left over: 2.19 |
| Binding | Slack is zero; the resource is fully used | Machine time |
| Strong duality | Best primal value equals best dual value | Profit = total resource value |
| Complementary slackness | A resource cannot be both left over and priced above zero | $y_i s_i = 0$ |
| Basic / non-basic | In the plan (quantity above zero) / left out at zero | Premium Soda is non-basic |
| Reduced cost $\bar c_j$ | Unit profit minus the value of the resources one unit uses | ₹20 - ₹24 = -₹4 |
| Range of optimality | Interval for a profit coefficient in which the current plan stays best | ₹20 to ₹24 for Regular Soda |
| Post-optimality analysis | Judging a change after the optimum is found, without a full re-solve | Price rises a week later |

## Part 1: The dual problem

### Two views of one decision

A dietitian wants a meal plan that meets every nutrient requirement at the lowest cost. A pharmaceutical company sells the same nutrients as pills and wants the highest price per nutrient that keeps pills no dearer than food. These look like different problems, but they describe the same economy from opposite sides. The first is the primal (the original decision problem); the second is the dual, built mechanically from it.

For a maximizing primal

$$\max\; c^\top x \quad \text{subject to} \quad Ax \le b,\; x \ge 0,$$

the dual is

$$\min\; b^\top y \quad \text{subject to} \quad A^\top y \ge c,\; y \ge 0.$$

Here $x$ is the vector of decision variables (quantities produced), $c$ the profit per unit of each product, $A$ the matrix whose entry $a_{ij}$ is how much of resource $i$ one unit of product $j$ uses, $b$ the amounts of each resource available, $y$ the vector of dual variables (one price per resource), and $^\top$ means transpose (swap rows and columns).

| Primal | Dual |
| --- | --- |
| Maximize | Minimize |
| Constraint $i$ | Dual variable $y_i$, the price of resource $i$ |
| Variable $x_j$ | Dual constraint $j$ |
| Matrix $A$ | Transpose $A^\top$ |
| Right-hand side $b$ (resources) | Dual objective coefficients |
| Objective coefficients $c$ (profits) | Dual right-hand side |

Read the dual in words: $b^\top y$ is the total value of everything we own when each resource $i$ is priced at $y_i$. The constraint $A^\top y \ge c$ says the resources used by one unit of a product must be priced at no less than that product's profit. The dual then looks for the lowest total valuation that still satisfies that. The primal asks what to make; the dual asks what the ingredients behind the plan are worth. That second answer tells managers which resources are scarce and where to invest, and the dual can also verify that a primal solution is optimal.

### Writing the dual in three steps

1. Write the primal in standard form: identify the objective, variables, $A$ and $b$.
2. Apply the rules: maximize becomes minimize (and vice versa); variables become constraints and constraints become variables; $A$ becomes $A^\top$; $b$ and $c$ swap roles.
3. Write the dual explicitly.

For the diet problem, the primal is $\min c^\top x$ subject to $Ax \ge b$, $x \ge 0$, where $x$ is the food quantities, $c$ the food costs, $A$ the nutrient content of each food and $b$ the minimum nutrient needs. Its dual is $\max b^\top y$ subject to $A^\top y \le c$, $y \ge 0$, where $y$ is the price of each nutrient and the constraint says a nutrient mix cannot be priced above what food delivers it for. The direction of the inequalities depends on the primal form, so derive the dual from the template rather than from a remembered pattern.

### Running example: the dual of Himalayan Orchards

From Week 2: $\max Z = x_1 + 2x_2$ subject to $3x_1 + 2x_2 \le 12$ (labour), $x_1 + 2.3x_2 \le 6.9$ (machine), $x_1 + 1.4x_2 \le 4.9$ (material), $x \ge 0$. So $c = (1, 2)$, $b = (12, 6.9, 4.9)$, and the rows of $A$ are $(3, 2)$, $(1, 2.3)$, $(1, 1.4)$. The dual has three variables $y_1, y_2, y_3$ (one price per resource) and two constraints (one per product):

$$\min\; 12y_1 + 6.9y_2 + 4.9y_3 \quad \text{s.t.}\quad 3y_1 + y_2 + y_3 \ge 1,\quad 2y_1 + 2.3y_2 + 1.4y_3 \ge 2,\quad y \ge 0.$$

The first constraint says the resources in one bottle of juice must be priced at least ₹1; the second says the resources in one can of apples must be priced at least ₹2. We solve it in Part 3. First, what does a dual variable mean in practice?

## Part 2: Shadow prices

Each dual variable $y_i$ measures the increase in maximum profit if one more unit of resource $i$ became available. This is the shadow price, the economic value of a scarce resource at the margin.

The garment manufacturer example makes this measurable by solving twice. Two shirt styles use cotton, dacron and linen thread. Style I uses 200 g, 300 g and 300 g and earns ₹19.50; Style II uses 200 g, 200 g and 100 g and earns ₹15.90. Inventory is 24 kg of cotton, 26 kg of dacron and 22 kg of linen. With 24 kg of cotton, the course reports a maximum profit of ₹10,000. Add one kilogram (25 kg), change nothing else, and the maximum becomes ₹10,012. So the shadow price of cotton is $y_1 = 12$ per kg. (The profit totals are quoted from the course; what matters is the method of re-solving.) This value holds only while the same production pattern stays optimal, that is, for small changes in the resource.

The decision rule: buy more cotton only if the supplier's price per kilogram is below ₹12. At a lower price each extra kilogram adds more profit than it costs; above ₹12 buying reduces profit.

Shadow prices connect to slack. Slack is available minus used. A resource with zero slack is binding and is limiting production, so more of it helps. A resource with positive slack is not limiting, so more of it adds nothing.

| Resource status | Slack $s_i$ | Shadow price $y_i$ | Action |
| --- | --- | --- | --- |
| Scarce (binding) | 0 | Positive | Buy more if its price is below $y_i$ |
| Abundant | Positive | 0 | Extra units add nothing |

This pairing is not a coincidence, and the next part states it as a theorem.

## Part 3: Strong duality and complementary slackness

### Strong duality

If the primal and dual both have feasible optimal solutions, then

$$c^\top x^* = b^\top y^*,$$

where $x^*$ and $y^*$ are the optimal primal and dual solutions. In words, the maximum profit equals the total value of all resources at their shadow prices. The primal decides what to produce, the dual values each resource, and both reach the same objective value.

### Complementary slackness

For every resource $i$,

$$y_i\, s_i = 0,$$

where $s_i$ is its slack. A resource cannot have both unused capacity and a positive price. Either it is fully used and may carry a positive price, or it has capacity to spare and its price is zero. A manager uses this to rank investments: spend on the scarce resources first.

### Check with Himalayan Orchards

The final tableau of Week 2 had $s_1 = 2.19$, $s_2 = s_3 = 0$, and $Z$-row entries 0, 0.67, 0.33 under $s_1, s_2, s_3$. These entries are the shadow prices: $y = (0,\ 0.67,\ 0.33)$. Confirm against the dual:

1. Labour has slack 2.19, so complementary slackness forces $y_1 = 0$.
2. Both products are produced, so both dual constraints hold with equality. With $y_1 = 0$: $y_2 + y_3 = 1$ and $2.3y_2 + 1.4y_3 = 2$.
3. Substitute $y_3 = 1 - y_2$: $2.3y_2 + 1.4 - 1.4y_2 = 2$, so $0.9y_2 = 0.6$, $y_2 = 0.667$, $y_3 = 0.333$.
4. Dual objective: $12(0) + 6.9(0.667) + 4.9(0.333) = 4.6 + 1.633 = 6.233$.

This equals the primal maximum $Z \approx 6.23$, as strong duality says. Reading the prices: one more hour of machine time is worth ₹0.667, one more unit of material ₹0.333, and extra labour nothing.

These prices also explain the Week 2 what-if results. Material falling from 4.9 to 4.2 is a drop of 0.7 units, predicted to cost $0.7 \times 0.333 = 0.233$, so profit falls from 6.233 to 6.0, which is exactly the value found by re-solving. Labour rising from 12 to 14 has price 0, so profit does not move. Shadow prices are local: they hold while the same set of binding constraints stays optimal, and change when the optimum moves to another corner.

Shadow prices value resources. We still need a way to judge products, especially ones that are not in the plan.

## Part 4: Reduced cost

A soda manufacturer has an optimal plan that excludes Premium Soda, even though demand for it is rising. The optimization report explains why through the reduced cost.

Every unit of a product uses labour, machine time and materials that the current plan already uses well, so giving them to a new product has an opportunity cost. With $a_j$ the column of $A$ holding the resources one unit of product $j$ uses, the resource valuation is

$$y^\top a_j,$$

the total shadow-price value of everything one unit of product $j$ consumes. A product must at least pay for that. The reduced cost is

$$\bar c_j = c_j - y^\top a_j,$$

where $c_j$ is the unit profit of product $j$. The bar marks that this differs from the original profit: it measures how competitive the product is against the current optimum.

After solving, each product is basic (produced, quantity above zero) or non-basic (excluded, quantity zero). Basic products exactly pay for their resources, so $\bar c_j = 0$; non-basic products report a reduced cost that shows the gap.

Premium Soda: profit $c_j = 20$, resources valued at $y^\top a_j = 24$, so $\bar c_j = 20 - 24 = -4$. Producing it would lower total profit. It enters the plan only when its unit profit reaches at least ₹24, through a higher price, lower manufacturing cost, better process efficiency or cheaper raw materials.

An illustration on Himalayan Orchards (the product is made up for the example): a new product that uses 1 labour hour, 1 machine hour and 1 unit of material has resource valuation $0 + 0.667 + 0.333 = 1.0$. If its profit is ₹0.80 then $\bar c_j = -0.20$ and it stays out; at ₹1.20 it would be worth adding.

Shadow prices judge resources; reduced costs judge products. Together they give a complete economic reading of an optimal plan, without re-solving. But prices and profits move over time, so the last question is how far they can move.

## Part 5: Post-optimality and sensitivity

A week later, Premium Soda's price has risen, labour availability has improved and material costs have fallen. Must the whole model be solved again? Post-optimality analysis (post means after) examines changes after the optimum is found, and asks whether the current plan is still the best, saving computation and time. Its most common form is sensitivity analysis: how responsive the optimum is to a change in a parameter, which is any number that defines the problem, such as a unit profit or a right-hand side. It does not ask whether a change happens but how much change the plan can absorb before it stops being optimal.

```mermaid
flowchart LR
  S["Solved optimum"] --> P["Change one parameter"]
  P --> R{"Still inside the allowed range?"}
  R -->|"yes"| K["Keep the plan"]
  R -->|"no"| V["Re-optimize"]
```

For an objective coefficient, the allowed interval is the range of optimality. Geometrically, a profit coefficient sets the slope of the profit line. Changing it rotates the line, and the same corner keeps winning until the line has rotated past a neighbouring corner. In the soda example, Regular Soda earns ₹20. At ₹22 or ₹24 the plan is unchanged; at ₹26 the line has rotated out of range, a different corner wins and the model must be solved again.

Compute one for Himalayan Orchards. The current optimum is where the machine line $x_1 + 2.3x_2 = 6.9$ and the material line $x_1 + 1.4x_2 = 4.9$ meet. With objective $c_1x_1 + 2x_2$, this corner stays optimal while the objective's direction $(c_1, 2)$ lies between the directions of the two constraints, which means $\dfrac{1}{2.3} \le \dfrac{c_1}{2} \le \dfrac{1}{1.4}$, so $0.87 \le c_1 \le 1.43$. Juice profit moving from ₹1 to ₹1.2 changes only the value of $Z$. At ₹1.5, outside the range, Week 2 found that the optimum moves to $(3.18, 1.23)$ with $Z \approx 7.23$.

| Technique | Question it answers |
| --- | --- |
| Shadow price | What is one more unit of this resource worth? |
| Reduced cost | How much must a left-out product improve to enter the plan? |
| Range of optimality | How far can a profit move before we must re-solve? |

## How the pieces connect

```mermaid
flowchart TD
  A["Primal LP: what to produce"] --> B["Dual LP: what resources are worth"]
  B --> C["Shadow prices y"]
  C --> D["Strong duality: profit = resource value"]
  C --> E["Complementary slackness: idle means price zero"]
  C --> F["Reduced cost: judge products not in the plan"]
  F --> G["Range of optimality: when to re-solve"]
```

The dual turns a production plan into a price list. Strong duality ties the two together, complementary slackness says which prices can be nonzero, reduced costs use the prices to judge products, and ranges say when the whole picture needs recomputing. From Week 4 on, problems lose linearity, and the first tool is calculus on a function with no constraints.

## Common mistakes

- Using memorized inequality directions for the dual instead of deriving them from the primal form.
- Treating a shadow price as valid for any size of change; it holds only while the same corner stays optimal.
- Expecting a positive shadow price on a resource with leftover slack.
- Confusing shadow prices (resources) with reduced costs (products).
- Re-solving the model for every small profit change instead of checking the range of optimality.
- Buying a resource at a price above its shadow price.

## Quick recall

**Q:** Dual of $\max c^\top x$, $Ax \le b$, $x \ge 0$? **A:** $\min b^\top y$, $A^\top y \ge c$, $y \ge 0$.
**Q:** What is a shadow price? **A:** The increase in optimal objective per extra unit of resource $i$.
**Q:** Strong duality in words? **A:** Maximum primal profit equals total resource value at the optimal dual prices.
**Q:** Complementary slackness? **A:** $y_i s_i = 0$; no resource is both left over and positively priced.
**Q:** Reduced cost formula? **A:** $\bar c_j = c_j - y^\top a_j$.
**Q:** Premium Soda, profit 20, resources worth 24? **A:** $\bar c_j = -4$; it needs ₹4 more to enter the plan.
**Q:** Positive slack implies what shadow price? **A:** Zero; the resource is not scarce.
**Q:** When do you re-solve after a profit change? **A:** Only when the coefficient leaves its range of optimality.

## One-line summary

Duality turns an LP production plan into a price list for scarce inputs: shadow prices and reduced costs say where to spend next, and sensitivity ranges say when the current corner answer still holds.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S.H.A.D.O.W.** (Duality & Sensitivity)
- **S**trong duality: $c^\top x^* = b^\top y^*$ (max profit = total resource value)
- **H**orizontal-to-vertical: transpose $A \to A^\top$, swap $b \leftrightarrow c$, flip $\max \leftrightarrow \min$
- **A**llowable range: interval where the current corner stays optimal
- **D**ual variable $y_i$: marginal worth of one extra unit of resource $i$
- **O**nly buy if: unit cost $<$ shadow price $y_i$
- **W**asted slack: $y_i s_i = 0$ (idle resource means $y_i = 0$)

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **$y_i s_i = 0$** | Complementary Slackness | A resource **cannot** be both leftover ($s_i > 0$) and valuable ($y_i > 0$) |
| **$\bar c_j = c_j - y^\top a_j$** | Reduced Cost (Product Gap) | **Shadow prices** judge *resources*; **reduced costs** judge *products* |
| **P.R.I.M.A.L.** | **P**roduction quantities ($x$) | **D.U.A.L.** = **D**ual **U**nit **A**sset **L**evels ($y$) |
