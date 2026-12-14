# Week 2: Exploratory Analysis and Data Storytelling

## What you will learn
- John Tukey's four-step EDA habit: range, shape, categories, relationships before trusting any average.
- Outlier and data-quality checks (IQR, automated pipeline guards).
- Structured vs unstructured commerce data and when NLP beats spreadsheets.
- Affinity analysis (co-purchase, lift, support) and anomaly detection (signal vs noise).
- Turning statistics into stories executives act on, with visuals that earn every pixel.

## EDA workflow (four steps)
**Simple idea:** Look at the shape of the data first, ask questions later -- never ship strategy on one summary number.

**Analogy:** Checking the whole classroom exam distribution before deciding the class "averages" an A student.

```mermaid
flowchart LR
  R[Range] --> S[Shape]
  S --> Cat[Categories]
  Cat --> Rel[Relationships]
```

| Step | Question | Fashion AOV example |
| --- | --- | --- |
| Range | Min, max, mean, median plausible? | Mean Rs. 2,150 but median Rs. 850 |
| Shape | Symmetric, skewed, multi-modal? | Cluster under Rs. 1,000; few Rs. 50,000+ corporate orders |
| Categories | Do segments differ? | Region, product line, channel |
| Relationships | What co-moves with outcomes? | Delivery distance vs delivery time |

- Five-number summary: min, Q1, median, Q3, max. Middle 50% between Q1 and Q3 is the interquartile range (IQR).
- Box plot: whiskers for typical spread; points beyond whiskers flagged as outliers for review.
- Strategic payoff: separate playbooks for typical retail (under Rs. 1,000) vs bulk corporate buyers instead of "premium" marketing to a ghost segment.

**Gotcha:** Mean order value is not "typical customer spend" when the distribution is right-skewed.

## Spotting outliers and pipeline checks
**Simple idea:** A 160% AOV spike is often one bad row or bulk test order, not a heroic quarter.

**Analogy:** One elephant on a bathroom scale does not mean everyone gained weight.

- Inspect distribution (histogram) before presenting aggregates; Q4 spike may be a few orders isolated far right.
- **IQR rule:** $\text{IQR} = Q3 - Q1$. Flag points below $Q1 - 1.5 \times \text{IQR}$ or above $Q3 + 1.5 \times \text{IQR}$.
- Root causes: test orders, duplicate events, currency mix, corporate POs, integration bugs.
- Engineering habit: `describe()` in pandas; alert if max $\gg$ mean; gate dashboards until manual review.
- Pre-analysis inspection is part of the job, not polish after the slide deck.

**Gotcha:** Executives act on the dashboard version of the average, not the histogram you never ran.

## Structured vs unstructured data
**Simple idea:** Structured data tells you what and how much; unstructured text often tells you why.

**Analogy:** A fever chart (structured) plus the patient interview (reviews, chats) for diagnosis.

| Type | Examples | Strength |
| --- | --- | --- |
| Structured | Orders, inventory, catalogue rows | SQL, alerts, scale, consistency |
| Unstructured | Reviews, support chats, images | Causal "why" behind spikes |

- Return rate 5% -> 18%: database shows the spike instantly; dropdown "reason" fills with **other** when real reasons do not fit -- symptom without diagnosis.
- **When to use what:** small urgent set -> manual review sample; huge ongoing volume -> NLP thematic clustering (e.g. 65% sizing complaints).
- Consistent schema upfront prevents corrupt rows and powers automation (reorder when stock < threshold).

**Gotcha:** Building only SQL dashboards on return_rate misses the fix until revenue already leaked.

## Affinity analysis (market basket)
**Simple idea:** Popular products are not necessarily bought together; measure overlap in the same receipt.

**Analogy:** Because everyone buys milk and bread separately does not mean they want a "milk + bread" bundle.

| Metric | Meaning |
| --- | --- |
| Co-purchase % | Orders with A and B / orders with A $\times 100$ |
| Support | How often pair (A,B) appears across all orders |
| Lift | $\frac{P(A \cap B)}{P(A) \times P(B)}$; $>1$ real affinity, $=1$ independent, $<1$ avoidance |

- Laptop 80% penetration, bag 60%, but only 54% of laptop buyers add bag in same transaction -- popularity $\neq$ pairing.
- Milk-bread 85% co-purchase can be coincidence if both items appear in almost every order anyway.
- Laptop + bag lift ~18, mouse ~15, printer ~2.5 -- merchandising and "frequently bought together" should follow lift, not catalog fame.

**Gotcha:** Bundling by individual sales rank recommends irrelevant accessories.

## Anomaly detection
**Simple idea:** Normal is a band of variation, not a single number; anomalies are unusual points worth investigating, not always bugs.

**Analogy:** Fire alarm vs cooking smoke -- both beep; only investigation tells rescue vs open a window.

- **Signal:** real event needing response (payment outage, fraud, viral demand). **Noise:** harmless jitter.
- Fixed threshold example: flag if hourly orders > 3 $\times$ daily average -- simple but blind to day-of-week patterns.
- **Rolling z-score:** compare to recent mean and std; flag if $|z| > 2$ or $3$ -- band widens on Saturday night, narrows Tuesday morning.
- Grocery 2 a.m. 4$\times$ neighbourhood orders: investigation may find cricket final over -> snack surge (opportunity, not fraud) -- ops re-route riders in ~15 minutes.
- Not every anomaly is a problem; skipping investigation either chases ghosts or misses revenue.

**Gotcha:** Treating all alerts as incidents burns the team; ignoring all alerts misses payment-gateway failures.

## Data storytelling
**Simple idea:** Data + narrative + visual beats a lone percentage; humans remember stories, not cells.

**Analogy:** Three-leg stool -- remove one leg and the statistic falls over.

| Element | Role |
| --- | --- |
| Data | Accurate, defensible number |
| Narrative | Context, stakes, human scale |
| Visual | Anchor memory in three seconds |

- "68% cart abandonment" nods; "two of every three shoppers walk away after filling the cart" engages.
- **Narrative arc:** context (why we look) -> insight (what it means) -> recommendation (testable action). Not discovery order (cleaned, then explored...).
- Pyramid for executives: lead with recommendation, then insights, then supporting data.
- Trend context: current value + % change vs baseline label turns Rs. 500,000/week silent into signal.
- Page speed story: 7% conversion loss per second of delay -> monthly rupee impact + line chart vs load time.
- Prioritise **2-3 metrics** per audience, each framed as a story -- not 20-number wallpaper.

**Gotcha:** Attaching a dense table expects leadership to do your synthesis; they will not.

## Visual design for stories
**Simple idea:** Match chart type to relationship; maximise data-ink; highlight the one finding.

**Analogy:** A horizontal bar sorted worst-first beats a 3D pie scavenger hunt.

| Goal | Prefer |
| --- | --- |
| Trend over time | Line chart |
| Compare categories | Bar chart (sorted) |
| Distribution | Histogram |
| Correlation | Scatter plot |
| Part-to-whole | Pie sparingly, few slices |

- Edward Tufte: data-ink ratio -- pixels should carry information, not decoration (rainbow legends, 3D, excess decimals).
- Worst region: direct label + single highlight colour (e.g. red) on worst bar -> ~3 second read vs minutes on pie+legend.
- Declutter executive views: 5-8 metrics max aligns with working-memory limits (see Week 3).

**Gotcha:** A correct chart with high cognitive friction is still a failed communication.

## Quick recall
**Q:** Four EDA steps? **A:** Range, shape, categories, relationships.
**Q:** IQR outlier bounds? **A:** Below $Q1 - 1.5\,\text{IQR}$ or above $Q3 + 1.5\,\text{IQR}$.
**Q:** When unstructured beats structured? **A:** Explaining why a metric moved (reviews, tickets) while SQL shows that it moved.
**Q:** Lift > 1 means? **A:** Pair bought together more than chance.
**Q:** Signal vs noise in ops? **A:** Signal needs action; noise is expected variation.
**Q:** Three parts of a data story? **A:** Data, narrative, visual.
**Q:** Story arc order for decisions? **A:** Context, insight, recommendation (not analysis order).
**Q:** Chart for trends? **A:** Line; for category compare, bar.

## One-line summary
A working analyst distrusts naked averages (EDA + IQR), pairs SQL with text for "why," uses lift for bundles and z-scores for alerts, and packages findings as short stories with honest charts.


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **S-C-A-N** (Four-Step EDA Workflow)
- **S**hape — check row counts, nulls, and data types
- **C**entrality & Spread — compare **mean vs median** and **IQR**
- **A**nomalies — spot outliers, spikes, and pipeline drops
- **N**arrative — form hypotheses before modeling

### Vertical Acrostic: **C-I-R** (Data Storytelling Arc)
- **C**ontext — why this metric matters now
- **I**nsight — what the data actually shows (not how you queried it)
- **R**ecommendation — the concrete decision to make next

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Market Basket** | **Lift > 1 = True Love** | **Support** = frequency; **Confidence** = conditional prob; **Lift > 1** = bought together *more* than chance. |
| **Anomaly Detection** | **Z-Score ±3** | Beyond **±3 SD** from the rolling baseline = fire an alert. |
| **Structured + Text** | **SQL = What, Text = Why** | Numbers tell you *what* dropped; reviews/tickets tell you *why*. |
| **Chart Selection** | **Line = Time, Bar = Compare** | Trends over time → **Line**; category comparisons → **Bar**; never truncate bar baselines. |
