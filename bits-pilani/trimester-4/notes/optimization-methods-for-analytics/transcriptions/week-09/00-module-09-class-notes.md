# Module 9: Reduced Gradient Methods

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Six topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** Fundamentals of Reduced Gradient Methods · Lesson 1
  - **1.** Reduced gradient method: concepts and mechanics
  - **2.** Variable partitioning and reduced gradients
- **Part B.** Algorithm development · Lesson 2
  - **3.** The reduced gradient algorithm
  - **4.** Maintaining feasibility during iterations
- **Part C.** Reduced Gradient Methods · Lesson 3
  - **5.** Convergence analysis and computational performance
  - **6.** Case study: combining steel price forecasts with GRG

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
This module focuses on Reduced Gradient Methods, which exploit problem structure to solve constrained optimisation problems efficiently by
reducing the dimensionality of the search space. It covers basic and nonbasic variables, reduced gradients, feasible search directions and
variable partitioning.
Module 8 handled constraints by projecting an infeasible step back into the region. This module uses the constraints instead. Lesson 1 shows
how equality constraints determine some variables from others, so a problem can be searched over its true degrees of freedom, and defines
the reduced gradient that measures improvement along feasible changes. Lesson 2 builds the full algorithm, from the basis matrix and the
implicit function theorem to the line search, the re-solving of the basic variables and the change of basis at a bound. Lesson 3 judges
convergence and computational cost, then follows a published case in which a generalised reduced gradient method weights two steel price
forecasts. Partition the variables, compute the reduced gradient, and move only through feasible improvements.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the theoretical foundations of Reduced Gradient Methods.
2. Compute reduced gradients for constrained optimisation problems.
3. Apply reduced gradient algorithms to nonlinear optimisation models.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Why constraints reduce the search; basic and nonbasic variables; the reduced gradient as an idea | 1 · Fundamentals | LO 1 |
| 2 | Partitioning two linked variables; the steel forecast weights; direct and indirect effects | 1 · Fundamentals | LO 1, LO 2 |
| 3 | The basis matrix B; dy by dx equals minus B inverse N; the reduced gradient; the full algorithm | 2 · Algorithm development | LO 2, LO 3 |
| 4 | Feasible start; bounded steps; re-solving the basic variables; changing the basis at a bound | 2 · Algorithm development | LO 3 |
| 5 | Stopping evidence and tolerances; what computational effort really counts | 3 · Reduced Gradient Methods | LO 3 |
| 6 | Steel price forecasts combined by GRG; the results; what the evidence supports Optimization Methods for Analytics \| Class Notes                                                                                                   03 | 3 · Reduced Gradient Methods | LO 3 |

## Concepts and Mechanics

### Part A: Lesson 1
Reduced Gradient Method: Concepts and Mechanics
*Topic 1 of 6 · Serves learning objective 1*

### A forecasting problem that is really a constrained one
A firm that depends heavily on steel has one price forecast from an ARIMA-TF model and another from an ANN. The two models can carry
different information, so a combination is useful, and the practical question is how much weight to give each. In the restricted model the
weights cannot be negative and must add up to one, and the firm wants to minimise a forecast-error measure such as MAPE. The task is
therefore a constrained optimisation problem rather than only a forecasting exercise, and it is the running example for the whole module.

### From constraints to a reduced search
Begin with a general nonlinear problem: optimise f of X subject to equality constraints g i of X equal to zero, for i from 1 to m, and bounds l i at
most X i at most u i. The equality constraints create relationships among the decision variables, so some variables can be determined from the
others.
The variables selected to satisfy the binding equalities are basic variables. The rest are nonbasic variables, and they provide the
independent degrees of freedom for the search. Instead of treating every variable as independently adjustable, the method searches over
fewer variables: the effective dimension of the problem is reduced, and the search runs in a reduced space.
> *THE GENERAL PROBLEM AND THE PARTITION IT ALLOWS*
optimise f(X) subject to gi(X) = 0, i = 1, …, m and li ≤ Xi ≤ ui, i = 1, …, n
> *BASIC VARIABLES                                                                   NONBASIC VARIABLES*
Answer to the constraints                                                         Carry the search
Selected to satisfy the binding equalities, so they are determined by             The independent degrees of freedom; the algorithm searches over
the other variables                                                               these alone
The central idea reduce the search while respecting the constraints: fewer independent variables, a reduced space, and a reduced gradient that measures
improvement along feasible moves
*Figure 1.1 How equality constraints let the variables be partitioned, so the search runs over the true degrees of freedom.*

### The reduced gradient, conceptually
The full gradient says how the objective changes with respect to all variables. In a constrained problem, changing a nonbasic variable forces
the basic variables to respond so that the equalities still hold. The reduced gradient accounts for both effects: the direct objective effect of the
nonbasic change and the effect transmitted through the basic variables. It therefore describes improvement along a feasible change rather
than along the unrestricted gradient, and a search direction can be chosen in the reduced space. The method is useful for multivariable
nonlinear optimisation precisely because it respects the constraints while it searches.
Optimization Methods for Analytics | Class Notes                                                                                                              04

## Variable Partitioning

### 2      Variable Partitioning and Reduced Gradients
*Topic 2 of 6 · Serves Learning Objectives 1 and 2*

### Two variables, one degree of freedom
Take the simplest case: minimise f of x and y subject to g of x and y equal to zero. Two variables linked by one equality do not have two
independent degrees of freedom; changing one may require the other to change. So x is treated as nonbasic, providing the independent
movement, and y as basic, adjusted so the equality stays satisfied. y becomes a function of x, the search stays inside the feasible set, and the
effective dimension falls. Variable partitioning is the structural foundation of the reduced-gradient calculation.

### The steel forecast weights
With weights w1 for ARIMA-TF and w2 for ANN, the restricted model requires w1 + w2 = 1 and both weights nonnegative. In the plane of all
weight pairs, only the segment of that line between (1, 0) and (0, 1) is feasible. Choosing w1 as nonbasic and w2 as basic, the constraint gives
w2 = 1 − w1, so the algorithm searches over w1 alone and w2 follows automatically. The bounds stop the search passing zero or one. Two
variables have become one effective search variable.
> *THE REDUCED GRADIENT FOR NONBASIC X AND BASIC Y*
∇R f = ∇x f + (∂y / ∂x)T ∇y f
> *TERM                                         WHAT IT CAPTURES*
∇x f                                         The direct effect on the objective of changing the nonbasic variables
(∂y / ∂x)T ∇y f                              The effect transmitted through the basic variables that must respond
IN THE STEEL EXAMPLE
w1 + w2 = 1 with w1, w2 ≥ 0. Choose w1 nonbasic and w2 basic: w2 = 1 − w1, and the search runs along the feasible segment from (1, 0) to (0, 1),
lowering MAPE until movement gives little or no improvement.
*Figure 2.1 The two terms of the reduced gradient, and the partition of the steel forecast weights.*

### Direct and indirect effects
A nonbasic variable cannot change while the basic variables stay fixed, because the basic variables must move to preserve the equalities. For
nonbasic x and basic y, the reduced gradient adds the direct effect, the gradient of f with respect to x, to the indirect effect, the transpose of
dy by dx times the gradient of f with respect to y (Figure 2.1). With MAPE as the objective, the method starts from feasible weights, moves w1
along an improving reduced direction within its bounds, lets w2 respond, and repeats until further movement gives little or no improvement. If a
bound becomes active, the partition can change. The message is simple: partition, compute the reduced gradient, and search only through
feasible improvements.
Optimization Methods for Analytics | Class Notes                                                                                                          05

## The Algorithm

### Part B: Lesson 2
The Reduced Gradient Algorithm
*Topic 3 of 6 · Serves learning objectives 2 and 3*

### The partition, formally
Consider minimise f of X subject to g of X equal to zero and l at most X at most u. The variables are divided into basic variables y, determined
locally by the equality constraints, and nonbasic variables x, the search degrees of freedom; the constraints are written g of y and x equal to
zero. The matrix B is the derivative of g with respect to the basic variables. When B is nonsingular, the implicit function theorem lets y be
viewed locally as a function of x, and the problem becomes a reduced objective F of x, equal to f of y of x and x, subject only to the bounds on
x. The algorithm works through a sequence of these reduced problems.

### Computing the reduced gradient
Differentiating the constraints gives B times dy by dx plus N equals zero, where N is the derivative of g with respect to x. Solving gives dy by
dx equals minus B inverse N, the sensitivity of the basic variables to the nonbasic ones. The chain rule applied to F then gives the reduced
gradient shown in Figure 3.1. It is the gradient of the reduced objective, not of the original one, and it captures both the direct effect of
changing x and the indirect effect through y. A component that indicates improvement means the corresponding nonbasic variable can move in
a descent direction.
> *FROM CONSTRAINTS TO A SEARCH DIRECTION*
dy/dx = −B−1N         ∇F(x) = ∇x f − NT(B−1)T ∇y f
> *STEP           THE COMPLETE ALGORITHM*
1           Begin with a feasible point and a valid basic and nonbasic partition
2           Solve the equality constraints for the current basic variables
3           Compute the reduced gradient and a descent direction for the nonbasic variables
4           Perform a bounded one-dimensional search for the step size alpha
5           Recalculate the basic variables; if a basic variable reaches a bound, change the basis
6           Test the current feasible point for optimality, and repeat until the conditions are met
*Figure 3.1 The sensitivity of the basic variables, the reduced gradient, and the algorithm that alternates search, feasibility and basis updates.*

### Movement, and the change of basis
From a feasible point, the nonbasic variables move as x of alpha equals x plus alpha d, and a one-dimensional search chooses alpha. At
every trial step the basic variables are recalculated so the equalities hold, and the step is limited by the nonbasic bounds. If a basic variable
reaches a bound, the partition may no longer give a valid reduced problem: that variable leaves the basis, an admissible nonbasic variable
enters, and a new reduced problem is built. The steel producer's parameters, tied by calibration relationships and bounds, are improved by
exactly this sequence of controlled, feasible adjustments.
Optimization Methods for Analytics | Class Notes                                                                                                                     06

## Maintaining Feasibility

### 4      Maintaining Feasibility During Iterations
*Topic 4 of 6 · Serves Learning Objective 3*

### Feasibility is half of every iteration
In the Reduced Gradient Method a better objective value is only part of the task; every new point must also satisfy the constraints. The
algorithm starts from a feasible point. The full vector is partitioned into basic y and nonbasic x, and both groups have bounds. The basis
matrix must be nonsingular for the local reduced representation, and a nondegeneracy assumption keeps the basic variables away from
their bounds, so they can adjust when the nonbasic variables move. A feasible point and a valid basis are the starting conditions.

### Steps, re-solving and bound checks
The movement is x plus alpha times d, and alpha cannot be chosen without the nonbasic bounds. For each trial alpha, the nonlinear
equalities are solved again for the basic variables, so that g of y of alpha and x of alpha equals zero, and the trial point is checked against both
the equalities and the bounds. If the basic variables stay within their bounds, the basis remains usable; the one-dimensional search compares
objective values only at feasible trial points.
ONE FEASIBLE ITERATION
> *ORDER         STAGE                                                              WHAT IT PROTECTS*
1         Start from a feasible point and a valid basis                      A nonsingular basis matrix for the reduced representation
2         Choose a direction for the nonbasic variables                      Movement only in the true degrees of freedom
3         Select a step that respects the nonbasic bounds                    Nonbasic variables stay within their limits
4         Solve the nonlinear equalities for the basic variables             Every trial point satisfies the equality constraints
5         Check basic bounds, change the basis if one is reached,            The search continues as the active bounds change
test optimality
The principle every improvement must remain compatible with the constraints and bounds
*Figure 4.1 The iteration cycle that keeps every trial point of the Reduced Gradient Method feasible.*

### When a basic variable reaches a bound
This is the most important feasibility event. A basic variable at a lower or upper bound could become infeasible after a further small change,
and the basis may no longer give a valid local representation. The variable becomes nonbasic, a suitable variable not at a bound becomes
basic, the equalities are solved under the new basis, and a new reduced objective and reduced gradient are obtained. The basis change
preserves feasibility as the active bounds change without abandoning the problem. In the steel forecast example, model parameters improve
without violating the calibration relationship or practical limits.
Optimization Methods for Analytics | Class Notes                                                                                                   07

## Convergence and Performance

### Part C: Lesson 3
Convergence Analysis and Computational Performance
*Topic 5 of 6 · Serves learning objective 3*

### Two questions, asked together
The method generates a sequence of feasible solutions. At iteration k it chooses a feasible direction from the reduced gradient and updates x k
plus one equals x k plus alpha k d k, recovering the basic variables from the equalities. Two questions follow. Convergence analysis asks
whether the iterations are moving towards a solution; computational performance asks how much time and computation each iteration takes.
A method that converges reliably at excessive cost may be impractical, and one that is fast but unreliable may be unsuitable, so the two are
examined together.

### Stopping evidence and tolerances
Near convergence the reduced gradient becomes small and the objective barely changes, so both serve as stopping evidence, with the size of
the update as a third measure and a maximum iteration limit as a safeguard (Figure 5.1). The measures can be combined rather than relying
on one. Tolerances are a design choice: in the steel forecasting example, very strict tolerances increase runtime and waste computation, while
very loose ones stop before the parameters stabilise. Stopping criteria are part of computational design, not an afterthought.
> *STOPPING CRITERIA, COMBINED RATHER THAN USED ALONE*
‖∇F(xk)‖ ≤ εg     |F(xk+1) − F(xk)| ≤ εf     ‖xk+1 − xk‖ ≤ εx
> *CHECK                                    WHAT TO LOOK AT*
Solution quality                         Is the final point feasible, and has the objective reached the desired level?
Iterations                               How many were needed to meet the stopping criteria?
Evaluations                              Function, gradient and constraint evaluations, where available
Runtime                                  An overall comparison of effort, on the same hardware
The practical question is the required accuracy achieved at an acceptable cost?
*Figure 5.1 The three stopping measures, and the checks that together assess a reduced gradient run.*

### Counting the real cost
Cost is not iteration count alone. Each iteration may evaluate the objective and its derivatives and solve for the basic variables, and a poorly
conditioned or nearly singular basis causes numerical difficulty. Record iterations and function evaluations, and runtime on the same hardware.
Implementation A may need 25 iterations and Implementation B 15, yet B is not automatically cheaper if each of its iterations costs more. A
good starting point can reduce iterations, a stable basis supports reliable progress, and the final assessment combines feasibility,
convergence, accuracy and efficiency.
Optimization Methods for Analytics | Class Notes                                                                                             08

## Steel Forecast Case Study

### 6      Case Study: Combining Steel Price Forecasts with GRG
*Topic 6 of 6 · Serves Learning Objective 3*

### The case and its formulation
Terregrossa and Şener (2023), in Cogent Economics and Finance, combine two independently generated forecasts of monthly cold rolled flat
steel prices for Turkiye, February 2012 to November 2020, aiming at better out-of-sample accuracy. ARIMA-TF captures linear dynamic
relationships; the ANN models nonlinear relationships with iron ore, coking coal, capacity utilisation, CPI, GDP and industrial production. An in-
sample regression finds both carry independent information (unrestricted WLS coefficients about 0.365 and 0.642). The weights become GRG
decision variables: minimise MAPE subject to w1 + w2 = 1 and nonnegative weights, a convex combination of the two forecasts. WLS
regression gives the conventional benchmark.

### Design and results
The full data set has 88 in-sample and 17 out-of-sample periods. Weights are estimated in sample, by WLS regression or by GRG
minimising MAPE, with and without restrictions, then applied out of sample and judged by MAPE, RMSE and the Diebold-Mariano, HLN and
Wilcoxon tests. Constrained GRG gives weights of about 43 and 57 per cent and a full-sample MAPE of 6.13 per cent, the lowest reported,
with RMSE 43.66 (Figure 6.1). In the second sub-segment constrained GRG records a MAPE of 4.35 per cent, and the weights change
between sub-segments.
> *FULL-SAMPLE OUT-OF-SAMPLE RESULTS REPORTED IN THE CASE*
WEIGHTS, ARIMA-TF AND
> *MODEL                                                 MAPE                            RMSE*
ANN
Constrained GRG                                       6.13%                           43.66                            about 43% and 57%
Unrestricted GRG                                      6.32%                           45.38                            about 38% and 62%
Constrained WLS                                       6.52%                                                            0.375 and 0.625 (in sample)
ARIMA-TF alone                                        6.68%                           42.68
ANN alone                                             10.67%                          68.19
Lowest MAPE is not the same as best ARIMA-TF has the lower RMSE, and the GRG and WLS combinations do not differ significantly overall
*Figure 6.1 The error measures and weights reported for the full sample, set side by side.*

### What the evidence supports
Read the results with care. ARIMA-TF has the lower RMSE, 42.68 against 43.66, so the measures disagree. The DM and HLN tests generally
find ARIMA-TF similar to the combinations, ANN differs significantly from the others, and differences between GRG and WLS combinations are
not statistically significant overall. GRG is an applicable method, not a universally dominant one: lower numerical error is not automatically
superior performance, and validation remains essential before forecasts inform hedging.
Optimization Methods for Analytics | Class Notes                                                                                                           09

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *MODULE 9 ON ONE PAGE, REDUCED GRADIENT METHODS*
SEARCH OVER WHAT IS FREE
Let the constraints settle the basic variables, and move the nonbasic ones only through feasible improvements

### Part A: Fundamentals of Reduced Gradient Methods · Lesson 1
> *TOPIC 1                                                                           TOPIC 2*
Concepts and mechanics                                                            Variable partitioning
equality constraints link the variables                                           w1 + w2 = 1, so w2 = 1 − w1
basic variables answer to them, nonbasic carry the search                         two variables, one degree of freedom
the search runs in a reduced space                                                reduced gradient: direct plus indirect effect

### Part B: Algorithm Development · Lesson 2
> *TOPIC 3                                                                           TOPIC 4*
The algorithm                                                                     Maintaining feasibility
nonsingular B, implicit function theorem                                          feasible start and valid basis
dy/dx = −B−1N                                                                     steps limited by nonbasic bounds
line search, re-solve, change of basis                                            a basic variable at a bound leaves the basis

### Part C: Reduced Gradient Methods · Lesson 3
> *TOPIC 5                                                                           TOPIC 6*
Convergence and performance                                                       Steel forecast case
small reduced gradient, small objective change                                    GRG weights about 43 and 57 per cent
tolerances chosen for the decision                                                lowest MAPE, 6.13 per cent
count evaluations and runtime, not only iterations                                not statistically superior to WLS
> *FOUR THREADS THAT RUN THROUGH THE WHOLE MODULE*

### Constraints carry information
An equality constraint decides some variables from the others, so the problem has fewer degrees of freedom than it has variables.

### Improvement must be feasible
The reduced gradient measures change along moves the constraints allow, which is why it differs from the unrestricted gradient.

### Feasible at every trial point
Bounded steps, re-solved basic variables and basis changes keep the search inside the region instead of repairing it afterwards.

### An answer still needs validation
Convergence must come at a practical cost, and an optimised result must be read against several measures and formal tests.
Optimization Methods for Analytics | Class Notes                                                                                              10

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Reduced Gradient Method | A method for constrained optimisation that uses the constraint structure to search over fewer (RGM)                                    independent variables | 1 |
| Generalised reduced gradient | The form of the method that handles nonlinear objectives and constraints; used to set the forecast (GRG)                                    weights in the case | 1, 6 |
| Basic variables | Variables selected to satisfy the binding equality constraints, so they are determined by the others | 1, 2 |
| Nonbasic variables | The independent degrees of freedom over which the reduced search is carried out | 1, 2 |
| Variable partitioning | Separating the variables into basic and nonbasic according to their role under the constraints | 2 |
| Reduced space | The space of the nonbasic variables, in which the search is conducted once the basic variables are determined | 1 |
| Reduced gradient | The gradient of the reduced objective: the direct effect of the nonbasic variables plus the effect through the basic ones | 2, 3 |
| Basis matrix B | The derivative of the equality constraints with respect to the basic variables; it must be nonsingular | 3, 4 |
| Implicit function theorem | The result that, with B nonsingular, lets the basic variables be written locally as functions of the nonbasic ones | 3 |
| Reduced objective F(x) | The objective written as f of y of x and x, subject only to the bounds on the nonbasic variables | 3 |
| Line search | The one-dimensional search that chooses the step size alpha along the reduced direction | 3, 4 |
| Change of basis | Moving a basic variable that reaches a bound into the nonbasic set and bringing in an admissible variable | 3, 4 |
| Nondegeneracy assumption | The assumption that the basic variables are away from their bounds, so they can adjust as the search moves | 4 |
| Stopping criteria | Tolerances on the reduced gradient norm, the objective change and the update size, with an iteration limit | 5 |
| Computational effort | Iterations, function, gradient and constraint evaluations, and runtime, judged together | 5 |
| MAPE | Mean Absolute Percentage Error; the forecast-error objective GRG minimises in the steel example | 2, 6 |
| Convex combination | A weighted average with nonnegative weights that sum to one, as in the restricted forecast combination | 6 |
| Diebold-Mariano and HLN tests | Statistical tests of whether two forecasts' error differences are significant | 6 |
| Optimization Methods for Analytics \| Class Notes | 11 | 11 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Why can an equality-constrained problem be searched over fewer variables than it has?
> Because the equalities determine some variables, the basic ones, from the others. Only the nonbasic variables are independent, so the search runs
> in a reduced space. Topic 1
**Q2.** With w1 + w2 = 1 and both weights nonnegative, how does the Reduced Gradient Method search?
> Choose w1 as nonbasic and w2 as basic, so w2 = 1 − w1. The search runs over w1 alone, along the feasible segment from (1, 0) to (0, 1). Topic 2
**Q3.** Why is the reduced gradient not simply the gradient with respect to the nonbasic variables?
> Because the basic variables must move to keep the equalities satisfied. The reduced gradient adds that indirect effect to the direct one, so it
> measures improvement along a feasible change. Topic 2
**Q4.** What must be true of B before y can be written as a function of x?
> B, the derivative of the constraints with respect to the basic variables, must be nonsingular; the implicit function theorem then gives y locally as a
> function of x. Topic 3
**Q5.** Starting from B dy/dx + N = 0, derive the sensitivity of the basic variables.
> Solve for dy/dx: dy/dx = −B−1N. The chain rule then gives the reduced gradient, the gradient with respect to x minus NT(B−1)T times the gradient with
> respect to y. Topic 3
**Q6.** What happens at every trial step of the line search?
> The nonbasic variables move to x plus alpha d within their bounds, and the equality constraints are solved again for the basic variables so the trial
> point stays feasible. Topic 4
**Q7.** A basic variable reaches its upper bound during the search. What does the algorithm do?
> It changes the basis: that variable becomes nonbasic, an admissible variable not at a bound becomes basic, and a new reduced objective and
> reduced gradient are formed. Topic 4
**Q8.** Name three stopping measures for the Reduced Gradient Method and one safeguard.
> A small reduced gradient norm, a small change in the objective, and a small update size, with a maximum iteration limit as the safeguard. Topic
**Q9.** Implementation B needs 15 iterations and A needs 25. Is B cheaper?
> Not necessarily. Cost depends on the work per iteration too, so compare total evaluations and runtime alongside solution quality. Topic 5
**Q10.** What happens if stopping tolerances are set too strict, or too loose?
> Too strict wastes computation and runtime; too loose stops before the parameters stabilise, giving a less stable forecast. Topic 5
**Q11.** In the case study, constrained GRG had the lowest MAPE. Why not conclude it is the best method?
> ARIMA-TF had the lower RMSE, 42.68 against 43.66, and the GRG and WLS combinations were not statistically different overall. Topic 6
**Q12.** What did the in-sample regression establish before the forecasts were combined?
> That both forecasts carry independent information: the unrestricted WLS coefficients were positive and significant, about 0.365 for ARIMA-TF and
> 0.642 for ANN. Topic 6
> Optimization Methods for Analytics | Class Notes                                                                                                                 12
