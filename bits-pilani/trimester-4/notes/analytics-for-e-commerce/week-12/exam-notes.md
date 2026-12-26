<!-- exam-notes-nav -->
[← Previous: Week 11](../week-11/exam-notes.md) | [Course Home](../README.md) | [Next: Week 13 →](../week-13/exam-notes.md)

---

# Week 12 — Forecasting, Attribution & Recommendations (Exam Notes)

---

## 🎯 What you must be able to do
- Calculate simple forecasts and evaluate forecast errors.
- Distinguish trend, seasonality and one-off anomalies.
- Explain first/last/linear/time-decay attribution.
- Explain recommender approaches, cold start and human oversight.

---

## Forecasting
A forecast is an estimate/range used for decisions (inventory, staffing, procurement, marketing), not a guaranteed exact number.
- **Naive forecast:** next period = latest actual.
- **Moving average:** next forecast = sum of last n actual values ÷ n.
- **Exponential smoothing:** new forecast = old forecast + α × (latest actual − old forecast), where 0<α<1. Higher α reacts faster to recent changes.
- **Absolute error = |actual − forecast|**
- **APE = |actual − forecast| ÷ actual × 100**
- **MAPE = average of APE values**
- **Bias:** average signed forecast error; reveals persistent over- or under-forecasting.
- **FVA:** checks whether a more complex forecast adds value over a simple baseline relative to its cost.

> 💡 **WORKED EXAMPLE** — last four weeks = 100, 110, 95, 105. Four-week moving average = 410/4 = 102.5 units.

---

## Seasonality
A repeating calendar pattern (e.g. January fitness demand, festive sales). Confirm with repeated cycles and compare same period last year (SPLY). One unusual spike may be an event/anomaly, not seasonality. Over-forecast causes excess stock/markdowns; under-forecast causes stock-outs/lost sales. Plan procurement, staffing, marketing and clearance backwards from peak date.

---

## Attribution
Attribution allocates conversion/revenue credit across touchpoints; weights sum to 100%.
- **First-click:** 100% to first touch (discovery).
- **Last-click:** 100% to final touch (conversion).
- **Linear:** equal credit to each touch.
- **Time-decay:** more credit to recent touches.
- **Algorithmic/data-driven:** uses observed paths/incrementality; needs enough reliable data.

For a ₹400 order with four touches, linear attribution gives ₹100 each. First-click gives ₹400 to first; last-click gives ₹400 to final.

---

## Recommendations and AI
- **Collaborative filtering:** recommends items liked/bought by similar users; struggles with new users/items (cold start).
- **Content-based:** recommends items similar in attributes to items a user liked; useful for new items with metadata.
- **Hybrid:** combines collaborative and content-based signals; weights can shift as interaction history grows.
- **Sparsity:** most user-item combinations are empty.
- **Human-in-the-loop:** human review for high-risk/high-impact recommendations or price decisions.
Monitor relevance, diversity, bias, feedback loops and business guardrails; models can fail when conditions change.

---

## 📝 Practice prompts

*Try answering these from memory before checking the model answers.*
- Calculate moving average and interpret a forecast.
- Explain why one year's spike is insufficient evidence of seasonality.
- Assign credit under first-click and last-click for a multi-touch journey.
- Explain cold start and how content-based/hybrid recommendation helps.
- State why humans and guardrails remain necessary.

---

## ⚠️ Common traps
- MAPE is magnitude of percentage error; bias gives direction.
- Seasonality repeats; a one-off event is not a seasonal pattern.
- Last-click attribution can undervalue awareness channels.
- A recommender predicts patterns; it does not understand customer intent or guarantee fairness.

---

## 🔁 Quick recall

*Answer first, then check the bold answers.*
1. Four-week average of 100, 110, 95, 105? **102.5.**
2. First-click credits which touch? **First/discovery touch.**
3. New item has no interactions: which approach helps? **Content-based (or hybrid with content signal).**

---

## ✅ Model answers

1. **Fragmented identity:** Separate app/web/store/support records can double-count people and split journeys, distorting unique-customer metrics, attribution and retention. Use permitted identity resolution with reliable identifiers.
2. **Data-driven steps:** Establish reliable validated data and shared metric definitions/owners first; then embed analysis in accountable decisions with follow-up. Advanced AI cannot fix poor foundations.
3. **North Star:** A measure of durable customer value, e.g. monthly active repeat customers. Drivers: activation, repeat purchase and retention; guardrails: margin, returns, complaints and privacy.
4. **Phone governance:** State purpose, use only as permitted, separate delivery from marketing, restrict access, mask for analysis and apply safeguards/retention/deletion rules.
5. **Cannibalisation:** App sales ₹1,00,000 less ₹70,000 shifted from web gives ₹30,000 incremental revenue. Cannibalisation=70,000/1,00,000=70%.

---

[← Previous: Week 11](../week-11/exam-notes.md) | [Course Home](../README.md) | [Next: Week 13 →](../week-13/exam-notes.md)
<!-- /exam-notes-nav -->
