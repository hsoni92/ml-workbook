# Module 12: Nonlinear and Convex Optimisation

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Eight topics in four parts, following the four lessons of the module. Each part assumes the one before it.
- **Part A.** Foundations of Convex Optimisation · Lesson 1
  - **1.** Convex Sets and Their Properties
  - **2.** Convex Functions and Global Optimality
- **Part B.** Introduction to Nonlinear Optimisation · Lesson 2
  - **3.** Nonlinear Objective Functions and Problem Structures
  - **4.** Challenges in Nonlinear Optimisation
- **Part C.** Nonlinear Constraints and Constraint Handling · Lesson 3
  - **5.** Types of Nonlinear Constraints
  - **6.** Methods for Constraint Handling and Feasibility Management
- **Part D.** Solving Nonlinear Optimisation Problems · Lesson 4
  - **7.** Computational Approaches for Nonlinear Optimisation
  - **8.** Interpretation of Nonlinear Optimisation Results

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
This module introduces nonlinear and convex optimisation, extending optimisation theory beyond linear models to address a
broader range of real-world decision problems. Learners will explore the mathematical foundations of convex sets and convex
functions, developing an understanding of why convexity plays a central role in guaranteeing solution quality and computational
tractability. The module examines optimisation problems involving nonlinear objective functions and nonlinear constraints,
highlighting the challenges associated with feasibility, local optima, and global optimality. Students will learn techniques for
handling constraints and solving nonlinear optimisation problems through analytical and computational approaches. Through
practical exercises and analytics-oriented applications, learners will develop the ability to formulate, solve, and interpret nonlinear
optimisation models that arise in business, engineering, operations, finance, and data science contexts.
Lesson 1 starts from a firm choosing safety stock under an exponential shortage-risk limit and builds convex sets and convex
functions. Lesson 2 classifies nonlinear problems and sets out what makes them hard. Lesson 3 turns to an investor's portfolio
and its budget, non-negativity and quadratic risk constraints. Lesson 4 computes, verifies and interprets a solution. Convexity is
what lets a local answer be trusted as a global one.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the concepts of convex sets, convex functions, and their significance in optimisation theory.
2. Formulate nonlinear optimisation problems involving nonlinear objective functions and constraints.
3. Analyse feasibility, optimality, and solution characteristics in nonlinear and convex optimisation models.
4. Apply computational techniques to solve constrained nonlinear optimisation problems.
5. Evaluate and interpret nonlinear optimisation solutions in real-world analytics and decision-making applications.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Convex Sets and Their Properties | 1 · Foundations of Convex Optimisation | LO 1 |
| 2 | Convex Functions and Global Optimality | 1 · Foundations of Convex Optimisation | LO 1 |
| 3 | Nonlinear Objective Functions and Problem Structures | 2 · Introduction to Nonlinear Optimisation | LO 2 |
| 4 | Challenges in Nonlinear Optimisation | 2 · Introduction to Nonlinear Optimisation | LO 3 |
| 5 | Types of Nonlinear Constraints | 3 · Nonlinear Constraints and Constraint Handling | LO 3 |
| 6 | Methods for Constraint Handling and Feasibility Management | 3 · Nonlinear Constraints and Constraint Handling | LO 3 |
| 7 | Computational Approaches for Nonlinear Optimisation | 4 · Solving Nonlinear Optimisation Problems | LO 4 |
| 8 | Interpretation of Nonlinear Optimisation Results Optimization Methods for Analytics \| Class Notes                                                                                       03 | 4 · Solving Nonlinear Optimisation Problems | LO 5 |

## Convex Sets and Their Properties

### Part A: Lesson 1
*Topic 1 of 8 · Serves learning objective 1*

### The inventory reliability problem
A firm chooses safety-stock levels s₁, …, sₘ for several products. Holding more stock raises holding cost but lowers shortage risk,
so it solves min Σᵢ hᵢsᵢ subject to Σᵢ dᵢe^(−βᵢsᵢ) ≤ δ, sᵢ ≥ 0. The risk constraint is a sum of decreasing exponential terms. The key
question is what the set of feasible stock decisions looks like, and convex-set geometry answers it.
What is a convex set?
A set S is convex if the line segment joining any two points in S lies entirely in S: for any x, y ∈ S and λ ∈ [0, 1],
λx + (1 − λ)y ∈ S. λ = 0 gives y, λ = 1 gives x, and values between trace the segment. The test must hold for every pair and for
the whole segment, not merely the midpoint. A disk, a rectangle and a half-space are convex; a region with an inward indentation
may not be, and one counterexample pair is enough to disprove convexity (Figure 1.1).
CONVEX AND NON-CONVEX REGIONS
convex: the segment stays in         not convex: one segment leaves
*Figure 1.1 Every segment stays inside the convex region; one segment leaving the region disproves convexity.*

### Properties that establish convexity
The intersection of any collection of convex sets is convex, so adding convex constraints preserves convexity. An affine equality
Ax = b defines a convex set, and a linear inequality aᵀx ≤ b defines a convex half-space. A feasible region F = ⋂ᵢ {x : gᵢ(x) ≤ 0} is
therefore convex when every constraint set is convex. In the inventory model, the non-negativity region is an intersection of half-
spaces, and the risk constraint is a sublevel set of a convex function, a positive weighted sum of exponentials, so it is convex
too; their intersection is a convex feasible set.
Optimization Methods for Analytics | Class Notes                                                                                         04

## Convex Functions and Global Optimality

### 2      Convex Functions and Global Optimality
*Topic 2 of 8 · Serves Learning Objective 1*

### Definition and geometry
A function f is convex on a convex domain if, for all x, y in the domain and λ ∈ [0, 1], f(λx + (1 − λ)y) ≤ λf(x) + (1 − λ)f(y).
Geometrically, the chord joining two points on the graph lies on or above the graph. Strict convexity requires a strict inequality
for x ≠ y and 0 < λ < 1. Affine functions satisfy the inequality with equality and are both convex and concave.

### Examples, operations and derivative tests
Convex examples include affine functions, the quadratic x² + bx + c, the absolute value |x| (convex though not differentiable at
zero), the exponential eˣ and the negative logarithm −ln x for x > 0. A nonnegative weighted sum of convex functions is convex,
and    an     affine   transformation       of     the    input   preserves      convexity.       For   differentiable        f,   the   first-order   condition
f(y) ≥ f(x) + ∇f(x)ᵀ(y − x) makes the tangent a global underestimator. For twice-differentiable f, the second-order condition
∇²f(x) ⪰ 0 throughout an open convex domain establishes convexity; in one variable it reduces to a nonnegative second
derivative.
A CONVEX FUNCTION AND ITS CHORD
chord on or above the graph
f(x)                                                        f(y)
tangent: global underestimator
*Figure 2.1 The chord between two points on the graph lies on or above it; the tangent lies below everywhere.*

### Why convexity guarantees global optimality
Consider minimise f(x) subject to gᵢ(x) ≤ 0, Ax = b. If f and each gᵢ are convex, the feasible region is convex, and every local
minimum is a global minimum: a locally optimal point cannot be worse than any other feasible point. For maximisation, the
requirement is a concave objective over a convex feasible set. This is why verifying convexity is valuable before selecting a
numerical method.
Optimization Methods for Analytics | Class Notes                                                                                                             05

## Nonlinear Objective Functions and Problem Structures

### Part B: Lesson 2
*Topic 3 of 8 · Serves learning objective 2*

### From linear to nonlinear programming
Linear programming requires a linear objective and linear constraints. A nonlinear programme (NLP) allows a nonlinear
objective,          nonlinear        constraints         or        both,        and         one         nonlinear          component           is   enough:
minimise f(x) subject to gᵢ(x) ≤ 0, i = 1, …, m, x ∈ ℝⁿ. The inventory model is an NLP because of its exponential risk constraint,
even though its holding-cost objective is linear.

### Nonlinear objectives
A nonlinear objective is not a straight-line function of the decision variables. The study material's examples are portfolio variance
xᵀQx, with x the allocation and Q the covariance matrix; portfolio standard deviation √(xᵀQx); and a facility-location objective, total
distance Σᵢ ‖x − cᵢ‖. The objective may represent risk, distance or cost, and its form decides the mathematical class of the
problem.

### Common structures
The study material distinguishes general nonlinear, unconstrained, linearly constrained, quadratic, quadratically constrained
quadratic (QCQP), separable and convex problems (Figure 3.1). In the portfolio model, maximise μᵀx subject to 1ᵀx = 1, x ≥ 0 and
xᵀQx ≤ ρ², the return is linear and the risk limit quadratic; in the inventory model, the nonlinearity is exponential. Classify the
objective and every constraint separately before choosing an approach.
> *COMMON STRUCTURES OF NONLINEAR PROBLEMS*
> *STRUCTURE                             OBJECTIVE                                                CONSTRAINTS*
General nonlinear                     May be nonlinear                                         May be nonlinear
Unconstrained                         Any                                                      None
Linearly constrained                  Nonlinear                                                Linear
Quadratic                             Quadratic                                                Linear
QCQP                                  Quadratic                                                Quadratic
Separable                             Sum of functions of single variables                     As specified
Convex                                Convex (minimisation)                                    Convex inequalities, affine equalities
*Figure 3.1 Structures of nonlinear optimisation problems distinguished in the study material.*
Optimization Methods for Analytics | Class Notes                                                                                                        06

## Challenges in Nonlinear Optimisation

### 4      Challenges in Nonlinear Optimisation
*Topic 4 of 8 · Serves Learning Objective 3*

### Nonlinear feasible regions
The feasible region of a general NLP is F = {x : gᵢ(x) ≤ 0, i = 1, …, m}. Linear constraints give straight boundaries or hyperplanes;
nonlinear constraints can create curved or irregular boundaries. A point that satisfies most constraints but violates one is not
feasible, so feasibility must be checked against every constraint.

### Local optima and the global optimum
A local minimum is a feasible point with no better feasible point in a sufficiently small neighbourhood; a global minimum has an
objective value no greater than any other feasible point. In a general non-convex NLP, several local minima may exist, a local
solution need not be global, and the starting point may influence what a numerical method finds. For a convex objective over a
convex feasible region, every local minimum is global, which makes checking convexity part of analysing an NLP.

### Structure, and judging a solution
Nonlinearity enters through different forms, quadratic in xᵀQx, a square root in √(xᵀQx), exponential in Σ dᵢe^(−βᵢsᵢ), and each
structure offers different properties and methods. Before accepting a numerical solution, ask four questions (Figure 4.1). For
convex problems, KKT conditions under suitable regularity conditions can certify global optimality; for non-convex problems they
generally identify only a local candidate.
BEFORE ACCEPTING A SOLUTION
> *QUESTION                                                        WHY IT MATTERS*
1. Is the candidate feasible?                                   A point that violates any constraint cannot be accepted as a decision
2. Does it satisfy the optimality conditions?                   KKT conditions combine feasibility and optimality information
3. Local, or can global optimality be shown?                    Only convex structure turns a local optimum into a global one
4. How does it respond to changes in inputs?                    Costs, demand or risk limits may change the decision
*Figure 4.1 Four questions to ask before accepting a numerical solution.*
Optimization Methods for Analytics | Class Notes                                                                                               07

## Types of Nonlinear Constraints

### Part C: Lesson 3
*Topic 5 of 8 · Serves learning objective 3*

### Inequalities and equalities
Constraints define the feasible region. In general, gᵢ(x) ≤ 0, i = 1, …, m and hⱼ(x) = 0, j = 1, …, p. An inequality permits decisions
on one side of its boundary; an equality requires the relationship to hold exactly. Either is nonlinear when its function is nonlinear
in x. A linear equality such as the full-investment condition eᵀx = 1 is not itself a nonlinear constraint: form and linearity are
separate.

### Quadratic and exponential constraints
Portfolio variance is Var(Rₚ) = xᵀQx, so a limit ρ on standard deviation becomes the quadratic inequality xᵀQx ≤ ρ², with x the
weights and Q the covariance matrix. The inventory reliability constraint Σᵢ dᵢe^(−βᵢsᵢ) ≤ δ is nonlinear because the decisions enter
exponents. Other nonlinear forms include polynomials of degree greater than one, and products or ratios of decision variables.

### Constraint sets and feasibility
The portfolio model maximises μᵀx subject to eᵀx = 1, xᵀQx ≤ ρ² and x ≥ 0, with feasible set F = {x : eᵀx = 1, xᵀQx ≤ ρ², x ≥ 0}. A
portfolio that meets the risk limit but invests more or less than the budget is infeasible, and so is one that meets the budget but
breaks the risk limit (Figure 5.1). Feasibility is a joint property, and only feasible portfolios can be compared on return.
CONSTRAINTS IN THE PORTFOLIO MODEL
> *CONSTRAINT                                                             FORM                       LINEAR OR NONLINEAR*
eᵀx = 1, full investment                                               Equality                   Linear
xᵀQx ≤ ρ², risk limit                                                  Inequality                 Nonlinear, quadratic
x ≥ 0, no short selling                                                Inequality                 Linear
Σ dᵢe^(−βᵢsᵢ) ≤ δ, inventory risk                                      Inequality                 Nonlinear, exponential
*Figure 5.1 The portfolio model combines a linear equality, a quadratic inequality and non-negativity.*
Optimization Methods for Analytics | Class Notes                                                                                        08

## Methods for Constraint Handling and Feasibility Management

### 6       Methods for Constraint Handling and Feasibility Management
*Topic 6 of 8 · Serves Learning Objective 3*

### Representing constraints and checking feasibility
Write every restriction clearly: minimise f(x) subject to gᵢ(x) ≤ 0, Ax = b, with feasible set F = {x : gᵢ(x) ≤ 0, Ax = b}. A point x̄ is
feasible only if every inequality and equality holds, and the feasible region is the intersection of the individual constraint sets. For
a portfolio, check the budget residual eᵀx − 1 = 0, the risk xᵀQx − ρ² ≤ 0 and the non-negativity of every weight; all three must
pass.

### Slack, multipliers and complementary slackness
For gᵢ(x) ≤ bᵢ, slack = bᵢ − gᵢ(x) ≥ 0. A binding constraint has zero slack; a nonbinding one has positive slack. The KKT conditions
attach a multiplier yᵢ ≥ 0 to each inequality, and complementary slackness requires yᵢ[bᵢ − gᵢ(x̄ )] = 0. Positive slack forces a zero
multiplier; a positive multiplier means the constraint binds; but a binding constraint can still have a zero multiplier.

### The KKT conditions
For a convex constrained problem the KKT conditions are stationarity, primal feasibility, dual feasibility and complementary
slackness (Figure 6.1). Under suitable regularity conditions they characterise an optimum for the convex problem, and because
the objective and feasible region are convex a local minimum is global. For a non-convex problem, satisfying them does not
generally establish global optimality, so feasibility checks and convexity analysis remain essential.
THE FOUR KKT CONDITIONS
> *CONDITION                                   STATEMENT                          WHAT IT CHECKS*
Stationarity                                ∇f(x̄ ) + Σᵢ yᵢ∇gᵢ(x̄ ) = 0        Objective and constraint gradients balance
Primal feasibility                          gᵢ(x̄ ) − bᵢ ≤ 0                   The original constraints hold
Dual feasibility                            yᵢ ≥ 0                             Inequality multipliers are nonnegative
Complementary slackness                     yᵢ[bᵢ − gᵢ(x̄ )] = 0               A nonbinding constraint has a zero multiplier
*Figure 6.1 The KKT conditions for a convex constrained problem, and what each one checks.*
Optimization Methods for Analytics | Class Notes                                                                                       09

## Computational Approaches for Nonlinear Optimisation

### Part D: Lesson 4
*Topic 7 of 8 · Serves learning objective 4*

### Formulate and classify first
A computational solution begins with a correctly specified model, minimise f(x) subject to gᵢ(x) ≤ 0, Ax = b. Before computing,
identify the decision variables and parameters, the objective and constraint functions, their convexity and separability, and the
feasible region and variable bounds. A convex problem and a general non-convex one do not offer the same guarantees, so a
solver should be chosen only after the structure is understood.

### KKT conditions and separable convex problems
For convex constrained problems, the KKT conditions characterise optimality under suitable regularity conditions. A separable
objective f(x) = Σᵢ fᵢ(xᵢ) with each fᵢ convex can be approximated with piecewise-linear segments: select breakpoints for each
variable, evaluate the function at them, build the approximation, and formulate and solve the resulting linear programme. The
result approximates the original problem; its quality depends on the range and the placement of breakpoints.

### Compute, verify and interpret
After a method returns a candidate portfolio, verify the budget eᵀx = 1, the risk xᵀQx ≤ ρ² and xᵢ ≥ 0, then compute and interpret
the expected return μᵀx. The workflow runs from formulation to verification (Figure 7.1), and solver output is useful only when its
feasibility and optimality properties are understood.
FROM MODEL TO VERIFIED SOLUTION
> *STEP                                   WHAT TO DO*
1. Formulate                           Define variables, parameters, objective and constraints
2. Classify                            Convexity, separability and constraint structure
3. Select                              KKT-based analysis, or a piecewise-linear LP approximation where applicable
4. Compute                             Obtain a candidate solution or approximation
5. Verify and interpret                Check every original constraint, then read the objective and variables
*Figure 7.1 A structured computational workflow for constrained nonlinear models.*
Optimization Methods for Analytics | Class Notes                                                                                10

## Interpretation of Nonlinear Optimisation Results

### 8      Interpretation of Nonlinear Optimisation Results
*Topic 8 of 8 · Serves Learning Objective 5*

### Decision variables and objective value
In the portfolio model, xᵢ is the fraction of the investment in asset i and μ holds the expected asset returns, so at the computed
solution the modelled expected return is μᵀx̄ . Read the weights as allocation proportions and the objective as the return implied by
the model and its input estimates, in the units used for the returns. The objective value means something only together with
feasibility and risk.

### Feasibility and risk
Check the budget residual eᵀx̄ − 1 = 0, the risk x̄ ᵀQx̄ ≤ ρ² and every x̄ ᵢ ≥ 0. Portfolio standard deviation is √(x̄ ᵀQx̄ ). A solution that
violates even one constraint is infeasible, whatever its expected return. Then compute slack: the risk constraint is binding when
variance equals the permitted maximum and has positive slack when it is below; a nonbinding inequality has a zero multiplier.

### The strength of the optimality claim
For a convex objective over a convex feasible region, every local minimum is global, and under suitable regularity conditions the
KKT conditions characterise an optimum. For a non-convex problem, KKT satisfaction alone does not generally establish global
optimality. Match the conclusion to the structure (Figure 8.1), and interpret expected return together with risk, the allocation,
feasibility and the strength of the optimality claim.
MATCHING THE CLAIM TO THE STRUCTURE
> *MODEL                                          KKT CONDITIONS SATISFIED                   CONCLUSION*
Convex objective, convex feasible              Yes, under suitable regularity             An optimum; every local minimum is global
region                                         conditions
Non-convex problem                             Yes                                        A local candidate only; global optimality not
established
Any model                                      Constraint violated                        Infeasible, whatever the objective value
*Figure 8.1 What can be concluded from a computed solution depends on the structure of the model.*
Optimization Methods for Analytics | Class Notes                                                                                                 11

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
SHAPE FIRST, THEN SOLVE
Convex structure turns local answers into global ones; nonlinear models must be classified, checked and interpreted

### Part A: Foundations of Convex Optimisation · Lesson 1
> *TOPIC 1                                                                              TOPIC 2*
Convex Sets and Their Properties                                                     Convex Functions and Global Optimality
λx + (1 − λ)y stays in S                                                             chord above the graph
intersections stay convex                                                            tangent and Hessian tests
half-spaces and Ax = b                                                               local minimum is global

### Part B: Introduction to Nonlinear Optimisation · Lesson 2
> *TOPIC 3                                                                              TOPIC 4*
Nonlinear Objective Functions and Problem                                            Challenges in Nonlinear Optimisation
Structures                                                                           curved feasible regions
LP against NLP                                                                       local against global
xᵀQx, √(xᵀQx), Σ‖x − cᵢ‖                                                             four questions before accepting
quadratic, QCQP, separable, convex

### Part C: Nonlinear Constraints and Constraint Handling · Lesson 3
> *TOPIC 5                                                                              TOPIC 6*
Types of Nonlinear Constraints                                                       Methods for Constraint Handling and Feasibility
g(x) ≤ 0 and h(x) = 0                                                                Management
xᵀQx ≤ ρ², Σ dᵢe^(−βᵢsᵢ) ≤ δ                                                         budget, risk, non-negativity
feasibility is joint                                                                 slack and multipliers
four KKT conditions

### Part D: Solving Nonlinear Optimisation Problems · Lesson 4
> *TOPIC 7                                                                              TOPIC 8*
Computational Approaches for Nonlinear                                               Interpretation of Nonlinear Optimisation Results
Optimisation                                                                         weights and μᵀx̄
formulate, classify, select                                                          √(x̄ ᵀQx̄ ) and slack
piecewise-linear LP                                                                  the strength of the claim
compute and verify
> *FOUR THREADS THAT RUN THROUGH THE WHOLE MODULE*
Convexity makes local global                                                         One nonlinear term is enough
A convex objective over a convex feasible region has no local minimum                Nonlinearity in the objective or any single constraint makes a model an
that is not a global minimum.                                                        NLP; classify every part.
Feasibility is joint                                                                 Verify before you interpret
Every constraint must hold at once; slack and multipliers show which                 Check every constraint, then match the optimality claim to what the
limits bind at the solution.                                                         model's structure supports.
Optimization Methods for Analytics | Class Notes                                                                                                                  12

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Convex set | A set containing the whole line segment between any two of its points | 1 |
| Half-space | The set {x : aᵀx ≤ b} defined by a linear inequality; it is convex | 1 |
| Sublevel set | The set of points where a function is at most a given value; convex for a convex function | 1 |
| Convex function | A function whose chord between any two points lies on or above its graph | 2 |
| Strictly convex | Convex with a strict inequality for distinct points and λ strictly between 0 and 1 | 2 |
| Positive semidefinite Hessian | A Hessian whose every quadratic form is nonnegative; establishes convexity | 2 |
| Local minimum | A feasible point with no better feasible point in a small neighbourhood | 2, 4 |
| Global minimum | A feasible point with objective value no greater than any other feasible point | 2, 4 |
| Nonlinear programme (NLP) | An optimisation model with a nonlinear objective, nonlinear constraints or both | 3 |
| Quadratic problem | A quadratic objective with linear constraints | 3 |
| QCQP | A quadratically constrained quadratic problem | 3 |
| Separable problem | An objective that is a sum of functions of individual variables | 3, 7 |
| Convex problem | A convex objective with convex inequality constraints and affine equalities | 2, 3 |
| Feasible region | The set of points satisfying every constraint | 4, 6 |
| Covariance matrix Q | The matrix of variances and covariances of asset returns; portfolio variance is xᵀQx | 5 |
| Slack | The unused room in an inequality, bᵢ − gᵢ(x) | 6, 8 |
| Binding constraint | An inequality with zero slack at the solution | 6, 8 |
| Complementary slackness | A multiplier times its constraint's slack equals zero | 6 |
| KKT conditions | Stationarity, primal feasibility, dual feasibility and complementary slackness | 6, 7 |
| Piecewise-linear approximation | Replacing a convex function by linear segments between chosen breakpoints | 7 |
| Optimization Methods for Analytics \| Class Notes | 13 | 13 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** State the line-segment definition of a convex set.
> For any x, y ∈ S and λ ∈ [0, 1], λx + (1 − λ)y ∈ S. Topic 1
**Q2.** Why is the inventory model's feasible region convex?
> Non-negativity gives an intersection of half-spaces, and the risk constraint is a sublevel set of a convex function; the intersection of
> convex sets is convex. Topic 1
**Q3.** Is f(x) = 3x + 2 convex, concave or both?
> Both: an affine function satisfies the convexity inequality with equality. Topic 2
**Q4.** What does the second-order condition require?
> A positive semidefinite Hessian throughout an open convex domain; in one variable, a nonnegative second derivative. Topic 2
**Q5.** Why does convexity matter for optimisation?
> Over a convex feasible region, every local minimum of a convex objective is global. Topic 2
**Q6.** The inventory objective is linear. Why is the model an NLP?
> Its exponential risk constraint is nonlinear, and one nonlinear component is enough. Topic 3
**Q7.** How does a QCQP differ from a quadratic problem?
> A QCQP has quadratic constraints as well as a quadratic objective. Topic 3
**Q8.** Why can a numerical method's answer depend on its starting point?
> A non-convex NLP may have several local minima, and the method may converge to any of them. Topic 4
**Q9.** Is eᵀx = 1 a nonlinear constraint?
> No. It is an equality, but it is linear in x. Topic 5
**Q10.** What three checks must a candidate portfolio pass?
> Budget eᵀx = 1, risk xᵀQx ≤ ρ² and non-negativity of every weight. Topics 6, 8
**Q11.** Does a binding constraint always have a positive multiplier?
> No. A binding constraint can still have a zero multiplier. Topic 6
**Q12.** Does a piecewise-linear LP give the exact optimum?
> Not automatically. It approximates the problem; quality depends on the range and breakpoints. Topic 7
> Optimization Methods for Analytics | Class Notes                                                                                              14
