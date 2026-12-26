<!-- exam-notes-nav -->
[← Previous: Week 04](../week-04/exam-notes.md) | [Course Home](../README.md) | [Next: Week 06 →](../week-06/exam-notes.md)

---

# Week 5 — Transformers & Self-Attention (Exam Notes)

## 🎯 What you must be able to do
- Explain self-attention using Q, K and V.
- Calculate/interpret scaled dot-product attention.
- Explain multi-head attention, positional information and masking.
- Compare Transformer encoder and decoder blocks.

## Core concepts
- Self-attention lets each token read information from other tokens directly, avoiding recurrent step-by-step processing.
- Query (Q) asks what a token needs; Key (K) describes what another token offers; Value (V) carries its information.
- Scaled dot-product attention: similarity QKᵀ is divided by √d_k, softmax converts scores into weights, and weights combine V.
- **Multi-head attention** runs several attention operations in parallel in different representation subspaces, then concatenates and projects.
- Attention alone does not encode word order. Positional encodings/embeddings (sinusoidal, learned, RoPE, ALiBi) supply position information.
- **Causal mask** blocks future tokens by adding −∞ to forbidden attention scores.
- Encoder block: self-attention + feed-forward network, residuals and LayerNorm. Decoder adds masked self-attention and, in encoder-decoder models, cross-attention.

## Formula bank

$$
Attention(Q,K,V)=softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
$$

For a causal mask, future-position scores are set to −∞ before softmax.

## Exam-style prompts
1. Explain Q, K and V with an intuitive analogy.
2. Write the scaled dot-product attention equation and explain √d_k.
3. Why are positional encodings needed?
4. Compare self-attention and cross-attention.
5. Explain why causal masking is required for next-token training.

## Model answers
1. Query is the question, key is the matching label, value is the content returned when a key is relevant.
2. softmax(QKᵀ/√d_k)V. Scaling controls large dot products so softmax does not become overly peaked and gradients remain useful.
3. Self-attention is permutation-equivariant without position signals; position information tells the model token order.
4. Self-attention relates tokens within one sequence; cross-attention uses queries from one stream and keys/values from another (e.g. decoder to encoder output).
5. Without the mask, a token could see future target tokens and leak the answer during training.

## Common traps
- Q, K and V are learned projections, not three separate token streams by default.
- Multi-head means parallel attention subspaces, not multiple model layers.
- Decoder-only GPT uses causal self-attention; BERT-style encoders are bidirectional.

## Quick recall
Attention = compare Q with K, softmax weights, combine V. √d_k stabilises scores; position encoding restores order.

---

[← Previous: Week 04](../week-04/exam-notes.md) | [Course Home](../README.md) | [Next: Week 06 →](../week-06/exam-notes.md)
<!-- /exam-notes-nav -->
