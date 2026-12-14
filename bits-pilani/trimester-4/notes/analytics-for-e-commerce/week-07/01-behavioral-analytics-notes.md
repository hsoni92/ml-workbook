# Week 7: Behavioral Analytics

## What you will learn
- Stitch cross-session journeys with a stable user ID instead of one-visit snapshots.
- Map paths and flows to find dominant routes and stall points.
- Tell natural funnel drop-off from leakage using historical baselines.
- Build behavioural segments and target messages by actions, not demographics.
- Close the loop with real-time event pipelines for timely interventions.

## Why module 7 is different
**Simple idea:** Module 3 tracked one session start-to-finish. Module 7 asks what the relationship looks like across weeks — many visits, many channels, one decision.

**Analogy:** Crediting the last door a customer touched for the entire purchase, when they actually saw an ad, heard a friend, Googled, browsed, then clicked an email twelve days later.

```mermaid
flowchart LR
  subgraph weeks [Multi-week journey]
    AD[Ad day 1] --> REC[Recommendation]
    REC --> SRCH[Search browse]
    SRCH --> EMAIL[Email click]
    EMAIL --> BUY[Purchase]
  end
```

**Gotcha:** Last-click attribution makes early channels look worthless and over-funds retargeting email.

## Journey stages and touchpoints
**Simple idea:** A journey map is an ordered list of (timestamp, channel, event) tuples tied to one `user_id`.

**Analogy:** Train dispatch logs — individual gate scans mean little until you line them up on a timeline.

**Build steps:**
1. **Identity stitch** — link events across web, app, email, ads to one customer key.
2. **Chronological sort** — expose gaps (consideration vs stall).
3. **Visual map** — time on x-axis, channels on y-axis.

Stages typically span awareness → consideration → purchase → retention; touchpoints are concrete interactions (ad impression, email click, PDP view).

**Attribution challenge:** Value is shared across touchpoints; single-session dashboards hide 12-day decision cycles.

## Path and flow analysis
**Simple idea:** One odd path is anecdote; ten thousand paths reveal highways and dead ends.

**Analogy:** Airport signage — 65% go straight to gates, 35% detour to baggage and miss departures; aggregate flow diagrams show the detour.

| Technique | Use |
| --- | --- |
| Sankey / flow diagram | Step-to-step volumes |
| Journey clustering | Collapse millions of paths into archetypes |
| Sequence mining (e.g. PrefixSpan) | Frequent subsequences at scale |

**Example pattern:** Cluster B (35%): ad → email → browse → buy. Cluster A (25%): three sofa browses then exit — stall after third visit. Hypothesis: cannot judge size at home → AR feature → A/B test → ~18% lift for stalled cohort.

**Navigation nuance:** Users jump nonlinearly across pages — rigid “ideal funnel” diagrams mislead. Flow analysis should allow back-edges (cart → recipe → cart) when those loops are habitual, not accidental.

**Gotcha:** High revisit rate is not always broken UX — can be comparison shopping; combine mining with qualitative context.

## Leakage vs natural drop-off
**Simple idea:** Some funnel steps always lose people; leakage is when the rate suddenly breaks away from its long-run normal.

**Analogy:** A bucket loses water to evaporation (expected) vs a crack appears (leak).

| Concept | Definition |
| --- | --- |
| Natural drop-off | Stable historical exit rate $\mu$ over a clean window (e.g. 90 days) |
| Leakage | Current rate $x_{\text{current}} - \mu$ meaningfully above zero after ruling out promotions/outages |

**Case pattern:** Payment step steady at 30% drop for 52 weeks → normal. Jump to 55% after a release → investigate gateway outage, not “redesign checkout copy.”

**Investigation order:** Confirm baseline → segment (device, cohort, payment type) → timeline correlate with deploys → fix and validate.

**Operational playbook after a spike:**
1. Freeze unrelated experiments so noise stays out of the metric.
2. Compare affected vs unaffected segments (OS version, browser, region).
3. Roll back or patch the correlated change; watch rate revert toward $\mu$.
4. Document incident window so it does not poison the next baseline window.

**Gotcha:** 50% drop can be healthy on a heavy signup step and alarming on a one-click confirm — always compare to its own baseline.

## Behavioural segmentation
**Simple idea:** Group customers by what they do (browse-heavy, cart abandoners, repeat buyers), not age or city alone.

**Analogy:** A gym segments by “comes daily” vs “signed up never attended” — demographics miss intent.

**Uses:**
- Personalised offers (free shipping for abandoners vs loyalty for repeaters)
- Message timing — batch overnight emails miss peak intent; streaming events update segment in milliseconds

**Real-time sketch:** Cart abandon event → state flips to `cart_abandoner` → exit-intent or email within minutes → on purchase, mark `recovered_via_reminder`. Latency reduction often cited ~15–30% better recovery vs overnight batches.

**Targeting rule:** One broadcast to everyone underperforms segment-specific triggers.

**Demographics limit:** Age and location rarely explain cart-abandon timing; recent actions do.

## From diagnosis to validated fix
**Simple idea:** Behavioural analytics in module 7 sets up module 8 — you find where journeys leak; CRO tests the fix.

**Analogy:** Transit authority finds the wrong corridor before repainting signs.

```mermaid
flowchart TD
  M[Map journeys] --> P[Path clusters]
  P --> L{Vs baseline}
  L -->|stable| N[Natural drop accept or micro-optimise]
  L -->|spike| I[Investigate leak]
  I --> S[Behavioural segment]
  S --> T[Targeted intervention]
  T --> V[Measure vs holdout]
```

## Quick recall
**Q:** Why single-session view fails? **A:** Multi-channel, multi-week decisions; last touch mis-credits channels.
**Q:** Journey map formalism? **A:** Ordered timestamp-channel events for one user ID.
**Q:** Leakage vs natural? **A:** Unexpected deviation from historical baseline, not raw % alone.
**Q:** PrefixSpan / clustering for? **A:** Frequent paths and stall archetypes at scale.
**Q:** Behaviour vs demographic segments? **A:** Observed actions predict intent better for targeting.
**Q:** Real-time segments benefit? **A:** Intervene while purchase intent is hot.
**Q:** Journey map axes? **A:** Time progression vs channel touchpoints for one stitched user.
**Q:** After fixing a leak? **A:** Recompute baseline excluding the incident window.

## One-line summary
Behavioural analytics links events into full journeys, aggregates paths to find stalls, separates baseline drop-off from true leakage, and powers action-oriented segments — especially when updated in near real time.


## Memorizing Tips & Mnemonics

### Vertical Acrostic: **J-O-U-R-N-E-Y** (Behavioral Analytics)
- **J**oin identities — stitch anonymous & logged-in events to one user
- **O**rder in time — map touchpoints chronologically across channels
- **U**ncover stalls — use path/flow analysis to see where users loop or exit
- **R**ule out natural drop — separate **baseline drop-off** from true **leakage**
- **N**ame behavioral segments — group by *actions* (e.g., cart abandoners), not just demographics
- **E**xperiment & fix — ship targeted interventions for the leak
- **Y**ank the incident — recompute the baseline **excluding the incident window**

### Catchy Acronyms & Visual Hooks
| Concept | Mnemonic / Hook | Quick Memory Rule |
|---|---|---|
| **Leakage vs Natural** | **Broken Pipe vs Gravity** | **Natural drop-off** = normal browsing; **Leakage** = sudden, fixable friction (bug, broken coupon, slow load). |
| **Journey Map Axes** | **Time × Channel** | **X-axis** = time progression; **Y-axis** = channel touchpoints for one stitched user. |
| **Post-Fix Baseline** | **Clean the Ruler** | After fixing a leak, **exclude the incident window** when recomputing your new baseline. |
