# Module 8: Gradient Projection Methods

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Six topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** Foundations of constrained optimisation · Lesson 1
  - **1.** The constrained problem, the feasible region, and why a gradient step may not be available
  - **2.** Primal methods, feasible directions, and the tangent condition A p equal to zero
- **Part B.** The Gradient Projection Method · Lesson 2
  - **3.** The projection operator, the projected update, and the algorithm end to end
  - **4.** Step size, breakpoints, the piecewise feasible path and the Cauchy point
- **Part C.** Convergence analysis · Lesson 3
  - **5.** Convergence as lost projected progress plus an optimality check, and the active set
  - **6.** Four worked examples, and what step size costs in iterations

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
Module 7 let the objective curve and kept the constraints straight, and the whole problem still had a closed form.
This module keeps the constraints and gives that up. A general constrained problem minimises f of x subject to
equalities, inequalities or simple bounds, and the set of points satisfying all of them is the feasible region. The
negative gradient still points downhill, but it has no reason to respect that region, and a point outside it is not a
worse answer. It is not an answer.
The repair is one operation. Projection maps a proposed point to the nearest feasible one, which for simple bounds
is a clip applied component by component, and for active linear constraints removes the part of a direction that
would cross the boundary, leaving a tangent direction satisfying A p equal to zero. The projected update is x k plus
one equals P omega of x k minus alpha k times the gradient: the gradient supplies the improvement and the
projection supplies the feasibility. Everything else in the module follows from that. The path stops being straight and
bends at breakpoints, the step has to be chosen by line search along the resulting segments, and stopping
becomes a decision rather than an observation, because an algorithm that can no longer move has not necessarily
finished.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the principles of constrained optimisation and feasible-region search.
2. Apply the Gradient Projection Method to solve constrained optimisation problems.
3. Interpret projection operators and feasible search directions.
4. Locate the breakpoints on a projected path and choose a step by line search along the feasible segments.
5. Judge convergence from projected progress and an optimality check rather than from apparent stillness.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | The constrained problem, the feasible region, and why a gradient step may not be available                                              constrained optimisation | 1 · Foundations of | LO 1 |
| 2 | Primal methods, feasible directions, and the tangent condition A p equal to zero                                                          constrained optimisation | 1 · Foundations of | LO 1, 3 |
| 3 | The projection operator, the projected update, and the algorithm end to end                                                                 Method | 2 · The Gradient Projection | LO 2, 3 |
| 4 | Step size, breakpoints, the piecewise feasible path and the Cauchy point                                                                  Method | 2 · The Gradient Projection | LO 2, 4 |
| 5 | Convergence as lost projected progress plus an optimality check, and the active set | 3 · Convergence analysis | LO 2, 5 |
| 6 | Four worked examples, and what step size costs in iterations Optimization Methods for Analytics \| Class Notes                                                                              03 | 3 · Convergence analysis | LO 3, 5 |

## Introduction to Constrained Optimisation

### Part A: Lesson 1
*Topic 1 of 6 · Serves learning objective 1*

### The problem that will not let you move freely
A protected area is watched by stationary sensors and an object moves through it on a path chosen to avoid
detection. The designer wants positions that make detection as effective as possible, and each sensor must stay
inside a permitted region. The gradient can say how a small change in the positions affects the objective. It cannot
say whether the change is allowed, and that gap is what separates this module from everything before it.

### The structure, written down
A general minimisation problem is minimise f of x subject to g i of x equal to zero and h j of x at most zero. The
vector x holds the decision variables and f measures the quantity to be minimised. Equalities require a condition to
hold exactly; inequalities define an allowable side of a boundary. A point is feasible only when every restriction
holds at once, and the collection of feasible points is the feasible region. The unconstrained optimum may lie
outside it, which is precisely why the problem is a different one.
> *WHAT A CONSTRAINT CHANGES, AND WHAT IT LEAVES ALONE*
minimise         f(x)     ·       subject to       gi(x) = 0        and      hj(x) ≤ 0        ·     or simply         l ≤ x ≤ u
Unchanged                     The gradient. It still points at the steepest local decrease, and it is still computed the same way
Unchanged                     The update rule, xk+1 = xk − αk∇f(xk). Projection wraps around it rather than replacing it
Changed                       Whether you may follow it. A direction that lowers f is now necessary and not sufficient
Changed                       Where you may start. A primal search needs a point that already satisfies every restriction
> *SIMPLE BOUNDS                                                               ACTIVE LINEAR CONSTRAINTS*
Clip, component by component                                                Remove the crossing component
→
max(li, min(yi, ui)). Each coordinate is pulled back to its own             p = (I − AT(AAT)−1A)s, which satisfies Ap = 0 and so lies in
interval, independently of the rest                                         the tangent space
THE DISTINCTION THE MODULE RESTS ON
An infeasible point is not a worse answer than a feasible one. It is not an answer
*Figure 1.1 What constraints take away from a gradient step, and the two forms projection takes in response.*

### Feasible directions and the tangent condition
Gradient descent updates x k plus one equals x k minus alpha k times the gradient of f at x k, and that works when
nothing restricts movement. Under constraints the same direction may cross a boundary and land on an infeasible
point. When a constraint is active, its boundary locally defines a surface the search has to follow, so the direction is
restricted to one tangent to that surface. If A holds the gradients of the active constraints, the tangent condition on a
direction p is A p equal to zero: p does not move through the active boundary.

### What projection actually does
Projection maps a proposed point or direction towards the feasible set. For simple bounds it acts component by
component: below its lower bound becomes the lower bound, above its upper bound becomes the upper bound,
inside is unchanged. For general active linear constraints it removes the component that would cross the boundary,
giving p equal to the identity minus A transpose times A A transpose inverse times A, applied to s. The result
satisfies A p equal to zero. The gradient is not abandoned; it is adapted.
Optimization Methods for Analytics | Class Notes                                                                                                04

## Advantages of Primal Methods

### 2       Advantages of Primal Methods
*Topic 2 of 6 · Serves Learning Objective 1*

### Searching in x rather than in a substitute
A primal method keeps the original decision vector at the centre of the process. The problem is written as minimise
f of x subject to x belonging to Omega, where Omega is the feasible region, and at every iteration the objective and
its gradient are evaluated at feasible values of x. The next candidate is generated from the current one. The
algorithm therefore stays connected to the decisions actually being made, rather than to a transformed version of
them.

### Feasibility as part of the step
The practical consequence is that feasibility can be checked immediately after each movement instead of being
treated as something to confirm at the end. For simple bounds, projection gives a particularly clear way to enforce l
at most x at most u, keeping every variable inside its permitted interval. A candidate outside those limits is infeasible
even if it gives a better objective value, which is exactly why the unrestricted gradient step cannot simply be
taken.
> *WHY THE SEARCH STAYS IN THE PRIMAL, AND WHAT IT BUYS*
minimise     f(x)      subject to        x ∈ Ω       ·     for bounds,         Ω = { x : l ≤ x ≤ u }
Direct representation       The objective and its gradient are evaluated at feasible values of x at every iteration
Immediate check             Feasibility is confirmed after each movement, not treated as an afterthought once the search ends
A legal start               The method begins from a feasible point, so it holds an allowable decision before the first iteration
A clear enforcement         For bounds, projection enforces l ≤ x ≤ u one component at a time, with no coupling between variables
rule
> *UNCONSTRAINED                                  ACTIVE CONSTRAINT                                 RESULT*
s = −∇f(x)                                     Ap = 0                                            A piecewise linear path
→                                                 →
The fastest local decrease, and                A tangent direction, which does not               It bends at each breakpoint, where
always available                               move through the active boundary                  a variable meets one of its bounds
*Figure 1.2 What a primal method gains by keeping the decision variables themselves at the centre of the search.*

### Directions, once the boundary is reached
In an unconstrained problem the steepest descent direction is s equal to minus the gradient of f at x. With
constraints the same direction may point outside the region, so an acceptable direction has to account for the active
constraints. Where A holds the active constraint gradients, a tangent direction p satisfies A p equal to zero, meaning
p does not move through the active boundary. The useful information in the gradient is preserved and adapted
rather than followed blindly.

### The shape of the path that results
The method starts from a feasible point, uses the gradient to identify a direction of improvement, and projects the
movement so the search path remains feasible. With bound constraints the path changes direction whenever a
variable reaches a lower or upper bound, which makes it piecewise linear. The points where variables reach their
bounds are the breakpoints. A line search examines the objective along each piece, and the first useful minimum
reached is the Cauchy point.
Optimization Methods for Analytics | Class Notes                                                                                            05

## Projection Operators and the Algorithm

### Part B: Lesson 2
Projection Operators and the Gradient Projection
Algorithm
*Topic 3 of 6 · Serves learning objectives 2 and 3*

### The operator, defined
Projection is first defined for the simplest constrained setting. The feasible set Omega holds every vector whose
components lie between the lower bounds l and the upper bounds u. If an algorithm generates a proposed point y
that violates one or more bounds, the projection operator maps y to the feasible point closest to it: P omega of y is
the arg min over x in Omega of the squared distance between x and y. For bounds that calculation is applied
one component at a time, clipping each to its interval: the maximum of l i and the minimum of y i and u i.

### Projecting the gradient step
The descent direction is s k equal to minus the gradient of f at x k, and a conventional step produces the proposed
point y k equal to x k minus alpha k times that gradient. Under constraints y k may lie outside Omega, so the
method takes its projection instead: x k plus one equals P omega of x k minus alpha k times the gradient of f at
x k. Projection modifies the candidate after the gradient step, which is the division of labour that defines the
method: the gradient determines the intended improvement, the projection enforces feasibility.
> *THE OPERATOR, THE UPDATE, AND THE LOOP THEY SIT IN*
PΩ(y)i = max( li, min( yi, ui ) )                  ·     xk+1 = PΩ( xk − αk∇f(xk) )
1 Feasible start            x0 already satisfies every restriction. Nothing later can repair a start that was never allowed
2 Gradient                  Computed at the current point. The only stage unchanged from ordinary gradient descent
3 Trial point               xk − αk∇f. Allowed to be infeasible, because it is a proposal and not a decision
4 Projection                The clip. Also where the breakpoints appear and the path stops being straight
5 Line search, then         One segment at a time, then the convergence test. The accepted point begins the next iteration
check
THE DIVISION OF LABOUR
The gradient supplies the improvement and the projection supplies the feasibility. Neither does the other's job
*Figure 2.1 The projection operator and the projected update, set inside the five stage loop the algorithm repeats.*

### The path is no longer a straight line
For bound-constrained quadratic problems, projection creates a piecewise linear feasible path. A variable moves
freely until it reaches one of its limits, and the point where it does is a breakpoint. The breakpoints, computed
component by component and then ordered, divide the path into feasible segments. Restricting a quadratic
objective to one segment produces a one-dimensional quadratic minimisation. If its minimum falls at the end of the
segment the search continues to the next; if it falls inside, that point is the Cauchy point.

### The algorithm, end to end
Start from a feasible point x zero. Compute the gradient there. Use it to form a proposed candidate with the step
size alpha k. Project that candidate onto Omega, which for bounds generates the breakpoints and the piecewise
path. Line search along that path and accept the point giving the appropriate improvement; it starts the next
iteration. The algorithm stops when the projected movement is negligible or the optimality conditions indicate
convergence. The cycle is gradient, projection, line search, update, convergence check.
Optimization Methods for Analytics | Class Notes                                                                                   06

## Step Size and Maintaining Feasibility

### 4       Step Size Selection and Maintaining Feasibility
*Topic 4 of 6 · Serves Learning Objectives 2 and 4*

### What the step size actually controls
Let g be the gradient of the quadratic model, g equal to G x plus c, and let the projected path be x of t equal to P of x
minus t g with bounds l and u. The parameter t controls how far the search attempts to move along the negative-
gradient direction before projection is applied. A step that is too short makes progress unnecessarily slow; a step
that ignores the constraints produces a point outside the feasible region. Step-size selection and projection
therefore happen together rather than one after the other.

### Breakpoints, and where they come from
A variable changes behaviour when it reaches a bound, and the value of t at which that happens is a breakpoint.
For each component: ti equals xi minus ui over gi when gi is negative and ui is finite; xi minus li over gi when g
i is positive and l i is finite; and infinity otherwise. The breakpoints are then ordered from the smallest positive value
upwards, with duplicates and zeros removed. Between two consecutive breakpoints the projected path has a fixed
direction.
> *WHERE THE PATH BENDS, AND HOW FAR ALONG IT THE STEP GOES*
ti = (xi − ui) / gi    if gi < 0        ·    (xi − li) / gi        if gi > 0       ·     ∞ otherwise
Step size t                 How far the method attempts to move before anything is corrected. The trial point may be infeasible
Projection                  How much of that attempt survives. A clip, bound by bound, with feasible components untouched
Breakpoint                  The value of t at which a variable meets a bound. Between two of them the direction is fixed
Cauchy point                The first segment minimum lying strictly inside its interval. A minimum at the endpoint sends the search on
> *TOO SHORT                                                             LONG ENOUGH*
Feasible, and slow                                                    A boundary is reached mid-move
→
Never touches a boundary, and needs many iterations to                The breakpoint changes the feasible direction, and the
cover the same ground                                                 search continues along the next segment
*Figure 2.2 The breakpoint formula, and the four quantities that between them decide where a projected step lands.*

### Line search on a segment at a time
On each segment the quadratic objective becomes a one-dimensional function of the step parameter: q of x of t
equals one half x of t transpose G x of t plus c transpose x of t. The admissible values of t are restricted to the
interval between that segment's two breakpoints, and within it the minimising step is determined. If the minimum lies
at the right endpoint the search is not finished and moves to the next segment. If it lies before the endpoint, the local
minimum on the path has been found and that point is the Cauchy point.

### The procedure in order
Start from a point that already satisfies the bounds. Compute the gradient of the quadratic model. Define the
projected search path by moving along the negative gradient and projecting onto the bounds. Compute the
breakpoints and order them. Line search on each feasible segment. If a segment minimum is reached before the
next breakpoint, accept the Cauchy point; otherwise continue to the next segment. Repeat until the convergence or
optimality conditions are satisfied. Move towards improvement, but keep every step inside the feasible region.
Optimization Methods for Analytics | Class Notes                                                                                             07

## Convergence Behaviour and Practice

### Part C: Lesson 3
Convergence Behaviour and Practical Considerations
*Topic 5 of 6 · Serves learning objectives 2 and 5*

### One iteration is not convergence
The method begins from a feasible x zero. At each iteration the current point is tested against the optimality
conditions; if they hold, the algorithm stops with that point as the solution. Otherwise a projected search produces a
Cauchy point, a feasible improvement along the projected path. The constraints active at that point then define a
subspace for further minimisation, and the resulting feasible point starts the next iteration. Convergence is the
outcome of repeated feasible improvement and repeated optimality checks, never of one step.

### The signal that progress has ended
The useful question is whether projection can still advance the current point. The loss of projected progress is the
signal, read component by component: either the gradient is zero, so there is no local descent direction, or the
breakpoint is zero, so a bound is already active. Those two conditions explain why projection stops advancing. Lack
of movement is not an optimality test and has to be read alongside one.
> *TWO HALVES OF A STOPPING DECISION, AND NEITHER IS ENOUGH ALONE*
> *THE SIGNAL                                                              THE VERIFICATION*
Projected progress has ended                                            The optimality conditions hold
Component by component, either the gradient is zero or           +      Zero gradient contribution at an interior variable; a
the breakpoint is zero. No local descent, or a bound                    consistent sign at a variable sitting on a bound
already active
Feasible start             The projected search is built around the permitted region, so it needs a legal point before iteration one
Ordered breakpoints        So the line search follows the feasible segments in the correct sequence rather than an arbitrary one
Active set                 The variables fixed at their bounds at the Cauchy point. Subspace minimisation optimises over the rest
Approximate solve          Truncated conjugate gradients is enough. It may end when a free variable reaches a bound, changing the
active set
THE DISCIPLINE
Stop only when feasible progress has ended and optimality has been verified. Stillness on its own proves nothing
*Figure 3.1 Why a stopped algorithm has not necessarily finished, and the two tests that have to agree before it has.*

### The optimality check, and what it adds
A point can satisfy every bound and still have room for improvement, so feasibility and optimality must be
distinguished. For bound-constrained quadratic programming the relevant conditions describe the relationship
between the gradient and the active bounds: at an interior variable the gradient contribution must be zero, and at a
lower or upper bound the gradient must be consistent with the direction in which movement is permitted. If those
conditions fail, the projection and active-set loop continues, which is what prevents stopping at a point that is
feasible but not optimal.

### Implementation choices that matter
Start from a feasible point, because the projected search is built around the permitted region. Order the breakpoints
so the line search follows the segments in sequence. The active set at the Cauchy point identifies the variables
fixed at their bounds, and subspace minimisation optimises over the free ones. That subspace problem need not be
solved exactly: truncated conjugate gradients is one approximate solve, and it can terminate when a free variable
reaches a bound, which changes the active set and starts another cycle.
Optimization Methods for Analytics | Class Notes                                                                                          08

## Numerical Examples and Performance

### 6       Numerical Examples and Algorithm Performance
*Topic 6 of 6 · Serves Learning Objectives 3 and 5*

### One dimension, and a step that overshoots
Minimise one half x squared minus four x, with x between zero and three. The unconstrained minimum is at four and
the feasible interval ends at three. From x zero equal to one the gradient x minus four is minus three, so the
negative-gradient direction is three. With a step of one the trial point is four, which breaks the upper bound, and
projection returns three. Because the feasible optimum sits at the bound, one projected step lands exactly on the
answer. A step that looks too large can reach the active boundary immediately and still be correct.

### Two dimensions, and a partial correction
Minimise one half of x one minus two squared plus x two minus four squared, with both coordinates between zero
and three. The unconstrained target is two, four. From zero, one the gradient is minus two, minus three. At t equal to
one half the trial point is one, two point five, already feasible, so projection leaves it alone. At t equal to one the full
step reaches two, four, which breaks only the upper bound on x two, so projection clips only that coordinate and
returns two, three. That is the constrained optimum.
> *FOUR WORKED EXAMPLES, AND WHAT EACH ONE IS THERE TO SHOW*
1 One dimension             Trial point 4 violates u = 3, so P(4) = 3, which is also the constrained optimum. A large step can reach an
active bound at once
2 Two dimensions            Full step reaches (2, 4). Only x2 breaks its bound, so P(2, 4) = (2, 3). Projection corrects only the offending
coordinate
3 Breakpoint                Direction (3, −1) gives breakpoints at t = ⅓ for x1 and t = 1 for x2. The path bends at the first and ends at (2,
1)
4 Step size                 α = 1 reaches the optimum in one iteration; α = ¼ takes six. Every iterate stays feasible either way
> *WHAT PERFORMANCE IS NOT                                                  WHAT IT IS*
The largest step available                                               Progress, feasibility and convergence together
≠
A long step can overshoot into a boundary and change the                 Iterations to a satisfactory answer, with every iterate
direction of everything that follows                                     feasible and the behaviour near the solution stable
*Figure 3.2 The four worked examples with their figures, and the reading of performance they are meant to support.*

### A breakpoint, and a path that bends
Minimise one half of x one squared plus x two squared, minus four x one minus x two, with x one at most two and x
two at least one, from one, two. The gradient is minus three, one, so the direction is three, minus one. For x one the
upper-bound breakpoint is one minus two over minus three, which is one third; for x two the lower-bound
breakpoint is two minus one over one, which is one. The first breakpoint is one third, where the point is two, five
thirds. After it x one is fixed at two while x two continues, reaching two, one at t equal to one.

### What step size costs, in iterations
Minimise one half of x minus four squared, with x between zero and three, from x zero equal to zero. With a step of
one the first projected movement reaches three immediately, the constrained optimum in one iteration. With a step
of one quarter the update is x k plus one equals x k plus nought point two five times four minus x k, giving zero, one,
one point seven five, two point three one two five, two point seven three four four, then three: steady progress and
six iterations. Both stay feasible throughout. The largest step is not always best; progress, feasibility and stability
are read together.
Optimization Methods for Analytics | Class Notes                                                                                                   09

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
GRADIENT PROJECTION METHODS
Take the step the gradient asks for, then put it back inside the region

### Part A: Foundations of Constrained Optimisation · Lesson 1
> *TOPIC 1                                                               TOPIC 2*
Constrained optimisation                                              Primal methods
min f(x) s.t. g = 0, h ≤ 0, l ≤ x ≤ u                                 search stays in x, inside Ω
infeasible is not an answer                                           feasibility checked each step
tangent direction: Ap = 0                                             path is piecewise linear

### Part B: The Gradient Projection Method · Lesson 2
> *TOPIC 3                                                               TOPIC 4*
Projection and the algorithm                                          Step size and feasibility
P(y)i = max(li, min(yi, ui))                                          ti from xi, gi and the live bound
xk+1 = PΩ(xk − αk∇f)                                                  ordered breakpoints cut the segments
gradient improves · projection allows                                 minimum inside a segment: Cauchy point

### Part C: Convergence Analysis · Lesson 3
> *TOPIC 5                                                               TOPIC 6*
Convergence in practice                                               Worked examples
zero gradient or zero breakpoint                                      P(4) = 3 · P(2,4) = (2,3)
active set fixes, subspace solves the rest                            first breakpoint at t = ⅓
stillness is not optimality                                           α = 1: one step · α = ¼: six
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
The gradient keeps its job,                     A projected path is not a                    Not moving is not the same
and loses its authority                         straight line                                as having finished
Constraints change nothing about                Variables reach their bounds at              The loss of projected progress says
how the gradient is computed or                 different values of the step, so the         the method cannot improve the
what it points at. What they remove             path bends at each breakpoint.               point from here. Only the optimality
is the right to follow it, and                  Ordering the breakpoints turns one           conditions say there is nothing
projection is the operation that                multidimensional search into a               better to find, and the loop runs
keeps the permitted part of the                 sequence of one-dimensional ones,            again whenever the second test
proposed movement while                         which is the only reason line search         fails while the first has passed.
discarding the rest.                            is tractable here.
Optimization Methods for Analytics | Class Notes                                                                                           10

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Constrained optimisation | Minimising f of x subject to equalities, inequalities or simple bounds. The restrictions decide which decisions exist, and the objective then chooses among them | 1 |
| Feasible region · Ω | The set of points satisfying every restriction at once. A point outside it is not a worse answer than one inside; it is not an answer | 1, 2 |
| Active constraint | A constraint holding with equality at the current point, so its boundary locally shapes which directions the search may take | 1, 5 |
| Feasible direction | A direction along which the solution can move without violating the relevant constraints. Not every descent direction is one | 1, 2 |
| Tangent condition · Ap = 0 | With A holding the gradients of the active constraints, a direction p satisfying A p equal to zero does not move through the active boundary | 1, 2 |
| Primal method | A method that works directly with the decision vector x inside the feasible region, rather than transforming the problem into another representation first | 2 |
| Projection operator · P | The map taking a proposed point to the nearest feasible one. For bounds, the component by component clip max of l i and min of y i and u i | 1, 3 |
| Projected gradient update | x k plus one equals P omega of x k minus alpha k times the gradient. The gradient supplies the improvement and the projection supplies the feasibility | 3 |
| Step size · alpha, t | How far the method attempts to move along the negative gradient before projection is applied. The trial point is allowed to be infeasible | 3, 4 |
| Trial point | The candidate produced by the gradient step before projection. A proposal rather than a decision, which is why it may lie outside the region | 3, 4 |
| Breakpoint | The value of the step parameter at which a variable reaches a bound. Between two consecutive breakpoints the projected path has a fixed direction | 4, 6 |
| Piecewise linear path | The shape a projected path takes once variables begin meeting their bounds, cut by the ordered breakpoints into segments a line search can handle one at a time | 2, 4 |
| Line search | Minimising the objective along one feasible segment, which for a quadratic reduces to a one-dimensional quadratic minimisation in the step parameter | 4 |
| Cauchy point | The first minimum along the projected path that lies strictly inside its segment. A minimum at a segment endpoint sends the search on to the next segment | 4, 5 |
| Active set | The variables fixed at their bounds at the current point. It identifies which bound conditions must be checked and which variables the subspace solve is free to move | 5 |
| Subspace minimisation | Optimising over the variables not fixed at a bound, often solved approximately, for example by truncated conjugate gradients | 5 |
| Loss of projected progress | Projection no longer advancing the point, readable component by component as a zero gradient or a zero breakpoint. A signal rather than a proof | 5 |
| Optimality conditions | The formal check: zero gradient contribution at an interior variable, and a sign consistent with permitted movement at a variable sitting on a bound | 5 |
| Optimization Methods for Analytics \| Class Notes | 11 | 11 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** A gradient step lands outside the feasible region. Why is that different from landing on a worse point?
> Because an infeasible point is not an answer at all. A worse feasible point can still be compared with the current one; a
> point outside the region cannot be adopted whatever its objective value. Topic 1
**Q2.** What does the condition A p equal to zero actually say about a direction p?
> That p does not move through the active constraint boundary. A holds the gradients of the active constraints, so p
> lies in their tangent space and the movement stays compatible with those constraints. Topic 1
**Q3.** Project the point y equals seven onto the interval between two and five. Show the rule.
> The rule is max of l and min of y and u. Here min of seven and five is five, and max of two and five is five. The
> component is clipped to its upper bound. Topic 3
**Q4.** In the projected update, which part supplies the improvement and which supplies the feasibility?
> The gradient supplies the improvement, by determining the intended movement. The projection supplies the feasibility,
> by editing that movement after the fact. Neither does the other's job. Topic 3
**Q5.** A component has x i equal to one, gradient g i equal to minus three and an upper bound of two. Where is its
> breakpoint?
> g i is negative, so t i equals x i minus u i over g i, which is one minus two over minus three, giving one third. At that step
> value the variable reaches its upper bound. Topic 4
**Q6.** Line search on a segment returns a minimum at the segment's right endpoint. What happens next?
> The search is not finished. The method moves on to the next segment and continues. Only a minimum lying strictly
> inside a segment is the Cauchy point. Topic 4
**Q7.** The algorithm has stopped moving. Is it finished?
> Not on that evidence. The loss of projected progress is the signal, readable as a zero gradient or a zero breakpoint
> component by component. The optimality conditions are the verification, and until they hold the loop runs again. Topic
**Q8.** What does the active set at the Cauchy point tell the next stage of the iteration?
> Which variables are fixed at their bounds. Subspace minimisation then optimises over the remaining free variables, and
> the solve can stop early if one of them reaches a bound, because the active set has changed. Topic 5
**Q9.** The full step reaches two, four with both coordinates bounded between zero and three. What does projection
> return?
> Two, three. Projection acts component by component and touches only what breaks a bound. The first coordinate is
> already feasible and is left alone; the second exceeds its upper bound and is clipped to it. Topic 6
**Q10.** One step size reaches the optimum in a single iteration and another takes six. Is the larger step therefore
> better?
> Not on that alone. Both kept every iterate feasible, and the iteration count is only one measure. A long step can reach a
> boundary mid-move and change the direction of everything after it, so progress, feasibility and stability are read
> together. Topic 6
> Optimization Methods for Analytics | Class Notes                                                                                 12
