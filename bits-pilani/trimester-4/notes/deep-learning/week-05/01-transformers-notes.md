# Week 5: Transformers and Self-Attention

## Where this fits
Week 4 ended with a problem. Recurrent networks (RNN, LSTM, GRU) read a sequence one token at a time, so they are slow to train and their memory of early words fades. Attention, introduced at the end of Week 4 to fix the Seq2Seq bottleneck, let a decoder look back at any source word directly. This week asks: what if we drop recurrence completely and build the whole model out of attention?

The result is the Transformer (2017), the architecture behind almost everything in the remaining weeks: BERT and GPT (Week 6), Vision Transformers (Week 7) and the large language models that follow. We build it in the order a newcomer needs: why recurrence is replaced, how attention works, how several attention heads and position codes fix its gaps, and finally how encoder and decoder blocks are assembled.

A running example is the translation of **"the cat sleeps"** into French **"le chat dort"**, followed through every stage.

## What you will learn
- Explain why recurrence became a bottleneck and how self-attention removes it.
- Compute scaled dot-product attention from Query, Key and Value, and justify the $\sqrt{d_k}$ scaling and the causal mask.
- Describe multi-head attention and what each head adds.
- Explain why attention is order blind and how positional encoding repairs this.
- Assemble encoder and decoder blocks (residuals, layer norm, feed-forward, cross-attention) into the full Transformer and explain how it is trained and used to generate.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Token | One unit of input text (word or word piece) | "cat" |
| Embedding | A vector of numbers representing a token | 512 numbers for "cat" |
| Query (Q) | The question a token asks about other tokens | "Which words describe me?" |
| Key (K) | The label a token advertises to others | "I am a noun, an animal" |
| Value (V) | The content a token hands over when matched | The meaning of "cat" |
| Self-attention | Each token attends to every token in the same sequence | "sleeps" looks at "cat" |
| Head | One independent attention function | A syntax head |
| Positional encoding | A position code added to each embedding | Different codes for position 1 and 3 |
| Residual connection | Adding a layer's input to its output | $\text{Sublayer}(x) + x$ |
| Layer normalisation | Rescaling each token's features to a stable range | Per-token mean 0, spread 1 |
| Logits | Raw scores before softmax | One per vocabulary word |
| Autoregressive | Each output token is fed back as input for the next | "le", then "chat", then "dort" |

## Part 1: Why replace recurrence

### Reading one word at a time
Before 2017, sequence data went through RNNs, LSTMs and GRUs. They read like a person reads a book, one token at a time, carrying a hidden state. That creates a chain of sequential dependence: step $t$ needs the result of step $t-1$. Two consequences follow:

- **Early information deteriorates.** A word at the start reaches a word at the end only by passing through every hidden state in between, losing signal at each one.
- **No parallelism.** Modern hardware is built to compute many things at once. A recurrent model cannot feed it, because step $t$ cannot begin until $t-1$ finishes. Most of the compute sits idle.

Training is also unreliable: error signals travelling back through hundreds of steps shrink exponentially (the vanishing gradients of Week 4). As datasets grew to web scale, an elegant design became a fatal bottleneck.

![Recurrent chain versus all-to-all self-attention, with a 2017 to 2021 timeline](diagrams/01-recurrence-vs-attention.svg)

### What attention changes
The 2017 paper *Attention Is All You Need* discarded recurrence. Global self-attention lets every token attend to every other token at the same time, in one mathematical operation. Any two tokens are connected by a path of constant length (order 1), however far apart they are.

| Recurrent layer | Self-attention layer |
| --- | --- |
| One token at a time | Every token attends to every other at once |
| Path length grows with distance | Path length of order 1 |
| Serial: step $t$ waits for step $t-1$ | Fully parallel |
| Gradients decay over hundreds of steps | One operation carries the whole sequence |

What began as a translation paper spread quickly:

- 2018, BERT: a bidirectional encoder that set new marks on eleven NLP benchmarks and established the pre-train then fine-tune workflow.
- 2019 to 2021: GPT-2 and GPT-3 showed that scaled decoders gain emergent few-shot learning; ViT (2020) applied attention to image patches; AlphaFold 2 (2021) applied it to protein folding.

We now need to see how one attention operation actually works.

## Part 2: Self-attention

### Query, Key and Value
Think of a library search. The Query is the question you ask, a Key is the label on a book's spine that advertises what it holds, and a Value is the content you take away once a label matches. In self-attention every token plays all three roles at once: its Query asks which other words it should attend to, its Key advertises what it holds, and its Value carries the content it contributes.

These are not separate inputs. They are three projections of the same embedding matrix $X$ (one row per token), made with three trained weight matrices:

$$Q = XW_q, \quad K = XW_k, \quad V = XW_v$$

Training adjusts these matrices, which is how the model turns one static word embedding into three specialised representations.

### The scaled dot product
$$\text{Attention}(Q,K,V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

![Scaled dot-product attention pipeline and causal mask before softmax](diagrams/02-self-attention.svg)

| Step | What happens |
| --- | --- |
| 1 Project | Compute $Q$, $K$, $V$ from $X$ |
| 2 Score | $QK^T$ gives the similarity of every query-key pair |
| 3 Scale | Divide by $\sqrt{d_k}$ |
| 4 Normalise | Row-wise softmax; each row sums to 1 |
| 5 Retrieve | Multiply the weights by $V$ to get one context-aware vector per token |

**Why scale.** As the key dimension $d_k$ grows, raw dot products grow sharply. Large values push the softmax into saturation, where one weight is almost 1 and the rest almost 0, and the gradients vanish. Dividing by $\sqrt{d_k}$ keeps scores in a stable range.

**Worked example.** Suppose "sleeps" has a query that scores 4 against "cat" and 2 against "sleeps" itself, with $d_k = 4$ so $\sqrt{d_k} = 2$.

- Scale: $[4, 2] / 2 = [2, 1]$.
- Softmax: $e^2 = 7.389$, $e^1 = 2.718$, sum $= 10.107$, so weights are $[0.731, 0.269]$.
- Without scaling, softmax of $[4, 2]$ would give $[0.881, 0.119]$, already more peaked; at larger $d_k$ the effect grows.
- If the values are $v_{cat} = [1, 0]$ and $v_{sleeps} = [0, 1]$, the output for "sleeps" is $0.731 \times [1,0] + 0.269 \times [0,1] = [0.731, 0.269]$: mostly the meaning of "cat", which is what a verb needs to know.

### Masking: not reading ahead
When a model generates text, the whole target sequence is fed in at once during training. Without protection a token could simply look at the word it is asked to predict. **Masked self-attention** adds an upper-triangular mask of $-\infty$ to the scores before the softmax. After the softmax, future positions get weight exactly 0, so position $i$ sees only positions $0$ to $i$.

This gives one mechanism that tells every word about every other word. Two gaps remain: one attention function sees only one kind of relationship (Part 3), and it ignores order altogether (Part 4).

## Part 3: Multi-head attention

### Why one head is too narrow
Softmax pushes toward a distribution that concentrates on the single most dominant connection, so one attention function produces a sharply peaked pattern and misses secondary relationships. Yet a sentence carries several at once: grammar, pronoun reference and overall topic. One head is one spotlight.

### Several heads in parallel
The Transformer runs $h$ independent attention functions in parallel. The model's width is divided into lower-dimensional subspaces, each head having its own matrices $W_i^Q, W_i^K, W_i^V$, so the heads do not interfere. Typical specialisations observed:

- **Syntax:** subject-verb agreement, phrase boundaries.
- **Coreference:** linking a pronoun to its noun across a long span.
- **Semantics:** thematic similarity between distant items.

![h parallel attention heads concatenated and projected by W_o](diagrams/03-multi-head-attention.svg)

```mermaid
flowchart LR
  X --> P[h sets of projections] --> A[h parallel attentions] --> C["concatenate: h x d_v"] --> O["W_o back to d_model"]
```

The head outputs are concatenated into a wide matrix of width $h \cdot d_v$, then multiplied by a learned matrix $W_o$ to return to $d_{model}$. This blends the viewpoints into one representation. Heads add capacity side by side; they do not make the network deeper.

Multi-head attention is the engine of BERT, GPT and T5 (translation, summarisation, question answering). Vision Transformers apply it to flattened image patches; AlphaFold 2 uses it for relations between amino acids; CLIP and Flamingo use cross-attention to bridge text and image tokens.

## Part 4: Positional encoding

### Attention is order blind
Self-attention compares all tokens at once, so the relation between two words is the same whether they are adjacent or hundreds of pages apart. "The dog chased the cat" and "The cat chased the dog" give the same attention distributions, because weights come from content alone. Order must be injected explicitly, without bringing back the step-by-step bottleneck.

### Adding a position code
For each position a unique vector $PE_{pos}$ of size $d_{model}$ is generated and **added** element by element to the token embedding. No extra layer is needed, and the same word at different positions now has different combined vectors. The original design uses sine and cosine waves:

$$PE_{(pos,2i)} = \sin\left(\frac{pos}{10000^{2i/d}}\right), \qquad PE_{(pos,2i+1)} = \cos\left(\frac{pos}{10000^{2i/d}}\right)$$

![Sinusoidal positional encoding added to embeddings, fast and slow waves](diagrams/04-positional-encoding.svg)

Low dimensions oscillate quickly (local structure); high dimensions oscillate slowly (broad structure).

**Worked example.** Take $d = 4$ and position $pos = 1$. For $i = 0$: $\sin(1) = 0.841$, $\cos(1) = 0.540$. For $i = 1$ the divisor is $10000^{2/4} = 100$: $\sin(0.01) = 0.010$, $\cos(0.01) = 1.000$. So $PE_1 \approx [0.841, 0.540, 0.010, 1.000]$. The first pair changes fast with position, the second pair barely moves.

### Four reasons for sinusoids, and alternatives
Sinusoids are deterministic (no parameters), generalise to longer lengths, are smooth and differentiable, and encode relative distance because the code at $pos + k$ is a linear function of the code at $pos$.

| Property | Fixed sinusoidal | Trainable embedding |
| --- | --- | --- |
| Parameters | None | One vector per position |
| Length | Extrapolates beyond training | Capped, e.g. BERT at 512 |
| Gaps between positions | Consistent across the sequence | No guarantee |
| Used in | Original Transformer | Early BERT and GPT |

Newer schemes: **RoPE** rotates the Query and Key vectors (LLaMA, GPT-NeoX); **ALiBi** adds a linear position bias to the attention scores (BLOOM, MPT); **YaRN** and **xPos** support contexts beyond 100,000 tokens; relative encodings (Shaw and colleagues) feed token separation directly into attention.

With attention, several heads and position information in hand, we can assemble blocks.

## Part 5: The encoder and decoder blocks

### Encoder block
The encoder turns the input into a contextual representation by stacking $N$ identical layers, processing all tokens at once. Each layer has two sublayers, each followed by an Add and Norm step.

![Encoder block with attention, feed-forward, residuals and layer norm](diagrams/05-encoder-block.svg)

1. **Multi-head self-attention:** tokens talk to each other. Each token scores its relevance to every other.
2. **Position-wise feed-forward network:** each token then "thinks alone". Two linear layers with ReLU or GELU between, inner width typically 4 times larger; no interaction across tokens.

Two components keep deep stacks trainable:

- **Residual connection:** $\text{output} = \text{Sublayer}(x) + x$. This identity path is a gradient highway to early layers.
- **Layer normalisation:** subtract each token's own mean, divide by its standard deviation, then apply a learned scale $\gamma$ and shift $\beta$. It works per token across features, not across the batch. The original **Post-LN** normalises after the residual addition; modern deep models use **Pre-LN** (before the sublayer) for smoother gradients.

**Dropout** with $p = 0.1$ is applied after attention, after the feed-forward network, and after positional encodings are added. Stacking builds a hierarchy: early layers capture local syntax, deeper layers semantics and long-range relations.

### Decoder block
The decoder writes output one token at a time, feeding its previous tokens back, until an end-of-sequence token. For our example: start, then "le", then "chat", then "dort", each prediction becoming the next input. It conditions on two things: what it has already written, and the encoder's reading of "the cat sleeps".

![Decoder block with masked self-attention, cross-attention and feed-forward](diagrams/06-decoder-block.svg)

A decoder block has three sublayers, each with residual and layer norm: masked multi-head self-attention, cross-attention, feed-forward. The same attention primitive is used with different routing:

| Layer | Q from | K and V from | Purpose |
| --- | --- | --- | --- |
| Self-attention | Same input | Same input | Context within one sequence |
| Masked self-attention | Decoder | Decoder, future set to $-\infty$ | No look-ahead during training |
| Cross-attention | Decoder | Encoder final output | Keeps generation tied to the source |

In cross-attention the Query says what the decoder looks for next; the Keys and Values from the encoder supply the source information. The feed-forward stage (width $d_{ff}$, ReLU or SwiGLU, back to $d_{model}$) behaves in deep stacks like a key-value store of factual knowledge. Pre-norm plus skip connections make stacks of 96 or more layers trainable (GPT-3, LLaMA).

### From vectors back to words
At the top, a linear layer projects the hidden state to one **logit** per vocabulary word (typically 30,000 to 50,000). A softmax turns logits into a probability distribution over the next word. A token is picked by greedy decoding or by sampling with top-k or temperature, appended to the output, and the loop repeats.

## Part 6: The complete Transformer

![Encoder memory feeding the decoder that predicts the next token](diagrams/07-full-transformer.svg)

The design rests on four pillars, each with one job: sinusoidal positional encoding (order), multi-head attention (varied relationships), residual plus layer norm (stable deep stacking) and position-wise feed-forward networks (per-token non-linear processing).

The encoder ($N$ layers) reads the whole source at once; its output is handed to the decoder ($N$ layers) as memory, whose keys and values the decoder reads at every step. One Query, Key, Value primitive serves all three attention layers; only the routing changes.

```mermaid
flowchart LR
  S[Source + PE] --> E["Encoder xN"] --> M[("memory K,V")]
  T[Target so far + PE] --> D["Decoder xN"] --> L[Linear + softmax] --> W[next token]
  M --> D
```

**Training.** A causal mask forces the decoder to predict each token from earlier context only. At every position the hidden state is projected to a distribution over the vocabulary, and cross-entropy loss measures its divergence from the true token. Because the loss for all tokens is computed in parallel, training scales predictably with data, parameters and compute. That predictable scaling is why the Transformer became the default in language, vision and beyond.

## How the pieces connect
Recurrence is slow and forgetful, so attention connects every token directly (Part 1). Attention uses Q, K, V with scaling and masking (Part 2). One head is narrow, so we use several (Part 3). All this ignores order, so position codes are added (Part 4). Blocks with residuals and layer norm make it deep and trainable (Part 5), and stacking an encoder and a decoder gives the full model (Part 6). Week 6 shows what happens when you keep only the encoder (BERT), only the decoder (GPT), or scale up.

## Common mistakes
- Scaling by $d_k$ instead of $\sqrt{d_k}$.
- Applying the mask after the softmax; it goes before, as $-\infty$.
- Thinking more heads make the network deeper; they add width.
- Concatenating positional encodings; the original design adds them. ALiBi adds to the scores, not the embeddings.
- Swapping cross-attention roles: the query comes from the decoder, keys and values from the encoder.
- Applying layer norm across the batch; it is per token across features.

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

**1. Scaled Dot-Product Attention Steps: `P-S-S-N-R` ("Please Send Some Nice Results")**
- **P**roject: Compute $Q = XW_q$, $K = XW_k$, $V = XW_v$
- **S**core: Multiply $QK^T$ for all-to-all similarity
- **S**cale: Divide by $\sqrt{d_k}$ so softmax doesn't saturate
- **N**ormalise: Apply row-wise softmax (after $-\infty$ causal mask if decoding)
- **R**etrieve: Multiply weights by $V$ to blend context

**2. Multi-Head Attention Flow: `P-A-C-O` ("PACO")**
- **P**roject: Split into $h$ lower-dimensional $W_i^Q, W_i^K, W_i^V$ subspaces
- **A**ttend: Run $h$ parallel attention heads (syntax, coreference, semantics)
- **C**oncatenate: Join outputs into width $h \cdot d_v$
- **O**utput: Multiply by $W_o$ back to $d_{model}$

**3. Positional Encoding: `A-S-F-D` ("A Seat For Data")**
- **A**dded: Element-wise to embeddings ($X + PE$), never concatenated
- **S**inusoidal: $\sin$ (even dims) and $\cos$ (odd dims) of $pos / 10000^{2i/d}$
- **F**requencies: Low dims oscillate fast (local); high dims slow (global)
- **D**eterministic: Extrapolates beyond training length with zero extra parameters

**4. Encoder Block: `A-R-F-R` ("ARF-R")**
- **A**ttention: Multi-head self-attention (tokens talk)
- **R**esidual + Norm: $\text{LayerNorm}(\text{Sublayer}(x) + x)$ (gradient highway)
- **F**eed-Forward: 2-layer MLP ($4\times$ inner width, per-token thinking)
- **R**esidual + Norm: Second skip + per-token LayerNorm

**5. Decoder Block: `M-C-F` ("My Cat Follows")**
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
