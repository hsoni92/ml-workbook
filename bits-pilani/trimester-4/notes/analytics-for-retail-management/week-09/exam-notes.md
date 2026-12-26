<!-- exam-notes-nav -->
[← Previous: Week 08](../week-08/exam-notes.md) | [Course Home](../README.md) | [Next: Week 10 →](../week-10/exam-notes.md)

---

# Week 9 — Retail Analytics and Resource Allocation (Exam Notes)

> **Exam lens:** use basket behaviour, customer value and response curves to decide where to place products and where to spend limited effort.

---

## 🎯 What you must be able to do
- Calculate support, confidence and lift for market-basket rules.
- Explain RFM and direct-mail campaign evaluation.
- Understand response curves and diminishing returns.
- Allocate shelf space or sales effort using marginal return.

---

## 🧠 Core concepts

### Market basket analysis
A basket is a transaction. An association rule ($A \rightarrow B$) asks how often B appears when A appears.
- **Support:** share of all baskets containing both A and B.
- **Confidence:** share of A baskets that also contain B.
- **Lift:** observed co-occurrence divided by expected co-occurrence if independent.

$$
$$

$$
\text{Support}(A,B)=\frac{\text{Baskets Containing Both A and B}}{\text{Total Baskets}}
$$

$$
$$

$$
$$

$$
\text{Confidence}(A\rightarrow B)=\frac{\text{Baskets Containing Both A and B}}{\text{Baskets Containing A}}
$$

$$
$$

$$
$$

$$
\text{Lift}(A\rightarrow B)=\frac{\text{Confidence}(A\rightarrow B)}{\text{Support}(B)}
$$

$$
$$

Lift > 1 positive association; = 1 independence; < 1 negative association. High lift is not proof of causation or profit. Check support, volume, margin and validate with a test.

### RFM customer scoring
- **Recency:** how recently the customer bought (fewer days = better).
- **Frequency:** number of purchases in a defined window.
- **Monetary:** spend or contribution in the window.
Score consistently (often 1–5); make sure the recency score direction is correct. Segment into champions, loyal/high-value, new, potential loyalists, at-risk and lapsed. Use actions matched to value and likely response.

### Direct mail / campaign response

$$
\text{Response Rate}=\frac{\text{Responses}}{\text{Contacts}}\times100\%
$$

$$
\text{Conversion Rate}=\frac{\text{Purchases}}{\text{Responses}}\times100\%
$$

$$
\text{Campaign ROI}=\frac{\text{Incremental Contribution}-\text{Campaign Cost}}{\text{Campaign Cost}}\times100\%
$$

A campaign can have positive sales and negative ROI if cost is too high.

### Response curves and diminishing returns
More advertising, sales calls or shelf space initially raises sales, but each additional unit eventually adds less. Allocate resources until marginal return is approximately equal across alternatives, subject to capacity and strategy constraints.

A common S-curve has slow initial response, rapid growth after a threshold and saturation. Do not assume every response is S-shaped; use the curve fitted in the question.

---

## 🧮 Worked calculation

1,000 baskets; 300 contain A; 250 contain B; 200 contain both.

$$
\text{Support}=\frac{200}{1,000}=20\%
$$

$$
\text{Confidence}(A\rightarrow B)=\frac{200}{300}=66.7\%
$$

- Expected joint baskets under independence = 0.30×0.25×1,000 = 75.

$$
\text{Lift}=\frac{200}{75}=2.67
$$

Interpretation: B appears with A about 2.67 times as often as independence predicts. Check whether the rule has enough support and commercial value.

---

## 📝 Practice prompts

*Try each scenario from memory before checking the model answers.*
1. Explain how market-basket insights can improve cross-merchandising.
2. Calculate support, confidence and lift from transaction counts.
3. Recommend an RFM action for a high-spend customer who has not purchased recently.
4. Explain why equal resource allocation is usually inefficient.

---

## ✅ Model answers

1. **Cross-merchandising:** identify frequent/above-chance pairs, rank by lift plus support, volume and margin, then place complementary items together or create a relevant bundle. Run a control test; monitor incremental basket contribution and cannibalisation.
2. **Calculation:** use joint baskets / all baskets for support; joint / A baskets for confidence; confidence / B support for lift. Interpret lift relative to 1 and state the base rate.
3. **RFM:** high monetary but poor recency suggests valuable but at-risk/lapsed. Investigate reason, then use personalised service recovery or a relevant win-back—not a blanket discount. Measure incremental return.
4. **Allocation:** products and customers have different response curves and marginal returns. Give the next unit of space/effort to the option with the highest incremental contribution, until marginal returns converge or constraints bind.

---

## ⚠️ Common traps
- Confidence alone ignores how popular B is; lift adjusts for the baseline.
- Lift is association, not causation.
- High response rate does not guarantee positive ROI.
- Do not confuse average return with marginal return from the next unit.
- RFM recency direction is reversed from “days since last purchase”: fewer days is better.

---

## 🔁 Quick recall

*Cover the answers and retrieve the key idea or formula first.*
- Support = joint / all; confidence = joint / A; lift = confidence / support(B).
- RFM = recency, frequency, monetary.
- Allocate by marginal return, not equal shares.

**Official sample-paper case — gardening lifecycle intervention:** Analyse baskets for planter/soil/seed pairs and later irrigation/lighting purchases using support, confidence and lift; rank rules by lift, support, margin and volume, then test bundles. Capture consented loyalty IDs and segment new, repeat and at-risk customers with RFM. Send a care guide after the first purchase, a low-cost irrigation starter offer when plants establish, and a relevant lighting offer later/seasonally. Maintain good-better-best assortment tiers so budget customers retain entry options. Protect margin and test against a control group; track 90-day second purchase, irrigation/lighting penetration, repeat-order value, gross margin and budget-customer retention.

---

[← Previous: Week 08](../week-08/exam-notes.md) | [Course Home](../README.md) | [Next: Week 10 →](../week-10/exam-notes.md)
<!-- /exam-notes-nav -->
