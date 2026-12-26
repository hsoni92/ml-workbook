<!-- exam-notes-nav -->
[← Previous: Week 03](../week-03/exam-notes.md) | [Course Home](../README.md) | [Next: Week 05 →](../week-05/exam-notes.md)

---

# Week 4 — Data Modeling & Governance (Exam Notes)

---

## 🎯 What you must be able to do
- Assign measures and descriptive attributes to fact/dimension tables.
- Explain star schema, keys and event schemas.
- Identify data-quality failures and propose safe fixes.
- Explain access control, consent and platform implications.

---

## Data warehouse model
- **Fact table:** one row per defined business event/grain; contains measurable values (order amount, quantity, discount) and foreign keys.
- **Dimension table:** descriptive context used to filter/group facts (customer city, product category, date attributes).
- **Star schema:** central fact table joins directly to dimensions; simple, efficient analytical queries.
- **Primary key:** uniquely identifies a row. **Foreign key:** references another table's key. **Surrogate key:** generated stable ID; **natural key:** real-world identifier such as SKU.
- Always state the **grain** (what one fact row represents) before designing a fact table.

**Sample-paper classification:** order amount → fact; quantity → fact; customer city → customer dimension; product category → product dimension; order date → date dimension (fact stores date key).

---

## Event schema
A useful event record includes event name, timestamp, user/customer or anonymous ID, session ID, event properties (product, quantity, value, currency), source/device and schema version. Event names and required properties belong in a tracking plan and schema registry.

---

## Data quality: C-C-R
A record passes only if it meets:
- **Completeness:** required values present.
- **Consistency:** same format/meaning across records (case, date format, duplicate IDs).
- **Range/validity:** values within allowed limits (quantity not negative, valid status).

Fix examples:
- Pune/pune/PUNE → standardise and map to master city list.
- Duplicate order number → investigate transaction identity; deduplicate only confirmed duplicate records.
- Mixed date formats → parse correctly and store one canonical format (e.g. YYYY-MM-DD).
- Missing phone → retain valid order; mark unknown and address collection issue. Do not delete an entire row if only one field is missing.

---

## Governance and privacy
- **RBAC:** role-based access; grant minimum access needed.
- Data dictionary: agreed field/metric meaning, type, owner and allowed values.
- Consent and purpose limitation: use personal data only for the purpose communicated; separate delivery from marketing consent.
- Minimise collection, protect data, define retention/deletion and audit access.
- Do not expose phone/email to analysts who do not need identifiable values; mask where possible.

---

## Platform concepts
- Monolithic/managed platform: faster launch, less customisation.
- Headless: custom front end connected to back-end commerce services through APIs; more flexibility and engineering responsibility.
- ONDC: open network protocol enabling buyer and seller apps to interoperate; it is not one central marketplace.

---

## 📝 Practice prompts

*Try answering these from memory before checking the model answers.*
- Classify fields into fact vs dimension and justify based on measure vs description.
- For each data-quality issue: explain analytical impact + correction + why blanket deletion is unsafe.
- Give a phone-number governance rule (purpose, consent, access, masking).
- Explain why schema versioning and validation prevent silent corruption.

---

## ⚠️ Common traps
- Fact table stores measures and keys, not every descriptive label.
- A foreign key does not guarantee a valid join; check referential integrity.
- Missing one attribute does not make the whole order invalid.
- Data governance is not just security; it includes definitions, quality, ownership and permitted use.

---

## 🔁 Quick recall

*Answer first, then reveal/check the bold answers.*
1. Product category belongs where? **Product dimension.**
2. Order amount? **Fact table measure.**
3. Name three quality checks. **Completeness, consistency, range/validity.**

---

## ✅ Model answers

1. **Fact vs dimension:** Order amount and quantity are measurable facts. Customer city and product category are descriptive dimensions. Order date is usually represented by a date key in the fact table and descriptive calendar attributes in the date dimension. State the fact-table grain before classifying fields.
2. **Data-quality issue response:** Standardise Pune/pune/PUNE to a canonical city value; investigate duplicate order IDs before deduplicating; parse mixed date formats into one canonical date; retain an otherwise valid order with a missing phone and mark the field unknown. Explain the impact on grouping, counts or joins, and avoid deleting whole records unnecessarily.
3. **Phone-number governance:** Collect/use a phone number only for a stated, permitted purpose; separate delivery communication from marketing use; restrict access by role, mask it for analysis and apply retention/deletion rules. Honour applicable consent and privacy requirements.
4. **Schema versioning:** Versioned event schemas make changes explicit. Validation catches missing or wrongly typed fields before they silently corrupt downstream tables, metrics and dashboards.

---

[← Previous: Week 03](../week-03/exam-notes.md) | [Course Home](../README.md) | [Next: Week 05 →](../week-05/exam-notes.md)
<!-- /exam-notes-nav -->
