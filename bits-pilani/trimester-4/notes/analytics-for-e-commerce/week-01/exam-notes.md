<!-- exam-notes-nav -->
[Course Home](../README.md) | [Next: Week 02 →](../week-02/exam-notes.md)

---

# Week 1 — E-Commerce Analytics Value Chain (Exam Notes)

---

## 🎯 What you must be able to do
- Distinguish D2C, marketplace and subscription models; explain who owns customer data and how that affects repeat marketing.
- Trace an order and a data event from creation to a management decision.
- Calculate CAC, churn, retention and MRR.
- Explain why cohort-level performance can reveal problems hidden by blended totals.

---

## 🧠 Core concepts
- **D2C:** brand sells through its own channel; usually owns first-party customer relationship and richer behavioural data.
- **Marketplace:** platform connects buyers and sellers; platform controls much of the customer relationship/data and charges commission or fees.
- **Subscription:** recurring payment; success depends on renewal and retention, not just first purchase.
- **Event:** recorded action (e.g. `product_view`, `add_to_cart`, `purchase`) with timestamp, user/session identity and relevant properties.
- **Session:** group of activity within a visit window. A user can have many sessions and devices.
- **Cohort:** customers grouped by a shared start event/time (e.g. customers acquired in January).

---

## 🧮 Formula bank
### Customer acquisition cost (CAC)

$$
\text{CAC}=\frac{\text{Marketing/acquisition spend}}{\text{New customers acquired}}
$$

### Churn rate

$$
\text{Churn Rate}=\frac{\text{Customers Lost During Period}}{\text{Customers at Start}}\times100\%
$$

### Retention rate

$$
\text{Retention Rate}=\frac{\text{Customers Remaining}}{\text{Customers at Start}}\times100\%
$$

$$
\text{Retention Rate}=100\%-\text{Churn Rate}
$$

### Monthly recurring revenue (MRR)

$$
\text{MRR}=\text{Active Subscribers}\times\text{Average Monthly Subscription Price}
$$

### Blended CAC

$$
\text{Blended CAC}=\frac{\text{Total Acquisition Spend Across Channels}}{\text{Total New Customers Across Channels}}
$$

> 💡 **WORKED EXAMPLE** — ₹50,000 spend brings 100 new customers. CAC = ₹50,000/100 = ₹500. If 150 of 1,000 subscribers cancel, churn = 15%, retention = 85%. At ₹999/month, 850 active subscribers produce MRR = ₹8,49,150.

---

## 🔄 Data-to-decision flow
1. **Create** — website/app generates an event.
2. **Collect** — SDK/tag or tracking layer captures and transmits it.
3. **Process** — validate, clean, deduplicate, join and store.
4. **Analyse** — query, segment, compare and interpret.
5. **Report/act** — dashboard or recommendation leads to a business decision.

> ⚙️ **DEBUG BACKWARDS** — when a dashboard is wrong, verify report/query → processed data → collection → event creation. Fix the first failing stage, not merely the chart.

---

## ✍️ Exam answer patterns
- **Order journey:** order placed → payment authorised → inventory reserved → pick/pack → courier hand-off/tracking → last-mile delivery. Name players (customer, store/OMS, payment gateway/bank, warehouse, courier).
- **Revenue models besides product sales:** seller commission, advertising/sponsored placement, subscription/membership, fulfilment/service fees.
- **Why cohort analysis?** New customers can mask older cohorts' churn. Compare each acquisition cohort over the same age/time window.
- **Tracking plan:** define event name, trigger, required properties, identity, timestamp, owner and validation rule before implementation.

---

## ⚠️ Common traps
- A marketplace sale is not necessarily a customer relationship owned by the brand.
- Do not equate users, sessions and events.
- Growing total subscribers/MRR can hide high churn in older cohorts.
- A broken upstream event cannot be fixed by changing a downstream dashboard.

---

## 🔁 Quick recall

*Answer first, then reveal/check the bold answers.*
1. ₹80,000 spend, 200 new customers: CAC? **₹400.**
2. 80 cancellations from 800 opening subscribers: churn? **10%; retention 90%.**
3. Name the five value-chain stages in order.
4. Why can blended churn be misleading? **It mixes cohorts of different ages and hides early churn.**

---

## ✅ Model answers

1. **Order journey:** An order moves from placement to payment authorisation, inventory reservation, picking/packing, courier hand-off and delivery. The customer interacts with the commerce platform; the OMS coordinates the order; the gateway/bank processes payment; the warehouse fulfils it; the courier delivers it.
2. **Revenue beyond product sales:** An e-commerce business can earn seller commissions, advertising/sponsored-placement fees, subscription or membership fees, and fulfilment/service fees.
3. **Why cohort analysis?** Blended totals combine customers at different lifecycle ages. A new-customer surge can hide poor retention among older customers. Compare cohorts at the same age (for example, Month 3 retention).
4. **Tracking plan:** For each event define its name, trigger, timestamp, user/session identity, required properties, source, owner and validation rule. Test that events fire once and required fields are populated before using them in reports.

---

[Course Home](../README.md) | [Next: Week 02 →](../week-02/exam-notes.md)
<!-- /exam-notes-nav -->
