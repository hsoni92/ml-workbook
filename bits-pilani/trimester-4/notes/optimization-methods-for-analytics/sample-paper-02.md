# Sample Question Paper

## BITS Digital Comprehensive Examination — Model Question Paper (Weeks 5-8)

| Field | Value |
|-------|-------|
| Course Title | Optimization Methods for Analytics |
| Coverage | Weeks 5-8: Gradient Descent, Newton's Method, Quadratic Programming and KKT, Gradient Projection |
| Nature of Exam | Closed Book (No Internet) |
| Maximum Marks | 100 |
| Weightage | 40% |
| Duration | 2.5 Hours |

Covers weeks 5-8 (gradient descent, Newton's method, QP and KKT, gradient projection). Attempt it timed at about 1.5 minutes per mark, cover the answer, write the update formula or KKT conditions first, then substitute numbers and only afterwards compare with the solution.

### Note to Students

1. Please follow all the Instructions to Candidates given on the cover page of the answer book.
2. Read each question carefully and write to-the-point answer.
3. All parts of a question should be answered consecutively. Each answer should start from a fresh page.
4. Assumptions made if any, should be stated clearly at the beginning of your answer.
5. Show all the calculations/derivations in fair and box/highlight the final answer.
6. Unless stated otherwise, give numerical answers to 4 decimal places (or as exact fractions). A scientific calculator is permitted; no other aid is.
7. KKT sign convention used throughout: $\min \tfrac12 x^\top H x + c^\top x$ subject to $Ax+b=0$, $Cx+d\le 0$, with stationarity $Hx+c+A^\top\lambda+C^\top\mu=0$ and $\mu\ge 0$.

---

## Q.1 — Gradient Descent (24 Marks)

Common data for Q.1 and Q.2.1. Let

$f(x) = \tfrac12 x^\top H x + c^\top x = 2x_1^2 + 2x_1x_2 + 1.5x_2^2 - 2x_1 - x_2$, with $H=\begin{bmatrix}4&2\\2&3\end{bmatrix}$ and $c=\begin{bmatrix}-2\\-1\end{bmatrix}$.

### Q.1.1 — Gradient Descent Iterations and Exact Line Search (12 Marks)

- a. Write $\nabla f(x)$, show that $H$ is positive definite, and find the minimiser $x^\star$ and $f(x^\star)$. (2 marks)
- b. Starting from $x_0=(1,1)^\top$ with fixed step $\alpha=0.1$, perform **three** iterations of gradient descent. Tabulate $x_k$, $f(x_k)$ and $\nabla f(x_k)$. (6 marks)
- c. From the same $x_0$, take **one** step with the exact line-search step size $\alpha_0 = \dfrac{g_0^\top g_0}{g_0^\top H g_0}$. Report $\alpha_0$, $x_1$, $f(x_1)$, and verify that $\nabla f(x_1)\perp\nabla f(x_0)$. (4 marks)

#### Answer

**(a)** $\nabla f(x) = Hx + c = \begin{bmatrix}4x_1+2x_2-2\\2x_1+3x_2-1\end{bmatrix}$ and $\nabla^2 f = H$ (constant).

Leading principal minors: $4>0$ and $\det H = 12-4 = 8>0$, so $H\succ 0$. The quadratic is strictly convex and has a unique global minimiser.

Set $Hx+c=0$ (the gradient must vanish at the minimiser of a convex quadratic), i.e. $4x_1+2x_2=2$ and $2x_1+3x_2=1$. Subtracting twice the second equation from the first (to eliminate $x_1$) gives $-4x_2=0$, so $x_2=0$ and $x_1=0.5$.

$$x^\star=(0.5,\,0)^\top,\qquad f(x^\star)=2(0.25)-2(0.5)=-0.5$$

**(b)** Write the update first, $x_{k+1}=x_k-0.1\,\nabla f(x_k)$, since every row of the table comes from it.

At $x_0=(1,1)$ (we need the gradient and $f$ here before the first step): $\nabla f=(4+2-2,\;2+3-1)=(4,4)$, $f(x_0)=2+2+1.5-2-1=2.5$.

| $k$ | $x_k$ | $f(x_k)$ | $\nabla f(x_k)$ |
|-----|-------|----------|-----------------|
| 0 | $(1,\;1)$ | $2.5000$ | $(4,\;4)$ |
| 1 | $(0.6,\;0.6)$ | $0.1800$ | $(1.6,\;2.0)$ |
| 2 | $(0.44,\;0.40)$ | $-0.3008$ | $(0.56,\;1.08)$ |
| 3 | $(0.384,\;0.292)$ | $-0.4129$ | $(0.12,\;0.644)$ |

Sample working: $x_1=(1,1)-0.1(4,4)=(0.6,0.6)$; $\nabla f(x_1)=(2.4+1.2-2,\;1.2+1.8-1)=(1.6,2.0)$; $x_2=(0.6-0.16,\;0.6-0.2)=(0.44,0.40)$.

$f$ decreases monotonically toward $f^\star=-0.5$, and $\lVert\nabla f\rVert$ falls from $5.657$ to $0.655$, but after three steps the iterate is still far from $x^\star=(0.5,0)$ in the $x_2$ direction.

**(c)** The exact step needs both $g_0^\top g_0$ and $g_0^\top Hg_0$. Here $g_0=(4,4)$, so $g_0^\top g_0=32$. $Hg_0=(16+8,\;8+12)=(24,20)$, so $g_0^\top Hg_0=4(24)+4(20)=176$.

$$\alpha_0=\frac{32}{176}=\frac{2}{11}\approx 0.1818$$

$x_1=(1,1)-\tfrac{2}{11}(4,4)=\left(\tfrac{3}{11},\tfrac{3}{11}\right)\approx(0.2727,\,0.2727)$, and $f(x_1)=-\tfrac{9}{22}\approx -0.4091$.

$\nabla f(x_1)=H x_1+c=\left(\tfrac{18}{11}-2,\;\tfrac{15}{11}-1\right)=\left(-\tfrac{4}{11},\,\tfrac{4}{11}\right)$.

Check: $\nabla f(x_1)^\top\nabla f(x_0)=4\left(-\tfrac{4}{11}\right)+4\left(\tfrac{4}{11}\right)=0$. Exact line search lands where the directional derivative along the old direction is zero, so successive gradients are orthogonal (the zig-zag).

One exact-line-search step gives $f=-0.4091$, already better than the $0.1$-step result after two iterations ($-0.3008$).

**Pro tip:** Always write the update $x_{k+1}=x_k-\alpha\nabla f(x_k)$ first, then tabulate $x_k$, $f$, $\nabla f$ in a table; marks are given per row. For a quadratic, the exact step is $g^\top g/(g^\top Hg)$, and the orthogonality check $g_{k+1}^\top g_k=0$ is the quickest way to prove your arithmetic is right.

---

### Q.1.2 — Step-Size Bound, Convergence Rate, and Diagnosis (12 Marks)

For the same $f$ and $H$ as above:

- a. Derive the condition on a fixed step $\alpha$ for which gradient descent converges for every starting point, and evaluate it numerically. (3 marks)
- b. Find the fixed step $\alpha^\ast$ that gives the fastest worst-case rate, the corresponding contraction factor $\rho$, and the number of iterations needed to cut the error $\lVert x_k-x^\star\rVert$ by a factor of $10^{6}$. Compare with $\alpha=0.1$. (4 marks)
- c. Show that $\alpha=0.4$ diverges. (2 marks)
- d. A marketing-budget model trained with gradient descent shows budgets of Rs 30 lakh, then Rs 95 lakh, then Rs 45 lakh, around a true optimum near Rs 75 lakh. Diagnose the problem and state the fix. (3 marks)

#### Answer

**(a)** Track the error $e_k=x_k-x^\star$, because convergence means $e_k\to0$. Since $\nabla f(x)=H(x-x^\star)$, the update gives

$$e_{k+1}=(I-\alpha H)\,e_k$$

In the eigenbasis of $H$, each component is multiplied by $(1-\alpha\lambda_i)$. Convergence for every start requires $|1-\alpha\lambda_i|<1$ for all $i$, i.e. $0<\alpha<2/\lambda_{\max}$.

Eigenvalues of $H$ from $\lambda^2-7\lambda+8=0$: $\lambda=\dfrac{7\pm\sqrt{17}}{2}$, so $\lambda_{\min}\approx1.4384$ and $\lambda_{\max}\approx5.5616$.

$$0<\alpha<\frac{2}{5.5616}\approx 0.3596$$

**(b)** The worst-case factor is $\rho(\alpha)=\max_i|1-\alpha\lambda_i|$, minimised when the two extreme factors are equal in magnitude: $1-\alpha\lambda_{\min}=\alpha\lambda_{\max}-1$.

$$\alpha^\ast=\frac{2}{\lambda_{\max}+\lambda_{\min}}=\frac{2}{7}\approx0.2857,\qquad \rho^\ast=\frac{\lambda_{\max}-\lambda_{\min}}{\lambda_{\max}+\lambda_{\min}}=\frac{\sqrt{17}}{7}\approx0.5890$$

(Condition number $\kappa=\lambda_{\max}/\lambda_{\min}\approx3.866$; equivalently $\rho^\ast=(\kappa-1)/(\kappa+1)$.)

Iterations for a $10^{6}$ reduction: $k\ge \dfrac{\ln 10^{-6}}{\ln\rho^\ast}=\dfrac{-13.816}{-0.5293}\approx26.1$, so **27 iterations**.

For $\alpha=0.1$: $\rho=\max(|1-0.1(5.5616)|,\;|1-0.1(1.4384)|)=\max(0.4438,\,0.8562)=0.8562$, so $k\ge 13.816/0.1555\approx 88.96$, i.e. **89 iterations**.

So the "safe but timid" $\alpha=0.1$ needs about $3.3\times$ more iterations than $\alpha^\ast$.

**(c)** For $\alpha=0.4>0.3596$: the factor along the eigenvector of $\lambda_{\max}$ is $1-0.4(5.5616)=-1.2246$, with $|{-1.2246}|>1$. That component grows by about $22\%$ per step and flips sign each iteration. Starting at $x_0=x^\star+(1,1)$, the distance $\lVert x_k-x^\star\rVert$ goes $1.72,\,2.11,\,2.58,\,3.16,\,3.87$ over the first five steps (and $f$ increases from $5.0$ to $41.1$). Divergence.

**(d)** The jumps $30\to95\to45$ straddle the optimum (Rs 75 lakh) with growing or non-shrinking amplitude: classic **oscillation from a learning rate that is too large**. The factor $|1-\alpha\lambda|$ is near or above 1 in the steep direction. Fix: reduce $\alpha$ (or add a decay schedule or an adaptive method such as Adam). Diagnose the learning rate before blaming the model; if $\alpha$ is reduced too far, the cost is many more iterations.

**Pro tip:** "Find the range of $\alpha$" always reduces to $0<\alpha<2/\lambda_{\max}$ for a quadratic with Hessian $H$. The best fixed step uses both extreme eigenvalues, $2/(\lambda_{\max}+\lambda_{\min})$, and the rate depends on the condition number $\kappa$: large $\kappa$ means a narrow valley and slow gradient descent. For a non-quadratic $f$, use the Hessian's largest eigenvalue (or Lipschitz constant $L$) in place of $\lambda_{\max}$ and state $\alpha<2/L$ (or $\alpha\le1/L$ for guaranteed descent).

---

## Q.2 — Newton's Method (26 Marks)

### Q.2.1 — Newton's Method on a Quadratic (8 Marks)

For $f$ and $H$ from Q.1:

- a. State the Newton direction, and confirm the Hessian is positive definite. (2 marks)
- b. Starting at $x_0=(1,1)^\top$, compute the Newton step by solving $Hd=-\nabla f(x_0)$ directly (do not invert $H$). Give $x_1$. (4 marks)
- c. Explain why the answer to (b) is $x^\star$ after a single step, and compare with gradient descent from Q.1.1(b). (2 marks)

#### Answer

**(a)** $d_k=-H^{-1}\nabla f(x_k)$, computed as the solution of $H d_k=-\nabla f(x_k)$. $H\succ0$ (minors $4>0$, $\det H=8>0$), so the Newton direction is a descent direction.

**(b)** $\nabla f(x_0)=(4,4)^\top$. Solve $Hd=-\nabla f(x_0)$ by elimination, which is cheaper and safer than inverting $H$:

$$4d_1+2d_2=-4,\qquad 2d_1+3d_2=-4$$

Subtract twice the second from the first: $-4d_2=4$, so $d_2=-1$. Then $4d_1=-4+2=-2$, so $d_1=-0.5$.

$$d_0=(-0.5,\,-1)^\top,\qquad x_1=x_0+d_0=(0.5,\,0)^\top$$

Check: $\nabla f(x_1)=(2+0-2,\;1+0-1)=(0,0)$.

**(c)** For a quadratic, the second-order Taylor model is the function itself, and $H$ is constant. Newton's method jumps to the minimiser of that model, which is the true minimiser. Hence **one step**, from any start, with $f(x_1)=-0.5$ exactly.

Gradient descent with $\alpha=0.1$ after three steps is at $(0.384,0.292)$ with $f=-0.4129$, and the exact-line-search step reaches only $f=-0.4091$ after one step. Newton pays for this by forming $H$ and solving a linear system at each iteration.

**Pro tip:** If the question says "quadratic", the Newton answer is $x^\star=-H^{-1}c$ after exactly one step, so you can verify any Newton numerical against $Hx^\star=-c$. Say the sentence "the quadratic model is exact, so Newton converges in one iteration" in the answer; it earns the conceptual mark.

---

### Q.2.2 — Newton's Method on a Non-Quadratic Function (10 Marks)

Let $f(x_1,x_2)=x_1^4+x_1x_2+(1+x_2)^2$.

- a. Derive the gradient and Hessian. (2 marks)
- b. Starting from $x_0=(1,0)^\top$, perform one Newton iteration by solving $Hd=-g$. Give $x_1$, $f(x_1)$ and $\lVert\nabla f(x_1)\rVert$. (3 marks)
- c. Perform the second iteration and tabulate $f$ and $\lVert\nabla f\rVert$ for $k=0,1,2$. Comment on the pattern. (3 marks)
- d. At $x=(0,0)^\top$, compute the Newton direction. Is it a descent direction? What safeguard is needed? (2 marks)

#### Answer

**(a)**

$$\nabla f=\begin{bmatrix}4x_1^3+x_2\\ x_1+2x_2+2\end{bmatrix},\qquad \nabla^2 f=\begin{bmatrix}12x_1^2&1\\1&2\end{bmatrix}$$

**(b)** At $x_0=(1,0)$: $f(x_0)=1+0+1=2$, $g_0=(4,3)$, $H_0=\begin{bmatrix}12&1\\1&2\end{bmatrix}$, $\det H_0=23>0$ (and $12>0$), so $H_0\succ0$.

Solve $H_0d=-g_0$ (the Newton step minimises the local quadratic model):

$$12d_1+d_2=-4,\qquad d_1+2d_2=-3$$

From the second, $d_1=-3-2d_2$. Substituting: $12(-3-2d_2)+d_2=-4\Rightarrow -36-23d_2=-4\Rightarrow d_2=-\tfrac{32}{23}$, $d_1=-3+\tfrac{64}{23}=-\tfrac{5}{23}$.

$$d_0=\left(-\tfrac{5}{23},-\tfrac{32}{23}\right)\approx(-0.2174,\,-1.3913)$$

$$x_1=\left(\tfrac{18}{23},-\tfrac{32}{23}\right)\approx(0.7826,\,-1.3913)$$

$f(x_1)\approx-0.5606$. $\nabla f(x_1)=(4(0.7826)^3-1.3913,\;0)=(0.5260,\,0)$, so $\lVert\nabla f(x_1)\rVert\approx0.5260$.

**(c)** At $x_1$: $H_1=\begin{bmatrix}12(0.7826)^2&1\\1&2\end{bmatrix}=\begin{bmatrix}7.3497&1\\1&2\end{bmatrix}$ (positive definite, $\det=13.70$). Solving $H_1d=-(0.5260,0)^\top$ gives $d_1\approx(-0.0768,\,0.0384)$.

$$x_2\approx(0.7058,\,-1.3529)$$

| $k$ | $x_k$ | $f(x_k)$ | $\lVert\nabla f(x_k)\rVert$ |
|-----|-------|----------|-----------------------------|
| 0 | $(1,\;0)$ | $2.0000$ | $5.0000$ |
| 1 | $(0.7826,\;-1.3913)$ | $-0.5606$ | $0.5260$ |
| 2 | $(0.7058,\;-1.3529)$ | $-0.5822$ | $0.0536$ |

The true minimiser is $(0.69588,\,-1.34794)$ with $f^\star=-0.58245$. The gradient norm drops by roughly $10\times$ per step here, and the next two iterations give $8.1\times10^{-4}$ and $1.9\times10^{-7}$: the error is being squared (local quadratic convergence), after a slower first step from a distant start.

(Observation: the second gradient component is $0$ from $k=1$ onward because $\partial f/\partial x_2$ is linear in $x$, so the Newton model is exact in that component.)

**(d)** At $(0,0)$: $g=(0,2)$, $H=\begin{bmatrix}0&1\\1&2\end{bmatrix}$ with $\det H=-1<0$, so $H$ is **indefinite** (eigenvalues $\approx-0.414$ and $2.414$). Solving $Hd=-g$: $d_2=0$ from the first row ($d_2=0$), and $d_1+2d_2=-2$ gives $d_1=-2$, so $d=(-2,0)$.

$g^\top d=0\cdot(-2)+2\cdot0=0$: the Newton direction is **not a descent direction** (and $f(d)=17>f(0)=1$, so the full step is far worse). Safeguards: modify the Hessian (add $\mu I$ until positive definite), use damping or a line search, or fall back to the gradient direction when $H$ is not positive definite.

**Pro tip:** For a non-quadratic Newton numerical, write $g$, $H$ at the current point, state "$H\succ0$ so $d$ is a descent direction", solve $Hd=-g$ by elimination (not by inverse), and give $x_{k+1}$ plus $f$ and $\lVert g\rVert$. A table of $\lVert g_k\rVert$ shows the error-squaring pattern and earns the "convergence comment" marks. The Rosenbrock start $(-1.2,1)$ with $d_0\approx(0.0247,0.3807)$ is the class example of the same procedure.

---

### Q.2.3 — Convergence Rates and Total Cost: Gradient Descent versus Newton (8 Marks)

- a. A method has current error $e_0=0.2$. If it converges quadratically with $e_{k+1}=e_k^2$, list $e_1,\dots,e_4$. How many iterations are needed to reach $e_k\le10^{-10}$? (2 marks)
- b. A gradient-descent run converges linearly with $e_{k+1}=0.9\,e_k$ from the same $e_0=0.2$. How many iterations are needed to reach $10^{-10}$? (2 marks)
- c. Take the idealised per-iteration cost of GD as $n$ units and of Newton (dense Hessian solve) as $n^3$ units, with $n$ decision variables. Compute the total cost for each method at $n=2000$, and find the value of $n$ at which the totals are equal. (2 marks)
- d. State two conditions under which you would still prefer Newton's method, and one reason quadratic convergence is not a guarantee. (2 marks)

#### Answer

**(a)** $e_1=0.04$, $e_2=0.0016$, $e_3=2.56\times10^{-6}$, $e_4=6.55\times10^{-12}$. Since $e_3>10^{-10}\ge e_4$, **4 iterations**.

**(b)** $0.2(0.9)^k\le10^{-10}\Rightarrow k\ge\dfrac{\ln(2\times10^{9})}{\ln(1/0.9)}=\dfrac{21.416}{0.10536}\approx203.3$. So **204 iterations**.

**(c)** Total cost = iterations $\times$ cost per iteration.

- At $n=2000$: GD $=204\times2000=4.08\times10^{5}$ units. Newton $=4\times2000^3=3.2\times10^{10}$ units. GD is about $78{,}000\times$ cheaper.
- Equal totals: $4n^3=204n\Rightarrow n^2=51\Rightarrow n\approx7.1$. For $n$ beyond about $7$, GD is cheaper under this cost model; below that, Newton's few steps win.

(Orders of magnitude only; real costs have constants, and $H$ may be sparse.)

**(d)** Prefer Newton when: (i) the dimension is moderate and $f$ is smooth with a reliable (and cheap enough) Hessian; (ii) high precision is needed in few iterations, for example the final polish near a minimum. Quadratic convergence is a **local** property: it holds only once the iterates are close enough to $x^\star$ and the Hessian is positive definite and smooth; far from the solution the method may crawl, overshoot, or step in a non-descent direction, hence damping and line search.

**Pro tip:** "Which method is better?" always has the answer shape *iterations $\times$ cost per iteration*. Never answer from the iteration count alone. The classic one-liner: "ten expensive steps can cost more than a hundred cheap ones." Mention that quadratic convergence means error squares ($0.1\to0.01\to0.0001$) and is local.

---

## Q.3 — Quadratic Programming and KKT (22 Marks)

### Q.3.1 — Constrained QP Solved by KKT with Active-Set Reasoning (14 Marks)

Consider the quadratic programme

$$\min\; f(x)=x_1^2+x_2^2-2x_1-5x_2\quad\text{s.t.}\quad x_1+x_2\le 3,\;\; x_2\le 2.4$$

- a. Write it in standard form (give $H$, $c$, $C$, $d$) and state whether it is a convex QP and what that implies. (3 marks)
- b. Write down the four KKT conditions for this problem. (3 marks)
- c. Solve by an active-set argument: test (i) no constraint active, (ii) only $x_1+x_2\le3$ active, (iii) both active. Identify the KKT point, state $f^\star$, and justify rejecting the others. (6 marks)
- d. Interpret the multiplier values. If the right-hand side $3$ is relaxed to $3.1$, estimate the change in $f^\star$ and compare with the exact value. (2 marks)

#### Answer

**(a)** $f=\tfrac12x^\top Hx+c^\top x$ with $H=\begin{bmatrix}2&0\\0&2\end{bmatrix}$, $c=\begin{bmatrix}-2\\-5\end{bmatrix}$. Constraints $Cx+d\le0$:

$$C=\begin{bmatrix}1&1\\0&1\end{bmatrix},\quad d=\begin{bmatrix}-3\\-2.4\end{bmatrix}$$

There is no equality constraint. $H\succ0$ (eigenvalues $2,2$) and the constraints are linear, so this is a **convex QP**: a local minimum is global, the minimiser is unique, and the KKT conditions are sufficient (and necessary under linear constraints) for global optimality.

**(b)** With $\mu=(\mu_1,\mu_2)$:

1. Stationarity: $Hx+c+C^\top\mu=0$, i.e. $2x_1-2+\mu_1=0$ and $2x_2-5+\mu_1+\mu_2=0$.
2. Primal feasibility: $x_1+x_2\le3$, $x_2\le2.4$.
3. Dual feasibility: $\mu_1\ge0$, $\mu_2\ge0$.
4. Complementary slackness: $\mu_1(x_1+x_2-3)=0$, $\mu_2(x_2-2.4)=0$.

**(c)**

*(i) None active* ($\mu=0$): $x=-H^{-1}c=(1,\,2.5)$. Primal feasibility fails: $x_1+x_2=3.5>3$ and $x_2=2.5>2.4$. Reject.

*(ii) Only $x_1+x_2=3$ active* ($\mu_2=0$, since an inactive constraint has zero multiplier): stationarity gives $x_1=1-\mu_1/2$ and $x_2=2.5-\mu_1/2$. Substituting into $x_1+x_2=3$: $3.5-\mu_1=3$, so $\mu_1=0.5$.

$$x=(0.75,\,2.25),\qquad \mu=(0.5,\,0)$$

Check: $x_2=2.25<2.4$ (second constraint inactive, slack $0.15$, $\mu_2=0$ consistent); $\mu_1=0.5\ge0$; complementary slackness holds. **All four KKT conditions hold.**

*(iii) Both active*: $x_2=2.4$, $x_1=0.6$. Stationarity: $2(0.6)-2+\mu_1=0\Rightarrow\mu_1=0.8$; $2(2.4)-5+\mu_1+\mu_2=0\Rightarrow-0.2+0.8+\mu_2=0\Rightarrow\mu_2=-0.6<0$. Dual feasibility fails (a negative multiplier means relaxing that constraint would help, so it should not be active). Reject.

Because the QP is convex, the KKT point is the global optimum:

$$x^\star=(0.75,\,2.25),\qquad f^\star=0.5625+5.0625-1.5-11.25=-7.125$$

(For reference, the unconstrained minimum value is $f(1,2.5)=-7.25$; the constraint costs $0.125$.)

**(d)** $\mu_1=0.5>0$: the budget-type constraint $x_1+x_2\le3$ is binding, with shadow price $0.5$ (relaxing the RHS by $\delta$ lowers $f^\star$ by about $0.5\delta$). $\mu_2=0$: the cap $x_2\le2.4$ is not shaping the answer.

For $\delta=0.1$: first-order estimate $\Delta f^\star\approx-0.5(0.1)=-0.05$. Exact: the new optimum is $(0.8,\,2.3)$ with $f^\star=-7.17$, so $\Delta f^\star=-0.045$ (the difference of $0.005$ is the second-order term $\delta^2/2$).

**Pro tip:** The KKT procedure examiners want is: write the four conditions, **guess an active set, solve the equalities, check primal feasibility and the sign of every $\mu$, then complementary slackness**; if a $\mu<0$ or a constraint is violated, change the guess. Always state "convex QP, so KKT is sufficient for global optimality". The multiplier interpretation (binding implies $\mu\ge0$ priced; inactive implies $\mu=0$) is a near-certain 2-mark add-on.

---

### Q.3.2 — Definiteness, Convexity, and Least Squares as a QP (8 Marks)

- a. For each of $H_1=\begin{bmatrix}4&2\\2&3\end{bmatrix}$, $H_2=\begin{bmatrix}1&3\\3&1\end{bmatrix}$, $H_3=\begin{bmatrix}2&2\\2&2\end{bmatrix}$, classify definiteness and say what a stationary point of $\tfrac12x^\top Hx+c^\top x$ is (when one exists). (3 marks)
- b. Fit $y=\beta_0+\beta_1 t$ to the points $(t,y)=(1,1),(2,2),(3,2)$ by ordinary least squares. Map the problem to the standard QP form (give $H$ and $c$), then solve the normal equations and give the SSE. (4 marks)
- c. Model B has a lower SSE than model A on the same data. Does that make B the better model? (1 mark)

#### Answer

**(a)**

| Matrix | Test | Class | Stationary point of the quadratic |
|--------|------|-------|----------------------------------|
| $H_1$ | minors $4>0$, $\det=8>0$; eigenvalues $1.438,\,5.562$ | Positive definite | Unique global minimum |
| $H_2$ | $\det=1-9=-8<0$; eigenvalues $-2,\,4$ | Indefinite | Saddle point |
| $H_3$ | $\det=0$; eigenvalues $0,\,4$ | Positive semidefinite | If $c\in\text{range}(H_3)$, a whole line of global minimisers (convex but not unique); otherwise $f$ is unbounded below |

**(b)** $X=\begin{bmatrix}1&1\\1&2\\1&3\end{bmatrix}$, $y=(1,2,2)^\top$. Minimising $\tfrac12\lVert y-X\beta\rVert^2$ is an unconstrained convex QP with

$$H=X^\top X=\begin{bmatrix}3&6\\6&14\end{bmatrix},\qquad c=-X^\top y=\begin{bmatrix}-5\\-11\end{bmatrix}$$

($H\succeq0$ always; here $\det H=42-36=6>0$, so $H\succ0$.) The normal equations $X^\top X\beta=X^\top y$ are the stationarity condition $H\beta+c=0$:

$$3\beta_0+6\beta_1=5,\qquad 6\beta_0+14\beta_1=11$$

Subtract twice the first from the second: $2\beta_1=1$, so $\beta_1=0.5$, and $\beta_0=(5-3)/3=\tfrac23$.

$$\beta^\star=\left(\tfrac23,\,\tfrac12\right)\approx(0.6667,\,0.5)$$

Residuals: $1-\left(\tfrac23+\tfrac12\right)=-\tfrac16$, $\;2-\left(\tfrac23+1\right)=\tfrac13$, $\;2-\left(\tfrac23+\tfrac32\right)=-\tfrac16$. Check: $X^\top r=0$. $\text{SSE}=\tfrac1{36}+\tfrac4{36}+\tfrac1{36}=\tfrac16\approx0.1667$.

**(c)** Not necessarily. Lower SSE only means a better fit to **this sample** under a **squared** penalty. It does not guarantee generalisation (overfitting, distribution shift) or that squared loss matches the real business cost of under- versus over-prediction.

**Pro tip:** "Map OLS to a QP" is a fixed template: $H=X^\top X$, $c=-X^\top y$, no constraints, normal equations as $\nabla f=0$, and the global-minimum argument is "$X^\top X\succeq0$, so the objective is convex". Use the check $X^\top r=0$ to catch arithmetic slips. For classification questions on $H$, give **both** the test (minors or eigenvalues) and the geometry (bowl, saddle, flat valley).

---

## Q.4 — Gradient Projection (28 Marks)

### Q.4.1 — Projections onto a Box and a Hyperplane (8 Marks)

- a. Project $y=(-1,\,2.5,\,7)^\top$ onto the box $[0,3]^3$. (2 marks)
- b. Project $y=(2,1,2)^\top$ onto the hyperplane $a^\top x=b$ with $a=(1,2,2)^\top$, $b=3$. Verify feasibility. (3 marks)
- c. At a point with one active linear constraint $a^\top x=b$, the steepest-descent direction is $s=-\nabla f=(3,0,3)^\top$. Compute the feasible (tangent) direction $p=(I-aa^\top/(a^\top a))s$ and verify $a^\top p=0$. (3 marks)

#### Answer

**(a)** Clip each coordinate: $P_i=\max(\ell_i,\min(y_i,u_i))$:

$$P(y)=(\max(0,-1),\;2.5,\;\min(7,3))=(0,\,2.5,\,3)$$

Only violating coordinates are changed; the middle one is already feasible.

**(b)** Projection onto $\{x:a^\top x=b\}$: $P(y)=y-\dfrac{a^\top y-b}{a^\top a}\,a$.

$a^\top y=2+2+4=8$, $a^\top a=1+4+4=9$, so the shift is $\tfrac{8-3}{9}=\tfrac59$.

$$P(y)=\left(2-\tfrac59,\;1-\tfrac{10}{9},\;2-\tfrac{10}{9}\right)=\left(\tfrac{13}{9},\,-\tfrac19,\,\tfrac89\right)\approx(1.4444,\,-0.1111,\,0.8889)$$

Check: $a^\top P(y)=\tfrac{13}{9}-\tfrac29+\tfrac{16}{9}=\tfrac{27}{9}=3$. (It is feasible for the hyperplane; it would not be feasible if a box constraint $x\ge0$ were also imposed, since $x_2<0$. Box clipping and hyperplane projection do not simply compose.)

**(c)** $a^\top s=3+0+6=9$, so

$$p=s-\frac{9}{9}a=(3,0,3)-(1,2,2)=(2,\,-2,\,1)$$

Check: $a^\top p=2-4+2=0$. The normal component has been removed, so moving along $p$ keeps the constraint active. $\lVert p\rVert=3<\lVert s\rVert=4.243$.

**Pro tip:** Know three formulas cold: box clip $\max(\ell,\min(y,u))$; hyperplane $y-\frac{a^\top y-b}{a^\top a}a$; tangent direction $s-\frac{a^\top s}{a^\top a}a$ (single active constraint; general form $(I-A^\top(AA^\top)^{-1}A)s$). Always verify with a one-line check ($a^\top x=b$ or $a^\top p=0$).

---

### Q.4.2 — Projected Gradient Iterations and the Optimality Check (10 Marks)

Minimise $f(x)=(x_1-2)^2+2(x_2-4)^2$ over the box $\Omega=[0,3]\times[0,3]$ using $x_{k+1}=P_\Omega(x_k-\alpha\nabla f(x_k))$.

- a. With $x_0=(1,1)^\top$ and $\alpha=0.25$, perform three iterations. Tabulate the trial point $y_k$, the projected iterate $x_{k+1}$, and $f(x_{k+1})$. (6 marks)
- b. Using the KKT-style sign conditions for bounds, verify that $(2,3)$ is the constrained optimum and explain why $(2,4)$ is not an answer. (2 marks)
- c. Now use $\alpha=0.5$ from the same $x_0$. What happens, and what does this say about the role of projection? (2 marks)

#### Answer

$\nabla f(x)=(2(x_1-2),\;4(x_2-4))$.

**(a)** Each iteration is gradient step, then clip to the box. $x_0=(1,1)$, $f(x_0)=1+18=19$, $\nabla f(x_0)=(-2,-12)$.

| $k$ | $x_k$ | $\nabla f(x_k)$ | Trial $y_k=x_k-0.25\nabla f$ | $x_{k+1}=P_\Omega(y_k)$ | $f(x_{k+1})$ |
|-----|-------|-----------------|------------------------------|-------------------------|--------------|
| 0 | $(1,\;1)$ | $(-2,\;-12)$ | $(1.5,\;4)$ | $(1.5,\;3)$ | $2.2500$ |
| 1 | $(1.5,\;3)$ | $(-1,\;-4)$ | $(1.75,\;4)$ | $(1.75,\;3)$ | $2.0625$ |
| 2 | $(1.75,\;3)$ | $(-0.5,\;-4)$ | $(1.875,\;4)$ | $(1.875,\;3)$ | $2.0156$ |

At each step $y_{k,2}=4>3$ is clipped to $3$; the first coordinate is untouched. $x_1$ moves toward $2$ with error halving each step ($1-2\alpha=0.5$): $0.5,\,0.25,\,0.125$. $x_2$ is pinned at the bound $3$ after the first projection. All accepted iterates are feasible; only the trial points may leave $\Omega$.

**(b)** At $x=(2,3)$: $\nabla f=(0,\,-4)$.

- $x_1=2$ is interior to $[0,3]$ and $\partial f/\partial x_1=0$: satisfied.
- $x_2=3$ is on its upper bound, and $\partial f/\partial x_2=-4<0$ means $f$ would decrease only by *increasing* $x_2$, which is not allowed: the sign condition for an upper bound holds. (Equivalently, the multiplier of $x_2\le3$ is $\mu=4>0$.)

So $(2,3)$ satisfies the optimality conditions (the problem is convex, so it is the global constrained minimum, $f^\star=2$). The unconstrained minimiser $(2,4)$ has a lower value ($f=0$) but is **infeasible** ($x_2=4>3$), so it is not an admissible answer. Only feasible points compete.

**(c)** With $\alpha=0.5$: $x_0-0.5\nabla f(x_0)=(2,\,7)\to P=(2,3)$, reached in **one** iteration. At $(2,3)$ the trial point is $(2,5)\to(2,3)$ again: the iterate does not move. The fast result comes with a caution: for $x_2$ the curvature is $4$, so $|1-4\alpha|=1$ at $\alpha=0.5$, which would oscillate (unconstrained: $x_2$ alternates $7,1,7,\ldots$) if the bound did not clip it. Projection saved the run here, but the larger step is not automatically better in general: read iteration count, feasibility, and stability together. Also, "iterate stopped moving" is not proof of optimality; the sign check in (b) is.

**Pro tip:** Gradient-projection tables always have the same columns: $x_k$, $\nabla f$, **trial point** $y_k$, **projected** $x_{k+1}$, $f$. Draw attention to which coordinates were clipped. Do the optimality check as: interior coordinate $\Rightarrow$ gradient $=0$; on lower bound $\Rightarrow$ gradient $\ge0$; on upper bound $\Rightarrow$ gradient $\le0$. The "$(2,4)$ vs $(2,3)$" idea (infeasible with low $f$ is not an answer) is directly from the class self-check.

---

### Q.4.3 — Breakpoints, Line Search, and the Cauchy Point (10 Marks)

For the same $f(x)=(x_1-2)^2+2(x_2-4)^2$, box $[0,3]^2$, and start $x=(1,1)^\top$, consider the projected path $x(t)=P_\Omega(x-t\nabla f(x))$.

- a. Compute $\nabla f(x)$ and the breakpoints $t_i$ for each coordinate. Order them. (2 marks)
- b. On the first segment $[0,t_{(1)}]$, find the minimiser of $f(x(t))$. Is it interior to the segment? (3 marks)
- c. Continue to the next segment and find the Cauchy point. (3 marks)
- d. Identify the active set at the Cauchy point and say what the next stage of the algorithm does. (2 marks)

#### Answer

**(a)** $\nabla f(1,1)=(-2,\,-12)$, so the path direction is $-\nabla f=(2,\,12)$. Both gradient components are negative (upper bound $u=3$ finite), so $t_i=(x_i-u_i)/g_i$:

$$t_1=\frac{1-3}{-2}=1,\qquad t_2=\frac{1-3}{-12}=\frac16$$

Order: $t_2=\tfrac16<t_1=1$. Coordinate $x_2$ hits its bound first.

**(b)** On $[0,\tfrac16]$ no coordinate has been clipped yet, so the path is the straight line $x(t)=(1+2t,\;1+12t)$, direction $d=(2,12)$. For a quadratic with $G=\text{diag}(2,4)$ (Hessian of $f$), the line-search minimiser is

$$t^\ast=\frac{-g^\top d}{d^\top Gd}=\frac{4+144}{2(4)+4(144)}=\frac{148}{584}=\frac{37}{146}\approx0.2534$$

Since $0.2534>\tfrac16\approx0.1667$, the minimum is **not** inside this segment; it lies at the right endpoint. The search is not finished: move to the next segment.

**(c)** At $t=\tfrac16$: $x=\left(\tfrac43,\,3\right)$, $f=\tfrac{4}{9}+2=2.4444$, $\nabla f=(-\tfrac43,\,-4)$. Now $x_2$ is fixed at $3$ (blocked, as its gradient still pushes it up), and only $x_1$ moves, direction $d=(2,0)$ until $t_1=1$.

Along this segment $f$ depends on $x_1$ only: $x_1(t)=\tfrac43+2(t-\tfrac16)$. The minimum of $(x_1-2)^2$ is at $x_1=2$:

$$2(t-\tfrac16)=2-\tfrac43=\tfrac23\;\Rightarrow\; t-\tfrac16=\tfrac13\;\Rightarrow\; t=\tfrac12$$

$t=\tfrac12\in(\tfrac16,\,1)$ is strictly inside the segment, so this is the **Cauchy point**:

$$x_C=(2,\,3),\qquad f(x_C)=2$$

(Check against the table in Q.4.2: this equals the constrained optimum.)

**(d)** Active set at $x_C$: $\{x_2\}$ (fixed at its upper bound $3$). The free variable is $x_1$ (interior, with gradient $0$). The next stage, **subspace minimisation**, optimises over the free variables with the active ones held fixed; here it has nothing left to improve because $\partial f/\partial x_1=0$ and the bound sign check at $x_2$ ($\partial f/\partial x_2=-4<0$ at an upper bound) holds, so the optimality conditions are met and the algorithm stops.

**Pro tip:** The procedure is a fixed sequence: **(1) gradient, (2) breakpoints $t_i=(x_i-u_i)/g_i$, sort, (3) minimise the 1-D quadratic on each segment, (4) if the minimiser is beyond the segment's right end, move on, (5) the first interior minimiser is the Cauchy point.** A minimum at the right endpoint is *not* the Cauchy point. Quote the active set and the optimality-sign check at the end.

---

## Likelihood Map

| Topic (Week) | Question | Marks | Likelihood in comprehensive exam | Why |
|--------------|----------|-------|----------------------------------|-----|
| GD iterations by hand (W5) | Q.1.1 | 12 | Very high | Core numerical; "do 2-3 iterations with step size" |
| Step-size bound, rate, oscillation diagnosis (W5) | Q.1.2 | 12 | High | $\alpha<2/\lambda_{\max}$ and learning-rate diagnosis are standard; class self-check Q8/Q9 |
| Newton step on a quadratic (W6) | Q.2.1 | 8 | High | One-step-to-optimum is a signature result |
| Newton on non-quadratic, Hessian, descent check (W6) | Q.2.2 | 10 | Very high | Rosenbrock-style worked example in class |
| Convergence comparison and cost (W6) | Q.2.3 | 8 | High | "Iterations $\times$ cost" and local quadratic convergence self-check items |
| QP by KKT with active set and multipliers (W7) | Q.3.1 | 14 | Very high | KKT is the highest-weight topic of the QP module |
| Definiteness, convexity, OLS as QP (W7) | Q.3.2 | 8 | High | Short conceptual plus small numerical; $H=X^\top X$, $c=-X^\top y$ |
| Projection onto box, hyperplane, tangent direction (W8) | Q.4.1 | 8 | Medium-high | Formulas are short and easy to examine |
| Projected-gradient iterations, optimality check (W8) | Q.4.2 | 10 | Very high | Class example $P(2,4)=(2,3)$; step-size comparison |
| Breakpoints, Cauchy point, active set (W8) | Q.4.3 | 10 | Medium-high | Procedure-based; self-check Q5/Q6/Q8 |

**Reading the map:** If time is short, rehearse in this order: (1) KKT active-set solve, (2) GD and Newton iterations with tables, (3) projected-gradient step and optimality sign check, (4) step-size bound and convergence-cost comparison, (5) breakpoints and the Cauchy point.

*All numerical answers in this paper were verified with numpy, scipy and sympy.*
