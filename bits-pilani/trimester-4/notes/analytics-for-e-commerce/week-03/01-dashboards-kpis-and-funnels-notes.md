# Week 3: Dashboards, KPIs, and Funnels

## Where this fits

Week 1 covered how data is created and collected. Week 2 covered how to check it, explore it and present a finding. This week turns those habits into standing reports: the screens a business looks at every day. The central question is **how do you build reports that tell the right person, at the right speed, what is wrong and where to look?** A dashboard that holds every number answers nothing; one that is designed around a decision does. Week 4 then looks at how the data underneath is modelled and governed, which every dashboard in this note depends on.

The thread is **a mid-sized online retailer asking "are we healthy, and if not, where is the problem?"** at three zoom levels. A wide view (executive and operational dashboards, Part 1). A cause view (KPI trees and leading indicators, Part 2). A close view of where customers leave (funnels, Part 3) and how long they stay (cohorts, Part 4). Part 5 closes by making all of it readable in seconds.

## What you will learn

- Choose between an executive and an operational dashboard, and set the metric count and refresh rate for each.
- Break revenue into a KPI tree and use it to find which driver moved.
- Separate leading from lagging indicators and use the gap as an action window.
- Build a conversion funnel, compute step-to-step rates and find the bottleneck, then segment it to see failures a blended number hides.
- Read a cohort retention table and heatmap in the correct directions.
- Apply size, colour, position and whitespace to a dashboard and check it with a three-second test.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| KPI (key performance indicator) | A metric chosen because it tracks progress on a goal | Conversion rate |
| Dashboard | A single screen of metrics for a specific viewer and decision | CEO's Monday screen |
| North-Star metric | The one metric that best reflects long-term customer value | Repeat-purchase rate |
| SLA (service level agreement) | A promised service standard | Delivery within 10 minutes |
| AOV (average order value) | Revenue divided by number of orders | \$50 |
| CR (conversion rate) | Share of visitors who buy | 2 per cent |
| Leading / lagging indicator | A metric that moves early and predicts / one that confirms an outcome later | Support tickets / churn |
| Funnel | The ordered steps from first visit to purchase, with the users left at each step | Open, view, cart, checkout, order |
| Bottleneck | The step that loses the most users | View to cart at 27 per cent |
| Cohort | Customers sharing a start event in the same period | Everyone who signed up in January |
| Heatmap | A table where cell colour shows the value | Dark = higher retention |

## Part 1: Two dashboards for two decisions

### The executive dashboard

A chief executive has 90 seconds before a leadership meeting. She wants to know if the business is healthy. She could scan 47 metrics across 12 spreadsheet pages, or five numbers on one screen. A dashboard exists to protect attention and speed up decisions, not to store data.

Three rules follow.

**Five to eight metrics.** Working memory holds only about 5 to 9 items at once, and past that, understanding breaks down. Designing for leadership means deliberately giving up complete coverage for immediate clarity.

**Refresh rate matches the decision.** A common misconception is that executive dashboards must be real-time. If the executive reviews performance once a week, updating every second costs engineering effort and adds visual noise. Daily is the usual best choice for strategic oversight.

**Every number carries trend context.** A weekly revenue of 500,000 means nothing alone: triumph or disaster? The trend-context formula has three parts: the **current** value, the **percentage change** (Δ%) from a baseline, and a **label** naming that baseline ("vs last week"). Together they become a decision signal.

An advanced dashboard also places one **North-Star metric** at the top: the single indicator of long-term value creation. Revenue can be inflated for a while by heavy discounting; a measure such as repeat-purchase rate cannot, so it keeps every team aimed at sustainable growth. The result is the Monday-morning scan: in under 30 seconds the CEO reads five metrics, sees that growth is healthy but customer acquisition cost is rising, and enters her meeting knowing what to ask.

### The operational dashboard

The executive screen cannot help the person running a physical site. Take a quick-commerce delivery (Week 1's dark store) that takes 24 minutes instead of the promised 10. With a daily summary, the manager reads about it the next morning at 9 a.m. By then dozens of later deliveries have failed and customers have left. Collapsing a 14-hour detection gap to near zero could have prevented 37 late deliveries and the penalties for missing the SLA. With live visibility, the dashboard flags the problem at 6:47 p.m. when average delivery time crosses ten minutes, the manager moves two riders from a quieter store, and by 6:52 p.m. orders are on time again.

An operational dashboard is therefore a live control panel, like a vital-signs monitor in intensive care. It is not an executive dashboard with more columns. Differences:

| | Executive | Operational |
| --- | --- | --- |
| Viewer | CEO, leadership | Dark-store, delivery or support manager |
| Question | Are we healthy? | What needs fixing right now? |
| Metrics | 5-8 top-line plus North Star | Granular per unit (store, rider, station) |
| Refresh | Daily, matching the meeting rhythm | Minutes, on streaming pipelines |
| Alerts | Trend context on few numbers | Threshold breach pushed to Slack or WhatsApp |

Design an operational dashboard in five steps: (1) name the operator and the exact decision, (2) find how often the decision is made and how fast it must be, (3) choose granular metrics to fit, (4) set the data pipeline's refresh rate, (5) define alert thresholds. For the dark store the decision is "Should I reassign riders to meet the SLA?", checked every 5 minutes inside a 10-minute response window. Tiles show store delivery time, active riders and pending orders, refreshed every 5 minutes, and a red tile with an automatic Slack message appears if delivery time passes 12 minutes.

A **metric tile** is built for fast reading: the unit name at top left, the current value in large bold type in the centre, a background that turns from green to red past a threshold, plus the target and secondary metrics (pending orders, active riders) so the manager can diagnose the cause. Five-minute refresh needs live streaming pipelines, not the daily batch jobs that feed ordinary reports. Alerts pushed to Slack or WhatsApp bring the busy manager back to the screen.

Both dashboards show metrics, but which metrics, and why those? That is the question of Part 2.

## Part 2: Which metrics, and how to find the cause

### KPI trees: decompose revenue

Suppose the retailer's revenue growth falls from 15 to 4 per cent quarter on quarter. Leadership wants answers. Without structure, teams run separate, uncoordinated investigations into marketing, product quality and pricing, and weeks are lost on false leads. Seeing that growth fell says that something changed, not why.

A **KPI tree** breaks the top metric into drivers. Revenue is the product of three drivers:

$$\text{Revenue} = \text{Traffic} \times \text{Conversion rate} \times \text{Average order value}$$

Traffic is how many visitors arrive; conversion rate is the share who buy; AOV is what each buyer spends. Because they multiply, a 10 per cent drop in any one produces a 10 per cent drop in revenue.

**Worked example.** 100,000 visitors x 2 per cent x \$50 = \$100,000. If conversion falls from 2 to 1.8 per cent (a 10 per cent decline), revenue becomes 100,000 x 0.018 x 50 = \$90,000. The tree isolates the failure to one branch.

```mermaid
flowchart TD
  Rev["Revenue"] --> T["Traffic"]
  Rev --> CR["Conversion rate"]
  Rev --> AOV["Average order value"]
  Rev --> RPR["Repeat-purchase rate (four-factor extension)"]
```

**Case: an online furniture retailer.** Growth slowed from 15 to 4 per cent. Mapping both periods onto the tree:

| Driver | Baseline | Current | Change |
| --- | --- | --- | --- |
| Visitors | 500,000 | 550,000 | +10% |
| Conversion rate | 2.1% | 1.6% | -24% (0.5 / 2.1) |
| AOV | \$100 | \$100 | flat |
| Revenue | 500,000 x 0.021 x 100 = \$1.05 million | 550,000 x 0.016 x 100 = \$880,000 | |

Traffic grew and AOV held, so marketing is cleared. The collapse is in conversion, and the product team must examine the checkout flow and product pages. (The class case quotes the revenue fall of the second period alongside the growth slowdown; the point is the branch isolation, not the exact growth comparison.)

**Four-factor extension.** The three-factor tree treats all sales alike, so it cannot tell revenue won through costly new-customer acquisition from revenue sustained by loyal repeat buyers. Adding repeat-purchase rate fixes that:

$$\text{Revenue} = \text{Traffic} \times \text{CR} \times \text{AOV} \times \text{Repeat-purchase rate}$$

Two businesses with identical traffic, CR and AOV but repeat rates of 20 and 60 per cent diverge over time: the 60 per cent business compounds its revenue at far lower acquisition cost.

Trade-offs between branches are normal. Raising prices raises AOV but may lower conversion; that is a deliberate choice, not a failure. The tree is a diagnostic map, not a scorecard where every number must be green. To use one: define the top metric, identify 2 to 4 independent drivers, give each an owner, fix one definition and data source per driver, and when the top number moves, test each branch left to right.

### Leading and lagging indicators

A KPI tree explains a change after it has happened. The next question is how to see trouble earlier.

Suppose a monthly meeting reviews the third-quarter churn report: churn is 18 per cent, 3 percentage points higher, so 3,000 customers have already cancelled. Revenue is lost and the team can only hold a post-mortem. Yet support data from three weeks before the cancellations shows tickets saying the service was "too expensive" had tripled. That ticket pattern was a **leading indicator**, a predictive metric that moves before the outcome. The gap between the warning and the cancellations (21 days) is the **action window**, enough time to offer a loyalty discount to at-risk segments.

| | Lagging | Leading |
| --- | --- | --- |
| Meaning | Confirms what already happened | Signals what is likely to come |
| Character | Accurate and easy to measure, but historical (rear-view mirror) | Available in real time (windshield) |
| Examples | Revenue, churn rate, quarterly retention | Ticket themes, satisfaction drops, funnel friction |

A leading indicator is rarely independent. Rising tickets and rising churn share a cause, customer dissatisfaction, and tickets come first because they happen before a customer cancels. You can think of the lagging outcome as a function of leading signals shifted by a time lag; once the link is understood, the early signal is a reliable proxy.

The risk is organisational. Standard reports favour lagging figures because they are easy to audit, which rewards explaining the past rather than acting. Without a process for acting on early signals they become ignored warnings. The remedy is a separate leading-indicator dashboard reviewed weekly (not monthly) with alert thresholds that trigger action.

KPI trees say which driver moved. Conversion is often that driver, so Part 3 looks inside it.

## Part 3: Funnels, where customers leave

### Building a funnel

A cosmetics app reports a 6.2 per cent overall conversion rate from app opens to orders. That figure counts the finishers but does not show where the other 93.8 per cent went. A **funnel** lists the ordered steps and the users at each. As liquid leaks through a funnel, the count shrinks at every step.

| Step | Users |
| --- | --- |
| App opens | 50,000 |
| Product views | 22,000 |
| Add to cart | 6,000 |
| Checkout initiated | 3,800 |
| Orders placed | 3,100 |

The overall rate is 3,100 / 50,000 = 6.2 per cent. To compare steps of very different sizes, use step-to-step conversion:

$$\text{Conversion}_{n \to n+1} = \frac{\text{users at step } n+1}{\text{users at step } n} \times 100\%$$

| Transition | Calculation | Rate |
| --- | --- | --- |
| Opens to product views | 22,000 / 50,000 | 44% |
| Product views to cart | 6,000 / 22,000 | 27% |
| Cart to checkout | 3,800 / 6,000 | 63% |
| Checkout to order | 3,100 / 3,800 | 82% |

The weakest step is product view to cart at 27 per cent: 73 per cent of people who looked at a product left without adding it. That is the **bottleneck**. Looking only at 6.2 per cent could have sent engineers to redesign checkout, which already converts 82 per cent of those who reach it. Real journeys also branch (a cart addition can come from a product page, search results or a recommendation carousel), so advanced teams build multi-part funnels where several entry paths merge into shared checkout steps. A funnel shows where the leak is; teams still have to investigate behaviour, run A/B tests and fix the friction.

### Segmenting a funnel

A funnel that looks healthy may still be hiding a failure. An online pharmacy shows a 72 per cent overall conversion rate, very good by most e-commerce standards. Split by device it becomes two stories: 88 per cent on desktop and 45 per cent on mobile. An overall rate is a weighted average of all sessions, so a large, high-performing segment can dominate it and hide a broken small one. (For these figures to average to 72 per cent, desktop must be about 63 per cent of sessions: 0.63 x 88 + 0.37 x 45 is about 72.)

Splitting by device, traffic source, geography and user type should be routine before any conclusion is drawn. Segmenting the step rates then finds the exact leak. Overall, the pharmacy's browse-to-add rate is 95 per cent, add-to-upload (of a prescription) 95 per cent, and upload-to-checkout 89 per cent (900 users uploaded, 800 went on), which looks acceptable. By segment, upload to checkout is 95 per cent on desktop but 63 per cent on mobile. Engineers found that the prescription file-picker crashes in major mobile browsers. Fixing it is expected to raise that mobile step to 85 per cent and mobile overall conversion from 45 to 52 per cent, a gain of about two percentage points in overall pharmacy revenue (the class quotes these as expected estimates).

The method is a repeatable five-step routine:

1. Calculate the overall conversion for a baseline.
2. Split by main segments (device, source, geography, user type).
3. Calculate step-to-step rates inside each segment to isolate the bottleneck.
4. Find the cause through qualitative and technical investigation.
5. Rank the fix by its overall revenue impact.

Funnels measure a single journey. They do not show whether customers come back, which is the subject of Part 4.

## Part 4: Cohorts, who stays

### The cohort table

A shop's dashboard reports a steady month-2 retention of 24 per cent. Grouping customers by the month they signed up tells a different story: one group sits well below the average and another well above, and the blended figure hides both. A **cohort** is a group sharing a defined starting event (signup or first purchase) in a given time window. A **cohort table** lays them out with one row per cohort and one column per **months since signup**, not calendar month. Month 0 is the signup period. Using elapsed time lines every group up at the same lifecycle stage, so comparisons are fair.

**Worked example.** The January cohort has 100 customers at Month 0 (100 per cent retention). At Month 2, 18 are still active, so retention is 18 / 100 x 100 = 18 per cent. The denominator is always the original cohort size, here 100, and never changes.

Reading directions give different answers:

| Direction | Question answered | Example |
| --- | --- | --- |
| Along a row | How fast does this cohort decay? | January: 100, then 25 (month 1), then 18 (month 2) |
| Down a column | How do cohorts compare at the same age? | Month 2: January 18%, February 20%, March 24% |

A steady improvement down the Month 2 column suggests that customer quality or early onboarding is improving. (The class material also quotes a month-2 spread of 18 per cent for January and 35 per cent for March, to make the same point that a blended figure hides the extremes; the table above uses the 18, 20 and 24 values.) Cohorts can also be defined by acquisition channel: referral customers keep 35 per cent at month 2 while paid-social customers keep 12 per cent. That shows where marketing money builds lasting value.

### The heatmap

A table of numbers makes you search for the best cohort. A **heatmap** colours each cell by its value, so the eye finds the extremes instantly. Darker cells mean higher retention.

Read it in two steps. First learn the normal pattern: Month 0 is always 100 per cent (dark), and colours fade left to right as customers drift away. That decay is expected and is not a sign of failure. Second, scan for departures from that pattern: across a row to see whether a cohort fades faster or slower than usual, and down a column to compare cohorts of the same age.

**Applied example.** A food delivery app launches a loyalty programme in April. Scanning down the Month 1 and Month 2 columns, the April, May and June cohorts are clearly darker than the January to March ones. That supports (without proving) the idea that the programme lifted early retention. A darker cell is a signal, not a conclusion: you must still check whether the retention gain justifies the acquisition and programme costs.

Choose the colour scale carefully. **Auto-scaling** stretches the colours to fit only the data on screen, so a mediocre cohort can look dark simply for being the best of a weak set. **Fixed scaling** keeps 0 per cent as white and 100 per cent as deep blue, so heatmaps stay comparable between reports and over time. Use fixed.

Now that you have the analytical views (trees, funnels, cohorts), the last question is how to lay them on a screen so people actually read them.

## Part 5: Making a dashboard readable

Picture a sales dashboard with 11 metrics in a uniform grid, all the same size and colour. It says every number is equally important, so nothing stands out and viewers waste seconds working out where to start. Make total revenue large, put a medium trend chart beside it and smaller supporting figures below, and everyone finds revenue first. The data is unchanged; the clarity is not. Visual hierarchy works like a newspaper front page: the biggest story is the headline at the top, and supporting items are smaller around it.

Four levers control attention:

| Lever | How to use it |
| --- | --- |
| Size | Larger elements are read first |
| Colour and contrast | Neutral grey for secondary items, one high-contrast accent colour for the main metric; overuse destroys the effect |
| Position (Z-pattern) | In left-to-right reading cultures the eye sweeps top left, top right, bottom left, bottom right; put the primary metric top left |
| Grouping and whitespace | Cluster related metrics and leave space between clusters; space alone makes boundaries, so heavy borders are unnecessary |

Declutter in three ways: remove lines and details that add nothing; keep backgrounds neutral and use a single accent colour to highlight bottlenecks; and adopt one corporate style guide so any department's report is readable without retraining. The Part 1 rules of 5 to 8 metrics, matched refresh and trend context apply to every audience.

Check the result with the **three-second glance test**: show the dashboard for three seconds. If the viewer can name the primary metric, the hierarchy works. If their attention scatters, adjust size, colour and position until a clear focal point appears. This is the Week 2 three-second chart test applied to a whole screen.

## How the pieces connect

Part 1 fixes who is looking and how fast. Part 2 decides what to show (a KPI tree for causes, leading indicators for early warning). Parts 3 and 4 are the two closer views of the tree's branches: funnels for conversion, cohorts for repeat behaviour. Each is split into segments to avoid blended averages. Part 5 makes it readable. Every number in these reports comes from the events and tables of Weeks 1 and 4.

```mermaid
flowchart LR
  A["Dashboards: who and how fast"] --> B["KPI tree and leading signals: what and why"]
  B --> C["Funnels: where customers leave"]
  B --> D["Cohorts: who stays"]
  C --> E["Design: readable in seconds"]
  D --> E
```

## Common mistakes

- Making an executive dashboard real-time, or cramming it with 47 metrics.
- Treating an operational dashboard as an executive view with extra columns, or using daily batch pipelines for a 5-minute decision.
- Showing a bare number without a current value, percentage change and baseline label.
- Insisting that every branch of the KPI tree grow together; price versus conversion trade-offs are normal.
- Reviewing only lagging metrics monthly, so warnings never turn into action.
- Redesigning checkout because overall conversion is low, when the bottleneck is earlier (view to cart).
- Trusting a healthy blended rate without splitting by device, source and geography.
- Using calendar-month columns instead of months since signup, or auto-scaling colours across reports.
- Presenting a darker heatmap cell as proof without checking costs.

## Quick recall

**Q:** Executive versus operational refresh? **A:** Executive daily or at meeting rhythm; operational in minutes, on streaming data.
**Q:** How many executive metrics? **A:** Roughly 5 to 8, plus a North-Star metric.
**Q:** Revenue tree? **A:** Traffic x conversion rate x AOV, optionally x repeat-purchase rate.
**Q:** Leading versus lagging example? **A:** Support-ticket themes lead; churn lags.
**Q:** Step-to-step funnel formula? **A:** Users at step n+1 divided by users at step n, times 100.
**Q:** Cohort retention denominator? **A:** The original cohort size at acquisition.
**Q:** Why segment funnels? **A:** Blended rates hide failures in a device, channel or region.
**Q:** How to read a cohort heatmap? **A:** Rows are cohorts, columns are months since signup, colour is retention; rows show decay, columns compare cohorts.

## One-line summary

Build each dashboard for its viewer's decision speed, decompose revenue with a KPI tree, steer on leading signals, diagnose funnels step by step and retention by cohort colour, and never rely on a single blended average.

## Memorizing Tips & Mnemonics

### Revenue tree: **T-C-A-R**
- **T**raffic: visitors who arrive
- **C**onversion rate: share who buy
- **A**verage order value: spend per order
- **R**epeat-purchase rate: the fourth factor for sustainability

### Funnel diagnosis: **S-S-B-S-F** ("Split, Step, Bottleneck, Study, Fix")
- **S**plit: overall rate, then by segment
- **S**tep: step-to-step rates inside each segment
- **B**ottleneck: name the biggest leak
- **S**tudy: investigate the cause
- **F**ix: rank the fix by revenue impact

### Hooks
| Concept | Hook | Rule |
| --- | --- | --- |
| Dashboard types | Exec = weekly view, Ops = live view | Executive shows strategic health; operational shows queues and alerts |
| Leading vs lagging | Steering vs scoreboard | Leading metrics (ticket themes) steer; lagging ones (revenue, churn) report the score |
| Cohort heatmap | Row = when, column = age | Rows are signup cohorts; columns are months since start; colour is retention |
| Dashboard layout | Z-pattern, grey plus one accent | Primary metric top left; three-second test |
