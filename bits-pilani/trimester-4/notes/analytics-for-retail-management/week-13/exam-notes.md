<!-- exam-notes-nav -->
[← Previous: Week 12](../week-12/exam-notes.md) | [Course Home](../README.md)

---

# Week 13 — Retail Valuation (Exam Notes)

> **Exam lens:** convert operating and customer economics into future cash flows, discount them, then allocate acquisition/retention spending where marginal value is highest.

---

## 🎯 What you must be able to do
- Explain why enterprise value depends on future cash, not revenue or accounting profit alone.
- Explain inventory/working-capital effects on cash flow.
- Project customer counts and customer-generated cash flows.
- Explain discounting, loyalty sensitivity and marketing-spend optimisation.

---

## 🧠 Core concepts

### Profit is not cash
A retailer can report profit while cash is tied up in inventory, receivables or expansion. Working capital absorbs cash; faster inventory turnover can release it, but understocking can harm availability and sales.

A simplified operating cash-flow bridge:

$$
Cash\ Flow \approx After\text{-}tax\ Profit + Depreciation - Increase\ in\ Working\ Capital
$$

Use the exact free-cash-flow definition supplied in the question; this simplified expression omits other possible investment/capital-expenditure items.

### Customer base dynamics

$$
Ending\ Customers = Beginning\ Customers + New\ Customers - Lost\ Customers
$$

If loyalty rate is r:

$$
\text{Lost Customers}=\text{Beginning Customers}\times(1-r)
$$

$$
\text{Retention Rate}=\frac{\text{Customers Remaining}}{\text{Customers at Start}}\times100\%
$$

$$
\text{Churn Rate}=\frac{\text{Customers Lost}}{\text{Customers at Start}}\times100\%=100\%-\text{Retention Rate}
$$

Customer growth alone is not enough: combine customer counts with revenue/contribution per customer, service cost, acquisition cost and retention.

### Discounted value
Future cash is worth less today:

$$
$$

$$
PV_t=\frac{\text{Cash Flow}_t}{(1+d)^t}
$$

$$
\qquad
$$

$$
NPV=\sum_{t=1}^{T}\frac{\text{Cash Flow}_t}{(1+d)^t}-\text{Initial Investment}
$$

$$
$$

Higher discount rate reduces present value, all else equal. Use the stated rate and timing.

### Loyalty and enterprise value
Higher loyalty can reduce replacement acquisition spend and increase future customer-generated cash flows. The effect compounds over time, but retention programmes also cost money. Compare incremental NPV with programme cost rather than assuming every retention initiative pays back.

### Acquisition vs retention allocation
Spending should be allocated until the marginal value of the next unit of acquisition spend equals the marginal value of the next unit of retention spend (subject to capacity, risk and strategic constraints). Response curves often show diminishing returns and a ceiling; maximum budget spend is rarely the optimum.

---

## 🧮 Worked calculation

A retailer starts with 10,000 customers, acquires 2,000 and retains 90% of the opening base:
- Lost = 10,000×10% = 1,000.
- Ending customers = 10,000+2,000−1,000 = 11,000.

If year-1 cash flow is ₹10 lakh and discount rate is 10%, year-1 PV = 10/1.10 = ₹9.09 lakh.

---

## 📝 Practice prompts

*Try each scenario from memory before checking the model answers.*
1. Explain why two retailers with the same revenue can have different valuations.
2. Project ending customers using acquisition and loyalty.
3. Calculate present value/NPV from future cash flows.
4. Explain why higher loyalty can create more enterprise value.
5. Explain how to split spend between customer acquisition and retention.

---

## ✅ Model answers

1. **Different valuations:** inventory intensity, working-capital needs, margins, cash conversion, growth and customer loyalty differ. A retailer that converts profit into cash with less capital tied up can be worth more even at the same revenue.
2. **Customer projection:** calculate lost customers from opening base × churn; add new customers to the survivors. Keep the denominator clear: churn applies to the opening cohort unless stated otherwise.
3. **PV/NPV:** discount each period's cash flow by (1+d)^t, sum present values and subtract initial investment. State period and currency; do not compare undiscounted totals.
4. **Loyalty:** retention preserves future contribution and reduces the need to replace lost customers through acquisition. Model the added cash flows and subtract retention-programme cost; higher loyalty is valuable only if economically achieved.
5. **Spend allocation:** estimate acquisition and retention response curves, calculate marginal contribution/NPV for the next unit of spend, and shift budget toward the higher marginal return until returns are balanced or a constraint binds.

---

## ⚠️ Common traps
- Revenue and accounting profit are not cash flow.
- Inventory growth can consume cash even when sales rise.
- Discount future cash flows; do not add them at face value.
- Customer base projection must separate opening customers, churn and new customers.
- More spend is not always better; consider marginal return and programme cost.

---

## 🔁 Quick recall

*Cover the answers and retrieve the key idea or formula first.*
- Ending base = beginning + new − lost.
- Cash flow bridge = after-tax profit + depreciation − increase in working capital (simplified).
- PV = CF/(1+d)^t; NPV = sum of PVs − initial investment.
- Allocate spend by marginal return.

---

[← Previous: Week 12](../week-12/exam-notes.md) | [Course Home](../README.md)
<!-- /exam-notes-nav -->
