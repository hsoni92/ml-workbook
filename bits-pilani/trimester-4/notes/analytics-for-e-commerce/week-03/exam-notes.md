<!-- exam-notes-nav -->
[← Previous: Week 02](../week-02/exam-notes.md) | [Course Home](../README.md) | [Next: Week 04 →](../week-04/exam-notes.md)

---

# Week 3 — Dashboards, KPIs & Funnels (Exam Notes)

---

## 🎯 What you must be able to do
- Select metrics for a business decision and distinguish executive from operational dashboards.
- Decompose revenue into drivers.
- Calculate funnel conversion and identify the biggest leakage.
- Interpret cohort retention tables/heatmaps.

---

## 🧮 Formula bank
- **Revenue = Traffic × Conversion Rate × Average Order Value (AOV)**
- **AOV = Revenue ÷ Number of Orders**
- **Conversion rate = Conversions ÷ eligible visitors/users × 100**
- **Step conversion (n→n+1) = users at next step ÷ users at current step × 100**
- **Step drop-off = 100% − step conversion**
- **Cohort retention at age t = active customers from original cohort at t ÷ original cohort size × 100**

> 💡 **WORKED EXAMPLE** — 100,000 visitors × 2% conversion × ₹500 AOV = ₹10,00,000 revenue. If conversion falls to 1.8%, revenue becomes ₹9,00,000 (assuming traffic and AOV stay constant).

---

## Dashboard types
| Executive dashboard | Operational dashboard |
|---|---|
| Strategic health and outcomes | Immediate process performance |
| 5–8 high-level KPIs + North Star | Detailed metrics by store/rider/queue |
| Daily/weekly/monthly | Near real-time |
| Trends, targets, comparisons | Alerts, thresholds, SLA exceptions |
| CEO/leadership | Operations manager/team |

A KPI must connect to a goal, have a clear definition, owner, baseline/target and refresh cadence. A North Star metric represents sustained customer value, not a vanity count.

---

## KPI tree
Start with outcome (revenue), then decompose into drivers:
- Traffic × conversion × AOV (and repeat purchase where relevant).
- If revenue falls, identify which factor changed before recommending action.
- Leading indicators predict outcomes (searches, add-to-cart, complaints); lagging indicators confirm outcomes (revenue, churn, profit).

---

## Funnel diagnosis
Typical steps: visit → product view → add to cart → checkout → payment → order.
1. Count unique users at each step over the same period.
2. Calculate step-to-step conversion and drop-off.
3. Segment by device, channel, geography, new/returning customer.
4. Find the largest *actionable* loss, investigate its cause, then test a fix.

> 💡 **WORKED EXAMPLE** — 10,000 product views → 2,000 carts → 1,000 checkouts → 800 orders. Step conversion: 20%, 50%, 80%. Biggest drop is product view → cart (80% drop-off).

---

## Cohort heatmap
Rows = acquisition/signup cohort; columns = age since acquisition (Month 0, Month 1...). Each cell = retention for that cohort at that age. Compare the same cohort age, not different calendar months.

---

## 📝 Practice prompts

*Try answering these from memory before checking the model answers.*
- Interpret a dashboard with current vs previous week and targets. State direction, magnitude, likely concern and next diagnostic breakdown.
- Recommend two dashboard improvements: trend/baseline and segmentation/reason breakdown are strong answers.
- Given funnel counts, calculate conversion and identify bottleneck.
- Explain leading vs lagging metrics and executive vs operational dashboard.

---

## ⚠️ Common traps
- Do not compare raw counts across steps; calculate step conversion.
- Do not mix users and sessions in a funnel.
- A dashboard number without baseline, target or trend has weak meaning.
- The largest numerical drop may be expected; investigate the largest *unexpected/actionable* drop.

---

## 🔁 Quick recall

*Answer first, then reveal/check the bold answers.*
1. Revenue ₹6 lakh from 1,200 orders: AOV? **₹500.**
2. 300 of 1,000 visitors add to cart: rate? **30%.**
3. Cohort starts with 500; 125 active in Month 3: retention? **25%.**

---

## ✅ Model answers

1. **Dashboard interpretation:** State the metric, period and target; quantify the change versus the previous period; identify whether it is above/below target; then recommend a breakdown (device, channel, geography or customer type) to locate the cause. Do not claim a cause from the dashboard alone.
2. **Dashboard improvements:** Add a time trend with previous-period baseline and target, and add actionable segmentation or reason-level breakdowns. Show metric definitions and owners so users interpret figures consistently.
3. **Funnel calculation:** For 10,000 product views, 2,000 carts, 1,000 checkouts and 800 orders, step conversion is 20%, 50% and 80%; corresponding drop-off is 80%, 50% and 20%. The largest leakage is product view to cart.
4. **Leading/lagging and dashboard types:** Searches, add-to-cart and complaints are leading signals; revenue and churn are lagging outcomes. Executive dashboards summarise strategic KPIs and trends; operational dashboards show detailed, near-real-time process metrics and exceptions.

---

[← Previous: Week 02](../week-02/exam-notes.md) | [Course Home](../README.md) | [Next: Week 04 →](../week-04/exam-notes.md)
<!-- /exam-notes-nav -->
