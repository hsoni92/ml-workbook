<!-- exam-notes-nav -->
[← Previous: Week 06](../week-06/exam-notes.md) | [Course Home](../README.md) | [Next: Week 08 →](../week-08/exam-notes.md)

---

# Week 7 — Behavioral Analytics (Exam Notes)

---

## 🎯 What you must be able to do
- Reconstruct a customer's journey across sessions, channels and devices.
- Distinguish funnel analysis from path/flow analysis.
- Identify abnormal journey leakage and segment customers by behaviour.
- Explain attribution and real-time vs batch analysis.

---

## Journey concepts
- **Stage:** awareness → consideration → intent → purchase → post-purchase/loyalty.
- **Touchpoint:** one interaction (ad view, search, review, email, product page, store visit).
- **Journey map:** time-ordered events across sessions/channels for a customer identity.
- A session-only report can miss the full journey and over-credit the final visit. Identity resolution links activity across visits/devices where permitted.

---

## Funnel vs path analysis
- **Funnel:** predefined ordered steps; measures how many users progress and where they drop.
- **Path/flow:** actual sequences customers take; reveals loops, detours, backtracking and unexpected routes.
- A loop may indicate confusion, comparison shopping or deliberate research; inspect segments and outcomes before labelling it bad.

---

## Leakage diagnosis
1. Establish expected conversion/drop-off using historical baseline.
2. Compare actual with baseline for the same step, segment and time window.
3. Flag unusual changes (e.g. two-standard-deviation alert if taught in the course).
4. Segment by device, channel, geography, new/returning and customer type.
5. Inspect event logs, page errors, payment failures, reviews/support feedback.
6. Recommend a targeted fix and validate its impact.

---

## Behavioural segmentation
- Demographic segmentation describes who customers are.
- Behavioural segmentation describes what they do: frequency, recency, browsing, cart abandonment, category interest, price sensitivity and channel use.
- Batch analysis processes accumulated data periodically; real-time analysis reacts immediately to current events. Use real-time for fraud/stock alerts and batch for periodic cohort/retention reporting.

---

## Attribution
Attribution allocates conversion credit across touchpoints. First-click gives credit to discovery; last-click gives credit to the final touch; linear shares equally; time-decay gives more weight to recent touches. No single rule is perfect.

---

## 📝 Practice prompts

*Try answering these from memory before checking the model answers.*
- List stages/touchpoints from a scenario and explain why session-level reporting misses the story.
- Choose an intervention (delivery-date visibility, checkout simplification, relevant recommendation) and link it to trust, friction or relevance.
- Explain funnel vs path analysis and interpret loops.
- Suggest behavioural segments and a suitable action for each.

---

## ⚠️ Common traps
- One user can have multiple sessions; sessions are not customers.
- A path loop is a clue, not proof of confusion.
- Last click does not mean the last channel created all demand.
- Compare drop-off with a baseline; not every drop-off is abnormal.

---

## 🔁 Quick recall

*Answer first, then check the bold answers.*
1. Ad → review → cart → email → purchase: why is it multi-touch? **Several interactions contributed before purchase.**
2. Funnel vs flow? **Predefined steps vs actual paths.**
3. Give one behavioural segment: **cart abandoners / frequent buyers / dormant customers.**

---

## ✅ Model answers

1. **Journey and session limitation:** Map the sequence of touchpoints in time (for example, ad exposure → search/review → product page → cart → reminder email → purchase). Session reports split this into separate visits and can miss earlier influence or over-credit the final session. Link identities only where permitted.
2. **Choose an intervention:** If customers hesitate because delivery timing is unclear, show the delivery date on the product page; this reduces trust uncertainty and may prevent checkout abandonment. If the issue is excessive form effort, simplify checkout instead.
3. **Funnel vs path:** A funnel measures progress through predefined ordered steps; path analysis shows the actual routes taken. Repeated loops may mean confusion or normal comparison behaviour, so segment users and compare their eventual conversion before deciding.
4. **Behavioural segments/actions:** Send relevant replenishment or cross-sell messages to frequent buyers; offer help or a reminder to cart abandoners; use a personalised win-back or feedback request for dormant customers. Evaluate incremental response, not just opens or clicks.

---

[← Previous: Week 06](../week-06/exam-notes.md) | [Course Home](../README.md) | [Next: Week 08 →](../week-08/exam-notes.md)
<!-- /exam-notes-nav -->
