<!-- exam-notes-nav -->
[← Previous: Week 01](../week-01/exam-notes.md) | [Course Home](../README.md) | [Next: Week 03 →](../week-03/exam-notes.md)

---

# Week 2 — Exploratory Analysis & Data Storytelling (Exam Notes)

---

## 🎯 What you must be able to do
- Explore a dataset before trusting its average.
- Detect and investigate outliers; distinguish errors from genuine unusual behaviour.
- Explain structured vs unstructured data and affinity analysis.
- Turn analysis into a decision-focused story and choose an appropriate chart.

---

## EDA sequence: R-S-C-R
1. **Range:** minimum, maximum, missing values, invalid values and duplicates.
2. **Shape:** distribution, skew, mean vs median, spread and outliers.
3. **Categories:** frequency/counts by product, city, channel, reason, etc.
4. **Relationships:** correlations, segments, co-purchases and time patterns.

### Five-number summary
Minimum, Q1, median, Q3, maximum. The median is often more representative than the mean when data is skewed by a few large orders.

### Outlier detection — IQR rule
- IQR = Q3 − Q1
- Lower fence = Q1 − 1.5 × IQR
- Upper fence = Q3 + 1.5 × IQR
- Values outside fences are **flagged for investigation**, not automatically deleted.

> 💡 **WORKED EXAMPLE** — Q1 = ₹600, Q3 = ₹1,500. IQR = ₹900. Upper fence = ₹1,500 + 1.5(₹900) = ₹2,850. A ₹50,000 order is unusual, but may be a genuine bulk order.

Z-score: **Z = (x − mean) / standard deviation**. It expresses distance from the mean in standard deviations; large absolute Z values merit investigation.

---

## Data types and analysis
- **Structured:** rows/columns such as orders, prices, quantities, dates; good for counts, sums and rates.
- **Unstructured:** reviews, chat, images, support comments; useful for understanding *why* a metric changed.
- Use both: structured data identifies the symptom; text/reviews often reveal the cause.

---

## Affinity analysis
Measures products bought together.
- Support(A,B) = transactions containing both A and B ÷ all transactions.
- Confidence(A→B) = transactions containing A and B ÷ transactions containing A.
- Lift(A→B) = Confidence(A→B) ÷ Support(B).
- Lift > 1: positive association; = 1: independent; < 1: negative association.
Check support as well: high confidence from very few transactions can be misleading.

---

## Anomaly vs error
An anomaly is unusual, not necessarily wrong. Check dates, test accounts, system releases, campaigns, weather/events and operational logs before removing records.

---

## Data storytelling: C-I-R
1. **Context:** what metric, period and business question?
2. **Insight:** what changed, where, and what evidence explains it?
3. **Recommendation:** what should the business do next, and how will success be measured?

Use a chart that answers the question: line = trend over time; bar = category comparison; histogram/box plot = distribution; scatter = relationship; funnel = sequential drop-off. Remove decoration that does not communicate data.

---

## 📝 Practice prompts

*Try answering these from memory before checking the model answers.*
- Explain why mean and median can tell different stories (a few high-value orders pull up mean).
- Given Q1/Q3, calculate IQR fences and explain why a flagged order should not be deleted automatically.
- Explain how review text complements return-rate data.
- Calculate lift and interpret whether products are meaningfully associated.
- Write a short manager-facing insight using context → insight → recommendation.

---

## ⚠️ Common traps
- Correlation does not prove causation.
- Outlier detection is not an automatic deletion rule.
- High co-purchase count alone does not prove affinity; compare against chance using lift.
- A chart without a baseline or time context can mislead.

---

## 🔁 Quick recall

*Answer first, then reveal/check the bold answers.*
1. Q1=10, Q3=30: IQR? **20; upper fence 60; lower fence −20.**
2. Lift 1.8 means? **A and B occur together 1.8× as often as expected by chance.**
3. What does a box plot show? **Median, quartiles, spread and potential outliers.**

---

## ✅ Model answers

1. **Mean vs median:** A few unusually large orders pull the mean upward, while the median is the middle order and is less affected by extremes. Report both when order values are skewed.
2. **IQR calculation:** IQR = Q3 − Q1. Lower fence = Q1 − 1.5×IQR; upper fence = Q3 + 1.5×IQR. A value outside the fences is a flag, not proof of an error; verify it against order details and business context before excluding it.
3. **Reviews plus return data:** Return rate shows how often products come back; review text explains why. If returns rise alongside “arrived damaged” comments, investigate packaging and courier handling rather than changing product sizing.
4. **Affinity example:** If 40 of 100 transactions contain A and 20 contain both A and B, confidence(A→B)=20/40=50%. If B appears in 25% of all transactions, lift=50%/25%=2. B is bought with A twice as often as its baseline prevalence suggests; also check support (20%) and sample size.
5. **Manager-facing story:** “Checkout conversion fell from 60% to 45% this week, mainly on mobile. Payment failures also increased. Prioritise a mobile payment-flow investigation and track mobile checkout conversion and payment success daily.”

---

[← Previous: Week 01](../week-01/exam-notes.md) | [Course Home](../README.md) | [Next: Week 03 →](../week-03/exam-notes.md)
<!-- /exam-notes-nav -->
