# Week 4: Recurrent Neural Networks and Sequence Modelling

## Where this fits
Weeks 1 to 3 dealt with data that can be judged one example at a time: a feature vector in a feedforward network, or an image in a convolutional network (CNN). Many important signals do not work that way. A sentence, a waveform or a price history only makes sense when the items are read in order, and when the model remembers what came before. This week asks one question: how do we build a network that reads a sequence step by step and carries a memory of the past?

The answer is a chain of fixes. We start with the recurrent neural network (RNN), find that it is hard to train over long sequences, repair it with gated cells (LSTM and GRU), and then use these cells to translate between sequences of different lengths. The fixed-size summary that translation relies on turns out to be a bottleneck, and the cure for that bottleneck, attention, is the starting point of Week 5 (Transformers).

A running example runs through the whole note: reading the short sentence **"the bank was muddy"** and a product review such as **"the film was great"**. The first shows why order and future context matter; the second shows how a sequence becomes one label.

## What you will learn
- Explain why order carries meaning and why a plain feedforward network (multilayer perceptron, MLP) cannot read a sequence.
- Write the RNN update rule, unroll it through time, and explain why weight sharing keeps the parameter count fixed.
- Diagnose exploding and vanishing gradients from the spectral radius of the shared weight matrix, and apply gradient clipping and truncated backpropagation through time.
- Describe how the LSTM and GRU cells protect memory, and why a bidirectional RNN sees both past and future.
- Explain the encoder-decoder (Seq2Seq) design, its fixed-vector bottleneck and how attention removes it.
- Match many-to-one and many-to-many configurations to real applications.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Sequence | Items whose order matters | Words in a sentence |
| Hidden state $h_t$ | A vector summarising everything seen up to step $t$ | The running "memory" after reading "the bank" |
| Time step | One position in the sequence | Word 3 of 4 |
| Unrolling | Drawing the loop as one copy of the cell per time step | 4 words give 4 copies |
| BPTT | Backpropagation through time: training on the unrolled graph | Errors flow from the last word back to the first |
| Spectral radius $\rho(W)$ | Largest size of the eigenvalues of $W$; tells how much repeated multiplication by $W$ stretches or shrinks a vector | $\rho = 1.5$ stretches, $\rho = 0.5$ shrinks |
| Gate | A sigmoid output between 0 and 1 that scales how much of something passes | 0 blocks, 1 lets everything through |
| Cell state $C_t$ | The LSTM's protected memory lane | A long-lived fact such as the subject of a sentence |
| Context vector | One fixed-size summary of an input sequence | The encoder's final hidden state |
| Autoregressive | Each output is fed back as the next input | Generating text one word at a time |

## Part 1: Why sequences need a new kind of network

### Order carries meaning
A single data point is blind. The word "bank" means a deposit, a river edge or a turn depending only on its neighbours. The same holds elsewhere:

- **Text:** word order dictates meaning.
- **Audio:** a single isolated wave means little; phonemes and inflections only register across a time sequence.
- **Time series** (weather, sensors, markets): each state is defined by how it shifts from the previous one.
- **Video:** the story lives in the order of frames; scramble them and it is destroyed.

![MLP limitations versus a recurrent feedback loop](diagrams/01-why-sequence-models.svg)

### Three walls an MLP cannot climb
Take the sentence "the bank was muddy" and try to feed it to an MLP.

1. **Fixed input width.** An MLP needs a vector whose size is fixed before training. A 4-word sentence fed into a 10-slot network fails: padding wastes computation and cropping loses information.
2. **No memory.** Each sample is processed on its own, so the network handles word 2 as if word 1 never happened.
3. **No parameter sharing.** A pattern learned at position 1 is not reused when it appears at position 5, so nothing generalises across positions.

### The fix: a feedback loop
A recurrent layer feeds its own hidden state back in. In a feedforward network, data travels downstream once and the neurons are cleared for the next calculation. In a recurrent network, the hidden state $h_t$ packs up the history and carries it forward to meet the next token. One weight set is reused at every step, so any sequence length works with the same number of parameters.

### Three ways to use a sequence
Once the network can read a sequence, we can choose what goes in and what comes out.

![Sequence to vector, vector to sequence and sequence to sequence](diagrams/02-sequence-paradigms.svg)

| Paradigm | Input to output | Example |
| --- | --- | --- |
| Sequence to vector | A whole sequence in, one vector out | Sentiment of "the film was great" |
| Vector to sequence | One vector in, a sequence out | Image captioning |
| Sequence to sequence | Length A in, length B out | Translation, summarisation |

The arc of the field is MLP, then RNN, then LSTM, then Transformer. Simple RNNs have training weaknesses, mainly vanishing gradients, and that drove the LSTM and eventually the Transformer. Next we look at the basic RNN cell itself.

## Part 2: The RNN cell

### Hidden state and the update rule
The RNN looks like a feedforward network with arrows looping from the hidden layer back into itself. The activations computed at one step are kept and fed back alongside the next input. The loop is carried by the hidden state, a dense vector summarising everything seen since the sequence began:

$$h_t = f(W h_{t-1} + U x_t)$$

Here $x_t$ is the new input at step $t$, and $h_{t-1}$ is the stored state from the step before. $f$ is an activation such as tanh or ReLU. The output at step $t$ is read off through a third matrix $V$.

| Matrix | Role |
| --- | --- |
| $U$ | Encodes the new input $x_t$ into the hidden space |
| $W$ | Transforms the past memory $h_{t-1}$ (state to state) |
| $V$ | Projects the hidden state $h_t$ to the prediction |

Think of a note you rewrite after every page: the new page plus the old note gives the updated note. For "the bank was muddy", $h_3$ ("was") already contains traces of "the" and "bank".

### Unrolling and weight sharing
To train the network we unroll it: a sequence of $T$ steps becomes $T$ copies of the cell laid out left to right. This is a deep feedforward-style graph, so gradients can be computed across time, and it shows how an input at the start can influence the final prediction.

![RNN folded and unrolled over time with shared U, W and V](diagrams/03-rnn-unrolled.svg)

```mermaid
flowchart LR
  x1 --> h1 --> h2 --> h3 --> hT
  x2 --> h2
  x3 --> h3
  xT --> hT
```

All the copies use the same $U$, $W$ and $V$. So unrolling over hundreds of steps does not multiply the parameters, and a pattern learned at one position applies at every position. Activation memory does grow with $T$, because each step's values must be stored; the parameters do not.

Next we ask what happens when we try to train this unrolled graph on long sequences.

## Part 3: Training RNNs and why they struggle

### Backpropagation through time
RNNs are trained by backpropagation through time (BPTT). The forward pass runs over all $T$ steps and computes the total loss; BPTT then goes backwards through the unrolled graph. Because $W$ is shared, its gradient is the sum of the partial derivatives from every step. Each hidden state depends on the previous one, so a long chain of derivatives must be evaluated, and every intermediate state must be stored: memory grows linearly with $T$.

### A product that explodes or vanishes
The gradient reaching an early hidden state is a product of Jacobian matrices (matrices of partial derivatives), one for each step it passes through:

$$\frac{\partial L}{\partial h_1} = \frac{\partial L}{\partial h_T} \prod_{t=2}^{T} \frac{\partial h_t}{\partial h_{t-1}} \quad (T-1 \text{ factors})$$

Each factor contains $W$ and the derivative of the activation. With tanh, the spectral radius $\rho(W)$ bounds how much a factor stretches a vector. Over 100 tokens the factor is applied about 100 times, so a small deviation from 1 compounds.

![Backpropagation through time and exploding, stable and vanishing gradient regimes](diagrams/04-bptt-gradient-regimes.svg)

| Regime | What happens |
| --- | --- |
| $\rho(W) > 1$ | Gradients grow exponentially; updates diverge (exploding) |
| $\rho(W) \approx 1$ | Stable zone; needs careful initialisation or an LSTM |
| $\rho(W) < 1$ | Gradients shrink exponentially; early steps get no signal (vanishing) |

**Illustrative numbers.** Treat the product as a single scalar factor repeated. With factor 1.5 over 20 steps the gradient is scaled by $1.5^{20} \approx 3325$. With factor 0.5 over 20 steps it is scaled by $0.5^{20} \approx 0.000001$. The first wrecks the weight update; the second means the first words of a sentence teach the network almost nothing.

This is structural, not a bug: the same $W$ is multiplied again and again, so the instability follows from sharing.

### Two practical patches
- **Gradient clipping** handles explosions. If the gradient norm $\|g\|$ exceeds a threshold $\tau$, rescale it: $g \leftarrow \frac{\tau}{\|g\|} g$. The direction is kept and only the magnitude is capped. Typical $\tau$ is 1 to 5, and a smaller $\tau$ clips more aggressively. The cost is one norm per step. Example: $g = (6, 8)$ has $\|g\| = 10$; with $\tau = 5$ it becomes $0.5 \times (6, 8) = (3, 4)$.
- **Truncated BPTT** handles memory. The forward pass still covers the whole sequence, so long-range context survives in the hidden states, but the backward pass is cut after $k$ steps, usually 20 to 200. This saves memory and time, but dependencies longer than $k$ cannot be learned.

![Gradient clipping and truncated BPTT](diagrams/05-clipping-and-truncated-bptt.svg)

Clipping treats only the explosion symptom, and truncation merely limits cost. Neither fixes vanishing gradients. That needs a change to the cell itself, which is the LSTM.

## Part 4: Gated cells that remember: LSTM and GRU

### Short-term amnesia
Because the hidden state is rewritten at every step, early information is diluted. A vanilla RNN loses its usefulness after about ten steps: a clue on page one of a novel is gone by page two hundred. Gradients decay, the weights stop learning from distant inputs, and the model has "short-term amnesia".

### The LSTM: a protected memory lane
The long short-term memory (LSTM) network, by Hochreiter and Schmidhuber, adds the **cell state** $C_t$. It is a memory lane running along the whole sequence. Unlike the hidden state, which every operation modifies, the cell state is touched only by linear operations at controlled junctions, so information can travel hundreds of steps intact.

![LSTM cell with forget, input and output gates on the cell state](diagrams/06-lstm-cell.svg)

Three sigmoid gates (values between 0 and 1) police the lane.

| Gate | Question it answers | How |
| --- | --- | --- |
| Forget $f_t$ | What to erase? | Sigmoid on $x_t$ and $h_{t-1}$; near 0 forgets completely, near 1 keeps |
| Input $i_t$ | What to write? | Tanh builds candidate values $\tilde{C}_t$; sigmoid picks which are worth writing |
| Output $o_t$ | What to expose? | Tanh normalises $C_t$; the sigmoid filter passes the relevant part as $h_t$ |

The cell-state update is

$$C_t = f_t \cdot C_{t-1} + i_t \cdot \tilde{C}_t$$

**Numerical example.** Suppose one memory slot holds $C_{t-1} = 2$, the forget gate gives $f_t = 0.9$, the input gate gives $i_t = 0.5$ and the candidate is $\tilde{C}_t = 1$. Then $C_t = 0.9 \times 2 + 0.5 \times 1 = 2.3$. If the gate were $f_t = 0$ the old value would be wiped out and only the new candidate would remain.

### Why addition saves the gradient
In a vanilla RNN the past is multiplied by $W$ at every step, which causes the decay of Part 3. In the LSTM the past is scaled by $f_t$ and the gated candidate is then added. A gradient crosses an addition without being multiplied again and again, so the learning signal can reach deep into the past. The Jacobian product does not vanish by magic; the additive path, scaled by $f_t$, is what stops the exponential decay.

![Vanilla RNN memory fades while LSTM cell state persists](diagrams/07-rnn-vs-lstm-memory.svg)

### The GRU: a slimmer alternative
The LSTM works, but it needs four gating matrices and many equations per step, which can slow training on large data. The Gated Recurrent Unit (GRU), by Cho and colleagues in 2014, removes the separate cell state and works only through $h_t$, with two gates.

![GRU cell with reset and update gates](diagrams/08-gru-cell.svg)

| Gate | Meaning |
| --- | --- |
| Update $z$ | How much of the past state to carry forward; near 1 preserves memory, near 0 lets new data overwrite it |
| Reset $r$ | How much past context to expose when computing the candidate $\tilde{h}$ |

The reset gate filters the past before it meets the input inside the tanh that builds the candidate $\tilde{h}$. The update gate then sets the final blend by linear interpolation between the old state and the candidate. The result is stable gradients with fewer parameters, faster training and comparable power.

Both cells fix the memory of the forward direction. Next we ask what a model gains by also reading backwards.

## Part 5: Reading both ways and changing length

### Bidirectional RNNs
A standard RNN reads left to right, so the prediction at step $t$ sees only the past. In "the bank was muddy", the meaning of "bank" is not settled until the last word arrives. A bidirectional RNN runs two hidden layers at once: a forward pass from $1$ to $T$ for history, and a backward pass from $T$ to $1$ for future context. The two states are combined at each output $y_t$.

![Bidirectional RNN with forward and backward hidden layers](diagrams/09-bidirectional-rnn.svg)

Using GRU cells in both directions gives the **BiGRU**: full sequence awareness with a compact footprint. It is used in translation encoders (read the source before translating), named entity recognition (catch entity boundaries) and speech recognition (see both sides of a phoneme). The catch: the whole sequence is needed first, so bidirectional models cannot serve streaming input.

### Encoder-decoder (Seq2Seq)
Translating English to French changes both sentence structure and word count, so a single input-to-output pass is not enough. Neural machine translation uses an **encoder-decoder** pair:

- The **encoder** RNN reads the source token by token; its final hidden state is the **context vector**, a summary of the whole input.
- The **decoder** starts from that vector and generates output tokens autoregressively, each predicted word fed back as the next input, until an end-of-sequence token.

![Encoder, context vector and autoregressive decoder](diagrams/10-seq2seq.svg)

### The bottleneck and attention
The encoder must pack syntax, meaning and long-range structure into one fixed-size vector, like approximating a complicated function with a single point. Performance in vanilla Seq2Seq drops sharply beyond about 20 tokens: early tokens are forgotten, nested clauses cannot be held, and the decoder sees nothing but that one summary.

The fix mirrors a human translator, who looks back at specific source words while writing each target word. **Attention** computes a fresh context vector at every decoding step in three steps.

| Step | Quantity | What it is |
| --- | --- | --- |
| 1 | Alignment scores $e_{ti}$ | A small network scores how relevant each encoder state $h_i$ is to the decoder state $s_t$ |
| 2 | Attention weights $\alpha_{ti}$ | Softmax of the scores; they sum to 1 |
| 3 | Context vector $c_t$ | Weighted sum of all encoder states, recomputed at every step |

![Attention weights over encoder states give a context vector](diagrams/11-attention.svg)

```mermaid
flowchart LR
  A[Encoder RNN] --> B[Context vector] --> C[Decoder RNN]
  A -.->|"attention: new c_t each step"| C
```

The alignments are learnable and differentiable, so the whole system trains end to end. This idea is the stepping stone to the Transformer in Week 5.

## Part 6: RNNs in real applications
The same memory-carrying cell can be wired in different ways, depending on whether the answer is one label, a stream of words or a future number.

![Many-to-one and many-to-many RNN configurations](diagrams/12-rnn-applications.svg)

| Configuration | Task | How it works |
| --- | --- | --- |
| Many to one | Sentiment analysis | No output until the end; the final hidden state scores the text as positive, negative or neutral, so late decisive words still count ("the film was great") |
| Many to many (autoregressive) | Text generation | A seed token in, the next word predicted and fed back; autocomplete, chatbots, code assistants |
| Many to many | Time series forecasting | Prices, hourly grid load, temperature from history |

What makes all of these deployable is the same trio: a hidden state as running memory, one weight matrix reused at every step, and a gated cell. Vanilla RNNs cannot be deployed for long dependencies because of vanishing gradients. Production systems use the LSTM (input, forget and output gates with a cell state) or the GRU (update and reset gates; similar performance, faster training).

## How the pieces connect
```mermaid
flowchart LR
  A["MLP: no order, no memory"] --> B["RNN: hidden state, shared weights"]
  B --> C["Training: BPTT, gradients explode or vanish"]
  C --> D["Patches: clipping, truncated BPTT"]
  C --> E["Structural fix: LSTM, GRU"]
  E --> F["BiGRU: past and future"]
  E --> G["Seq2Seq: change of length"]
  G --> H["Fixed vector bottleneck"]
  H --> I["Attention, then Transformer"]
```

## Common mistakes
- Thinking unrolling multiplies parameters. It does not; activation memory grows with $T$, parameters do not.
- Using clipping to cure vanishing gradients. Clipping caps explosions only; vanishing needs LSTM or GRU.
- Saying the LSTM removes the Jacobian product. The additive path scaled by $f_t$ is what prevents exponential decay.
- Using a bidirectional RNN for streaming input. It needs the whole sequence first.
- Forgetting that truncated BPTT cannot learn dependencies longer than $k$.

## Quick recall
**Q:** Three limits of an MLP for sequences? **A:** Fixed input size, no memory, no parameter sharing.
**Q:** RNN update rule? **A:** $h_t = f(W h_{t-1} + U x_t)$, output via $V$.
**Q:** Why does unrolling not add parameters? **A:** The same $U, W, V$ are reused at every step.
**Q:** What does $\rho(W)$ decide? **A:** Above 1 gradients explode, below 1 they vanish.
**Q:** Two engineering fixes for training? **A:** Gradient clipping (threshold $\tau$ of 1 to 5) and truncated BPTT ($k$ of 20 to 200).
**Q:** Why is the LSTM update additive? **A:** $C_t = f_t C_{t-1} + i_t \tilde{C}_t$; gradients cross an addition without repeated multiplication.
**Q:** GRU versus LSTM? **A:** No cell state, two gates ($z$, $r$) instead of three plus a cell, fewer parameters.
**Q:** What is the Seq2Seq bottleneck and its fix? **A:** One fixed context vector fails past about 20 tokens; attention gives a new $c_t$ per step.

## One-line summary
RNNs add a shared-weight hidden state to read sequences, gated cells (LSTM, GRU) fix vanishing gradients, and the fixed-vector bottleneck of Seq2Seq leads to attention.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**R-N-N** (Why RNNs beat MLPs)
- **R**euse weights ($U, W, V$) across every time step
- **N**ew input $x_t$ + past memory $h_{t-1}$ = updated state $h_t$
- **N**o fixed-width limit: handles any sequence length

**B-P-T-T** (Training & Gradient Fixes)
- **B**ackpropagate errors through the unrolled graph
- **P**roduct of $T-1$ Jacobians causes exploding ($\rho(W) > 1$) or vanishing ($\rho(W) < 1$) gradients
- **T**runcate backward pass at $k$ steps (20 to 200) to save memory
- **T**ame explosions with gradient clipping ($\|g\| > \tau$, $\tau \in [1, 5]$)

**F-I-O** (LSTM's 3 Sigmoid Gates)
- **F**orget ($f_t$): *erase* old cell state (0 = drop, 1 = keep)
- **I**nput ($i_t$): *write* new candidate $\tilde{C}_t$ into $C_t$
- **O**utput ($o_t$): *expose* filtered $\tanh(C_t)$ as $h_t$

**G-R-U** (Slimmer Gated Cell)
- **G**one is the separate cell state: everything lives in $h_t$
- **R**eset ($r$): filters how much past $h_{t-1}$ enters candidate $\tilde{h}$
- **U**pdate ($z$): blends old $h_{t-1}$ and new $\tilde{h}$ (1 = keep, 0 = overwrite)

### Catchy Acronyms & Visual Hooks

| Concept | Memory Hook | Quick Rule |
| --- | --- | --- |
| **RNN Matrices ($U, W, V$)** | **U**pcoming, **W**alking back, **V**iewing out | **$U$** = input $x_t$, **$W$** = hidden-to-hidden $h_{t-1}$, **$V$** = output $y_t$ |
| **Spectral Radius $\rho(W)$** | **> 1 Boom, < 1 Gloom, $\approx$ 1 Room** | $>1$ explodes, $<1$ vanishes, $\approx 1$ gives room to learn |
| **Clipping vs. LSTM** | **Clip = Cap, Gate = Save** | Clipping only caps *explosions*; LSTM/GRU *additive* paths save *vanishing* gradients |
| **Bidirectional RNN** | **2-Way Street, No Live Stream** | Reads $1 \to T$ and $T \to 1$; needs the full sequence first |
| **Seq2Seq $\to$ Attention** | **1 Vector $\approx$ 20 Tokens Max** | Fixed context bottlenecks past ~20 tokens; attention computes a fresh $c_t$ every step |
