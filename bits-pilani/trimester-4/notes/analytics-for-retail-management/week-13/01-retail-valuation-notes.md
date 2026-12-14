# Week 13: Retail Valuation

> BITS Pilani study notes. For enrolled learners' personal study only.

## What you will learn
- Why enterprise value is discounted future cash, not accounting profit.
- How inventory policy trades availability against working capital.
- How customer-based models project base, revenue and NPV.
- How acquisition and loyalty spend hit ceilings with diminishing returns.
- How Solver splits a marketing budget to maximise NPV.

## Value is future cash
**Simple idea:** Investors buy the present value of cash you can distribute, after operations and the capital trapped in the business.

$$\text{cash flow} = \text{after-tax profit} + \text{depreciation} - \Delta \text{working capital}$$

Inventory is the main working-capital lever: deeper shelves raise availability but pull cash off the balance sheet.

| Policy | Working capital % | Stock-outs | Year-2 cash flow (video) | 5-yr NPV at 10% |
| --- | --- | --- | --- | --- |
| Conservative | 15% | 10% | \$940k | \$5.2M |
| Aggressive | 25% | 2% | \$900k | \$5.5M |

Year two favours conservative cash; five-year discounting favours aggressive availability and growth.

**Analogy:** Two shops with identical revenue: one keeps cash in coats on racks, the other runs lean but loses runners to stock-outs.

Customer accounting: $\text{ending} = \text{beginning} + \text{new} - \text{lost}$ (10,000 + 2,000 − 1,000 = 11,000 at 90% retention).

**Gotcha:** Higher accounting profit with heavy working capital can be worth less than leaner profit with faster inventory turns (eight turns vs three on same revenue).

```mermaid
flowchart TB
  C[Customer projection] --> R[Revenue and profit]
  R --> W[Working capital]
  W --> CF[Free cash flow]
  CF --> NPV[Discount to present value]
```

## Customer-based business valuation
**Simple idea:** Two stores with \$1M revenue today diverge when loyalty differs: 80% retention vs 60% with same acquisition stacks customers into different cash streams.

Five-stage pipeline:
1. Project customers (beginning, acquisition, churn).
2. Revenue = customers × spend.
3. Operating profit (variable + fixed costs).
4. Free cash flow (tax, depreciation, working capital).
5. NPV = sum of discounted cash flows.

Online retailer (3-year video): 1,000 start, 500 new/year, 70% loyalty → customers 1,200, 1,340, 1,438; discounted value ≈ \$97,811.

Loyalty is the most sensitive knob: lifting 70% → 80% with \$50k/year programme raised 5-year NPV from \$185k to \$245k (+\$60k net).

## Market value from nine inputs
**Simple idea:** Market value equals PV of all future cash from the customer base, built from behaviour, unit economics and finance assumptions.

Three clusters:
- **Dynamics:** starting base, acquisition, loyalty/churn, acquisition cost.
- **Unit economics:** profit per customer, growth, cost escalation, tax.
- **Discipline:** discount rate, explicit forecast horizon.

Mechanics each period:

$$\text{lost} = (1 - \text{loyalty}) \times \text{beginning}$$
$$\text{ending} = \text{beginning} + \text{new} - \text{lost}$$

Deduct acquisition cost $= \text{new} \times \text{cost per acquisition}$ in the acquisition period.

Retailer A (75% loyalty) ends year one at 85,000; B (85%) at 95,000 from same 100,000 start and 10,000 acquired.

PV example: \$1.5M + \$1.8M + \$2.0M nominal sums to \$5.3M; at 10% discount → \$4.35M (time and risk matter).

Pitfalls: more customers ≠ more value if unprofitable; loyalty rate ≠ growth rate; linear acquisition forever ignores S-curve saturation.

## Acquisition vs loyalty economics
**Simple idea:** Growth is wins minus losses; both sides cost money and pay back over years, so spend only where incremental gross profit beats incremental cost.

5,000 + 1,200 acquired − 800 lost = 5,400 ending (net +400).

Four realities: diminishing returns, response ceilings, opportunity cost between budgets, multi-year horizon.

Four-step budget process: measure response → estimate customer value → compare marginal returns → equalise marginal returns across channels.

**Gotcha:** Chasing headcount or 95% loyalty at any price can destroy NPV.

## Response curves
**Simple idea:** Spend lifts acquisition or loyalty toward a ceiling; each extra dollar buys less.

$$\text{rate} = \text{ceiling} \times (1 - e^{-k \cdot \text{spend}})$$

Estimate responsiveness:

$$k = \frac{-\ln(1 - \text{rate}/\text{ceiling})}{\text{spend}}$$

SaaS example: \$120 spend, 85% loyalty, 92% ceiling → $k \approx 0.0215$. At \$180 spend → 90.1% loyalty (+5.1 points for +50% spend).

**Analogy:** Filling a bathtub: easy gains at first, rim defines the maximum no matter how hard you pour.

Linear extrapolation predicts rates above 100%; re-estimate $k$ and ceilings as competition shifts.

## Optimising spend with Solver
**Simple idea:** Model customers as a reservoir: acquisition spend fills the pool, loyalty spend plugs leaks; maximise NPV of annual profit, not raw customer count.

Per period (video baseline):
- 50,000 prospects, 5,000 customers, \$50 profit each before marketing, 10% discount rate.
- New $= \text{acquisition rate} \times (\text{market} - \text{customers})$.
- Kept $= \text{loyalty rate} \times \text{beginning}$.
- Average customers $= (\text{beginning} + \text{ending})/2$.
- Net profit $= \text{average} \times \$50 - \text{acquisition cost} - \text{loyalty cost}$.

Plan one (\$10/prospect, 5% conv., \$5 loyalty, 80%): year-one net ≈ −\$193,750; two-year NPV ≈ −\$285k.

Tripling loyalty spend to \$15 (95% loyalty) worsens NPV to ≈ −\$320k: margin cannot fund the spend.

Solver (maximise total NPV, budget constraints) may cut acquisition to \$3/prospect and set loyalty near \$6 for positive NPV in the illustration.

```mermaid
flowchart LR
  P[Prospects] -->|acquisition spend| A[Active customers]
  A -->|churn| L[Lost]
  A -->|loyalty spend| A
  A --> PROF[Profit and NPV]
```

Framework: estimate curves from logs → sensitivity on discount and margins → re-optimise as conditions change.

## Week 13 cheat sheet
| Pitfall | Fix |
| --- | --- |
| Revenue or profit as value | Discounted free cash flow |
| One-year inventory view | Multi-year NPV including availability |
| Today's revenue equality | Project churn and acquisition |
| Max marketing on one side | Equalise marginal returns |
| Linear response forever | Exponential ceiling model + Solver |


---

## Memorizing Tips & Mnemonics

### Vertical Acrostic: **V-A-L-U-E**
- **V**aluation = **F**uture **C**ash — A retailer is worth the **discounted** sum of future free cash flows (DCF)
- **A**nchor on **C**ustomers — **Customer-based valuation** builds firm value from acquisition, retention, and margin per customer
- **L**ink **9** **I**nputs — Market value flows from **9** core drivers (customer count, growth, churn, margin, CAC, capex, tax, WACC, terminal growth)
- **U**se **L**oyalty **E**conomics — Retaining existing customers is almost always cheaper than acquiring new ones
- **E**qualise **S**pend — Use **response curves + Solver** to split budget between acquisition and retention until marginal returns match

### Catchy Acronyms & Visual Hooks

| Concept | Mnemonic / Hook | Quick Meaning |
|---|---|---|
| **DCF Core** | **C-D-T** (*"Cash, Discount, Terminal"*) | Project **C**ash flows, **D**iscount by WACC, add **T**erminal value |
| **Acq vs Loyalty** | **CAC** vs **CLV** | Acquisition buys the stream; loyalty extends the stream |
| **Budget Split** | *Equal marginal bang per buck* | Shift ₹ from acquisition to retention (or vice versa) until $\Delta\text{Value}/\Delta\text{Spend}$ is equal |
| **9-Input Model** | *Customers $\rightarrow$ Cash $\rightarrow$ Enterprise Value* | Every operational lever (churn, margin, CAC) maps directly to share price |
