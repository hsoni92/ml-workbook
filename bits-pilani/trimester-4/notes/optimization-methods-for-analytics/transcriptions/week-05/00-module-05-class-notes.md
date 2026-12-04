# Module 5: Gradient Descent Methods

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Six topics in two parts, following the two lessons of the module. Part A establishes what an iterative method is and
what the gradient supplies; Part B builds the Gradient Descent algorithm on it and then asks how far each step
should go and when the run should stop. Each part assumes the one before it.
- **Part A.** Introduction to descent methods · Lesson 1
  - **1.** Fundamentals of iterative optimisation: improvement by repetition
  - **2.** Principles of descent-based search methods: the gradient as a compass
- **Part B.** Gradient Descent methods · Lesson 2
  - **3.** Fundamentals of gradient-based search: the loss function and where its gradient comes from
  - **4.** Algorithm, mathematics and search direction: the update equation term by term
  - **5.** Learning rate and step size selection: too small, too large, and how one is chosen
  - **6.** Practical considerations of Gradient Descent: stopping, cost and the settings together

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
Module 4 solved optimisation problems analytically: write the objective function, set the first derivative to zero,
classify the stationary point with the second derivative, and check convexity. That route works when the objective is
simple and differentiable. It stops working when the problem carries thousands or millions of decision variables,
because the equations can no longer be solved symbolically. This module takes the other route.
Iterative optimisation replaces one exact calculation with many cheap approximate ones. It starts from a guess,
measures the local slope of the objective, moves in the direction that improves it, and repeats until further
movement buys nothing. Gradient Descent is the first-order algorithm that does this using the gradient alone. The
module separates the two decisions it makes at every step — the direction, which the gradient fixes, and the
distance, which the learning rate controls — and then asks when the iteration should stop and what it costs to run.
The start-up from Module 4 returns, but with a difference: the ₹75 lakh marketing budget is no longer solved for, it is
arrived at.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the principles of first-order optimisation and gradient-based search.
2. Apply the Gradient Descent algorithm to solve unconstrained optimisation problems.
3. Analyse the impact of learning rate and search direction on optimisation performance.
4. Evaluate convergence behaviour and stopping criteria in iterative optimisation.
5. Implement Gradient Descent for practical optimisation problems in analytics and business decision-making.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | The five step iterative cycle, and why repeated approximation beats exact solution at scale                                                 methods | 1 · Introduction to descent | LO 1 |
| 2 | The gradient as direction and magnitude, the update rule, and what first-order means                                                       methods | 1 · Introduction to descent | LO 1 |
| 3 | The loss function as objective, backpropagation as the gradient supply, and convergence | 2 · Gradient Descent methods | LO 1, 2 |
| 4 | The update equation term by term, and why the step is taken against the gradient | 2 · Gradient Descent methods | LO 2 |
| 5 | Learning rate: too small, too large, and the three ways practitioners choose one | 2 · Gradient Descent methods | LO 3 |
| 6 | Stopping criteria, computational cost, and the settings that have to work together Optimization Methods for Analytics \| Class Notes                                                                                03 | 2 · Gradient Descent methods | LO 4, 5 |

## Fundamentals of Iterative Optimisation

### Part A: Lesson 1
*Topic 1 of 6 · Serves learning objective 1*

### Improve repeatedly rather than solve once
Iterative optimisation follows a simple philosophy: instead of searching for the perfect solution immediately, it
improves the current solution again and again. Every iteration runs the same five steps. It begins from an initial
guess; it evaluates that guess by computing the objective function or its gradient; it determines how the solution can
be improved; it updates and repeats; and it stops when no further improvement is available. Each pass leaves the
solution closer to the optimum.

### Why the analytical route runs out
Analytical methods give elegant answers when objective functions are simple and differentiable, which is what
Module 4 relied on. Many practical problems involve thousands or even millions of decision variables, and there
solving the equations symbolically becomes computationally impossible. Iterative methods need only local
information — the current objective value or gradient — to decide the next step. Modern artificial intelligence
systems are trained almost entirely this way, because exact solutions for such models do not exist.
> *FIVE STEPS, REPEATED: HOW ₹30 LAKH BECOMES ₹75 LAKH WITHOUT ANYONE SOLVING FOR IT*
1 initial guess               2 evaluate                   3 find the                 4 update, repeat                 5 stop
improvement
> *ITERATION              MARKETING BUDGET                    WHAT THE GRADIENT REPORTS*
1                         ₹30 lakh                profit improves with more spending; move up
2                         ₹45 lakh                still improving, though by less
3                         ₹58 lakh                still improving; the steps shorten
4                         ₹68 lakh                the gain is nearly exhausted
5                         ₹75 lakh                no further improvement available: stop
> *THE FOUR SETTINGS THAT DECIDE WHETHER IT WORKS*
Cost function states the goal · gradient gives the direction · learning rate sets the distance · stopping criteria end the run
*Figure 1.1 The five step iterative cycle, the start-up's five iterations, and the four settings every iteration depends on.*

### The start-up, one step at a time
The start-up of Module 4 returns, and this time the ₹75 lakh answer is not solved for. The CEO begins by believing
₹30 lakh is an appropriate marketing budget. Profit is evaluated there, the gradient says that profit improves with
more spending, and the budget moves to ₹45 lakh. The same evaluation repeats to ₹58 lakh, then ₹68 lakh, and
finally to ₹75 lakh, where no further improvement is available. The algorithm never knew that figure in advance;
every decision rested on local information alone.

### The four settings every iteration depends on
Four choices decide whether the method works. The cost function states the goal; Mean Squared Error for
regression and Cross-Entropy Loss for classification are the common forms, and whether its surface is convex
matters a great deal. The gradient calculation supplies the direction, analytically for simple models and by
automatic differentiation for deep networks. The learning rate sets how large each step is, the subject of Topic 5,
and the stopping criteria decide when to halt.
Optimization Methods for Analytics | Class Notes                                                                                          04

## Principles of Descent-Based Search Methods

### 2       Principles of Descent-Based Search Methods
*Topic 2 of 6 · Serves Learning Objective 1*

### The traveller who cannot see the valley
A descent-based search method solves an optimisation problem by repeated improvement rather than by direct
solution. At every iteration it evaluates the local slope, moves deliberately in the direction that improves the
objective, then recomputes the slope and repeats. A blindfolded traveller descending a mountain works the same
way: each step is decided by the slope underfoot, never by knowledge of the destination.

### What the gradient actually tells you
The gradient is more than a number. It carries both direction and magnitude: how rapidly the objective changes,
and where that change is greatest. Written as grad J of w, it points toward steepest increase. A large magnitude
means substantial improvement is still available; one near zero means an optimum is close.

### Which is why the step is taken backwards
The goal in a cost problem is the bottom of the curve, so Gradient Descent moves opposite to the gradient. The
update rule states it exactly: the new weight is the current weight minus a small quantity proportional to the gradient,
where alpha is the learning rate. If the gradient points uphill, the algorithm walks downhill, and repeating that update
carries the parameters to the minimum.
> *THE GRADIENT POINTS UPHILL, SO THE ALGORITHM WALKS THE OTHER WAY*
wk+1    =   wk   −    α · ∇J(wk)
∇ J(w) the gradient                                                      −α ∇ J(w) the step
Direction and magnitude                                                  Reversed, and scaled
→
Points toward steepest increase; its size says how much                  The minus sign turns the climb into a descent; α decides
improvement is still available                                           how far that one step goes
First-order                  Uses the first derivative only; no second derivative, no symbolic solution
Higher-order                 Newton's Method and its relatives also use curvature, at a higher cost per step
What it needs to know        Only the local slope at the current point, never the whole profit function
MINIMISING AGAINST MAXIMISING
Moving against the gradient reduces the objective; moving along it raises one that is being maximised. The sign follows the goal.
*Figure 2.1 The update rule, the two things the gradient reports, and what first-order optimisation does and does not require.*

### The picture, and the same picture in rupees
Plotted, the objective function J of w runs up the vertical axis and the parameter w along the horizontal one. At the
initial point the tangent to the curve is the gradient, and the global minimum sits at the bottom. The business version
is the same figure in rupees: the gradient at ₹30 lakh reports that profit can still increase, so the budget rises, and
the cycle repeats to ₹75 lakh.

### What first-order means, and what it does not require
First-order says that the algorithm uses only the first derivative. The CEO does not know whether the optimal
budget is ₹50 lakh, ₹75 lakh or ₹1 crore, and does not need to: rather than trying every value, the algorithm reads
the gradient at the current budget, which answers whether spending more or less will improve the objective.
Complete knowledge of the profit function is never required — only the local slope at the point now occupied. That
reliance on gradient information alone is what separates first-order methods from higher-order ones such as
Newton's Method.
Optimization Methods for Analytics | Class Notes                                                                                          05

## Fundamentals of Gradient-Based Search

### Part B: Lesson 2
*Topic 3 of 6 · Serves learning objectives 1 and 2*

### The objective, restated as a loss
Before any algorithm can search, it has to know what it is optimising. In a neural network the objective is not profit
but prediction error, and the loss function quantifies it. Think of it as a report card: after every prediction the
network is scored on how far the predicted value sits from the actual one. Written as J of w, where w holds the
network's weights, the learning problem becomes an optimisation problem — find the weights that minimise J.

### Where the gradient comes from
The gradient measures the slope of the loss at the current weights and points where the loss rises fastest, so the
algorithm moves the other way. Obtaining it for a whole network is the work of backpropagation. The forward pass
carries information from input to output and produces a prediction, which the loss function compares with the actual
value. The algorithm then works backwards through the network, using the chain rule to compute the gradient with
respect to every weight. Weights that contributed more to the error receive larger corrections.
> *ONE CYCLE OF GRADIENT-BASED SEARCH: PREDICT, SCORE, ATTRIBUTE, ADJUST*
> *FORWARD PASS                       Loss J(w)                           BACKPROPAGATION                     UPDATE*
Input to output; the       →       Compares ŷ with y and       →       Chain rule gives ∇J for         →   Weights move against
network produces ŷ                 scores the error                    every weight                        the gradient
Large loss                 The prediction is far from the outcome; substantial correction is warranted
Large gradient             The loss surface is steep, so improvement is still available
Gradient near zero         The surface has flattened: an optimum is close, and this is convergence
> *THREE WAYS A RUN IS DECLARED CONVERGED*
The gradient falls near zero · the change in loss drops below a threshold · a set number of iterations is reached
*Figure 3.1 The prediction, loss, backpropagation and update cycle, what the two magnitudes signal, and the three tests for convergence.*

### The update, and then convergence
With the gradient in hand the network subtracts a quantity proportional to it from the current weights, performs
another forward pass, and evaluates the loss again. Early iterations improve a great deal, because the error is large.
As learning progresses the loss falls, the gradient shrinks, and each update becomes more refined. Eventually
further updates buy almost nothing: the gradient is close to zero and the algorithm is near an optimum. That stage is
convergence, and in practice it may also be declared after a set number of iterations or once the reduction in loss
falls below a threshold.

### Why this is the foundation of deep learning
The sign of the gradient settles which way each individual weight moves, and its magnitude settles by how much, so
it works as a compass for the whole network at once. That is the entire learning mechanism: every neural network,
however large, is solving an optimisation problem whose objective is to minimise prediction error. The loss supplies
the objective, backpropagation supplies the gradients, and the update rule does the rest. As accuracy improves, the
gradients fall, which is the signal that the optimum is near. That sits underneath almost every modern deep learning
algorithm.
Optimization Methods for Analytics | Class Notes                                                                                        06

## Algorithm, Mathematics and Search Direction
4       Gradient Descent: Algorithm, Mathematics and Search

### Direction
*Topic 4 of 6 · Serves Learning Objective 2*

### One equation, read term by term
Gradient Descent looks sophisticated and its mathematics is not. The whole learning process sits in one update
equation. Omega sub k is the current value of the parameters. Grad J of omega sub k is the gradient at that point,
the direction in which the loss rises most rapidly. The negative sign moves the algorithm in precisely the opposite
direction, and alpha, the learning rate, controls how large that movement is. What emerges is omega sub k plus
one, where the next iteration starts.

### Steps that shorten as the answer nears
Because the step is proportional to the gradient, the algorithm adjusts its own pace. A large gradient tells it the
current solution is far from optimal and a substantial correction is warranted. As the gradient shrinks the updates
shrink with it, letting the solution be refined more carefully near the optimum. Repeating this single operation
thousands of times is how modern neural networks learn relationships no one wrote down.
> *THE UPDATE EQUATION, AND WHAT EACH OF ITS FOUR TERMS DOES*
ωk+1    =    ωk   −       α   ·   ∇J(ωk)
ωk current                  How the model behaves at this iteration
parameters
∇J(ωk) gradient             The direction in which the loss rises most rapidly
− the minus sign            Reverses that direction, because the loss is being minimised
α learning rate             How far the parameters move along the chosen direction
ωk+1 new parameters         The starting point for the next iteration
> *ALONG THE GRADIENT                                                           AGAINST THE GRADIENT*
Climbs the surface                                                           Descends the surface
≠
Correct when the objective is maximised; it increases a                      What Gradient Descent does, because the loss is
loss                                                                         minimised
The step is proportional to the gradient, so it shortens on its own as the optimum nears. ω and w both name the model parameters; the
videos use whichever suits the setting.
*Figure 4.1 The update equation term by term, and the two directions the sign chooses between.*

### Why against the gradient and not along it
The most common question is why the algorithm does not simply follow the gradient. The answer is in what the
gradient means: it points where the objective increases most rapidly. If a function were being maximised, moving
along it would be exactly right. In machine learning the objective is usually to minimise a loss, so following the
gradient would make predictions worse. On the mountain, the gradient indicates the steepest way up; Gradient
Descent wants the valley, so it walks downhill.

### The procedure, end to end
Written out as a procedure, the algorithm initialises the parameters, makes a prediction, computes the loss,
calculates the gradient, updates the parameters, and returns to the prediction step until it converges. Nothing in that
list is complicated on its own; the power comes from the repetition. Applied to the start-up's own neural network,
repeated weight updates improved its predictions of which customers would subscribe to the premium service.
Optimization Methods for Analytics | Class Notes                                                                                            07

## Learning Rate and Step Size Selection

### 5       Learning Rate and Step Size Selection
*Topic 5 of 6 · Serves Learning Objective 3*

### Distance, not direction
The gradient fixes the direction; the learning rate decides how far the parameters travel along it in one iteration. It
does not change the direction of optimisation at all, only the distance covered in that direction. A well-chosen value
reaches the optimum quickly; a poor one can slow learning dramatically or prevent convergence altogether.

### Too small: stable, and expensive
With a very small learning rate every update moves the parameters by only a little. Suppose the start-up begins at
₹30 lakh and the estimate creeps to ₹32 lakh, then ₹34 lakh, then ₹36 lakh. Every step is in the right direction and
overshooting is unlikely, which is the advantage. The disadvantage is that thousands of iterations may be needed,
making training large models slow and costly.

### Too large: fast, and unusable
With a very large learning rate the algorithm makes enormous jumps. The budget may leap from ₹30 lakh to ₹95
lakh and swing back to ₹45 lakh on the next update, repeatedly passing the ₹75 lakh optimum rather than
approaching it. That behaviour is oscillation. In more extreme cases the updates grow so large that the loss
increases instead of falling and the process diverges. The largest workable learning rate is therefore not the best
strategy.
> *THE SAME DIRECTION, THREE DISTANCES: WHAT THE LEARNING RATE DECIDES*
α = 0.001 too small                           α = 0.05 appropriate                            α = 1.5 too large
Slow, gradual convergence                     Fast, stable convergence                        Oscillation, then divergence
₹30 → 32 → 34 → 36 lakh                       ₹30 → 45 → 58 → 68 → 75 lakh                    ₹30 → 95 → 45 lakh …
Stable, but thousands of iterations           The loss falls rapidly and smoothly,            Jumps past the optimum; in the worst
and a high computational bill                 without overshooting                            case the loss rises
Trial and error             Choose an initial rate and refine it by experiment
Scheduling                  Reduce the step size as the run progresses
Adaptive methods            AdaGrad, RMSProp, Adam: a rate adapted per parameter, now the standard in practice
The learning rate never changes the direction of the step, only the distance travelled along it.
*Figure 5.1 Three learning rates on the same problem, and the three ways an appropriate value is chosen.*

### How a value is actually chosen
An appropriate learning rate converges quickly, avoids overshooting, and reduces the loss steadily without
oscillating. It is rarely known beforehand, because it depends on model complexity, dataset size and the
characteristics of the objective function. Three approaches are used in practice: trial and error, refining an initial
value by experiment; learning rate scheduling, which reduces the step size as training progresses; and adaptive
algorithms such as AdaGrad, RMSProp and Adam, which adapt the rate automatically for individual parameters. In
business applications the adaptive methods have become the standard.

### What the choice costs either way
The learning rate is the parameter practitioners spend the most time tuning, because it influences both training time
and final model performance. Too small, and the loss falls gradually: convergence does arrive, but the
computational cost is unnecessarily high. Appropriate, and the reduction is smooth and consistent. Too large, and
the path oscillates around the optimum or leaves it entirely. With the gradient it forms the whole of Gradient
Descent: one decides where to move, the other how far.
Optimization Methods for Analytics | Class Notes                                                                                           08

## Practical Considerations of Gradient Descent

### 6       Practical Considerations of Gradient Descent
*Topic 6 of 6 · Serves Learning Objectives 4 and 5*

### Deciding when to stop
Gradient Descent could in principle run forever, so a stopping condition has to be stated. Four are in common use.
Training may halt after a predefined number of iterations. It may monitor the change in the cost function and stop
once successive iterations produce only negligible reductions. It may examine the gradient and stop as it
approaches zero, the objective having become nearly flat. Or it may stop once prediction accuracy is acceptable. A
well-chosen criterion prevents wasted computation while still letting the model learn enough.

### What the iteration actually costs
Every update depends entirely on the accuracy of the gradient calculation, and that calculation is the most
computationally expensive part of training. Simple models allow analytical derivation; deep networks with millions of
parameters make manual differentiation impossible, so backpropagation combined with automatic differentiation
does the work. As datasets grow and models deepen, millions of gradient calculations may be required in a single
epoch. Practitioners answer this with vectorised matrix operations rather than element-by-element arithmetic, GPUs,
and parallel frameworks that distribute the work. Efficient implementation matters as much as the algorithm itself.
> *FOUR WAYS TO STOP, AND THE SIX SETTINGS THAT HAVE TO AGREE*
> *STOP ON ITERATIONS                STOP ON LOSS CHANGE                 STOP ON GRADIENT                   STOP ON ACCURACY*
A predefined iteration            Successive iterations               ∇J approaches zero: the            The model is good enough
budget is exhausted               reduce the cost negligibly          surface has flattened              for the decision at hand
Cost function                Ensures the right business objective is the one being optimised
Gradient accuracy            The most expensive step; automatic differentiation supplies it at scale
Learning rate                Balances convergence speed against stability
Initialisation               Keeps the run out of unsuitable regions of the search space
Stopping criterion           Ends the run before the computation stops earning its cost
Monitoring                   Oscillation, rising loss or very slow convergence all mean: change the settings
WHERE THE COMPUTE GOES
Vectorised matrix operations · GPUs executing thousands of operations at once · parallel frameworks distributing the work
*Figure 6.1 The four stopping criteria, the six settings that have to work together, and where the computational cost is spent.*

### No single setting is enough
Success depends on the settings working together. A well-designed cost function ensures the right business
objective is being optimised; accurate gradients give reliable directions; an appropriate learning rate balances speed
against stability; sensible initialisation keeps the run out of unsuitable regions; and a carefully chosen stopping
criterion ends it at the right moment. The loss curve is the instrument to watch. Sudden oscillations, rising loss
values or extremely slow convergence are all signals that the optimisation settings need adjusting.

### How the error itself is measured
Underneath all of this sits one comparison. The network predicts y-hat, the actual outcome is y, and in most cases
the two differ. The loss function J quantifies that gap: for regression problems it is typically Mean Squared Error,
one over N times the sum of the squared differences between y and y-hat. A larger error produces a higher loss, the
signal that the model needs improvement. The error is then sent backwards through every layer and Gradient
Descent uses the resulting gradients so that the next prediction is better than the last.
Optimization Methods for Analytics | Class Notes                                                                                           09

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
GRADIENT DESCENT METHODS
Two decisions taken at every step — which way, and how far — repeated until repeating stops paying

### Part A: Introduction to Descent Methods · Lesson 1
> *TOPIC 1                                                            TOPIC 2*
Iterative optimisation                                             Descent-based search methods
guess, evaluate, improve, repeat, stop                             gradient carries direction and magnitude
local information only, no symbolic solution                       points to steepest increase, so step against it
₹30 → 45 → 58 → 68 → 75 lakh                                       first-order: the first derivative alone

### Part B: Gradient Descent Methods · Lesson 2
> *TOPIC 3                                                            TOPIC 4*
Gradient-based search                                              Algorithm and search direction
loss J of w is the objective                                       ωk+1 = ωk − α∇J(ωk)
backpropagation supplies every gradient                            the minus sign turns a climb into a descent
gradient near zero means convergence                               steps shorten as the gradient shrinks
> *TOPIC 5                                                            TOPIC 6*
Learning rate and step size                                        Practical considerations
distance, never direction                                          four stopping criteria
too small is slow · too large oscillates                           gradients are the expensive step
trial and error · schedules · Adam                                 cost function, rate, initialisation, monitoring
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
Direction and distance are                  The algorithm never knows                      Stopping is a design choice,
separate decisions                          the answer in advance                          not an event
The gradient answers which way;             The ₹75 lakh budget is not solved              Nothing halts the iteration by itself.
the learning rate answers how far.          for, it is arrived at. Every decision          A criterion has to be stated, and the
Confusing the two is why runs               rests on the local slope at the point          one chosen decides where the
oscillate, and separating them is           now occupied, which is exactly why             balance falls between computation
what makes the algorithm tunable            the method scales to problems with             spent and accuracy gained. Four
at all. Every diagnosis in the              millions of variables that no                  are in common use, and they do
module starts by asking which of            analytical route can reach.                    not always agree on when to stop.
the two is at fault.
Optimization Methods for Analytics | Class Notes                                                                                           10

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Iterative optimisation | Improving a solution by repeated approximation rather than exact solution: guess, evaluate, improve, repeat, stop | 1 |
| Initial guess | The value the iteration departs from; random values, zeros or a heuristic estimate are all used | 1, 6 |
| Cost function J(w) | The objective of a run, stating what success means. Mean Squared Error for regression and Cross-Entropy Loss for classification are the common forms | 1, 3 |
| Loss function | The same object seen from the model's side: it scores how far a prediction sits from the actual outcome, so minimising it is what learning means | 3 |
| Descent-based search | A method that evaluates the local slope at every iteration and moves deliberately in the direction that improves the objective | 2 |
| Gradient ∇J(w) | The slope of the objective at the current point. It carries both direction and magnitude, and points toward the steepest increase | 2, 3 |
| First-order optimisation | Optimisation that uses the first derivative alone, as distinct from higher-order methods such as Newton's Method, which also use curvature | 2 |
| Search direction | The direction in which the parameters are moved. For minimisation it is the negative of the gradient; for maximisation, the gradient itself | 2, 4 |
| Update rule | Omega sub k plus one equals omega sub k minus alpha times the gradient at omega sub k: the one operation the whole algorithm repeats | 2, 4 |
| Learning rate α | The step size. It controls how far the parameters move along the chosen direction and never changes that direction | 4, 5 |
| Backpropagation | Working the prediction error backwards through a network with the chain rule, producing the gradient of the loss with respect to every weight | 3, 6 |
| Oscillation | Repeatedly overshooting the optimum from alternating sides because the learning rate is too large, so the run never settles | 5 |
| Divergence | The extreme case, where updates are so large that the loss increases instead of falling and the run moves away from the optimum | 5 |
| Convergence | The stage at which further updates produce almost no reduction in the objective, because the gradient has fallen close to zero | 3, 6 |
| Stopping criteria | The stated conditions that end a run: an iteration budget, a negligible change in cost, a near-zero gradient, or acceptable accuracy | 1, 6 |
| Automatic differentiation | The machinery that computes gradients for models too large to differentiate by hand, making backpropagation practical for networks with millions of parameters | 1, 6 |
| Initialisation | The choice of starting parameter values. A poor one can begin the run in an unsuitable region of the search space and slow or spoil convergence | 6 |
| Adaptive learning algorithms | AdaGrad, RMSProp and Adam: methods that adapt the learning rate automatically, and per parameter, as optimisation proceeds | 5 |
| Optimization Methods for Analytics \| Class Notes | 11 | 11 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Name the five steps one iteration of an iterative optimisation method repeats.
> Start from an initial guess; evaluate the current solution; determine how it can be improved; update it and
> repeat; stop when no further improvement is available. Topic 1
**Q2.** Module 4 solved for the optimum directly. Why does this module not?
> Analytical solutions need a simple, differentiable objective. With thousands or millions of decision variables the
> equations cannot be solved symbolically, and iterative methods need only local information instead. Topic 1
**Q3.** What two things does the gradient report, and what is each used for?
> Direction and magnitude. The direction fixes which way the step is taken; the magnitude says how much improvement
> is still available, and falling near zero signals an optimum. Topics 2 and 3
**Q4.** The gradient points toward steepest increase, yet the algorithm subtracts it. Why?
> Because the loss is being minimised. Following the gradient would raise it. Reversing the direction is the whole of the
> fix, and it is why the minus sign appears in every update equation. Topics 2 and 4
**Q5.** What does first-order mean, and what does the algorithm not need to know?
> It uses the first derivative only. It never needs the whole profit function — just the local slope at the point it currently
> occupies. Topic 2
**Q6.** Where do the gradients for a deep network come from?
> Backpropagation. The forward pass produces a prediction, the loss scores it, and the chain rule carries the error
> backwards to give a gradient for every weight. Weights that contributed more are corrected more. Topic 3
**Q7.** Write the update equation and name its four terms.
> Omega sub k plus one equals omega sub k minus alpha times grad J of omega sub k. Current parameters,
> gradient, minus sign for minimisation, and learning rate for the distance. Topic 4
**Q8.** A learning rate of 0.001 is chosen instead of 0.05. What is gained and what is lost?
> Gained: stability, with overshooting unlikely. Lost: speed — thousands of iterations may be needed, and the
> computational bill rises accordingly. Topic 5
**Q9.** The budget jumps from ₹30 lakh to ₹95 lakh, then back to ₹45 lakh. Diagnose it.
> The learning rate is too large. The run is oscillating around the ₹75 lakh optimum, and if the steps grow further the loss
> will rise and the run will diverge. Topic 5
**Q10.** Name the four stopping criteria in common use.
> A predefined number of iterations; a negligible change in the cost function; a gradient approaching zero; an
> acceptable level of prediction accuracy. Topic 6
**Q11.** Which part of an iteration costs the most, and what is done about it?
> The gradient calculation. Automatic differentiation computes it, and vectorised matrix operations, GPUs and parallel
> frameworks are what make the cost bearable at scale. Topic 6
> Optimization Methods for Analytics | Class Notes                                                                                   12
