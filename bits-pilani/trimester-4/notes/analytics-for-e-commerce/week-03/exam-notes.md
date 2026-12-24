# Week 3 — Dashboards, KPIs & Funnels (Exam Notes)

## What you must be able to do
- Select metrics for a business decision and distinguish executive from operational dashboards.
- Decompose revenue into drivers.
- Calculate funnel conversion and identify the biggest leakage.
- Interpret cohort retention tables/heatmaps.

## Essential formulas
- **Revenue = Traffic × Conversion Rate × Average Order Value (AOV)**
- **AOV = Revenue ÷ Number of Orders**
- **Conversion rate = Conversions ÷ eligible visitors/users × 100**
- **Step conversion (n→n+1) = users at next step ÷ users at current step × 100**
- **Step drop-off = 100% − step conversion**
- **Cohort retention at age t = active customers from original cohort at t ÷ original cohort size × 100**

**Example:** 100,000 visitors × 2% conversion × ₹500 AOV = ₹10,00,000 revenue. If conversion falls to 1.8%, revenue becomes ₹9,00,000 (assuming traffic and AOV stay constant).

## Dashboard types
| Executive dashboard | Operational dashboard |
|---|---|
| Strategic health and outcomes | Immediate process performance |
| 5–8 high-level KPIs + North Star | Detailed metrics by store/rider/queue |
| Daily/weekly/monthly | Near real-time |
| Trends, targets, comparisons | Alerts, thresholds, SLA exceptions |
| CEO/leadership | Operations manager/team |

A KPI must connect to a goal, have a clear definition, owner, baseline/target and refresh cadence. A North Star metric represents sustained customer value, not a vanity count.

## KPI tree
Start with outcome (revenue), then decompose into drivers:
- Traffic × conversion × AOV (and repeat purchase where relevant).
- If revenue falls, identify which factor changed before recommending action.
- Leading indicators predict outcomes (searches, add-to-cart, complaints); lagging indicators confirm outcomes (revenue, churn, profit).

## Funnel diagnosis
Typical steps: visit → product view → add to cart → checkout → payment → order.
1. Count unique users at each step over the same period.
2. Calculate step-to-step conversion and drop-off.
3. Segment by device, channel, geography, new/returning customer.
4. Find the largest *actionable* loss, investigate its cause, then test a fix.

**Example:** 10,000 product views → 2,000 carts → 1,000 checkouts → 800 orders. Step conversion: 20%, 50%, 80%. Biggest drop is product view → cart (80% drop-off).

## Cohort heatmap
Rows = acquisition/signup cohort; columns = age since acquisition (Month 0, Month 1...). Each cell = retention for that cohort at that age. Compare the same cohort age, not different calendar months.

## Exam-style prompts
- Interpret a dashboard with current vs previous week and targets. State direction, magnitude, likely concern and next diagnostic breakdown.
- Recommend two dashboard improvements: trend/baseline and segmentation/reason breakdown are strong answers.
- Given funnel counts, calculate conversion and identify bottleneck.
- Explain leading vs lagging metrics and executive vs operational dashboard.

## Common traps
- Do not compare raw counts across steps; calculate step conversion.
- Do not mix users and sessions in a funnel.
- A dashboard number without baseline, target or trend has weak meaning.
- The largest numerical drop may be expected; investigate the largest *unexpected/actionable* drop.

## Quick self-test
1. Revenue ₹6 lakh from 1,200 orders: AOV? **₹500.**
2. 300 of 1,000 visitors add to cart: rate? **30%.**
3. Cohort starts with 500; 125 active in Month 3: retention? **25%.**