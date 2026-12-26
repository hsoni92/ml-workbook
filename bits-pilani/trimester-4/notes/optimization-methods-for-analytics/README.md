# Optimization Methods for Analytics

Crisp Feynman-style notes per teaching week, built from official module
class notes and video transcript PDFs.

**Simplex refresher:** [Simplex Method — Step by Step](simplex-step-by-step.md) — worked tableau, pivot selection, row operations, variable swaps, and stopping rule.

**Revision:** [Mind map](mind-map.md) — course arc, method picker, formula sheet. [Exam-solving guide](exam-solving-guide.md) — keyword-to-method map with steps and worked examples.

**Full-syllabus practice:** [Practice Paper 04](practice-paper-04.md), [Practice Paper 05](practice-paper-05.md), and [separate worked solutions](practice-papers-04-05-solutions.md). Each paper is 40 marks / 2 hours and together they cover Weeks 1–12.

**Exam prep:** [Formula sheet](FORMULA.md), [Exam tricks (Weeks 1-12)](EXAM-TRICKS.md), [Story-based learning](stories/Story-Based-Learning.md), [Official sample paper (Dec 2026)](sample-paper-official.md), practice sample papers
[01 (weeks 1-4)](sample-paper-01.md), [02 (weeks 5-8)](sample-paper-02.md), [03 (weeks 9-12)](sample-paper-03.md).

**Sources**

- Raw downloads: [raw/](raw/) (`Week N.zip`, `Optimization_Methods_for_Analytics_ModuleN_Class_Notes.pdf`)
- Organized transcripts and formatted class notes: [transcriptions/](transcriptions/) (`week-NN/`)

Regenerate transcriptions from raw:

```bash
python3 scripts/organize-oma-transcription-raw.py
```

## Weekly notes

**How the course flows.** The course asks one question: given many possible decisions, how do we pick the best one that is allowed? Weeks 1 to 3 set up the language (variables, objective, constraints) and solve the linear case with simplex, then read the prices hidden in the answer through duality. Weeks 4 to 6 drop the constraints and study smooth problems: calculus conditions on paper, then gradient descent and Newton's method when the equations are too large to solve by hand. Weeks 7 to 10 bring constraints back, one method at a time: quadratic programming with KKT conditions, gradient projection, reduced gradient, and primal-dual methods. Weeks 11 and 12 apply the same ideas to machine learning (LASSO) and then to the general convex case, which explains why the answers can be trusted. Read the weeks in order; each note opens by saying how it follows from the previous one.

| Week | Note |
| --- | --- |
| 1 | [Optimization Foundations](week-01/01-optimization-foundations-notes.md) |
| 2 | [Linear Programming](week-02/01-linear-programming-notes.md) |
| 3 | [Duality and Sensitivity](week-03/01-duality-and-sensitivity-notes.md) |
| 4 | [Unconstrained Optimization](week-04/01-unconstrained-optimization-notes.md) |
| 5 | [Gradient Descent](week-05/01-gradient-descent-notes.md) |
| 6 | [Newton's Method](week-06/01-newtons-method-notes.md) |
| 7 | [Quadratic Programming](week-07/01-quadratic-programming-notes.md) |
| 8 | [Gradient Projection](week-08/01-gradient-projection-notes.md) |
| 9 | [Reduced Gradient Methods](week-09/01-reduced-gradient-methods-notes.md) |
| 10 | [Primal-Dual Optimization](week-10/01-primal-dual-optimization-notes.md) |
| 11 | [LASSO and Regularisation](week-11/01-lasso-and-regularization-notes.md) |
| 12 | [Nonlinear and Convex Optimisation](week-12/01-nonlinear-convex-optimization-notes.md) |

Week 9 has module class notes only (no `Week 9.zip` in raw at present).
