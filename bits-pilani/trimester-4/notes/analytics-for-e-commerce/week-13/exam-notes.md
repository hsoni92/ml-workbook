<!-- exam-notes-nav -->
[← Previous: Week 12](../week-12/exam-notes.md) | [Course Home](../README.md)

---

# Week 13 — Analytics Strategy & Course Synthesis (Exam Notes)

---

## 🎯 What you must be able to do
- Explain identity resolution and omnichannel analytics.
- Define a North Star metric and governed KPI dictionary.
- Explain data privacy, consent and organisational maturity.
- Recommend an operating model that makes analytics adopted and actionable.

---

## One customer, one identity
**Data fragmentation** occurs when app, website, store, support and marketing systems hold separate records for the same person. **Identity resolution** links records using reliable identifiers and permitted matching rules. It enables cross-channel journeys, deduplication, attribution and personalisation. Use deterministic identifiers when available; probabilistic matches should carry confidence and privacy controls.

---

## Cross-channel metrics
- Cross-channel conversion = unique customers purchasing ÷ unique customers visiting any channel × 100.
- Assisted conversions: purchases where a channel appeared in the journey, even if it did not close the sale.
- Cannibalisation rate = (headline channel sales − incremental revenue) ÷ headline channel sales × 100.
- Incrementality should be tested using randomised holdout/control groups where feasible.

> 💡 **WORKED EXAMPLE** — app sales ₹1,00,000; ₹70,000 merely shifted from existing web purchases. Incremental revenue = ₹30,000. Cannibalisation = ₹70,000/₹1,00,000 = 70%.

---

## North Star and metric governance
- **North Star metric:** one measure that best represents durable customer value (e.g. monthly active repeat customers), supported by driver KPIs and guardrails.
- **Metric dictionary:** canonical name, business definition, formula, source, owner, refresh cadence and version.
- Version definitions; validate pipelines; assign data owners; ensure every team uses the same calculation.
- Guardrails prevent optimisation of one metric at the expense of margin, returns, privacy or customer experience.

---

## Privacy and DPDP principles
For customer phone numbers: communicate a clear purpose, obtain valid consent where required, use data only for the stated purpose, minimise collection, provide withdrawal/rights mechanisms, protect it with reasonable safeguards and restrict access. Delivery consent does not automatically authorise marketing use. Mask personal identifiers for analysis when possible. Follow applicable law and current organisational/legal requirements.

---

## Analytics maturity and operating model
A common maturity progression:
1. Descriptive — what happened?
2. Diagnostic — why did it happen?
3. Predictive — what may happen?
4. Prescriptive — what should we do?

Build foundations before advanced models: reliable data → shared definitions/governance → skilled people/process → predictive/automated decisions. A hub-and-spoke/hybrid team can centralise standards and platforms while embedding analysts near business decisions. Adoption requires trust, clear narratives, decision ownership and follow-up.

---

## 📝 Practice prompts

*Try answering these from memory before checking the model answers.*
- Explain how fragmented customer records harm cross-channel measurement.
- Recommend two steps to become data-driven; shared identity/metric definitions should precede advanced dashboards.
- Define North Star and give supporting KPIs/guardrails.
- Explain phone-number consent, purpose limitation and access control.
- Calculate cannibalisation and incremental revenue.

---

## ⚠️ Common traps
- A warehouse alone does not resolve identity or inconsistent definitions.
- Revenue growth can hide discount-driven or cannibalised sales.
- Advanced AI cannot compensate for poor data quality and weak process.
- A metric without an owner, formula and version can mean different things to different teams.

---

## 🔁 Quick recall

*Answer first, then check the bold answers.*
1. App sales ₹2 lakh, ₹50,000 shifted from web: incremental revenue? **₹1.5 lakh; cannibalisation 25%.**
2. Name four maturity stages. **Descriptive, diagnostic, predictive, prescriptive.**
3. What belongs in a metric dictionary? **Definition, formula, source, owner, cadence and version.**

---

## ✅ Model answers

1. **Fragmented identity:** Separate app/web/store/support records can double-count people and split journeys, distorting unique-customer metrics, attribution and retention. Use permitted identity resolution with reliable identifiers.
2. **Data-driven steps:** Establish reliable validated data and shared metric definitions/owners first; then embed analysis in accountable decisions with follow-up. Advanced AI cannot fix poor foundations.
3. **North Star:** A measure of durable customer value, e.g. monthly active repeat customers. Drivers: activation, repeat purchase and retention; guardrails: margin, returns, complaints and privacy.
4. **Phone governance:** State purpose, use only as permitted, separate delivery from marketing, restrict access, mask for analysis and apply safeguards/retention/deletion rules.
5. **Cannibalisation:** App sales ₹1,00,000 less ₹70,000 shifted from web gives ₹30,000 incremental revenue. Cannibalisation=70,000/1,00,000=70%.

---

[← Previous: Week 12](../week-12/exam-notes.md) | [Course Home](../README.md)
<!-- /exam-notes-nav -->
