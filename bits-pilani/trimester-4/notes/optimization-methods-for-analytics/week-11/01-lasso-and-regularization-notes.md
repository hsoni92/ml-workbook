# Week 11: LASSO and Regularisation as Optimisation

## Where this fits
Week 10 ended with constrained problems solved by balancing an objective against constraint violation, and with prices (multipliers) that measure what a limit costs. This week uses the same idea on a prediction problem. A fitting objective alone can reward a model that is needlessly complex, so we add a price on complexity, either as a penalty in the objective or as a cap, and let an optimiser balance the two. That is regularisation, and LASSO is its most important example. It matters because the same optimiser both fits the model and selects which predictors to keep. Week 12 generalises the reason this works so cleanly: LASSO is a convex problem, and convexity is the subject of the last note.

Two examples run through the note: a credit risk team with 500 possible predictors and only 80 customers, and an employee-review case with 808 reviews and 1,135 word predictors.

## What you will learn
- Tell overfitting from underfitting, and explain why many predictors with few observations is risky.
- Write LASSO as a penalised and as a constrained optimisation problem.
- Explain why the L1 penalty gives exact zeros and the L2 penalty does not.
- Describe what the optimiser does: gradients, subgradients, soft-thresholding, coordinate descent.
- Choose $\lambda$ by cross-validation, BIC, extended BIC or stability selection, and evaluate on holdout data.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Overfitting | Model learns noise; low training error, much higher test error | 2% training error, 19% test error |
| Underfitting | Model too simple; error high on training and test data | A straight line through a curved pattern |
| High-dimensional data | Predictors $p$ far outnumber observations $n$ | $p=500$, $n=80$ |
| Regularisation | Adding a penalty or limit on complexity to the objective | LASSO, ridge |
| L1 norm | Sum of absolute coefficient values, $\lVert\beta\rVert_1=\sum_j\lvert\beta_j\rvert$ | $\lvert 2\rvert+\lvert -1\rvert=3$ |
| Sparse model | Many estimated coefficients are exactly zero | 171 words kept out of 1,135 |
| $\lambda$ | Non-negative weight on the penalty | Larger means stronger shrinkage |
| Bias / variance | Systematic error from a too-simple model / sensitivity to the sample | Underfit has high bias, overfit high variance |
| Holdout data | Observations kept out of fitting, used only to judge the final model | One third of the reviews |

## Part 1: Why a model needs a penalty

### Two ways to go wrong
A predictive model learns the relationship between predictors and an outcome. The aim is not to reproduce the training data but to find patterns that stay useful on new observations.

| Pattern | Training error | Test error | Associated with |
| --- | --- | --- | --- |
| Underfit | High | High | High bias: too simple to capture the relationship |
| Overfit | Low | Much higher | High variance: the fitted model changes a lot from sample to sample |

A model with 2% training error and 19% test error is overfitting: it learned noise. Low training error alone proves little.

### Why the credit example is risky
The credit team has $p=500$ candidate predictors and $n=80$ customers. With so many coefficients there are many ways to fit the sample, and some fitted relationships are accidents of those 80 customers. Collecting 500 predictors for every future customer may also be costly. Feature selection, keeping only predictors that contribute, addresses both problems. LASSO, the Least Absolute Shrinkage and Selection Operator, does estimation and selection together and yields a sparse model.

### The two objectives
Notation: $n$ observations and $p$ predictors; $y_i$ is the outcome for observation $i$; $x_i$ is its vector of predictor values; $\beta_0$ is the intercept and $\beta=(\beta_1,\dots,\beta_p)^{\mathsf T}$ the coefficients. The prediction is $\hat y_i=\beta_0+x_i^{\mathsf T}\beta$ and the residual is $e_i=y_i-\hat y_i$.

Ordinary least squares (OLS) minimises the residual sum of squares:
$$\mathrm{RSS}(\beta)=\sum_{i=1}^n\bigl(y_i-\beta_0-x_i^{\mathsf T}\beta\bigr)^2 .$$
LASSO adds a penalty:
$$\min_{\beta_0,\beta}\;\frac{1}{2n}\sum_{i=1}^n\bigl(y_i-\beta_0-x_i^{\mathsf T}\beta\bigr)^2+\lambda\sum_{j=1}^p\lvert\beta_j\rvert .$$
The first term measures fit (the factor $1/2n$ is a scaling convention); the second charges for the absolute size of coefficients; $\lambda\ge 0$ sets the price. The intercept is usually not penalised. At $\lambda=0$ the fit is OLS; as $\lambda$ grows coefficients shrink and some become exactly zero, which removes those predictors.

## Part 2: Regularisation as a loss-plus-penalty problem

### The general form
Predictive modelling is an optimisation task: choose parameters that best fit the data. Regularisation writes this as
$$\min_\beta\;\mathrm{Loss}(\beta)+\lambda\,\mathrm{Penalty}(\beta),$$
where the loss rewards fit and the penalty discourages large coefficients. For LASSO the penalty is $\lVert\beta\rVert_1$. This is the same pattern as week 10's merit function (cost plus a penalty on violation), applied to model complexity.

```mermaid
flowchart LR
L[Loss: fit the data] --> O[Optimiser]
P[Penalty: shrink beta] --> O
O --> B[Sparse coefficient estimate]
```

### Bias and variance
Lowering bias and variance together is not always possible. As $\lambda$ increases, variance tends to fall and bias tends to rise. The mean squared error (MSE), the average squared gap between predicted and true values, is lowest at some intermediate $\lambda$, and that is the value we look for. Too small a $\lambda$ leaves the model complex; too large a $\lambda$ removes useful predictors and underfits.

### Two forms of the same method
The same trade-off can be written as a cap on total coefficient size:

| | Penalised form | Constrained form |
| --- | --- | --- |
| Problem | $\min\ \mathrm{Loss}(\beta)+\lambda\lVert\beta\rVert_1$ | $\min\ \mathrm{Loss}(\beta)$ subject to $\lVert\beta\rVert_1\le t$ |
| Dial | $\lambda\ge 0$ weights the penalty | $t\ge 0$ caps total absolute size |
| Stronger regularisation | Larger $\lambda$ | Smaller $t$ |

Here $t$ is the allowed total of $\lvert\beta_j\rvert$. Both forms give more shrinkage and some exact zeros as they tighten; $\lambda$ and $t$ are two dials for one trade-off. This parallels week 10, where a constraint limit and its multiplier describe the same limit from two sides. We now know what the objective looks like; the next part asks why the L1 penalty produces zeros and L2 does not.

## Part 3: Why L1 gives zeros

### L1 versus L2
Ridge regression uses an L2 penalty instead:

| | LASSO (L1) | Ridge (L2) |
| --- | --- | --- |
| Penalty | $\lambda\sum_j\lvert\beta_j\rvert$ | $\lambda\sum_j\beta_j^2$ |
| Constraint form | $\sum_j\lvert\beta_j\rvert\le t$ | $\sum_j\beta_j^2\le t$ |
| Region in 2 coefficients | Diamond | Circle |
| Exact zeros | Common, so feature selection | Rare; shrinks everything smoothly |
| Correlated predictors | May keep one and drop the others | Tends to keep them and share the shrinkage |

The geometry explains the zeros. The loss has elliptical contour lines around the unpenalised optimum. The solution is where the smallest contour touches the allowed region. A diamond has corners on the axes, so the contour often touches at a corner, where one coefficient is zero. A circle has no corners, so contact is on a smooth edge with both coefficients non-zero.

Two practical rules: standardise predictors before penalising, so measurement scales do not dominate; and tune the strength on validation data. Dropout, used in neural networks, randomly suppresses activations and is neither an L1 nor an L2 penalty. In a neural network classifier a penalty is added to the loss in the same way, for example binary cross-entropy plus $\lambda_2\sum_j w_j^2$.

### What the optimiser does
The optimiser minimises the whole penalised objective. The least-squares part has gradient
$$\nabla_\beta\,\frac{1}{2n}\lVert y-X\beta\rVert_2^2=-\frac1n X^{\mathsf T}(y-X\beta),$$
where $X$ is the matrix of predictors and $y$ the outcome vector. Ridge adds the smooth gradient $2\lambda\beta$, which pulls coefficients towards zero. The L1 penalty is not differentiable at zero, so LASSO uses a subgradient (a generalised gradient for a non-smooth function): $\lambda\,\mathrm{sign}(\beta_j)$ if $\beta_j\ne 0$, and any value in $[-\lambda,\lambda]$ at $\beta_j=0$. Both objectives are convex, so algorithms seek a global minimum; LASSO is convex but non-smooth.

Coordinate descent fits LASSO by updating one coefficient at a time while accounting for the penalty. Its key step is soft-thresholding:
$$S(z,\lambda)=\mathrm{sign}(z)\max\bigl(\lvert z\rvert-\lambda,\,0\bigr),$$
where $z$ is the signal for that coefficient (the value it would take without the penalty) and $\lambda$ is the threshold.

| Size of signal | Update |
| --- | --- |
| $\lvert z\rvert<\lambda$ | Coefficient becomes exactly 0 |
| $\lvert z\rvert\ge\lambda$ | $z$ is shrunk towards 0 by $\lambda$ |

### Worked example: one coefficient
Take $n=4$ observations, one standardised predictor $x=(1,-1,1,-1)$ (so $\frac1n\sum x_i^2=1$) and outcome $y=(3,-1,2,-2)$. Ignore the intercept. Then $\sum xy=3+1+2+2=8$, $\sum x^2=4$, $\sum y^2=9+1+4+4=18$.

1. The signal is the OLS slope: $z=\frac1n\sum x_iy_i=8/4=2$.
2. The objective is $\frac1{8}\sum(y_i-\beta x_i)^2+\lambda\lvert\beta\rvert=\frac{18-16\beta+4\beta^2}{8}+\lambda\lvert\beta\rvert=2.25-2\beta+0.5\beta^2+\lambda\lvert\beta\rvert$.
3. For $\beta>0$ set the derivative to zero: $-2+\beta+\lambda=0$, so $\beta=2-\lambda=S(2,\lambda)$.
4. With $\lambda=0.5$: $\hat\beta=1.5$, objective $2.25-3+1.125+0.75=1.125$. OLS ($\beta=2$, $\lambda$ still 0.5 in the objective) gives $2.25-4+2+1=1.25$, which is larger, so the shrunk value wins.
5. With $\lambda=2$ or more: $\lvert z\rvert\le\lambda$, so $\hat\beta=0$. Check at $\lambda=2$: $\beta=0$ gives 2.25 and $\beta=0.1$ gives $2.25-0.2+0.005+0.2=2.255$, which is larger.

With a second predictor whose signal is $z_2=0.3$ and $\lambda=0.5$, the same rule gives $\hat\beta_2=S(0.3,0.5)=0$: the weak predictor is dropped while the strong one is only shrunk. This is how small signals are eliminated.

Regularisation adds bias on purpose, to cut variance. The goal is performance on unseen data, not the smallest training loss. So the remaining question is how to choose $\lambda$ and how to judge the result.

## Part 4: Choosing and checking $\lambda$

### The case: employee reviews
Employees post reviews with pros, cons and an overall rating from 1 to 5. Each review is a unit; the outcome is its rating. Words from the pros and cons become predictors. After removing non-words, stop words, contractions and misspellings and stemming words, the document-term matrix $X$ (rows are documents, columns are word features, entries count use) has 808 rows and 1,135 columns. It is 98.3% sparse (98.3% of entries are zero) and the median review is 15 words long. The model is $Y=X\beta+\varepsilon$ and
$$\hat\beta(\lambda)=\arg\min_\beta\;\lVert Y-X\beta\rVert_2^2+\lambda\sum_j\lvert\beta_j\rvert,$$
where $\varepsilon$ is the error term; words with zero coefficients are removed. (This writes the loss without the $1/2n$ factor, which only rescales $\lambda$.)

### Tuning methods
Each $\lambda$ gives a different selected set $S(\lambda)=\{j:\hat\beta_j(\lambda)\ne 0\}$ of size $\lvert S(\lambda)\rvert$.
- K-fold cross-validation (CV): split the training data into $K$ folds (10 in the study), fit on $K-1$, predict the remaining fold, repeat so each fold is used once. $\mathrm{CV}(\lambda)=\frac1K\sum_k\sum_{i\in\text{fold }k}\bigl(y_i-x_i^{\mathsf T}\hat\beta_{(-k)}(\lambda)\bigr)^2$, where $\hat\beta_{(-k)}$ is fitted without fold $k$. The $\lambda$ that minimises it is called lasso-min.
- BIC (Bayesian information criterion): $\mathrm{BIC}(\lambda)=N_1\log\bigl(\mathrm{RSS}(\lambda)/N_1\bigr)+\mathrm{df}(\lambda)\log N_1$, where $N_1$ is the training sample size and $\mathrm{df}(\lambda)$ is estimated by the number of non-zero coefficients. Lower is better.
- Extended BIC (eBIC) adds a term for the size of the candidate feature space, with $\gamma=0.5$ (moderate) or $\gamma=1.0$ (stronger). More penalty on complexity means fewer words.
- Stability selection: inclusion frequency is the share of bootstrap samples (500 in the study) in which a word is selected; keep words above a threshold (0.7), called ssmb.

Illustrative BIC comparison (numbers invented to show the arithmetic): $N_1=100$. Model A has $\mathrm{RSS}=50$ and 5 non-zero coefficients: $100\ln(0.5)+5\ln100=-69.31+23.03=-46.28$. Model B has $\mathrm{RSS}=45$ and 20 non-zero coefficients: $100\ln(0.45)+20\ln100=-79.85+92.10=12.25$. B fits slightly better but A has the lower BIC, so BIC prefers the smaller model.

### Holdout evaluation
Tuning is not evaluation. In the case each bootstrap replication uses about two thirds of reviews for training (selection and estimation happen here, with CV inside it) and one third as holdout. Keeping evaluation data out of fitting avoids optimistic estimates. Predictive $R^2$ on the holdout set $H$ is
$$R^2_{\mathrm{pred}}=1-\frac{\sum_{i\in H}(y_i-\hat y_i)^2}{\sum_{i\in H}(y_i-\bar y_H)^2},$$
where $\bar y_H$ is the holdout mean outcome; values near 1 mean strong predictive fit. RMSE (root mean squared error) is $\sqrt{\frac1{n_H}\sum_{i\in H}(y_i-\hat y_i)^2}$ in the outcome's own scale. Inclusion frequency is $\mathrm{IF}_j=\frac1B\sum_b I(\hat\beta_j^{(b)}\ne 0)$ with $B=500$ replications, where $I$ equals 1 if the condition holds and 0 otherwise.

### Results

| Method | Mean words kept | Mean predictive $R^2$ | SD of $R^2$ |
| --- | --- | --- | --- |
| lasso-min (10-fold CV) | 171.0 | 0.851 | 0.067 |
| lasso-bic | 213.5 | 0.784 | 0.223 |
| lasso-ebic10 (extended BIC, $\gamma=1$) | 7.0 | 0.302 | 0.067 |
| Stability selection (ssmb) | 8.8 | 0.338 | 0.049 |
| LDA benchmark (9 topics) | 9 topics | 0.390 | n/a |

Lasso-min gives the highest $R^2$ and suits a prediction priority. Extended BIC and stability selection give about 7 to 9 persistent words and suit parsimony and stability; the more parsimonious models had higher inclusion frequencies. The study preferred stability selection among the text regression methods for its balance of parsimony and persistence, while the LDA benchmark scored slightly higher in $R^2$ than the sparse models. Model class reliance, which assesses how much performance depends on the selected variables, was only marginally above 1. Report $R^2$ together with model size and inclusion frequency, and choose $\lambda$ by purpose. Selected words are associations, not proven causes, and should be read with their co-occurring words and context.

## How the pieces connect
Overfitting in high dimensions (Part 1) motivates a price on complexity. Loss plus penalty, or loss under a cap (Part 2), expresses that price as an optimisation problem. The L1 geometry and soft-thresholding (Part 3) explain why the solution is sparse and how the optimiser finds it. Tuning and holdout evaluation (Part 4) decide how strong the price should be and whether the result is useful. Because the LASSO objective is convex, the optimiser finds a global minimum, a property the next note studies in general.

## Common mistakes
- Judging a model on training error, or tuning $\lambda$ on the holdout set.
- Using too small a $\lambda$ (complexity stays) or too large (useful predictors dropped).
- Calling dropout an L2 penalty.
- Forgetting to standardise predictors before penalising.
- Treating lasso-min as always best; it suits prediction, not parsimony.
- Reading selected words as causes.

## Quick recall
**Q:** 2% training error and 19% test error? **A:** Overfitting, high variance.
**Q:** LASSO at $\lambda=0$? **A:** Ordinary least squares.
**Q:** As $\lambda$ rises, bias and variance? **A:** Bias up, variance down, typically.
**Q:** Why does L1 give exact zeros? **A:** The diamond's corners lie on the axes; soft-thresholding sets small signals to zero.
**Q:** $\lvert z\rvert<\lambda$ in soft-thresholding? **A:** The coefficient becomes exactly zero.
**Q:** Is lasso-min always best? **A:** No; it is best for prediction, BIC variants and stability selection give smaller, steadier models.

## One-line summary
Price coefficient size in the objective with $\lambda$, let L1 geometry and soft-thresholding yield sparsity, tune $\lambda$ for your goal on validation data, and prove value on holdout data, not training fit alone.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **L-A-S-S-O** (Regularisation as Optimisation)
- **L**oss + $\lambda\cdot$Penalty trades training fit for out-of-sample generalisation.
- **A**bsolute-value ($\ell_1$) diamond corners force exact zeros, giving sparsity and feature selection.
- **S**oft-thresholding clips small signals: if $\lvert z\rvert<\lambda$, set $\hat\beta_j=0$; otherwise shrink towards zero by $\lambda$.
- **S**quaring ($\ell_2$, ridge) gives a smooth circle: shrinks everything, zeroes nothing.
- **O**ut-of-sample validation tunes $\lambda$: lasso-min for prediction; BIC variants and stability selection for parsimony and stability.

### Quick Memory Hooks
| Concept | Hook |
| :--- | :--- |
| $\ell_1$ vs $\ell_2$ | $\ell_1$ = diamond (corners hit axes, sparse); $\ell_2$ = circle (smooth, dense shrinkage) |
| Soft-thresholding | Dead zone $[-\lambda,+\lambda]$: inside becomes 0, outside shrinks by $\lambda$ |
| Validation rule | Train fits, validation tunes, holdout proves |
