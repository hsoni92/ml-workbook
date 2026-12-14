# Week 12: Managing Customer Base and Customer Value

> BITS Pilani study notes. For enrolled learners' personal study only.

## What you will learn
- How five dimensions build a customer profile vector.
- How conjoint analysis recovers part-worth utilities from trade-offs.
- How K-means clusters customers in preference space.
- How the CLV multiplier folds churn and discounting into one number.
- How Monte Carlo and Markov chains express value as a distribution.
- How activity probability beats binary churn labels.

## Profiling the base
**Simple idea:** Profile $i = (d_i, p_i, b_i, x_i, r_i)$ stacks demographic, psychographic, behaviour, preference and response data into one vector per customer.

**Analogy:** A medical chart with vitals, history and test results, not a single age field.

| Dimension | Examples |
| --- | --- |
| Demographic | Age, income, occupation |
| Psychographic | Values, lifestyle |
| Purchase behaviour | Recency, frequency, basket size |
| Preferences | Categories, attributes |
| Response | Reaction to promos and channels |

Profiling describes variance across the base; segmentation partitions into actionable clusters. Transactional data is cheap; psychographic and preference data cost surveys, so match depth to the decision.

## Conjoint analysis
**Simple idea:** Rank complete product profiles so customers reveal trade-offs; regression splits each rating into part-worth utilities per attribute level.

Workflow: define attributes and levels → design profiles → collect rankings → dummy-code levels ($L$ levels → $L-1$ dummies) → regress ratings on dummies → cluster coefficient rows.

Soap demo (16 profiles, $R^2 \approx 0.992$): intercept 2.5938 (baseline white, ₹20, citrus, cocoa); part-worths pink +1.3125, ₹15 +2.7625, floral +0.6125, shea +1.8375.

$$\text{utility swing} = \max(\text{part-worth}) - \min(\text{part-worth}) \text{ within attribute}$$

$$\text{relative importance} = \frac{\text{swing}}{\sum \text{swings}}$$

Price swing dominates (~42% in demo). Shea butter (+1.8375) does not pay for ₹15 → ₹20 move (−2.7625): net ≈ −0.93 utility.

**Gotcha:** Conjoint infers from trade-offs; importance depends on levels tested; segments are fuzzy clusters, not rigid boxes.

```mermaid
flowchart TB
  P[Product profiles] --> R[Customer rankings]
  R --> REG[Regression per customer]
  REG --> CL[Cluster coefficient vectors]
  CL --> S[Segment strategy]
```

## Cluster analysis (K-means)
**Simple idea:** Customers are points in preference space; group nearest neighbours around centroids that move until total distance is small.

Euclidean distance between customers $i$ and $j$: $d_{ij} = \sqrt{\sum_k (\beta_{ik} - \beta_{jk})^2}$.

Pipeline: transaction logs → preference coefficients → normalise → K-means (Solver Evolutionary in Excel demo: 12 customers, three clusters, total distance 0.783).

Preference clusters beat demographics: student and retiree can share bargain-hunter weights.

## Customer lifetime value
**Simple idea:** One ₹500 first visit understates eight visits of ₹500 (₹4,000); CLV discounts a loyalty-shrunk profit stream.

Multiplier (per period profit $m$, discount $d$, loyalty $r$):

$$\text{multiplier} = \frac{1+d}{1+d-r}, \quad \text{CLV} = m \times \text{multiplier}$$

Example: $m = \$300$, $r = 0.80$, $d = 0.10$ → multiplier $1.10/0.30 = 3.67$ → CLV $\approx \$1{,}100$ (max sensible acquisition spend).

| Loyalty rate | Multiplier (10% discount) |
| --- | --- |
| 70% | 2.75 |
| 80% | 3.67 |
| 90% | 5.50 |

Shift budget from low-CLV channel (\$500) to high-CLV (\$800). Test loyalty programmes where incremental CLV exceeds programme cost.

**Gotcha:** Churn and time value of money must appear; never cap spend using first-order margin alone.

## Monte Carlo simulation
**Simple idea:** Replace "this customer is worth exactly \$500" with thousands of random journeys drawn from distributions on frequency, loyalty and margin.

Four-step loop:
1. Define uncertain inputs.
2. Assign distributions (Bernoulli for buy/no-buy, uniform, normal).
3. Run many trials.
4. Read mean, percentiles, probability of loss.

Markov property: next lifecycle state depends only on current state (for example recent → 60% stay recent, 30% less recent, 10% inactive). Enough runs (1,000–10,000) stabilise the distribution.

Use when point CLV hides acquisition risk or heterogeneous paths.

## Churn and activity probability
**Simple idea:** A 12-week silence rule creates a cliff at week 12; instead score each customer's chance of still being active from recency and frequency.

$$\text{churn rate} = 1 - \text{loyalty rate}$$

Recency = time since last purchase (dimming light). Frequency = depth of habit. High frequency cushions long silence (15 weeks silent but active history → ~65% activity probability).

$$\text{expected value} = \text{potential value} \times \text{activity probability}$$

\$500 potential at 80% → \$400 expected; at 30% → \$150.

| Band | Action |
| --- | --- |
| Above 70% | Standard low-cost touch |
| 30%–70% | Intensive re-engagement |
| Below 30% | Win-back only if value beats cost |

Base diagnostic: churn 35% → 42% with stable frequency suggests recency shift (competition or friction), not loyalty collapse.

```mermaid
flowchart LR
  T[Transactions] --> RF[Recency and frequency]
  RF --> A[Activity probability]
  A --> EV[Expected value]
  EV --> M[Marketing spend]
  M --> T
```

## Week 12 cheat sheet
| Pitfall | Fix |
| --- | --- |
| Profiling = segmentation | Profile first, cluster second |
| Survey "everything matters" | Conjoint trade-offs |
| Demographics only | Preference-space clusters |
| First-purchase ROI | CLV multiplier |
| Binary churn at N weeks | Continuous activity probability |


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **C-U-S-T-O-M-E-R**
- **C**onjoint **A**nalysis — Measures *part-worth utilities* to see what features customers actually trade off
- **U**nderstand **C**lusters — **K-means** groups customers by similarity (standardise variables first!)
- **S**imulate with **M**onte **C**arlo — Run thousands of random trials to see the *distribution* of outcomes, not just the average
- **T**rack **C**LV — **C**ustomer **L**ifetime **V**alue = discounted future margin minus acquisition cost
- **O**bserve **C**hurn & **A**ctivity — Contractual (explicit cancel) vs non-contractual (silent fade-away; use $P(\text{active})$)
- **M**anage **R**etention — Small gains in retention ($r$) compound dramatically in CLV
- **E**valuate **S**egments — Not all customers are profitable; target acquisition where $\text{CLV} > \text{CAC}$
- **R**efine **P**rofiles — Combine demographic, behavioural, and attitudinal data

### Catchy Acronyms & Visual Hooks

| Concept | Mnemonic / Hook | Quick Meaning |
|---|---|---|
| **K-Means Prep** | **S-S-C** (*"Standardise, Select K, Cluster"*) | Always standardise scales before computing Euclidean distance |
| **CLV Core** | $\text{CLV} = \sum \frac{\text{Margin} \times r^t}{(1+d)^t} - \text{CAC}$ | Retention ($r$) in the numerator beats discount rate ($d$) in the denominator |
| **Silent Churn** | **P(active)** | In non-contractual retail, recent buyers are more likely still alive |
| **Monte Carlo** | *"Flaw of averages"* | Average inputs $\neq$ average output when relationships are non-linear |
