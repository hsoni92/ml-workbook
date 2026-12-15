# Week 5: Iterative Optimisation and Gradient Descent

## Where this fits
Week 4 solved optimisation problems on paper: write the objective, set the first derivative to zero, classify the stationary point with the second derivative, and use convexity to confirm it is the global best. That route works when the objective is simple and differentiable. It breaks when a model has thousands or millions of decision variables, because the equations can no longer be solved symbolically.

This week takes the other route: start from a guess and improve it repeatedly using only local information. Gradient descent is the basic algorithm that does this. It makes two decisions at every step, which way to move (set by the gradient) and how far to move (set by the learning rate), and it needs a rule for when to stop. Week 6 then asks how to make each step smarter by also using curvature (Newton's method).

The running example is the start-up from week 4, with profit $P(x)=150x-x^2$ (in INR lakh, for a marketing spend $x$ in lakh), whose best budget is 75 lakh. Week 4 solved for 75 directly. Here the algorithm arrives at it without being told.

## What you will learn
- Explain why large problems need repeated approximation instead of a closed-form solution.
- Describe what the gradient reports and why minimisation steps against it.
- Write and apply the update rule $w_{k+1}=w_k-\alpha\nabla J(w_k)$ by hand for a small problem.
- Predict what a too-small and a too-large learning rate do.
- List the stopping criteria and say what dominates the cost of each iteration.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Iteration | One pass of improve-and-update | Moving the budget from 30 to 52.5 lakh |
| Cost / loss function $J(w)$ | A score of how bad the current parameters are; smaller is better | Mean squared error |
| Parameters (weights) $w$ | The numbers the algorithm adjusts | A network's weights |
| Gradient $\nabla J(w)$ | The vector of slopes of $J$; it points toward steepest increase | $2(w-3)$ for $J=(w-3)^2$ |
| First-order method | Uses first derivatives only | Gradient descent |
| Learning rate $\alpha$ | The step-size multiplier | $0.1$ |
| Convergence | The point where further steps change almost nothing | Gradient near zero |
| Oscillation / divergence | Overshooting back and forth / moving away so the loss rises | $\alpha$ too large |
| Backpropagation | Applying the chain rule backwards to get the gradient for every weight | Neural network training |

## Part 1: Improve repeatedly instead of solving once
Iterative optimisation follows one idea: do not search for the perfect answer in one shot. Improve the current answer again and again. Every iteration runs the same five steps:

1. Start from an initial guess.
2. Evaluate it: compute the objective or its gradient.
3. Decide how it can be improved.
4. Update the guess and repeat.
5. Stop when no further improvement is available.

Only local information is needed, namely the objective value or gradient at the current point. That is why the method scales to models with millions of variables, and why modern artificial intelligence systems are trained this way: exact solutions for such models do not exist.

Four choices decide whether the method works: the cost function (the goal; Mean Squared Error for regression and Cross-Entropy Loss for classification are common), the gradient calculation (the direction), the learning rate (the step size) and the stopping criterion. The next parts take them in that order.

**Running example.** The CEO starts by believing 30 lakh is a reasonable budget. Profit is evaluated, the gradient says profit improves with more spending, and the budget moves up. With a well-chosen step size the sequence runs 30, 45, 58, 68, 75 lakh: the steps shorten as the gain is exhausted, and at 75 lakh no improvement remains. The algorithm never knew the number 75 in advance; each move rested on the local slope alone.

```mermaid
flowchart LR
  A["Initial guess"] -->|evaluate| B["Gradient"]
  B -->|improve| C["Update"]
  C -->|repeat| A
  C -.->|no gain| D["Stop"]
```

That outlines the loop. The next part explains what the gradient is, and why the step goes against it.

## Part 2: The gradient and the descent step
A descent-based method works like a blindfolded traveller coming down a mountain: each step is decided by the slope underfoot, never by knowledge of the destination.

The **gradient** $\nabla J(w)$ carries two things: a direction (toward steepest increase) and a magnitude (how steep). A large magnitude means substantial improvement is still available; a magnitude near zero means an optimum is close.

If the goal is the bottom of a cost curve, the algorithm walks opposite to the gradient:

$$w_{k+1} = w_k - \alpha\,\nabla J(w_k)$$

| Symbol | Meaning |
| --- | --- |
| $w_k$ | Current parameters at iteration $k$ |
| $\nabla J(w_k)$ | Gradient of the loss at $w_k$; the direction of steepest increase |
| $-$ | Reverses the direction, because the loss is being minimised |
| $\alpha$ | Learning rate: how far to move |
| $w_{k+1}$ | New parameters, the start of the next iteration |

For a maximisation problem such as profit, the sign flips: $x_{k+1}=x_k+\alpha\nabla P(x_k)$. The gradient is the same; the sign follows the goal. (The material also writes the parameters as $\omega$; $w$ and $\omega$ mean the same thing.)

Because the step is proportional to the gradient, the pace adjusts itself: far from the optimum the gradient is large and the step big; near it the gradient shrinks and so does the step.

**Worked example 1: minimising a loss.** Let $J(w)=(w-3)^2$. Its gradient is $J'(w)=2(w-3)$ and its minimum is at $w=3$. Take $w_0=0$ and $\alpha=0.1$.

| $k$ | $w_k$ | $\nabla J(w_k)=2(w_k-3)$ | $w_{k+1}=w_k-0.1\cdot\nabla J$ |
| --- | --- | --- | --- |
| 0 | 0 | $-6$ | $0-0.1(-6)=0.6$ |
| 1 | 0.6 | $-4.8$ | $0.6+0.48=1.08$ |
| 2 | 1.08 | $-3.84$ | $1.08+0.384=1.464$ |

The gradient is negative, so subtracting it moves $w$ up toward 3. The distance to the minimum goes $3\to2.4\to1.92\to1.536$, a factor of $1-2(0.1)=0.8$ each step. The gradient shrinks too ($-6,-4.8,-3.84$), so the steps shrink.

**Worked example 2: the start-up's profit, as ascent.** Take $P(x)=150x-x^2$, so $P'(x)=150-2x$. Start at $x_0=30$ with $\alpha=0.25$ and step along the gradient because profit is maximised.

| $k$ | $x_k$ | $P'(x_k)=150-2x_k$ | $x_{k+1}=x_k+0.25\,P'(x_k)$ |
| --- | --- | --- | --- |
| 0 | 30 | 90 | $30+22.5=52.5$ |
| 1 | 52.5 | 45 | $52.5+11.25=63.75$ |
| 2 | 63.75 | 22.5 | $63.75+5.625=69.375$ |

The gap to 75 halves each time ($45,22.5,11.25,5.625$) and the steps shorten, exactly as in the budget story. These illustrative numbers differ from the 30, 45, 58, 68, 75 path above because that path uses a different step size.

**First-order** means only first derivatives are used. The algorithm never needs the whole profit function, only the local slope at the point now occupied. Methods that also use curvature, such as Newton's method, are higher-order and cost more per step (week 6). The next part asks where the gradient comes from for a real model.

## Part 3: Where the gradient comes from in learning
For a neural network the objective is not profit but prediction error. The loss function $J(w)$ scores how far predictions $\hat y$ sit from actual values $y$, where $w$ holds the network's weights. For regression a typical loss is mean squared error:

$$J=\frac{1}{N}\sum_{i=1}^{N}(y_i-\hat y_i)^2$$

where $N$ is the number of examples, $y_i$ the actual value and $\hat y_i$ the prediction for example $i$. A larger error gives a larger loss. Learning becomes an optimisation problem: find the weights that minimise $J$.

The gradient for every weight comes from **backpropagation**. The forward pass carries the input to a prediction; the loss compares it with the truth; then the chain rule carries the error backwards to give $\partial J/\partial w$ for each weight. Weights that contributed more to the error receive larger corrections.

```mermaid
flowchart LR
  A["Input"] -->|forward pass| B["Prediction"]
  B -->|compare with y| C["Loss J"]
  C -->|chain rule| D["Gradient"]
  D -->|update w| A
```

The reading of the numbers matters. A large loss means the prediction is far from the outcome. A large gradient means the surface is steep, so improvement remains. A gradient near zero means the surface has flattened: an optimum is close, and this is **convergence**. Early iterations improve a lot because the error is large; as loss and gradient fall, updates become finer.

This sets up the missing decision. The gradient fixes the direction, but how far should each step go? That is the learning rate.

## Part 4: Choosing the step size
The learning rate $\alpha$ controls distance, never direction. A good value reaches the optimum quickly; a poor one slows learning dramatically or prevents convergence.

Use Worked example 1 ($J=(w-3)^2$, $w_0=0$) to see the three regimes. The update is $w_{k+1}=w_k-\alpha\cdot2(w_k-3)$, so the error $w-3$ is multiplied by $1-2\alpha$ each step.

| $\alpha$ | Factor $1-2\alpha$ | Behaviour |
| --- | --- | --- |
| 0.001 | 0.998 | Error shrinks by only 0.2% per step: stable but thousands of iterations |
| 0.1 | 0.8 | Smooth convergence: errors 3, 2.4, 1.92, 1.536 |
| 0.5 | 0 | Lands on the minimum in one step (a special case for this quadratic) |
| 1.1 | $-1.2$ | Overshoots and grows: diverges |

For $\alpha=1.1$: $w_1=0-1.1(-6)=6.6$ (error 3.6, now on the other side), then $w_2=6.6-1.1\cdot2\cdot3.6=-1.32$ (error $-4.32$). The error grows in size each step, so the run oscillates and diverges: the loss rises instead of falling.

In the start-up's terms: too small, and the estimate creeps 30, 32, 34, 36 lakh, safe but costly in iterations; too large, and the budget leaps from 30 to 95 lakh and swings back to 45, repeatedly passing 75. The largest workable rate is therefore not the best strategy.

An appropriate rate is rarely known beforehand, since it depends on model complexity, dataset size and the shape of the objective. Three approaches are used:

| Approach | What it does |
| --- | --- |
| Trial and error | Choose an initial rate and refine it by experiment |
| Scheduling | Reduce the step size as the run progresses |
| Adaptive algorithms (AdaGrad, RMSProp, Adam) | Adapt the rate automatically for individual parameters; now standard in business applications |

The learning rate is what practitioners tune most, because it affects both training time and final performance. With the gradient it forms the whole algorithm: one decides where to move, the other how far.

## Part 5: Running it in practice
Gradient descent could in principle run forever, so a stopping rule must be stated. Four are common:

1. A predefined number of iterations (or epochs, full passes over the data).
2. The change in cost between iterations falls below a tolerance.
3. The gradient norm $\|\nabla J\|$ approaches zero.
4. Prediction accuracy is good enough for the decision.

They do not always agree on when to stop, so the choice balances computation spent against accuracy gained.

**Cost per iteration.** The gradient calculation is the most expensive part. Simple models allow analytical derivatives; deep networks with millions of parameters need backpropagation with automatic differentiation. Practitioners reduce the cost with vectorised matrix operations rather than element-by-element arithmetic, GPUs, and parallel frameworks. Efficient implementation matters as much as the algorithm.

**Settings that must work together.** A well-designed cost function targets the right business objective; accurate gradients give reliable directions; an appropriate learning rate balances speed against stability; sensible initialisation (the starting parameter values) keeps the run out of unsuitable regions; and a good stopping rule ends it at the right moment. Watch the loss curve:

| Symptom | Likely cause and fix |
| --- | --- |
| Loss oscillates | Learning rate too large; reduce $\alpha$ |
| Loss falls extremely slowly | Rate too small; raise $\alpha$, or check the gradients |
| Loss rises | Rate too large, or a bug in the gradient |

Diagnose oscillation by checking $\alpha$ first, not the model architecture.

## How the pieces connect
Iteration replaces an exact solve with many cheap local steps. The gradient supplies the direction, the minus sign turns "uphill" into "downhill", the learning rate sets the distance, backpropagation supplies gradients for large models, and stopping rules end the run. Every step uses only the slope, which is why a single $\alpha$ must serve all regions of the surface. Week 6 removes that limitation by adding curvature.

## Common mistakes
- "Follow the gradient" for a minimisation. The gradient points uphill; subtract it to minimise, add it to maximise.
- Thinking $\alpha$ changes the direction. It changes only the distance.
- Choosing the largest $\alpha$ that does not blow up. Overshoot and oscillation come first.
- Treating a small step as a bug. A tiny $\alpha$ is stable but slow.
- Assuming the loop stops by itself. A criterion has to be set.

## Quick recall
**Q:** What are the five steps of iterative optimisation? **A:** Guess, evaluate, improve, update and repeat, stop.
**Q:** Why not solve $f'=0$ for a deep network? **A:** Too many variables; only local slope is feasible.
**Q:** What two things does $\nabla J$ report? **A:** The direction of steepest increase and how steep it is.
**Q:** What is the update for minimisation? **A:** $w_{k+1}=w_k-\alpha\nabla J(w_k)$.
**Q:** What does first-order mean? **A:** Only first derivatives are used.
**Q:** What does backpropagation do? **A:** It supplies $\nabla J$ for every weight via the chain rule.
**Q:** What does an $\alpha$ that is too large do? **A:** Oscillation or divergence.
**Q:** What are the four stopping criteria? **A:** Iteration cap, small change in $J$, small $\|\nabla J\|$, target accuracy.
**Q:** What is the most expensive part of an iteration? **A:** The gradient computation.

## One-line summary
Gradient descent repeatedly steps against the gradient with learning rate $\alpha$: the gradient gives the direction, $\alpha$ the distance, and an explicit rule ends the run.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S.T.E.P.S.** (Iterative Gradient Descent)
- **S**tart: initialise weights $w_0$
- **T**est loss: evaluate $J(w_k)$ via a forward pass
- **E**xtract slope: compute $\nabla J(w_k)$ via backpropagation (steepest **uphill**)
- **P**ush downhill: update $w_{k+1} = w_k - \alpha \nabla J(w_k)$
- **S**top: quit when $\|\nabla J\|$, $|\Delta J|$, epochs or accuracy hits the target

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **$\nabla J$ vs $\alpha$** | Direction vs Distance | $\nabla J$ says **which way**; $\alpha$ says **how far** |
| **Minus = Min** | $w - \alpha \nabla J$ | Subtract $\nabla J$ to **minimise**; add it to **maximise** |
| **$\alpha$ Goldilocks** | Too small / Just right / Too big | Too small = crawl; too big = **oscillate or diverge** |
