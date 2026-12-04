# Analytics for E-Commerce — Revision Mind Map

> Weeks 1–13: click to insight to action. Pair with weekly Feynman notes.

## Course arc

```mermaid
flowchart TD
    W1["W1 Value chain<br/>models, events"] --> W2["W2 EDA and stories"]
    W2 --> W3["W3 Dashboards and funnels"]
    W3 --> W4["W4 Data models and governance"]
    W4 --> W5["W5 Product and PDP KPIs"]
    W5 --> W6["W6 Merchandising"]
    W6 --> W7["W7 Journeys and leakage"]
    W7 --> W8["W8 CRO and testing"]
    W8 --> W9["W9 Lifecycle and CLV"]
    W9 --> W10["W10 RFM and retention"]
    W10 --> W11["W11 Ops and inventory"]
    W11 --> W12["W12 Forecast and attribution"]
    W12 --> W13["W13 Strategy and recap"]
```

| Week | Theme | One line |
| --- | --- | --- |
| 1 | Foundations | D2C vs marketplace, five-stage value chain, events/sessions |
| 2 | EDA | Tukey EDA, outliers, affinity, anomalies, data stories |
| 3 | Dashboards | Executive vs ops KPIs, funnels, cohort heatmaps |
| 4 | Data plumbing | Star schema, event schemas, quality, ONDC fragmentation |
| 5 | Product analytics | PDP views/bounce/ATC, engagement score, search intent |
| 6 | Merchandising | Placement CTR, cannibalisation, digital shelf, SPLY |
| 7 | Behavioral | Journeys, path clusters, leakage vs baseline |
| 8 | CRO | Friction/trust/relevance, cart abandon, ICE tests |
| 9 | Lifecycle / CLV | AARRR, cohorts, CLV/CAC, predictive CLV |
| 10 | Retention / RFM | RFMC segments, churn windows, profit not just revenue |
| 11 | Operations | SLA cascade, stock-outs, returns fraud lanes |
| 12 | Advanced | Demand forecast MAPE, multi-touch attribution, recommenders |
| 13 | Strategy | North Star, DPDP consent, maturity roadmap |

---

## Week 1 — Models and value chain

- **D2C:** own margin and data; **marketplace:** reach vs commission and blind buyer
- **Subscription:** MRR, churn, cohort payback
- **India:** inventory rules, dark stores, **ONDC**
- **Value chain:** collect → store → process → analyse → act (debug backward)
- **Events:** taxonomy, tracking plan, users/sessions/identity

## Week 2 — EDA

- Structured vs text; SQL aggregates vs “why” from reviews
- IQR outliers; affinity lift/support
- Anomaly thresholds and alert fatigue
- Story arc: context → insight → recommendation

## Week 3 — Dashboards

- Executive: few KPIs, daily; ops: minutes, alerts
- KPI trees; leading vs lagging
- Funnels with segment cuts; cohort tables

## Week 4 — Data models

- Facts/dimensions, star schema, entity joins
- Event schema + `schema_version`
- Quality: completeness, consistency, range; RBAC; dictionary
- Monolith vs headless commerce data

## Week 5–8 — Site and catalog

- **PDP:** bounce vs ATC; performance quadrants
- **Search:** zero/low/high conversion buckets
- **Merchandising:** holdout lift, hero vs long tail
- **Behavior:** stitch user_id journeys; leakage $\Delta$ from baseline
- **CRO:** diagnose → hypothesise → test; holdout recovery lift

## Week 9–12 — Customer and ops math

- **CLV** historic and predictive; **CLV/CAC**
- **RFM/RFMC**; category-specific churn windows
- **Inventory:** sell-through, reorder point, safety stock
- **Forecast:** MAPE, bias, FVA; seasonality vs spike
- **Attribution:** last-click illusion vs multi-touch
- **Recs:** collaborative, content-based, cold start

## Week 13 — Strategy

- Unified identity across channels; metric governance
- DPDP and granular consent
- People–process–technology maturity ladder

---

## Metric cheat sheet

| Metric | Meaning |
| --- | --- |
| CTR | Clicks / impressions |
| ATC rate | Add-to-cart / PDP views |
| Bounce | Single-page session exit |
| CVR | Orders / sessions (define numerator carefully) |
| AOV | Revenue / orders |
| Churn | Lost subscribers or customers / base |
| MAPE | Mean absolute % forecast error |
| CLV/CAC | Lifetime value vs acquisition cost (>3 often healthy) |

## When to use what

| Question | Tool |
| --- | --- |
| Which channel should we fund? | Blended CAC, CLV by channel |
| Where do users drop off? | Funnel + leakage vs baseline |
| Which SKU to promote? | PDP quadrant + search gaps |
| Will we stock out? | Forecast + reorder point |
| Did the campaign work? | Holdout / incrementality, not last click |
