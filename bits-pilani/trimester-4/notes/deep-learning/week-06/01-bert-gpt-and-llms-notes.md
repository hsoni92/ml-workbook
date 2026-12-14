# Week 6: Transformer Variants, BERT, GPT and LLMs

## What you will learn
- How one Transformer blueprint splits into encoder-only, decoder-only and encoder-decoder families.
- How BERT (masked language modelling, next sentence prediction) and GPT (autoregressive completion) are trained and used.
- What scaling laws, Chinchilla and emergent abilities say about LLMs, and what alignment adds.
- How efficiency tricks (FlashAttention, sparse attention, MoE), subword tokenisers and decoding strategies work.
- How pre-train then fine-tune makes transfer learning cheap.

## Transformer design variants

![Attention masks for encoder-only, decoder-only and encoder-decoder models](diagrams/01-transformer-variants.svg)

**Simple idea:** The three model families use the same building blocks; they differ only in what each word is allowed to see.

**Analogy:** Reading an exam question with the whole page visible (encoder), writing an essay one word at a time without peeking ahead (decoder), or reading a passage then writing a summary (both).

- Shared innovations: self-attention, cross-attention, positional encoding.

| Family | Attention | Generates? | Built for | Examples |
| --- | --- | --- | --- | --- |
| Encoder-only | unmasked, fully bidirectional | no open-ended generation | classification, NER, extraction, search embeddings | BERT |
| Decoder-only | strictly causal | autoregressive, token by token | chat, code, creative writing | GPT, Llama |
| Encoder-decoder | bidirectional encoder plus cross-attention in decoder | managed autoregressive | translation, summarisation, QA | T5, BART |

- Choose by task: bidirectional for understanding, causal for generation, dual stack when one sequence must become another.

**Gotcha:** The families differ in masking and layout, not in the underlying attention or feed-forward layers.

## BERT and encoder-only models

![BERT masked language modelling pre-training then fine-tuning](diagrams/02-bert-mlm-and-finetuning.svg)

**Simple idea:** Hide some words and make the model guess them from both sides; this teaches it language without needing labels.

**Analogy:** A fill-in-the-blank exercise where you can read the words both before and after the gap.

- One-directional models meet "bank" before "river" or "deposit"; BERT reads both directions at once.
- Pre-training runs two objectives together:

| Objective | Task | Purpose |
| --- | --- | --- |
| MLM | hide 15% of tokens (mostly behind [MASK]); predict from both sides; other 85% is intact context | deep bidirectional understanding |
| NSP | is sentence B the real next sentence? half IsNext, half random NotNext | inter-sentence logic (QA, inference) |

- Why mask: a bidirectional model could otherwise read the answer it must predict.
- Phase 1 pre-training: BooksCorpus and English Wikipedia, over 3.3 billion words, expensive, once.
- Phase 2 fine-tuning: add a small task layer, train briefly on labelled data (minutes, not weeks).
- Reset benchmarks on classification, QA and NER from a single pre-training run.

**Gotcha:** BERT does not do open-ended generation; it is for comprehension.

## GPT and decoder-only models

![GPT autoregressive generation loop](diagrams/03-gpt-generation-loop.svg)

**Simple idea:** Treat every task as "continue this text": predict the next word, add it, repeat.

**Analogy:** Autocomplete on your phone, run over and over on its own output.

- Dropping the encoder drops cross-attention: one uniform stack, fewer components, scales well, all compute behind one objective.
- Loop: tokenise, embed plus positions, $N$ blocks of causal self-attention and feed-forward, project to logits, softmax, sample, append, repeat until stop or end-of-sequence.

```mermaid
flowchart LR
  A[Text to token IDs] --> B[Embeddings + positions] --> C[N causal blocks] --> D[Logits + softmax] --> E[Sample and append]
  E --> B
```

- Causal mask: before the softmax set entries with column $j >$ row $i$ to $-\infty$; after softmax they are exactly 0. Training sees the whole sequence in parallel yet looks only backward.

**Gotcha:** The mask goes on raw scores before softmax; masking after would not renormalise correctly.

## Introduction to LLMs

![Power-law loss scaling versus emergent abilities](diagrams/04-llm-scaling.svg)

**Simple idea:** Train a huge model to guess the next word over a huge amount of text; syntax, facts and reasoning pile up as a side effect.

**Analogy:** Reading a whole library and getting very good at finishing sentences, then being coached to be a polite assistant.

- Pre-training: trillions of tokens, predict next token, update by backpropagation. "The cat sat on the" ranks "mat" above "rug" or "roof".
- Scaling laws: test loss falls as a power law (straight line on log-log) with parameters $N$, data $D$ or compute $C$; small runs extrapolate.
- Chinchilla (DeepMind): scaling parameters alone gives undertrained models; data must scale with parameters, compute roughly $C = 6ND$.
- Emergent abilities: absent at small scale, then jump past a threshold (multi-step arithmetic, harder maths, in-context learning from prompt examples with no weight update). Open argument: partly an artefact of rigid accuracy metrics.
- Beyond scale: curated data beats noisy web text; SFT then RLHF turns an autocompleting base model into a helpful, safe assistant; the focus shifts to efficiency (inference cost, latency).

| Predictable | Not predictable |
| --- | --- |
| loss follows power law | emergent abilities (flat, then jump) |

**Gotcha:** Scaling laws predict loss, not capability.

## Advanced topics in transformers

![Quadratic attention cost, FlashAttention tiling and other efficiency techniques](diagrams/05-efficient-attention.svg)

**Simple idea:** Attention gets expensive on long inputs, mostly because moving data is slow, so clever tricks cut memory traffic or the work done.

**Analogy:** A cook who is limited by walking to the pantry, not by chopping speed: keep ingredients on the counter and fetch less.

- Standard attention is $O(T^2)$: doubling context quadruples memory. GPUs are memory-bandwidth bound, not compute bound (profiling: matrix multiplication 99% of operations but memory traffic 61% of runtime).

| Technique | What it does | Gain |
| --- | --- | --- |
| FlashAttention (2022) | tiles Q, K, V into blocks in on-chip SRAM; recomputes attention map in backward pass | exact attention, less memory traffic |
| Sparse attention (DSA, NSA) | top-$k$ tokens chosen at runtime, or fixed hierarchical local windows | shorter effective length |
| Mixture of Experts | router sends each token to one of several specialist feed-forward blocks | capacity without compute cost |
| Latent KV compression | downsample key-value cache to low-rank vector per token | less bandwidth in generation |

- Hybrid stacks interleave attention layers with linear-time layers such as state space models.

**Gotcha:** FlashAttention is exact, not an approximation.

## Tokenisation and vocabulary

![Word, subword and character tokenisation with BPE, WordPiece and SentencePiece](diagrams/06-tokenisation.svg)

**Simple idea:** Models need numbers, so text is cut into pieces: not whole words (too many) and not single letters (too long), but word fragments.

**Analogy:** LEGO bricks: a small set of bricks can build any word, including ones never seen.

- Word level: millions of words; rare terms and typos become out-of-vocabulary failures.
- Character level: no unknowns, but sequences explode and meaning dilutes.
- Trade-off: larger vocabulary gives shorter sequences but costs memory.

| Algorithm | Merge rule | Example | Used by |
| --- | --- | --- | --- |
| BPE | merge most frequent adjacent pair, repeat to target size | unhappiness -> un, happi, ness | GPT family |
| WordPiece | merge pair maximising likelihood (pointwise mutual information) | playing -> play, ##ing | BERT |
| SentencePiece | BPE or Unigram on raw Unicode stream, space as a character; reversible | no pre-tokenisation needed | T5, mBERT |

**Gotcha:** BPE and WordPiece rely on spaces for word boundaries, which fails in Chinese, Japanese and Thai; SentencePiece avoids this.

## Inference and decoding strategies

![Greedy, top-k, top-p, temperature and beam search decoding](diagrams/07-decoding-strategies.svg)

**Simple idea:** The model gives a probability for every possible next word; decoding is the rule for choosing one.

**Analogy:** Always ordering the top dish on the menu (greedy) versus rolling a loaded die weighted by how good each dish looks (sampling).

- Goal: find $y$ maximising $P(y \mid x)$, but search space is exponential, so all methods approximate.

| Strategy | How it picks | Suits |
| --- | --- | --- |
| Greedy | highest-scoring token each step | fast, myopic, repetitive |
| Beam search | keep $k$ hypotheses, score cumulatively, prune | reasoning, maths, factual code |
| Temperature | divide logits by $T$ before softmax | $T>1$ diverse, $T<1$ confident |
| Top-$k$ | sample from $k$ most probable tokens | prunes the long tail |
| Top-$p$ (nucleus) | smallest set with cumulative mass $\ge p$, about 0.9 | dialogue, creative; modern default |

- Top-$p$ beats fixed $k$: the pool shrinks when the model is sure and grows when unsure.
- Deterministic for reasoning and facts; stochastic for dialogue and stories.

**Gotcha:** Temperature changes the logits before softmax; it does not filter tokens (top-$k$ and top-$p$ do).

## Transfer learning using transformers

![Pre-train once then fine-tune with small task heads](diagrams/08-transfer-learning.svg)

**Simple idea:** Train once on a mountain of unlabelled text, then adapt cheaply to many tasks.

**Analogy:** A graduate who studied widely, then picks up a specific job in a few days of training.

- Before: static embeddings (Word2Vec) gave "bank" one vector regardless of context; RNNs could not parallelise or hold long context.
- Transformers rebuild each token from its surroundings at every layer, giving context-sensitive representations.
- Phase 1 pre-training: billions of unlabelled tokens, high cost, once (BERT, GPT, T5).
- Phase 2 fine-tuning: pre-trained weights plus a small task layer on a targeted labelled set; near state of the art in minutes on one GPU.
- One base serves classification, translation and QA.

**Gotcha:** Fine-tuning needs far less labelled data only because pre-training already learned language structure.

## Quick recall
**Q:** What separates encoder-only, decoder-only and encoder-decoder? **A:** What a token may see: bidirectional, strictly causal, or both with cross-attention.
**Q:** BERT's two pre-training objectives? **A:** MLM (hide 15% of tokens) and NSP (IsNext versus random NotNext).
**Q:** How does a decoder-only model do any task? **A:** Next-token completion in an autoregressive loop with a causal mask.
**Q:** What does Chinchilla say? **A:** Scale data with parameters; compute roughly $C = 6ND$.
**Q:** What is an emergent ability? **A:** One absent at small scale that jumps once a scale threshold is crossed, such as in-context learning.
**Q:** Why FlashAttention? **A:** Attention is memory-bound; tiling in SRAM gives exact attention with less memory traffic.
**Q:** BPE versus WordPiece versus SentencePiece? **A:** Most frequent pair (GPT); likelihood via PMI (BERT); raw Unicode, space-agnostic (T5, mBERT).
**Q:** Why top-$p$ over top-$k$? **A:** Its candidate pool adapts to model confidence.

## One-line summary
One Transformer blueprint yields BERT, GPT and T5 by changing visibility, scale plus alignment makes LLMs, and pre-train then fine-tune makes them reusable.

## Memorizing Tips & Mnemonics

### Vertical Acrostics (Read Down the Bold Letters)

#### 1. Transformer Families — **B-E-D** (What Each Model Sees)
- **B**idirectional **E**ncoder-only (**BERT**): sees **both** sides; built for understanding (classification, NER, QA).
- **E**ncoder-**D**ecoder (**T5 / BART**): **dual** stack with cross-attention; built for seq2seq (translation, summary).
- **D**ecoder-only (**GPT / Llama**): strictly causal; predicts **next** token one-by-one (chat, code).

#### 2. BERT Pre-Training — **M-A-S-K**
- **M**LM hides **15%** of tokens (mostly `[MASK]`) so the model cannot peek at the answer.
- **A**llows **bidirectional** context (reads left + right simultaneously).
- **S**entence pairs use **NSP** (50% `IsNext`, 50% random `NotNext`) for inter-sentence logic.
- **K**eeps **85%** of tokens intact as context, then **fine-tunes** in minutes with a small task head.

#### 3. GPT & Causal Masking — **L-O-O-P**
- **L**ogits from $N$ causal blocks pass through softmax, then sample and append.
- **O**nly looks backward: future columns ($j > i$) are set to **$-\infty$ before softmax** (so they become $0$ after).
- **O**ne uniform stack (no encoder, no cross-attention) scales cleanly.
- **P**redicts the next token autoregressively until stop or EOS.

#### 4. LLM Scaling & Alignment — **S-C-A-L-E**
- **S**caling laws: test loss drops as a **power law** (straight line on log-log) with $N$, $D$, $C$.
- **C**hinchilla rule: scale **data with parameters** ($C \approx 6ND$); big models on small data are undertrained.
- **A**bilities **emerge** suddenly past a threshold (e.g., in-context learning) — loss is predictable, capability jumps are not.
- **L**everage **SFT + RLHF** to turn a raw autocompleter into a helpful, safe assistant.
- **E**fficiency tricks (**FlashAttention** SRAM tiling, **MoE**, **Sparse**, **Latent KV**) cut memory traffic.

#### 5. Subword Tokenisation — **B-W-S**
- **B**PE (**GPT**): merges the **most frequent** adjacent pair.
- **W**ordPiece (**BERT**): merges the pair maximising **likelihood (PMI)**; marks continuations with `##`.
- **S**entencePiece (**T5, mBERT**): operates on **raw Unicode** (treats space as a character), no pre-tokenisation needed.

#### 6. Decoding Strategies — **G-B-T-K-P** ("**G**ood **B**ots **T**alk, **K**eep **P**olishing")
- **G**reedy: always picks the top token (fast, repetitive).
- **B**eam search: tracks $k$ hypotheses (best for maths, reasoning, factual code).
- **T**emperature: scales logits **before** softmax ($T < 1$ sharp/confident, $T > 1$ diverse); does **not** filter.
- **K** (Top-$k$): samples from the $k$ most likely tokens.
- **P** (Top-$p$ / Nucleus): smallest set with cumulative probability $\ge p$ (adapts to confidence; modern default).

---

### Catchy Acronyms & Quick Memory Hooks

| Concept | Hook / Acronym | One-Line Rule |
| --- | --- | --- |
| **MLM vs CLM** | **M**iddle vs **C**ausal | **MLM** (BERT) fills the **M**iddle using both sides; **CLM** (GPT) predicts **C**ausally left-to-right. |
| **Causal Mask Timing** | **B**efore **S**oftmax = **B**est | Set $j > i$ to $-\infty$ **before** softmax so probabilities renormalise to sum to $1$. |
| **FlashAttention** | **F**ast = **S**RAM, **E**xact | **Exact** attention (not an approximation); speeds up by tiling $Q, K, V$ in on-chip SRAM to cut memory traffic. |
| **Chinchilla** | $C \approx 6ND$ | Double parameters $N$? Double tokens $D$ too — don't starve a big model. |
| **Pre-train vs Fine-tune** | **M**ountain then **M**olehill | Pre-train once on a **mountain** of unlabelled text; fine-tune in **minutes** on a small labelled set. |
| **Deterministic vs Stochastic** | **B**eam = **B**rains, **P** = **P**ersonality | Use **Beam / Greedy** for facts & code; use **Top-$p$ + Temp** for chat & creative writing. |
