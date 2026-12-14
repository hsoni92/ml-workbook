# Week 13: Analytics Strategy and Course Synthesis

## What you will learn
- Why unified customer identity underpins every omnichannel metric.
- How a North Star metric, supporting KPIs, and governance keep executives on one honest number.
- How India's DPDP Act shapes consent, collection, and personalisation design.
- How maturity stages, people-process-tech roadmaps, and adoption practices make analytics durable.

## Course arc in one line
**Simple idea:** Early modules sharpen lenses on one moment (conversion, lifecycle stage, SKU, forecast); this module asks how the whole organisation sustains trustworthy analytics over years.

**Analogy:** Learning to read instruments, then learning to run the control tower.

| Modules (theme) | Core habit |
| --- | --- |
| Funnel and conversion | Diagnose steps inside a journey |
| Lifecycle, cohort, CLV | Judge relationship quality over time |
| RFM, churn, uplift | Spend retention on persuadables |
| Operations and inventory | Quantify SLA and capital traps |
| Forecast and attribute | Bet on ranges; pick attribution lens |
| Week 13 | Identity, governance, privacy, maturity |

## Omnichannel and cross-channel truth
**Simple idea:** One person browsing on app and buying in store must be one profile, or every channel report double-counts or mis-credits.

**Analogy:** Two guest names in a hotel for the same traveler; occupancy looks higher than reality.

- Unified identity joins web accounts, POS, and mobile identifiers into continuous journeys.
- Cross-channel conversion: share of unique individuals who purchase on any channel.
- Cannibalisation: new touchpoint revenue that shifted existing demand instead of creating incremental demand (cosmetics pop-up case: strong store sales, flat citywide total).
- Holdout or control groups isolate incremental lift versus redistribution.

```mermaid
flowchart TB
  ID[Unified customer ID] --> J[Multi-touch journey]
  J --> CC[Cross-channel conversion]
  J --> CI[Cannibalisation index]
  J --> ATTR[Attribution with identity]
```

**Gotcha:** Celebrating single-channel sales without city-level or identity-merged totals rewards poaching your own online base.

## North Star metrics and governance
**Simple idea:** One outcome metric aligns the company; supporting KPIs and guardrails stop optimising a spike that kills repeat margin.

**Analogy:** A team chasing daily steps while ignoring knee injuries; the headline metric needs safety rails.

- North Star: primary long-term outcome (for example quality revenue, active retained buyers), not every weekly tactical number.
- Supporting KPIs split into leading (predictive) and lagging (confirming) indicators.
- Metric governance: single dictionary definition, named owners, automated validation, versioned formula changes, role-based approval.
- Without governance, marketing and finance both report "CAC" with different numerators and celebrate conflicting victories.

**Gotcha:** A discount-fuelled revenue record with flat repeat rate is a guardrail failure, not a North Star success.

## Privacy and personalisation
**Simple idea:** Specific consent per purpose lets you personalise within trust boundaries instead of bundling everything into one illegal checkbox.

**Analogy:** Asking to use your address for delivery versus for unrelated ads as separate yes/no choices.

- India's Digital Personal Data Protection Act (2023; rules and phased rollout through 2027) demands purpose limitation, granular consent, and accountability.
- Bundled mandatory marketing consent risks severe penalties and erodes trust.
- Technical patterns: consent checkpoints, minimisation, aggregation or noise for analytics while preserving cohort trends; customer preference centers increase transparency.
- Privacy and personalisation are complementary when architecture enforces boundaries.

## Maturity, roadmap, and adoption
**Simple idea:** Skipping reporting discipline to deploy ML yields shiny models on broken spreadsheets nobody acts on.

**Analogy:** Installing a jet cockpit in a cart with no driver training.

| Maturity theme | Capability |
| --- | --- |
| Foundational | Reliable reporting, clean definitions |
| Diagnostic | Segmentation, cohorts, operational KPIs |
| Predictive | Forecasts, risk scores, recommenders |
| Prescriptive | Decision workflows tied to actions |

- Roadmap balances three legs: people (skills, ownership), process (how insights become approvals and actions), technology (storage, pipelines, tools).
- Team structure: analysts embedded with stakeholders, clear decision rights, feedback loops after recommendations.
- Socialising analytics: present ranges and trade-offs (for example stock for 10% versus 18% uplift), log influenced decisions, review outcomes openly; trust compounds from small accurate wins.

**Gotcha:** A million-dollar platform without trained owners and governance produces zero operational value.

## Cross-course decision reminders
| If you see... | Remember from... |
| --- | --- |
| Revenue up, quality unclear | Week 9 cohorts |
| Growth up, retention unclear | Week 10 subtract new users |
| Biggest customer, thin profit | Week 10 cost-to-serve |
| Late deliveries | Week 11 SLA cascade |
| Gut-feel doubling orders | Week 12 forecast plus seasonality |
| Pop-up "success" | Week 13 identity plus cannibalisation |

## Structuring the analytics team
**Simple idea:** Insights die in inboxes when no role owns the decision that follows the chart.

- Blend central analytics standards with embedded analysts who speak the merchandising or logistics dialect.
- Define RACI-style clarity: who can approve metric definition changes, who signs off on experiments, who acts on alerts.
- Socialising analytics means trade-off memos leaders can approve, not slide decks without choices.

## Executive reporting governance (detail)
**Simple idea:** Version control on metric formulas prevents a definitional tweak from looking like a revenue miracle.

- Quarterly governance reviews retire obsolete KPIs and align dictionaries with new business lines.
- Automated anomaly checks before board packs reduce silent data pipeline breaks.

## Closing synthesis
Analytics for e-commerce is not a single model; it is a stack of disciplined questions: who is the customer over time, whether operations and inventory honor promises, which forward bets the data supports, and whether the organisation can define metrics once, protect privacy, and act on insight repeatedly. Week 13 turns individual skills into that operating system.


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-C-A-L-E** (Analytics Strategy & Course Synthesis)
- **S**ingle source of truth: **Omnichannel** stitching + **governed KPI dictionary** so finance and marketing never argue over definitions.
- **C**onsent & **privacy-by-design**: First-party data, **data minimization**, and transparent personalization build durable trust.
- **A**lign on a **North Star Metric**: One **value-exchange** metric (e.g., *Net Retained Margin*) paired with **guardrail** metrics.
- **L**evel up **maturity**: Move from *Descriptive → Diagnostic → Predictive → Prescriptive* via **automated anomaly checks** & quarterly reviews.
- **E**mbed the **analytics operating system**: Structure the team (centralized standards + embedded domain analysts) so insight drives **repeated action**.

### Catchy Acronyms & Visual Hooks

| Hook | Stands For | Quick Memory Rule |
| :--- | :--- | :--- |
| **D-D-P-P** | **D**escriptive → **D**iagnostic → **P**redictive → **P**rescriptive | *"What → Why → What's next → What to do"* — the 4-stage maturity ladder. |
| **NSM + G** | **N**orth **S**tar **M**etric + **G**uardrails | *"Speedometer + Brakes"* — never optimize growth without margin/churn guardrails. |
| **Hub & Spoke** | Central Governance + Embedded Analysts | *"One dictionary, many translators"* — balances consistency with speed. |
| **1P > 3P** | **First-Party** over Third-Party Data | *"Earned data beats rented data"* — resilient to cookie deprecation & privacy laws. |
