# Week 6: Second-Order Methods and Newton's Method

## Where this fits
Week 5 built gradient descent on one piece of local information, the slope. The gradient says which way the objective falls, but the learning rate has to guess how far to go. That guess is the weakness: two points can report the same slope while the surface at one is nearly flat and at the other sharply bent, and a single step size cannot serve both. In a narrow valley the result is a zig-zag from side to side.

This week adds the missing piece, curvature: how fast the slope itself is changing. In one variable it is the second derivative; in several it is the Hessian matrix. Newton's method uses slope and curvature together, so the step is scaled and turned by the shape of the surface rather than by a tuned constant. It buys very fast convergence near the answer and costs a much more expensive iteration, so the week ends by comparing it with gradient descent. Week 7 turns to a special family of problems, quadratic programming, where curvature is exactly what defines the problem.

The thread through the week is the start-up's profit (week 4), where the second derivative of profit records diminishing returns, followed by a small one-variable Newton run and then the classic Rosenbrock test function.

## What you will learn
- Explain why slope alone cannot choose a good step, and what curvature adds.
- Build and read the Hessian matrix, including its diagonal and off-diagonal entries.
- Derive and apply the Newton step in one variable and in several.
- Carry out a Newton iteration by hand, including on the Rosenbrock function.
- Compare linear and quadratic convergence, and weigh the cost of each iteration.
- Choose between gradient descent and Newton's method for a given problem.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| First-order method | Uses the slope only | Gradient descent |
| Second-order method | Uses slope and curvature | Newton's method |
| Curvature | How rapidly the slope changes | $f''(x)$ |
| Hessian $H$ | Matrix of all second partial derivatives | $2\times2$ for two variables |
| Positive / negative definite | All curvature positive (bowl) / all negative (hill) | Minimum / maximum |
| Saddle | Curves up in one direction and down in another | Needs two or more variables |
| Newton step | Step that jumps to the stationary point of a local quadratic model | $-f'/f''$ |
| Zig-zag | Crossing a narrow valley side to side | Steepest descent |
| Linear / quadratic convergence | Error falls by a fixed fraction / error is squared | Rates of shrinking |
| Ill-conditioned Hessian | A curvature matrix that gives an unreliable direction | Needs damping |

## Part 1: Why slope is not enough
Gradient descent is first-order because it uses the first derivative alone. The gradient reports the local slope and therefore which way the objective rises or falls. It does not report how that slope is changing. The second derivative reports exactly that.

Consider two places where the gradient has about the same value. One sits in a nearly flat region, where the slope changes slowly and a long step would be safe. The other sits in a sharply curved region, where the same step would overshoot. Gradient descent reads them the same way and compensates with the learning rate and trial and error: a rate safe in a steep region crawls in a flat one, and a rate raised to cross the flat region overshoots in the steep one. In several dimensions this produces the zig-zag in narrow valleys.

In one variable, curvature is $f''(x)$. Positive means the function bends upward (a bowl, as near a local minimum); negative means it bends downward (a hill, as near a local maximum); the size says how fast the slope is turning. For the start-up, $P'(x)$ is the marginal effect of marketing on profit and $P''(x)$ says how that effect is changing. A negative $P''$ means each extra rupee helps less: diminishing returns in symbols. With $P(x)=150x-x^2$, moving the budget from 30 to 40 lakh raises profit by $4400-3600=800$, while from 70 to 80 it changes profit by $5600-5600=0$: the slope $P'(x)=150-2x$ shrinks steadily as spend grows, and $P''=-2$ is the rate of that shrinkage.

| Information | Question it answers |
| --- | --- |
| $f'(x)$ or $\nabla f$ | Which way should I move? |
| $f''(x)$ or $H$ | How fast is the slope turning, so how far should I move? |

First-order: $x_{k+1}=x_k-\alpha\nabla f(x_k)$, where $\alpha$ carries no curvature information. Second-order methods use value, slope and curvature together to build a local quadratic picture of the surface. The trade is not larger steps but better informed ones, bought with a more expensive iteration. To use curvature in several variables we first need its multivariable form.

## Part 2: The Hessian, curvature in many variables
Real decisions involve several variables at once: marketing spend $x$, sales-promotion spend $y$, price, and more. The gradient becomes a vector of first partial derivatives. Curvature must be described in several directions, and also for interactions: how changing one variable alters the slope with respect to another. The result is a matrix, the **Hessian**:

$$H_{ij}=\frac{\partial^2 f}{\partial x_i\,\partial x_j}$$

where $x_i$ and $x_j$ are the $i$th and $j$th decision variables. For two variables $x,y$:

$$H=\begin{bmatrix}\dfrac{\partial^2 f}{\partial x^2} & \dfrac{\partial^2 f}{\partial x\,\partial y}\\[2mm] \dfrac{\partial^2 f}{\partial y\,\partial x} & \dfrac{\partial^2 f}{\partial y^2}\end{bmatrix}$$

- The **diagonal entries** are the curvature of each variable on its own: for example, how the slope in marketing changes as marketing changes.
- The **off-diagonal entries** are interactions: how a change in marketing alters the marginal effect of sales promotion, and the reverse. For a smooth function the two off-diagonal entries are equal, so $H$ is symmetric.

For a quadratic function $f(x)=\tfrac12x^\top Hx+c^\top x$, the gradient is $Hx+c$ and the Hessian is the constant matrix $H$.

The shape of the surface follows from the signs of the curvature (technically, the eigenvalues of $H$, its curvature along its principal directions):

| Curvature | Shape | Meaning |
| --- | --- | --- |
| Positive in every direction (positive definite) | Bowl | Expected near a local minimum |
| Negative in every direction (negative definite) | Hill | Expected near a local maximum |
| Positive one way, negative another (indefinite) | Saddle | Only possible with two or more variables |

This extends week 4's second-order test to many variables. The sentence to carry forward: the gradient tells us where to move; the Hessian tells us how the landscape bends around us. The same gradient behaves very differently depending on which shape surrounds it. Next we use both in one update.

## Part 3: The Newton step
Newton's method starts from the same goal as week 4: for an unconstrained interior optimum, find $x^*$ where $f'(x^*)=0$ (in several variables, where $\nabla f=0$). It treats this as an equation to solve, using curvature to find an efficient path.

**One variable.** Around the current point $x_k$, approximate the function by its second-order Taylor expansion, built from the current value, slope and curvature, with $\Delta x$ the proposed move:

$$f(x_k+\Delta x)\approx f(x_k)+f'(x_k)\,\Delta x+\tfrac12 f''(x_k)\,\Delta x^2$$

Differentiate with respect to $\Delta x$ and set to zero: $f'(x_k)+f''(x_k)\Delta x=0$, so

$$\Delta x=-\frac{f'(x_k)}{f''(x_k)},\qquad x_{k+1}=x_k+\Delta x$$

Slope is in the numerator, curvature in the denominator: sharp curvature shortens the step, flat curvature lengthens it. The step is scaled by geometry, not by a tuned constant.

**Several variables.** The gradient is a vector and the second derivative is the Hessian $H(x_k)$:

$$d_k=-H(x_k)^{-1}\nabla f(x_k),\qquad x_{k+1}=x_k+d_k$$

where $d_k$ is the **Newton direction**. The gradient supplies the slope in every dimension; $H^{-1}$ adjusts it for curvature and interactions, so the direction is generally not the negative gradient.

**Algorithm.**
1. Choose a starting point $x_0$.
2. Compute the gradient and Hessian at $x_k$.
3. Compute the Newton direction $d_k$.
4. Update $x_{k+1}=x_k+d_k$.
5. Recompute at the new point (both are local), and stop when $\|\nabla f(x_k)\|$ is below a tolerance.

**Implementation detail.** Code does not form $H^{-1}$. It solves the linear system $H\,d=-\nabla f$, which is faster and numerically steadier. Numerical work rarely gives an exact zero, so alternative stopping rules are a small change in $f$ between iterations or a maximum iteration count.

```mermaid
flowchart LR
  A["x_k"] -->|gradient and Hessian| B["Linear system"]
  B -->|"solve H d = -grad"| C["d_k"]
  C -->|"x_k + d_k"| D["x_k+1"]
  D -->|recompute| A
```

**Worked example 1 (one variable, illustrative).** Minimise $f(x)=e^x-2x$. Then $f'(x)=e^x-2$ and $f''(x)=e^x>0$, so $f$ is convex; the minimum is at $x^*=\ln 2\approx0.693147$. Start at $x_0=1$.

| $k$ | $x_k$ | $f'(x_k)$ | $f''(x_k)$ | $\Delta x=-f'/f''$ | $x_{k+1}$ | Error after step |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1.000000 | 0.718282 | 2.718282 | $-0.264241$ | 0.735759 | 0.0426 |
| 1 | 0.735759 | 0.087065 | 2.087065 | $-0.041717$ | 0.694042 | 0.000895 |
| 2 | 0.694042 | 0.001791 | 2.001791 | $-0.000895$ | 0.693147 | $4\times10^{-7}$ |

The error goes $0.307\to0.0426\to0.000895\to0.0000004$. This is the fast ending that part 5 explains. For a purely quadratic function like $f(x)=(x-3)^2$, the model is exact, so one step from any start lands on the minimum: from $x=0$, $f'=-6$, $f''=2$, $\Delta x=3$.

## Part 4: A two-variable run on the Rosenbrock function
The Rosenbrock function is a standard test problem with a narrow, curved valley that defeats a purely first-order approach:

$$f(x,y)=100\,(y-x^2)^2+(1-x)^2$$

It has two variables and no constraints. Its global minimum is at $(1,1)$ where $f=0$. We start at $(-1.2,\,1)$. Its derivatives are

$$f_x=-400x(y-x^2)-2(1-x),\quad f_y=200(y-x^2)$$

$$f_{xx}=1200x^2-400y+2,\quad f_{xy}=-400x,\quad f_{yy}=200$$

**Step 1, gradient at $(-1.2,1)$.** Here $y-x^2=1-1.44=-0.44$.
- $f_x=-400(-1.2)(-0.44)-2(2.2)=-211.2-4.4=-215.6$
- $f_y=200(-0.44)=-88$

The gradient is not zero, so improvement remains.

**Step 2, Hessian.**
- $f_{xx}=1200(1.44)-400(1)+2=1728-400+2=1330$
- $f_{xy}=-400(-1.2)=480$
- $f_{yy}=200$

$$H=\begin{bmatrix}1330&480\\480&200\end{bmatrix}$$

The large off-diagonal entry shows strong coupling between the variables: a narrow, tilted valley.

**Step 3, solve $H\,d=-\nabla f$**, that is $1330\,d_1+480\,d_2=215.6$ and $480\,d_1+200\,d_2=88$. The determinant is $1330\cdot200-480^2=266000-230400=35600$.
- $d_1=(215.6\cdot200-480\cdot88)/35600=(43120-42240)/35600=880/35600\approx0.0247$
- $d_2=(1330\cdot88-480\cdot215.6)/35600=(117040-103488)/35600=13552/35600\approx0.3807$

**Step 4, update.** $x_1=(-1.2+0.0247,\;1+0.3807)=(-1.1753,\;1.3807)$.

The Newton direction $(0.0247,\,0.3807)$ is not the negative gradient $(215.6,\,88)$. The Hessian has turned and rescaled it to follow the valley instead of cutting across it. The new point becomes the next start, and both gradient and Hessian are recomputed there.

## Part 5: How fast, and at what price
**Convergence** describes how an iterative method approaches the optimum. With $x^*$ the optimum and $x_k$ the estimate at iteration $k$, the error is $e_k=\|x_k-x^*\|$, and convergence means this shrinks. The rate compares successive errors.

| Rate | Pattern | Meaning |
| --- | --- | --- |
| Linear | $e_{k+1}\approx\rho\,e_k$, $0<\rho<1$ | Each error is a fixed fraction of the last |
| Quadratic | $e_{k+1}\le C\,e_k^2$ | Each error is roughly the square of the last |

Starting from an error of $1/10$, quadratic convergence gives $1/100$, then $1/10{,}000$, while linear convergence with, say, $\rho=0.5$ gives only $1/20$ and $1/40$. First-order methods often converge linearly near a well-behaved optimum (in week 5 the factor was $0.8$); Newton-type methods can converge quadratically. Worked example 1 shows it: $0.0426^2\approx0.0018$, and the next error was $0.0009$, of the same order as the square.

Quadratic convergence is normally a local property. It holds once the iterates are close enough and the function is smooth. A run may move cautiously at first and only later enter that region, so it is not a promise from every starting point.

A rate is not a bill. A first-order step needs the gradient. A Newton step must obtain and process curvature: with $n$ variables a dense Hessian has $n^2$ entries to store, and solving the linear system takes work that grows roughly as $n^3$. The useful measure is

$$\text{total cost}\approx(\text{iterations})\times(\text{cost per iteration}).$$

Ten expensive iterations are not automatically better than a hundred cheap ones. The extra work pays when high precision is wanted, the problem is smooth, derivatives are reliable and $n$ is manageable. It pays less when gradients are noisy, derivatives are costly or the objective is irregular. For very large problems practitioners avoid a full curvature matrix and use approximations.

## Part 6: Gradient descent versus Newton's method
| Dimension | Gradient descent | Newton's method |
| --- | --- | --- |
| Search direction | $-\nabla f$, steepest; can point across a narrow valley | $-H^{-1}\nabla f$, turned and scaled by curvature; more direct |
| Convergence | Typically linear near the optimum | Can be quadratic, locally and under conditions |
| Cost per iteration | Cheap: gradient, learning rate, update | Hessian of $n^2$ entries plus a linear system |
| Accuracy | High with enough iterations; easy to control through $\alpha$ | High in few iterations; needs safeguards if $H$ is ill-conditioned |

Newton's method wins on iteration count; on total cost the answer depends on problem size. Newton also brings numerical issues: the Hessian may be ill-conditioned or may fail to give a descent direction, so practical code adds damping, a line search (choosing the step length along $d_k$) or a modified Hessian. Gradient descent is easier to control because $\alpha$ regulates the step directly.

- **Choose gradient descent** when the problem is very high-dimensional (millions of parameters, as in deep learning), gradients are cheap and a full Hessian is impractical.
- **Choose Newton's method** when the problem is smaller and smooth, curvature is reliable and precision is worth the cost.

Hybrid and approximate second-order methods sit between the two. The question is not which is better but which trade-off the problem calls for.

```mermaid
flowchart TB
  A["Gradient descent"] -->|many cheap steps| C["High-precision answer"]
  B["Newton's method"] -->|few costly steps| C
```

## How the pieces connect
Slope alone cannot tell flat ground from a sharp bend, so curvature is added. In many variables curvature becomes the Hessian. A local quadratic model built from value, slope and curvature has a stationary point that gives the Newton step. The Rosenbrock run shows the step turning with the valley. Quadratic convergence explains why few iterations suffice, and the $n^2$ storage and $n^3$ solve explain why the method is not used everywhere.

## Common mistakes
- Assuming the same gradient at two points means the same good step. Compare the Hessians.
- Forming $H^{-1}$ explicitly in code. Solve $H\,d=-\nabla f$.
- Treating quadratic convergence as global. It is local.
- Comparing methods on iteration count alone. Multiply by cost per iteration.
- Expecting the Newton direction to equal $-\nabla f$. The Hessian rotates and rescales it.

## Quick recall
**Q:** What does second-order information add to the gradient? **A:** Curvature, how the slope changes.
**Q:** What do the Hessian's diagonal and off-diagonal entries report? **A:** Each variable's own curvature, and the interactions between variables.
**Q:** What is the one-variable Newton step? **A:** $\Delta x=-f'(x_k)/f''(x_k)$.
**Q:** What is the multi-variable Newton direction? **A:** $d_k=-H^{-1}\nabla f(x_k)$.
**Q:** What equation is Newton's method solving? **A:** $\nabla f(x)=0$.
**Q:** Why solve $H\,d=-\nabla f$ rather than invert $H$? **A:** It is faster and numerically more stable.
**Q:** What does quadratic convergence mean? **A:** The error roughly squares each step, near the solution.
**Q:** Why does gradient descent zig-zag in a valley? **A:** The steepest direction points across the valley and ignores curvature.
**Q:** When is Newton's method preferred? **A:** Moderate dimension, smooth $f$, reliable $H$, and a need for fast local convergence.

## One-line summary
Newton's method combines gradient and Hessian so each step is curvature-informed: fewer iterations are needed, but each one pays for the Hessian and a linear solve.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C.U.R.V.E.** (Second-Order & Newton's Method)
- **C**urvature ($H$): symmetric matrix of second partials; diagonal = own bend, off-diagonal = coupling
- **U**pdate: $x_{k+1} = x_k - H(x_k)^{-1}\nabla f(x_k)$ (jump to the bottom of the local parabola)
- **R**otate and rescale: $H^{-1}$ bends $-\nabla f$ along narrow valleys (no zig-zag)
- **V**ery fast locally: **quadratic** convergence ($e_{k+1} \lesssim C e_k^2$) near $x^\star$
- **E**xpensive per step: $O(n^2)$ storage, about $O(n^3)$ solve; solve $Hd = -\nabla f$, never invert $H$

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **G vs H** | **G**radient vs **H**essian | Gradient = **where** to move; Hessian = **how** the floor bends |
| **GD vs NM** | Many cheap vs few costly | **GD**: cheap steps, linear, millions of weights; **NM**: costly steps, quadratic, moderate $n$ |
| **Eigen-signs** | $+$, $-$, mixed | All $+$ = bowl (min); all $-$ = hill (max); mixed = **saddle** ($n \ge 2$) |
