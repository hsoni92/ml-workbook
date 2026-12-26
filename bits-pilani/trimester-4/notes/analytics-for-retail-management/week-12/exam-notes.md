<!-- exam-notes-nav -->
[← Previous: Week 11](../week-11/exam-notes.md) | [Course Home](../README.md) | [Next: Week 13 →](../week-13/exam-notes.md)

---

# Week 12 — Managing Customer Base and Customer Value (Exam Notes)

> **Exam lens:** profile customers, infer preferences, segment them, calculate discounted customer value and use churn risk to allocate retention spend.

---

## 🎯 What you must be able to do
- Distinguish profiling, preference measurement and segmentation.
- Explain conjoint analysis and K-means.
- Calculate loyalty-adjusted, discounted CLV.
- Explain Monte Carlo simulation, Markov chains and churn probability.

---

## 🧠 Core concepts

### Customer profile and segmentation
A profile can combine:
- Demographic (age, income, household).
- Psychographic (values, lifestyle).
- Behavioural (visits, frequency, spend, channel).
- Preference (attributes valued).
- Response (reaction to offers/promotions).

Profiling describes the customer base; segmentation groups similar customers so the retailer can act differently.

### Conjoint analysis
Measures trade-offs customers make among product attributes and levels. A typical workflow:
1. Define non-overlapping attributes and realistic levels.
2. Create product profiles/choice tasks.
3. Collect ratings or choices.
4. Estimate part-worth utilities (often regression with dummy variables).
5. Calculate attribute importance from utility range.
6. Translate preferences into product, price and assortment decisions.

$$
Relative\ Importance_i=\frac{Utility\ Range_i}{\sum_j Utility\ Range_j}\times100
$$

Do not confuse stated preference with actual purchase behaviour.

### K-means clustering
1. Choose K and input features.
2. Scale/normalise features if units differ.
3. Initialise centroids.
4. Assign each customer to nearest centroid.
5. Recompute centroid means and repeat until stable.
6. Profile clusters and create actions.

Distance is often Euclidean:

$$
d_{ij}=\sqrt{\sum_k(x_{ik}-x_{jk})^2}
$$

K-means is sensitive to scale, starting centroids and outliers; clusters require business interpretation.

### Customer lifetime value (CLV)
CLV is the present value of expected future customer contribution/profit, adjusted for retention and discounting. Use the course's constant-profit convention:

$$
Multiplier=\frac{1+d}{1+d-r},\qquad CLV=m\times Multiplier
$$

where m = contribution per period, r = loyalty/retention rate and d = discount rate. The first period's contribution is received now; each later period is reduced by retention and discounting. Subtract acquisition cost if the question asks for net customer value.

**Worked example:** annual contribution m=₹300, loyalty r=0.80 and discount d=0.10:

$$
Multiplier=\frac{1.10}{1.10-0.80}=3.67,\qquad CLV=₹300\times3.67=₹1,100
$$

Higher loyalty increases the multiplier non-linearly. If a question explicitly defines a different timing convention or finite horizon, follow that definition.
 
### Retention and churn rates

Calculate the percentage of the opening customer base that remains active. Churn is the complement:

$$
\text{Retention Rate}=\frac{\text{Customers Remaining}}{\text{Customers at Start}}\times100\%
$$

$$
\text{Churn Rate}=\frac{\text{Customers Lost}}{\text{Customers at Start}}\times100\%=100\%-\text{Retention Rate}
$$

Use the same starting cohort and measurement period for both rates.

### Uncertainty and churn
- **Monte Carlo:** repeatedly sample uncertain inputs to produce a distribution/range of CLV, not a single false-precision estimate.
- **Markov chain:** model movement between states (active, at-risk, lapsed, reactivated) using transition probabilities.
- **Activity probability:** expected value can be weighted by probability the customer remains active; avoid crude yes/no churn labels.

---

## 🧮 Worked calculation

Using the course convention, annual contribution m=₹300, loyalty r=0.80 and discount d=0.10:

$$
\text{CLV}=m\times\frac{1+d}{1+d-r}=300\times\frac{1.10}{1.10-0.80}=₹1,100
$$

This is before acquisition cost unless specified.

---

## 📝 Practice prompts

*Try each scenario from memory before checking the model answers.*
1. Explain how profiling differs from segmentation.
2. Describe conjoint analysis and how attribute importance informs assortment.
3. Explain K-means and why normalisation matters.
4. Calculate CLV and explain how loyalty changes customer value.
5. Explain why Monte Carlo/Markov approaches help with uncertainty and churn.

---

## ✅ Model answers

1. **Profile vs segment:** profiling describes who customers are and how they behave; segmentation groups similar customers for targeted actions. A profile is input; actionable groups are output.
2. **Conjoint:** present controlled combinations of attribute levels, estimate part-worth utilities, calculate each attribute's utility range and relative importance, then use results to design products/prices. State trade-offs and limitations.
3. **K-means:** assign customers to nearest centroid, update centroid means and repeat. Normalise because rupee spend can otherwise dominate visit counts purely due to scale.
4. **CLV:** discount each period's expected contribution and multiply by the probability of remaining active. Higher retention increases the number/weight of future contribution periods and therefore CLV; compare incremental retention cost with incremental CLV.
5. **Uncertainty:** Monte Carlo samples uncertain inputs to show a range/distribution; Markov models transitions among lifecycle states. Both are more realistic than assuming every customer behaves identically or churn is certain.

---

## ⚠️ Common traps
- Profiling and segmentation are not synonyms.
- K-means needs comparable feature scales and sensible K.
- Revenue is not profit; use contribution if the question asks for economic value.
- CLV must account for retention and time value of money.
- State the timing convention for the first retained period.

---

## 🔁 Quick recall

*Cover the answers and retrieve the key idea or formula first.*
- Conjoint = trade-offs → utilities → relative importance.
- K-means = assign → update centroid → repeat.
- CLV = discounted expected future contribution, adjusted for retention.
- Monte Carlo = distribution; Markov = state transitions.## 💡 Worked calculation

Using the course convention: m=₹300 per year, r=0.8 and d=0.1.

$$
CLV=300\times\frac{1.10}{1.10-0.80}=₹1,100
$$

This is before acquisition cost unless specified.

---

## 📝 Practice prompts

*Try each scenario from memory before checking the model answers.*
1. Explain how profiling differs from segmentation.
2. Describe conjoint analysis and how attribute importance informs assortment.
3. Explain K-means and why normalisation matters.
4. Calculate CLV and explain how loyalty changes customer value.
5. Explain why Monte Carlo/Markov approaches help with uncertainty and churn.

---

## ✅ Model answers

1. **Profile vs segment:** profiling describes who customers are and how they behave; segmentation groups similar customers for targeted actions. A profile is input; actionable groups are output.
2. **Conjoint:** present controlled combinations of attribute levels, estimate part-worth utilities, calculate each attribute's utility range and relative importance, then use results to design products/prices. State trade-offs and limitations.
3. **K-means:** assign customers to nearest centroid, update centroid means and repeat. Normalise because rupee spend can otherwise dominate visit counts purely due to scale.
4. **CLV:** discount each period's expected contribution and multiply by the probability of remaining active. Higher retention increases the number/weight of future contribution periods and therefore CLV; compare incremental retention cost with incremental CLV.
5. **Uncertainty:** Monte Carlo samples uncertain inputs to show a range/distribution; Markov models transitions among lifecycle states. Both are more realistic than assuming every customer behaves identically or churn is certain.

---

## ⚠️ Common traps
- Profiling and segmentation are not synonyms.
- K-means needs comparable feature scales and sensible K.
- Revenue is not profit; use contribution if the question asks for economic value.
- CLV must account for retention and time value of money.
- State the timing convention for the first retained period.

---

## 🔁 Quick recall

*Cover the answers and retrieve the key idea or formula first.*
- Conjoint = trade-offs → utilities → relative importance.
- K-means = assign → update centroid → repeat.
- CLV = discounted expected future contribution, adjusted for retention.
- Monte Carlo = distribution; Markov = state transitions.

---

[← Previous: Week 11](../week-11/exam-notes.md) | [Course Home](../README.md) | [Next: Week 13 →](../week-13/exam-notes.md)
<!-- /exam-notes-nav -->
