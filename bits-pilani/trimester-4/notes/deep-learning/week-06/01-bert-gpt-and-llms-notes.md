# Week 6: Transformer Variants, BERT, GPT and LLMs

## Where this fits
Week 5 built the Transformer: self-attention, multi-head attention, positional encoding, and encoder and decoder blocks. That gave us one blueprint. This week asks how that single blueprint became the models people actually use: BERT, GPT, T5 and the large language models (LLMs) behind modern assistants. The answer has three parts: which blocks you keep and what each token is allowed to see, how much data and compute you train on, and how you make the result practical, that is, cheap to run, easy to feed text into, and easy to adapt.

Week 7 moves the same architecture from text to images (Vision Transformers). Week 12 returns to adapting LLMs through fine-tuning, retrieval and agents.

The running thread is one sentence, **"the bank by the river was muddy"**, and a short prompt, **"the cat sat on the"**. The first shows why context direction matters (BERT); the second shows next-word prediction (GPT, LLMs, decoding).

## What you will learn
- Choose between encoder-only, decoder-only and encoder-decoder models for a task.
- Explain how BERT (masked language modelling, next sentence prediction) and GPT (next-token completion) are trained and used.
- Break text into subword tokens with BPE, WordPiece and SentencePiece.
- State what scaling laws, Chinchilla and emergent abilities say about LLMs, and what alignment adds.
- Explain why attention is expensive and how FlashAttention, sparse attention, Mixture of Experts and latent KV compression help.
- Pick a decoding strategy (greedy, beam, temperature, top-$k$, top-$p$) and explain pre-train then fine-tune transfer learning.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Token | A piece of text the model reads (word or word fragment) | "un", "happi", "ness" |
| Vocabulary | The fixed list of tokens a model knows | 30,000 to 50,000 entries |
| Encoder-only / decoder-only | Model using only the Week 5 encoder or only the decoder | BERT / GPT |
| Causal mask | Blocks each token from seeing later tokens | Position 2 cannot see position 3 |
| Masked language modelling (MLM) | Hide some tokens and predict them from both sides | Fill the blank |
| Autoregressive | Predict next token, append it, repeat | Phone autocomplete |
| Pre-training / fine-tuning | Broad training on unlabelled text, then short task training on labelled data | Train once, adapt many times |
| Scaling law | Smooth rule linking loss to model size, data, compute | Straight line on a log-log plot |
| Emergent ability | Skill absent in small models that appears past a size threshold | In-context learning |
| SFT / RLHF | Supervised fine-tuning / reinforcement learning from human feedback | Turning an autocompleter into an assistant |
| Logits | Raw scores for every vocabulary word before softmax | One score per token |
| KV cache | Stored keys and values of earlier tokens, reused during generation | Avoids recomputing past tokens |

## Part 1: From text to tokens
Every model below starts the same way: text must become numbers, and the unit is the **token**. Choosing the unit is a design decision.

- **Word level:** one number per word. Human language has millions of words, and any rare term, technical word or typo at deployment becomes an out-of-vocabulary failure.
- **Character level:** no unknowns, but sequences become very long and meaning is spread across chains of letters.
- **Subword level:** the middle path. A compact fixed vocabulary that can represent any string without an unknown token. The trade-off is constant: a larger vocabulary gives shorter sequences but costs more memory.

![Word, subword and character tokenisation with BPE, WordPiece and SentencePiece](diagrams/06-tokenisation.svg)

| Algorithm | Merge rule | Example | Used by |
| --- | --- | --- | --- |
| BPE (Byte Pair Encoding) | Start from characters; repeatedly merge the most frequent adjacent pair until the target vocabulary size | unhappiness gives un, happi, ness | GPT family |
| WordPiece | Merge the pair that maximises language-model likelihood, scored by pointwise mutual information (PMI); mark word continuations with `##` | playing gives play, ##ing | BERT |
| SentencePiece | Run BPE or Unigram on a raw Unicode stream with the space treated as a character; fully reversible | No language-specific pre-tokenisation | T5, mBERT |

BPE began as a compression trick: scan the corpus, find the most frequent neighbouring pair, merge it into a new token, repeat. WordPiece replaces raw frequency with a statistical test, so merges are chosen for information value rather than repetition. BPE and WordPiece both rely on spaces to find word boundaries, which fails in Chinese, Japanese and Thai; SentencePiece avoids this by never splitting on spaces first, which is why it is the default for multilingual models.

With text turned into tokens, we can look at the three ways of arranging the Transformer to process them.

## Part 2: One blueprint, three families
The 2017 design rests on self-attention, cross-attention and positional encoding. The three model families do not introduce new mechanisms. They differ only in **what each token may see**.

![Attention masks for encoder-only, decoder-only and encoder-decoder models](diagrams/01-transformer-variants.svg)

| Family | Attention | Generates? | Built for | Examples |
| --- | --- | --- | --- | --- |
| Encoder-only | Unmasked, fully bidirectional | No open-ended generation | Classification, named entity recognition (NER), extraction, search embeddings | BERT |
| Decoder-only | Strictly causal | Autoregressive, token by token | Chat, code, creative writing | GPT, Llama |
| Encoder-decoder | Bidirectional encoder plus cross-attention in the decoder | Managed autoregressive | Translation, summarisation, question answering | T5, BART |

Think of an exam: reading a question with the whole page visible (encoder), writing an essay one word at a time without peeking ahead (decoder), or reading a passage and then writing a summary (both). Choose by task: bidirectional for understanding, causal for generation, the dual stack when one sequence must become another. The layers inside (attention, feed-forward) are the same in every family.

### BERT: the encoder-only model
A model reading left to right meets "bank" before it sees "river" in "the bank by the river was muddy", so it must guess the meaning from the past alone. BERT reads in both directions at once through the encoder stack, so every word is shaped by all the words around it.

![BERT masked language modelling pre-training then fine-tuning](diagrams/02-bert-mlm-and-finetuning.svg)

Bidirectional reading creates a training problem: a model that can look ahead would simply read the answer it must predict. BERT therefore trains on two objectives at the same time:

| Objective | Task | Purpose |
| --- | --- | --- |
| MLM | Randomly hide 15% of tokens (most behind a literal `[MASK]`), predict them from both sides; the other 85% is intact context | Deep bidirectional understanding |
| NSP (next sentence prediction) | Given sentences A and B, is B the real next sentence? Half the pairs are IsNext, half use a random NotNext sentence | Inter-sentence logic for question answering and inference |

For a 20-token sentence, MLM hides about 3 tokens and the other 17 stay visible. Training happens in two phases:

1. **Pre-training:** BooksCorpus and English Wikipedia, over 3.3 billion words. Expensive, done once.
2. **Fine-tuning:** add a small task layer on top and train briefly on labelled data: minutes, not weeks.

This reset the benchmarks for text classification, question answering and NER from a single pre-training run. BERT is a comprehension model and does not do open-ended generation.

### GPT: the decoder-only model
Classic systems used both stacks. As models grew to billions of parameters, a single stack of decoder blocks proved more efficient. Dropping the encoder also drops cross-attention, leaving one uniform column of blocks that scales well, has fewer distinct components and puts all compute behind one objective.

A decoder-only model treats every task as completion. Given a prompt, one forward pass predicts the next token; it is appended to the context; the longer sequence goes back in. This repeats until a stop condition or an end-of-sequence token.

![GPT autoregressive generation loop](diagrams/03-gpt-generation-loop.svg)

```mermaid
flowchart LR
  A[Text to token IDs] --> B[Embeddings + positions] --> C["N causal blocks"] --> D[Logits + softmax] --> E[Sample and append]
  E --> B
```

For "the cat sat on the", the model returns a probability over the vocabulary, picks (say) "mat", and the new input is "the cat sat on the mat".

**Causal mask.** Training feeds the whole sequence at once for efficiency, so step 2 must not see what step 3 contains. Before the softmax, every score where column $j >$ row $i$ is set to $-\infty$. After the softmax those entries are exactly 0, so attention looks strictly backward. The mask goes on the raw scores before the softmax, so that remaining weights renormalise to sum to 1.

We have two ways of training one blueprint. Both rely on the same pattern: learn broadly first, specialise later. That pattern is worth its own section.

## Part 3: Pre-train once, adapt many times

![Pre-train once then fine-tune with small task heads](diagrams/08-transfer-learning.svg)

Two limits held NLP back before this. Static embeddings such as Word2Vec gave "bank" one rigid vector regardless of context. RNNs could not be parallelised and lost context over long sequences, so large-scale general language training was unworkable.

Transformers fixed both. Multi-head self-attention rebuilds each token's representation from its surroundings at every layer, so "bank" carries whatever the nearby words make of it. Parallel processing makes huge training runs feasible. That makes **transfer learning** practical:

- **Phase 1, pre-training:** billions of unlabelled tokens, high cost, done once (BERT, GPT, T5).
- **Phase 2, fine-tuning:** keep the pre-trained weights, add a small task layer, train on a targeted labelled set. Near state of the art for a task such as sentiment analysis in minutes on one GPU.

One base model serves classification, translation and question answering. Fine-tuning needs little labelled data only because pre-training has already learned the structure of language. Pre-training one very large decoder is what produces an LLM, covered next.

## Part 4: Large language models
An LLM is a decoder-style Transformer pre-trained at very large scale on a single objective: predict the next token. A base model reads trillions of tokens from books, websites and open-source code, computes a vocabulary-wide distribution, and updates weights by backpropagation from its errors. For "the cat sat on the" it ranks "mat" well above "rug" or "roof". Repeated billions of times, syntax, facts and reasoning patterns accumulate in the weights.

![Power-law loss scaling versus emergent abilities](diagrams/04-llm-scaling.svg)

### Scaling laws and Chinchilla
Before a full training run, labs use **scaling laws**: as parameters $N$, data $D$ or compute $C$ rise, test loss falls as a power law, a straight line on a log-log plot. The line is reliable enough to extrapolate from cheap small runs.

DeepMind's **Chinchilla** study added a constraint: scaling parameters alone produces inefficient, undertrained models. To be compute-optimal, data must grow in proportion to parameters, with compute roughly

$$C \approx 6ND$$

For example, a model with $N = 10^9$ parameters trained on $D = 2 \times 10^{10}$ tokens needs about $6 \times 10^9 \times 2 \times 10^{10} = 1.2 \times 10^{20}$ operations (illustrative numbers). Doubling both $N$ and $D$ multiplies compute by 4.

### Emergent abilities
Scaling laws forecast loss, not capability. An **emergent ability** is absent in smaller models and appears once a scale threshold is crossed: multi-step arithmetic, harder mathematics, and in-context learning, where the model learns a new task from a few examples in the prompt with no weight update. The capability curve is nearly flat, then jumps. There is an open argument that emergence is partly an artefact of rigid accuracy metrics that hide slow, steady gains.

| Predictable | Not predictable |
| --- | --- |
| Test loss follows a power law in $N$, $D$ or $C$ | Emergent abilities (flat, then a jump) |

### Beyond raw scale
- **Data quality:** a smaller model trained heavily on curated data beats a larger one trained on noisy web text.
- **Alignment:** a base model autocompletes; it is not an assistant. Supervised fine-tuning (SFT) followed by reinforcement learning from human feedback (RLHF) shapes it into something helpful, safe and conversational.
- **Efficiency:** the focus has moved from "bigger is better" to "efficient is better", judged on inference cost, latency and deployment limits.

That last point leads directly to the next part: why running these models is expensive and what can be done about it.

## Part 5: Making Transformers affordable and usable

### The memory bottleneck
Standard attention costs $O(T^2)$ in sequence length $T$. At $T = 1000$ one head has $10^6$ scores; at $T = 2000$ it has $4 \times 10^6$. Doubling context quadruples memory. Profiling a modern GPU shows where the time goes: dense matrix multiplication is 99% of raw operations but memory traffic is 61% of runtime. The device is memory-bandwidth bound, not compute bound: fast arithmetic units idle waiting for data. So the tricks aim to move less data or do less work.

![Quadratic attention cost, FlashAttention tiling and other efficiency techniques](diagrams/05-efficient-attention.svg)

| Technique | What it does | Gain |
| --- | --- | --- |
| FlashAttention (2022) | Tiles Q, K, V into blocks that fit in fast on-chip SRAM; does not store the huge attention map and recomputes it from block metadata on the backward pass | Exact attention with far less memory traffic |
| Sparse attention (DSA, NSA) | Data-dependent: choose the top-$k$ tokens at runtime. Neural sparse: fixed hierarchical local windows | Shorter effective sequence length |
| Mixture of Experts (MoE) | A router sends each token to one of several specialist feed-forward blocks | Parameter capacity without the compute cost |
| Latent KV compression | Downsamples the key-value cache to a low-rank vector per token | Lower memory bandwidth during generation |

Hybrid stacks interleave standard long-context attention layers with linear-time layers such as state space models. Each idea attacks a different bottleneck: compute, memory bandwidth, or long-context efficiency. FlashAttention is exact, not an approximation: it trades cheap arithmetic for expensive memory traffic.

### Choosing the next token: decoding
A trained model does not hand over an answer; it gives a probability for every word in its vocabulary. **Decoding** is the rule for choosing from it. The ideal is a sequence $y$ maximising $P(y \mid x)$ for prompt $x$, but the search space grows exponentially with length, so every method approximates.

![Greedy, top-k, top-p, temperature and beam search decoding](diagrams/07-decoding-strategies.svg)

| Strategy | How it picks | Suits |
| --- | --- | --- |
| Greedy | Highest-scoring token every step | Fast but myopic and repetitive |
| Beam search | Keep $k$ hypotheses (beam width), score cumulatively, prune the rest | Reasoning, maths, factual code |
| Temperature | Divide logits by $T$ before the softmax | $T>1$ more diverse, $T<1$ more confident |
| Top-$k$ | Sample only from the $k$ most probable tokens | Prunes the chaotic long tail |
| Top-$p$ (nucleus) | Smallest set whose cumulative probability reaches $p$ (about 0.9) | Dialogue and creative text; modern default |

Greedy and beam search are deterministic and tend to give dull, repetitive text. Sampling methods add controlled randomness.

**Worked example.** Let three candidate tokens have logits $[2, 1, 0]$.

- $T = 1$: probabilities $[0.665, 0.245, 0.090]$.
- $T = 2$ (flatter): $[0.506, 0.307, 0.186]$, so unusual tokens gain odds.
- $T = 0.5$ (sharper): $[0.867, 0.117, 0.016]$, so the leader dominates.
- Top-$p$ with $p = 0.9$ at $T = 1$: cumulative sums are 0.665, then 0.910, which reaches 0.9, so the nucleus is the first two tokens.

A fixed $k$ is the weakness of top-$k$: when the model is confident it still admits low-probability tokens, and when it is unsure it cuts off valid ones. The top-$p$ pool shrinks when the model is sure and grows when it is not. Match the method to the task: deterministic for reasoning, maths and factual code; stochastic for dialogue and storytelling.

## How the pieces connect
```mermaid
flowchart LR
  T[Tokenise text] --> F{"What may a token see?"}
  F -->|both sides| B[BERT encoder-only]
  F -->|past only| G[GPT decoder-only]
  F -->|both plus bridge| S[T5 / BART]
  B --> P[Pre-train once, fine-tune]
  G --> L["Scale: LLMs, scaling laws, alignment"]
  L --> E[Efficiency: FlashAttention, MoE, sparse]
  L --> D[Decoding: temperature, top-k, top-p]
```
Tokens feed every model. Masking decides the family. Pre-training on unlabelled text then fine-tuning makes each family reusable, scaling the decoder family gives LLMs, and efficiency and decoding make them practical to serve.

## Common mistakes
- Believing the families use different layers. They differ in masking and layout, not in attention or feed-forward layers.
- Expecting BERT to generate open-ended text. It is for comprehension.
- Applying the causal mask after the softmax. It goes on raw scores before.
- Thinking scaling laws predict capability. They predict loss; abilities can jump.
- Treating FlashAttention as an approximation. It is exact.
- Treating temperature as a filter. It reshapes logits before softmax; top-$k$ and top-$p$ filter.
- Assuming BPE and WordPiece work without spaces; they do not for Chinese, Japanese or Thai.
- Thinking fine-tuning works with little data by itself. It works because pre-training already learned language.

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

#### 1. Transformer Families: **B-E-D** (What Each Model Sees)
- **B**idirectional **E**ncoder-only (**BERT**): sees **both** sides; built for understanding (classification, NER, QA).
- **E**ncoder-**D**ecoder (**T5 / BART**): **dual** stack with cross-attention; built for seq2seq (translation, summary).
- **D**ecoder-only (**GPT / Llama**): strictly causal; predicts **next** token one-by-one (chat, code).

#### 2. BERT Pre-Training: **M-A-S-K**
- **M**LM hides **15%** of tokens (mostly `[MASK]`) so the model cannot peek at the answer.
- **A**llows **bidirectional** context (reads left + right simultaneously).
- **S**entence pairs use **NSP** (50% `IsNext`, 50% random `NotNext`) for inter-sentence logic.
- **K**eeps **85%** of tokens intact as context, then **fine-tunes** in minutes with a small task head.

#### 3. GPT & Causal Masking: **L-O-O-P**
- **L**ogits from $N$ causal blocks pass through softmax, then sample and append.
- **O**nly looks backward: future columns ($j > i$) are set to **$-\infty$ before softmax** (so they become $0$ after).
- **O**ne uniform stack (no encoder, no cross-attention) scales cleanly.
- **P**redicts the next token autoregressively until stop or EOS.

#### 4. LLM Scaling & Alignment: **S-C-A-L-E**
- **S**caling laws: test loss drops as a **power law** (straight line on log-log) with $N$, $D$, $C$.
- **C**hinchilla rule: scale **data with parameters** ($C \approx 6ND$); big models on small data are undertrained.
- **A**bilities **emerge** suddenly past a threshold (e.g., in-context learning): loss is predictable, capability jumps are not.
- **L**everage **SFT + RLHF** to turn a raw autocompleter into a helpful, safe assistant.
- **E**fficiency tricks (**FlashAttention** SRAM tiling, **MoE**, **Sparse**, **Latent KV**) cut memory traffic.

#### 5. Subword Tokenisation: **B-W-S**
- **B**PE (**GPT**): merges the **most frequent** adjacent pair.
- **W**ordPiece (**BERT**): merges the pair maximising **likelihood (PMI)**; marks continuations with `##`.
- **S**entencePiece (**T5, mBERT**): operates on **raw Unicode** (treats space as a character), no pre-tokenisation needed.

#### 6. Decoding Strategies: **G-B-T-K-P** ("**G**ood **B**ots **T**alk, **K**eep **P**olishing")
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
| **Chinchilla** | $C \approx 6ND$ | Double parameters $N$? Double tokens $D$ too; don't starve a big model. |
| **Pre-train vs Fine-tune** | **M**ountain then **M**olehill | Pre-train once on a **mountain** of unlabelled text; fine-tune in **minutes** on a small labelled set. |
| **Deterministic vs Stochastic** | **B**eam = **B**rains, **P** = **P**ersonality | Use **Beam / Greedy** for facts & code; use **Top-$p$ + Temp** for chat & creative writing. |
