# Module 10: Primal-Dual Optimisation Methods

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Six topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** Foundations of duality · Lesson 1
  - **1.** Primal and dual optimisation problems
  - **2.** Complementary slackness and optimality
- **Part B.** Primal-dual algorithms · Lesson 2
  - **3.** Fundamentals of primal-dual optimisation
  - **4.** Search strategies and algorithmic framework
- **Part C.** Computational performance · Lesson 3
  - **5.** Convergence and computational efficiency
  - **6.** Comparative analysis of primal, dual, and primal-dual methods

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
This module introduces Primal-Dual Optimisation Methods, which use information from both primal and dual formulations to solve constrained
optimisation problems efficiently. It covers the relationship between primal and dual problems, complementary slackness and primal-dual
search strategies, and how primal-dual algorithms affect convergence, computational efficiency and numerical stability, particularly for large-
scale problems.
Lesson 1 sets out the two views of one problem, using electricity demand, prices and grid limits as the running example: the primal chooses
the decisions, the dual values the constraints, and duality and complementary slackness connect them. Lesson 2 turns those connections into
an algorithm that updates decisions and multipliers together, measures progress with residuals, and chooses each move through a search
strategy. Lesson 3 separates convergence from computational efficiency and compares primal, dual and primal-dual approaches. The primal
says what plan to choose; the dual says what the limits on it are worth; a primal-dual method uses both.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the relationship between primal and dual optimisation problems.
2. Interpret complementary slackness and optimality conditions.
3. Apply the principles of primal-dual optimisation algorithms.
4. Compare primal, dual, and primal-dual solution approaches.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | The primal and the dual; shadow prices; weak and strong duality; the electricity market | 1 · Foundations of duality | LO 1 |
| 2 | Slack and multipliers; binding constraints; the conditions for optimality | 1 · Foundations of duality | LO 2 |
| 3 | Primal and stationarity residuals; a basic primal-dual update; when to stop | 2 · Primal-dual algorithms | LO 3 |
| 4 | Direction, step and merit; active-set, Newton-type and interior-point strategies | 2 · Primal-dual algorithms | LO 3 |
| 5 | What convergence means; what computational efficiency counts; a fair comparison | 3 · Computational performance | LO 4 |
| 6 | Primal, dual and primal-dual approaches set side by side, and how to choose Optimization Methods for Analytics \| Class Notes                                                                                               03 | 3 · Computational performance | LO 4 |

## Primal and Dual Problems

### Part A: Lesson 1
Primal and Dual Optimisation Problems
*Topic 1 of 6 · Serves learning objective 1*

### One decision problem, two connected views
On a very hot evening, demand rises as air conditioners switch on, supplying extra power becomes more expensive, and some consumers
shift or reduce their use as prices change. The grid operator must still respect limits on generation, line capacity and voltage, so a plan that
looks cheap for consumers may not be practical for the grid. The primal problem helps decide how much electricity is used or supplied; the
dual problem helps explain the value of the constraints that shape those decisions.

### What each problem represents
The primal is the original decision task. Its variables are the choices available, such as generation levels and flexible demand; its objective
might be minimising total operating cost; its constraints include inequalities, such as staying below capacity, and equalities, such as power
balance. The primal solution gives the best feasible decisions but does not, by itself, explain the economic value of each constraint.
The dual is derived from the primal and gives each primal constraint a dual variable, often read as a shadow price: an estimate of how the
optimal objective would change if that limit were relaxed slightly. In a linear programme the relationship is systematic: the coefficient matrix is
transposed and the roles of the objective coefficients and resource limits are exchanged, with signs and directions set by the standard form.
> *TWO VIEWS OF THE SAME ELECTRICITY PROBLEM*
> *PRIMAL                                                                            DUAL*
What plan to choose                                                               What the limits are worth
Generation, consumption and demand response, chosen to minimise                   A value on each constraint, such as power balance or line capacity,
cost within capacity and network limits                                           read as a shadow price
> *CONNECTION                                    WHAT IT SAYS*
Weak duality                                  A feasible dual solution bounds the value of a feasible primal minimisation
Strong duality                                Under suitable conditions, the optimal primal and dual values are equal
Complementary slackness                       A constraint's slack and its dual value cannot both be strictly positive
*Figure 1.1 The primal and dual views of the electricity example, and the three relationships that connect them.*

### How the two are connected
Weak duality says a feasible dual solution bounds the objective of a feasible primal minimisation, which helps judge candidate solutions.
Strong duality says that, under suitable conditions, the optimal primal and dual values are equal. Complementary slackness adds a further
link: a constraint's slack and its dual value cannot both be strictly positive. In the electricity example, the dual values on balance and capacity
constraints help explain why power costs more at one place or time than another, for instance when a heavily used line becomes a bottleneck
at peak demand.
Optimization Methods for Analytics | Class Notes                                                                                                               04

## Complementary Slackness

### 2      Complementary Slackness and Optimality
*Topic 2 of 6 · Serves Learning Objective 2*

### Slack and its multiplier
Take an inequality constraint in a minimisation problem, a function of the decisions that must be no greater than zero. Satisfied with room to
spare, it has positive slack. Its dual multiplier is the value attached to it in the dual. Complementary slackness says the multiplier times the
constraint expression equals zero, equivalently that the multiplier times the slack is zero (Figure 2.1). So positive slack forces a zero multiplier,
and a positive multiplier requires the constraint to be binding.

### Binding and non-binding constraints
Let a factory's power use be p and its daily capacity K, so p must not exceed K and the slack is K minus p. If use is below capacity, the slack is
positive and the multiplier must be zero: unused capacity has no marginal value at that solution. That is a statement about the optimum, not a
claim that capacity is never useful. If the multiplier is positive, the limit is fully used, and a small relaxation may improve the objective locally,
subject to the model and its sign convention. The converse does not hold: a binding constraint can still have a zero multiplier when it does not
affect the objective at the margin, so economic value cannot be read from binding status alone.
> *COMPLEMENTARY SLACKNESS FOR THE FACTORY'S CAPACITY LIMIT*
p−K≤0          λ≥0      λ(K − p) = 0
> *AT THE SOLUTION                                        WHAT FOLLOWS*
K − p > 0, capacity unused                             λ = 0: the limit has no marginal value at this solution
λ>0                                                    p = K: the limit is binding, and relaxing it may help locally
p = K, binding                                         λ may still be zero; binding status alone does not show value
Optimality needs all three primal feasibility, dual feasibility and complementary slackness together establish optimality for a primal-dual pair in standard
linear programming
*Figure 2.1 The capacity constraint, its multiplier and the complementary slackness condition, read in both directions.*

### Part of a set of conditions
Complementary slackness is not a stand-alone test. Primal feasibility means the schedule obeys its production and capacity constraints; dual
feasibility means the multipliers satisfy the dual's requirements. In linear programming, the conditions also link primal variables to slack in the
dual constraints. When both solutions are feasible and complementary slackness holds, the pair is optimal in the standard linear programming
framework, and the primal and dual objective values meet. Always verify feasibility before concluding optimality, and use the multiplier together
with operational and market information.
Optimization Methods for Analytics | Class Notes                                                                                                                   05

## Primal-Dual Fundamentals

### Part B: Lesson 2
Fundamentals of Primal-Dual Optimisation
*Topic 3 of 6 · Serves learning objective 3*

### Decisions and constraint values, together
A factory's first schedule may be too expensive or break a power limit. A primal-dual algorithm changes the schedule, the primal step, and
uses information about constraint violations to update the multipliers, the dual step, repeating both while it checks progress towards feasibility
and optimality. Rather than solving the decision problem and interpreting the constraints afterwards, it works with both throughout.

### Measuring progress with residuals
The primal residual records violations of the primal constraints: for an equality h of x equal to zero, any non-zero value is an error of known
size and direction. The stationarity residual measures how far the gradient of the Lagrangian, the objective plus the constraint terms
weighted by multipliers, is from zero. Reducing both moves the algorithm towards a feasible, optimal solution. In a basic method for equality
constraints, the primal step moves x against the Lagrangian gradient with step size alpha, and the dual step moves the multiplier with the
constraint residual, step size beta (Figure 3.1). This is an illustration, not a universal formula; advanced methods use Newton systems,
quadratic subproblems or interior-point updates.
> *A BASIC PRIMAL-DUAL UPDATE FOR H(X) = 0*
L(x, λ) = f(x) + λTh(x)       xk+1 = xk − α∇xL(xk, λk)        λk+1 = λk + βh(xk)
> *CHECK BEFORE STOPPING                          WHAT IT ASKS*
Primal residual                                Are the constraints, such as production and capacity, satisfied?
Stationarity residual                          Is the Lagrangian gradient close enough to zero?
Multiplier signs                               Do inequality multipliers obey their sign restrictions?
Complementary slackness                        Is each multiplier consistent with its constraint's slack?
*Figure 3.1 The Lagrangian, a basic alternating primal and dual update, and the four checks a stopping rule must pass.*

### Inequalities, and when to stop
Capacity is written p minus K at most zero, with a multiplier that must be nonnegative and complementary slackness linking it to unused
capacity. A lower bill is encouraging but not enough. The algorithm stops only when the schedule meets its requirements, stationarity holds
within tolerance, the multipliers obey their signs and complementary slackness holds. If an important residual stays large, it must not declare
success just because the objective has stopped changing; step sizes and scaling affect both stability and speed.
Optimization Methods for Analytics | Class Notes                                                                                                 06

## Search Strategies

### 4       Search Strategies and Algorithmic Framework
*Topic 4 of 6 · Serves Learning Objective 3*

### Direction, step and merit
Moving electricity use into a cheaper hour may cut cost but exceed that hour's capacity; a large step may break a constraint and a small one
may progress slowly. A search direction d proposes how x should change, and the step size alpha controls how far: x k plus one equals x k
plus alpha d k. A merit function weighs the objective against constraint violation, for example f of x plus rho times the one-norm of h of x,
where rho is a penalty weight. If a candidate performs poorly, the algorithm shortens the step or chooses another direction.

### Three ways of handling constraints
Active-set methods focus on constraints that are binding or likely to bind; an hourly capacity constraint is active when use reaches the limit,
and the active set changes when another hour reaches its cap. Newton-type methods use derivative and curvature information to build a
local approximation, often taking the step from a linearised system of optimality conditions, equivalently a local quadratic problem; they can be
fast near a solution but may need safeguards against poor scaling. Interior-point methods keep the search inside the feasible region: a slack
variable makes p t plus s t equal K t with s t positive, a logarithmic barrier stops the slack reaching zero too early, and the barrier parameter mu
is reduced as the method approaches the solution, with primal, dual and slack variables updated together.
> *THE STEP, THE MERIT TEST AND THREE FRAMEWORKS*
xk+1 = xk + αdk     Φ(x) = f(x) + ρ‖h(x)‖1      pt + st = Kt, st > 0, barrier −μ Σt log(st)
> *FRAMEWORK                       HOW IT HANDLES CONSTRAINTS                                        MAY SUIT*
Active-set                      Concentrates on constraints that are binding or likely to         Problems where binding constraints are easy to
bind                                                              identify
Newton-type                     Linearised optimality conditions, using curvature                 Fast progress near a suitable solution, with
safeguards
Interior-point                  Slack variables kept positive by a barrier, with mu reduced       Many inequality constraints and large problems
*Figure 4.1 The update and merit function that judge each move, and the three frameworks compared in the lesson.*

### Choosing a strategy
There is no universally best strategy. Active-set methods may suit problems where the binding constraints can be identified efficiently; interior-
point methods can be attractive with many inequality constraints; Newton-type methods exploit curvature but may need regularisation or line-
search safeguards. Scaling matters throughout, and a stopping rule should examine feasibility and optimality residuals, not just changes in
cost.
Optimization Methods for Analytics | Class Notes                                                                                                           07

## Convergence and Efficiency

### Part C: Lesson 3
Convergence and Computational Efficiency
*Topic 5 of 6 · Serves learning objective 4*

### What convergence means
An algorithm generates a sequence of candidate solutions, or iterates. Convergence means they approach a solution or satisfy suitable
stopping tolerances. For constrained problems that requires more than a better objective: equality residuals near zero, Lagrangian stationarity
within tolerance, and for inequalities the right multiplier signs and complementary slackness. A nearly unchanged electricity bill may simply
mean the method has stalled, so objective stability is read alongside the feasibility and optimality residuals.

### What efficiency counts
Computational efficiency is the total resource used to reach an acceptable solution, not the number of iterations. A simple update is cheap
but may need many repetitions; a Newton-type primal-dual step may solve a large linear system and cost more, even if it cuts the iteration
count. For large models, matrix factorisation and memory can dominate. Record runtime, memory, and function, gradient and constraint
evaluations where possible.
TWO QUESTIONS, KEPT SEPARATE
> *CONVERGENCE                                                                      EFFICIENCY*
Has it met the conditions?                                                       What did it cost?
Primal residual rp = h(x), stationarity residual rd = ∇xL(x, λ), plus signs      Iterations, objective and gradient evaluations, constraint and linear-
and complementarity for inequalities                                             system work, runtime and memory
> *ORDER         A FAIR COMPARISON FOR ELECTRICITY SCHEDULING*
1         Use the same model, hardware, tolerances and stopping rules for every method
2         Confirm each schedule meets production and capacity requirements
3         Only then compare cost, iterations, runtime, memory and evaluations
4         Inspect residuals, and test sensitivity to prices and demand
*Figure 5.1 The measures of convergence and of efficiency, and the order in which a fair comparison applies them.*

### A fair comparison
Compare methods on the same model, hardware, tolerances and stopping rules, or the differences may reflect the setup rather than the
method. Check first that every candidate schedule meets production and capacity requirements, and compare final costs only after feasibility is
confirmed. Inspect residuals rather than cost alone, and test how the solution responds to changes in prices or demand, which matters near
peak capacity. A low-cost schedule that breaks a power limit cannot be used, and a method with fewer iterations may still take longer if each
step is expensive. The aim is a reliable, sufficiently accurate solution at reasonable cost.
Optimization Methods for Analytics | Class Notes                                                                                                                 08

## Comparing the Approaches

### 6      Comparative Analysis of Primal, Dual, and Primal-Dual Methods
*Topic 6 of 6 · Serves Learning Objective 4*

### Three ways to organise one search
A factory wants a lower bill but cannot move everything to the cheapest hour, because production requirements and power capacity limit its
choices. The primal approach asks for the best feasible schedule; the dual asks what the limits are worth at the margin; the primal-dual
approach considers both together. These are not three business problems but three ways to organise the search for one solution.

### What each approach does
A primal method starts from the decisions, here electricity use in each period, and changes the schedule to lower cost. Some primal methods
keep feasibility at every iteration; others allow temporary violations and penalise them. It is easy to explain, and its difficulty depends on how
hard feasibility is to maintain.
A dual method focuses on the constraints. The multiplier on a capacity limit indicates the marginal value of relaxing it; a positive multiplier
signals scarce capacity, and a non-binding limit has a zero multiplier by complementary slackness. This helps managers judge capacity
investments, but dual values are not the schedule, which may still need to be recovered or checked. A primal-dual method updates the
schedule and the capacity values together, reducing primal and dual residuals; it can be effective for structured problems, though its
calculations may be more involved than a simple primal update.
> *THREE APPROACHES TO THE FACTORY'S SCHEDULE*
> *APPROACH                   WORKS WITH                                 STRENGTH                                    LIMITATION*
Primal                     The schedule and its objective value       Direct, and easy to explain                 Depends on how hard feasibility is
to maintain
Dual                       Multipliers on the constraints             Values scarce capacity for decisions        The schedule may still need
on investment                               recovering or checking
Primal-dual                Both, through primal and dual              Joint progress towards optimality on        Calculations can be more involved
residuals                                  structured problems
Tendencies, not rules match the method to the model structure and the decision it must support, and check feasibility, accuracy, runtime and stability
*Figure 6.1 The three approaches compared on what they work with, what they offer and where they struggle.*

### Choosing between them
Choose the primal view when the main need is a usable schedule, the dual when managers need to value scarce capacity, and primal-dual
when decisions and multipliers must be solved together. These are tendencies, not rules: compare runtime, iterations and numerical stability,
check feasibility and accuracy, and weigh interpretability when results must guide operations.
Optimization Methods for Analytics | Class Notes                                                                                                             09

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *MODULE 10 ON ONE PAGE, PRIMAL-DUAL OPTIMISATION METHODS*
ONE PROBLEM, TWO CONNECTED VIEWS
The primal chooses the plan, the dual values the limits, and a primal-dual method improves both together

### Part A: Foundations of Duality · Lesson 1
> *TOPIC 1                                                                            TOPIC 2*
Primal and dual problems                                                           Complementary slackness
decisions against constraint values                                                λ(K − p) = 0
shadow prices on balance and capacity                                              slack forces a zero multiplier
weak duality bounds, strong duality equates                                        binding does not always mean valuable

### Part B: Primal-Dual Algorithms · Lesson 2
> *TOPIC 3                                                                            TOPIC 4*
Primal-dual fundamentals                                                           Search strategies
primal and stationarity residuals                                                  direction, step, merit function
update x and λ together                                                            active-set, Newton-type, interior-point
stop on all conditions, not on cost                                                no strategy is best for every model

### Part C: Computational Performance · Lesson 3
> *TOPIC 5                                                                            TOPIC 6*
Convergence and efficiency                                                         Comparing the approaches
a still bill may mean a stall                                                      primal for a usable schedule
count total work, not iterations                                                   dual for valuing scarce capacity
check feasibility before cost                                                      primal-dual when both are needed
> *FOUR THREADS THAT RUN THROUGH THE WHOLE MODULE*

### Every limit has a price
The dual makes the value of each constraint explicit, and complementary slackness says when that value is zero.

### Cost alone proves nothing
A cheaper schedule may break a limit or come from a stalled method; feasibility and optimality residuals decide.

### Moves are proposed, then judged
Direction, step and a merit function, organised by an active-set, Newton-type or interior-point framework.

### Fit the method to the model
Compare fairly on the same model and tolerances, and choose by structure, scale and the decision the result must support.
Optimization Methods for Analytics | Class Notes                                                                                             10

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Primal problem | The original decision problem: decision variables, objective and constraints | 1 |
| Dual problem | The connected formulation that gives each primal constraint a dual variable | 1 |
| Dual variable (multiplier) | The value attached to a primal constraint in the dual or the Lagrangian | 1, 2 |
| Shadow price | How the optimal objective would change if a constraint limit were relaxed slightly | 1 |
| Weak duality | A feasible dual solution bounds the objective of a feasible primal minimisation | 1 |
| Strong duality | Under suitable conditions, the optimal primal and dual objective values are equal | 1 |
| Slack | The unused room in an inequality constraint, such as capacity K minus power use p | 2 |
| Binding constraint | A constraint that holds exactly at equality at the solution | 2 |
| Complementary slackness | A constraint's slack and its multiplier cannot both be strictly positive; their product is zero | 2 |
| Primal and dual feasibility | The schedule obeys its constraints; the multipliers satisfy the dual's requirements | 2, 3 |
| Lagrangian | The objective plus the constraint terms weighted by their multipliers | 3 |
| Primal residual | The size of the constraint violations at the current point, such as h of x | 3, 5 |
| Stationarity residual | How far the gradient of the Lagrangian with respect to x is from zero | 3, 5 |
| Merit function | A score that weighs the objective against constraint violation, such as f plus rho times the residual norm | 4 |
| Active-set method | A strategy that concentrates on constraints that are binding or likely to bind | 4 |
| Newton-type method | A strategy that uses derivative and curvature information to build a local approximation | 4 |
| Interior-point method | A strategy that keeps slack variables positive with a logarithmic barrier whose parameter is reduced | 4 |
| Barrier parameter | The weight mu on the logarithmic barrier, reduced as the interior-point method approaches the solution | 4 |
| Iterate | One candidate solution in the sequence an algorithm generates | 5 |
| Convergence | The iterates approach a solution or satisfy suitable stopping tolerances, including feasibility and optimality checks | 5 |
| Computational efficiency | The total resource used to reach an acceptable solution: runtime, memory and evaluations | 5 |
| Optimization Methods for Analytics \| Class Notes | 11 | 11 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** What does the primal decide in the electricity example, and what does the dual add?
> The primal decides generation and flexible demand within network limits; the dual puts a value on each constraint, such as power balance or line
> capacity. Topic 1
**Q2.** State weak and strong duality for a minimisation problem.
> Weak: a feasible dual solution bounds the value of a feasible primal solution. Strong: under suitable conditions, the optimal primal and dual values
> are equal. Topic 1
**Q3.** The factory finishes the day using less than its capacity K. What is the capacity multiplier, and why?
> Zero. The slack K minus p is positive, and complementary slackness requires the multiplier times the slack to be zero. Topic 2
**Q4.** A constraint is binding. Must its multiplier be positive?
> No. A binding constraint can still have a zero multiplier when it does not affect the objective at the margin, so value cannot be read from binding status
> alone. Topic 2
**Q5.** What three conditions together establish optimality for a primal-dual pair in linear programming?
> Primal feasibility, dual feasibility and complementary slackness. Topic 2
**Q6.** What do the primal and stationarity residuals measure?
> The primal residual measures constraint violation; the stationarity residual measures how far the Lagrangian gradient is from zero. Topic 3
**Q7.** The electricity bill has stopped changing. Can the algorithm stop?
> Not on that basis. It stops only when feasibility, stationarity, multiplier signs and complementary slackness hold within tolerance; an unchanged
> bill may mean the method has stalled. Topics 3, 5
**Q8.** What does a merit function do?
> It weighs the objective against constraint violation, for example f of x plus rho times the norm of h of x, so candidate steps can be compared on
> both. Topic 4
**Q9.** How does an interior-point method handle the capacity constraint?
> It adds a slack so that p plus s equals K with s positive, uses a logarithmic barrier to keep s away from zero, and reduces the barrier parameter as it
> approaches the solution. Topic 4
**Q10.** Method A needs fewer iterations than Method B. Is A more efficient?
> Not necessarily. A Newton-type step may solve a large linear system; compare runtime, memory and evaluations on the same model and tolerances.
> Topic 5
**Q11.** Why compare final costs only after checking feasibility?
> Because a low-cost schedule that breaks a power limit cannot be used as an operating plan. Topic 5
**Q12.** When is a dual method especially informative, and what is its limitation?
> When scarce capacity must be valued, for example for investment decisions; but dual values are not the schedule, which may still need to be
> recovered or checked. Topic 6
> Optimization Methods for Analytics | Class Notes                                                                                                                12
