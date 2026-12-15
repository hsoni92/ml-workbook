# Week 4: Unconstrained Optimization

## Where this fits
Weeks 1 to 3 dealt with problems that carry explicit limits: a resource cap, a capacity, a set of linear constraints. This week asks a different question: how do we find the best value of a decision when nothing is written beneath the objective? That is the unconstrained case. It matters because almost every algorithm met later (gradient descent in week 5, Newton's method in week 6, and the training of machine-learning models) starts from an objective with nothing written beneath it, and the tests developed here are the ones those algorithms rely on.

One running example carries the whole week. A start-up must choose a marketing budget $x$, measured in lakh of rupees (INR lakh). We will locate a candidate budget of 75 lakh, classify it, and then prove it is the best budget anywhere. The next two weeks (gradient descent, Newton's method) show how to find such a point when the equations are too large to solve by hand.

## What you will learn
- Explain why a problem with no written constraint still prices its resources, inside the objective.
- Find stationary points by setting the first derivative to zero, and read them as "marginal benefit equals marginal cost".
- Classify a stationary point as a local maximum, local minimum or neither using the second derivative.
- Recognise convex sets, convex functions and concave functions.
- Argue in four steps that a verified local maximum is also the global maximum.
- Judge the quality of a solution using five properties.

## Key terms

| Term | Plain meaning | Example in this week's problem |
| --- | --- | --- |
| Decision variable $x$ | The quantity the decision-maker controls | Marketing spend, in INR lakh |
| Objective function | A formula that states what "best" means | Profit $P(x)$ |
| Unconstrained problem | Optimise the objective with no restriction written beneath it | Maximise profit over any budget |
| Marginal benefit / cost | Extra revenue / extra cost from one more unit of spend | $R'(x)$ and $C'(x)$ |
| Stationary point | A point where the slope is zero | $P'(x)=0$ at $x=75$ |
| Candidate optimum | A stationary point not yet classified | 75 lakh before the second test |
| Curvature | How the curve bends, measured by the second derivative | $P''(x)$ |
| Convex set | A set where the segment between any two members stays inside the set | Any budget between 40 and 90 lakh |
| Convex / concave function | Bowl-shaped / inverted-bowl-shaped function | Cost often convex, profit often concave |
| Local / global optimum | Best among nearby points / best among all feasible points | 75 lakh against every budget |

## Part 1: What "unconstrained" really means
Suppose the start-up first models its choice with a cap: spending must not exceed 50 lakh. That limit is administrative. It says what is permitted, not what is worth spending. A better question is how much spending pays for itself when capital has a known cost.

An **unconstrained optimisation problem** maximises or minimises an objective function over a decision vector $x$ with no equality or inequality restriction written beneath it. This is not a claim that resources are free. Their cost is moved inside the objective, so a limit that was imposed becomes a trade-off that is priced.

$$\max_x \; P(x) = R(x) - C(x)$$

- $x$: the decision (here, marketing spend; in general a vector of every variable under control).
- $R(x)$: revenue earned at spend $x$.
- $C(x)$: total cost at spend $x$, which includes the advertising itself and the interest on funds borrowed to pay for it. This is why no separate budget constraint is needed.
- $P(x)$: net profit.

| Framing | Question it answers |
| --- | --- |
| Constrained ("spend at most 50 lakh") | What is allowed? |
| Unconstrained ("each rupee costs interest") | What is worth spending? |

The same form fits advertising budgets, product prices and research spending, because each is governed by diminishing returns and rising costs rather than by a fixed ceiling. Solving the problem means understanding how a change in $x$ moves $P$, which leads straight to derivatives.

## Part 2: Finding candidates with the first-order condition
The slope of the profit curve tells us whether profit is rising or falling as we spend more. Wherever the slope is exactly zero, the function momentarily stops rising and stops falling. Such a place is a **stationary point**.

Because profit is revenue minus cost, its derivative is the difference of the two derivatives:

$$P'(x) = R'(x) - C'(x)$$

Setting $P'(x)=0$ gives

$$R'(x) = C'(x)$$

that is, **marginal revenue equals marginal cost**: the extra revenue from one more rupee exactly equals the extra cost of that rupee.

| Sign of $P'(x)$ | Profit is | Managerial reading |
| --- | --- | --- |
| $> 0$ | Rising | One more rupee earns more than it costs, so keep spending |
| $= 0$ | Momentarily flat | Marginal revenue equals marginal cost; no incentive to move |
| $< 0$ | Falling | Cost now outruns the revenue it buys |

The **First-Order Condition (FOC)** is the procedure that finds these points, in three steps: define the objective, differentiate it with respect to the decision variable, and solve $P'(x)=0$ for the candidate.

**Worked example (illustrative numbers).** Let profit, in lakh of rupees, be $P(x)=150x - x^2$ for spend $x$ in lakh.

1. Define: $P(x)=150x-x^2$.
2. Differentiate: $P'(x)=150-2x$.
3. Solve $150-2x=0$, so $x^*=75$.

At $x=75$ profit stops changing, and the candidate is a budget of 75 lakh. The word candidate matters, because a zero slope does not say what kind of point we found.

Three shapes share a zero slope: a peak (local maximum, the profit case), a valley (local minimum, the cost case) and a flat turning point that is neither. Three start-ups could each find $P'(x)=0$ at exactly 75 lakh and yet be in different situations: one has the highest profit available, one the lowest, and one a point that is neither. The classic flat case is $f(x)=x^3$: $f'(x)=3x^2$ is zero at $x=0$, yet the function keeps rising on both sides. In one variable this is a **stationary point of inflection**; in several variables the analogue is a **saddle point**, which acts like a maximum in one direction and a minimum in another.

So the FOC says where to investigate, not where to stop. The next part supplies the test that classifies the candidate.

## Part 3: Classifying the candidate with the second-order condition
The first derivative measures slope. The second derivative $P''(x)$ measures **curvature**: how the curve bends. At a stationary point $x^*$:

| $P''(x^*)$ | Curve shape | Verdict |
| --- | --- | --- |
| $< 0$ | Bends down, an inverted bowl | Local maximum |
| $> 0$ | Bends up, a bowl | Local minimum |
| $= 0$ | Cannot tell | Inconclusive; use higher-order tests or inspect the curve around the point |

This is the **Second-Order Condition (SOC)**. Return to the three start-ups, all with $P'(x)=0$ at 75 lakh:

- **Start-up A (AI fitness app).** $P''(75)<0$. The curve bends downward, so any move away from 75 lakh lowers profit. It is a local maximum, and the budget can be approved. Our worked profit is of this type: $P''(x)=-2<0$.
- **Start-up B (online grocery).** $P''(75)>0$. The curve bends upward, so 75 lakh is the least profitable budget nearby and any small move improves profit. The FOC alone would have approved an expensive mistake. For example, $P(x)=x^2-150x$ has $P'(75)=0$ but $P''=2>0$.
- **Start-up C (education technology).** $P''(75)=0$. The test settles nothing, because the curve flattens briefly and then continues its trend. For example, $P(x)=(x-75)^3$ has $P'(75)=0$ and $P''(75)=0$ and behaves like $x^3$ at the origin.

**Check on the worked example.** Compare profit at 70, 75 and 80 lakh with $P(x)=150x-x^2$:

| $x$ | $150x$ | $x^2$ | $P(x)$ |
| --- | --- | --- | --- |
| 70 | 10,500 | 4,900 | 5,600 |
| 75 | 11,250 | 5,625 | 5,625 |
| 80 | 12,000 | 6,400 | 5,600 |

The middle value is highest, as $P''<0$ predicts. But we compared only neighbours, so we have shown a local maximum and nothing more. Whether 75 is best across every budget is a separate question, answered by the shape of the whole function.

## Part 4: Why shape decides whether local means global
A **local optimum** is the best point within a small neighbourhood. A **global optimum** is the best point in the whole feasible set. If the profit curve had several hills, a point passing the FOC and SOC could be a small hill while a taller one sits elsewhere. Convexity removes that worry. We need two ideas.

**Convex set.** A set is convex if the straight segment joining any two points in it lies entirely inside it. If the start-up may choose any budget from 40 to 90 lakh, then joining 40 and 90 means 50, 60, 70 and 80 are feasible too. If particular spending levels were prohibited, the set would have gaps, and a better solution could sit in a region the search never reaches. A convex set has no such hiding place.

**Convex and concave functions.** A function is convex if the straight line drawn between any two points of its graph stays above the curve (a bowl). Formally, for any points $a,b$ and any $\lambda$ between 0 and 1,

$$f(\lambda a+(1-\lambda)b)\le \lambda f(a)+(1-\lambda)f(b).$$

A concave function is the inverted bowl. Cost functions are often convex, because cost climbs ever more steeply as production or advertising expands. Profit under diminishing returns is concave: early spend lifts sales sharply, then most reachable customers have been reached while costs keep rising, so the curve rises, peaks once and falls. For a twice-differentiable function of one variable, $f''(x)\ge 0$ everywhere means convex, and $f''(x)\le 0$ everywhere means concave.

| Shape | Typical role | Guarantee |
| --- | --- | --- |
| Convex | Minimise a cost | Any local minimum is the global minimum |
| Concave | Maximise a profit | Any local maximum is the global maximum |
| Non-convex | Several hills and valleys | A search may settle on the wrong one |

```mermaid
flowchart TD
  A["Convex feasible set"] --> B["Objective shape"]
  B --> C["Minimise convex or maximise concave"]
  C --> D["Every local optimum is global"]
```

## Part 5: The four-step argument and solution quality
The pieces now combine into one argument that ends the search. For the start-up, maximising a concave profit:

1. **FOC.** $P'(x^*)=0$ locates the candidate, here $x^*=75$.
2. **SOC.** $P''(x^*)<0$ shows it is a local maximum.
3. **Concavity.** $P''(x)<0$ for every feasible $x$, not only at $x^*$.
4. **Conclusion.** For a concave function any local maximum is the global maximum.

**Applied to the worked example.** $P(x)=150x-x^2$ has $P'(75)=0$, $P''(x)=-2$ for every $x$, so $P$ is concave everywhere. Hence 75 lakh is the global maximum with profit 5,625 lakh (in the illustrative units). Every other budget earns equal or less. Without step 3, comparing 70, 75 and 80 proves only a local result.

The practical saving is large: the CEO need not price hundreds of alternative budgets one by one, since concavity guarantees none does better.

Finding an optimum is only half the work. A good solution is judged on five properties:

| Property | Meaning |
| --- | --- |
| Feasible | Respects the assumptions and decision space of the problem |
| Stationary | Reached by analysis ($P'=0$), not guesswork |
| Unique | No tie between equally good alternatives |
| Stable | A small change in the decision does not change the outcome sharply |
| Globally optimal | No feasible point does better |

## How the pieces connect
The objective says what success means; the FOC finds candidates; the SOC classifies each as maximum, minimum or inconclusive; convexity or concavity upgrades a local answer to a global one. Closed-form calculus like this works for small, differentiable problems. When the problem has thousands of variables, week 5 replaces the exact solve with repeated improvement (gradient descent), and week 6 adds curvature (Newton's method).

## Common mistakes
- Treating "no constraint" as "unlimited resources". The cost sits inside $C(x)$.
- Stopping at $P'(x)=0$. It gives a candidate, which may be a maximum, a minimum or an inflection ($x^3$ at 0).
- Reading $P''(x^*)=0$ as "not optimal". It means the test is inconclusive.
- Claiming global optimality from the SOC alone. It proves a local result unless the function is concave (for maximisation) or convex (for minimisation) over the whole feasible range.
- Comparing only neighbouring budgets (70, 75, 80) and calling the winner the best budget.

## Quick recall
**Q:** Does unconstrained mean an unlimited budget? **A:** No. Financing and spend costs live inside $C(x)$.
**Q:** What is a stationary point economically? **A:** Where $R'(x)=C'(x)$, marginal benefit equals marginal cost.
**Q:** What are the three steps of the FOC? **A:** Define the objective, differentiate, set the derivative to zero.
**Q:** What happens to $f(x)=x^3$ at $x=0$? **A:** The derivative is zero but it is not an optimum; it is an inflection.
**Q:** What does $P''>0$ at a stationary point mean? **A:** A local minimum (valley).
**Q:** What is a convex set? **A:** The segment between any two feasible points stays feasible.
**Q:** What does a concave profit curve imply? **A:** A single peak; a verified local maximum is the global maximum.
**Q:** What are the four steps to a global maximum at 75 lakh? **A:** FOC, SOC ($P''<0$), concavity everywhere, hence global.

## One-line summary
Unconstrained optimisation finds where marginal benefit meets marginal cost, uses the second derivative to separate peaks from valleys, and uses concavity to promote a verified local peak to the one globally best choice.

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **P.E.A.K.** (4-Step Global Optimality)
- **P**rime ($P'(x^*) = 0$): **FOC**, find stationary candidates where $R'(x) = C'(x)$
- **E**xamine curvature ($P''(x^*)$): **SOC**, $< 0$ peak, $> 0$ valley, $= 0$ inconclusive
- **A**ll-$x$ shape: verify concavity ($P''(x) < 0$ everywhere) or convexity
- **K**ing of the hill: the local optimum is promoted to the **global** optimum

### Catchy Acronyms & Visual Hooks
| Hook | Stands For | Quick Memory Rule |
| --- | --- | --- |
| **Sad vs Happy** | $P'' < 0$ (frown) vs $P'' > 0$ (smile) | **Frown** = maximum (peak); **Smile** = minimum (valley) |
| **MB = MC** | $R'(x) = C'(x)$ | FOC says *where to look*, **not** *stop here* (watch $x^3$) |
| **F.U.S.S.G.** | **F**easible, **U**nique, **S**tationary, **S**table, **G**lobally optimal | Five hallmarks of a high-quality solution |
