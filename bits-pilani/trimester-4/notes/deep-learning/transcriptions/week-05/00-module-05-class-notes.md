# Module 5: Transformers I: Attention and Architecture

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Seven topics in three parts, following the module's four lessons. Each part assumes the one before it.
- **Part A.** Why attention, and how self-attention works · Lesson 1
  - **1.** Motivation for Transformers: the bottleneck that recurrence could not clear
  - **2.** The self-attention mechanism: Query, Key, Value and the scaled dot product
- **Part B.** Multi-head attention and positional encoding · Lesson 2
  - **3.** Multi-head attention: an ensemble of readers in parallel subspaces
  - **4.** Positional encoding: restoring order to a parallel architecture
- **Part C.** Encoder, decoder and the full architecture · Lessons 3 and 4
  - **5.** The Transformer encoder block: attention, residuals, normalisation, feed-forward
  - **6.** The Transformer decoder block: masking, cross-attention and the output pipeline
  - **7.** The complete architecture: four pillars, three routings, one training objective

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
Module 4 ended at a bottleneck. A recurrent encoder had to squeeze a whole source sentence into one fixed size
vector, and every token had to wait for the one before it. This module is the architecture that removed both
constraints by discarding recurrence altogether, built up from a single attention score to the complete encoder
decoder stack.
The chain of reasoning is short and strict. Sequential dependence wastes parallel hardware and lets gradients
decay, so self-attention connects any two tokens in one operation. One attention head is too narrow, so the model
runs several in parallel subspaces. Attending to everything at once destroys word order, so a positional signature is
added to the embeddings. Stacking those sublayers deeply would break training, so residual connections and layer
normalisation hold it together. The decoder adds a causal mask so the model cannot read ahead, and cross-
attention so generation stays anchored to the source. One primitive, Query, Key and Value, does all three jobs;
only the routing changes.

### Learning objectives
By the end of this module, you will be able to:
1. Explain the sequential processing and long range limits of recurrent models, and why they created a training bottleneck at web scale.
2. Derive scaled dot-product attention from the Query, Key and Value projections, and justify the division by the square root of d sub k.
3. Describe multi-head attention, from the parallel projections through concatenation to the W sub o projection, and explain what each head contributes.
4. Explain why a parallel architecture is order blind, and compare sinusoidal, learned and modern positional encoding schemes.
5. Assemble the encoder and decoder blocks, and explain causal masking, cross-attention and the training objective.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Chain of dependence, idle hardware, path length attention | 1 · Transformers and self- | LO 1 |
| 2 | Query, Key and Value, the scaled dot product, softmax, causal masking                                                              attention | 1 · Transformers and self- | LO 2 |
| 3 | One head is too narrow, h subspaces, then W sub o encoding | 2 · Multi-head and positional | LO 3 |
| 4 | Order blindness, the sinusoidal formulas, fixed against learned, RoPE and ALiBi                                                       encoding | 2 · Multi-head and positional | LO 4 |
| 5 | Encoder block, residuals, normalisation, feed-forward blocks | 3 · Encoder and decoder | LO 5 |
| 6 | Autoregressive generation, masked self-attention, cross-attention, the output pipeline                                                  blocks | 3 · Encoder and decoder | LO 5 |
| 7 | Four pillars, three routings, cross-entropy, scaling | 4 · Complete architecture | LO 5 |

## Motivation for Transformers

### Part A: Lesson 1
*Topic 1 of 7 · Serves learning objective 1*

### Reading one word at a time
Before 2017, sequential data went through recurrent networks and their variants, the LSTM and the GRU. Those
models read like a person reads a book, one token at a time, carrying a hidden state updated at every step. That
forms a chain of sequential dependence: each step needs the result of the one before it.
Two consequences follow. Early information deteriorates as the sequence lengthens, because a word at the start
can only reach a word at the end by passing through every intermediate hidden state, losing signal at each one. And
the architecture cannot be parallelised.

### The crisis of scale
Modern hardware is built for parallel computation, and a recurrent model cannot feed it: time step t cannot begin
until t minus one has finished, so the data is processed rigidly in series and most of the available compute sits idle.
Training is also unreliable. As error signals propagate backward through hundreds of time steps, the gradients
shrink exponentially, crippling the model's ability to learn long range context. As datasets grew to web scale, an
elegant solution became a fatal bottleneck.
> *WHAT CHANGES WHEN RECURRENCE IS REMOVED*
> *RECURRENT LAYER                                                           SELF-ATTENTION LAYER*
One token at a time                                                       Every token attends to every other at once
Path length grows with the distance between tokens                →       Path length of order one, whatever the distance
Series only: step t waits for step t minus 1                              Fully parallel: the hardware is actually used
Gradients decay over hundreds of steps                                    One operation carries the whole sequence
2017 · Attention Is All       Recurrence discarded; global self-attention introduced. The paradigm shift
You Need
2018 · BERT                   Bidirectional encoder, eleven NLP benchmarks, and the pre-train then fine-tune workflow
2019 to 2021 · GPT-2          Scaled decoders and emergent few-shot learning; then self-attention on image patches and on protein
and 3, ViT, AlphaFold 2       structure
*Figure 1.1 The structural difference that removed the bottleneck, and the five years of models it made possible.*

### Attention over recurrence
The 2017 paper Attention Is All You Need discarded recurrence entirely and replaced it with a mechanism that
processes everything at once. Global self-attention lets every token in a sequence attend to every other token
simultaneously, in a single mathematical operation.
The structural prize is a constant path length of order one between any two tokens, however far apart they sit: a
word on page one connects directly to a word on page ten. That single choice unlocked true parallelism.

### What it unlocked
What began as a machine translation paper moved quickly. In 2018 BERT used a bidirectional encoder to set new
marks across eleven NLP benchmarks, and established the pre-train then fine-tune workflow the field still builds on.
GPT-2 and GPT-3 showed that scaling decoders yields emergent few-shot learning. By 2020 the Vision Transformer
applied self-attention to image patches; in 2021 AlphaFold 2 used the same mechanics on protein folding.

## The Self-Attention Mechanism

### 2       The Self-Attention Mechanism
*Topic 2 of 7 · Serves Learning Objective 2*

### A search, run for every token at once
The mechanism is a library search. A Query is the question being asked. A Key is the label on the spine that
advertises what a book holds. A Value is the content retrieved once a key matches. In self-attention every token in
the sequence is assigned all three roles simultaneously: its Query asks which other words it should attend to, its
Key broadcasts what it holds, and its Value carries the semantic content it contributes once a match is found.

### Where Q, K and V come from
They are projections, not separate inputs. The input embedding matrix X is multiplied by three trainable weight
matrices: X times Wq gives the Queries Q, X times Wk gives the Keys K, and X times Wv gives the Values V.
Training optimises those three matrices, which is how the model learns to project one static word embedding into
three specialised representational spaces. It is also why attention adapts across tasks rather than staying fixed.
> *ONE FORMULA, AND THE FIVE STEPS INSIDE IT*
Attention(Q, K, V)         =   softmax( Q KT ÷ √dk ) V
1 · Project                     X Wq = Q, X Wk = K, X Wv = V. Three learned matrices, one embedding
2 · Score                       Q KT measures the similarity of every query and key pair
3 · Scale                       Divide by √dk, or large dot products saturate the softmax and kill the gradient
4 · Normalise                   Softmax along each row gives a distribution summing to 1 across the sequence
5 · Retrieve                    Multiply the weights by V to get a context-aware representation per token
> *QUERY                                           KEY                                            VALUE*
The question                                    The label                                      The content
What this token needs to attend to              What this token advertises to the others       What is actually retrieved on a match
*Figure 2.1 Scaled dot-product attention written as five steps, and the three roles every token plays at once.*

### The scaled dot product, and why it is scaled
Attention scores come from the dot product of Q with the transpose of K, which measures the geometric similarity of
every query and key pair. As the key dimension dk grows, those raw products scale up sharply, and large values
push the softmax into saturation where the gradients vanish. Dividing by the square root of dk holds the scores in a
stable range. A softmax along each row then converts them into a probability distribution summing to one: relevant
tokens take weight, irrelevant ones fall close to zero. Multiplying those weights by V produces a context-aware
representation for every token.

### Masking, when the model must not read ahead
In an autoregressive model the whole target sequence is fed in at once during training, so without intervention a
token could simply look at the word it is being asked to predict. Masked self-attention applies an upper triangular
mask before the softmax, setting every future position to negative infinity. After the softmax those positions carry a
weight of exactly zero, so the token at position i can attend only to positions 0 to i.

## Multi-Head Attention

### Part B: Lesson 2
*Topic 3 of 7 · Serves learning objective 3*

### Why one head is too narrow
A single attention function computes one set of token associations per forward pass. Because softmax pushes
toward a distribution summing to one, it tends to concentrate sharply on the single most dominant connection,
producing a highly peaked distribution and missing secondary relationships. Language carries several at once:
grammar, pronoun reference and broad semantic theme all exist in the same sentence. One head is a single
spotlight, and it leaves the rest of the sentence in the dark.
h heads, in their own subspaces
The Transformer runs h independent attention functions in parallel. The model's hidden dimensions are divided into
several lower dimensional spaces, each with its own learned weight matrices, so each head becomes a specialist.
One head tracks syntax and subject-verb agreement; another resolves coreference, linking a pronoun to its noun
across a long span; a third follows broad semantic similarity between distant items. For head i the computation is
attention of X WiQ, X WiK and X WiV: distinct projections, so the heads do not interfere with each other.
> *FROM ONE INPUT MATRIX TO ONE OUTPUT, THROUGH H PARALLEL HEADS*
> *1 · PROJECT                           2 · ATTEND IN                       3 · CONCATENATE                     4 · PROJECT*
h sets of linear                      PARALLEL                            One wide matrix, h                  Wo returns dmodel
layers                                h scaled dot-                       × dv

### The viewpoints are
V, K and Q each pass           →      product blocks              →                                   →
The head outputs are                blended into one
through their own                     Each head works in its              stacked side by side                representation
projection, per head                  own lower dimensional
subspace
Head 1 · syntax                Subject-verb agreement and phrase boundaries
Head 2 · coreference           Links a pronoun back to its noun, across long distances
Head 3 · semantics             Thematic similarity between items far apart in the sequence
Capacity without depth the heads run side by side, so expressiveness rises without adding layers to the stack
*Figure 3.1 The four stages of multi-head attention, and three of the relationships separate heads are observed to specialise in.*

### Concatenate, then project
When the heads finish, their outputs are stacked horizontally into one wide matrix of dimension h times dv, then
multiplied by a learned matrix Wo to bring the result back to dmodel. That final projection blends the parallel
viewpoints into a single cohesive representation. Note what it does not do: running the heads side by side lifts
capacity without making the network any deeper.

### Where the mechanism ended up
Multi-head attention is the engine of BERT and GPT, and of T5 for translation, summarisation and question
answering. Vision Transformers apply it directly to flattened image patches, reaching state of the art classification
and detection without convolutional layers. AlphaFold 2 uses it to model spatial relationships between amino acids,
work that now feeds drug discovery. Multimodal models such as CLIP and Flamingo use cross-attention to bridge
text and image tokens.

## Positional Encoding

### 4        Positional Encoding
*Topic 4 of 7 · Serves Learning Objective 4*

### The architecture is order blind
The strength of the Transformer is also its problem. Self-attention evaluates all tokens at once, so the relationship it
computes between two words is identical whether they sit next to each other or hundreds of pages apart. The
sentences "The dog chased the cat" and "The cat chased the dog" produce the same attention distributions,
because weights are calculated from content alone. Order has to be injected explicitly, and without reintroducing the
step by step bottleneck that recurrence imposed.

### A signature added to the embedding
For each index position a unique numerical signature vector PEpos is generated with the same dimension as the
token embeddings, dmodel, and added to them element by element. No extra layer, no structural overhead; identical
words at different positions now carry different combined representations. The original architecture builds that
signature from sine and cosine waves: PE at position pos and even dimension 2i is sin(pos ÷ 100002i/d), and the
odd dimension 2i+1 takes cos of the same argument. Low dimensions oscillate quickly and capture local
relationships; high dimensions fluctuate slowly and capture broad structure.
> *TWO WAYS TO TELL THE MODEL WHERE A TOKEN SITS*
Fixed sinusoidal                                      Trainable embedding
Parameters                  None. Generated algorithmically from sine and         One learned vector per position index
cosine
Sequence length             Extrapolates past anything seen in training           Capped at the training maximum, for
example BERT's 512 tokens
Positional signal           The gap between any two positions stays               Fitted to the data, with no guarantee of
consistent across the sequence                        consistency between gaps
Used in                     The original Transformer                              Early BERT and GPT variants
RoPE                        Rotates Q and K in a complex space for strong relative awareness. LLaMA, GPT-NeoX
ALiBi                       A linear position bias added to the attention scores, not to the embeddings. BLOOM, MPT
*Figure 4.1 The two classical positional schemes compared on four dimensions, and the two schemes frontier models use for long contexts.*

### Four reasons for sinusoids
The scheme is deterministic, so it adds no learnable parameters at all. It generalises in length, because smoothly
repeating functions let the model extrapolate past the sequence lengths it saw in training. It is continuous and
differentiable, which keeps backpropagation smooth. And it encodes relative distance, because any offset pos
plus k can be written as a linear function of pos, so the gap between two positions stays consistent right across the
sequence.

### Learned embeddings, and what came after
A trainable alternative assigns a randomly initialised vector to each position index and optimises it during training. It
captures the nuances of one data distribution well, but it is capped at the maximum sequence length seen in
training, which is why BERT stops at 512 tokens. Frontier models use newer schemes: RoPE rotates the Query and
Key vectors in a complex space, as in LLaMA and GPT-NeoX; ALiBi adds a linear position bias straight into the
attention scores, as in BLOOM and MPT; YaRN and xPos interpolate for contexts beyond 100,000 tokens; and the
relative encoding of Shaw and colleagues feeds token separation directly into attention.

## The Transformer Encoder Block

### Part C: Lessons 3 and 4
*Topic 5 of 7 · Serves learning objective 5*

### N identical layers, all in parallel
The encoder turns a raw input sequence into a contextually optimised representation by stacking N identical layers,
each mapping tokens into progressively deeper semantic meaning. Unlike a recurrent stack it processes every
token at once. Inside each repeat, the inputs become embeddings, a positional encoding is added, and the block
runs a multi-head self-attention sublayer and a feed-forward sublayer, each followed by an Add and Norm step.

### Residual connections and layer normalisation
As networks deepen, gradients shrink during backpropagation. The residual connection answers that by adding
the input vector x straight to the sublayer output: output = Sublayer(x) + x. That identity mapping is a clean gradient
highway back to the early layers, and it is what makes dozens of stacked layers trainable.
Layer normalisation completes the Add and Norm block. It subtracts each token's own mean from its activations
and divides by its standard deviation, then applies a learnt scale gamma and a learnt shift beta, so the layer keeps
control of its own output range. The original Transformer normalised after the residual addition, Post-LN; modern
deep variants normalise before the sublayer, Pre-LN, which gives smoother gradient flow.
> *ONE ENCODER BLOCK, AND THE FOUR COMPONENTS THAT KEEP IT TRAINABLE*
> *SUBLAYER 1                          ADD AND NORM                        SUBLAYER 2                           ADD AND NORM*
Multi-head self-                    x + Sublayer(x),                    Position-wise feed-                  Repeat the block N
attention                           then normalise                      forward                              times
→                                   →                                    →
Every token scores its              The residual is the                 Two linear layers, ReLU              Local syntax low in the
relevance to every                  gradient highway back               or GELU between, 4×                  stack, semantics higher
other, in parallel                  to the early layers                 inner width                          up
Post-LN against Pre-        The original normalises after the residual addition; modern deep stacks normalise before the sublayer, for
LN                          smoother gradients
Layer normalisation         Subtract the token's own mean, divide by its standard deviation, then apply a learnt gamma and beta
Dropout, p = 0.1            Three places: after attention, after the feed-forward network, and after the positional encodings are added
*Figure 5.1 The two sublayers and two Add and Norm steps that make up one encoder block, and the three stabilising choices around them.*

### The position-wise feed-forward sublayer
After attention has gathered context across the sequence, each token passes independently through a feed-forward
network with no cross-token interaction. It is two linear transformations with a non-linear activation, ReLU or GELU,
between them, and the inner hidden layer typically expands the dimension fourfold. Read it as a per-token
refinement step that works the global context attention has just collected into a deeper representation.

### Dropout, and what stacking buys
Dropout is applied at three points, at a standard rate of p = 0.1: after each attention output, after each feed-forward
transformation, and immediately after the positional encodings are added to the embeddings. Attention dropout
stops over-reliance on particular token pairs, feed-forward dropout regularises the feature transformations, and
embedding dropout reduces memorisation of positional signals. Stacking blocks then builds a hierarchy: early layers
capture local syntactic patterns, deeper layers extract semantics and long range relationships, which is the structure
behind BERT, Vision Transformers and protein models such as ESM-2.

## The Transformer Decoder Block

### 6       The Transformer Decoder Block
*Topic 6 of 7 · Serves Learning Objective 5*

### Generation, one token at a time
Where the encoder reads a whole sequence at once, the decoder produces output sequentially. At each step it
feeds its own previous tokens back as input, conditioning on two things: the history of what it has already generated,
and the context vectors the encoder supplied. The loop runs until a special end-of-sequence token is produced.
Translating into French, the model emits "le" from a start token, then "chat", then "dort", each prediction returning as
the input for the step that follows.

### Two attention layers, routed differently
Training feeds the whole target sequence in at once, so a standard attention layer would let a token see the word it
is predicting. Masked self-attention applies a causal mask before the softmax, setting future positions to negative
infinity so they come out at exactly zero weight; position i can attend only to positions 0 to i.
Cross-attention is the bridge to the source. Here the roles split: the Query comes from the decoder's current state,
saying what it is looking for next, while the Key and Value come from the encoder's final output. Each decoder step
pulls exactly the source information it needs, which is what keeps generation anchored to the prompt.
> *WHERE EACH ATTENTION LAYER TAKES ITS QUERY, KEY AND VALUE*
What it
Layer                           Q comes from                              K and V come from
achieves
Self-attention                  The same input                            The same input                           Context within
one sequence
Masked self-attention           The decoder                               The decoder, future positions set        No look-ahead
to minus infinity                        during training
Cross-attention                 The decoder                               The encoder's final hidden states        Generation
stays anchored
to the source
The generation loop          start → le → chat → dort, each prediction returning as the next step's input, until the end-of-sequence
token
The output pipeline          Linear projection to a 30,000 to 50,000 logit vocabulary, softmax, then greedy decoding or top-k or
temperature sampling
*Figure 6.1 The one attention primitive under three different routings, the autoregressive loop, and the pipeline that turns a hidden state back*
into a word.

### Three sublayers, and a memory store
A decoder block stacks masked multi-head self-attention, then cross-attention, then the position-wise feed-forward
network, each wrapped in a residual connection and layer normalisation. The feed-forward stage expands to dff,
passes through a non-linearity such as ReLU or SwiGLU, and projects back to dmodel; in deep stacks it behaves as
a key-value memory store for factual knowledge. Pre-normalisation plus those skip connections is what makes
stacks of ninety six layers or more trainable, as in GPT-3 and LLaMA.

### From vectors back to language
At the top of the stack a final linear layer projects the hidden state into a logit vector the size of the whole
vocabulary, typically 30,000 to 50,000 tokens. A softmax turns those logits into a probability distribution over the next
word. The system then picks a token, by greedy decoding or by sampling with top-k or a temperature, appends it to
the output and restarts the loop.

## The Complete Transformer Architecture

### 7       The Complete Transformer Architecture
*Topic 7 of 7 · Serves Learning Objective 5*

### Why the shift happened
Recurrent networks carried two structural flaws: error signals deteriorated over long ranges, and the absence of
parallelism forced a slow step by step training pipeline. Replacing recurrence with global self-attention tracks
relationships across a whole sequence in one step and removes the information bottleneck, and the parallelism that
comes with it is what allowed models to scale to billions of parameters.

### Four pillars
Sinusoidal positional encoding injects sequence order into the input embeddings. Multi-head attention runs
parallel heads that capture different syntactic and semantic patterns. Residual connections with layer
normalisation stabilise activations and are what make deep stacking possible. Position-wise feed-forward
networks perform the non-linear transformation on every token. The design is modular: each pillar does one job,
and the blocks compose.
> *THE COMPLETE STACK, AND THE FOUR PILLARS HOLDING IT UP*
> *ENCODER × N                                                             DECODER × N*
Reads the whole source at once                                          Generates one token at a time

### Self-attention, then feed-forward, each with Add and Norm

### →       Masked self-attention, cross-attention, feed-forward
Output becomes the memory handed across                                 Reads the encoder's K and V at every step
Positional encoding          Sinusoidal signatures added to the embeddings, so a parallel model still knows the order
Multi-head attention         Parallel heads in separate subspaces, concatenated and projected through Wo
Residual and layer           The structural anchors that make deep stacking trainable at all
norm
Feed-forward network         The per-token non-linear transformation, applied identically at every position
Causal mask plus cross-entropy the loss is computed for every token in parallel, which is what makes the scaling behaviour predictable
*Figure 7.1 The encoder decoder assembly with the memory handed between them, and the four composable pillars the whole architecture is*
built from.

### The assembly, and one primitive doing three jobs
The encoder reads the source sequence and builds a contextualised representation, which is handed to the decoder
stack as memory. N identical encoder levels each pair self-attention with a feed-forward sublayer; N identical
decoder levels add masked self-attention and cross-attention, every sublayer followed by an Add and Norm step.
The same Query, Key and Value mechanism serves all three attention layers, with only the routing of the inputs
changing. That is the economy of the design: one primitive, three jobs.

### Training, and why it scales
A causal mask forces the decoder to predict each token from prior context alone. At every position the model
projects its hidden state to a probability distribution over the vocabulary, and cross-entropy loss measures the
divergence between that distribution and the true token. Because the loss can be computed for every token in
parallel during training, the architecture scales predictably with data, parameters and compute, and those
dependable scaling gains are why the Transformer became the default in language, in vision, and beyond.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *TRANSFORMERS I: ATTENTION AND ARCHITECTURE*
Every component in this module answers a problem the one before it created

### Part A: Why Attention, and How Self-Attention Works · Lesson 1
> *TOPIC 1                                                           TOPIC 2*
Motivation for Transformers                                       The self-attention mechanism
RNNs read one token at a time: the hardware idles, the            Q asks, K advertises, V delivers; all three are projections of
gradients decay                                                   X
constant path length of order one between any two                 score, scale by √dk, softmax, weighted sum of V
tokens                                                            a causal mask sets future positions to minus infinity
2017 paper · BERT · GPT-2 and GPT-3 · ViT · AlphaFold 2

### Part B: Multi-Head Attention and Positional Encoding · Lesson 2
> *TOPIC 3                                                           TOPIC 4*
Multi-head attention                                              Positional encoding
one head peaks on one connection and misses the rest              parallel attention is order blind: two opposite sentences
h heads in separate subspaces: syntax, coreference,               score alike
semantics                                                         sine and cosine signatures added to the embeddings
concatenate, then project through Wo: capacity without            fixed generalises in length; learned is capped · RoPE ·
depth                                                             ALiBi

### Part C: Encoder, Decoder and the Full Architecture · Lessons 3 and 4
TOPIC 5 TOPIC 6 TOPIC 7
The encoder block                          The decoder block                             The complete architecture
attention, then feed-forward, each         masked self-attention stops look-             four pillars: encoding, attention,
with Add and Norm                          ahead                                         residual and norm, feed-forward
residual is the gradient highway           cross-attention: Q from the                   one Q, K, V primitive doing three
Post-LN against Pre-LN · 4× inner          decoder, K and V from the                     jobs by routing alone
width · dropout 0.1 at three points        encoder                                       causal mask plus cross-entropy,
linear to 30k to 50k logits, softmax,         computed in parallel
then sample or decode greedily
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
Every component answers                    One primitive, three jobs                     Parallelism is the whole point
the last one                               Self-attention, masked self-                  Constant path length, the scaling
Remove recurrence and you lose             attention and cross-attention are             by the square root of dk and a loss
word order, so add positional              the same Query, Key and Value                 computed for every token at once
encoding. Attend with one head             computation. Only where the inputs            all exist so the hardware stays busy
and you miss relationships, so run         come from changes, which is the               and training stays predictable.
several. Stack that deeply and             economy that makes the
training breaks, so add residuals          architecture so composable.
and normalisation.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Self-attention · constant path | Every token attends to every other in one operation, so any two connect directly length                           however far apart they sit, where an RNN passed through every intermediate state | 1, 2 |
| Query · Key · Value | The question a token asks, the label it broadcasts, and the content retrieved on a match; all three are projections of X through the trainable Wq, Wk and Wv | 2 |
| Scaled dot product · softmax | Q KT divided by √dk, then normalised along each row into a distribution summing to 1; without the scaling the softmax saturates and the gradients vanish | 2, 3 |
| Causal mask | An upper triangular mask setting future positions to minus infinity before the softmax, so position i attends only to 0 to i | 2, 6 |
| Multi-head attention | h attention functions run in parallel in separate learned subspaces, concatenated and projected back through Wo | 3 |
| Wo | The final projection that compresses the stacked head outputs back to dmodel and blends their viewpoints | 3 |
| Order blindness | Parallel attention scores on content alone, so two sentences with reversed word order produce identical attention distributions | 4 |
| Positional encoding | A signature vector of dimension dmodel added element-wise to each token embedding to inject position without a new layer | 4 |
| Sinusoidal encoding | Sine at even dimensions and cosine at odd, over frequencies that run from fast to slow; parameter free and extrapolates past the training length | 4 |
| RoPE · ALiBi | Rotating Q and K in a complex space, against a linear position bias added to the attention scores; used in LLaMA and in BLOOM | 4 |
| Residual connection | Sublayer(x) + x. The identity path that carries gradients back to early layers and makes deep stacking trainable | 5, 6 |
| Layer normalisation | Subtract the token's own mean, divide by its standard deviation, then apply a learnt gamma and beta | 5 |
| Post-LN · Pre-LN | Normalise after the residual addition, as in the original paper, against before the sublayer, as in modern deep stacks | 5, 6 |
| Position-wise feed-forward | Two linear layers with ReLU, GELU or SwiGLU between, expanding roughly fourfold; applied to each token independently | 5, 6 |
| Cross-attention | Query from the decoder, Key and Value from the encoder's final states; the bridge that keeps generation anchored to the source | 6, 7 |
| Autoregressive generation | Each predicted token is fed back as the next input until the end-of-sequence token; le, chat, dort in the worked example | 6 |
| Cross-entropy loss | Measures the divergence between the predicted vocabulary distribution and the true token; computable for every position in parallel | 7 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Why can a recurrent model not use a GPU efficiently?
> Time step t cannot begin until t minus one has finished, so the data is processed in series and most of the parallel
> compute sits idle. Topic 1
**Q2.** Name the three roles every token plays in self-attention, and where they come from.
> Query, Key and Value, produced by projecting the embedding matrix X through the learned matrices Wq, Wk and Wv.
> Topic 2
**Q3.** Why divide the attention scores by the square root of dk?
> As dk grows the raw dot products grow with it, pushing the softmax into saturation where the gradients vanish. The
> scaling holds the scores in a trainable range. Topic 2
**Q4.** How does a causal mask stop a model reading ahead?
> Future positions are set to minus infinity before the softmax, so they come out at exactly zero weight. Position i can
> attend only to 0 to i. Topics 2, 6
**Q5.** Why is one attention head insufficient?
> Softmax concentrates on the single most dominant connection, so secondary relationships, such as a pronoun
> reference alongside a syntactic one, are lost. Topic 3
**Q6.** After h heads finish, what are the two remaining steps?
> Concatenate the outputs into one wide h × dv matrix, then project through Wo back to dmodel. Topic 3
**Q7.** "The dog chased the cat" and "The cat chased the dog". What does pure self-attention see, and what is the
> fix?
> The same attention distributions, because weights come from content alone. A positional encoding added to the
> embeddings breaks that symmetry without reintroducing recurrence. Topic 4
**Q8.** Give two advantages of fixed sinusoidal encoding over a learned embedding table.
> Zero extra parameters, and length generalisation past anything seen in training, where a learned table is capped at its
> training maximum, for example 512 tokens. Topic 4
**Q9.** Write the residual formula and say what it protects.
> Output = Sublayer(x) + x. The identity path carries gradients back to the early layers, which is what makes a deep stack
> trainable. Topic 5
**Q10.** Where does dropout sit in an encoder block, and at what rate?
> Three places at p = 0.1: after attention, after the feed-forward network, and immediately after the positional encodings
> are added to the embeddings. Topic 5
**Q11.** In cross-attention, which side supplies Q, and which supplies K and V?
> Q from the decoder, saying what it needs next; K and V from the encoder's final states. That routing is what keeps
> generation anchored to the source. Topics 6, 7
