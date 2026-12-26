<!-- exam-notes-nav -->
[← Previous: Week 03](../week-03/exam-notes.md) | [Course Home](../README.md) | [Next: Week 05 →](../week-05/exam-notes.md)

---

# Week 4 — Recurrent Neural Networks (Exam Notes)

## 🎯 What you must be able to do
- Explain hidden state, unrolling and shared recurrent weights.
- Describe BPTT and vanishing/exploding gradients.
- Compare vanilla RNN, LSTM, GRU and bidirectional RNN.
- Identify sequence-to-sequence input/output patterns.

## Core concepts
- An RNN processes a sequence one step at a time. The **hidden state** h_t carries information from earlier steps; the same cell weights are reused at each time step.
- **Unrolling** draws the recurrence across time. **BPTT** applies backpropagation through the unrolled steps.
- Repeated multiplication through recurrent weights can cause vanishing or exploding gradients. Gradient clipping limits exploding gradients; truncated BPTT limits the backpropagation window.
- **LSTM** has a cell state and forget, input and output gates. The additive cell-state path helps preserve long-term information.
- **GRU** is simpler, using update and reset gates; it has no separate cell state.
- **Bidirectional RNN** reads sequence in both directions; useful when the full input is available.
- Sequence patterns: many-to-one (sentiment), one-to-many (caption generation), many-to-many (translation/tagging).

## Formula bank
A simplified recurrence:

$$
h_t=f(W_{hh}h_{t-1}+W_{xh}x_t+b)
$$

Discount nothing here: RNN shares W across time, not independent weights per position.

## Exam-style prompts
1. What does hidden state represent, and why are weights shared?
2. Explain BPTT and why gradients vanish or explode.
3. Compare LSTM and GRU gates.
4. Give one many-to-one and one many-to-many example.
5. Why is a bidirectional RNN unsuitable for strictly real-time future-blind prediction?

## Model answers
1. Hidden state is a learned summary of preceding inputs; shared weights allow the same transition rule at every time step and handle variable-length sequences.
2. BPTT applies the chain rule through time; repeated derivatives can shrink toward zero or grow rapidly. Clip exploding gradients and use gated cells for long dependencies.
3. LSTM has forget/input/output gates and a separate cell state; GRU combines control into update/reset gates and is usually simpler.
4. Sentiment classification is many-to-one; sequence tagging or translation is many-to-many.
5. It uses future context, which is unavailable at the moment a real-time prediction must be made.

## Common traps
- RNN hidden state is not the same as the model's weights.
- BPTT is backpropagation through time, not a different optimiser.
- LSTM has a cell state; standard GRU does not.

## Quick recall
RNN carries state; LSTM protects it with gates; GRU is lighter. Main issue: serial processing and long-range gradient flow.

---

[← Previous: Week 03](../week-03/exam-notes.md) | [Course Home](../README.md) | [Next: Week 05 →](../week-05/exam-notes.md)
<!-- /exam-notes-nav -->
