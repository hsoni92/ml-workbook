# Module 6: Newton's Method for Optimisation

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Six topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** Introduction to second-order optimisation · Lesson 1
  - **1.** Motivation for second-order methods: what the slope alone cannot tell you
  - **2.** Curvature and the Hessian matrix: organising second-order information
- **Part B.** Newton's Method · Lesson 2
  - **3.** Newton's Method: the second-order picture, the step derived, and the algorithm
  - **4.** Newton's Method run on the Rosenbrock function, iteration by iteration
- **Part C.** Performance and convergence · Lesson 3
  - **5.** Linear against quadratic convergence, and what an iteration with curvature costs
  - **6.** The two methods across four dimensions, and when to choose each

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
Module 5 built Gradient Descent on a single piece of local information: the slope. The gradient says which way the
objective is falling, and the learning rate is left to guess how far to go. That guess is the weakness. Two points can
report the same slope while the surface at one is nearly flat and at the other sharply bent, and a single step size
cannot serve both. In a narrow valley the result is the familiar zig-zag, crossing from side to side instead of running
down the middle.
This module adds the second piece: curvature, how fast the slope itself is changing. In one variable that is the
second derivative; in several it is the Hessian matrix. Newton's Method combines the two, building a local quadratic
picture of the objective and stepping straight to that picture's stationary point, so the step is scaled and turned by the
geometry rather than by a tuned constant. What it buys is quadratic convergence near the answer. What it costs is a
Hessian with n squared entries and a linear system to solve at every iteration, which is why the module closes by
comparing the two methods rather than crowning one.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the theoretical foundations of second-order optimisation methods.
2. Apply Newton's Method to solve unconstrained optimisation problems.
3. Interpret the role of the Hessian matrix in determining search direction.
4. Compare Gradient Descent and Newton's Method in terms of convergence speed, computational complexity, and solution accuracy.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Why slope alone is not enough, and what curvature adds to the optimisation decision | 1 · Second-order optimisation | LO 1 |
| 2 | The second derivative, the Hessian, and what its diagonal and off- diagonal entries report | 1 · Second-order optimisation | LO 1, 3 |
| 3 | The second-order Taylor picture, the Newton step derived, and the algorithm it produces | 2 · Newton's Method | LO 2, 3 |
| 4 | Newton's Method run on the Rosenbrock function, iteration by iteration | 2 · Newton's Method | LO 2 |
| 5 | Linear against quadratic convergence, and the cost of an iteration that uses curvature                                                  convergence | 3 · Performance and | LO 4 |
| 6 | Gradient Descent against Newton's Method across four dimensions, and when to choose each                                              convergence Optimization Methods for Analytics \| Class Notes                                                                              03 | 3 · Performance and | LO 4 |

## Motivation for Second-Order Methods

### Part A: Lesson 1
*Topic 1 of 6 · Serves learning objective 1*

### First-order information, and what it leaves out
Gradient Descent is a first-order method because it uses the first derivative alone. The gradient reports the local
slope, and therefore the direction in which the objective rises or falls. What it does not report is how that slope is
itself changing. The second derivative supplies exactly that, and in several variables it is held by the Hessian
matrix. First-order optimisation asks where to move; second-order optimisation also asks how the objective is
curved.

### Two points, one slope, two different landscapes
Consider two locations where the gradient happens to take roughly the same value. Gradient Descent reads them
the same way. Yet one may sit in a nearly flat region, where the slope changes slowly, and the other in a sharply
curved region, where it changes fast. The appropriate movement through the two is quite different, and nothing in
the gradient says so. Gradient Descent compensates by leaning on the learning rate and on trial.
> *THE SAME GRADIENT, TWO DIFFERENT LANDSCAPES: WHAT FIRST-ORDER INFORMATION CANNOT*
SEE
> *FLAT REGION                                                         SHARPLY CURVED REGION*
Slope changes slowly                                                Slope changes rapidly
A cautious step wastes iterations; it could safely move much        The same step overshoots, and a narrow valley starts to zig-
further                                                             zag
first order:      xk+1 = xk − α∇f(xk)          ·    α carries no curvature information
f′(x) slope                 Where to move: whether another rupee of marketing raises profit
f″(x) curvature             How fast the slope is turning. Negative means diminishing returns
value, slope,               Enough together to build a local quadratic picture of the landscape
curvature
THE TRADE THE MODULE IS ABOUT
Not larger steps but better informed ones, bought at the price of a more expensive iteration
*Figure 1.1 Why one learning rate cannot serve two curvatures, and the three pieces of local information second-order methods use instead.*

### Curvature read in rupees
For a one-dimensional function, curvature is the second derivative. A positive value means the function bends
upward, as near a local minimum; a negative value means it bends downward, as near a local maximum; and the
magnitude says how fast the slope is turning. For the start-up, P prime of x reports the marginal effect of marketing
expenditure on profit, while P double prime of x reports how that effect is changing. A negative value means the
benefit of each additional rupee is shrinking: diminishing returns stated mathematically.

### Where one step size cannot serve
Real objective functions are rarely tidy bowls, and their curvature varies from region to region. A learning rate safe in
a steep region crawls through a flat one; raised to cross the flat region quickly, it overshoots in the steep one. In
several dimensions this produces the characteristic zig-zag inside a narrow valley. Second-order methods answer
by taking value, slope and curvature together, which builds a local quadratic picture to step by.
Optimization Methods for Analytics | Class Notes                                                                                        04

## Curvature and the Hessian Matrix

### 2       Understanding Curvature and the Hessian Matrix
*Topic 2 of 6 · Serves Learning Objectives 1 and 3*

### Diminishing returns, with numbers
The first derivative gives the immediate direction of movement; the second describes the local curvature. If the slope
grows progressively smaller the curve is bending downward, and if it grows larger the curve is bending upward. For
the start-up this is concrete. Moving from ₹30 lakh to ₹40 lakh of marketing expenditure may produce a substantial
rise in profit, while moving from ₹70 lakh to ₹80 lakh produces a much smaller one. The profit curve is still rising; it
is becoming flatter. That is what a negative second derivative records.

### One variable is not the usual case
Real business problems decide several things at once. The start-up may have to set marketing expenditure, sales
promotion expenditure, pricing and advertising allocation together. The gradient then becomes a vector holding the
first derivative with respect to each variable. Curvature has to be examined in several directions too, and no single
second derivative can describe the whole shape. It becomes necessary to know how each variable changes the
slope with respect to every other, which is what produces a matrix of second-order information.
> *THE HESSIAN: CURVATURE ON THE DIAGONAL, INTERACTION OFF IT*
∂²P / ∂x²                                                             ∂²P / ∂x∂y
How the slope in marketing changes as marketing changes               How marketing alters the marginal effect of sales promotion
∂²P / ∂y∂x                                                            ∂²P / ∂y²
The reverse interaction, which for a smooth objective matches         How the slope in sales promotion changes as it changes
Positive curvature            The surface bends upward: a bowl, the shape expected near a local minimum
Negative curvature            The surface bends downward: a hill, the shape expected near a local maximum
Mixed curvature               Positive one way, negative another: a saddle, which only several variables can produce
THE SENTENCE WORTH MEMORISING
The gradient tells us where to move · the Hessian tells us how the landscape bends around us
*Figure 2.1 The four entries of a two variable Hessian, and the three shapes the curvature can describe.*

### What the Hessian holds
Every element of the Hessian is a second-order partial derivative. The diagonal entries give the curvature
associated with individual variables: the first says how the slope with respect to marketing expenditure changes as
marketing expenditure changes. The off-diagonal entries capture the interactions, reporting how a change in
marketing alters the marginal effect of sales promotion, and the reverse. The matrix therefore describes the shape
of the objective across several dimensions at once.

### What the shape then tells you
In one dimension, positive curvature is a bowl and negative curvature a hill. With several variables the function can
curve differently in different directions, so one may be positive while another is negative, which is a saddle. The
local landscape can be convex, concave or mixed, and the same gradient direction behaves very differently
depending on which. The mental model to carry forward is short: the gradient tells us where to move, the Hessian
tells us how the landscape bends around us.
Optimization Methods for Analytics | Class Notes                                                                                          05

## Mathematical Foundations and Algorithm

### Part B: Lesson 2
Newton's Method: Mathematical Foundations and
Algorithm
*Topic 3 of 6 · Serves learning objectives 2 and 3*

### Solve the stationary-point equation, not the curve
Newton's Method starts from the same goal as Module 4: find the marketing expenditure that maximises profit. For
an unconstrained interior optimum the first-order condition requires P prime of x star to equal zero. Newton's Method
treats that condition as an equation to be solved rather than searching the curve for its highest point; with several
variables the whole gradient vector must equal zero. Curvature then supplies an efficient path to it.

### The local picture, and the step it implies
Instead of analysing the whole profit curve, the function is approximated around the current decision by a second-
order Taylor approximation, built from the current value, slope and curvature. Differentiating it with respect to the
proposed movement and setting the result to zero gives f prime of x k plus f double prime of x k times delta x equal
to zero, so delta x equals minus f prime of x k divided by f double prime of x k. Slope sits in the numerator and
curvature in the denominator, so the move is scaled by the geometry rather than by a tuned constant.
> *FROM A LOCAL QUADRATIC PICTURE TO ONE NEWTON STEP, AND ROUND AGAIN*
δx = − f′(xk) / f″(xk)             ·    dk = − H−1∇f(xk)          ·      xk+1 = xk + dk
1 gradient                  2 Hessian              3 Newton direction                 4 update            5 recompute, check
Numerator f′                The current slope: how much improvement is available and in which direction
Denominator f″              The current curvature: sharp curvature shortens the step, flat curvature lengthens it
Why recompute               Both are local. After the move the algorithm stands somewhere else, so both are evaluated again
Stopping rule               The norm of the gradient falls below a specified tolerance
WHAT IS REALLY BEING SOLVED
Not the curve but the stationary-point equation: find where ∇f equals zero, and use curvature to get there efficiently
*Figure 3.1 The Newton step in one variable and in several, the five steps of one iteration, and what each term of the step contributes.*

### The same step with several variables
When the decision is a vector, the gradient becomes a vector and the second derivative becomes the Hessian. The
Newton update subtracts the inverse Hessian multiplied by the gradient from the current solution. The gradient
supplies the slope across all dimensions; the Hessian modifies that movement according to the curvature and to the
interactions between the variables. The result is a curvature-adjusted search direction rather than a plain gradient
step.

### The algorithm, end to end
Choose an initial estimate x zero. At the current point compute the gradient and the Hessian, combine them into the
Newton direction, and move along it. Recompute both at the new point, because the local landscape has changed,
and repeat. The common stopping rule is that the norm of the gradient falls below a specified tolerance.
Optimization Methods for Analytics | Class Notes                                                                                              06

## Implementing Newton'S Method

### 4       Implementing Newton's Method for Optimisation
*Topic 4 of 6 · Serves Learning Objective 2*

### The problem, and where the algorithm starts
The worked problem is the Rosenbrock function, one hundred times the square of y minus x squared, plus the
square of one minus x. There are two decision variables and no constraints, so this is an unconstrained problem. Its
global minimum is known to lie at one, one, where the function reaches zero, but the algorithm does not start there:
it starts at minus one point two, one, which is what makes the iteration worth watching.

### Gradient, then Hessian, at that point
The gradient holds the first-order partial derivatives. For the Rosenbrock function the derivative with respect to x is
minus four hundred x times y minus x squared, minus two times one minus x, and the derivative with respect to y is
two hundred times y minus x squared. At the starting point the gradient is approximately minus 215.6 and minus 88,
which is not zero, so there is still improvement available. The Hessian at that point is approximately 1330 and 480 in
the first row, 480 and 200 in the second. It matters here because the Rosenbrock valley is narrow and curved rather
than a symmetrical bowl.
> *ONE NEWTON ITERATION ON THE ROSENBROCK FUNCTION, FROM −1.2, 1*
> *QUANTITY                                VALUE AT THE STARTING POINT*
x0 starting point                                                                   −1.2, 1
∇ f gradient                                                   −215.6, −88 · not zero, so improvement remains
H Hessian                                                                     1330, 480 / 480, 200
d0 Newton direction                                               0.0247, 0.3807 · not the negative gradient
x1 after one step                                                               −1.1753, 1.3807
x* known minimum                                                     1, 1, where the function reaches zero
> *WHAT IMPLEMENTATIONS DO RATHER THAN WHAT THE FORMULA SAYS*
Solve H d = −∇f rather than forming H−1: faster, and numerically steadier
Both ∇f and H are recomputed every iteration, because the algorithm has moved to different ground.
*Figure 4.1 The first Newton iteration on the Rosenbrock function, with the figures the implementation produces at each stage.*

### One iteration, worked
Combining the two gives a Newton direction of approximately 0.0247 and 0.3807. Note that this is not simply the
negative of the gradient: the Hessian has transformed it according to the local curvature. Adding the direction to the
starting point gives approximately minus 1.1753 and 1.3807. That is one iteration. The new point becomes the next
starting point, and the gradient and Hessian are both recalculated there because the slope and the local curvature
have both changed.

### Two things implementations do differently
First, stopping. The common criterion is the gradient norm falling below a tolerance, with the change in objective
value between iterations and a maximum iteration count as alternatives; numerical work rarely produces an exact
zero. Second, the inverse. Although the formula is written with H inverse, implementations generally solve the linear
system H d equals minus the gradient instead, which is more efficient and more numerically stable than
computing a matrix inverse outright.
Optimization Methods for Analytics | Class Notes                                                                                        07

## Quadratic Convergence and Computational Complexity

### Part C: Lesson 3
*Topic 5 of 6 · Serves learning objective 4*

### Converging, and how fast
Convergence describes how an iterative algorithm approaches the optimum. With x star the optimal solution and x k
the estimate at iteration k, the optimisation error is the norm of x k minus x star, and convergence means that error
shrinking. Shrinking is not enough on its own, so the rate is studied, comparing the error at successive iterations.
First-order methods often converge linearly near a well-behaved optimum; Newton-type methods can converge
quadratically.

### Why squaring the error changes everything
Under linear convergence the new error is roughly a constant fraction of the old one, so gaining further decimal
places still takes several iterations. Quadratic convergence squares the previous error instead. An error of one tenth
becomes one hundredth; one hundredth becomes one ten-thousandth. The reduction grows dramatically as the
optimum nears, which is why the method can seem to accelerate suddenly. The word to handle carefully is
guarantee: quadratic convergence is normally a local property, holding once the iterates are close enough and the
smoothness conditions hold. A run may move cautiously at first and only later enter that region.
> *LINEAR AGAINST QUADRATIC: THE SAME ERROR, TWO WAYS OF SHRINKING IT*
> *ITERATION                        LINEAR · A FIXED FRACTION                                QUADRATIC · THE ERROR SQUARED*
error now                                      1/10                                                    1/10
next                          a constant fraction of the last                                     1/100
next again                    several more steps per decimal place                                  1/10,000
> *FIRST ORDER · CHEAP ITERATION                                                SECOND ORDER · COSTLY ITERATION*
Gradient only. Many iterations, each inexpensive                    ≠        Hessian of n² entries plus a linear system. Few iterations,
each expensive
Total cost ≈ iterations × cost per iteration. Quadratic convergence is a local property, not a promise from any starting point.
*Figure 5.1 How the two convergence rates shrink the same error, and the opposite trade each method makes between iteration count and*
iteration cost.

### A rate is not a bill
A convergence rate says how the iteration count falls, not what an iteration costs. A first-order method mainly needs
gradient information; a second-order method must obtain and process curvature as well. With n decision variables a
dense Hessian has n squared entries, so storage grows quadratically, and solving the resulting linear system can
be substantial work. Ten expensive iterations are not automatically better than a hundred cheap ones. The useful
measure is the number of iterations multiplied by the cost of each.

### When the extra work is worth buying
Quadratic convergence earns its cost when high numerical precision is wanted, the problem is reasonably smooth,
derivatives are reliable, and the number of variables is manageable. It earns less when gradients are noisy,
derivative calculations are expensive, or the objective is irregular enough to violate the smoothness the local result
depends on. For very large problems, practitioners commonly avoid building a full curvature matrix and use
approximations or specialised algorithms instead.
Optimization Methods for Analytics | Class Notes                                                                                                08

## Gradient Descent Versus Newton'S Method

### 6        Gradient Descent versus Newton's Method
*Topic 6 of 6 · Serves Learning Objective 4*

### Direction: steepest, or shaped by the landscape
Gradient Descent moves opposite to the gradient, the direction of steepest local decrease. That is effective, but it
does not account for how the landscape curves, and in a narrow parabolic valley the steepest direction can point
across the valley rather than down it, so the algorithm crosses and corrects repeatedly. Newton's Method uses the
Hessian to turn and scale that direction according to the local curvature, which in a curved problem can be far more
direct.

### Speed against cost
Gradient Descent typically converges linearly near a well-behaved optimum; Newton's Method can converge
quadratically under suitable conditions, and may therefore need far fewer iterations. The cost runs the other way. A
gradient update is a multiplication and an adjustment; a Newton step needs a Hessian of n squared entries and a
linear system solved. Measured on iteration count alone Newton's Method wins; measured on total computational
burden the answer depends on the size of the problem.
> *FOUR DIMENSIONS, TWO METHODS, NO SINGLE WINNER*
> *DIMENSION                       GRADIENT DESCENT                                       NEWTON'S METHOD*
Search direction                Opposite the gradient; can point across a narrow       Gradient turned and scaled by curvature; more
valley                                                 direct
Convergence                     Typically linear near the optimum                      Can be quadratic, locally and under conditions
Cost per iteration              Cheap: gradient, learning rate, update                 Hessian of n² entries plus a linear system
Accuracy                        High, with enough iterations; easy to control          High in few iterations; needs safeguards if H is ill-
conditioned
> *CHOOSE GRADIENT DESCENT WHEN                                             CHOOSE NEWTON'S METHOD WHEN*
The problem is very high-dimensional, gradients are cheap,               The problem is smaller and smooth, curvature is reliable, and
and a full Hessian is impractical                                        precision is worth the cost
Hybrid and approximate second-order methods sit between the two, buying some of the curvature without the full bill.
*Figure 6.1 The two methods compared across the four dimensions the learning objective names, and the conditions that favour each.*

### Accuracy, and the stability that supports it
Both methods can be stopped when the gradient norm is small enough, and both can reach high numerical
precision. Newton's Method often gets there in few iterations; Gradient Descent may need considerably more.
Newton's Method also brings numerical issues of its own, because the Hessian may be ill-conditioned or may fail to
supply a descent direction, so practical implementations add safeguards such as damping, line searches or a
modified Hessian. Gradient Descent is easier to control, since the learning rate regulates the step size directly.

### Choosing one
Gradient Descent suits very high-dimensional problems, where a full Hessian would be impractical, and situations
where gradients are cheap but second-order information is not. Newton's Method suits smaller, smooth problems
where rapid local convergence matters and the curvature is informative. In practice, hybrid and approximate
second-order methods sit between the two. The question is not which algorithm is better but which trade-off the
problem calls for.
Optimization Methods for Analytics | Class Notes                                                                                                     09

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
NEWTON'S METHOD FOR OPTIMISATION
Add curvature to slope, and the step stops being guessed and starts being derived

### Part A: Introduction to Second-Order Optimisation · Lesson 1
> *TOPIC 1                                                           TOPIC 2*
Motivation for second-order methods                               Curvature and the Hessian
same gradient, different curvature                                diagonal: curvature of each variable
one learning rate cannot serve both                               off-diagonal: interactions between them
value, slope and curvature together                               bowl · hill · saddle

### Part B: Newton'S Method · Lesson 2
> *TOPIC 3                                                           TOPIC 4*
Foundations and algorithm                                         Implementation
second-order Taylor picture                                       Rosenbrock from −1.2, 1
δx = −f′/f″ · d = −H−1∇f                                          direction is not the negative gradient
solve where ∇f equals zero                                        solve H d = −∇f, never form H−1

### Part C: Performance and Convergence · Lesson 3
> *TOPIC 5                                                           TOPIC 6*
Convergence and complexity                                        The two methods compared
linear fraction against squared error                             direction · speed · cost · accuracy
quadratic convergence is local                                    cheap and many, or costly and few
cost = iterations × cost per iteration                            no single winner
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
The gradient is half the local              A faster rate is not a smaller              Written mathematics is not
picture                                     bill                                        the implementation
Slope says which way; curvature             Quadratic convergence cuts the              The formula shows an inverse
says how fast that slope is turning.        iteration count, and a dense                Hessian; working code solves a
Two points with the same gradient           Hessian of n squared entries raises         linear system instead, and adds
can need completely different               the price of each one. The honest           damping or a line search when the
steps, and only the second                  measure is iterations multiplied by         Hessian misbehaves. The gap
derivative knows it.                        cost per iteration.                         between the two is where practice
lives.
Optimization Methods for Analytics | Class Notes                                                                                   10

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| First-order method | An algorithm that uses the first derivative alone, such as Gradient Descent; it knows the slope but not how the slope is changing | 1, 6 |
| Second-order method | An algorithm that uses curvature as well as slope, so the step adapts to the local geometry instead of to a tuned constant | 1 |
| Curvature | How rapidly the slope is changing. Positive bends the surface upward, negative bends it downward, and the magnitude says how fast | 1, 2 |
| Second derivative f″(x) | Curvature in one variable. For the start-up, how the marginal effect of another rupee of marketing expenditure is itself changing | 1, 2 |
| Hessian matrix H | The matrix of second-order partial derivatives: the multivariable form of curvature, with n squared entries for n decision variables | 2, 3 |
| Diagonal entries | The curvature associated with each individual variable: how the slope with respect to a variable changes as that same variable changes | 2 |
| Off-diagonal entries | The interactions: how a change in one decision variable alters the marginal effect of another | 2 |
| Saddle | A region with positive curvature in one direction and negative in another, which only several variables can produce | 2 |
| Zig-zag | The pattern a first-order method makes in a narrow valley, crossing from side to side because the steepest direction points across rather than down | 1, 6 |
| Second-order Taylor | The local quadratic picture built from the current value, slope and curvature, approximation                         whose stationary point gives the Newton step | 3 |
| Newton step | Minus the slope divided by the curvature in one variable; minus the inverse Hessian multiplied by the gradient in several | 3, 4 |
| Newton direction | The curvature-adjusted search direction the step produces. It is not in general the negative gradient | 3, 4 |
| Rosenbrock function | The worked example: a narrow curved valley with its global minimum at one, one, used because it defeats a purely first-order approach | 4 |
| Gradient norm tolerance | The usual stopping rule: halt once the size of the gradient falls below a chosen threshold, since numerical work rarely produces an exact zero | 3, 4 |
| Optimisation error | The distance between the current estimate and the optimum, written as the norm of x k minus x star; convergence means this quantity shrinking | 5 |
| Linear convergence | The error at each iteration falls to roughly a constant fraction of the previous error | 5, 6 |
| Quadratic convergence | The next error is bounded by a constant times the square of the current one, so the reduction accelerates sharply near the optimum. A local property | 5, 6 |
| Ill-conditioned Hessian | A curvature matrix that gives an unreliable or non-descent direction, which is why damping, line searches and modified Hessians exist | 6 |
| Optimization Methods for Analytics \| Class Notes | 11 | 11 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Two points on a surface report the same gradient. Can Gradient Descent tell them apart?
> No. One may be nearly flat and the other sharply curved, and the gradient says nothing about that. Only the second
> derivative reports how fast the slope is turning. Topic 1
**Q2.** P double prime of x is negative for the start-up. What does that say in business terms?
> That the marginal benefit of each additional rupee of marketing is declining. The profit curve is still rising, but flattening:
> ₹30 to ₹40 lakh gains much more than ₹70 to ₹80 lakh. Topics 1 and 2
**Q3.** What do the diagonal and off-diagonal entries of the Hessian report?
> The diagonal gives the curvature of each individual variable. The off-diagonal gives the interactions, such as how
> marketing expenditure alters the marginal effect of sales promotion. Topic 2
**Q4.** What equation is Newton's Method actually solving?
> The stationary-point equation. Rather than searching the curve for its highest point, it solves for where the derivative,
> or in several variables the whole gradient vector, equals zero. Topic 3
**Q5.** Write the one variable Newton step and say what each part contributes.
> Delta x equals minus f prime of x k divided by f double prime of x k. Slope in the numerator sets the direction and
> size of the pull; curvature in the denominator shortens the step where the surface bends sharply. Topic 3
**Q6.** At minus 1.2, 1 the Rosenbrock gradient is about minus 215.6, minus 88, and the Newton direction is about
> 0.0247, 0.3807. What does the mismatch show?
> That the Hessian has transformed the gradient. The Newton direction is not the negative gradient; it has been turned
> and scaled by the local curvature of the narrow valley. Topic 4
**Q7.** The formula uses H inverse. Why does working code not compute it?
> Because solving the linear system H d equals minus the gradient is more efficient and more numerically stable than
> forming a matrix inverse outright. Topic 4
**Q8.** An error of one tenth under quadratic convergence. What are the next two errors, roughly?
> One hundredth, then one ten-thousandth. Each error is squared, so the reduction grows dramatically as the optimum
> nears. Topic 5
**Q9.** Why is it wrong to call quadratic convergence a guarantee?
> Because it is a local property. It holds once the iterates are close enough and the smoothness conditions are met; a run
> may move cautiously for a long time before entering that region. Topic 5
**Q10.** Method A needs ten iterations and method B needs a hundred. Is A the better choice?
> Not necessarily. The measure is iterations multiplied by cost per iteration. A dense Hessian carries n squared entries
> and a linear system, so ten expensive steps can cost more than a hundred cheap ones. Topics 5 and 6
**Q11.** Name the conditions that favour each method.
> Gradient Descent: very high dimensions, cheap gradients, a full Hessian impractical. Newton's Method: smaller smooth
> problems, reliable curvature, precision worth the cost. Topic 6
> Optimization Methods for Analytics | Class Notes                                                                                  12
