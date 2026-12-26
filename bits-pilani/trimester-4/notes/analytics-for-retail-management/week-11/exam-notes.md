<!-- exam-notes-nav -->
[← Previous: Week 10](../week-10/exam-notes.md) | [Course Home](../README.md) | [Next: Week 12 →](../week-12/exam-notes.md)

---

# Week 11 — Retail Pricing Analytics (Exam Notes)

> **Exam lens:** estimate demand at each price, maximise contribution/profit rather than revenue, then evaluate bundles and markdowns.

---

## 🎯 What you must be able to do
- Fit and interpret linear and power demand curves.
- Calculate price elasticity.
- Find the profit-maximising price for a linear demand curve.
- Explain Solver constraints, bundles, skimming, protection limits and markdowns.

---

## 🧠 Core concepts

### Demand and elasticity
Demand curve (Q=D(P)) predicts units sold at price P. Usually demand falls as price rises.

**Linear demand:**

$$
Q=a-bP
$$

where b is units lost per one-unit price increase. Elasticity changes along the line.

$$
E=\frac{\%\Delta Q}{\%\Delta P}
\qquad |E|=b\frac{P}{Q}
$$

Use midpoint percentage changes when comparing two observed points.

**Power demand:**

$$
Q=AP^E
$$

The exponent E is constant price elasticity (usually negative).

- |E|>1: elastic; quantity reacts proportionately more than price.
- |E|<1: inelastic; quantity reacts proportionately less.
- |E|=1: unit elastic.

### Profit maximisation

$$
\text{Revenue}=P\times Q
$$

Contribution/profit before fixed costs:

$$
\pi=(P-C)Q(P)
$$

For linear demand (Q=a-bP):

$$
\pi=(P-C)(a-bP)
$$

$$
P^*=\frac{a+bC}{2b}
$$

This is the unconstrained optimum. Check feasible price range, competitor/brand constraints, minimum margin, inventory and model validity. Revenue-maximising price is not necessarily profit-maximising.

### Excel Solver
- Objective: total profit cell, set to Max.
- Decision variable: price cell(s).
- Constraints: price floor/cap, minimum margin, demand ≥ 0, business/policy limits.
- Recheck sensitivity and assumptions; an optimum is only as good as the demand model.

### Value beyond one price
- **Bundle pricing:** combine complementary products; test whether bundle profit exceeds separate-sales baseline and account for cannibalisation.
- **Price skimming:** launch high for less price-sensitive early adopters, then reduce price as segments/time change.
- **Visual merchandising:** displays can raise perceived value/attention, but measure incremental profit.
- **Protection limits:** reserve limited stock for later, potentially higher-paying demand when uncertainty and capacity constraints matter.
- **Markdowns:** staged reductions clear ageing stock; balance sell-through against margin and timing.

---

## 🧮 Worked calculation

Demand: (Q=1,000-4P), unit cost C=₹50.

$$
P^*=\frac{1,000+4(50)}{2(4)}=\frac{1,200}{8}=₹150
$$

At ₹150, Q=400; contribution=(150−50)×400=₹40,000. Check boundaries and demand assumptions before recommending.

> 💡 **WORKED EXAMPLE** — at P=₹20, Q=900 and b=4, |E|=4×20/900=0.089 (inelastic at that point).

---

## 📝 Practice prompts

*Try each scenario from memory before checking the model answers.*
1. Explain why revenue is not the right objective for price optimisation.
2. Calculate the optimum price for a linear demand curve.
3. Evaluate a bundle where some customers would buy both items separately.
4. Explain when staged markdowns or protection limits are useful.

---

## ✅ Model answers

1. **Profit vs revenue:** higher prices raise margin per unit but may reduce volume; lower prices may raise volume but shrink margin. Optimise (P−C)×Q, not P×Q alone.
2. **Optimum:** identify a, b and unit cost C; substitute into (a+bC)/(2b); calculate Q at that price and profit; check constraints and feasible demand range.
3. **Bundle:** compare bundle contribution with separate purchase contribution. If existing buyers receive a discount on items they would already buy, the discount cannibalises margin. Test incremental basket/profit lift, not bundle take-up alone.
4. **Markdown/protection:** markdown when stock ages and future demand/value falls; use staged cuts to preserve margin early and clear later. Protection limits reserve capacity/stock for uncertain later demand where high-paying customers may arrive.

---

## ⚠️ Common traps
- Do not maximise revenue when the question asks for profit.
- Elasticity is usually negative; interpret magnitude.
- Linear-demand elasticity varies with price and quantity.
- Solver output is not automatically realistic; check constraints and sensitivity.
- Bundle sales can cannibalise full-price sales.

---

## 🔁 Quick recall

*Cover the answers and retrieve the key idea or formula first.*
- Linear demand: Q=a−bP.
- Profit: (P−C)×Q.
- Optimum linear price: (a+bC)/(2b).
- Solver = objective, decision cells, constraints.

---

[← Previous: Week 10](../week-10/exam-notes.md) | [Course Home](../README.md) | [Next: Week 12 →](../week-12/exam-notes.md)
<!-- /exam-notes-nav -->
