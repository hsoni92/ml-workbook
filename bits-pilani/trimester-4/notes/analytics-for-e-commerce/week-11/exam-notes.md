<!-- exam-notes-nav -->
[← Previous: Week 10](../week-10/exam-notes.md) | [Course Home](../README.md) | [Next: Week 12 →](../week-12/exam-notes.md)

---

# Week 11 — Operations, Fulfilment & Inventory (Exam Notes)

---

## 🎯 What you must be able to do
- Map fulfilment stages and identify operational bottlenecks.
- Calculate SLA adherence, inventory turnover, GMROI and reorder point.
- Explain overstock, stock-out and returns costs.
- Interpret payment success and fraud-risk controls.

---

## Order fulfilment
Stages: order placed → confirmed (payment/stock) → picked/packed → shipped/handed to courier → delivered. Each stage has an SLA/time budget.
- **SLA adherence = orders meeting stage SLA ÷ orders processed × 100**
- **SLA gap = actual average time − SLA target**
- **On-time delivery (OTD) = orders delivered by promised date ÷ delivered orders × 100**
Find the bottleneck by comparing actual time with target at each stage; the largest positive gap is a strong candidate.

---

## Inventory formulas
- **Sell-through = units sold ÷ units available for sale × 100**
- **Inventory turnover = COGS ÷ average inventory value**
- **GMROI = inventory turnover × gross margin percentage**
- **Lead-time demand = average daily demand × supplier lead time**
- **Reorder point = lead-time demand + safety stock**
- **Stock-out rate = days out of stock ÷ days observed × 100**
- **Lost units = typical daily demand × days out**
- **Lost revenue = lost units × unit selling price**

> 💡 **WORKED EXAMPLE** — daily demand 25 units, lead time 7 days, safety stock 30. Reorder point = 25×7+30 = 205 units.

Turnover alone ignores margin. Example: A turns 10× at 10% margin → GMROI 1.0; B turns 4× at 45% margin → GMROI 1.8. B generates more gross margin per rupee invested in inventory.

---

## Overstock vs understock
- Overstock: capital tied up, storage/insurance cost, markdowns, obsolescence or expiry.
- Understock: missed sales, poor customer experience, lost trust and possible competitor switching.
- Fast movers need frequent replenishment and safety stock; slow movers need cautious buying, smaller batches or clearance.

---

## Returns
- Return rate = units/orders returned ÷ units/orders sold × 100.
- Segment by reason: wrong size, not as described, damage, changed mind.
- Match intervention to cause: size guide/fit tool, better photos/descriptions, packaging/courier fix.
- Use a treatment/control comparison to determine whether the fix reduced returns.

---

## Payments and fraud
- Payment success rate = successful transactions ÷ attempted transactions × 100; compare by payment method/provider and failure reason.
- Fraud-risk scores support decision lanes: approve low risk, step-up verification/review medium risk, decline/manual review high risk. Balance fraud loss against false declines.

---

## 📝 Practice prompts

*Try answering these from memory before checking the model answers.*
- Identify order stages/players and data to diagnose payment or delivery failure.
- Explain one cost of excess slow stock and one cost of insufficient fast stock.
- Calculate turnover/GMROI/reorder point.
- Explain how return-reason data leads to a targeted operational fix.

---

## ⚠️ Common traps
- A high turnover can still be poor if margin is very low.
- Do not use total stock as the reorder point without lead-time demand and safety stock.
- Overall delivery time hides which stage is late; inspect stage-level SLA gaps.
- A high return rate needs reason-level diagnosis before selecting a fix.

---

## 🔁 Quick recall

*Answer first, then check the bold answers.*
1. COGS ₹50 lakh / average inventory ₹10 lakh: turnover? **5×.**
2. Turnover 4×, gross margin 45%: GMROI? **1.8.**
3. 90 successful / 100 attempted payments: success? **90%.**

---

## ✅ Model answers

1. **Moving average:** (100+110+95+105)/4=102.5 units. It smooths noise but may lag a changing trend.
2. **Seasonality:** One spike may be a promotion or one-off event. Require a repeating pattern across cycles and compare the same calendar period year over year.
3. **Attribution:** For a ₹400 order with four touches, first-click gives ₹400 to the first touch; last-click gives ₹400 to the final touch. These are allocation rules, not proof of causality.
4. **Cold start:** Collaborative filtering lacks history for new users/items. Content-based uses item attributes; hybrid combines attributes and interaction signals.
5. **Human oversight:** Monitor relevance, diversity, bias, feedback loops and business guardrails; use human review for high-impact decisions because models can fail as data/conditions change.

---

[← Previous: Week 10](../week-10/exam-notes.md) | [Course Home](../README.md) | [Next: Week 12 →](../week-12/exam-notes.md)
<!-- /exam-notes-nav -->
