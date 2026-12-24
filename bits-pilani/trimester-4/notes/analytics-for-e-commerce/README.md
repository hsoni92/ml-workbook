# Analytics for E-Commerce

Crisp Feynman-style notes per teaching week, built from official class notes
and video transcript PDFs.

**Revision:** [Mind map](mind-map.md).

**Exam preparation:** [Comprehensive Test: Sample Paper 1](sample-paper-official.md).

**Sources:** [transcriptions/raw/](transcriptions/raw/) (weekly transcript PDFs
and `ECOM_WeekN` / `Ecommerce Week N` class-note PDFs). Organized output:
[transcriptions/week-NN/](transcriptions/).

Regenerate transcriptions and formatted class notes:

```bash
python3 scripts/organize-ecommerce-transcription-raw.py
```

Reformat class notes only:

```bash
PYTHONPATH=scripts python3 scripts/ecom_class_notes_md.py
```

## How the course flows

The course follows one idea: turn a customer's click into a decision that earns money. Weeks 1 to 4 build the base: who owns the data, how a tap becomes a number, how to explore and present it, and how to model and govern it so it can be trusted. Weeks 5 to 8 apply that data to the store itself: a product page, the merchandising around it, the paths shoppers take, and tested fixes for the leaks found. Weeks 9 and 10 move from the visit to the customer over time: what a customer is worth, who stays, and who is worth keeping. Weeks 11 and 12 cover the business behind the order (fulfilment, stock, returns, payments) and then look ahead (forecasting, marketing credit, recommendations). Week 13 asks how an organisation runs all of this together with one customer identity, agreed metrics and consent. Each note opens by saying what the previous week left open, so reading in order works best; the [mind map](mind-map.md) gives the same story on one page.

## Weekly notes

| Week | Note |
| --- | --- |
| 1 | [E-Commerce Analytics Value Chain](week-01/01-e-commerce-analytics-value-chain-notes.md) |
| 2 | [Exploratory Analysis and Data Storytelling](week-02/01-exploratory-analysis-and-data-storytelling-notes.md) |
| 3 | [Dashboards, KPIs and Funnels](week-03/01-dashboards-kpis-and-funnels-notes.md) |
| 4 | [Data Modeling and Governance](week-04/01-data-modeling-and-governance-notes.md) |
| 5 | [Product Detail Page Analytics](week-05/01-product-detail-page-analytics-notes.md) |
| 6 | [Merchandising Analytics](week-06/01-merchandising-analytics-notes.md) |
| 7 | [Behavioral Analytics](week-07/01-behavioral-analytics-notes.md) |
| 8 | [Conversion Rate Optimization](week-08/01-conversion-rate-optimization-notes.md) |
| 9 | [Customer Lifecycle and CLV](week-09/01-customer-lifecycle-and-clv-notes.md) |
| 10 | [Retention, RFM and Profitability](week-10/01-retention-rfm-profitability-notes.md) |
| 11 | [Operations, Fulfillment and Inventory](week-11/01-operations-fulfillment-inventory-notes.md) |
| 12 | [Forecasting, Attribution and Recommendations](week-12/01-forecasting-attribution-recommendations-notes.md) |
| 13 | [Analytics Strategy and Course Recap](week-13/01-analytics-strategy-course-recap-notes.md) |
