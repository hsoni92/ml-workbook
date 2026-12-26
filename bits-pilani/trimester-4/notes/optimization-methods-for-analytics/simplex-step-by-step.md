# Simplex Method — Step by Step

A quick visual refresher for when the tableau, pivot element, row operations, or basic-variable swaps get confusing.

> **The whole method in one line:** choose the entering column → choose the leaving row → pivot → repeat until no negative coefficient remains in the objective row.

This walkthrough uses the common maximisation tableau convention where the objective equation is written as $Z-c_1x_1-c_2x_2=0$.

---

## The example

Maximise:

$$
Z=5x_1+4x_2
$$

Subject to:

$$
\begin{aligned}
2x_1+x_2&\leq 8\\
x_1+2x_2&\leq 8\\
x_1,x_2&\geq 0
\end{aligned}
$$

## Quick trick — Form the dual LP

For the common **primal maximisation** form

$$
\max Z=c^Tx
\quad\text{subject to}\quad
Ax\leq b,\quad x\geq0,
$$

the dual is

$$
\min W=b^Ty
\quad\text{subject to}\quad
A^Ty\geq c,\quad y\geq0.
$$

**Memory trick: rows become columns; columns become rows.**

1. **Objective:** Max becomes Min.
2. **Dual variables:** Create one dual variable for every primal constraint (every row of $A$).
3. **Dual constraints:** Create one dual constraint for every primal variable (every column of $A$).
4. **Transpose:** Turn each column of the primal coefficient matrix into a row in the dual constraints.
5. **RHS and objective coefficients swap:** Primal RHS $b$ becomes the dual objective coefficients; primal objective coefficients $c$ become the dual constraint RHS.
6. **Signs (for this standard form):** Primal $\leq$ constraints give dual variables $\geq0$; primal variables $\geq0$ give dual $\geq$ constraints.

### Apply the trick to this example

Primal:

$$
\max Z=5x_1+4x_2
$$

$$
\begin{aligned}
2x_1+x_2&\leq8\\
x_1+2x_2&\leq8\\
x_1,x_2&\geq0
\end{aligned}
$$

There are **2 primal constraints**, so create $y_1,y_2$. There are **2 primal variables**, so the dual has 2 constraints.

- Dual objective uses the primal RHS values: $\min W=8y_1+8y_2$.
- The $x_1$ column $(2,1)$ gives $2y_1+y_2\geq5$.
- The $x_2$ column $(1,2)$ gives $y_1+2y_2\geq4$.
- Since the primal constraints are $\leq$, $y_1,y_2\geq0$.

Therefore, the dual is

$$
\boxed{
\begin{aligned}
\min W&=8y_1+8y_2\\
2y_1+y_2&\geq5\\
y_1+2y_2&\geq4\\
y_1,y_2&\geq0
\end{aligned}
}
$$

**Exam shortcut:** Count first. Number of primal constraints = number of dual variables; number of primal variables = number of dual constraints.

> **Important:** This shortcut assumes the standard form shown above. If the primal has $\geq$ or $=$ constraints, or unrestricted variables, the dual signs and inequality directions change. Do not apply the sign rules blindly.

---

## Step 1 — Convert inequalities into equations

Add one slack variable for each $\leq$ constraint:

$$
\begin{aligned}
2x_1+x_2+s_1&=8\\
x_1+2x_2+s_2&=8
\end{aligned}
$$

Objective row:

$$
Z-5x_1-4x_2=0
$$

**Initial basic feasible solution (BFS):** set the decision variables to zero. The slack variables take the RHS values.

$$
x_1=x_2=0,\qquad s_1=s_2=8
$$

## Step 2 — Build the initial tableau

| Basic variable | $x_1$ | $x_2$ | $s_1$ | $s_2$ | RHS |
|---|---:|---:|---:|---:|---:|
| $s_1$ | 2 | 1 | 1 | 0 | 8 |
| $s_2$ | 1 | 2 | 0 | 1 | 8 |
| $Z$ | -5 | -4 | 0 | 0 | 0 |

**Important:** the leftmost column names the current basic variables. It changes when variables enter and leave the basis.

## Step 3 — First pivot: $x_1$ enters, $s_1$ leaves

### 3A. Choose the entering variable

Look across the objective row. The most negative coefficient is $-5$, under $x_1$.

<badge color="success">Entering variable: $x_1$</badge>

### 3B. Choose the leaving variable (minimum-ratio test)

Divide each RHS by its **positive** entry in the $x_1$ column:

| Row | Ratio | Result |
|---|---:|---:|
| $s_1$ | $8/2$ | **4** |
| $s_2$ | $8/1$ | 8 |

The smallest positive ratio is 4, so $s_1$ leaves.

<badge color="success">Leaving variable: $s_1$</badge>

### 3C. Identify the pivot element

Find the intersection of the entering column $x_1$ and leaving row $s_1$.

<badge color="success">Pivot element = 2</badge>

| Basic variable | $x_1$ | $x_2$ | $s_1$ | $s_2$ | RHS |
|---|---:|---:|---:|---:|---:|
| **$s_1$ ← leaving** | **2 ← PIVOT** | 1 | 1 | 0 | 8 |
| $s_2$ | 1 | 2 | 0 | 1 | 8 |
| $Z$ | -5 | -4 | 0 | 0 | 0 |

### 3D. Perform the row operations

**First:** divide the entire pivot row by 2, so the pivot becomes 1.

$$
R_1^{new}=R_1^{old}/2
$$

$$
R_1^{new}=[1,\ 0.5,\ 0.5,\ 0,\ 4]
$$

**Then:** make every other entry in the $x_1$ column zero. Use:

$$
R_i^{new}=R_i^{old}-
(\text{current entry in pivot column})R_1^{new}
$$

For the second row, the current entry is $+1$:

$$
R_2^{new}=R_2^{old}-1R_1^{new}
$$

For the objective row, the current entry is $-5$:

$$
R_Z^{new}=R_Z^{old}-(-5)R_1^{new}
=R_Z^{old}+5R_1^{new}
$$

### 3E. Tableau after the first pivot

| Basic variable | $x_1$ | $x_2$ | $s_1$ | $s_2$ | RHS |
|---|---:|---:|---:|---:|---:|
| **$x_1$ ← enters** | 1 | 0.5 | 0.5 | 0 | 4 |
| $s_2$ | 0 | 1.5 | -0.5 | 1 | 4 |
| $Z$ | 0 | -1.5 | 2.5 | 0 | 20 |

**Notice the swap:** $x_1$ replaces $s_1$ in the Basic column. $s_2$ stays.

**Check:** there is still a negative objective-row coefficient ($-1.5$), so we are not finished.

---

## Step 4 — Second pivot: $x_2$ enters, $s_2$ leaves

### 4A. Choose the entering variable

The most negative coefficient in the objective row is now $-1.5$, under $x_2$.

<badge color="success">Entering variable: $x_2$</badge>

### 4B. Minimum-ratio test

Use positive entries in the $x_2$ column:

| Row | Ratio | Result |
|---|---:|---:|
| $x_1$ | $4/0.5$ | 8 |
| $s_2$ | $4/1.5$ | **$8/3$** |

The smallest positive ratio is $8/3$, so $s_2$ leaves.

<badge color="success">Leaving variable: $s_2$</badge>

### 4C. Identify the pivot element

Intersection of the $x_2$ column and $s_2$ row:

<badge color="success">Pivot element = 1.5</badge>

### 4D. Perform the row operations

Divide the pivot row by 1.5:

$$
R_2^{new}=R_2^{old}/1.5
$$

$$
R_2^{new}=[0,\ 1,\ -1/3,\ 2/3,\ 8/3]
$$

Now clear the other entries in the $x_2$ column.

The first row has $+0.5$ in that column:

$$
R_1^{new}=R_1^{old}-0.5R_2^{new}
$$

The objective row has $-1.5$ in that column:

$$
R_Z^{new}=R_Z^{old}+1.5R_2^{new}
$$

### 4E. Final tableau

| Basic variable | $x_1$ | $x_2$ | $s_1$ | $s_2$ | RHS |
|---|---:|---:|---:|---:|---:|
| $x_1$ | 1 | 0 | $2/3$ | $-1/3$ | $8/3$ |
| **$x_2$ ← enters** | 0 | 1 | $-1/3$ | $2/3$ | $8/3$ |
| $Z$ | 0 | 0 | 2 | 1 | 24 |

**Second swap:** $x_2$ replaces $s_2$. The Basic column is now $x_1,x_2$.

## Step 5 — Read the answer and stop

There are no negative coefficients left in the objective row, so this tableau is optimal under our chosen convention.

The basic variables equal their RHS values. Non-basic variables are zero:

$$
\boxed{x_1=\frac{8}{3},\qquad x_2=\frac{8}{3}}
$$

$$
\boxed{Z_{\max}=24}
$$

---

## The one-page memory checklist

| What you need to do | Remember |
|---|---|
| Initial BFS | Set decision variables to 0; slack variables take RHS (for this standard setup). |
| Entering variable | Most negative coefficient in the objective row. |
| Leaving variable | Smallest non-negative ratio RHS ÷ positive pivot-column entry. |
| Pivot element | Intersection of entering column and leaving row. |
| Normalise pivot row | Divide the entire pivot row by the pivot element. |
| Clear pivot column | $R_i^{new}=R_i^{old}-(\text{column entry})R_{pivot}^{new}$. |
| Update Basic column | Entering variable replaces leaving variable. |
| Stop | No negative objective-row coefficients remain. |

### Three common mistakes to avoid

1. **Pivot element is not chosen separately.** It is the intersection after you have chosen entering and leaving variables.
2. **Do not divide every row by the pivot.** Divide only the pivot row; use row operations on the others.
3. **Do not keep $s_1,s_2$ in the Basic column forever.** Each entering variable replaces the leaving variable.

> **Convention note:** These entering/stopping rules apply to a maximisation tableau written with negative objective coefficients, $Z-c^Tx=0$. If your notes use a different objective-row convention, the signs/rules may be written differently.
