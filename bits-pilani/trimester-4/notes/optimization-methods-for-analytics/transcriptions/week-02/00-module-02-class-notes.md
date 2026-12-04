# Module 2: Linear Programming & Simplex Method

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Six topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** Linear programming and its standard form — Lesson 1
  - **1.** Fundamentals of linear programming
  - **2.** Standard form representation of LP problems
- **Part B.** The graphical method — Lesson 2
  - **3.** Feasible region and constraint analysis
  - **4.** Graphical determination of optimal solutions
- **Part C.** The Simplex Method — Lesson 3
  - **5.** Logic and mechanics of the Simplex algorithm
  - **6.** Solving LP problems using the Simplex Method

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
This module introduces Linear Programming as one of the most widely used optimisation techniques for
resource allocation and decision-making: how LP models are formulated with objective functions and
constraints in standard form, how two-variable problems are solved graphically through feasible regions and
corner points, and how the Simplex Method extends the same logic to larger problems.
It closes with sensitivity analysis — how changes in constraints affect the optimal solution and what that means
for decision robustness. One thread runs through all six topics: the optimum is always found at a corner of the
feasible region, whether you find it by drawing or by algebra.

### Learning objectives
By the end of this module, you will be able to:
1. Formulate real-world decision problems as linear programming models using objective functions and linear constraints.
2. Convert optimisation problems into standard form suitable for analytical and computational solution methods.
3. Apply graphical techniques to identify feasible regions and determine optimal solutions for two-variable LP problems.
4. Explain and implement the Simplex Method to solve linear programming problems.
5. Analyse the effects of changes in constraints on optimal solutions and interpret the managerial implications of sensitivity analysis.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Fundamentals of linear programming | 1 · Components | LO 1 |
| 2 | Standard form representation | 1 · Components | LO 1, 2 |
| 3 | Feasible region and constraint analysis | 2 · Graphical solution | LO 1, 3 |
| 4 | Graphical determination of optimal solutions | 2 · Graphical solution | LO 3 |
| 5 | Logic and mechanics of the Simplex algorithm | 3 · Simplex foundations | LO 2, 4 |
| 6 | Solving with the Simplex Method and sensitivity Optimization Methods for Analytics \| Class Notes                                                                     03 | 3 · Simplex foundations | LO 4, 5 |

## Fundamentals of Linear Programming

### Part A: Linear Programming and Its Standard Form — Lesson 1
*Topic 1 of 6 · Serves learning objective 1*

### The excursion at a glance
Four hundred students need transport for a school excursion. The transport company offers two bus types with
different seating capacities and rental costs, and only nine drivers are available, so not every bus can be used.
More large buses or more small? Which option minimises total cost while every student gets a seat? Trying every
combination by hand would be slow and unreliable.

### What linear programming is
Linear Programming, or LP, is one of the most widely used optimisation techniques in decision science. It
identifies the best possible decision when resources are limited: a single objective such as minimising cost or
maximising profit, satisfied under a set of operational constraints. The relationships between the variables are
assumed to be linear, which keeps the problem mathematically tractable.

### The building blocks, carried over from Module 1
Every LP model has the same components. Decision variables represent the choices available; the objective
function defines the goal; constraints capture the limits imposed by resources or operating rules; parameters
supply the numbers; the feasible region contains every solution that satisfies the constraints; and optimisation
searches that region for the optimal solution.
> *THE SCHOOL EXCURSION — 400 STUDENTS, TWO BUS TYPES, NINE DRIVERS*
> *DECISION                                                     OBJECTIVE                                                     CONSTRAINTS*
How many of each bus?                                           Minimise total rental cost                                     What the plan must respect
x₁ large buses                                            each bus type contributes                                      seat at least 400 students
x₂ small buses                                            its cost × the number hired                                          at most 9 drivers
at most 10 large, 8 small
> *EVERY LINEAR PROGRAMME IS BUILT FROM THE SAME SIX BLOCKS*
Decision variables              Objective function                 Constraints                      Parameters                   Feasible region                Optimal solution
the choices                        the goal                       the limits                     the numbers                 every plan that fits                the best of those
Linear: every relationship between the variables is a straight-line one, which is what keeps the problem tractable
Used in production planning, transportation, workforce scheduling, investment, airlines, supply chains, healthcare
*Figure 1.1 The school bus problem in LP terms, and the six blocks every linear programme is built from.*

### The framework applied to the buses
The decision is how many large and how many small buses to hire. The objective is to minimise total rental cost.
The constraints are that the buses must seat all 400 students, the number hired cannot exceed what the company
has, and only nine drivers are available to operate them. Those constraints define the feasible set of
transportation plans.

### Why LP rather than intuition
LP's strength is that it evaluates numerous alternatives quickly and objectively, replacing trial and error with
quantitative analysis. The same technique runs airline scheduling, manufacturing, supply chains, finance and
healthcare, allocating scarce resources efficiently and improving the accuracy of planning.
Optimization Methods for Analytics | Class Notes                                                                                                                                                   04

## Standard Form Representation of Lp Problems
*Topic 2 of 6 · Serves Learning Objectives 1 and 2*

### Software cannot read a business statement
The objective — 400 students at the lowest cost — and the resources — ten large buses, eight small buses, nine
drivers — are known. But optimisation software cannot interpret plain language. Before the problem can be
solved, every decision and every operating rule has to be translated into a mathematical expression, in a fixed
order: variables, then objective, then constraints.

### Step 1: define the decision variables
There are only two decisions to make, and everything else in the model is expressed in terms of them. Formally, x₁
is the number of large buses and x₂ the number of small buses. These are the values the optimisation model will
determine.

### Step 2: define the objective function
The school wants to minimise transportation expense, so the objective is total rental cost. Each large bus
contributes its rental cost multiplied by the number hired, each small bus likewise, and the objective adds them: Z
= CLx₁ + CBx₂, to be minimised.
> *FROMBUSINESSRULESTOS TA NDARDFORM — THECOMPLETESCHOOLBUSMODEL*
STEP 1S TA NDARDFORM
Decision variables
Minimise Z = CLx₁ + CBx₂
x₁ = number of large buses
x₂ = number of small buses                                              subject to
50x₁ + 40x₂ ≥ 400               seating: 50 seats per large bus, 40 per small, 400 students
STEP 2
Objective function
x₁ + x₂ ≤ 9                  drivers: only nine available
Z = CLx₁ + CBx₂
CL, CB = rental cost per bus
x₁ ≤ 10, x₂ ≤ 8                availability: ten large and eight small buses to hire
STEP 3
Constraints                                                                              x₁, x₂ ≥ 0                  non-negativity: a negative bus is meaningless
every business rule becomes
an inequality (see right)
This is the input a solver reads — Excel Solver, LINGO, a Python library — because software cannot read a business statement
Objective + constraints + non-negativity = a complete mathematical representation of the decision
*Figure 2.1 Three steps from business rules to the complete standard-form model a solver can read.*

### Step 3: translate every business rule into a constraint
Seating: a large bus seats 50 and a small bus 40, so 50x₁ + 40x₂ ≥ 400. Drivers: x₁ + x₂ ≤ 9. Availability: x₁ ≤ 10 and
x₂ ≤ 8. Non-negativity: x₁, x₂ ≥ 0, to rule out meaningless negative values. Together these inequalities define every
feasible transportation plan.

### What the complete model is for
This standard form is the input required by optimisation algorithms and packages such as Excel Solver, LINGO or
Python optimisation libraries. Once formulated, the model determines the least-cost plan that satisfies every
constraint. A standard LP model always includes the non-negativity restrictions; without them the representation
is incomplete.
Optimization Methods for Analytics | Class Notes                                                                                                                                             05

## Feasible Region and Constraint Analysis

### Part B: The Graphical Method — Lesson 2
*Topic 3 of 6 · Serves learning objectives 1 and 3*

### Not every production plan is possible
A production manager decides daily how many units of Products A and B to make, but the factory has limited
labour hours and limited machine time. Even if more units mean more profit, the resources cannot be exceeded.
Before maximising profit, every plan that satisfies the constraints has to be identified — that collection is the
feasible region.

### From business rules to inequalities
Let x be units of Product A and y units of Product B. Product A takes 2 labour hours and 1 machine hour; Product
B takes 1 labour hour and 2 machine hours. With 100 labour hours and 80 machine hours available, the labour
constraint is 2x + y ≤ 100, the machine constraint is x + 2y ≤ 80, and non-negativity requires x, y ≥ 0.
> *THE FEASIBLE REGION FOR PRODUCTS A AND B — 100 LABOUR HOURS, 80 MACHINE HOURS*
CONSTRAINTANA LY SIS
substitute each plan into both constraints
Plan       A, B           Labour            Machine
> *1          20, 20         60 ≤ 100          60 ≤ 80*

### C (0, 40)                                labour 2x + y ≤ 100
40                                                                                        feasible
y = units of Product B
machine x + 2y ≤ 80
> *2          40, 20         100 ≤ 100         80 ≤ 80*
> *30               3                                                                        feasible · corner*
> *B (40, 20)                    3          10, 30         50 ≤ 100          70 ≤ 80*
> *20                          1                           2*
feasible
plan 4
FEASIBLE
> *REGION                                                              4          50, 20         120 > 100         90 > 80*
infeasible
> *O (0, 0)                                                            A (50, 0)*
a plan is feasible only if it satisfies every constraint
> *10        20            30            40            50              60*
x = units of Product A
*Figure 3.1 The feasible region drawn to scale, with the four candidate plans tested against both constraints.*

### Reading the region
Because both constraints use ≤, feasible solutions lie below each line, and non-negativity keeps them in the
quadrant where both variables are zero or positive. The shaded area contains every plan the factory can actually
implement; any point outside it breaks at least one constraint. The two lines intersect at (40, 20), where both
resources are fully used.

### Constraint analysis: testing a plan
Substitute the plan into every constraint. Plan 1, 20 of A and 20 of B, uses 60 labour and 60 machine hours —
feasible. Plan 2, 40 and 20, uses exactly 100 and 80 — feasible, and a corner point. Plan 3, 10 and 30, uses 50 and
70 — feasible. Plan 4, 50 and 20, needs 120 labour and 90 machine hours, exceeds both, and is infeasible.
Analysis like this eliminates impractical plans before profit is even considered.
Optimization Methods for Analytics | Class Notes                                                                                                                                              06

## Graphical Determination of Optimal Solutions
*Topic 4 of 6 · Serves Learning Objective 3*
Thousands of feasible plans — which one is best?
Feasibility alone does not guarantee maximum profit. The shaded region holds infinitely many feasible plans, and
evaluating each one is impossible. Linear programming supplies a shortcut: if an optimal solution exists, it will
always occur at one of the corner points of the feasible region. Only the corners need comparing.

### The Fundamental Theorem of Linear Programming
If an optimal solution exists for a linear programming problem, it occurs at one or more of the corner points —
also called extreme points — of the feasible region. Corner points form where two constraints intersect, or where
a constraint meets an axis. This is what makes the graphical method work, and what the Simplex Method later
exploits algebraically.
> *INFINITE LY MANYFEASIBLEPLANS , FOURCORNERPOINTS — ON LY THECORNERSNEEDCHECKING*
Corner       How it is obtained                                              Coordinates
O            the origin — no production of either product                    (0, 0)
C
A            labour line meets the x-axis: set y = 0, 2x = 100               (50, 0)
C            machine line meets the y-axis: set x = 0, 2y = 80               (0, 40)
B
B            both constraints at once: solve 2x + y = 100 and x + 2y = 80    (40, 20)
> *O                                                 A*
B (40, 20) gives the maximum profit of $2,600 — both resources fully used
corners: two constraints meet, or one meets an axis
Fundamental Theorem of LP: if an optimal solution exists, it occurs at one or more corner points of the feasible region
*Figure 4.1 The four corners of the production region, how each is obtained, and the theorem that says one of them must be optimal.*

### Finding the four corners
O is the origin, no production at all. A is where the labour line meets the x-axis: set y = 0 in 2x + y = 100, so x = 50,
giving (50, 0). C is where the machine line meets the y-axis: set x = 0 in x + 2y = 80, so y = 40, giving (0, 40). B, the
most important, is where both constraints hold at once — solve 2x + y = 100 and x + 2y = 80 together to get (40,
20).

### Evaluating the objective at each corner
With the corners identified, the objective function is computed at each and the values compared. Producing 40
units of A and 20 units of B gives the highest profit, $2,600, and uses both labour and machine capacity
completely. That corner is the optimal production plan.

### What the graphical method establishes
Rather than searching the whole region, the method reduces the problem to a handful of candidates. The corners
come from the intersections of the constraints; the best objective value among them is the optimum. The
principle — the optimum lies at a corner — is one of the most important in linear programming, and it carries over
unchanged to problems too large to draw.
Optimization Methods for Analytics | Class Notes                                                                                                                     07

## Logic and Mechanics of the Simplex Algorithm

### Part C: The Simplex Method — Lesson 3
*Topic 5 of 6 · Serves learning objectives 2 and 4*

### When graphs are no longer enough
The graphical method works only with two decision variables; add a third product and the feasible region can no
longer be drawn. Real problems carry many variables and many constraints. The Simplex Method replaces visual
search with an algebraic procedure that moves from one corner point to a better one until no improvement
remains, and it handles large problems efficiently.

### Himalayan Orchards
The firm chooses how much bottled juice (x₁, ₹1 profit per unit) and canned apples (x₂, ₹2) to produce,
maximising Z = x₁ + 2x₂. Labour allows 3x₁ + 2x₂ ≤ 12, machine time x₁ + 2.3x₂ ≤ 6.9, and material x₁ + 1.4x₂ ≤ 4.9,
with x₁, x₂ ≥ 0. This formulation is the algorithm's starting point.

### The logic of the algorithm
Start from an initial feasible solution. Identify the entering variable — the product to make more of to raise profit.
Determine the leaving variable so that no resource is exceeded. Swap them, which moves to a better feasible
solution. Repeat until no further improvement is possible, which guarantees the optimum has been reached.
> *HIMAL AYA NORCHARDS — THEMODEL , ITSSLACK VA RIABLES , ANDTHESIMPLEX LO OP*
> *THE LP MODEL S TA NDARDFORMWITHSLACK VA RIABLES*
max Z = x₁ + 2x₂                                                                           every ≤ becomes = by adding the unused amount
x₁ bottled juice (₹1 profit) · x₂ canned apples (₹2 profit)
3x₁ + 2x₂ + s₁ = 12                    s₁ = unused labour hours
> *LABOUR                    3x₁ + 2x₂ ≤ 12*
x₁ + 2.3x₂ + s₂ = 6.9                  s₂ = unused machine hours
> *M AC H I N E              x₁ + 2.3x₂ ≤ 6.9*
M AT E R I A L            x₁ + 1.4x₂ ≤ 4.9                                                            x₁ + 1.4x₂ + s₃ = 4.9                   s₃ = unused material
x₁, x₂ ≥ 0                                                                     Z − x₁ − 2x₂ = 0                     objective row of the tableau
nothing produced at the start → s₁ = 12, s₂ = 6.9, s₃ = 4.9: the slacks are the first basis
THESIMPLEX LO OP
> *START                                  ENTERING                    LEAVING                                       PIVOT                                      REPEAT*
initial feasible                         most negative              minimum ratio                               normalise row,                             until no negative
solution                           objective coefficient      RHS ÷ pivot column                           clear the column                            coefficient remains
*Figure 5.1 The Himalayan Orchards model, its conversion to standard form with slack variables, and the loop the algorithm runs.*

### Slack variables: turning ≤ into =
The Simplex Method needs every constraint as an equality. A slack variable is the unused portion of a resource: if
12 labour hours are available and 10 are used, s₁ = 2. One slack is added to each ≤ constraint, so 3x₁ + 2x₂ + s₁ =
12, x₁ + 2.3x₂ + s₂ = 6.9 and x₁ + 1.4x₂ + s₃ = 4.9.

### Why the slacks form the first basis
When nothing is produced every resource is unused, so the slacks equal the available amounts and become the
initial basic variables. As production rises they fall; at the optimum a slack of zero means that resource is fully
consumed, while a positive slack means capacity to spare.
Optimization Methods for Analytics | Class Notes                                                                                                                                                   08

## Logic and Mechanics of the Simplex Algorithm

### The initial tableau
The tableau organises every coefficient into rows for the constraints — labour with s₁, machine with s₂, material
with s₃ — a right-hand-side column of resource limits (12, 6.9, 4.9), and an objective row at the bottom for Z = x₁ +
2x₂. It represents the starting basic feasible solution: all production zero, all resources unused, Z = 0.

### Choosing the entering and leaving variables
Inspect the objective row: −2 is the most negative coefficient, so x₂ enters — more canned apples raise profit.
Then run the minimum ratio test, dividing each RHS by its positive coefficient in the pivot column: 12/2 = 6,
6.9/2.3 = 3, 4.9/1.4 = 3.5. The smallest, 3, is the second row, so s₂ leaves and the pivot element is 2.3.
> *THREE TA BLEAUXFROMS TA RT TOOPTIMUM — ENTERINGCOLUMNBOXE D, PIV OT ROWSHADED*
INITIAL — nothing produced, Z = 0                                                                  AFTER PIVOT 1 — x₂ = 3, Z = 6
Basis           x₁            x₂           s₁             s₂              s₃     RHS               Basis           x₁            x₂          s₁             s₂            s₃         RHS
> *s₁ 32100 12 s₁ 2.1304 01 -0.8696 0 6.0*
> *s₂ 1 2.3 010 6.9 x₂ 0.4348 10 0.4348 0 3.0*
> *s₃ 1 1.4 001 4.9 s₃ 0.3913 00 -0.6087 1 0.7*
> *Z -1 -2 0000Z -0.1304 00 0.8696 0 6.0*
x₂ enters (−2 most negative) · ratios 6.00, 3.00, 3.50 → s₂ leaves · pivot 2.3                     x₁ still negative (−0.1304) → not optimal · ratios 2.816, 6.900, 1.789 → s₃ leaves · pivot 0.3913
FINAL — no negative objective coefficient
Basis           x₁            x₂           s₁             s₂              s₃     RHS
THE OPTIMAL PLAN
> *s₁            0               0           1            2.44           -5.44    2.19*
x₁ ≈ 1.79 bottled juice · x₂ ≈ 2.22 canned apples
> *x₂            0               1           0            1.11           -1.11    2.22*
maximum profit Z ≈ ₹6.23
> *x₁            1               0           0           -1.56            2.56    1.79*
s₁ = 2.19 → labour left over · s₂ = s₃ = 0 → machine and
> *Z             0               0           0            0.67            0.33    6.23               material fully consumed (binding constraints)*
READINGA TA BLEAU
rows are constraints, the last row is the objective; the basis column names which variables are currently non-zero; RHS holds their values;
a negative coefficient in the Z row means profit can still rise by bringing that variable in — the algorithm stops when none is left.
*Figure 5.2 The three tableaux: entering column boxed, pivot row shaded, pivot element in red, and the optimum read from the final RHS.*

### The pivot operation
Divide the pivot row by the pivot element so that the entering variable's coefficient becomes one, then use row
operations to clear every other value in that column. The column becomes an identity column, x₂ is now basic and
s₂ has left. The second tableau shows x₂ = 3 with Z risen from 0 to 6.

### A second iteration
The x₁ coefficient in the objective row is still −0.1304, so the solution is not yet optimal and x₁ enters. The ratio
test gives 2.816, 6.900 and 1.789; the smallest is the third row, so s₃ leaves and the pivot element is 0.3913.
Normalising and eliminating produces the third tableau.

### Reading the final tableau
No negative coefficient remains in the objective row, so the algorithm stops. Himalayan Orchards should produce
about 1.79 units of bottled juice and 2.22 of canned apples for a maximum profit of roughly ₹6.23. The slacks
show machine time and material fully used, while labour has 2.19 hours of unused capacity.
Optimization Methods for Analytics | Class Notes                                                                                                                                                              09

## Solving Lp Problems Using the Simplex Method
*Topic 6 of 6 · Serves Learning Objectives 4 and 5*

### The tableau is only the beginning
Constructing the tableau sets the problem up; the real objective is the optimal production plan and what it means
for management. The final tableau reports how much of each product to make and how efficiently labour,
machine time and material are used — and managers rarely stop at a single answer.

### Executing the algorithm
At each iteration the algorithm picks the entering variable offering the greatest improvement, applies the
minimum ratio test to find which basic variable must leave to stay feasible, and pivots to a new tableau. It
continues until every objective-row coefficient satisfies the optimality condition, which means maximum profit has
been reached.
What if business conditions change?
What if the profit on bottled juice rises from ₹1 to ₹1.5 a unit? What if labour rises from 12 to 14 hours, or raw
material falls from 4.9 to 4.2 units? Does the optimal mix change, which resource matters most to profit, and is
the current solution still optimal? Sensitivity analysis answers these without rebuilding the whole model.
> *WH AT IFCONDITIONSCHANGE ? THREE PA RAMETERSHIFTSANDWHEREEACHONELANDS*
PROFIT OF BOT TLED JUICE

### max Z = x₁ + 2x₂ → max Z = 1.5x₁ + 2x₂
₹1 → ₹1.5 per unit                                      objective row only      juice becomes more attractive — the optimal mix may change
L ABOUR AVAIL ABLE
3x₁ + 2x₂ + s₁ = 12 → = 14
12 → 14 hours
constraint relaxed      feasible region expands — more plans possible, higher profit reachable
RAW M ATERI AL AVAIL ABLE
x₁ + 1.4x₂ + s₃ = 4.9 → = 4.2
4.9 → 4.2 units
constraint tightened     feasible region contracts — fewer plans possible
THEUPD AT EDINITIAL TA BLEAU
RHS of row 1 becomes 14, RHS of row 3 becomes 4.2, and the Z-row coefficient of x₁ becomes −1.5 — then the algorithm reruns from this new start.
*Figure 6.1 Three parameter changes, where each one enters the model, and its effect on the feasible region and the mix.*

### Where each change lands in the model
The profit increase alters only the objective function, from Z = x₁ + 2x₂ to Z = 1.5x₁ + 2x₂, making juice more
attractive and possibly changing the mix. Extra labour relaxes the first constraint to 14, expanding the feasible
region. Less material tightens the third to 4.2, contracting it. The initial tableau is rebuilt with these values and the
algorithm rerun.

### Managerial implications
A relaxed constraint opens production combinations that were impossible before and can raise profit; a tightened
one removes them. Binding constraints — those with zero slack — decide whether extra resources improve
performance at all. Evaluating scenarios before acting reduces uncertainty and allocates resources more
effectively.

### Sensitivity analysis extends the Simplex Method
An optimal solution is not the end of the process. Profits, resources and capacity change constantly, and
sensitivity analysis shows how those changes move the feasible region, the mix and the maximum profit without
altering the model's structure — supporting robust, adaptive, evidence-based decisions.
Optimization Methods for Analytics | Class Notes                                                                                                                   10

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *MODULE2ONONE PA GE — FROMABUSINESSRULETOANOPTIMALCORNER*
LINEAR PROGRAMMING
allocate limited resources to one objective, under linear constraints
PA RT A · LPANDITSS TA NDARDFORM
> *TOPIC 1                                                                                            TOPIC 2*
Fundamentals of LP                                                                                 Standard form
six blocks: variables, objective, constraints,                                                     x₁ large, x₂ small · min Z = CLx₁ + CBx₂
parameters, feasible region, optimum                                                               50x₁ + 40x₂ ≥ 400 · x₁ + x₂ ≤ 9 · x₁ ≤ 10 · x₂ ≤ 8
school bus: 400 students, 9 drivers                                                                the form a solver can read
PA RT B · THEGRAPHICALMETHOD
> *TOPIC 3                                                                                            TOPIC 4*
Feasible region                                                                                    Corner points
2x + y ≤ 100 · x + 2y ≤ 80 · x, y ≥ 0                                                              fundamental theorem: the optimum is a corner
every plan that satisfies all constraints                                                          O (0,0) · A (50,0) · B (40,20) · C (0,40)
plan (50, 20) breaks both → infeasible                                                             B: $2,600, both resources fully used
PA RT C · THESIMPLEXMETHOD
> *TOPIC 5                                                                                            TOPIC 6*
Logic and mechanics                                                                                Solving and sensitivity
graphs stop at two variables; simplex is algebraic                                                 iterate until no negative coefficient remains
slack sᵢ = unused resource; ≤ becomes =                                                            profit ₹1 → ₹1.5 changes only the Z row
entering: most negative Z coefficient                                                              labour 12 → 14 relaxes; material 4.9 → 4.2 tightens
leaving: minimum ratio test · then pivot                                                           binding constraints decide whether more helps
Himalayan Orchards: x₁ ≈ 1.79, x₂ ≈ 2.22, Z ≈ 6.23                                                 evaluate scenarios without rebuilding the model
> *THREETHREADSTH AT RUNTHROUGHALLSIXTOPICS*
FEASIBLE FIRST, THEN OPTIMAL
Constraints draw the region; the objective is only ever evaluated inside it. A plan that breaks one rule is out,
however profitable it looks.
THE ANSWER IS AT A CORNER
Graphically you compare the corners; algebraically the simplex walks from corner to corner, improving each step. Both
rest on the same theorem.
A SLACK OF ZERO IS A SIGNAL
Zero slack means a binding resource — the one worth buying more of. Positive slack means capacity to spare.
Sensitivity analysis starts there.
Optimization Methods for Analytics | Class Notes                                                                                                                    11

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Linear programming (LP) | An optimisation technique with one objective and constraints that are all linear in the decision variables | 1 |
| Standard form | The complete mathematical representation — objective, constraints and non-negativity — that a solver can read | 2 |
| Non-negativity constraint | x ≥ 0 for every decision variable, ruling out meaningless negative quantities | 2 |
| Feasible region | The set of all combinations of the variables that satisfy every constraint simultaneously | 3 |
| Corner (extreme) point | A vertex of the feasible region, formed where two constraints intersect or one meets an axis | 4 |
| Fundamental Theorem of LP | If an optimal solution exists, it occurs at one or more corner points of the feasible region | 4 |
| Graphical method | Solving a two-variable LP by drawing the feasible region and evaluating the objective at each corner | 4 |
| Simplex Method | An algebraic algorithm that moves corner to corner, improving the objective, until no improvement remains | 5 |
| Slack variable | The unused portion of a resource, added to a ≤ constraint to turn it into an equality | 5 |
| Simplex tableau | The table organising all coefficients, slack variables, RHS values and the objective row for the algorithm | 5 |
| Basic variable | A variable currently in the basis, with a non-zero value read from the RHS column | 5 |
| Entering variable | The variable with the most negative objective-row coefficient, brought into the basis to raise profit | 5 |
| Leaving variable | The basic variable removed from the basis, chosen by the minimum ratio test | 5 |
| Minimum ratio test | RHS ÷ positive pivot-column coefficient; the smallest ratio identifies the leaving row | 5 |
| Pivot element / operation | The coefficient where entering column meets leaving row; normalise its row to 1, clear the column | 5 |
| Optimality condition | No negative coefficient remains in the objective row, so the objective cannot be improved | 5, 6 |
| Binding constraint | A constraint with zero slack at the optimum — its resource is fully consumed | 5, 6 |
| Sensitivity analysis | Evaluating how changes in objective coefficients or resource limits affect the optimal solution | 6 |
| Optimization Methods for Analytics \| Class Notes | 12 | 12 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Write the seating and driver constraints for the school bus problem.
> 50x₁ + 40x₂ ≥ 400 for seating, and x₁ + x₂ ≤ 9 for drivers, where x₁ is large buses and x₂ small. Availability adds x₁ ≤ 10, x₂ ≤
> 8; non-negativity adds x₁, x₂ ≥ 0. Topic 2
**Q2.** Why does a standard LP model always include non-negativity restrictions?
> Because negative quantities are meaningless — you cannot hire −2 buses. Without them the representation of the business
> problem is incomplete. Topic 2
**Q3.** Is a plan of 50 units of A and 20 of B feasible under 2x + y ≤ 100 and x + 2y ≤ 80?
> No. It needs 120 labour hours and 90 machine hours, exceeding both limits. Violating even one constraint makes a plan
> infeasible. Topic 3
**Q4.** The feasible region has infinitely many points. Why do you only evaluate four of them?
> The Fundamental Theorem of LP: if an optimum exists it is at a corner point. Corners O (0,0), A (50,0), C (0,40) and B
> (40,20); B gives the maximum profit of $2,600. Topic 4
**Q5.** Labour allows 3x₁ + 2x₂ ≤ 12. Write it in the form the Simplex Method needs, and say what the new variable
> means.
> 3x₁ + 2x₂ + s₁ = 12, where s₁ is the unused labour hours — the slack. When nothing is produced, s₁ = 12. Topic 5
**Q6.** In the initial tableau the objective row reads −1, −2. Which variable enters, and how is the leaving variable
> found?
> x₂ enters (−2 is most negative). The minimum ratio test — 12/2 = 6, 6.9/2.3 = 3, 4.9/1.4 = 3.5 — picks the smallest, so s₂
> leaves and the pivot element is 2.3. Topic 5
**Q7.** How do you know the Simplex Method has finished, and what did Himalayan Orchards' final tableau say?
> No negative coefficient remains in the objective row. Produce about 1.79 units of juice and 2.22 of canned apples for
> roughly ₹6.23; machine and material fully used, labour with 2.19 hours spare. Topic 5
**Q8.** Labour rises from 12 to 14 hours and material falls from 4.9 to 4.2. What happens to the feasible region in
> each case?
> It expands when labour is relaxed — more plans become possible — and contracts when material is tightened. The profit
> change to ₹1.5 touches only the objective row. Topic 6
**Q9.** Which resource would you buy more of first, and how does the final tableau tell you?
> A binding one — machine time or material, whose slack is zero. Labour still has 2.19 hours unused, so more labour would
> not raise profit on its own. Topics 5 and 6
> Optimization Methods for Analytics | Class Notes                                                                                    13
