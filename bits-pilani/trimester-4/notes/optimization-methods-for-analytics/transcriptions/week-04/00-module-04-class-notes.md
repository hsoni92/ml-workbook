# Module 4: Unconstrained Optimisation

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Six topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** Foundations of unconstrained optimisation · Lesson 1
  - **1.** Introduction to unconstrained optimisation problems: costs inside the objective
  - **2.** Objective functions and stationary points: where marginal benefit meets marginal cost
- **Part B.** First-order and second-order conditions · Lesson 2
  - **3.** First-order conditions for optimality: three steps, and a candidate
  - **4.** Second-order conditions: curvature, and classifying the candidate
- **Part C.** Convexity and optimality · Lesson 3
  - **5.** Convex sets and convex functions: what the shape of the problem guarantees
  - **6.** Convexity and global optimality: the argument that ends the search

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
This module introduces unconstrained optimisation: finding the best value of a decision variable when no explicit
constraint is written beneath the objective function. The absence of constraints does not mean resources are free.
Their cost is folded into the objective itself, so a budget limit becomes an economic trade-off between the revenue
more spending earns and the financing it requires.
The module builds one analytical test at a time. The objective function states what success means; the first
derivative locates the stationary points where it stops rising or falling; the second derivative classifies each one as a
maximum, a minimum or neither; and convexity decides whether the answer found nearby is also the best available
anywhere. One example runs through all six topics. A start-up has to choose a marketing budget, and by the final
page the same figure of ₹75 lakh has been located, classified and then proved to be the global optimum.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the fundamental principles of unconstrained optimisation and their applications in analytical decision- making.
2. Apply first-order conditions to identify candidate optimal solutions for unconstrained optimisation problems.
3. Utilise second-order conditions to distinguish between local minima, local maxima, and saddle points.
4. Analyse the role of convexity in determining solution properties and guaranteeing optimality.
5. Solve unconstrained optimisation problems and interpret their solutions within practical decision-making contexts.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Costs inside the objective, why the unconstrained case comes first | 1 · Foundations | LO 1 |
| 2 | Objective functions, slope, stationary points, marginal benefit equals marginal cost | 1 · Foundations | LO 1, 2 |
| 3 | The First-Order Condition in three steps, and why a stationary point is only a candidate | 2 · Optimality conditions | LO 2 |
| 4 | The Second-Order Condition, curvature, and the three start-ups that share one stationary point | 2 · Optimality conditions | LO 3 |
| 5 | Convex sets, convex and concave functions, and what the shape guarantees | 3 · Convexity and optimality | LO 4 |
| 6 | Local against global optimality, the four step argument, and solution quality Optimization Methods for Analytics \| Class Notes                                                                                 03 | 3 · Convexity and optimality | LO 4, 5 |

## Introduction to Unconstrained Optimisation Problems

### Part A: Lesson 1
*Topic 1 of 6 · Serves learning objective 1*

### A budget limit, or a better question
A start-up has to decide how much to spend on marketing. The obvious model caps it: spending must not exceed
₹50 lakh. That settles the arithmetic but answers the wrong question, because the cap is an administrative line
rather than an economic one. The better question is how much is worth spending when capital has a known cost.

### Constraints absent, resources still costly
An unconstrained optimisation problem maximises or minimises a mathematical function with no explicit restriction
written beneath it — no budget limit, no production capacity, no resource ceiling. That is not a claim that resources
are unlimited. Their cost has been moved inside the objective function, so a limit that was imposed becomes a
trade-off that is priced. The philosophy runs through economics, finance and engineering alike.
> *A CAP REMOVED, A COST PRICED IN: THE SAME DECISION, MODELLED HONESTLY*
> *CONSTRAINED FRAMING                                                       UNCONSTRAINED FRAMING*
Spending must not exceed ₹50 lakh                                         How much is worth spending when capital has a
A limit imposed from outside; it answers what is permitted,      →        cost?
not what is worth spending                                                The financing cost sits inside C of x, so the limit becomes
an economic trade-off
maximise       P(x)     =   R(x) − C(x)         ·     nothing written beneath it
x decision vector            Every variable the decision-maker controls; here, marketing expenditure
C(x) total cost              Advertising spend and the interest on the funds borrowed to pay for it
> *WHY THE UNCONSTRAINED CASE COMES FIRST*
Gradient Descent, Newton's Method and machine learning training all begin here
*Figure 1.1 The budget cap replaced by a priced trade-off, and what each term of the objective carries.*

### Why the unconstrained case is studied first
Real problems do carry constraints, so beginning without them needs justification. Almost every optimisation
algorithm met later is built here first: Gradient Descent, Newton's Method and the training procedures behind
machine learning all begin with an objective function that has nothing written beneath it. Many business decisions fit
the framework unaltered too — the advertising budget, the price of a product, the research and development spend
— because each is governed by diminishing returns and rising costs rather than by a fixed ceiling.

### The problem, written down
Formally the problem states one objective function and nothing else: minimise a cost, or maximise a profit, utility or
performance measure, over the decision vector x of every variable the decision-maker controls. No equality or
inequality constraint appears below it, so the problem is defined entirely by the behaviour of the objective.
For the start-up, x is marketing expenditure and the objective is net profit, P of x equals R of x minus C of x. C of x
carries the advertising spend and the interest on the borrowed funds together, which is exactly why no separate
budget constraint is required. Solving it means understanding how a change in x moves P, which leads directly to
derivatives, stationary points and optimality conditions.
Optimization Methods for Analytics | Class Notes                                                                                             04

## Objective Functions and Stationary Points

### 2       Objective Functions and Stationary Points
*Topic 2 of 6 · Serves Learning Objectives 1 and 2*

### What the objective function states
Every optimisation problem begins by defining exactly what success means, and the objective function is that
definition written mathematically: profit to be maximised, cost to be minimised, delivery time shortened, customer
satisfaction raised. In the start-up's case profit depends on marketing expenditure, since more advertising lifts sales
while simultaneously raising costs. One relationship therefore holds both effects of the same decision, which makes
the objective function a quantitative statement of a managerial goal.

### Slope, and the point where it vanishes
Moving along the objective function, the slope reports continuously whether the function is rising or falling. At one
location it becomes exactly zero. That location is a stationary point, so called because the function momentarily
stops increasing and stops decreasing.

### Marginal benefit equals marginal cost
Read managerially, the point is easy to recognise. Early increases in the budget expand awareness sharply and
profit climbs; as spending continues the market saturates and each additional rupee buys a smaller gain. The
stationary point is where the revenue earned by one more rupee exactly equals the advertising and financing cost of
that rupee — marginal benefit equals marginal cost. Beyond it, cost grows faster than benefit.
> *WHERE ONE MORE RUPEE STOPS PAYING FOR ITSELF*
P′(x)    =    R′(x) − C′(x)        =    0     ⇒    R′(x)      =   C′(x)
slope > 0 profit rising                      slope = 0 stationary point                         slope < 0 profit falling
each rupee still earns more than it costs                                                                 cost now outruns the revenue it buys
Local maximum                 A peak: the profit case, where the curve rises into the point and falls away from it
Local minimum                 A valley: the cost case, where the curve falls into the point and rises away from it
Flat turning point            Neither: the curve levels off, then continues in the same direction
THE MANAGERIAL READING
Marginal benefit equals marginal cost · the slope alone cannot say which of the three shapes has been found
*Figure 2.1 The first derivative across the profit curve, the condition it produces, and the three shapes a stationary point can take.*

### The same statement, derived
Profit is revenue minus cost, so the derivative of profit is the derivative of revenue minus the derivative of cost.
Setting P prime of x equals zero therefore gives R prime of x equals C prime of x: marginal revenue equals
marginal cost. Where marginal revenue is the larger, further spending still adds profit; where marginal cost is, it
removes profit. At the stationary point there is no incentive to move the expenditure either way.

### The shape of the curve, and a warning
Plotting expenditure against profit makes this visible. The curve first rises, so the derivative is positive; it reaches its
highest value, where the slope is exactly zero; past that point advertising earns little while costs keep climbing, so
profit declines and the slope turns negative.
Not every stationary point looks like that peak. Some are valleys, the lowest point of a cost function; others are flat
turning points that are neither. Locating one identifies a candidate and no more; deciding which of the three it is
requires the second derivative, the subject of the next lesson.
Optimization Methods for Analytics | Class Notes                                                                                                    05

## First-Order Conditions for Optimality

### Part B: Lesson 2
*Topic 3 of 6 · Serves learning objective 2*

### The condition, in three steps
Every business reaches a point at which one more unit of spending earns less than the unit before it while costs
keep climbing. Locating it exactly, rather than by intuition, is the work of the First-Order Condition, which runs in
three steps: define the objective function, differentiate it with respect to the decision variable, and identify the
candidate optimum. The start-up's objective is already written, so the work begins at the second step.

### What the zero means in business terms
Setting P prime of x equals zero finds the expenditure at which the slope of the profit function is flat — where the
revenue earned by one more rupee exactly equals its cost, marginal revenue equal to marginal cost. Short of it,
spending still improves profit; beyond it, cost outweighs benefit.
₹75 lakh, and the weight of one word
Suppose the derivative vanishes at a marketing budget of ₹75 lakh. At first sight that is the answer. A zero
derivative says only that profit has stopped changing there, not whether profit is at its highest, at its lowest or merely
flat. The point is a candidate optimum — under consideration for the role, not yet appointed to it. Like a job
candidate, it must pass a further test before the title is awarded.
> *THREE STEPS TO A CANDIDATE · AND THREE FIRMS THAT REACH THE SAME ZERO*
STEP 1 STEP 2 STEP 3
Define the objective                               Differentiate it                                    Identify the candidate
→                                                   →
P(x) = R(x) − C(x), with x the                     Calculus in place of intuition and                  Solve P′(x) = 0; here it holds at ₹75
marketing expenditure                              trial and error                                     lakh
Start-up A                    Same zero derivative · the highest profit available
Start-up B                    Same zero derivative · the lowest profit available
Start-up C                    Same zero derivative · neither a maximum nor a minimum
> *THE FLAT CASE, IN ONE VARIABLE AND IN SEVERAL*
f′(x) = 3x² is zero at x = 0 yet f(x) = x³ still rises: a stationary point of inflection, a saddle point in several variables
*Figure 3.1 The three steps of the First-Order Condition, the three firms that satisfy it identically, and the flat case that satisfies it without being*
an optimum.

### Three start-ups, one identical result
Three companies each analyse their own profit function and each find a first derivative of zero, so by this condition
the result is identical. The outcomes are not: one has located the highest profit available, the second has
unknowingly located the lowest, and the third a point that is neither. Only one is a decision worth implementing.

### The flat point that goes nowhere
Take f of x equals x cubed. Its derivative, three x squared, is zero at x equals zero, yet the function keeps rising on
both sides: the curve flattens for an instant, then continues in the same direction. In one variable this is a stationary
point of inflection; in several variables the analogue is a saddle point. The condition says where to investigate,
not where to stop.
Optimization Methods for Analytics | Class Notes                                                                                                    06

## Second-Order Conditions and Classification of Solutions

### 4       Second-Order Conditions and Classification of Solutions
*Topic 4 of 6 · Serves Learning Objective 3*

### Curvature, not slope
The Second-Order Condition builds directly on the first. Once a stationary point has been located, its nature is
settled by evaluating the second derivative, which measures the curvature of the profit function rather than its
slope. A negative second derivative means the curve bends downward like an inverted bowl, so the point is a local
maximum. A positive one means it bends upward like a bowl, a local minimum. Where the second derivative is
zero the test is inconclusive and further analysis is required.

### Start-up A: the budget holds
Start-up A is an AI-powered fitness application preparing a nationwide launch, and its finance team finds the first
derivative vanishing at ₹75 lakh. Before approving an investment of that size the CEO evaluates the second
derivative and finds it negative. The curve bends downward, so any increase or decrease from ₹75 lakh would
reduce profit. The point is a local maximum, and the budget can be approved with confidence.

### Start-up B: the same figure, the worst answer
Start-up B runs an online grocery delivery business and builds its own profit model, which places a stationary point
at exactly the same ₹75 lakh. On the First-Order Condition alone the investment would be approved immediately. Its
second derivative, however, is positive: the curve bends upward and the point is the least profitable budget
available, so any small move away from it in either direction would improve profitability. The first-order test alone
would have produced an expensive managerial mistake.
> *ONE STATIONARY POINT · THREE CURVATURES · THREE DIFFERENT DECISIONS*
P″(x) < 0       maximum    ·   P″(x) > 0       minimum      ·    P″(x) = 0     inconclusive
> *A · AI FITNESS APP                           B · ONLINE GROCERY                             C · EDUCATION TECHNOLOGY*
P″ < 0 · local maximum                       P″ > 0 · local minimum                         P″ = 0 · inconclusive
Inverted bowl. ₹75 lakh is the best          Bowl. ₹75 lakh is the worst budget;            Flat for an instant, then the trend
budget; move either way and profit falls     move either way and profit rises               resumes. Higher-order tests needed
WHAT EACH CONDITION IS FOR
The first derivative says where to investigate; the second derivative says whether the candidate is worth having
*Figure 4.1 The sign of the second derivative at a single stationary point, and the three verdicts it returns on the same ₹ 75 lakh budget.*

### Start-up C: a test that settles nothing
Start-up C, an education technology firm entering a crowded market, reaches the same stationary point and finds a
second derivative of zero. The condition classifies it as neither maximum nor minimum; the curve flattens briefly and
then resumes its trend. The firm cannot conclude that ₹75 lakh is optimal, and must turn to higher-order derivative
tests or to a direct examination of how the function behaves around the point.

### Where to look, and whether it is worth having
Three firms satisfied the same condition at the same figure: one should spend it, one should avoid it, and one does
not yet know. The first derivative says where to investigate; the second says whether the candidate is worth
having. Whether a local maximum is also the best available anywhere is a separate question, and it is settled by
convexity.
Optimization Methods for Analytics | Class Notes                                                                                                07

## Convex Sets and Convex Functions

### Part C: Lesson 3
*Topic 5 of 6 · Serves learning objective 4*

### The decision space, and the segment between two budgets
Convex functions rest on a simpler idea, the shape of the decision space itself. A set is convex if the straight
segment joining any two points in it lies completely inside it. Suppose the start-up may choose any marketing
budget between ₹40 lakh and ₹90 lakh: join those two feasible budgets with a line, and ₹50 lakh, ₹60 lakh and
every amount between them must be feasible as well.
Prohibit particular expenditure levels and the space acquires gaps. Optimisation becomes much harder, because a
better solution may sit in a region the search never reaches. A convex set offers no such hiding place, which is why
so many optimisation algorithms are built on one.

### The bowl: a convex function
A convex function is bowl shaped. Draw a straight line between any two points on the curve: if that line always
stays above the function, the function is convex. Such a function rewards balanced decisions and has exactly one
lowest point. Many cost functions behave this way, because costs climb more steeply as production, advertising or
investment keeps expanding.
> *FEASIBLE BUDGET A TO FEASIBLE BUDGET B, WITH NOTHING MISSING IN BETWEEN*
₹40 lakh                  ₹50                    ₹60                    ₹70                    ₹80                 ₹90 lakh
> *CONVEX FUNCTION · THE BOWL                                           CONCAVE FUNCTION · INVERTED*
One lowest point · minimisation                                      One single peak · maximisation
Any line between two points stays above it · cost functions          Rises, peaks once, declines. Profit under diminishing returns
Convex set                  No gaps: the segment joining any two feasible budgets lies wholly inside the set
Non-convex set              Levels prohibited, the space breaks up, and better solutions can hide in the gaps
THE GUARANTEE THE SHAPE BUYS
Minimise a convex function or maximise a concave one, and every local optimum is automatically the global optimum
*Figure 5.1 The convex decision space and its broken counterpart, the bowl and the inverted bowl, and what each shape guarantees.*

### The inverted bowl: a concave function
Profit functions usually do the opposite. Early marketing spend lifts awareness and sales sharply; past a point most
reachable customers have been reached, diminishing returns set in, and advertising and financing costs keep rising.
The curve climbs, reaches a single peak and falls away — the inverted bowl of a concave function.

### Why the shape settles the search
Where the objective is non-convex several local optima may exist, and an algorithm can settle on one that is not the
best, so a budget that looks optimal may be inferior to an alternative elsewhere. Minimising a convex function, or
maximising a concave one, removes that doubt: every local optimum is automatically the global optimum.
For the start-up this is decisive. If the profit function is concave, then once the second-order condition has verified a
stationary point, no better marketing expenditure exists anywhere else in the feasible range.
Optimization Methods for Analytics | Class Notes                                                                                          08

## Convexity, Global Optimality and Solution Properties

### 6       Convexity, Global Optimality and Solution Properties
*Topic 6 of 6 · Serves Learning Objectives 4 and 5*

### Best nearby, and best anywhere
A local optimum is the best solution within a small neighbourhood of the decision space. If the CEO compares ₹70
lakh, ₹75 lakh and ₹80 lakh and finds the middle figure the most profitable, that is a local optimum, because the
comparison reached only as far as the neighbours. A global optimum is the stronger claim — that no feasible
budget anywhere from ₹40 lakh to ₹1.5 crore earns more.

### The four steps that close the argument
Four steps turn the first into the second. The First-Order Condition locates the stationary point, where P prime of x
equals zero. The Second-Order Condition confirms it is a local maximum, because P double prime of x is less
than zero there. Concavity is then verified across the whole feasible range, since P double prime of x stays
negative for every x in it. The key result follows: for a concave function any local maximum is the global maximum.

### What the guarantee saves
The saving is practical. The CEO does not have to price hundreds of alternative budgets one by one. Once the
optimum has been verified mathematically, concavity guarantees that every other feasible expenditure returns equal
or lower profit, so the search ends where it identifies its answer.
> *FROM A STATIONARY POINT TO A DECISION NO FURTHER SEARCH CAN IMPROVE*
> *LOCAL OPTIMUM                                                              GLOBAL OPTIMUM*
Best among the neighbours                                          →       Best across the feasible space
₹70, ₹75 and ₹80 lakh compared · a limited range                           Nothing from ₹40 lakh to ₹1.5 crore earns more
1 First-Order                 P′(x) = 0 locates the stationary point · here ₹75 lakh
Condition
2 Second-Order                P″(x) < 0 at that point confirms it is a local maximum
Condition
3 Concavity verified          P″(x) < 0 for every x in the feasible range, not only at the point
4 Key result                  For a concave function the local maximum is the global maximum
FIVE PROPERTIES OF A GOOD SOLUTION
Feasible · stationary · unique · stable under small movements · globally optimal
*Figure 6.1 The two kinds of optimality, the four steps that lift one to the other, and the five properties by which the solution is judged.*

### Five properties of a solution worth having
Locating an optimum is only half the work, because the solution itself has a quality worth judging. It must be
feasible, satisfying the assumptions and the decision space of the problem; a stationary point reached by analysis
rather than by trial; ideally unique, so management is not left choosing between equally attractive alternatives;
stable, so a small movement in the decision variable does not alter the outcome sharply; and strongest of all,
globally optimal.

### The budget, and what the next module adds
The module now stands as a single argument. An objective function defined what profit means; the First-Order
Condition located a stationary point; the Second-Order Condition classified it as a maximum; concavity raised that
maximum to the global one. The CEO can commit ₹75 lakh without evaluating one further alternative. The next
module supplies the method for functions too large to solve by hand, beginning with Gradient Descent.
Optimization Methods for Analytics | Class Notes                                                                                                    09

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
UNCONSTRAINED OPTIMISATION
Four tests applied in order to one decision: where to stop, what it is, and whether anything better exists

### Part A: Foundations of Unconstrained Optimisation · Lesson 1
> *TOPIC 1                                                              TOPIC 2*
Unconstrained problems                                               Objective functions and stationary points
no constraint written beneath the objective                          slope signals rise and fall
cost moves inside the objective function                             stationary point where the slope is zero
P of x = R of x − C of x, financing inside C                         marginal benefit equals marginal cost

### Part B: First-Order and Second-Order Conditions · Lesson 2
> *TOPIC 3                                                              TOPIC 4*
First-order conditions                                               Second-order conditions
define, differentiate, identify                                      curvature, not slope
P prime of x = 0 at ₹75 lakh                                         negative → maximum · positive → minimum
a candidate, not yet an optimum                                      zero → inconclusive, test further

### Part C: Convexity and Optimality · Lesson 3
> *TOPIC 5                                                              TOPIC 6*
Convex sets and convex functions                                     Global optimality and solution properties
every point between two feasible points is feasible                  local best nearby · global best anywhere
convex bowl · concave inverted bowl                                  concave → local maximum is global
shape decides what a local answer is worth                           feasible, stationary, unique, stable, global
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
Removing a constraint does                     A zero derivative says where                 Shape is what lets the search
not make a resource free                       to look, not what you found                  stop
The budget cap disappears                      Three start-ups can reach the                Without concavity a verified local
because its cost is now inside the             same stationary point at ₹75 lakh            maximum is only the best nearby
objective. The model stops asking              and face a maximum, a minimum                answer. With it, no other feasible
what is allowed and starts asking              and neither. The first derivative            budget can do better, and the
what is worth paying for, which is             opens the investigation; the second          question is settled rather than
the more useful question.                      one closes it.                               merely narrowed.
Optimization Methods for Analytics | Class Notes                                                                                        10

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Unconstrained optimisation | Maximising or minimising an objective function with no explicit constraint written beneath it; resource costs are carried inside the objective instead | 1 |
| Decision variable x | The quantity under the decision-maker's control; marketing expenditure in the running example | 1, 2 |
| Objective function | The mathematical statement of what success means: profit, cost, revenue or efficiency expressed in terms of the decision variables | 1, 2 |
| Profit function P of x | Revenue R of x minus total cost C of x, where C includes the financing cost of the expenditure itself | 1, 2 |
| Stationary point | A point where the first derivative equals zero, so the function momentarily stops increasing or decreasing | 2, 3 |
| Marginal benefit equals | The economic reading of a stationary point: the revenue earned from one more marginal cost                         rupee exactly offsets what that rupee costs | 2, 3 |
| First-Order Condition | Define the objective, differentiate it with respect to the decision variable, set the derivative to zero, and identify the candidate optimum | 3 |
| Candidate optimum | A stationary point that has passed the first-order test but has not yet been classified, so it may be a maximum, a minimum or neither | 3, 4 |
| Stationary point of inflection | A one-variable stationary point where the curve flattens and then continues in the same direction, as f of x equals x cubed does at x equals zero | 3 |
| Saddle point | The several-variable analogue, where the function behaves like a maximum in one direction and a minimum in another | 3 |
| Second-Order Condition | Evaluating the second derivative at a stationary point to classify it: negative is a local maximum, positive a local minimum, zero inconclusive | 4 |
| Curvature | What the second derivative measures: how the curve bends, as distinct from the slope the first derivative measures | 4 |
| Convex set | A decision space in which the straight segment joining any two feasible points lies wholly inside the set, so there are no gaps or disconnected regions | 5 |
| Convex function | A bowl-shaped function: a straight line drawn between any two points on the curve stays above it. Many cost functions behave this way | 5 |
| Concave function | The inverted bowl, with a single peak. Profit functions behave this way once diminishing returns set in | 5, 6 |
| Local optimum | The best solution within a small neighbourhood of the decision space | 6 |
| Global optimum | The best solution anywhere in the feasible decision space, so no alternative can do better | 6 |
| Diminishing returns | The pattern in which each additional rupee of expenditure produces a progressively smaller gain, which is what makes the profit curve concave | 2, 5 |
| Optimization Methods for Analytics \| Class Notes | 11 | 11 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** An unconstrained model has no budget line. Does that mean the budget is unlimited?
> No. The cost of the budget has moved inside the objective function. Instead of capping spending at ₹50 lakh, the model
> weighs the revenue another rupee earns against what that rupee costs to finance. Topic 1
**Q2.** What is a stationary point, and what does it mean in business terms?
> A point where the first derivative is zero, so the objective momentarily stops rising or falling. Economically it is where
> marginal revenue equals marginal cost: the next rupee earns exactly what it costs. Topic 2
**Q3.** Name the three steps of the First-Order Condition.
> Define the objective function; differentiate it with respect to the decision variable; set the derivative to zero and
> identify the candidate optimum. Topic 3
**Q4.** Why is a point satisfying the First-Order Condition called a candidate?
> Because a zero derivative alone does not say which of the three it is. Three start-ups can reach P prime of x equal to
> zero at the same ₹ 75 lakh and face the highest profit, the lowest profit and neither. Topics 3 and 4
**Q5.** f of x equals x cubed has a zero derivative at x equals zero. Is that an optimum?
> No. Three x squared is zero there, but the function keeps rising on both sides. It is a stationary point of inflection in
> one variable, and a saddle point in several. Topic 3
**Q6.** A stationary point has a positive second derivative. What has the firm found?
> A local minimum. The curve bends upward like a bowl, so that expenditure is the least profitable nearby, and any small
> move away from it improves profit. Topic 4
**Q7.** The second derivative at a stationary point is zero. What follows?
> Nothing yet. The test is inconclusive and the point cannot be classified, so higher-order derivative tests or a direct
> examination of the curve around the point are required. Topic 4
**Q8.** What makes a decision space convex, and why does it help?
> Every point on the segment joining two feasible decisions is itself feasible. There are no gaps in which a better solution
> could hide from the search. Topic 5
**Q9.** State the guarantee convexity provides.
> When minimising a convex function or maximising a concave one, every local optimum is the global optimum, so
> a verified local answer needs no further search. Topics 5 and 6
**Q10.** Set out the four steps that prove ₹75 lakh is the best possible budget.
> FOC locates the stationary point; SOC confirms a local maximum; concavity is verified across the feasible range;
> therefore the local maximum is the global maximum. Topic 6
**Q11.** Name the five properties of a good optimisation solution.
> Feasible, stationary, unique, stable and globally optimal. The last is the strongest: no better solution exists anywhere
> in the feasible region. Topic 6
> Optimization Methods for Analytics | Class Notes                                                                                 12
