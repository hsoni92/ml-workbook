# Week 6: Second-Order Methods and Newton's Method

## What you will learn
- Why slope alone is insufficient when curvature differs across the landscape.
- The Hessian $H$ as organised curvature; the Newton step and algorithm.
- Quadratic vs linear convergence and the cost of curvature per iteration.
- When to prefer Gradient Descent versus Newton.

## Motivation for second-order methods
**Simple idea:** Two places can share the same gradient but need different step lengths — flat bowls versus tight valleys. First-order methods guess distance with a fixed $\alpha$; second-order methods **read curvature**.

**Analogy:** Driving on a highway vs a hairpin: the steering wheel angle might match, but safe speed does not.

- **First-order:** $x_{k+1} = x_k - \alpha \nabla f(x_k)$ — direction from $\nabla f$, distance from tuned $\alpha$.
- **Curvature** (second derivative in 1D): how fast the slope itself changes.
  - $f'' > 0$: bowl-shaped near a minimum.
  - $f'' < 0$: hill / diminishing marginal returns (e.g. extra marketing rupees help less).
- Narrow valleys cause **zig-zag** for GD: steepest descent cuts across the valley, not along it.

| Information | Answers |
| --- | --- |
| $f'(x)$, $\nabla f$ | Which way to move |
| $f''(x)$, $H$ | How aggressively the slope is turning |

```mermaid
flowchart LR
  slope[Gradient] -->|direction| step
  curve[Hessian] -->|scale turn| step
  step -->|update x| next[Next iterate]
```

## Curvature and the Hessian matrix
**Simple idea:** In many variables, curvature is a symmetric matrix $H$ of second partial derivatives. Diagonal = each variable's own bending; off-diagonal = interactions.

**Analogy:** A mattress: pressing one corner dips nearby zones — cross-terms describe coupled sag.

- For $f(x) = \frac{1}{2}x^\top H x + c^\top x$ (quadratic), $\nabla f = Hx + c$ and $\nabla^2 f = H$ **constant**.
- Entries: $H_{ij} = \frac{\partial^2 f}{\partial x_i \partial x_j}$.
- Shapes from eigen-signs:
  - **Positive definite:** bowl (minimum).
  - **Negative definite:** hill (maximum).
  - **Indefinite / mixed:** **saddle** — only possible in $n \ge 2$.

Memorise: **gradient $\Rightarrow$ where to move; Hessian $\Rightarrow$ how the landscape bends around you.**

**Gotcha:** Same $\nabla f$ at two points does **not** imply the same good step — compare $H$.

## Newton's method: foundations and algorithm
**Simple idea:** Locally approximate $f$ by a quadratic (Taylor to second order), jump to that parabola's minimiser, recompute at the new point.

**Analogy:** Fit a tangent parabola under your feet and step to its bottom; refit after each step.

1D Newton step from stationarity of the quadratic model:
$$ \Delta x = -\frac{f'(x_k)}{f''(x_k)}, \quad x_{k+1} = x_k + \Delta x $$

Multi-dimensional form:
$$ d_k = -H(x_k)^{-1}\nabla f(x_k), \quad x_{k+1} = x_k + d_k $$

- Target equation: $\nabla f(x^\star) = 0$ (stationary point), not "search the whole curve".
- **Algorithm:** start $x_0$ $\to$ compute $\nabla f$, $H$ $\to$ solve for direction $\to$ update $\to$ stop when $\|\nabla f\|$ small.
- Implementation: solve $H d = -\nabla f$ — **do not** form $H^{-1}$ explicitly (stabler, faster).

```mermaid
flowchart LR
  xk -->|grad and Hessian| system
  system -->|solve Hd equals minus grad| dk
  dk -->|xk plus dk| xk1
  xk1 -->|recompute| xk
```

## Rosenbrock worked example
**Simple idea:** Rosenbrock's banana valley traps first-order zig-zag; one Newton step already bends toward the channel.

**Problem:** minimise $100(y-x^2)^2 + (1-x)^2$, start $(-1.2,\,1)$, known minimum $(1,1)$.

At start (approximate):
- $\nabla f \approx (-215.6,\,-88)^{\top}$ — not optimal.
- $H \approx \begin{bmatrix}1330 & 480\\480 & 200\end{bmatrix}$ — strong coupling / narrow valley.
- Newton direction $d_0 \approx (0.0247,\,0.3807)^{\top}$ — **not** $-\nabla f$.
- $x_1 \approx (-1.1753,\,1.3807)$ after one step.

**Lesson:** $H$ **rotates and rescales** the raw gradient direction.

## Convergence rates and complexity
**Simple idea:** Convergence asks how fast error $\|x_k - x^\star\|$ shrinks. **Linear:** each error is a fixed fraction of the last. **Quadratic:** error squares each step (locally).

**Analogy:** Linear: pay 10% of a debt each month. Quadratic: remaining debt shrinks like squaring a small number — explosive finish near zero.

| Rate | Error pattern (schematic) |
| --- | --- |
| Linear | $e_{k+1} \approx \rho e_k$, $0<\rho<1$ |
| Quadratic (local) | $e_{k+1} \lesssim C e_k^2$ |

**Cost per Newton iteration:**
- Store dense $H$: $O(n^2)$ entries.
- Solve linear system: $O(n^3)$ naive; still dominates GD for large $n$.
- **Total bill** $\approx$ (iterations) $\times$ (cost per iteration) — few expensive steps vs many cheap ones.

**Gotcha:** Quadratic convergence is **local** — early iterates may crawl until near $x^\star$ and smoothness holds.

## Gradient descent vs Newton's method
**Simple idea:** No universal winner — trade iteration count against per-step price and problem dimension.

| Dimension | Gradient Descent | Newton's Method |
| --- | --- | --- |
| Direction | $-\nabla f$ (steepest) | $-H^{-1}\nabla f$ (curvature-shaped) |
| Convergence | Often linear | Can be quadratic (local) |
| Per-step cost | $O(n)$ grad | $O(n^2)$–$O(n^3)$ with full $H$ |
| Scale | Millions of parameters | Moderate $n$, smooth $f$ |

**Choose GD when:** very high $n$, cheap gradients, full Hessian impractical (deep learning default).

**Choose Newton when:** smaller smooth problems, accurate derivatives, need few high-precision steps.

**Safeguards in practice:** damping, line search, modified Hessian if $H$ is ill-conditioned or not descent.

```mermaid
flowchart TB
  GD[Gradient Descent] -->|many cheap steps| ans[High precision]
  NM[Newton Method] -->|few costly steps| ans
```

## Quick recall
**Q:** What does second-order add beyond gradient? **A:** Curvature — how slope changes.
**Q:** Hessian diagonal vs off-diagonal? **A:** Own-variable curvature vs cross-variable interaction.
**Q:** 1D Newton step? **A:** $\Delta x = -f'(x_k)/f''(x_k)$.
**Q:** Multi-D Newton direction? **A:** $d_k = -H^{-1}\nabla f(x_k)$.
**Q:** What equation is Newton solving? **A:** $\nabla f(x)=0$.
**Q:** Why solve $Hd=-\nabla f$ instead of inverting? **A:** Numerical stability and efficiency.
**Q:** Quadratic convergence meaning? **A:** Error roughly squares each step near solution (local).
**Q:** Why zig-zag in valleys? **A:** Steepest descent cuts across; ignores curvature coupling.
**Q:** When favour Newton? **A:** Moderate dimension, smooth $f$, reliable $H$, need fast local convergence.

## One-line summary
Newton's method combines gradient and Hessian so each step is curvature-informed — fewer iterations possible, but each iteration pays for $H$ and a linear solve.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C.U.R.V.E.** (Second-Order & Newton's Method)
- **C**urvature ($H$) — symmetric matrix of second partials; diagonal = own bend, off-diagonal = coupling
- **U**pdate — $x_{k+1} = x_k - H(x_k)^{-1}\nabla f(x_k)$ (jump to tangent parabola's bottom)
- **R**otate & rescale — $H^{-1}$ bends $-\nabla f$ along narrow valleys (no zig-zag!)
- **V**ery fast locally — **quadratic** convergence ($e_{k+1} \lesssim C e_k^2$) near $x^\star$
- **E**xpensive per step — $O(n^2)$ storage, $O(n^3)$ solve; solve $Hd = -\nabla f$, never invert $H$

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **G vs H** | **G**radient vs **H**essian | Gradient = **where** to move; Hessian = **how** the floor bends |
| **GD vs NM** | Many cheap vs Few costly | **GD**: $O(n)$, linear, millions of weights; **NM**: $O(n^3)$, quadratic, moderate $n$ |
| **Eigen-signs** | $+$, $-$, Mixed | All $+$ = bowl (min); all $-$ = hill (max); mixed = **saddle** ($n \ge 2$) |
