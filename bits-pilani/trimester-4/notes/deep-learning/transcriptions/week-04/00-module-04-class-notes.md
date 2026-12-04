# Module 4: Recurrent Neural Networks and Sequence Modelling

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Seven topics in three parts, following the module's four lessons. Each part assumes the one before it.
- **Part A.** Sequence modelling and RNN architecture · Lesson 1
  - **1.** Introduction to sequence modelling: why order carries meaning
  - **2.** RNN architecture: hidden state, unrolling, weight sharing
- **Part B.** Training RNNs and long short term memory · Lesson 2
  - **3.** Training RNNs: BPTT, gradient instability and its two fixes
  - **4.** LSTM networks: the cell state, three gates, additive updates
- **Part C.** Gated variants, Seq2Seq and applications · Lessons 3 and 4
  - **5.** GRU and bidirectional RNNs: fewer gates, context from both sides
  - **6.** Sequence to sequence models: the bottleneck that produced attention
  - **7.** Applications of RNNs: configurations that ship in production

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
This module gives neural networks a sense of time. It opens with the reason a feedforward network cannot read a
sentence, a waveform or a price series, and closes with the recurrent architectures that run in production behind
autocomplete, sentiment scoring and load forecasting.
The narrative is a chain of fixes. A multilayer perceptron has a fixed input width, no memory and no way to reuse a
pattern it learned at one position, so the recurrent cell adds a hidden state and shares one set of weights across
every step. Unrolling that cell makes it trainable, and training exposes the next problem: a product of Jacobians
whose growth is governed by the spectral radius of the shared matrix W, which either explodes or vanishes.
Gradient clipping and truncated backpropagation through time patch the symptoms; the LSTM cell state and the
GRU's two gates fix the structure. Bidirectional layers add future context, encoder decoder models handle a change
of length, and the fixed size context vector they depend on is the bottleneck that produced attention, and with it the
Transformer.

### Learning objectives
By the end of this module, you will be able to:
1. Explain why sequential data defeats feedforward networks, and distinguish the sequence to vector, vector to sequence and sequence to sequence paradigms.
2. Describe the recurrent update rule, unrolling through time, and weight sharing across the matrices U, W and V.
3. Analyse backpropagation through time, diagnose exploding and vanishing gradients from the spectral radius of W, and apply gradient clipping and truncated BPTT.
4. Explain how the LSTM cell state and its forget, input and output gates, and the GRU's two gate simplification, restore learning over long ranges.
5. Describe encoder decoder and attention based sequence to sequence models, and map many to one and many to many configurations onto production applications.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Sequential domains, the three MLP limits, the feedback loop, three paradigms                                                            RNN architecture | 1 · Sequence modelling and | LO 1 |
| 2 | Hidden state as running memory, the update rule, unrolling, weight sharing                                                              RNN architecture | 1 · Sequence modelling and | LO 2 |
| 3 | BPTT, the Jacobian product, spectral radius, clipping, truncated BPTT                                                                 networks | 2 · Training RNNs and LSTM | LO 3 |
| 4 | Short term amnesia, the cell state highway, three gates, additive updates                                                              networks | 2 · Training RNNs and LSTM | LO 4 |
| 5 | GRU update and reset gates, bidirectional passes, the BiGRU architectures and Seq2Seq | 3 · Advanced RNN | LO 4 |
| 6 | Encoder decoder, the fixed length bottleneck, alignment, attention architectures and Seq2Seq | 3 · Advanced RNN | LO 5 |
| 7 | Many to one and many to many, sentiment, generation, forecasting | 4 · Applications of RNNs | LO 5 |

## Introduction to Sequence Modelling

### Part A: Lesson 1
*Topic 1 of 7 · Serves learning objective 1*

### The world arrives in order
A single data point is blind. The word bank means a deposit, a riverside or a turn depending only on what sits either
side of it, and a static model assumes items can be judged without that context.
Four domains make the point. In text the ordering of words dictates meaning. In audio an isolated wave carries no
semantic weight, because phonemes and inflections register only across an exact temporal sequence. In time
series data, weather, sensor metrics and markets are defined by how each state shifts relative to the one before. In
video the narrative lives in the arrangement of frames: scramble them and the data is destroyed.

### Three walls a multilayer perceptron cannot climb
First, a fixed input dimension. An MLP demands a feature vector whose size is settled before training, so a five
word sentence fed to a ten slot network fails; padding wastes computation and cropping loses information. Second,
a complete absence of memory: every sample is processed independently, so the network treats step two as
though step one never happened. Third, no parameter sharing, so a pattern learned at position one cannot be
reapplied when it reappears at position five. That inability to generalise across temporal positions is what makes the
architecture unviable for sequences.
> *FROZEN IN TIME, OR AWARE OF IT: THE ONE STRUCTURAL CHANGE THAT SEPARATES THE TWO*
> *FEEDFORWARD MLP                                                        RECURRENT LAYER*
Data travels downstream once                                           A loop feeds the hidden state back in
Fixed input width settled before training                       →      h t carries the whole history forward
No memory: each sample processed alone                                 One weight matrix reused at every tick
No sharing: position 1 teaches position 5 nothing                      Any length of sequence, same parameter count
Sequence to vector          A whole review in, one fixed size vector out: classification and sentiment
Vector to sequence          One static vector such as an image embedding in, a stream of text out: image captioning
Sequence to sequence        One length in, another length out: summarisation and machine translation
> *WHY STATIC MODELS FAIL, DOMAIN BY DOMAIN*
Text ordering fixes meaning · audio phonemes exist only across time · time series states are defined relative to yesterday · video
scrambled frames destroy the narrative
*Figure 1.1 The three limits of a feedforward network, the loop that removes them, and the three sequence paradigms the loop makes*
possible.

### The feedback loop, and three paradigms
The structural breakthrough is a single loop. In a feedforward pipeline data travels downstream once and the
internal neurons are cleared for the next calculation. In a recurrent model the output at any step is sensitive to the
whole history of inputs, because the hidden state h t acts as an information highway that packs up past context and
passes it forward to meet the next token. Because the network reuses one weight matrix at every tick, it handles
sequences of arbitrary length, which yields the three paradigms below.
Simple RNNs carry training vulnerabilities, vanishing gradients above all. That weakness drove the LSTM, and
eventually the Transformers that dominate current systems: MLP to RNN to LSTM to Transformer is the arc of
sequence processing.

## Rnn Architecture

### 2      RNN Architecture
*Topic 2 of 7 · Serves Learning Objective 2*

### The recurrent backbone
On a blueprint an RNN looks much like a feedforward network: an input layer feeding a first hidden layer, which
feeds a second, converging on an output node. The difference is a set of arrows looping from the hidden layers back
into themselves. Activations computed for the current step are preserved and fed back into the hidden units
alongside the next input, which creates a structural dependency across steps.

### The hidden state as running memory
The loop is carried by an internal vector, the hidden state: a dense numerical summary of everything the model has
seen since the sequence started. It is updated at every step by the recurrent update rule, h t equals f of W times
h t minus one plus U times x t.
Here x t is the fresh input vector at step t and h t minus one is the stored state from the previous step. The matrix U
encodes the new input while W transforms the past memory; the two are added and passed through an activation
function f such as tanh or ReLU. That blend propagates context across the whole sequence: meaning carried from
one word to the next, one video frame to the next, one clock tick to the next.
> *ONE CELL, T STEPS, THREE MATRICES REUSED AT EVERY ONE OF THEM*
ht = f ( W · h t−1 + U · xt )
x1                          x2                           x3                        …                         xT
h1                           h2                           h3                        …                         hT
unrolled: one layer per time step                                                                                context flows left to right
U input to state              Encodes the fresh token x t into the hidden space
W state to state              Transforms the past memory h t−1 and carries it forward
V state to output             Projects the hidden state to the prediction at that step
> *WHAT UNROLLING BUYS, AND WHAT SHARING COSTS NOTHING*
The recursive loop becomes a deep feedforward graph, so gradients can be computed across time; the same U, W and V at every
step keep the parameter count fixed for a sequence of any length
*Figure 2.1 The update rule, the unrolled graph, and the three shared matrices that hold the model size constant.*

### Unrolling through time
To train and reason about the network we unroll it: the recursive loop is expanded into a step by step computational
graph laid out horizontally. A sequence of T steps unfolds the cell into T matching layers.
The expansion makes the flow between steps explicit and turns the model into a deep feedforward style graph, so
gradients can be computed across time by backpropagation. It also shows how an input at the very start of a
sequence can travel through the network to affect the final prediction.

### Weight sharing keeps the parameter count fixed
Unrolling over hundreds of steps does not multiply the parameters, because of weight sharing. However long the
sequence, the RNN uses the same three matrices at every step: U maps inputs into the hidden state, W manages
state to state transitions, and V projects the hidden state to the output. Reusing identical parameters keeps the
model's size fixed regardless of input length, which is what makes the network parameter efficient and lets it
generalise a pattern across different positions in a sequence.

## Training RNNs

### Part B: Lesson 2
*Topic 3 of 7 · Serves learning objective 3*

### Backpropagation through time
RNNs are trained by backpropagation through time, or BPTT. Once the forward pass has unrolled the network
across T steps and computed the total loss, BPTT reverses through the computational graph.
Because W is shared, its gradient is not taken at one position: partial derivatives are computed at every step and
summed across the timeline. And because each hidden state depends on the one before it, BPTT must evaluate a
long chain of derivatives, so memory grows linearly with T: every intermediate state must be stored for the backward
pass.

### Why the chain becomes unstable
The total gradient with respect to an early hidden state is a product of Jacobian matrices, one per time step: the
gradient at step one equals the gradient at step T multiplied by that Jacobian T minus one times. Each term contains
W with the derivative of the activation, and with tanh the spectral radius of W bounds its norm. Over one hundred
tokens the terms multiply one hundred times, so a small deviation from one compounds dramatically.
Above one, gradients grow exponentially with every backward step: exploding gradients and updates that diverge.
Below one they shrink exponentially: vanishing gradients, where the signal reaches zero before it reaches the
early steps. Near one they do neither, and reaching that zone takes careful initialisation or a fix such as the LSTM.
> *THE SPECTRAL RADIUS OF W DECIDES WHETHER LEARNING SURVIVES THE TRIP BACKWARD*
∂L / ∂h 1      =    ∂L / ∂h T       ×   ( ∂h t / ∂h t−1 ) repeated T−1 times
ρ(W) > 1                                      ρ(W) ≈ 1                                      ρ(W) < 1
Exploding                                     Stable zone                                   Vanishing
Gradients grow exponentially; updates         Neither blows up nor disappears;              Signal from later steps hits zero before
diverge and convergence is ruined             reached by careful initialisation or an       it reaches the early ones
LSTM
Gradient clipping           g ← (τ / ‖g‖) g whenever ‖g‖ > τ, typically τ between 1 and 5: direction preserved, magnitude capped
Truncated BPTT              Full forward pass, backward pass cut after k steps, usually 20 to 200: dependencies longer than k are lost
> *WHY THE INSTABILITY IS STRUCTURAL, NOT A BUG*
W is shared, so its gradient is summed over all T steps and its Jacobian is multiplied T−1 times; memory for full BPTT grows
linearly with T
*Figure 3.1 The Jacobian product, the three regimes it produces, and the two engineering fixes that make training viable.*

### Gradient clipping and truncated BPTT
Explosions are tamed by gradient clipping. When the norm of g crosses a threshold tau the vector is rescaled,
preserving its direction exactly and capping only its magnitude. Tau is typically between one and five, a smaller
value clipping more aggressively, and one norm calculation per step adds almost no overhead.
Memory is controlled by truncated BPTT. The forward pass still runs across the whole sequence, so long range
context survives in the hidden states, but the backward pass steps back only k steps, usually twenty to two hundred,
before the gradient flow is cut. Dependencies longer than k cannot be learned, the price of a large saving in memory
and time, and the approximation is effective for most tasks.

## Lstm Networks

### 4        Long Short Term Memory Networks
*Topic 4 of 7 · Serves Learning Objective 4*

### Short term amnesia
A standard RNN cannot hold a clue from page one of a mystery novel until page two hundred. Because the hidden
state is compressed at every step, early information is diluted: read fifty pages of filler and the first sentence has
dissolved into noise. Gradients decay exponentially, the weights stop learning from distant inputs, and the model
develops short term amnesia.

### The cell state highway
Hochreiter and Schmidhuber answered this with the cell state, written C t: a dedicated, protected memory highway
running straight along the top of the sequence across all time steps.
Unlike the hidden state, which every operation modifies, the cell state interacts only with linear operations, so
information travels across hundreds of steps intact. The lane runs from C t minus one across to C t, and the gates
touch it only at controlled junctions.
> *A PROTECTED LANE FOR MEMORY, THREE SIGMOIDS TO POLICE IT, ONE ADDITION TO SAVE THE*
GRADIENT
C t−1                                        the cell state runs straight through, linear operations only                                       Ct
> *FORGET GATE · F T                               INPUT GATE · I T                                   OUTPUT GATE · O T*
What to erase                                   What to write                                      What to expose
Sigmoid on x t and h t−1. Near 0 forget         Tanh proposes candidate values,                    Tanh normalises C t, sigmoid filters it
completely, near 1 keep intact                  sigmoid decides which are worth writing            into the next hidden state h t
Ct = ft · C t−1 + it · C̃ t
MULTIPLICATION VERSUS ADDITION
A vanilla RNN multiplies the past state by W at every step, so the signal decays; the LSTM adds the gated candidate, and a
gradient crosses an addition undiminished
*Figure 4.1 The cell state lane, the three gates that meet it at controlled junctions, and the additive update that keeps gradients alive.*

### Three gates regulate the lane
The forget gate applies a sigmoid to the new input and the past hidden state and decides what to erase from the
cell state: near zero means forget completely, near one means keep intact. The input gate decides what to add, a
tanh layer creating candidate values and a sigmoid deciding which are important enough to write.
The output gate determines the next hidden state h t: it passes the updated cell state through tanh to normalise the
values, then filters it with a sigmoid so only the contextually relevant part surfaces. Every gate is a sigmoid between
zero and one, and the three update the cell state selectively at each timestep.

### Why addition saves the gradient
The equation that drives the cycle is C t equals f t times C t minus one, plus i t times the candidate C t. The old cell
state is scaled by the forget gate, and the new gated candidate is then added.
That addition is the mathematical secret of the LSTM. In a standard RNN the past state is repeatedly multiplied by a
weight matrix, which is what triggers vanishing gradients. Gradients can flow backward through an addition without
being multiplied again and again, so the learning signal travels deep into the past without decaying exponentially.
This one change stabilises gradient flow, and it is why LSTMs underpin natural language processing, time series
prediction and speech recognition.

## Gru and Bidirectional RNNs

### Part C: Lessons 3 and 4
*Topic 5 of 7 · Serves learning objective 4*

### The cost of four gates
LSTMs revolutionised sequence modelling, but their power comes with complexity: four gating matrices to train and
a set of equations at every step, which can bottleneck performance on large datasets.
The problem they solve remains real. A vanilla RNN loses its effectiveness after about ten time steps: BPTT decays
the gradients exponentially, and past that marker the signal is gone, so the network can no longer represent
language, audio or time series reliably.

### The Gated Recurrent Unit
Cho and colleagues introduced the Gated Recurrent Unit in 2014. It condenses the LSTM design by eliminating
the separate cell state and running everything through the hidden state h t, using just two learnable gates.
The update gate z decides how much of the past hidden state to carry forward: near one the past is preserved,
near zero new data overwrites it. The reset gate r controls how much past context to expose when the candidate is
computed. The candidate state h tilde is the proposed new hidden state, blending the current input with gated past
information.
Inside the cell the reset gate filters the past memory before it meets the current input in the tanh node that
generates the candidate, and the update gate sets the final blend by linear interpolation. Gradient stability arrives
without a cell state, with far fewer parameters and faster training.
> *TWO GATES INSTEAD OF FOUR, AND TWO DIRECTIONS INSTEAD OF ONE*
> *LSTM                                                                    GRU · CHO ET AL. 2014*
Cell state plus hidden state                                            Hidden state only, no cell state
→
Four distinct gating matrices to train, equations at every              Two gates, fewer parameters, comparable power
step
Update gate z                How much of the past state to carry forward. Near 1 preserve memory, near 0 let new data overwrite it
Reset gate r                 How much past context to expose when computing the candidate h̃ , so irrelevant history can be forgotten
> *BIDIRECTIONAL: TWO PASSES, ONE LAYER*
Forward 1 to T for history, backward T to 1 for the future, combined at y t: the BiGRU. Translation, entity boundaries and phoneme
recognition all gain, but the sequence is needed whole, so no streaming
*Figure 5.1 The GRU's two gates set against the LSTM's four, and the two passes that a bidirectional layer runs at once.*

### Reading the sequence backwards as well
Standard recurrent models run left to right, so a prediction at step t sees only past context. In the bank was muddy
the meaning of bank is not settled until the last word arrives. Bidirectional RNNs run two hidden layers at once: a
forward pass from one to T for history and a backward pass from T to one for future context, the two states then
combined. Because the whole sequence is needed first, they are unsuitable for streaming.
Combine the two and you get the BiGRU: full sequence awareness with a compact footprint. Each token feeds both
cells in one layer, and the output combines both directions. Translation encoders use it to read a source sentence
before translating, named entity recognition to catch entity boundaries, and speech recognition to read either side of
a phoneme.

## Sequence to Sequence Models

### 6       Sequence to Sequence Models
*Topic 6 of 7 · Serves Learning Objective 5*

### The encoder decoder framework
Translating English into French means mapping between different sentence structures and different word counts.
Neural machine translation answers with the encoder decoder architecture, which maps an input sequence of one
length to an output sequence of another.
The encoder RNN processes each source token in turn, updating its hidden state at every step. Its final hidden state
is the context vector, a compact numerical summary of the entire input. The decoder initialises its hidden state
from that vector and generates output tokens one at a time in an autoregressive chain, each predicted word fed
back as the next input, until an end of sequence token is reached.

### The fixed length compression bottleneck
The encoder is forced to pack everything, complex syntax, subtle semantics and long range dependencies, into a
single fixed size vector, which is like approximating an intricate non linear function with a single point. In vanilla
Seq2Seq models performance drops off sharply beyond about twenty tokens: early tokens are progressively
forgotten, nested clauses cannot be maintained inside one vector, and the decoder sees nothing but that one
summary.
> *ONE VECTOR FOR A WHOLE SENTENCE, AND THE MECHANISM THAT REPLACED IT*
> *ENCODER RNN                                      CONTEXT VECTOR                                  DECODER RNN*
Reads the source, token by                       One fixed size summary                          Generates autoregressively
token                                    →       Syntax, semantics and long range         →      Each predicted word feeds the next
Hidden state updated at every step               structure, all compressed into a                step, until end of sequence
single point
The bottleneck: accuracy falls away past roughly twenty tokens, as early tokens are progressively forgotten
1 Alignment scores             A small network scores how relevant each encoder state h i is to the decoder state s t
eti
2 Attention weights            Softmax turns the raw scores into a probability distribution summing to one
αti
3 Context vector c t           A weighted sum of all encoder states, recomputed fresh at every decoding step
> *WHY THIS MATTERED BEYOND TRANSLATION*
The alignments are learnable and fully differentiable, so the system trains end to end, and attention became the stepping stone
to the Transformer
*Figure 6.1 The encoder decoder pipeline, the fixed length vector that limits it, and the three step attention computation that removes the limit.*

### Attention: a fresh context vector at every step
Why should the decoder rely on a single compressed summary at all? A human translator does not memorise a
page and write from memory; they look back at specific source words as they write each target word. That insight is
the attention mechanism: instead of one static context vector, attention computes a fresh one at every decoding
step, so the model focuses selectively on the parts of the source that matter for the word it is generating.
The mechanics follow three steps. A small network computes alignment scores e t i, evaluating how relevant each
encoder state h i is to the decoder state s t. A softmax normalises them into attention weights alpha t i, a
probability distribution summing to one. A weighted sum of all encoder states under those weights produces the
dynamic context vector c t. The alignments are learnable and fully differentiable, so the system trains end to end,
and attention was the stepping stone to the Transformer.

## Applications of RNNs

### 7       Applications of Recurrent Neural Networks
*Topic 7 of 7 · Serves Learning Objective 5*

### What makes the architecture deployable
Unlike feedforward networks, which process inputs independently, RNNs pass information across time steps
through internal feedback loops. The hidden state h(t) acts as a running operating memory that summarises past
context, and shared weight matrices keep the model parameter efficient, with the same W reused at every step.
That combination is what puts recurrent frameworks behind predictive text on a phone and algorithms tracking a
market.

### Many to one: sentiment analysis
Sentiment analysis uses a many to one configuration. The model takes a variable length sequence of tokens, a
product review, a tweet or a support ticket, and processes it step by step while the hidden state carries the
emotional context forward.
No output is produced at intermediate steps: the model waits until the whole sequence is processed and predicts
from the final hidden state alone. Because that last vector captures the context of the entire text, sentiment can be
classified as positive, negative or neutral even when the decisive words appear right at the end.
> *THREE CONFIGURATIONS, THREE PRODUCTION JOBS*
> *MANY TO ONE                                  MANY TO MANY                                 MANY TO MANY*
Sentiment analysis                           Text generation                              Time series forecasting
the        film     was       great          once      upon        a       time            t−2        t−1        t           t+1
No output until the end. The final           Autoregressive: each prediction              Market prices, hourly grid load, climate
hidden state alone scores the text, so       becomes the next input. Autocomplete,        and temperature movement
late decisive words still count              chatbots, code assistants
LSTM in production           Input, forget and output gates protect a dedicated cell state memory highway
GRU in production            Update and reset gates only: similar performance with faster training
THE CONSTANT UNDERNEATH ALL THREE
One hidden state as running operating memory, one weight matrix W reused at every step, and a gated cell so vanishing
gradients do not decide how far back the model can see
*Figure 7.1 The configurations behind sentiment, generation and forecasting, and the gated cells that make them stable.*

### Many to many: text generation and forecasting
Text generation uses a many to many architecture, predicting the next token one word or character at a time. The
chain is autoregressive: a seed token in, the next word predicted, that prediction fed back as the next input. As the
loop repeats, the shared weight matrices generate fluent, contextually consistent text, which is the mechanism
behind autocomplete, chatbots and code assistants.
Time series forecasting is the third area. Because RNNs capture temporal dependencies natively they suit
prediction from historical data: investment algorithms analyse price sequences, energy companies project hourly
grid loads, and meteorologists model climate to predict temperature movements.
Deploying vanilla RNNs means confronting the vanishing gradient problem, which stops a standard network learning
long term dependencies, so reliable systems use gated cells. LSTMs protect a dedicated cell state highway with
input, forget and output gates; GRUs offer a streamlined alternative with update and reset gates only, delivering
similar performance with faster training. Choosing a gated design is what makes a sequence model stable enough
to ship.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *RECURRENT NETWORKS AND SEQUENCE MODELLING*
Every architecture in this module fixes the failure the one before it exposed

### Part A: Sequence Modelling and Rnn Architecture · Lesson 1
> *TOPIC 1                                                           TOPIC 2*
Introduction to sequence modelling                                RNN architecture
MLP limits: fixed width, no memory, no sharing                    h t = f(W h t−1 + U x t)
the feedback loop and the hidden state h t                        unrolling makes a trainable graph
Seq2Vec · Vec2Seq · Seq2Seq                                       U, W, V shared at every step

### Part B: Training RNNs and Long Short Term Memory · Lesson 2
> *TOPIC 3                                                           TOPIC 4*
Training RNNs                                                     LSTM networks
BPTT sums the W gradient over all T steps                         cell state C t as a protected lane
spectral radius above 1 explodes, below 1 vanishes                forget, input and output gates
clipping τ 1 to 5 · truncated BPTT k 20 to 200                    additive update, so gradients survive

### Part C: Gated Variants, Seq2Seq and Applications · Lessons 3 and 4
TOPIC 5 TOPIC 6 TOPIC 7
GRU and bidirectional RNNs                   Sequence to sequence                        Applications of RNNs
models
vanilla RNNs fade past ten steps                                                         many to one: sentiment from the last
two gates, z and r, no cell state            encoder, context vector, decoder            state
forward plus backward pass: the              one vector breaks past ~20 tokens           many to many: generation,
BiGRU                                        alignment, softmax, dynamic c t             forecasting
gated cells for production stability
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
Memory has to be built in                    Repeated multiplication is                      Compression is the next
A feedforward net has no place to            the enemy                                       bottleneck
put the past. The hidden state is            One shared matrix multiplied T                  Squeezing a sentence into one
that place, and every later                  times decides everything: the                   vector fails past twenty tokens.
architecture is an argument about            spectral radius above one                       Attention recomputes the context at
how to protect it.                           explodes, below one vanishes.                   every step, and that fix became the
Clipping and truncation manage it;              Transformer.
the LSTM's addition removes it.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Sequence to vector | A whole sequence in, one fixed size vector out, used for classification and sentiment analysis | 1 |
| Sequence to sequence | An input of one length mapped to an output of another, the basis of summarisation and translation | 1, 6 |
| Hidden state h t | The running operating memory: a dense numerical summary of everything seen since the sequence started | 1, 2, 7 |
| Unrolling through time | Expanding the recursive loop into T matching layers, turning the model into a trainable computational graph | 2, 3 |
| Weight sharing | The same U, W and V used at every step, holding the parameter count fixed for any sequence length | 2, 7 |
| Backpropagation through | Backpropagation over the unrolled graph; the gradient with respect to W is time                             summed across all T steps | 3 |
| Spectral radius of W | Bounds the norm of each Jacobian term; above one gradients explode, below one they vanish, near one is stable | 3 |
| Gradient clipping | g ← (τ / ‖g‖) g when ‖g‖ exceeds τ, typically 1 to 5: direction preserved, magnitude capped | 3 |
| Truncated BPTT | Full forward pass, backward pass cut after k steps, usually 20 to 200, trading long dependencies for memory | 3 |
| Cell state C t | The LSTM's protected memory lane, touched only by linear operations, so context survives hundreds of steps | 4 |
| Forget, input, output gates | Three sigmoids that decide what to erase from, write to, and expose from the cell state | 4, 7 |
| Additive update | C t = f t C t−1 + i t C̃ t; a gradient crosses the addition without repeated multiplication | 4 |
| Update and reset gates | The GRU's two gates: z sets how much past state to carry forward, r how much past context to expose | 5 |
| Bidirectional RNN | Two concurrent hidden layers, one running 1 to T and one T to 1, combined; unusable for streaming input | 5 |
| Context vector | The encoder's final hidden state, a single fixed size summary of the whole source sequence | 6 |
| Fixed length bottleneck | Forcing syntax, semantics and long range structure through one vector; accuracy falls past about 20 tokens | 6 |
| Attention mechanism | Alignment scores, a softmax into weights, then a weighted sum of encoder states: a fresh c t at every step | 6 |
| Many to one | A variable length input scored from the final hidden state alone, the sentiment analysis configuration | 7 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Name the three limitations that make a multilayer perceptron unviable for sequences.
> A fixed input dimension settled before training, no memory between samples, and no parameter sharing across positions.
> Topic 1
**Q2.** What are the three sequence paradigms, and one use for each?
> Sequence to vector for sentiment classification, vector to sequence for image captioning, and sequence to sequence for
> translation and summarisation. Topic 1
**Q3.** State the recurrent update rule and say what each matrix does.
> h t = f(W h t−1 + U x t). U encodes the new input, W transforms the past memory, and V projects the hidden state to the
> output. Topic 2
**Q4.** Why does unrolling not increase the parameter count?
> Weight sharing: the same U, W and V are reused at every step, so the model size is fixed regardless of sequence length.
> Topic 2
**Q5.** What does the spectral radius of W determine, and what are the two fixes?
> Above one gradients explode, below one they vanish. Gradient clipping rescales the vector when its norm exceeds τ,
> typically 1 to 5; truncated BPTT cuts the backward pass after k steps, usually 20 to 200. Topic 3
**Q6.** Why is the LSTM's cell state update additive, and what does that buy?
> C t = f t C t−1 + i t C̃ t. A gradient flows back through an addition without being multiplied again and again, so the signal
> reaches deep into the past instead of decaying exponentially. Topic 4
**Q7.** How does a GRU differ from an LSTM, and what does each gate do?
> The GRU drops the separate cell state and uses two gates on the hidden state: the update gate z sets how much past
> state to carry forward, the reset gate r how much past context to expose when computing the candidate. Fewer
> parameters, faster training, comparable power. Topic 5
**Q8.** Why can a bidirectional RNN not be used for streaming, and what does it gain?
> The backward pass needs the whole sequence before processing can begin. In return each prediction sees both past
> and future context, which sharpens translation, entity boundaries and phoneme recognition. Topic 5
**Q9.** Describe the fixed length bottleneck and the three steps of attention.
> The encoder compresses the whole source into one fixed size context vector, and accuracy falls away past about twenty
> tokens. Attention computes alignment scores e t i, normalises them by softmax into weights α t i, then takes a weighted
> sum of encoder states to give a fresh c t at every decoding step. Topic 6
**Q10.** Which configuration suits sentiment analysis, and why does a late decisive word still count?
> Many to one. No output is produced at intermediate steps; the prediction comes from the final hidden state, which carries
> the context of the entire text. Topic 7
