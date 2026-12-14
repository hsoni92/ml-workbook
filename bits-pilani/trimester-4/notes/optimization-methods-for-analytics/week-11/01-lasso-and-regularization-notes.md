# Week 11: LASSO and Regularisation as Optimisation

## What you will learn
- Overfitting, underfitting, and why a penalty belongs in the objective.
- LASSO in penalised and constrained form; L1 vs L2 geometry.
- Optimiser view: gradients, subgradients, soft-thresholding, coordinate descent.
- Tuning $\lambda$ (CV, BIC, eBIC, stability) and evaluating on holdout data.

## When models fail to generalise
**Simple idea:** Fit the training data too loosely and you miss signal; fit it too tightly and you memorise noise.

**Analogy:** Learning to drive on one fixed route vs learning rules that work on new roads.

| Pattern | Training error | Test error | Typical issue |
| --- | --- | --- | --- |
| Underfit | High | High | High **bias** (too simple) |
| Overfit | Low | Much higher | High **variance** (too flexible) |

- **High-dimensional:** $p \gg n$ (e.g. 500 predictors, 80 customers)—many ways to fit chance patterns.
- **LASSO** adds L1 penalty for simultaneous shrinkage and **feature selection** (exact zeros).

**OLS:** minimise $\mathrm{RSS}(\beta) = \sum_i (y_i - \beta_0 - x_i^{\mathsf T}\beta)^2$.

**LASSO (penalised):**
$$\min_{\beta_0,\beta} \frac{1}{2n}\sum_i (y_i - \beta_0 - x_i^{\mathsf T}\beta)^2 + \lambda \sum_j |\beta_j|$$

- $\lambda = 0$ gives OLS; larger $\lambda$ shrinks more coefficients to **exactly** zero.
- Intercept usually **not** penalised.

**Gotcha:** Low training error alone does not prove a good model—always judge on unseen data.

## Loss + penalty framework
**Simple idea:** Optimise fit minus a priced complexity tax: $\text{Loss}(\beta) + \lambda \times \text{Penalty}(\beta)$.

**Analogy:** Hiring: salary (fit) minus a fee for oversized teams (penalty).

- General form: minimise $\mathrm{Loss}(\beta) + \lambda \,\mathrm{Penalty}(\beta)$; LASSO uses $\|\beta\|_1 = \sum_j |\beta_j|$.
- **Bias--variance:** as $\lambda \uparrow$, variance tends to fall, bias tends to rise; pick $\lambda$ near minimum test/MSE (often via CV).
- **Constrained twin:** minimise loss subject to $\|\beta\|_1 \le t$—tighter $t$ $\Leftrightarrow$ stronger regularisation (same trade-off, different dial).

```mermaid
flowchart LR
L[Loss: fit data] --> O[Optimiser]
P[Penalty: shrink beta] --> O
O --> B[Sparse beta-hat]
```

**Gotcha:** Too small $\lambda$ leaves complexity; too large $\lambda$ underfits and drops useful predictors.

## LASSO formulations and text case
**Simple idea:** Same method—either add $\lambda\|\beta\|_1$ to the objective or cap $\|\beta\|_1$ by $t$.

| | Penalised | Constrained |
| --- | --- | --- |
| Objective | $\mathrm{Loss} + \lambda\|\beta\|_1$ | $\mathrm{Loss}$ s.t. $\|\beta\|_1 \le t$ |
| Dial | $\lambda \ge 0$ | $t \ge 0$ |
| Stronger reg | Larger $\lambda$ | Smaller $t$ |

**Employee reviews case (808 reviews, 1,135 word features, 98.3% sparse matrix):**
$$\hat\beta(\lambda) = \arg\min \|Y - X\beta\|_2^2 + \lambda \sum_j |\beta_j|$$

| Tuning spec | ~Words kept | Mean predictive $R^2$ |
| --- | --- | --- |
| lasso-min (10-fold CV) | 171 | 0.851 |
| Extended BIC ($\gamma=1$) | 7 | 0.302 |
| Stability selection (ssmb) | 8.8 | 0.338 |
| LDA benchmark (9 topics) | 9 topics | 0.390 |

**Gotcha:** Highest $R^2$ with 171 words suits **prediction**; parsimony/stability specs favour ~8--9 persistent words—purpose drives $\lambda$.

## L1 vs L2
**Simple idea:** L1 prefers zeros (corners); L2 shrinks all coefficients smoothly (no exact zeros in generic cases).

**Analogy:** L1 = diamond cage—optimum often hits a corner on an axis; L2 = circle—optimum on a smooth edge.

| | LASSO (L1) | Ridge (L2) |
| --- | --- | --- |
| Penalty | $\lambda \sum_j |\beta_j|$ | $\lambda \sum_j \beta_j^2$ |
| Zeros | Common (feature selection) | Rare |
| Correlated $X$ | May pick one, drop others | Shares shrinkage |
| 2-D constraint set | Diamond (corners on axes) | Circle |

- **Ridge gradient:** adds $2\lambda\beta$ (smooth).
- **Standardise** predictors before penalising.
- **Dropout** in neural nets is not L1/L2—it randomly drops activations.

**Gotcha:** Do not call dropout an L2 penalty; compare L1, L2, and dropout on the same split with validation tuning.

## What the optimiser minimises
**Simple idea:** LASSO is convex but non-smooth at zero; coordinate descent uses soft-thresholding to zero out weak signals.

**Analogy:** Noise gate on a microphone: signals below threshold become silence; louder ones reduced by a fixed amount.

- LS gradient: $\nabla_\beta \frac{1}{2n}\|y-X\beta\|_2^2 = -\frac{1}{n}X^{\mathsf T}(y-X\beta)$.
- L1 **subgradient** at $\beta_j$: $\lambda\,\mathrm{sign}(\beta_j)$ if $\beta_j \neq 0$; interval $[-\lambda,\lambda]$ at 0.
- **Soft-thresholding:** $S(z,\lambda) = \mathrm{sign}(z)\max(|z|-\lambda, 0)$.

| $|z|$ vs $\lambda$ | Update |
| --- | --- |
| $|z| < \lambda$ | Coefficient $\to 0$ |
| $|z| \ge \lambda$ | Shrink $z$ toward 0 by $\lambda$ |

**Gotcha:** Regularisation **adds bias on purpose** to cut variance—the goal is holdout performance, not minimum training loss.

## Tuning and evaluation
**Simple idea:** CV picks $\lambda$ inside training; holdout judges the final model—never mix those roles.

**Analogy:** Practice tests choose study intensity; the final exam is taken once, without peeking.

- Selected set: $S(\lambda) = \{j : \hat\beta_j(\lambda) \neq 0\}$, size $|S(\lambda)|$.
- **K-fold CV:** $\mathrm{CV}(\lambda) = \frac{1}{K}\sum_k \sum_{i \in \text{fold }k}(y_i - x_i^{\mathsf T}\hat\beta_{(-k)}(\lambda))^2$.
- **BIC:** $N_1 \log(\mathrm{RSS}(\lambda)/N_1) + \mathrm{df}(\lambda)\log N_1$ with $\mathrm{df}$ = count of nonzeros.
- **eBIC:** extra penalty on large feature space (e.g. $\gamma = 0.5, 1.0$).
- **Stability selection:** inclusion frequency across bootstraps; keep features above threshold (0.7 in case).

**Holdout predictive $R^2$:**
$$R^2_{\mathrm{pred}} = 1 - \frac{\sum_{i \in H}(y_i - \hat y_i)^2}{\sum_{i \in H}(y_i - \bar y_H)^2}$$

| Report together | Why |
| --- | --- |
| Predictive $R^2$, RMSE | Fit on unseen data |
| $\|S(\lambda)\|$ | Complexity |
| Inclusion frequency | Stability of selected words |

**Gotcha:** Selected words are **associations**, not proven causes; read them with context and co-occurring terms.

## Quick recall
**Q:** 2% train, 19% test error? **A:** Overfitting / high variance.
**Q:** LASSO at $\lambda=0$? **A:** Ordinary least squares.
**Q:** $\lambda$ increases—bias and variance? **A:** Bias up, variance down (typically).
**Q:** Why L1 gives exact zeros? **A:** Diamond constraint; optimum at axis corners; soft-thresholding.
**Q:** $|z| < \lambda$ in soft-thresholding? **A:** Coefficient set to exactly zero.
**Q:** lasso-min always best? **A:** Best for prediction priority; BIC/ssmb better for parsimony/stability.

## One-line summary
Price coefficient size in the objective with $\lambda$, let L1 geometry and soft-thresholding yield sparsity, tune $\lambda$ for your goal on validation data, and prove value on holdout—not training fit alone.


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **L-A-S-S-O** (Regularisation as Optimisation)
- **L**oss + $\lambda \cdot \text{Penalty}$ trades training fit for out-of-sample generalisation.
- **A**bsolute-value ($\ell_1$) diamond corners force exact zeros $\implies$ **sparsity & feature selection**.
- **S**oft-thresholding clips small signals: if $|z| < \lambda$, set $\hat{\beta}_j = 0$; otherwise shrink toward zero by $\lambda$.
- **S**quaring ($\ell_2$ Ridge) gives a smooth circle $\implies$ shrinks everything, zeroes nothing.
- **O**ut-of-sample validation tunes $\lambda$: `lambda.min` for prediction; `lambda.1se` / BIC for parsimony & stability.

### Quick Memory Hooks
| Concept | Mnemonic / Visual Hook |
| :--- | :--- |
| **$\ell_1$ vs $\ell_2$ Geometry** | **$\ell_1$ = Diamond** (pointy corners hit axes $\to$ sparse); **$\ell_2$ = Circle** (smooth $\to$ dense shrinkage). |
| **Soft-Thresholding** | **Dead-zone $[- \lambda, +\lambda]$**: anything inside dies to $0$; outside shrinks by $\lambda$. |
| **Validation Rule** | **Train fits, Val tunes, Holdout proves**: never judge $\lambda$ on training error. |
