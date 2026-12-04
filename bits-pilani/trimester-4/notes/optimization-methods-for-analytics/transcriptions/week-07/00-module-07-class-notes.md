# Module 7: Quadratic Programming

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Six topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** Introduction to Quadratic Programming · Lesson 1
  - **1.** The standard form, the linear feasible region, and feasibility held apart from optimality
  - **2.** The gradient and Hessian of a quadratic, and what the definiteness of H decides
- **Part B.** Optimality in Quadratic Programming · Lesson 2
  - **3.** What convexity guarantees about local and global minima, and what it says nothing about
  - **4.** The four Karush Kuhn Tucker conditions, and the multipliers read as the price of a restriction
- **Part C.** Optimisation and regression · Lesson 3
  - **5.** Ordinary least squares derived as an unconstrained quadratic programme
  - **6.** The objective as a modelling choice, and what a lower sum of squared errors does not settle

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
Modules 4 to 6 took the constraints away. The objective was a surface, the algorithm walked downhill on it, and
nothing stopped it anywhere. This module puts the constraints back and keeps them straight: linear equalities and
inequalities, exactly as in Linear Programming. What changes is the objective, which is now allowed to curve. A
quadratic objective over a linear feasible region is a Quadratic Programming problem, written as minimise one half
x transpose H x plus c transpose x subject to A x plus b equal to zero and C x plus d at most zero.
Almost everything follows from the symmetric matrix H. For a quadratic the Hessian is H itself and does not vary
with x, so the curvature of the whole surface is settled in advance: positive definite gives a strict bowl, positive
semidefinite a bowl that may have a flat floor, indefinite a saddle. Convexity, which a covariance matrix supplies
without being asked, turns a local optimum into a global one, and the four Karush Kuhn Tucker conditions decide
whether a particular feasible point is that optimum. The module then closes somewhere unexpected: ordinary least
squares is an unconstrained convex quadratic programme whose Hessian is X transpose X, and the normal
equations are its stationarity condition.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the structure and characteristics of quadratic programming problems.
2. Formulate optimisation models involving quadratic objective functions and analyse their solution properties.
3. Apply optimality and convexity concepts to evaluate the feasibility and optimality of quadratic programming solutions.
4. Formulate least squares regression problems from an optimisation perspective.
5. Interpret regression solutions as optimisation outcomes and assess their analytical significance in decision- making contexts.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | The standard form, the linear feasible region, and feasibility held apart from optimality                                                 Programming | 1 · Introduction to Quadratic | LO 1 |
| 2 | The gradient and Hessian of a quadratic, and what the definiteness of H decides                                                          Programming | 1 · Introduction to Quadratic | LO 1, 2 |
| 3 | Convexity, what it guarantees about local and global minima, and what it says nothing about                                            Programming | 2 · Optimality in Quadratic | LO 2, 3 |
| 4 | The four Karush Kuhn Tucker conditions, and the multipliers read as the price of a restriction                                            Programming | 2 · Optimality in Quadratic | LO 3 |
| 5 | Ordinary least squares derived as an unconstrained quadratic programme                                                             regression | 3 · Optimisation and | LO 4 |
| 6 | The objective as a modelling choice, and what a lower sum of squared errors does not settle                                        regression Optimization Methods for Analytics \| Class Notes                                                                               03 | 3 · Optimisation and | LO 5 |

## Fundamentals of Quadratic Programming

### Part A: Lesson 1
*Topic 1 of 6 · Serves learning objective 1*

### The problem that needs a curved objective
An investor has a fixed pool of capital and several assets to place it in. Favouring the highest returning assets
concentrates the money and raises risk, and risk does not depend on the assets individually. It depends on how
their returns move together, which the covariance matrix records. Expected return is linear in the portfolio weights;
risk is not. Return minus a risk penalty therefore produces a quadratic term no linear programme can carry.

### Linear Programming extended, not replaced
In Linear Programming the objective and constraints are both linear. Here the constraints stay linear and the
objective gains a quadratic term. The standard minimisation form is one half x transpose H x plus c transpose x,
subject to A x plus b equal to zero and C x plus d at most zero. The problem is nonlinear but highly structured, and
the structure is what keeps it tractable.
> *THE STANDARD FORM, AND THE TWO QUESTIONS IT KEEPS APART*
minimise        ½ xTHx + cTx          ·    subject to        Ax + b = 0         and    Cx + d ≤ 0
x                              The decision variables. In the portfolio, the weights
H symmetric                    The quadratic part, so the curvature. In the portfolio, the covariances
c                              The linear part. In the portfolio, the expected returns
A, b · C, d                    The constraints, which between them define the feasible region
> *FEASIBILITY                                                               OPTIMALITY*
What is allowed?                                                          Which allowed decision is best?
≠
The constraints alone. Weights sum to one, none below its                 The objective alone. Every feasible point has a value; one
floor or above its cap                                                    is lowest
WHAT IS NEW, AND WHAT IS NOT
The constraints are still linear. Only the objective is allowed to bend
*Figure 1.1 The standard quadratic programme and the separation between feasibility and optimality that the module rests on.*

### The feasible region, and the question it answers
Equalities state what must hold exactly: the weights sum to one, because all the capital is allocated. Inequalities
state limits: no weight below zero if short selling is barred, none above its cap. Together these define the feasible
region, and a point outside it is no answer whatever its objective value. So two questions stay apart throughout:
what decisions are allowed, settled by the constraints, and which allowed decision is best, settled by the objective.

### Why convexity is mentioned this early
One distinction decides how far a solution can be trusted. When H is positive semidefinite the problem is convex
and any local minimum is also global, so a solver cannot settle for a poorer answer while a better one exists. The
mathematics belongs to Topic 2. Solving then follows a settled sequence: name the variables, specify the objective,
state the constraints, confirm one point satisfies all of them, and choose a method. Active set methods work from
the binding constraints; interior point methods approach from inside.
Optimization Methods for Analytics | Class Notes                                                                                              04

## Quadratic Objective Functions and Their Properties

### 2       Quadratic Objective Functions and Their Properties
*Topic 2 of 6 · Serves Learning Objectives 1 and 2*

### The derivative that does not move
For f of x equal to one half x transpose H x plus c transpose x with H symmetric, the gradient is H x plus c and the
Hessian is H. The one half is the scaling convenience that makes exactly this derivative tidy. The gradient varies
with x; the Hessian does not. A general nonlinear objective has to have its curvature re-measured at every point. A
quadratic does not, which is why so much can be settled before any iteration runs.

### Definiteness, and the three cases
Positive definite H makes the objective strictly convex, and an unconstrained minimisation has a unique global
minimum. Positive semidefinite H makes it convex but not strictly: every local minimum is still global, but a flat
direction can leave several points sharing the best value. Indefinite H bends upward in some directions and
downward in others, so convexity is lost and a stationary point may be a saddle. Definiteness gives uniqueness;
semidefiniteness gives convexity without it.
> *THE DEFINITENESS OF H DECIDES THE SHAPE, AND THE SHAPE DECIDES THE ANSWER*
> *THE MATRIX H                        THE OBJECTIVE                    WHAT THE SOLUTION CAN BE*
positive definite H ≻ 0               strictly convex            A strict bowl. Exactly one global minimum, unconstrained
positive semidefinite H ≽ 0                 convex                 Local minima are global, but a flat direction lets several tie
indefinite                     not convex               Up one way, down another. A stationary point may be a saddle
∇f(x) = Hx + c             ·   ∇²f(x) = H       ·      the gradient moves with x, the Hessian never does
the diagonal                 Each variable's own curvature. In a portfolio, the asset variances
off the diagonal             The interactions, giving a cross term in x₁x₂. In a portfolio, the covariances
H = [[4,0],[0,2]]            2x₁² + x₂² · no cross term, so the surface curves along the axes
H = [[4,2],[2,3]]            2x₁² + 2x₁x₂ + 1.5x₂² · the cross term tilts the geometry
THE SENTENCE WORTH MEMORISING
H is the bridge between the mathematics of a quadratic programme and the decision it represents
*Figure 2.1 The three definiteness cases and what each promises, with the diagonal and off-diagonal entries read as individual effect and*
interaction.

### Why a zero gradient is only half an answer
For an unconstrained quadratic a stationary point satisfies H x plus c equal to zero, which hands you a candidate at
once. Whether it is a minimum is a separate question and the curvature answers it: positive definite makes it the
unique global minimum, positive semidefinite allows one that may not be unique, indefinite allows a saddle. First-
order stationarity has to be read together with H. Module 4 taught the same lesson in one variable; this is it in matrix
form.

### One matrix, several business meanings
Diagonal entries give each variable's own quadratic effect: H with four and two on the diagonal and nothing off it
gives two x one squared plus x two squared, curving along each axis independently. Off-diagonal entries add cross
terms, so one variable's effect depends on the level of another and the geometry tilts. H itself carries no business
meaning. In a portfolio it is the covariance matrix; in production an interaction or increasing cost effect; in machine
learning the Hessian of a loss function.
Optimization Methods for Analytics | Class Notes                                                                                            05

## Convexity and Solution Characteristics

### Part B: Lesson 2
*Topic 3 of 6 · Serves learning objectives 2 and 3*

### Why a covariance matrix hands you convexity
The portfolio problem maximises expected return minus a risk penalty, or equivalently minimises a risk adjusted
loss, subject to weights summing to one and staying non-negative. A covariance matrix is positive semidefinite
by construction, so the risk term is convex and, written as a minimisation, the whole thing is a convex quadratic
programme. Lambda sets how heavily risk is penalised: low tolerates more, high controls it harder. The covariance
matrix therefore shapes the landscape as well as measuring relationships.

### The definition, and the picture it supports
A function is convex if, for any two points and any theta between zero and one, f of theta x plus one minus theta y is
at most theta f of x plus one minus theta f of y. Join two points with a straight line and the function never rises above
the weighted average of the endpoints. For a quadratic the test is just H: semidefinite gives convexity, definite gives
strict convexity and at most one unconstrained minimiser. Linear constraints separately guarantee a convex
feasible region.
> *THREE SEPARATE QUESTIONS, THREE DIFFERENT ANSWERS*
Is it convex?               Decided by H ≽ 0. Answers whether a local optimum is also global
Is it unique?               Decided by definiteness. H ≻ 0 gives one answer; singular H ≽ 0 allows flat directions
Does one exist?             Decided by the constraints. A convex objective cannot rescue an infeasible system
f(θx + (1−θ)y) ≤ θf(x) + (1−θ)f(y)                  for all θ ∈ [0,1]
> *CONVEX · A SINGLE BASIN                                                 NOT CONVEX · ISOLATED VALLEYS*
Local improvement reaches the global answer                             Local behaviour guarantees nothing
≠
No separate valley can trap the search while a better point             An indefinite H bends both ways, so stopping proves
exists                                                                  nothing
A covariance matrix is positive semidefinite by construction, and linear constraints make the feasible region convex. The two
together give a convex quadratic programme with nothing assumed.
*Figure 3.1 Convexity, uniqueness and feasibility as three independent questions, with the two structures that supply convexity in the portfolio*
problem.

### What convexity promises, and what it does not
A convex objective over a convex region has no separate valley where a search can stop while a better answer sits
elsewhere. The landscape is a single basin, so a locally optimal feasible portfolio is globally optimal. Two things
convexity does not do. It does not make the answer unique, which definiteness decides: a singular semidefinite H
leaves flat directions. And it does not make an infeasible constraint system feasible. Whether any allowed point
exists is a separate question the objective cannot answer.

### The order of work in practice
Examine H first and decide whether the objective is convex. Then characterise what follows: convexity for global
reach, definiteness for uniqueness. Then, separately, confirm the constraint system admits at least one point. For
the portfolio the covariance matrix is typically semidefinite, so the problem is well behaved. All of this is settled
without deriving a single optimality condition, which is the point: the shape of a quadratic programme is knowable
before it is solved.
Optimization Methods for Analytics | Class Notes                                                                                            06

## Optimality Conditions for Quadratic Programs

### 4       Optimality Conditions for Quadratic Programs
*Topic 4 of 6 · Serves Learning Objective 3*

### Feasible is not the same as optimal
An investor builds a portfolio that obeys every budget and diversification rule. It is valid, and so are countless others.
Obeying the rules shows nothing about being best. Proving optimality needs the objective and every restriction
weighed at once, and for a constrained quadratic programme that system is the Karush Kuhn Tucker conditions.
For a convex quadratic programme, satisfying them is sufficient for global optimality under the usual regularity
conditions, which turns a judgement into a set of checks.

### The four conditions
With omega the decision vector and the constraints written A omega plus b equal to zero and C omega plus d at
most zero: stationarity, H omega star plus c plus A transpose lambda star plus C transpose mu star equals zero, so
the objective gradient is balanced by the constraint gradients through their multipliers; primal feasibility, the
restriction set restated; dual feasibility, mu star at or above zero under this sign convention; and complementary
slackness, mu i star times C i omega star plus d i equal to zero.
> *THE FOUR CONDITIONS, AND THE QUESTION EACH ONE ANSWERS*
> *CONDITION                               WHAT IT STATES                                WHAT IT CATCHES*
Stationarity                    Hω* + c + ATλ* + CTμ* = 0             A feasible point the objective would rather move away
from
Primal feasibility                    Aω* + b = 0 · Cω* + d ≤ 0             Nothing new. The restriction set restated
Dual feasibility                               μ* ≥ 0                      A shadow value pointing the wrong way
Complementary slackness                          μi*(Ciω* + di) = 0               A price put on a rule with room to spare
> *INACTIVE CONSTRAINT                                                         ACTIVE CONSTRAINT*
Ciω* + di < 0                                                           ≠   Ciω* + di = 0
Slack remains, so μi* = 0. Not shaping the portfolio                        Binding, so μi* may be positive, pricing a larger position
FOR A CONVEX QUADRATIC PROGRAMME
All four holding is sufficient for global optimality, under the usual regularity conditions
*Figure 4.1 The four conditions with the failure each one detects, and complementary slackness read off an inactive and an active constraint.*

### Complementary slackness, read as a business statement
This condition has the clearest meaning. If an inequality is inactive, slack remains and its multiplier is forced to
zero. If it is active, the multiplier may be positive. Suppose a rule caps one asset weight. Below the cap, the cap is
not shaping the answer and its multiplier is zero. Exactly on the cap, it is binding, and the multiplier indicates what
allowing a larger position would be worth. The same reading covers turnover limits and every other inequality.

### Why dual feasibility is more than a sign rule
The multipliers are not bookkeeping. Each measures the marginal effect of relaxing its restriction, subject to the sign
convention, which is why they are called shadow values. Requiring every inequality multiplier to be non-negative is
a consistency check on that value: a negative one would point the wrong way for the inequality it belongs to. The
four conditions therefore do two jobs. They test optimality, and they tell the manager which restrictions drive the
decision and what each is worth.
Optimization Methods for Analytics | Class Notes                                                                                                  07

## Least Squares Estimation as an Optimisation Problem

### Part C: Lesson 3
*Topic 5 of 6 · Serves learning objective 4*

### The same machinery, different decision variables
The Markowitz model chooses portfolio weights, balancing return against risk, with the covariance matrix supplying
a quadratic risk term. The decision problem now changes but the machinery does not. In a regression the unknowns
are the coefficients beta, and the aim is predictions sitting as close as possible to the observed outcomes. Instead
of minimising portfolio risk, least squares minimises squared prediction error, and that loss is itself quadratic in beta.

### Steps one and two: the variables, then the objective
Model an outcome from p explanatory variables. The observations and explanatory variables are already given, so y
and X are fixed inputs, parameters rather than choices, exactly as the covariance matrix was. What the model
chooses is beta, intercept included. Least squares then adds the squared residuals: minimise one half the sum over
i of y i minus x i transpose beta, all squared. The one half keeps the form tidy and does not move the minimiser.
Each residual is linear in beta, so squaring it gives a quadratic.
> *ORDINARY LEAST SQUARES, MAPPED ONTO THE STANDARD FORM*
Step 1 variables           The coefficients β. X and y are fixed inputs, not choices
Step 2 objective           ½∑i(yi − xiTβ)² · each residual is linear in β, so its square is quadratic
Step 3 matrix form         ½‖y − Xβ‖² · expanding leaves quadratic, linear and constant terms
Step 4 read it off         H = XTX and c = −XTy, and XTX is always positive semidefinite
Step 5 solve               ∇f = 0 gives XTXβ = XTy, and where invertible β* = (XTX)−1XTy
> *PORTFOLIO                                                                REGRESSION*
choose ω, the weights                                                    choose β, the coefficients
≈
H is the covariance matrix, and the constraints are the                  H is XTX, and ordinary least squares has no constraints
investment rules
THE POINT OF THE WHOLE LESSON
The normal equations are the stationarity condition of a convex quadratic programme
*Figure 5.1 The five steps from a regression model to the normal equations, and the correspondence with the portfolio problem.*

### Steps three and four: matrix form, and the quadratic programme
With X the design matrix, the objective becomes one half the squared norm of y minus X beta. Expanding gives a
quadratic term in beta, a linear term, and a term in the data alone. The last is constant in beta, so it cannot move the
minimum. Dropping it leaves the standard unconstrained form with H equal to X transpose X and c equal to
minus X transpose y, and X transpose X is always positive semidefinite, so the objective is convex.

### Step five: the normal equations as a stationarity condition
The objective is differentiable and convex, so its gradient can be set to zero. That gradient is X transpose X beta
minus X transpose y, and setting it to zero gives the normal equations, X transpose X beta equals X transpose y.
Where X transpose X is invertible this solves to the closed form every statistics course quotes. The conceptual gain
is worth stating plainly: the coefficients are the optimal solution of a convex quadratic programme, and the
normal equations are its stationarity condition.
Optimization Methods for Analytics | Class Notes                                                                                        08

## Objective Functions in Regression Analysis

### 6      Objective Functions in Regression Analysis
*Topic 6 of 6 · Serves Learning Objective 5*

### The objective translates priorities into a criterion
In the portfolio problem the objective translated the manager's priorities, the trade off between return and risk, into
something measurable. Regression follows the same logic with coefficients in place of weights. An analyst
predicting sales from advertising spend, price and promotional activity is choosing beta, and the question is not
whether a relationship exists but which coefficient values fit best. The objective is what makes best mean
anything.

### From prediction error to an objective, and to a quadratic
For each observation the residual is the gap between what happened and what the model predicted. Ordinary least
squares squares each one and adds them to give the sum of squared errors. The problem then seeks the
coefficients making that total smallest, which turns regression into a decision problem: among all possible coefficient
values, choose the lowest objective. In matrix form the result is the standard quadratic structure with H equal to X
transpose X. Least squares is one of the most important unconstrained quadratic programmes there is.
> *THE OBJECTIVE IS A MODELLING CHOICE, NOT A GIVEN*
SSE(β) = ∑i(yi − xiTβ)²              ·   β* = arg minβ SSE(β)
> *A LOWER SSE TELLS YOU                      A LOWER SSE DOES NOT TELL YOU*
The fit to this data is better       That it will predict better on data it has not seen
Under this penalty on error          That squared error is the right penalty for this decision
At the minimiser of the criterion      That the minimiser is the best business answer
> *WHERE SQUARING HELPS                                                        WHERE IT NEEDS QUESTIONING*
A large miss is genuinely expensive                                         The cost of error is not symmetric
≠
Demand forecasting driving inventory and production                         Under-forecasting and over-forecasting carry different
commitments                                                                 consequences
Optimisation gives regression a formulation and a test: the formulation produces β*, and the test asks whether the objective it minimised
matches the consequences the business faces.
*Figure 6.1 What a lower sum of squared errors does and does not establish, and the asymmetry question behind the choice of criterion.*

### What squared error actually rewards
The objective is not neutral. Squaring penalises a large mistake disproportionately more than a small one,
because the penalty curve steepens as the error grows. That is what is wanted when a large forecasting error is
expensive, as when demand forecasts drive inventory and production commitments. It is less obviously wanted
when several small misses matter more than one large one, or when the cost of being wrong is not symmetric. A
lower total gives a better fit under this criterion, and nothing else.

### From coefficients back to decisions
Least squares returns beta star, the coefficients minimising the chosen criterion. They summarise how the predictors
are associated with the outcome within the model, and predictions built from them support forecasting, allocation,
pricing and planning. Their analytical significance depends on more than the arithmetic being right. It depends on
whether the objective reflects the real consequences of error in the decision at hand. Optimisation therefore
supplies both a formulation of regression and a test of it.
Optimization Methods for Analytics | Class Notes                                                                                               09

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
QUADRATIC PROGRAMMING
Let the objective bend, keep the constraints straight, and one matrix settles the rest

### Part A: Introduction to Quadratic Programming · Lesson 1
> *TOPIC 1                                                            TOPIC 2*
Fundamentals                                                       The quadratic objective
½xTHx + cTx, constraints linear                                    ∇f = Hx + c · ∇²f = H, constant
feasibility: what is allowed                                       definiteness fixes the shape
optimality: which allowed point is best                            diagonal: own effect · off: interaction

### Part B: Optimality in Quadratic Programming · Lesson 2
> *TOPIC 3                                                            TOPIC 4*
Convexity                                                          Optimality conditions
H ≽ 0 ⇒ convex ⇒ local is global                                   stationarity · primal · dual · slackness
definiteness ⇒ uniqueness                                          μi*(Ciω* + di) = 0
feasibility is a separate question                                 multipliers price a binding rule

### Part C: Optimisation and Regression · Lesson 3
> *TOPIC 5                                                            TOPIC 6*
Least squares as a QP                                              The regression objective
decide β, with X and y fixed                                       SSE penalises a large miss harder
H = XTX · c = −XTy                                                 lower SSE = better fit, nothing more
∇f = 0 gives the normal equations                                  the criterion is a choice
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
Feasibility and optimality are               One matrix carries the whole                 A minimised objective is still
different questions                          geometry                                     a chosen objective
The constraints decide what is               For a quadratic the Hessian is H             Least squares returns the
allowed; the objective decides               itself and never varies, so                  coefficients that minimise squared
which allowed decision is best.              definiteness settles the shape in            error, and squared error was a
Primal feasibility is the one                advance: a strict bowl, a bowl with          modelling decision. The
optimality condition that adds               a flat floor, or a saddle. H is a            optimisation is exact; whether it
nothing, because it only restates            covariance matrix, a cost structure          answered the right question is a
the rules.                                   or a loss curvature depending only           judgement the arithmetic cannot
on what is being decided.                    make.
Optimization Methods for Analytics | Class Notes                                                                                      10

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Quadratic Programming QP | A quadratic objective over linear constraints: nonlinear, but structured enough to stay computationally tractable | 1 |
| Standard form | Minimise one half x transpose H x plus c transpose x subject to A x plus b equal to zero and C x plus d at most zero | 1, 2 |
| H the curvature matrix | The symmetric matrix carrying the quadratic part. For a quadratic it is also the Hessian, and it does not vary with x | 1, 2 |
| Feasible region | The points satisfying every restriction. A point outside it is no answer whatever its objective value | 1, 3 |
| Feasibility against optimality | Feasibility asks which decisions are allowed and is settled by the constraints; optimality asks which allowed decision is best and is settled by the objective | 1, 4 |
| Positive definite H ≻ 0 | Every direction curves upward strictly, so the objective is strictly convex and the unconstrained minimum is unique | 2, 3 |
| Positive semidefinite H ≽ 0 | Convex, but possibly flat in some direction, so every local minimum is global without the answer being unique | 2, 3 |
| Indefinite H | Positive curvature one way, negative another. Convexity is lost and a stationary point may be a saddle | 2, 3 |
| Off-diagonal entries of H | The interactions, producing cross terms. In a portfolio they are the covariances, which is why risk is quadratic at all | 2 |
| Convexity | A straight line joining two points on the function never falls below it. For a quadratic, H positive semidefinite is the test | 3 |
| Convex quadratic | A convex objective over a convex feasible region. Linear constraints always programme                             supply the second | 3 |
| Karush Kuhn Tucker | The four conditions characterising a constrained optimum. For a convex conditions                            quadratic programme they are sufficient for global optimality under the usual regularity conditions | 4 |
| Stationarity | The objective gradient at the candidate optimum is balanced by the constraint gradients through their Lagrange multipliers | 4 |
| Dual feasibility | Every inequality multiplier is zero or above, under the convention that inequalities are written as at most zero | 4 |
| Complementary slackness | Each inequality multiplier times its own slack is zero, so an inactive restriction has a multiplier of zero and only a binding one may be positive | 4 |
| Lagrange multiplier shadow | The marginal effect of relaxing a restriction. A positive one on a binding cap value                                 prices a larger position | 4 |
| Normal equations | X transpose X beta equals X transpose y: the stationarity condition of the least squares quadratic programme, and the source of the closed form | 5 |
| Sum of squared errors SSE | The least squares objective. Quadratic in beta because each residual is linear in beta, and convex because X transpose X is positive semidefinite | 5, 6 |
| Optimization Methods for Analytics \| Class Notes | 11 | 11 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** What makes a problem a quadratic programme rather than a linear one?
> A quadratic objective over linear constraints. The constraints are unchanged from Linear Programming; only the
> objective may carry a quadratic term. Topic 1
**Q2.** Why is portfolio risk quadratic rather than linear?
> Because it depends on how asset returns move together, not only on individual variances. Those covariances produce x
> transpose Sigma x. Topic 1
**Q3.** A portfolio satisfies every constraint. What has been established, and what has not?
> It is feasible, so it is allowed. Nothing about being allowed makes it the best allowed decision. Topics 1 and 4
**Q4.** Write the gradient and the Hessian of a quadratic objective, and say which one moves.
> Gradient H x plus c, which varies with x. Hessian H, which does not, so the curvature is fixed before any iteration runs.
> Topic 2
**Q5.** The gradient is zero at a point. Is that point a minimum?
> Not necessarily. Positive definite H makes it the unique global minimum, positive semidefinite H allows one that may not
> be unique, and indefinite H allows a saddle. Topic 2
**Q6.** Why is the portfolio problem convex without anything being assumed?
> A covariance matrix is positive semidefinite by construction, so the risk term is convex, and linear constraints
> always give a convex feasible region. Topic 3
**Q7.** Does a convex objective guarantee that a solution exists?
> No. Convexity describes the objective. Whether an allowed point exists is settled by the constraints. Topic 3
**Q8.** Name the four optimality conditions, and say which adds nothing new.
> Stationarity, primal feasibility, dual feasibility and complementary slackness. Primal feasibility adds nothing, because it
> only restates the constraints. Topic 4
**Q9.** An upper limit on one asset weight is not reached at the optimum. What is its multiplier?
> Zero. Complementary slackness forces it: the restriction has slack, so it is not shaping the answer and cannot be given a
> price. Topic 4
**Q10.** Map ordinary least squares onto the standard quadratic form.
> H equals X transpose X and c equals minus X transpose y, with no constraints. The data-only term is constant in
> beta. Topic 5
**Q11.** Why is a stationary point of the least squares objective automatically a global minimum?
> Because X transpose X is always positive semidefinite, so the objective is convex. Topic 5
**Q12.** One model has a lower sum of squared errors than another. Is it the better model?
> It is the better fit to this data under this criterion, and that is all. Squared error penalises a large miss
> disproportionately, which suits some decisions and not others. Topic 6
> Optimization Methods for Analytics | Class Notes                                                                                  12
