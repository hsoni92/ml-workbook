<!-- exam-notes-nav -->
[← Previous: Week 05](../week-05/exam-notes.md) | [Course Home](../README.md) | [Next: Week 07 →](../week-07/exam-notes.md)

---

# Week 6 — BERT, GPT & Large Language Models (Exam Notes)

## 🎯 What you must be able to do
- Compare encoder-only, decoder-only and encoder-decoder models.
- Explain MLM vs causal language modelling.
- Explain tokenisation, pretraining, prompting and hallucination.
- Calculate temperature-scaled probabilities and model weight memory.

## Core concepts
- **BERT / encoder-only:** bidirectional context; commonly trained with masked language modelling (MLM); strong for understanding/classification.
- **GPT / decoder-only:** causal left-to-right attention; trained to predict the next token; strong for generation.
- **Encoder-decoder:** encoder reads input, decoder generates output; useful for translation and summarisation.
- Tokenisers (BPE, WordPiece, SentencePiece) split text into tokens/subwords.
- Pretraining learns broad representations; supervised fine-tuning adapts behaviour to instructions/tasks. RLHF uses human preferences via a reward model and policy optimisation.
- Hallucination is fluent but unsupported or false output. Grounding, retrieval, source citations and evaluation reduce risk.
- Decoding: greedy, beam search, temperature, top-k and top-p change how tokens are selected.
- KV cache stores prior keys/values so autoregressive generation does not recompute the entire prefix at each step.

## Formula bank
Masked LM predicts masked tokens using left and right context; causal LM predicts the next token using only previous context.
Temperature softmax:

$$
p_i=\frac{e^{z_i/T}}{\sum_j e^{z_j/T}}
$$

Approximate weight memory:

$$
\text{Memory} = \text{parameters}\times\text{bytes per parameter}
$$

16-bit = 2 bytes; 4-bit = 0.5 bytes.

## Worked example
For logits [3,1], first-token probability at T=1 is e³/(e³+e¹) ≈ 0.881. At T=2 it is e^1/(e^1+1) ≈ 0.731. Higher temperature flattens the distribution.
A 7B model's weights need about 7×10⁹×2 = 14 GB at 16-bit, and 7×10⁹×0.5 = 3.5 GB at 4-bit (weights only; runtime needs more).

## Exam-style prompts
1. Contrast MLM and causal LM with examples.
2. Calculate the first-token probability for logits [3,1] at T=1 and T=2.
3. Define hallucination and give one mitigation.
4. Explain zero-shot, few-shot and chain-of-thought prompting.
5. Explain KV caching and estimate 7B model weight memory at 16-bit and 4-bit.

## Model answers
1. MLM masks a token and uses both left/right context (BERT); causal LM predicts the next token using only preceding tokens (GPT).
2. T=1: 0.881; T=2: 0.731. Higher temperature makes the distribution less peaked and outputs less deterministic.
3. Hallucination is fabricated/unsupported content; use retrieval grounding and verify against trusted sources.
4. Zero-shot gives instructions only; few-shot includes examples; CoT asks for intermediate reasoning before the answer.
5. KV cache reuses previous K/V projections. Weight memory is approximately 14 GB and 3.5 GB, respectively.

## Common traps
- MLM is not next-token prediction.
- Temperature changes probability sharpness, not the underlying learned logits.
- Weight memory is not total inference memory; KV cache and activations add overhead.
- RAG reduces unsupported answers but does not guarantee correctness.

## Quick recall
BERT = bidirectional understanding; GPT = causal generation. Higher T = flatter probabilities. KV cache saves recomputation.

---

[← Previous: Week 05](../week-05/exam-notes.md) | [Course Home](../README.md) | [Next: Week 07 →](../week-07/exam-notes.md)
<!-- /exam-notes-nav -->
