# Week 5: Transformers and Self-Attention

## What you will learn
- Why recurrence became a bottleneck and how self-attention removes it.
- How scaled dot-product attention (Query, Key, Value), masking and multi-head attention work.
- How positional encoding gives an order-blind model a sense of position.
- How encoder and decoder blocks are built (residuals, layer norm, feed-forward, cross-attention).
- How the full Transformer is assembled, trained and used to generate tokens.

## Motivation for Transformers

![Recurrent chain versus all-to-all self-attention, with a 2017 to 2021 timeline](diagrams/01-recurrence-vs-attention.svg)

**Simple idea:** Reading word by word forces each step to wait for the last and makes early words fade. Let every word look at every other word at the same time instead.

**Analogy:** Passing a message down a line of people (whispers get garbled, and nobody can speak until the previous person finishes) versus everyone sitting in one room hearing each other directly.

- Pre-2017: RNN, LSTM, GRU read one token at a time; step $t$ needs step $t-1$.
- Two consequences: early information deteriorates over long sequences, and no parallelism (hardware sits idle).
- Gradients shrink exponentially across hundreds of steps, which cripples long-range learning.

| Recurrent layer | Self-attention layer |
| --- | --- |
| One token at a time | Every token attends to every other at once |
| Path length grows with distance | Path length of order 1 |
| Serial | Fully parallel |
| Gradients decay over hundreds of steps | One operation carries the whole sequence |

Timeline:
- 2017, Attention Is All You Need: recurrence discarded, global self-attention.
- 2018, BERT: bidirectional encoder, new marks on eleven NLP benchmarks, pre-train then fine-tune.
- 2019 to 2021: GPT-2 and GPT-3 (scaled decoders, emergent few-shot learning), ViT (image patches, 2020), AlphaFold 2 (proteins, 2021).

## The self-attention mechanism

![Scaled dot-product attention pipeline and causal mask before softmax](diagrams/02-self-attention.svg)

**Simple idea:** Each word asks a question, every word shows a label, and the best matches hand over their content. The word's new meaning is a blend of the contents it matched.

**Analogy:** A library: your query is what you are looking for, keys are labels on spines, values are the book contents you take away.

- Q, K, V are projections of the embedding matrix $X$ with three trained matrices: $Q = XW_q$, $K = XW_k$, $V = XW_v$.
- Formula: $\text{Attention}(Q,K,V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$.

| Step | What happens |
| --- | --- |
| 1 Project | $XW_q, XW_k, XW_v$ |
| 2 Score | $QK^T$: similarity of every query-key pair |
| 3 Scale | divide by $\sqrt{d_k}$ |
| 4 Normalise | row-wise softmax, rows sum to 1 |
| 5 Retrieve | weights times $V$ gives a context-aware vector per token |

- Why scale: as $d_k$ grows, dot products grow, softmax saturates and gradients vanish.
- Masked self-attention: add an upper-triangular mask of $-\infty$ before the softmax; future positions get weight exactly 0, so position $i$ sees only positions $0..i$. Needed because training feeds the whole target at once.

**Gotcha:** Scaling is by $\sqrt{d_k}$, not $d_k$. The mask is applied before the softmax, not after.

## Multi-head attention

![h parallel attention heads concatenated and projected by W_o](diagrams/03-multi-head-attention.svg)

**Simple idea:** One spotlight can only light one relationship. Use several spotlights, each tuned to a different kind of relationship, then combine them.

**Analogy:** A panel of specialists (a grammar expert, a pronoun expert, a topic expert) reading the same sentence and pooling notes.

- One head tends to peak on the single dominant connection and misses secondary ones.
- Run $h$ heads in parallel, each in a lower-dimensional subspace with its own $W_i^Q, W_i^K, W_i^V$.
- Typical specialisations: syntax (subject-verb agreement), coreference (pronoun to noun across long spans), semantic similarity.

```mermaid
flowchart LR
  X --> P[h sets of projections] --> A[h parallel attentions] --> C[concatenate: h x d_v] --> O[W_o back to d_model]
```

- Concatenate head outputs into width $h \cdot d_v$, then multiply by $W_o$ to return to $d_{model}$.
- More capacity without more depth.
- Used in BERT, GPT, T5, ViT (image patches), AlphaFold 2, and cross-attention in CLIP and Flamingo.

**Gotcha:** Heads add capacity side by side; they do not make the network deeper.

## Positional encoding

![Sinusoidal positional encoding added to embeddings, fast and slow waves](diagrams/04-positional-encoding.svg)

**Simple idea:** Attention ignores order, so we stamp each word with a unique position code before it enters the model.

**Analogy:** Numbered seat tickets handed to each audience member: the same person in a different seat gets a different ticket.

- Without it, "The dog chased the cat" and "The cat chased the dog" give the same attention distributions.
- Add a vector $PE_{pos}$ (size $d_{model}$) to each embedding element-wise: no extra layer.
- Sinusoidal: $PE_{(pos,2i)} = \sin(pos / 10000^{2i/d})$, and $PE_{(pos,2i+1)} = \cos$ of the same argument.
- Low dimensions oscillate fast (local structure); high dimensions slowly (broad structure).

| Property | Fixed sinusoidal | Trainable embedding |
| --- | --- | --- |
| Parameters | none | one vector per position |
| Length | extrapolates beyond training | capped, e.g. BERT 512 |
| Gaps | consistent across sequence | no guarantee |
| Used in | original Transformer | early BERT, GPT |

- Why sinusoids: deterministic, generalise in length, continuous and differentiable, offset $pos+k$ is a linear function of $pos$ (relative distance).
- Newer: RoPE (rotates Q and K; LLaMA, GPT-NeoX), ALiBi (linear bias on attention scores; BLOOM, MPT), YaRN and xPos (contexts beyond 100,000 tokens).

**Gotcha:** The encoding is added to embeddings, not concatenated. ALiBi adds to the scores, not the embeddings.

## The Transformer encoder block

![Encoder block with attention, feed-forward, residuals and layer norm](diagrams/05-encoder-block.svg)

**Simple idea:** Each layer lets tokens talk (attention), then lets each token think alone (feed-forward), with shortcuts so learning stays stable when stacked deep.

**Analogy:** A group meeting followed by individual desk work, repeated many rounds, with a copy of the original memo always kept attached.

- Encoder = $N$ identical layers, all tokens processed at once.
- Block: multi-head self-attention, Add and Norm, position-wise feed-forward, Add and Norm.
- Residual: $\text{output} = \text{Sublayer}(x) + x$, a gradient highway to early layers.
- Layer norm: subtract each token's own mean, divide by its standard deviation, then apply learnt $\gamma$ and $\beta$.
- Post-LN (original): normalise after residual addition. Pre-LN (modern deep models): normalise before the sublayer, smoother gradients.
- Feed-forward: two linear layers with ReLU or GELU between, inner width typically 4x; per token, no cross-token interaction.
- Dropout $p = 0.1$ at three places: after attention, after feed-forward, after positional encodings are added.
- Hierarchy: early layers local syntax, deeper layers semantics and long-range relations.

**Gotcha:** Layer norm works per token across features, not across the batch.

## The Transformer decoder block

![Decoder block with masked self-attention, cross-attention and feed-forward](diagrams/06-decoder-block.svg)

**Simple idea:** The decoder writes one word at a time, looking only at what it has already written and at the encoder's reading of the source.

**Analogy:** A translator writing a sentence while glancing back at the original text, with the rest of the page covered.

- Generation loop: start token -> "le" -> "chat" -> "dort", each output fed back, until end-of-sequence.
- Three sublayers: masked multi-head self-attention, cross-attention, feed-forward; each wrapped with residual and layer norm.

| Layer | Q from | K and V from | Purpose |
| --- | --- | --- | --- |
| Self-attention | same input | same input | context within a sequence |
| Masked self-attention | decoder | decoder, future set to $-\infty$ | no look-ahead in training |
| Cross-attention | decoder | encoder final output | anchors generation to source |

- Feed-forward ($d_{ff}$, ReLU or SwiGLU, back to $d_{model}$) acts like a key-value store of factual knowledge in deep stacks.
- Pre-norm plus skips make 96+ layer stacks trainable (GPT-3, LLaMA).
- Output: linear projection to a 30,000 to 50,000 logit vocabulary, softmax, then greedy, top-k or temperature sampling.

**Gotcha:** In cross-attention the query comes from the decoder, the keys and values from the encoder (not the reverse).

## The complete Transformer architecture

![Encoder memory feeding the decoder that predicts the next token](diagrams/07-full-transformer.svg)

**Simple idea:** Stack an encoder that reads the whole source with a decoder that writes the output, reusing one attention trick everywhere.

**Analogy:** A reader and a writer sharing a notebook: the reader fills it in once, the writer consults it at every word.

- Four pillars: sinusoidal positional encoding, multi-head attention, residual plus layer norm, position-wise feed-forward.
- Encoder x $N$ reads all at once; its output becomes memory for the decoder x $N$.
- One Q/K/V primitive, three jobs: self, masked self, cross attention; only the routing changes.
- Training: causal mask plus cross-entropy between the predicted distribution and the true token; loss for every token is computed in parallel, so scaling with data, parameters and compute is predictable.

```mermaid
flowchart LR
  S[Source + PE] --> E[Encoder xN] --> M[(memory K,V)]
  T[Target so far + PE] --> D[Decoder xN] --> L[Linear + softmax] --> W[next token]
  M --> D
```

## Quick recall
**Q:** Why did RNNs hit a wall? **A:** Sequential dependence blocks parallelism and gradients decay over long ranges.
**Q:** Write the attention formula. **A:** $\text{softmax}(QK^T/\sqrt{d_k})V$.
**Q:** Why divide by $\sqrt{d_k}$? **A:** Large dot products saturate the softmax and kill gradients.
**Q:** How does masking work? **A:** Future positions set to $-\infty$ before softmax, giving weight 0.
**Q:** Why multiple heads? **A:** Each head captures a different relationship; outputs concatenate to $h \cdot d_v$ then go through $W_o$.
**Q:** Why positional encoding? **A:** Attention is order blind; $PE_{pos}$ is added to embeddings.
**Q:** What does a residual connection do? **A:** $\text{Sublayer}(x) + x$ gives a gradient highway for deep stacks.
**Q:** Where do cross-attention Q, K, V come from? **A:** Q from the decoder, K and V from the encoder output.

## One-line summary
The Transformer replaces recurrence with parallel multi-head self-attention plus positional encoding, residual-normalised blocks, and an encoder-decoder stack that scales predictably.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**1. Scaled Dot-Product Attention Steps — `P-S-S-N-R` ("Please Send Some Nice Results")**
- **P**roject: Compute $Q = XW_q$, $K = XW_k$, $V = XW_v$
- **S**core: Multiply $QK^T$ for all-to-all similarity
- **S**cale: Divide by $\sqrt{d_k}$ so softmax doesn't saturate
- **N**ormalise: Apply row-wise softmax (after $-\infty$ causal mask if decoding)
- **R**etrieve: Multiply weights by $V$ to blend context

**2. Multi-Head Attention Flow — `P-A-C-O` ("PACO")**
- **P**roject: Split into $h$ lower-dimensional $W_i^Q, W_i^K, W_i^V$ subspaces
- **A**ttend: Run $h$ parallel attention heads (syntax, coreference, semantics)
- **C**oncatenate: Join outputs into width $h \cdot d_v$
- **O**utput: Multiply by $W_o$ back to $d_{model}$

**3. Positional Encoding — `A-S-F-D` ("A Seat For Data")**
- **A**dded: Element-wise to embeddings ($X + PE$), never concatenated
- **S**inusoidal: $\sin$ (even dims) and $\cos$ (odd dims) of $pos / 10000^{2i/d}$
- **F**requencies: Low dims oscillate fast (local); high dims slow (global)
- **D**eterministic: Extrapolates beyond training length with zero extra parameters

**4. Encoder Block — `A-R-F-R` ("ARF-R")**
- **A**ttention: Multi-head self-attention (tokens talk)
- **R**esidual + Norm: $\text{LayerNorm}(\text{Sublayer}(x) + x)$ (gradient highway)
- **F**eed-Forward: 2-layer MLP ($4\times$ inner width, per-token thinking)
- **R**esidual + Norm: Second skip + per-token LayerNorm

**5. Decoder Block — `M-C-F` ("My Cat Follows")**
- **M**asked Self-Attention: $-\infty$ on future tokens before softmax (no peeking)
- **C**ross-Attention: **Q** from decoder, **K & V** from encoder memory
- **F**eed-Forward: Per-token MLP + residual/norm, then vocab logits + softmax

---

### Catchy Acronyms & Visual Hooks

| Concept | Hook / Acronym | Memory Rule |
| --- | --- | --- |
| **Q, K, V** | **L**ibrary (**Q**uestion, **K**ey-label, **V**alue-book) | **Q** asks, **K** advertises, **V** delivers content |
| **Scaling** | **$\sqrt{d_k}$** ("Root before Softmax") | Divide by **$\sqrt{d_k}$** (not $d_k$) to stop vanishing gradients |
| **Masking** | **$-\infty$ Before Softmax** | Set future scores to $-\infty$ *before* softmax $\rightarrow$ weight $= 0$ |
| **Cross-Attention** | **D**ecoder **Q**ueries **E**ncoder (**DQE**) | **Q** = Decoder, **K, V** = Encoder output |
| **LayerNorm vs BatchNorm** | **T**oken **N**orm (**LN**) | LayerNorm normalises *per token across features*, not across the batch |
| **Pre-LN vs Post-LN** | **P**re-LN = **P**lain sailing | Modern deep stacks normalise *before* sublayers for smoother gradients |
