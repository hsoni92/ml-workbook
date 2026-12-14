# Week 5: Iterative Optimisation and Gradient Descent

## What you will learn
- Why large-scale problems need repeated approximation instead of closed-form solutions.
- How the gradient supplies direction and magnitude, and why minimisation steps against it.
- The GD update, learning rate trade-offs, stopping rules, and what each iteration costs.

## Fundamentals of iterative optimisation
**Simple idea:** Do not solve for the perfect answer in one shot. Start with a guess, measure how good it is, nudge it in an improving direction, and stop when nudging helps no more.

**Analogy:** Tuning a radio dial: you never know the exact frequency in advance; you listen, turn a little, listen again, until the static clears.

- The five-step loop: **initialise** $\to$ **evaluate** $J$ or $\nabla J$ $\to$ **choose improvement** $\to$ **update** $\to$ **stop** when marginal gain vanishes.
- Module 4 set $f'(x)=0$ symbolically. With millions of weights, that algebra does not scale.
- Iterative methods need only **local** information at the current point.
- Four knobs that must agree: cost function, gradient supply, learning rate $\alpha$, stopping criterion.

| Setting | Role |
| --- | --- |
| Cost / loss $J(w)$ | Defines what "better" means (MSE, cross-entropy, profit) |
| Gradient $\nabla J$ | Direction and steepness of improvement |
| $\alpha$ | Step length along that direction |
| Stopping | When to quit spending compute |

```mermaid
flowchart LR
  guess -->|evaluate| slope
  slope -->|improve| update
  update -->|repeat| guess
  update -.->|no gain| stop
```

## Descent-based search and the gradient
**Simple idea:** The gradient $\nabla J(w)$ points uphill on the loss surface. To minimise, walk the opposite way. Step size is separate from direction.

**Analogy:** A blindfolded hiker on a slope: feel which way is steepest up, then step downhill.

- $\nabla J$ carries **direction** (steepest increase) and **magnitude** (how much room to improve remains).
- **First-order** methods use $\nabla J$ only — no Hessian, no global map of $J$.
- Update for minimisation:
  $$w_{k+1} = w_k - \alpha \nabla J(w_k)$$
- Maximising profit? Use $w_{k+1} = w_k + \alpha \nabla J(w_k)$ — same gradient, opposite sign.

**Gotcha:** "Follow the gradient" is correct only for **maximisation**. Minimising loss means **subtract** $\nabla J$.

## Gradient-based search in learning
**Simple idea:** Training a network is optimising weights $w$ to shrink prediction error. Forward pass predicts; loss scores error; backprop delivers $\nabla J$; the update moves weights.

**Analogy:** A report card after each quiz: who contributed to the mistake gets corrected most (large partial derivatives).

- $J(w)$ quantifies gap between prediction $\hat{y}$ and truth $y$.
- **Backpropagation:** forward pass $\to$ loss $\to$ chain rule backward $\to$ gradient per weight.
- Large $\|\nabla J\|$ $\Rightarrow$ still far from a flat region; $\|\nabla J\| \approx 0$ $\Rightarrow$ near a stationary point (**convergence**).
- Three practical convergence signals: small gradient, small $\Delta J$, or iteration budget exhausted.

```mermaid
flowchart LR
  x -->|forward| yhat
  yhat -->|compare y| loss
  loss -->|chain rule| grad
  grad -->|update w| x
```

## The update equation, term by term
**Simple idea:** One line of math is the whole learner: keep parameters, subtract scaled gradient, repeat.

$$ \omega_{k+1} = \omega_k - \alpha \nabla J(\omega_k) $$

| Term | Meaning |
| --- | --- |
| $\omega_k$ | Current parameters |
| $\nabla J(\omega_k)$ | Steepest **increase** direction for loss |
| $-$ | Flip to descent |
| $\alpha$ | How far to move this iteration |
| $\omega_{k+1}$ | Start point for next round |

- Steps **shrink automatically** when $\|\nabla J\|$ shrinks — no separate "slow down near the bottom" rule is required if $\alpha$ is sane.
- End-to-end loop: initialise $\omega$ $\to$ predict $\to$ loss $\to$ $\nabla J$ $\to$ update $\to$ until stop.

## Learning rate and step size
**Simple idea:** $\alpha$ controls **distance**, not direction. Too small: safe but painfully slow. Too large: bounce past the minimum (**oscillation**) or **diverge** (loss rises).

**Analogy:** Driving toward a parking spot: crawl and you waste time; stamp the accelerator and you overshoot the bay repeatedly.

| $\alpha$ regime | Behaviour |
| --- | --- |
| Very small (e.g. $10^{-3}$) | Stable, many iterations, high bill |
| Moderate | Smooth descent in reasonable time |
| Too large | Overshoot, oscillate, possible divergence |

Choosing $\alpha$ in practice:
- **Grid / trial** on a validation loss curve.
- **Scheduling:** decay $\alpha$ as training progresses.
- **Adaptive optimisers:** AdaGrad, RMSProp, Adam — per-parameter steps.

**Gotcha:** Diagnose oscillation first by checking $\alpha$, not by blaming the model architecture.

## Practical considerations
**Simple idea:** A run succeeds when cost, gradients, $\alpha$, initialisation, and stopping work as a system — not when any single knob is perfect alone.

**Stopping criteria (common four):**
1. Fixed iteration / epoch count.
2. $|\Delta J|$ below tolerance.
3. $\|\nabla J\|$ below tolerance.
4. Task metric (accuracy) good enough.

**Where time goes:** gradient computation dominates — automatic differentiation + vectorised ops + GPU parallelism.

| Symptom | Likely fix |
| --- | --- |
| Loss oscillates | Reduce $\alpha$ |
| Loss flatlines forever | Raise $\alpha$ or check gradients |
| Loss increases | $\alpha$ too large or bug in $\nabla J$ |

For regression, a typical loss is mean squared error:
$$ J = \frac{1}{N}\sum_{i=1}^{N}(y_i - \hat{y}_i)^2 $$

```mermaid
flowchart TB
  subgraph decisions [Every iteration]
    dir[Direction from grad]
    dist[Distance from alpha]
  end
  dir --> step[Combined step]
  dist --> step
```

## Quick recall
**Q:** Five steps of iterative optimisation? **A:** Guess, evaluate, improve, update/repeat, stop.
**Q:** Why not solve $f'=0$ for deep nets? **A:** Too many variables; only local slope is feasible.
**Q:** What two things does $\nabla J$ report? **A:** Direction of steepest increase and how steep.
**Q:** GD update for minimisation? **A:** $w_{k+1}=w_k-\alpha\nabla J(w_k)$.
**Q:** What does first-order mean? **A:** Uses first derivatives only.
**Q:** Role of backprop? **A:** Supplies $\nabla J$ w.r.t. every weight via chain rule.
**Q:** $\alpha$ too large symptom? **A:** Oscillation or divergence around optimum.
**Q:** Four stopping criteria? **A:** Iteration cap, small $\Delta J$, small $\|\nabla J\|$, target accuracy.
**Q:** Most expensive part per iteration? **A:** Gradient computation.

## One-line summary
Gradient Descent repeatedly steps **against** the gradient with learning rate $\alpha$ — direction from $\nabla J$, distance from $\alpha$, termination from explicit stopping rules.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S.T.E.P.S.** (Iterative Gradient Descent)
- **S**tart — initialise weights $w_0$
- **T**est loss — evaluate $J(w_k)$ via forward pass
- **E**xtract slope — compute $\nabla J(w_k)$ via backprop (steepest **uphill**)
- **P**ush downhill — update $w_{k+1} = w_k - \alpha \nabla J(w_k)$
- **S**top — quit when $\|\nabla J\|$, $|\Delta J|$, epochs, or accuracy hits target

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **$\nabla J$ vs $\alpha$** | Direction vs Distance | $\nabla J$ says **which way**; $\alpha$ says **how far** |
| **Minus = Min** | $w - \alpha \nabla J$ | Subtract $\nabla J$ to **minimise**; add $\nabla J$ to **maximise** |
| **$\alpha$ Goldilocks** | Too small / Just right / Too big | Too small = crawl; too big = **oscillate or diverge** |
