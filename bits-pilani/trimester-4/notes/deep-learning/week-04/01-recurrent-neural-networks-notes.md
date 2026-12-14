# Week 4: Recurrent Neural Networks and Sequence Modelling

## What you will learn
- Why order matters in data and why a plain feedforward network (MLP) cannot handle it.
- How an RNN keeps a hidden state, is unrolled through time, and shares weights.
- Why training breaks (exploding/vanishing gradients) and the fixes: clipping, truncated BPTT, gated cells.
- How LSTM, GRU and bidirectional RNNs work, and how encoder-decoder models led to attention.
- Which RNN configurations ship in real applications.

## Introduction to sequence modelling
![MLP limitations versus a recurrent feedback loop](diagrams/01-why-sequence-models.svg)

![Sequence to vector, vector to sequence and sequence to sequence](diagrams/02-sequence-paradigms.svg)

**Simple idea:** Some data only makes sense in order: "bank" means different things depending on its neighbours. We need a network that remembers what it has already seen.

**Analogy:** Reading a sentence one word at a time while keeping a running mental summary, versus being shown every word as an unordered pile of cards.

- Order carries meaning in text, audio (phonemes), time series (state relative to the previous one) and video (scrambled frames destroy the story).
- Three walls for an MLP:
  - Fixed input width (padding wastes compute, cropping loses information).
  - No memory: each sample is processed alone.
  - No parameter sharing: a pattern learned at position 1 is not reused at position 5.
- The fix is a feedback loop: hidden state $h_t$ carries history forward, one weight set is reused at every step, any sequence length works.

| Paradigm | Input -> output | Example |
| --- | --- | --- |
| Sequence to vector | whole sequence -> one vector | sentiment classification |
| Vector to sequence | one vector -> sequence | image captioning |
| Sequence to sequence | length A -> length B | translation, summarisation |

Arc of the field: MLP -> RNN -> LSTM -> Transformer.

## RNN architecture
![RNN folded and unrolled over time with shared U, W and V](diagrams/03-rnn-unrolled.svg)

**Simple idea:** At each step the network mixes the new input with its memory of the past, and writes the result back as the new memory.

**Analogy:** A note you rewrite after every page you read: new page plus old note gives the updated note.

- Update rule: $h_t = f(W h_{t-1} + U x_t)$, with $f$ = tanh or ReLU.
- Output at step $t$: through $V$ (projection of the hidden state to the prediction).

| Matrix | Role |
| --- | --- |
| $U$ | encodes the new input $x_t$ into hidden space |
| $W$ | transforms past memory $h_{t-1}$ (state to state) |
| $V$ | projects $h_t$ to the output |

- Unrolling: a sequence of $T$ steps becomes $T$ copies of the cell laid out left to right. This is a deep feedforward-style graph, so gradients can be computed across time.
- Weight sharing: the same $U, W, V$ at every step, so parameter count is fixed for any $T$ and patterns generalise across positions.

```mermaid
flowchart LR
  x1 --> h1 --> h2 --> h3 --> hT
  x2 --> h2
  x3 --> h3
  xT --> hT
```

**Gotcha:** Unrolling does not multiply parameters. Memory for activations does grow with $T$, parameters do not.

## Training RNNs
![Backpropagation through time and exploding, stable and vanishing gradient regimes](diagrams/04-bptt-gradient-regimes.svg)

![Gradient clipping and truncated BPTT](diagrams/05-clipping-and-truncated-bptt.svg)

**Simple idea:** To learn, errors must travel backwards through every time step. Passing through the same matrix again and again either blows the error up or squeezes it to nothing.

**Analogy:** Photocopying a photocopy of a photocopy: if each copy brightens slightly the picture saturates; if each dims slightly it disappears.

- Backpropagation through time (BPTT): run forward over $T$ steps, compute total loss, go backwards through the unrolled graph.
- Because $W$ is shared, its gradient is the sum of the partial derivatives at all $T$ steps.
- Memory grows linearly with $T$ (all intermediate states are stored).
- The gradient to an early state is a product of Jacobians:
  $\frac{\partial L}{\partial h_1} = \frac{\partial L}{\partial h_T} \prod (\frac{\partial h_t}{\partial h_{t-1}})$, with $T-1$ factors.
- Each factor contains $W$ and the activation derivative; the spectral radius $\rho(W)$ bounds its norm.

| Regime | Effect |
| --- | --- |
| $\rho(W) > 1$ | exploding gradients, updates diverge |
| $\rho(W) \approx 1$ | stable zone (needs careful init or an LSTM) |
| $\rho(W) < 1$ | vanishing gradients, early steps get no signal |

Two patches for the symptoms:
- Gradient clipping: if $\|g\| > \tau$, set $g \leftarrow \frac{\tau}{\|g\|} g$. Direction kept, magnitude capped. Typical $\tau$ is 1 to 5; smaller clips more aggressively; cost is one norm per step.
- Truncated BPTT: full forward pass, backward pass cut after $k$ steps, typically 20 to 200. Saves memory and time; dependencies longer than $k$ cannot be learned.

**Gotcha:** Clipping only cures explosion, not vanishing. Vanishing needs a structural fix (LSTM/GRU). Instability is structural, not a bug.

## LSTM networks
![LSTM cell with forget, input and output gates on the cell state](diagrams/06-lstm-cell.svg)

![Vanilla RNN memory fades while LSTM cell state persists](diagrams/07-rnn-vs-lstm-memory.svg)

**Simple idea:** Give the network a separate protected notebook (the cell state) that is only edited by small, controlled additions and erasures, so old facts survive.

**Analogy:** A conveyor belt running past three workers: one removes items, one places new items, one picks what to show; the belt itself is never squashed.

- Problem: a vanilla RNN dilutes early information at every step ("short term amnesia"); it effectively fades after about ten steps.
- Cell state $C_t$ (Hochreiter and Schmidhuber): runs along the sequence, touched only by linear operations.
- Three sigmoid gates (values in 0 to 1):

| Gate | Job | Detail |
| --- | --- | --- |
| Forget $f_t$ | what to erase | sigmoid on $x_t$ and $h_{t-1}$; near 0 forget, near 1 keep |
| Input $i_t$ | what to write | tanh makes candidate $\tilde{C}_t$, sigmoid picks what is worth writing |
| Output $o_t$ | what to expose | tanh on $C_t$, filtered by sigmoid, gives $h_t$ |

- Update: $C_t = f_t \cdot C_{t-1} + i_t \cdot \tilde{C}_t$.
- Why it works: the vanilla RNN multiplies the past by $W$ every step (decay); the LSTM adds the gated candidate, and a gradient crosses an addition without repeated multiplication.

**Gotcha:** The LSTM does not remove the Jacobian product by magic; the additive path (scaled by $f_t$) is what keeps the gradient from decaying exponentially.

## GRU and bidirectional RNNs
![GRU cell with reset and update gates](diagrams/08-gru-cell.svg)

![Bidirectional RNN with forward and backward hidden layers](diagrams/09-bidirectional-rnn.svg)

**Simple idea:** The GRU is a slimmer LSTM with two gates. A bidirectional RNN reads the sentence both forwards and backwards so each word sees its past and future.

**Analogy:** GRU: a pocket notebook instead of a full filing system. Bidirectional: reading a mystery twice, once normally and once from the last page, before judging a clue.

- LSTM cost: four gating matrices and many equations per step, slow on large data.
- GRU (Cho et al., 2014): no separate cell state, everything in $h_t$, two gates.

| Gate | Meaning |
| --- | --- |
| Update $z$ | how much past state to carry forward; near 1 preserve, near 0 overwrite with new data |
| Reset $r$ | how much past context to expose when computing candidate $\tilde{h}$ |

- Reset filters the past before it meets the input in the tanh that builds the candidate; update does the final linear interpolation. Fewer parameters, faster training, comparable power.
- Bidirectional RNN: two hidden layers, forward $1 \to T$ and backward $T \to 1$, combined at each $y_t$.
  - Example: in "the bank was muddy", "bank" is only resolved by the last word.
  - BiGRU: both directions with GRU cells. Used in translation encoders, named entity recognition, speech recognition.

**Gotcha:** Bidirectional models need the whole sequence first, so they cannot be used for streaming input.

## Sequence to sequence models
![Encoder, context vector and autoregressive decoder](diagrams/10-seq2seq.svg)

![Attention weights over encoder states give a context vector](diagrams/11-attention.svg)

**Simple idea:** One RNN reads the source and summarises it; a second RNN writes the target from that summary. Squeezing a long sentence into one summary loses detail, so we let the writer look back at the source.

**Analogy:** A translator who memorises a whole page then writes, versus one who glances back at the page for each word.

- Encoder reads tokens one by one; its final hidden state is the context vector.
- Decoder starts from that vector and generates autoregressively (each predicted word fed back) until the end-of-sequence token.
- Bottleneck: syntax, semantics and long-range structure squeezed into one fixed vector; performance drops sharply beyond about 20 tokens.
- Attention computes a fresh context at every decoding step, in three steps:

| Step | Quantity | What it is |
| --- | --- | --- |
| 1 | alignment scores $e_{ti}$ | small network scores encoder state $h_i$ against decoder state $s_t$ |
| 2 | weights $\alpha_{ti}$ | softmax of scores, sum to 1 |
| 3 | context $c_t$ | weighted sum of all encoder states |

- Alignments are learnable and differentiable, so training is end to end. Attention is the stepping stone to the Transformer.

```mermaid
flowchart LR
  A[Encoder RNN] --> B[Context vector] --> C[Decoder RNN]
  A -.->|attention: c_t each step| C
```

## Applications of RNNs
![Many-to-one and many-to-many RNN configurations](diagrams/12-rnn-applications.svg)

**Simple idea:** The same memory-carrying cell can be wired differently depending on whether the answer is one label, a stream of words, or a future number.

**Analogy:** One kitchen, different menus: the same stove can make a single dish or a long tasting menu.

| Configuration | Task | How it works |
| --- | --- | --- |
| Many to one | sentiment analysis | no output until the end; final hidden state scores the text, so late decisive words still count |
| Many to many (autoregressive) | text generation | each predicted token is the next input; autocomplete, chatbots, code assistants |
| Many to many | time series forecasting | prices, hourly grid load, temperature from history |

- Production uses gated cells: LSTM (input, forget, output gates, cell state) or GRU (update and reset gates; similar performance, faster training).

**Gotcha:** Vanilla RNNs are not deployable for long dependencies because of vanishing gradients; use LSTM or GRU.

## Quick recall
**Q:** Three limits of an MLP for sequences? **A:** Fixed input size, no memory, no parameter sharing.
**Q:** RNN update rule? **A:** $h_t = f(W h_{t-1} + U x_t)$, output via $V$.
**Q:** Why does unrolling not add parameters? **A:** The same $U, W, V$ are reused at every step.
**Q:** What does $\rho(W)$ decide? **A:** Above 1 gradients explode, below 1 they vanish.
**Q:** Two engineering fixes for training? **A:** Gradient clipping (threshold $\tau$ of 1 to 5) and truncated BPTT ($k$ of 20 to 200).
**Q:** Why is the LSTM update additive? **A:** $C_t = f_t C_{t-1} + i_t \tilde{C}_t$; gradients cross an addition without repeated multiplication.
**Q:** GRU versus LSTM? **A:** No cell state, two gates ($z$, $r$) instead of three plus cell, fewer parameters.
**Q:** What is the Seq2Seq bottleneck and its fix? **A:** One fixed context vector fails past about 20 tokens; attention gives a new $c_t$ per step.

## One-line summary
RNNs add a shared-weight hidden state to read sequences, gated cells (LSTM, GRU) fix vanishing gradients, and the fixed-vector bottleneck of Seq2Seq leads to attention.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**R-N-N** (Why RNNs beat MLPs)
- **R**euse weights ($U, W, V$) across every time step
- **N**ew input $x_t$ + past memory $h_{t-1}$ = updated state $h_t$
- **N**o fixed-width limit — handles any sequence length

**B-P-T-T** (Training & Gradient Fixes)
- **B**ackpropagate errors through the unrolled graph
- **P**roduct of $T-1$ Jacobians causes exploding ($\rho(W) > 1$) or vanishing ($\rho(W) < 1$) gradients
- **T**runcate backward pass at $k$ steps (20–200) to save memory
- **T**ame explosions with gradient clipping ($\|g\| > \tau$, $\tau \in [1, 5]$)

**F-I-O** (LSTM's 3 Sigmoid Gates)
- **F**orget ($f_t$): *Erase* old cell state ($0$ = drop, $1$ = keep)
- **I**nput ($i_t$): *Write* new candidate $\tilde{C}_t$ into $C_t$
- **O**utput ($o_t$): *Expose* filtered $\tanh(C_t)$ as $h_t$

**G-R-U** (Slimmer Gated Cell)
- **G**one is the separate cell state — everything lives in $h_t$
- **R**eset ($r$): Filters how much past $h_{t-1}$ enters candidate $\tilde{h}$
- **U**pdate ($z$): Blends old $h_{t-1}$ and new $\tilde{h}$ ($1$ = keep, $0$ = overwrite)

### Catchy Acronyms & Visual Hooks

| Concept | Memory Hook | Quick Rule |
| --- | --- | --- |
| **RNN Matrices ($U, W, V$)** | **U**pcoming, **W**alking back, **V**iewing out | **$U$** = input $x_t$, **$W$** = hidden-to-hidden $h_{t-1}$, **$V$** = output $y_t$ |
| **Spectral Radius $\rho(W)$** | **> 1 Boom, < 1 Gloom, $\approx$ 1 Room** | $>1$ explodes, $<1$ vanishes, $\approx 1$ gives room to learn |
| **Clipping vs. LSTM** | **Clip = Cap, Gate = Save** | Clipping only caps *explosions*; LSTM/GRU *additive* paths save *vanishing* gradients |
| **Bidirectional RNN** | **2-Way Street, No Live Stream** | Reads $1 \to T$ and $T \to 1$; needs the full sequence first |
| **Seq2Seq $\to$ Attention** | **1 Vector $\approx$ 20 Tokens Max** | Fixed context bottlenecks past ~20 tokens; Attention computes a fresh $c_t$ every step |
