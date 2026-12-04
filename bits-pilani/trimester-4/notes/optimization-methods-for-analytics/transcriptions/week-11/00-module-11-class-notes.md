# Module 11: LASSO and Regularisation

> BITS Pilani study notes. For enrolled learners' personal study only.

## Contents
Eight topics in four parts, following the four lessons of the module. Each part assumes the one before it.
- **Part A.** Introduction to Regularisation · Lesson 1
  - **1.** Overfitting, Underfitting, and the Need for Regularisation
  - **2.** Regularisation as an Optimisation Framework
- **Part B.** LASSO Regression · Lesson 2
  - **3.** Fundamentals of LASSO Regression
  - **4.** Case Study: Applying LASSO Regression in Social Media Short-Texts
- **Part C.** Regularisation Techniques · Lesson 3
  - **5.** L1 and L2 Regularisation: Concepts and Comparisons
  - **6.** Optimisation Perspective of Penalised Regression Models
- **Part D.** Model Tuning and Performance Evaluation · Lesson 4
  - **7.** Selecting Regularisation Parameters
  - **8.** Evaluating Predictive Performance and Model Quality

**Consolidation**
- Concept map
- Glossary
- Self-check questions
Optimization Methods for Analytics | Class Notes

## Module overview
This module introduces regularisation techniques as optimisation-based approaches for improving predictive model performance
and addressing overfitting in data analytics. Learners will explore the limitations of traditional regression models and understand
how regularisation incorporates penalty terms into optimisation objectives to achieve more robust and interpretable solutions. The
module focuses on LASSO (Least Absolute Shrinkage and Selection Operator) regression, examining its ability to perform
simultaneous parameter estimation and feature selection. Students will investigate the role of regularisation parameters, model
complexity, and sparsity in shaping optimisation outcomes. Through practical model-tuning exercises, learners will develop skills
in selecting appropriate regularisation strengths and evaluating model performance. The module also examines the bias-variance
tradeoff, highlighting the relationship between optimisation decisions, model generalisation, and predictive accuracy in analytics
applications.
Lesson 1 starts from a credit risk team with 500 possible predictors and 80 customers, and shows why a penalty belongs in the
objective. Lesson 2 writes LASSO in its penalised and constrained forms and applies it to employee reviews. Lesson 3 compares
L1 with L2 and looks inside the optimiser. Lesson 4 tunes λ and evaluates the tuned model on holdout data. Regularisation
makes complexity part of the optimisation problem, and λ sets its price.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the role of regularisation in optimisation-based predictive modelling and analytics.
2. Formulate LASSO regression as a constrained or penalised optimisation problem.
3. Analyse the impact of regularisation parameters on model complexity, sparsity, and predictive performance.
4. Apply model tuning techniques to identify appropriate regularisation settings for analytical problems.
5. Evaluate optimisation solutions in terms of bias, variance, interpretability, and generalisation performance.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Overfitting, Underfitting, and the Need for Regularisation | 1 · Introduction to Regularisation | LO 1 |
| 2 | Regularisation as an Optimisation Framework | 1 · Introduction to Regularisation | LO 1 |
| 3 | Fundamentals of LASSO Regression | 2 · LASSO Regression | LO 2 |
| 4 | Case Study: Applying LASSO Regression in Social Media Short- Texts | 2 · LASSO Regression | LO 3 |
| 5 | L1 and L2 Regularisation: Concepts and Comparisons | 3 · Regularisation Techniques | LO 3 |
| 6 | Optimisation Perspective of Penalised Regression Models | 3 · Regularisation Techniques | LO 5 |
| 7 | Selecting Regularisation Parameters Evaluation | 4 · Model Tuning and Performance | LO 4 |
| 8 | Evaluating Predictive Performance and Model Quality Evaluation Optimization Methods for Analytics \| Class Notes                                                                                03 | 4 · Model Tuning and Performance | LO 5 |

## Overfitting, Underfitting, and the Need for Regularisation

### Part A: Lesson 1
*Topic 1 of 8 · Serves learning objective 1*

### Two ways a model can go wrong
A predictive model learns relationships between predictor variables and an outcome, and the aim is not to reproduce the training
data but to find patterns that stay useful for future observations. An underfit model is too simple to capture important
relationships: a straight line fitted to a strongly curved relationship leaves errors high on the training data and the test data alike, a
pattern associated with high bias. An overfit model is fitted too closely to the training data and captures noise along with the
signal: training error is low but test error is much higher, a pattern associated with high variance because the fitted model
changes considerably across samples.

### Why high-dimensional data can overfit
A dataset is high-dimensional when the number of predictors p is much larger than the number of observations n, as when a
credit risk team has 80 customers and 500 possible predictors. So many coefficients give the model many ways to fit the sample,
and some fitted relationships may be accidental. Collecting every predictor for future cases may also be costly. Feature selection
keeps only predictors that contribute, and LASSO performs coefficient estimation and feature selection together, producing a
sparse model in which many estimated coefficients are zero.
UNDERFITTING AND OVERFITTING
min (1/2n) Σᵢ (yᵢ − β₀ − xᵢᵀβ)² + λ Σⱼ |βⱼ|
> *UNDERFITTING                                              OVERFITTING*
Model                                Too simple to capture important patterns                  Too closely fitted to the training data
Training error                       High                                                      Low
Test error                           High                                                      Much higher than training error
Often associated with                High bias                                                 High variance, sensitivity to the sample
*Figure 1.1 Two ways a predictive model can go wrong, and the objective that controls complexity.*

### A penalty in the objective
Ordinary least squares minimises the residual sum of squares, RSS(β) = Σᵢ (yᵢ − β₀ − xᵢᵀβ)². LASSO, the Least Absolute
Shrinkage and Selection Operator, adds an L1 penalty: minimise (1/2n) Σᵢ (yᵢ − β₀ − xᵢᵀβ)² + λ Σⱼ |βⱼ|. The first term measures fit;
the second penalises the absolute size of the coefficients; λ controls its strength, and the intercept is commonly not penalised. At
λ = 0 the fit is ordinary least squares; as λ grows, coefficients shrink and some become exactly zero. Choose λ by cross-validation
on training data and assess performance on held-out data.
Optimization Methods for Analytics | Class Notes                                                                                                 04

## Regularisation as an Optimisation Framework

### 2      Regularisation as an Optimisation Framework
*Topic 2 of 8 · Serves Learning Objective 1*

### Fit plus penalty
Predictive modelling is an optimisation task: choose the parameters that best fit the data. A fitting objective alone may reward a
model that is unnecessarily complex, so regularisation adds a penalty, giving the general form minimise Loss(β) + λ × Penalty(β).
For LASSO the penalty is the L1 norm, ‖β‖₁ = Σⱼ |βⱼ|. The loss rewards a closer fit, the penalty discourages large coefficients, and
the optimiser finds the coefficients that balance the two.

### The bias-variance trade-off
Reducing bias and variance at the same time is not always feasible, which is why regularisation techniques such as lasso
regression are needed. The mean squared error, the average difference between predicted and true values, can guide the
choice of λ: lasso regression is fitted on the training data and λ is chosen to minimise MSE while balancing bias against variance.
As λ increases, variance falls and bias rises (Figure 2.1).
BIAS, VARIANCE AND THE CHOICE OF Λ
error                                                                         MSE
bias²
suitable λ
variance
λ increases →
*Figure 2.1 A qualitative sketch: as λ grows, variance falls and bias rises; λ is chosen near the lowest MSE.*

### The role of λ, and a constrained view
A small λ gives the fitting term more influence and more predictors may remain; a large λ gives the penalty more influence and
shrinks coefficients more strongly. Too little penalty may leave the model overly complex; too much may remove useful predictors
and underfit. The same idea can be written as a constraint: minimise the fitting error subject to ‖β‖₁ ≤ t, where a smaller t allows
less total coefficient magnitude. The L1 constraint encourages solutions with many zeros, and LASSO is a prototype of convex,
non-smooth regularisation.
Optimization Methods for Analytics | Class Notes                                                                                           05

## Fundamentals of Lasso Regression

### Part B: Lesson 2
*Topic 3 of 8 · Serves learning objective 2*

### Regression set-up and notation
Suppose there are n observations and p predictors. yᵢ is the observed outcome for observation i and xᵢⱼ the value of predictor j; β₀
is the intercept and βⱼ the coefficient for predictor j, collected in the vector β = (β₁, …, βₚ)ᵀ. The predicted outcome is
ŷᵢ = β₀ + Σⱼ xᵢⱼβⱼ and the residual is eᵢ = yᵢ − ŷᵢ. Ordinary least squares minimises the sum of squared residuals; LASSO starts from
this fitting idea and adds a penalty.

### Penalised and constrained formulations
The penalised form is min over β₀, β of (1/2n) Σᵢ (yᵢ − β₀ − xᵢᵀβ)² + λ Σⱼ |βⱼ|, where one over two n is a common scaling convention
and λ ≥ 0. The constrained form minimises the same fitting term subject to Σⱼ |βⱼ| ≤ t, or ‖β‖₁ ≤ t, where t is a non-negative limit on
total absolute coefficient size. The penalised form adds a cost to the objective; the constrained form imposes a limit.
ONE METHOD, TWO FORMULATIONS
‖β‖₁ = Σⱼ |βⱼ|
> *PENALISED FORM                                             CONSTRAINED FORM*
Objective                         Loss(β) + λ‖β‖₁                                            Loss(β), subject to ‖β‖₁ ≤ t
The dial                          λ ≥ 0 weights the penalty                                  t ≥ 0 caps total absolute coefficient size
Stronger regularisation           Larger λ                                                   Smaller t
Effect                            More shrinkage, some coefficients exactly zero             More shrinkage, some coefficients exactly zero
*Figure 3.1 The two LASSO formulations control the same trade-off with different dials.*
How the two forms relate
λ weights the penalty in the objective and t sets the allowed L1 size. A stronger penalty or a tighter constraint generally produces
more shrinkage, and some coefficients become exactly zero, so the corresponding predictors are not used. The IBM overview
describes λ as controlling the amount of shrinkage; the set text identifies the L1 penalty as convex but non-smooth and explains
that the L1 norm favours sparse vectors, unlike penalties that do not generally produce exact zeros.
Optimization Methods for Analytics | Class Notes                                                                                                     06

## Case Study
4      Case Study: Applying LASSO Regression in Social Media Short-
Texts
*Topic 4 of 8 · Serves Learning Objective 3*

### From short text to a sparse matrix
Employees of a technology company post reviews with comments on pros and cons and an overall rating from 1 to 5. The unit of
analysis is one review and the outcome is its rating. Words from the pros and cons fields become predictors, marked with p and c
prefixes; pre-processing removes non-words, stop words, contractions and misspellings, and words are stemmed. The
document-term matrix X has 808 rows and 1,135 word columns. It is 98.3% sparse, and the median review is 15 words long.

### LASSO as the optimisation engine, and choosing λ
The model is Y = Xβ + ε, and LASSO estimates β̂(λ) = arg min ‖Y − Xβ‖₂² + λ Σⱼ |βⱼ|; words whose coefficients are zero are
removed. Ten-fold cross-validation chooses λ by minimising validation error. BIC adds a penalty for complexity,
BIC(λ) = N₁ log(σ̂²λ) + df(λ) log(N₁), with df(λ) estimated by the number of non-zero coefficients, and extended BIC adds a
further term for the size of the candidate feature space. Stability selection checks how often words are selected across repeated
subsamples.

### What the case showed
Prediction-focused tuning kept many more words and the highest predictive R²; stronger complexity penalties gave far smaller
models with lower R² (Figure 4.1). The authors preferred stability selection among the text regression approaches for its balance
of parsimony and persistence, while the LDA benchmark was slightly higher in R² than the sparse models for this ratings task. No
single method dominates, and selected words should be read with their co-occurring words and the review's context, not in
isolation.
> *FIT AGAINST MODEL SIZE IN THE EMPLOYEE REVIEW CASE*
> *SPECIFICATION                                                  MEAN WORDS SELECTED                                   PREDICTIVE R²*
lasso-min (10-fold CV error)                                   171                                                   0.851
Extended BIC, γ = 1                                            7                                                     0.302
> *Stability selection (ssmb)                                     8.8                                                   0.338*
LDA with 9 topics (benchmark)                                  9 topics                                              0.390
*Figure 4.1 Mean results across bootstrap replications in the employee review case.*
Optimization Methods for Analytics | Class Notes                                                                                            07

## L1 and L2 Regularisation

### Part C: Lesson 3
L1 and L2 Regularisation: Concepts and Comparisons
*Topic 5 of 8 · Serves learning objective 3*

### Two penalties on the same loss
Both methods add a penalty to a data-fitting loss. L1, as in LASSO: β̂ = arg min (1/2n)‖y − Xβ‖²₂ + λ Σⱼ |βⱼ|. L2, as in ridge:
β̂ = arg min (1/2n)‖y − Xβ‖²₂ + λ Σⱼ βⱼ². λ ≥ 0 controls the strength, the intercept is usually not penalised, and at λ = 0 both reduce
to the unpenalised loss. In constrained form, L1 requires Σ|βⱼ| ≤ t and L2 requires Σβⱼ² ≤ t; in two dimensions the first region is a
diamond and the second a circle (Figure 5.1). The diamond's corners lie on the axes, so the optimum is more likely to meet an
axis and produce zeros.

### How they change the model
L1 encourages sparsity and can perform embedded feature selection; L2 encourages shrinkage, making coefficients smaller but
usually non-zero and spreading shrinkage across predictors. With strongly correlated predictors, LASSO may select one and
discard another, while ridge tends to retain them. Standardise predictors before penalising so measurement scales do not
dominate. Both strengths must be tuned on validation data.
> *THE TWO CONSTRAINT REGIONS IN TWO DIMENSIONS*
β₁ = 0 at the corner
both non-zero
L1: diamond                                  L2: circle
*Figure 5.1 Loss contours (red) meet the L1 diamond at a corner on an axis, and the L2 circle on its smooth edge.*

### The makeup classifier
A Kaggle dataset of face images labelled makeup or no makeup is classified with pretrained MobileNetV2 features and a dense
layer. The task uses binary cross-entropy, L(θ) = −(1/n) Σᵢ [yᵢ log pᵢ + (1 − yᵢ) log(1 − pᵢ)], and adds λ₁Σ|wⱼ| or λ₂Σwⱼ² to the
weights. The example code uses an L2 penalty on the dense layer and dropout, which randomly suppresses activations and is
not an L1 or L2 penalty. Compare L1, L2 and combined settings on the same split, tune on validation data, keep the test set for
the end, and report accuracy, precision, recall, F1 and ROC-AUC.
Optimization Methods for Analytics | Class Notes                                                                                            08

## Optimisation Perspective of Penalised Regression Models

### 6      Optimisation Perspective of Penalised Regression Models
*Topic 6 of 8 · Serves Learning Objective 5*

### What the optimiser actually does
The optimiser minimises the whole penalised objective, not the fitting loss alone. The least-squares gradient is
∇β (1/2n)‖y − Xβ‖²₂ = −(1/n)Xᵀ(y − Xβ). Ridge adds the smooth penalty gradient 2λβ, which pulls coefficients towards zero. The
L1 penalty is not differentiable at zero, so LASSO uses a subgradient: λ sign(βⱼ) when βⱼ ≠ 0, and the interval λ[−1, 1] at zero.
Both objectives are convex, so algorithms seek a global minimum.

### Soft-thresholding and coordinate descent
Coordinate descent is a common method for fitting LASSO: it updates one coefficient at a time while accounting for the penalty.
Its key step is soft-thresholding, S(z, λ) = sign(z) max(|z| − λ, 0) (Figure 6.1). If a coefficient's signal z is smaller than the
threshold, the update is exactly zero; otherwise it is shrunk towards zero by λ. That is how small coefficient signals are eliminated.
SOFT-THRESHOLDING
S(z, λ)
no penalty
shrunk by λ
set to zero
z
−λ                       +λ
*Figure 6.1 S(z, λ) = sign(z) max(|z| − λ, 0): signals inside ±λ become exactly zero, larger ones shrink by λ.*

### From solution to model quality
Regularisation deliberately introduces bias by pulling coefficients towards zero, and can reduce variance by limiting sensitivity to
the training data. Very weak regularisation keeps unnecessary complexity; very strong regularisation over-shrinks and increases
bias. The goal is good performance on unseen data, not the smallest training loss. In the makeup network, an L2-regularised
dense layer minimises L(θ) + λ₂Σwⱼ²; validation data guide λ and the test set is reserved for the final evaluation. Judge a solution
by bias, variance, interpretability and generalisation.
Optimization Methods for Analytics | Class Notes                                                                                            09

## Selecting Regularisation Parameters

### Part D: Lesson 4
*Topic 7 of 8 · Serves learning objective 4*

### The tuning problem
Each value of λ produces a different coefficient vector, β̂(λ) = arg min ‖Y − Xβ‖₂² + λ Σⱼ |βⱼ|, where Y holds the ratings, X the
document-term matrix and β the word coefficients. The selected model is S(λ) = { j : β̂ⱼ(λ) ≠ 0 } and its size, the number of
selected words, is |S(λ)|. Tuning selects λ; evaluation checks whether the result is useful beyond the training data.

### Cross-validation, BIC and extended BIC
In K-fold cross-validation, with K = 10 in the study, the training data are split into ten folds; the model is fitted on nine and
predicts the tenth, until every fold has served once. CV(λ) = (1/K) Σₖ Σᵢ∈fold k (yᵢ − xᵢᵀβ̂₍₋ₖ₎(λ))², and λ̂CV minimises it; the paper
calls       this       specification     lasso-min.       BIC      balances         fit   against      the     number       of    non-zero      coefficients,
BIC(λ) = N₁ log(RSS(λ)/N₁) + df(λ) log(N₁). Extended BIC adds an adjustment for a large candidate feature set, with γ = 0.5
(moderate) and γ = 1.0 (stronger). Greater complexity penalisation generally favours fewer words.

### Fit, size and stability
Inclusion frequency is the share of bootstrap samples in which a word is selected; the study uses 500 bootstrap replications and
a 0.7 selection-probability threshold for stability selection (ssmb). The more parsimonious models had higher inclusion
frequencies for their selected words. Assess predictive R² together with model size and inclusion frequency, never R² alone, and
choose λ by the purpose of the analysis (Figure 7.1).
TUNING CRITERIA COMPARED
> *CRITERION                             WHAT IT TARGETS                                                     TYPICAL RESULT IN THE CASE*
10-fold cross-validation              Lowest validation prediction error                                  Many words, highest predictive R²
BIC                                   Fit balanced against the number of non-zero coefficients            A different, often smaller model
Extended BIC (γ = 0.5, 1.0)           BIC plus an adjustment for a large feature space                    Very few words, lower R²
Stability selection                   Words selected in at least 70% of resamples                         About 9 persistent words
*Figure 7.1 Three ways to choose λ in the study, and what each favours.*
Optimization Methods for Analytics | Class Notes                                                                                                          10

## Evaluating Predictive Performance and Model Quality

### 8      Evaluating Predictive Performance and Model Quality
*Topic 8 of 8 · Serves Learning Objective 5*

### Evaluation starts with unseen data
Fit the model on a training sample and evaluate on a separate holdout sample. In the case, each bootstrap replication uses about
two thirds of the reviews for training, where variable selection and estimation happen, and one third for holdout. Ten-fold cross-
validation for tuning takes place inside the training data; holdout evaluation across replications is a different job. Keeping
evaluation data out of fitting avoids optimistic estimates.

### Measuring predictive performance
Predictive R² is R²pred = 1 − Σᵢ∈H (yᵢ − ŷᵢ)² / Σᵢ∈H (yᵢ − ȳH)², the proportion of holdout variation explained relative to the holdout
mean; values closer to 1 indicate stronger predictive fit. RMSE = √((1/nH) Σᵢ∈H (yᵢ − ŷᵢ)²) is expressed in the outcome's own
scale. The paper reports mean predictive R² across 500 replications with standard deviations. Predictive R² here is holdout
performance, not evidence that particular words cause satisfaction.

### Complexity, stability and the recommendation
Model size is the number of non-zero coefficients. Inclusion frequency is IFⱼ = (1/B) Σᵦ I(β̂ⱼ⁽ᵇ⁾ ≠ 0), with B = 500. Model class
reliance (MCR) assesses how much predictive performance depends on the selected variables; the reported values were only
marginally above 1. Lasso-min suits a prediction priority; extended BIC (eBIC10) and stability selection suit parsimony and
stability (Figure 8.1). Interpret selected words as associations, not causal drivers.
WHAT THE CASE STUDY RECOMMENDS
> *METHOD                                WORDS                      MEAN PREDICTIVE R²                        SD OF R²*
> *lasso-min                             171.0                      0.851                                     0.067*
> *lasso-bic                             213.5                      0.784                                     0.223*
> *lasso-ebic10                          7.0                        0.302                                     0.067*
> *ssmb                                  8.8                        0.338                                     0.049*
*Figure 8.1 Mean results across 500 bootstrap replications.*
Optimization Methods for Analytics | Class Notes                                                                                    11

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
FIT THE DATA, PRICE THE COMPLEXITY
A penalty in the objective trades a little training fit for models that generalise, and λ sets the price

### Part A: Introduction to Regularisation · Lesson 1
> *TOPIC 1                                                                                TOPIC 2*
Overfitting, Underfitting, and the Need for                                            Regularisation as an Optimisation Framework
Regularisation                                                                         Loss + λ × Penalty
underfitting against overfitting                                                       bias against variance
p much larger than n                                                                   ‖β‖₁ ≤ t as a constraint
LASSO adds λ‖β‖₁

### Part B: Lasso Regression · Lesson 2
> *TOPIC 3                                                                                TOPIC 4*
Fundamentals of LASSO Regression                                                       Applying LASSO Regression in Social Media Short-
notation, ŷ and residuals                                                              Texts
penalised and constrained forms                                                        808 reviews, 1,135 words
λ weights, t caps                                                                      CV, BIC, extended BIC
171 words or 7 words

### Part C: Regularisation Techniques · Lesson 3
> *TOPIC 5                                                                                TOPIC 6*
L1 and L2 Regularisation: Concepts and                                                 Optimisation Perspective of Penalised Regression
Comparisons                                                                            Models
Σ|βⱼ| against Σβⱼ²                                                                     gradient and subgradient
diamond against circle                                                                 S(z, λ) soft-thresholding
dropout is distinct                                                                    bias traded for variance

### Part D: Model Tuning and Performance Evaluation · Lesson 4
> *TOPIC 7                                                                                TOPIC 8*
Selecting Regularisation Parameters                                                    Evaluating Predictive Performance and Model
S(λ) and |S(λ)|                                                                        Quality
10-fold CV and BIC                                                                     holdout, two thirds and one third
inclusion frequency                                                                    predictive R² and RMSE
associations, not causes
> *FOUR THREADS THAT RUN THROUGH THE WHOLE MODULE*
A close fit proves little                                                              Complexity has a price
Underfitting and overfitting both weaken prediction; the test is always                A penalty in the objective, weighted by λ or capped by t, makes
data the model has not seen.                                                           coefficient size part of the optimisation.
Sparsity comes from a corner                                                           Tune for a purpose, then evaluate
The L1 penalty's corner at zero gives the diamond, the subgradient,                    Choose λ for prediction, parsimony or stability, and judge it on holdout
soft-thresholding and exact zeros; L2 shrinks smoothly.                                data by fit, size and stability.
Optimization Methods for Analytics | Class Notes                                                                                                                     12

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Overfitting | The model learns noise; training error is low but test error is much higher | 1 |
| Underfitting | The model is too simple; errors stay high on training and test data | 1 |
| High-dimensional data | Data in which the number of predictors p is much larger than the number of observations n | 1 |
| Regularisation | Adding a penalty or constraint to the optimisation objective to control model complexity | 1, 2 |
| Residual | The observed outcome minus the predicted outcome, eᵢ = yᵢ − ŷᵢ | 1, 3 |
| LASSO | Least Absolute Shrinkage and Selection Operator: least squares with an L1 penalty | 1, 3 |
| L1 norm | The sum of absolute coefficient values, ‖β‖₁ = Σⱼ \|βⱼ\| | 2, 3 |
| Regularisation parameter | The non-negative weight on the penalty; λ = 0 gives ordinary least squares λ | 1, 2, 7 |
| Bound t | The cap on ‖β‖₁ in the constrained form of LASSO | 3 |
| Sparse model | A fitted model in which many estimated coefficients are exactly zero | 1, 3 |
| Bias-variance trade-off | Lowering one usually raises the other; regularisation adds bias and can reduce variance | 2, 6 |
| Ridge regression | Least squares with an L2 penalty, the sum of squared coefficients | 5, 6 |
| Subgradient | A generalised gradient for a non-smooth function; for \|βⱼ\| at zero it is the interval [−1, 1] | 6 |
| Soft-thresholding | S(z, λ) = sign(z) max(\|z\| − λ, 0), which sets small signals to zero | 6 |
| Coordinate descent | Fitting by updating one coefficient at a time while accounting for the penalty | 6 |
| Document-term matrix | Rows are documents, columns are word features, entries count word use | 4 |
| Cross-validation | Fitting on K − 1 folds and validating on the remaining fold, in turn, to choose λ | 4, 7 |
| BIC and extended BIC | Criteria that add penalties for the number of selected coefficients, and for the feature space size | 4, 7 |
| Predictive R² | One minus holdout squared error over holdout variation around the holdout mean | 8 |
| Inclusion frequency | The share of bootstrap replications in which a variable is selected | 7, 8 |
| Stability selection | Keeping variables whose selection probability across resamples passes a threshold, 0.7 in the study | 4, 7 |
| Optimization Methods for Analytics \| Class Notes | 13 | 13 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** A model has 2% training error and 19% test error. What is happening?
> It is overfitting: it has learned noise in the training data and does not generalise. Topic 1
**Q2.** What makes a dataset high-dimensional, and why is that a risk?
> p is much larger than n, so the model has many ways to fit chance patterns in the sample. Topic 1
**Q3.** What does the LASSO objective reduce to at λ = 0?
> The ordinary least-squares fitting criterion, because the penalty disappears. Topics 1, 3
**Q4.** What happens to bias and variance as λ increases?
> Variance generally falls and bias rises; λ is chosen to balance them, for example by minimising MSE. Topic 2
**Q5.** How do the penalised and constrained forms of LASSO differ?
> The penalised form adds λ‖β‖₁ to the objective; the constrained form requires ‖β‖₁ ≤ t. Both control the same trade-off. Topic 3
**Q6.** In the review case, how sparse was the document-term matrix?
> 98.3% of entries were zero; 808 reviews by 1,135 word predictors, median length 15 words. Topic 4
**Q7.** Why can L1 produce exact zeros when L2 usually cannot?
> The L1 region has corners on the axes where the optimum can sit; the L2 circle is smooth. Topic 5
**Q8.** Is dropout an L2 penalty?
> No. Dropout randomly suppresses activations during training; it is a separate regularisation mechanism. Topic 5
**Q9.** What does soft-thresholding return when |z| is smaller than λ?
> Exactly zero; otherwise it shrinks z towards zero by λ. Topic 6
**Q10.** What does extended BIC add to BIC?
> An extra complexity adjustment for the size of the candidate feature space. Topic 7
**Q11.** Why keep cross-validation and holdout evaluation separate?
> CV tunes λ inside the training data; the holdout evaluates the fixed model. Mixing them inflates performance. Topic 8
**Q12.** Lasso-min reached R² 0.851 with 171 words. Is it always the best choice?
> No. It suits prediction; extended BIC and stability selection give smaller, more repeatable models. Topics 7, 8
> Optimization Methods for Analytics | Class Notes                                                                                      14
