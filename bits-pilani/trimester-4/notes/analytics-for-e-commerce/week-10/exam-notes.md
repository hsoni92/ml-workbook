<!-- exam-notes-nav -->
[← Previous: Week 09](../week-09/exam-notes.md) | [Course Home](../README.md) | [Next: Week 11 →](../week-11/exam-notes.md)

---

# Week 10 — Retention, RFM & Customer Profitability (Exam Notes)

---

## 🎯 What you must be able to do
- Calculate retention/churn correctly, excluding new customers from survivor counts.
- Score customers using RFM and recommend targeted actions.
- Distinguish churn propensity from treatment uplift.
- Explain cost-to-serve and true customer profit.

---

## RFM
- **Recency (R):** how recently the customer purchased; lower days since purchase is better.
- **Frequency (F):** number of purchases in a fixed window.
- **Monetary (M):** total spend (or monetary contribution) in that window.
- Convert each measure into a comparable score, commonly 1–5 quintiles. A code such as 554 indicates high recency/frequency and high monetary value relative to peers.
- Segments: champions, loyal/high-value, new customers, potential loyalists, at-risk, hibernating/lost. Match the action to segment.

---

## 🧮 Formula bank
- **Churn rate = customers lost ÷ active customers at start × 100**
- **Loyalty/retention rate = (active at end − new customers acquired during period) ÷ active at start × 100**
- For a fixed cohort/window: retention + churn = 100%.
- **Cost to serve = logistics/shipping + support + payment fees + returns + overheads**
- **True profit = revenue − cost to serve − acquisition cost**
- Expected campaign value = segment size × expected conversion/win-back rate × contribution per order − campaign cost.

**Sample-paper scenario:** opening users 1,000; ending users 1,100; new users 300. Survivors = 1,100−300=800. Retention = 800/1,000=80%; 200 original users churned (20%).

---

## Propensity vs uplift
- **Propensity:** likelihood a customer will churn/buy without intervention.
- **Uplift:** incremental change caused by the offer/intervention compared with what would happen without it.
- Do not spend discounts on everyone likely to churn: some would leave anyway, some are not persuadable, and some would buy without a discount. Target customers whose behaviour can be changed profitably.

---

## 📝 Practice prompts

*Try answering these from memory before checking the model answers.*
- Define R, F and M and give a segment-specific action (e.g. high past value but long recency → personalised win-back/service recovery).
- Explain why net customer growth can hide churn; calculate retention after removing new users.
- Explain why retention is often cheaper than acquisition (existing relationship, lower acquisition spend).
- Identify costs that turn revenue into true customer profit.

---

## ⚠️ Common traps
- Recency score direction: most recent purchase should receive the best score.
- Do not count new customers as retained members of the opening cohort.
- High spend does not always mean high profit after returns, support and discounts.
- Propensity is not the same as incremental uplift.

---

## 🔁 Quick recall

*Answer first, then check the bold answers.*
1. RFM stands for? **Recency, Frequency, Monetary value.**
2. Start 10,000; end 10,500; new 2,000: retention? **(10,500−2,000)/10,000 = 85%.**
3. Why target uplift? **It estimates who changes behaviour because of the intervention.**

---

## ✅ Model answers

1. **Order stages/data:** Order placed→payment/confirmation→pick/pack→courier hand-off→delivery. Use timestamps, status, payment failure codes, inventory, warehouse, courier and promised date to isolate failure.
2. **Stock costs:** Excess slow stock ties up cash and creates storage, markdown and obsolescence costs. Insufficient fast stock causes lost sales, delays and customer switching.
3. **Calculations:** Turnover=COGS/average inventory; ₹50 lakh/₹10 lakh=5×. GMROI=4×45%=1.8. Reorder point=25×7+30=205 units.
4. **Return fix:** “Wrong size” suggests size guidance; “arrived damaged” suggests packaging/courier investigation. Track reason-specific returns before/after, ideally against a comparison group.

---

[← Previous: Week 09](../week-09/exam-notes.md) | [Course Home](../README.md) | [Next: Week 11 →](../week-11/exam-notes.md)
<!-- /exam-notes-nav -->
