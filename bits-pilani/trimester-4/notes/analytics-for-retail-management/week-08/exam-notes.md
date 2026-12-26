<!-- exam-notes-nav -->
[← Previous: Week 07](../week-07/exam-notes.md) | [Course Home](../README.md) | [Next: Week 09 →](../week-09/exam-notes.md)

---

# Week 8 — Introduction to Retail Analytics (Exam Notes)

> **Exam lens:** start with a business question, choose relevant data, validate it, analyse at the right level and communicate a decision.

---

## 🎯 What you must be able to do
- Distinguish descriptive, diagnostic, predictive and prescriptive analytics.
- Explain transaction data, dimensions, sources, ETL and data quality.
- Select an Excel chart, pivot table or summary for a business question.
- Interpret evidence without confusing correlation with causation.

---

## 🧠 Core concepts

### Analytics value pipeline
Business question → data selection → extraction/integration → cleaning/validation → analysis → visualisation → decision/action → monitoring.

Four types — D-D-P-P:
- **Descriptive:** what happened?
- **Diagnostic:** why did it happen?
- **Predictive:** what is likely to happen?
- **Prescriptive:** what should we do?

Choose the depth to match the decision: operational (store/day/SKU), tactical (category/month/region) or strategic (multi-year/portfolio).

### Transaction record and five dimensions
A transaction is more useful when linked to:
1. Product/SKU and category.
2. Customer/loyalty identity (where permitted).
3. Store/channel/location.
4. Time/date.
5. Transaction/payment/promotion context.

Internal sources: POS, inventory, loyalty, returns, staff and service records. External: demographics, competitor activity, economic indicators, weather and local events. Join using reliable keys; more data is not automatically better.

### Data quality and governance
Check completeness, accuracy, consistency, validity, uniqueness and timeliness. ETL = extract, transform, load. Define ownership, data dictionary, access control and purpose limits. Apply role-based access (RBAC), minimise personal data and mask identifiers where possible.

### Excel and visualisation
| Question | Best visual |
|---|---|
| Compare categories/stores | Column/bar |
| Trend over time | Line |
| Parts of a whole (few categories) | Stacked column or pie |
| Relationship between two numeric variables | Scatter |
| Add a third variable | Bubble |
| Distribution of a numeric measure | Histogram |
| Prioritise biggest contributors | Pareto |
| Slice a large transaction table | Pivot table/chart |
| Compare measures with different scales | Combo chart with secondary axis where justified |

Pivot fields: rows/axis, columns/legend, values and filters. Slicers make filters interactive. A histogram groups numeric values into bins; a bar chart compares categories.

---

## 🧮 Formula bank

$$
\text{Percentage Change}=\frac{\text{New Value}-\text{Old Value}}{\text{Old Value}}\times100\%
$$

$$
\text{Category Share}=\frac{\text{Category Sales}}{\text{Total Sales}}\times100\%
$$

$$
\text{Data Freshness}=\frac{\text{Recently Validated Records}}{\text{Total Records}}\times100\%
$$

$$
\text{Row Share}=\frac{\text{Category Value}}{\text{Row Total}}\times100\%
$$

> 💡 **WORKED EXAMPLE** — category A sales ₹6,499 and category B ₹720; total ₹7,219. A share = 6,499/7,219 = 90.03%; B = 9.97%.

---

## 📝 Practice prompts

*Try each scenario from memory before checking the model answers.*
1. A store has high weekend footfall but falling receipts. Design an analytics investigation.
2. Choose a chart for store/category comparison, demand distribution and sales drivers.
3. Explain how data quality and source blind spots can lead to a wrong management decision.

---

## ✅ Model answers

1. **Investigation:** define the question (why receipts fall despite traffic); align POS, footfall, staffing, stockout, conversion and basket data by store/time; validate timestamps and coverage; segment by hour/category/payment; identify whether entry-to-purchase conversion or basket value changed; recommend a targeted test and monitor.
2. **Charts:** bar/column for categories; line for time trends; histogram for distribution; scatter for numeric relationships; Pareto for top contributors; pivot table for multi-dimensional drill-down. State what comparison the visual enables.
3. **Quality:** missing POS records, duplicate transactions, wrong SKU mapping or delayed inventory updates distort metrics. Validate completeness, consistency, uniqueness and timeliness; reconcile against source totals and document limitations before acting.

---

## ⚠️ Common traps
- Start with the decision question, not the chart or software.
- Correlation is not causation.
- A dashboard cannot repair incorrect source data.
- Do not use a pie chart for many categories or a histogram for category labels.

---

## 🔁 Quick recall

*Cover the answers and retrieve the key idea or formula first.*
- D-D-P-P = descriptive, diagnostic, predictive, prescriptive.
- ETL = extract, transform, load.
- Match chart to question; pivot to summarise and drill down.

---

[← Previous: Week 07](../week-07/exam-notes.md) | [Course Home](../README.md) | [Next: Week 09 →](../week-09/exam-notes.md)
<!-- /exam-notes-nav -->
