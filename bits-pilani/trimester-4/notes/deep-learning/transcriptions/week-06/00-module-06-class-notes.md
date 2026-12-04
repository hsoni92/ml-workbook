# Module 6: Transformers II: Design Variants and LLMs

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Eight topics in three parts, following the module's five lessons. Each part assumes the one before it.
- **Part A.** Design variants and encoder-only models · Lesson 1
  - **1.** Transformer design variants: three families from one blueprint
  - **2.** BERT and encoder-only models: bidirectional reading and two training objectives
- **Part B.** Decoder-only models and large language models · Lesson 2
  - **3.** GPT and decoder-only models: one stack, one objective
  - **4.** Introduction to LLMs: scaling laws, Chinchilla and emergent abilities
- **Part C.** Efficiency, tokenisation, inference and transfer · Lessons 3, 4 and 5
  - **5.** Advanced topics: the memory wall, FlashAttention and sparse attention
  - **6.** Tokenisation and vocabulary: BPE, WordPiece and SentencePiece
  - **7.** Inference and decoding: greedy, beam, temperature, top k and nucleus
  - **8.** Transfer learning: pre-train once, fine-tune anywhere

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
Module 5 built one architecture. This module is what the field did with it. The same encoder decoder blueprint split
into three families, each keeping the self-attention and feed-forward fundamentals and changing only what a token
is allowed to see, and that one choice decides what the model is good at.
From there the module follows the practical consequences. Bidirectional reading needs an artificial training task,
which is masked language modelling. Stripping the encoder away gives the autoregressive loop behind modern
frontier models, and scaling that loop produces behaviour the loss curve alone does not predict. Long contexts then
hit a quadratic wall, which hardware aware attention and sparsity attack. Before any of it runs, text has to become
integers, and after it runs, a probability distribution has to become a word. The module closes on the workflow that
makes all of this affordable: pre-train once, fine-tune anywhere.

### Learning objectives
By the end of this module, you will be able to:
1. Distinguish the encoder-only, decoder-only and encoder decoder variants, and match each to the tasks it suits.
2. Explain BERT's bidirectional encoder stack and its two pre-training objectives, masked language modelling and next sentence prediction.
3. Describe decoder-only autoregressive generation and causal masking, and explain the scaling laws and emergent abilities of large language models.
4. Compare the techniques that break the quadratic attention bottleneck, and the three subword tokenisation standards.
5. Select a decoding strategy for a given task, and explain the pre-train then fine-tune workflow of transfer learning.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Three families, what each may see, the task each suits | 1 · Variants and encoder-only | LO 1 |
| 2 | Bidirectional reading, masked language modelling, NSP | 1 · Variants and encoder-only | LO 2 |
| 3 | Removing the encoder, the autoregressive loop, the causal mask LLMs | 2 · Decoder-only models and | LO 3 |
| 4 | Next-token pre-training, scaling laws, emergent abilities LLMs | 2 · Decoder-only models and | LO 3 |
| 5 | The memory wall, FlashAttention, sparse attention, MoE and MLA tokenisation | 3 · Advanced techniques and | LO 4 |
| 6 | Why subwords, BPE, WordPiece, SentencePiece, the trade-off tokenisation | 3 · Advanced techniques and | LO 4 |
| 7 | Greedy and beam search, temperature, top k, nucleus sampling strategies | 4 · Inference and decoding | LO 5 |
| 8 | Static embeddings, the RNN bottleneck, pre-train then fine-tune | 5 · Transfer learning | LO 5 |

## Transformer Design Variants

### Part A: Lesson 1
*Topic 1 of 8 · Serves learning objective 1*

### One blueprint, three forks
The 2017 architecture rests on three innovations: self-attention, which lets every token analyse its relationship with
every other token at once instead of waiting in a recurrent queue; cross-attention, where the decoder looks back
across the encoder's output during generation; and positional encoding, which injects sequence coordinates into
the embeddings because a parallel system has no natural sense of order.
What splits the field into three families is not a new mechanism. It is a decision about what a token is permitted to
see.

### Encoder-only: read everything at once
The hallmark is unmasked, fully bidirectional self-attention. Every token attends to every other token, to its left and
to its right, in the same instant, as though the whole paragraph were visible at once. That makes the family a
comprehension engine rather than a generator: sentiment analysis, named entity recognition, extraction, and dense
semantic vectors for search. It does not perform open-ended generation at all.
> *WHAT EACH FAMILY MAY SEE, AND WHAT IT IS FOR*
Family                     Attention                           Generates                     Built for
Encoder-only               Unmasked, fully bidirectional       No open-ended                 Classification, extraction,
BERT                                                           generation                    embeddings for search
Decoder-only               Strictly causal, no look-           Autoregressive, token         Chat, code synthesis, creative
GPT, Llama                 ahead                               by token                      writing
Encoder decoder            Bidirectional encoder plus          Managed                       Translation, summarisation,
T5, BART                   cross-attention in the              autoregressive                question answering
decoder
The fundamentals do not change every variant keeps the same self-attention and feed-forward layers; only what a token is allowed to
see is different
*Figure 1.1 The three design variants compared on what each may attend to, whether it generates, and the work it is built for.*

### Decoder-only: predict what comes next
The constraint here is the causal mask. A token is blocked from seeing anything after it, so it attends only to itself
and to what came before. The token generated at step T becomes part of the input context for step T plus one,
which is autoregressive generation. Stripping away the encoder stack and the cross-attention layers that joined the
two leaves one uniform column of blocks, and that is what powers chat, code synthesis and creative writing.

### Encoder decoder: both, with a bridge
The encoder builds a fully bidirectional map of the source, capturing its intent; the decoder then generates the target
while querying that map through cross-attention and keeping strict causal rules over its own output. T5 and BART
are the examples. The dual stack is the standard for translation, abstractive summarisation and extracting a pinpoint
answer from dense reference text. Choose by task: bidirectional layouts for understanding, causal layouts for
generation, and the dual stack when one sequence has to become another.

## Bert and Encoder-Only Models

### 2        BERT and Encoder-Only Models
*Topic 2 of 8 · Serves Learning Objective 2*

### Why one direction is not enough
A unidirectional model reads strictly left to right or right to left, which creates a context bottleneck. Processing "bank"
left to right, it meets the word before it ever sees "river" or "deposit", so it is relying purely on past history with no
knowledge of what follows. BERT reads the whole sequence in both directions at once through the Transformer's
encoder stack, so the meaning of every word is shaped by every other word around it.

### Masked language modelling
Bidirectional reading creates a training problem: a model that can look ahead will simply read the answer it is meant
to predict. Masked language modelling solves it by randomly selecting fifteen per cent of the tokens before the
sequence enters the network and hiding them, most behind a literal [MASK] token. The model must fill the blank
from the surrounding context alone. Because only part of the sequence is disrupted, the remaining eighty-five per
cent is still intact context to learn from.
> *TWO OBJECTIVES, TRAINED AT THE SAME TIME, THEN ONE CHEAP ADAPTATION*
> *OBJECTIVE 1 · MLM                                                      OBJECTIVE 2 · NSP*
Hide 15 per cent of the tokens                                         Did sentence B really follow A?
Most behind a [MASK] token; the model fills the blank from             Half the pairs are consecutive, IsNext; half are random,
both sides                                                             NotNext
The other 85 per cent stays as uncorrupted context                     Forces inter-sentence logic, which question answering needs
Phase 1 · Pre-training         BooksCorpus and English Wikipedia, over 3.3 billion words. Expensive, and done once
Phase 2 · Fine-tuning          Add a small task-specific layer, train briefly on labelled data. Minutes, not weeks
The ambiguity test left to right, a model meets "bank" before it sees "river" or "deposit"; only reading both sides settles which meaning
applies
*Figure 2.1 The two pre-training objectives BERT runs concurrently, and the two-phase workflow that makes the result cheap to reuse.*

### Next sentence prediction
Word-level understanding is not document-level coherence, so BERT trains a second objective concurrently. The
model is fed pairs of sentences: in half the cases sentence B is the one that actually followed sentence A, labelled
IsNext; in the other half it is a random sentence from elsewhere in the corpus, labelled NotNext. That binary task
forces the encoder to learn inter-sentence logic, which is what makes the model effective at question answering and
textual inference.

### Pre-train once, fine-tune cheaply
Phase one is a single expensive run over huge unlabelled corpora, BooksCorpus and English Wikipedia, more than
3.3 billion words, solving millions of masking and coherence puzzles to build a general purpose language model.
Phase two is fast: take the pre-trained base, stack a small task-specific layer on top, and train briefly on a labelled
dataset. With little data and little compute that yields strong results on sentiment analysis, question answering or
entity extraction. The bridge between the two phases is transfer learning, which Topic 8 returns to.
The result reset the industry benchmarks on text classification, question answering and named entity recognition at
once, and it did so from a single pre-training run that anyone could then adapt. That is the argument for the
encoder-only family in one line: the expensive part is paid once, and the understanding it produces is general
enough to be reused.

## Gpt and Decoder-Only Models

### Part B: Lesson 2
*Topic 3 of 8 · Serves learning objective 3*

### Removing half the architecture
Classic systems used a dual stack: an encoder for the input, a decoder for the output. As models scaled to billions
of parameters, a single unified stack of decoder blocks proved more efficient. Removing the encoder also removes
the cross-attention layers that joined the two, which leaves a clean uniform column that scales well, has fewer
distinct components, and puts all of its compute behind one generative objective.

### Every task as a completion puzzle
A decoder-only model does not have a separate mode for reasoning or for code. It reframes every problem as
completion. Given a prompt, one forward pass predicts the most probable next token; that token is appended to the
context; the expanded sequence goes back in to predict the next. The loop repeats until a stop condition or a
dedicated end-of-sequence token. Four stages turn continuously: input sequence, forward pass, probability
distribution, sample and append.
> *FROM TEXT IN TO ONE TOKEN OUT, AND BACK ROUND*
> *1 · TOKENISE                       2 · N BLOCKS                         3 · PROJECT                         4 · SAMPLE AND*
APPEND
Text to integer IDs                Causal self-                         Hidden states to
Then embeddings plus               attention and feed-                  logits, then                        The output
positional coordinates      →      forward                      →       softmax                      →      becomes the next
No encoder, no cross-                A probability distribution          input
attention, one uniform               over the vocabulary                 Until a stop condition or
column                                                                   end-of-sequence token
The causal mask             Before the softmax, set every entry where column j > row i to minus infinity; after the softmax those
positions are exactly zero
What removing the           Fewer distinct components, a uniform layout that scales, and all compute behind one objective
encoder buys
*Figure 3.1 The four stages of the autoregressive loop, and the mask that keeps parallel training honest.*

### The causal mask, written out
Training processes the whole sequence at once for efficiency, which creates the obvious problem: step two must not
know what step three produced. Before the softmax runs on the raw attention score matrix, an upper triangular
mask is applied. Wherever the column index j exceeds the row index i, meaning any future position, the value is set
to negative infinity. After the softmax those entries drop to exactly zero, so attention looks strictly backward.

### The path a prompt takes
Raw text is broken into integer token IDs by the tokeniser. The IDs map to dense embedding vectors and are
combined with positional coordinates. The data then passes through N stacked blocks of causal self-attention and
position-wise feed-forward layers. The final block emits hidden states, which a projection turns into a vocabulary-
wide array of logits; a softmax converts those to probabilities, a token is sampled, appended, and the loop restarts.

## Introduction to LLMs

### 4       Introduction to LLMs
*Topic 4 of 8 · Serves Learning Objective 3*

### One simple objective, repeated at scale
Every advanced large language model rests on predicting the next token over an enormous corpus. In pre-training,
a base model is fed trillions of tokens from libraries, websites and open-source code. It reads the context window,
computes a vocabulary-wide probability distribution, predicts, and updates its weights by backpropagation from its
errors. Given "the cat sat on the", it returns a distribution with "mat" ranked well above "rug" or "roof". Repeat that
billions of times and syntax, semantics, world facts and reasoning patterns all accumulate in the weights.

### Scaling laws, and the Chinchilla constraint
Before committing capital to a full training run, labs rely on scaling laws. As parameters N, data volume D or
compute C rise, test loss falls linearly on a log-log scale, and that power-law relationship is dependable enough to
extrapolate from cheap small runs. DeepMind's Chinchilla study added the constraint that matters in practice:
scaling parameters alone produces inefficient, undertrained models. To stay compute-optimal, data volume must
scale in proportion to parameter count, with compute roughly C = 6ND.
> *WHAT SCALE BUYS, AND WHAT IT DOES NOT*
> *PREDICTABLE                                                          NOT PREDICTABLE*
Test loss follows a power law                                        Emergent abilities jump
Straight line on a log-log scale against N, D or C                   Flat, then a sharp rise once a scale threshold is crossed
Cheap small runs extrapolate to large ones                           Arithmetic, harder reasoning, in-context learning
The Chinchilla                Parameters alone leave a model undertrained. Data must scale with parameters, at roughly C = 6ND
constraint
Data quality                  A smaller model overtrained on curated data beats a larger one trained on noisy web text
Alignment                     SFT then RLHF turns a base model that autocompletes into an assistant that helps
The open argument some researchers hold that emergence is partly an artefact of rigid accuracy measures that hide slow, steady gains
*Figure 4.1 The predictable and the unpredictable consequences of scale, with the three constraints that now matter as much as size.*

### Emergent abilities
Scaling laws forecast loss, not capability. An emergent ability is absent in smaller models and appears suddenly
once a critical scale threshold is crossed: multi-step arithmetic, harder mathematics, and in-context learning, where
the model masters a new task from a few examples in the prompt without any weight update. The capability curve
runs almost flat and then jumps. The module notes the open argument too, that emergence may partly be an
artefact of rigid accuracy measures which conceal slow, steady gains.

### After scale: data quality and alignment
Raw scale is no longer the only lever. Overtraining a smaller model on curated, high quality data consistently beats
a larger model trained on noisy web text. And pre-training alone produces a base model that autocompletes, not an
assistant: supervised fine-tuning followed by reinforcement learning from human feedback is what shapes it
into something helpful, safe and conversational. The wider shift is from bigger is better to efficient is better, judged
on inference cost, latency and deployment limits rather than benchmark scores alone.
Read the three together and the picture is a field that has stopped treating parameter count as the single lever.
Scale still buys capability, but a curated corpus, an alignment pipeline and a model that is affordable to serve now
decide whether that capability reaches anyone.

## Advanced Topics in Transformers

### Part C: Lessons 3, 4 and 5
*Topic 5 of 8 · Serves learning objective 4*

### The bottleneck is memory, not arithmetic
Standard attention scales quadratically, at order T squared in the sequence length T, so doubling the context
quadruples the memory requirement. Profile a modern GPU and the surprise is where the time goes: the device is
memory-bandwidth bound, not compute bound. The tensor cores are fast and mostly idle, waiting for data to
cross the memory bus.

### FlashAttention: move less data
The 2022 answer does not approximate the mathematics. FlashAttention computes exact attention and optimises
how data moves through the memory hierarchy. Tiling breaks the Query, Key and Value matrices into blocks small
enough to sit inside the GPU's fast on-chip SRAM, bypassing the slower high bandwidth memory during processing.
On the backward pass it declines to store the huge intermediate attention map at all, recomputing it cheaply from
stored block metadata. It trades arithmetic, which is cheap, for input and output traffic, which is not.
FOUR WAYS PAST THE QUADRATIC WALL
Technique                       What it changes                                  What it buys
FlashAttention                  Tiles Q, K and V into blocks that fit in fast    Exact attention, far less memory traffic
on-chip SRAM, and recomputes the
attention map on the backward pass
Sparse attention                Top k tokens chosen at runtime, or fixed         A shorter effective sequence length
DSA and NSA                     hierarchical local windows
Mixture of Experts              A router sends each token to one of              Parameter capacity without the compute cost
several specialist feed-forward blocks
Latent KV compression           Downsamples the key-value cache to a             Lower memory bandwidth during generation
low-rank vector per token
Why it is a memory problem the module's profiling figure has dense matrix multiplication at 99 per cent of raw operations but memory
traffic at 61 per cent of runtime
*Figure 5.1 The four interventions, what each one actually changes, and the bottleneck each is aimed at.*

### Sparse attention: attend to less
In a standard layer every token attends to every other, including pairs with no semantic connection. Sparse attention
restricts the calculation to the tokens that matter. Data-dependent sparse attention identifies and selects the top k
most critical tokens at runtime; neural sparse attention enforces structured, hierarchical local windows from a fixed
pattern. Both shorten the effective sequence length, which is what gets past the quadratic wall.

### Three structural interventions
Mixture of Experts replaces the fixed feed-forward network with a set of specialist blocks and a router that sends
each token to the best one, which buys parameter capacity without buying compute. Latent KV compression
downsamples the key-value cache into a compact low-rank vector per token, cutting memory bandwidth during
generation. Hybrid stacks interleave standard long-context attention layers with linear-time sequence layers such
as state space models. Each attacks a different bottleneck: compute, memory bandwidth, and long-context
efficiency.

## Tokenisation and Vocabulary

### 6      Tokenisation and Vocabulary
*Topic 6 of 8 · Serves Learning Objective 4*

### Why subwords exist
A network needs discrete numbers. Mapping every unique word to a number creates a vocabulary crisis, because
human language has millions of words and any rare term, technical word or typo at deployment time becomes an
out-of-vocabulary failure. Going the other way, pure character-level tokenisation never meets an unknown token but
makes sequences explode in length and dilutes meaning across long chains of letters. The subword objective is the
middle path: a compact fixed vocabulary that can represent any string without ever emitting an unknown token.

### Byte Pair Encoding
BPE began as a compression trick and builds its vocabulary from the bottom up. Every character starts as a base
item; the algorithm scans the corpus, finds the most frequent adjacent pair, and merges it into a new subword token.
The merge loop repeats until the target vocabulary size is reached. It captures real morphology: a rare word such as
"unhappiness" breaks cleanly into un, happi and ness, which keeps the sequence short while preserving the
sense. It is the GPT family's tokeniser.
> *THREE STANDARDS, THREE DIFFERENT MERGE RULES*
Algorithm                How it decides a merge                 Signature                          Used by
BPE                      Merges the most frequent               unhappiness to un, happi,          The GPT family
adjacent pair, repeatedly              ness
WordPiece                Merges the pair that maximises         playing to play, ##ing             BERT
likelihood, scored by pointwise
mutual information
SentencePiece            Runs BPE or Unigram over a raw         Spaces become a meta               T5, mBERT
Unicode stream, space included         character; fully reversible
Word level fails            Millions of words, and any rare term or typo becomes an out-of-vocabulary failure
Character level fails       No unknown tokens, but sequences explode and meaning is diluted across chains of letters
The trade-off               A larger vocabulary shortens sequences but costs memory
*Figure 6.1 The three subword standards compared on how each chooses a merge, and the two failure modes they exist to avoid.*

### WordPiece
Built for BERT, WordPiece replaces raw frequency counting with a statistical test. Before merging a candidate pair it
computes a pointwise mutual information score to judge whether the merge maximises the language model
likelihood on the training data, so combinations are chosen for informational value rather than repetition alone. It
also marks continuation explicitly: any subword appearing in the middle or at the end of a word carries a ## prefix,
so "playing" becomes play followed by ##ing.

### SentencePiece, and the trade-off
BPE and WordPiece both rely on spaces to find word boundaries before they start, which works in English and fails
in Chinese, Japanese or Thai. SentencePiece treats the document as a raw unbroken Unicode stream and the
space as just another character, replacing it with a meta character, so no language-specific pre-tokenisation is
needed. It is fully reversible, and it can run BPE or Unigram as its internal engine, which is why it is the default for
multilingual models such as T5 and mBERT. The engineering trade-off is constant: a larger vocabulary shortens
sequences but costs more memory.

## Inference and Decoding Strategies

### 7       Inference and Decoding Strategies
*Topic 7 of 8 · Serves Learning Objective 5*

### The search space problem
A trained model does not hand over an answer; it hands over a probability for every word in its vocabulary.
Decoding is what turns that into text. The goal is a sequence y that maximises P(y given x) for the prompt x, but the
search space grows exponentially with sequence length, so an exact global solution is out of reach. Everything that
follows is an approximation, and they fall into two camps: local optimisation at each step, and controlled
randomness.

### Greedy and beam search
Greedy search takes the single highest scoring token at every step. It is fast and myopic: a token that looks best
now can lead somewhere repetitive or incoherent, and the path it follows need not be the globally optimal sequence.
Beam search carries k parallel hypotheses forward, the beam width, scoring them cumulatively and pruning the
weaker ones. It improves structure, but both deterministic methods share the same flaw: dull, safe, often repetitive
text.
> *FIVE STRATEGIES, AND WHAT EACH ONE IS FOR*
Strategy                      How it picks                                           Suits
Greedy search                 The highest scoring token, every step                  Fast, but myopic and repetitive
Beam search                   Keeps k hypotheses, scores cumulatively,               Reasoning, mathematics, factual code
prunes the rest
Temperature                   Divides the logits by T before the softmax             T above 1 for diversity, below 1 for
confidence
Top k                         Samples from the k most probable tokens only           Prunes the chaotic long tail
Nucleus, top p                Smallest set whose cumulative mass reaches             Dialogue and creative text; the modern
p, about 0.9                                           default
Why top p beats a fixed k the nucleus shrinks when the model is confident and expands when it is uncertain, which a fixed pool size
cannot do
*Figure 7.1 The deterministic and stochastic decoding strategies, how each selects a token, and the task each one fits.*

### Temperature and top k
Temperature reshapes the distribution before the softmax by dividing the raw outputs by a factor T. Above one, the
curve flattens and unusual words gain odds, which is diversity. Below one, it sharpens and the model sticks to
confident choices. High temperature alone would let nonsense through, so top k filtering restricts sampling to the k
most probable tokens and prunes the chaotic long tail.

### Nucleus sampling, and matching the task
A fixed k is the weakness: when the model is confident it admits chaotic low probability tokens, and when it is
uncertain it cuts off valid options. Nucleus sampling, or top p, sizes the pool dynamically. It sums probabilities from
highest downwards and stops the moment the cumulative mass reaches p, typically around ninety per cent, so the
nucleus shrinks when the model is sure and expands when it is not. That adaptiveness is why it is the modern
default. Match the strategy to the task: deterministic methods for reasoning, mathematics and factual code,
stochastic sampling for dialogue, creative text and open-ended storytelling.

## Transfer Learning Using Transformers

### 8       Transfer Learning using Transformers
*Topic 8 of 8 · Serves Learning Objective 5*

### Two limits that held NLP back
Static embeddings such as Word2Vec assigned one rigid vector per word, so "bank" carried identical coordinates
in a financial report and in a description of a river. The RNN bottleneck was structural: sequential processing could
not be parallelised across modern hardware, and context was lost over long sequences, which made large-scale
general language training unfeasible. Both had to go before pre-training at scale was possible.

### What the Transformer changed
Multi-head self-attention replaced the sequential loop. Raw text is split into tokens, the token vectors are combined
with positional encodings, parallel Q, K and V projections compute attention, and a residual add and norm step
feeds the result into the feed-forward output. The scoring is scaled dot-product attention: softmax of Q times K
transpose divided by the square root of dk, multiplied by V, with the scaling there to keep gradients stable. Running
it across several heads in parallel captures syntax, word reference and deep semantics at every layer at once.
That is also what fixed the static embedding problem. Because each token's representation is rebuilt from the
sequence around it at every layer, a word such as "bank" no longer carries one fixed set of coordinates; it carries
whatever the surrounding words make of it, which is exactly the context sensitivity Word2Vec could not provide.
> *WHAT WAS HOLDING NLP BACK, AND WHAT REPLACED IT*
> *BEFORE                                                                  AFTER*
Static embeddings and the RNN bottleneck                                Multi-head self-attention
One rigid vector per word, whatever the context                 →       Tokens, plus positional encodings, then parallel Q, K and V
Sequential processing, no parallelism, context lost over                Residual add and norm into the feed-forward output
length
Phase 1 · Pre-training       Billions of unlabelled tokens, high cost, done once. BERT, GPT, T5
Phase 2 · Fine-tuning        Pre-trained weights, a small task layer, a targeted labelled set. Minutes on one GPU
What it unlocks              Classification, translation and question answering, all from the same base
Scaled dot-product attention softmax of Q K transpose divided by the square root of dk, times V, with the scaling there to keep gradients
stable
*Figure 8.1 The two limits the Transformer removed, and the two-phase workflow that turned one expensive training run into many cheap ones.*

### The NLP ImageNet moment
That combination made transfer learning practical. Phase one is pre-training: a model such as BERT, GPT or T5
sees billions of unlabelled tokens at high computational cost and learns the structure of the language. Phase two is
fine-tuning: take those weights, add a small task-specific layer, and train on a targeted labelled dataset. Because the
model already understands language, this needs a fraction of the data and compute, and fine-tuning for a task such
as sentiment analysis can reach near state of the art in minutes on a single GPU.

### Why this is the module's closing idea
Pre-train once, fine-tune anywhere is what makes everything else in this module affordable. The variants of Topic 1
are only useful because a base model can be adapted rather than rebuilt; BERT's two objectives in Topic 2 exist to
produce a reusable base; and the efficiency work of Topic 5 matters because the same base is served again and
again. Classification, translation and question answering all come off one expensive run and many cheap ones.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *TRANSFORMERS II: DESIGN VARIANTS AND LLMS*
One blueprint, three families, and everything needed to train, run and reuse them

### Part A: Design Variants and Encoder-Only Models · Lesson 1
> *TOPIC 1                                                            TOPIC 2*
Design variants                                                    BERT and encoder-only
one choice splits the field: what a token may see                  left to right meets "bank" before "river" or "deposit"
encoder-only bidirectional · decoder-only causal · dual            MLM hides 15 per cent · NSP labels pairs IsNext or
stack with cross-attention                                         NotNext
BERT · GPT and Llama · T5 and BART                                 3.3 billion words once, then fine-tune in minutes

### Part B: Decoder-Only Models and Large Language Models · Lesson 2
> *TOPIC 3                                                            TOPIC 4*
GPT and decoder-only                                               Introduction to LLMs
drop the encoder and the cross-attention with it                   next-token prediction over trillions of tokens
every task becomes a completion puzzle                             loss falls on a power law; Chinchilla: C = 6ND
mask j > i to minus infinity before the softmax                    emergent abilities jump · then SFT and RLHF

### Part C: Efficiency, Tokenisation, Inference and Transfer · Lessons 3, 4 and 5
TOPIC 5 TOPIC 6 TOPIC 7 AND 8
Advanced topics                              Tokenisation                                 Decoding, and transfer
quadratic in T, and memory bound,            word level breaks on a typo;                 greedy and beam for reasoning;
not compute bound                            character level explodes                     temperature, top k, top p for dialogue
FlashAttention tiles into SRAM and           BPE merges by frequency ·                    the nucleus resizes with the
recomputes                                   WordPiece by likelihood, with ##             model's confidence
DSA and NSA · MoE · latent KV ·              SentencePiece reads raw                      pre-train once, fine-tune anywhere
hybrid stacks                                Unicode, spaces included
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
The families differ by                       The constraint has moved to                   One expensive run, many
permission, not by parts                     memory                                        cheap ones
Every variant keeps the same self-           Attention is quadratic in sequence            Masked pre-training, scaling laws
attention and feed-forward layers.           length, and on real hardware the              and efficiency work all serve the
What changes is whether a token              cost shows up as data movement                same economics: build a general
may look right as well as left, and          rather than arithmetic.                       base once, then adapt it with a
that single permission decides               FlashAttention, sparsity, MoE and             small layer and a little labelled data
whether the model understands or             KV compression are all answers to             for each task that follows.
generates.                                   that, not to the mathematics.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Encoder-only | Unmasked bidirectional attention; built for classification, extraction and embeddings, and does no open-ended generation. BERT | 1, 2 |
| Decoder-only · encoder | A causal stack with no encoder at all (GPT, Llama), against a bidirectional decoder                         encoder joined to a causal decoder by cross-attention (T5, BART) | 1, 3 |
| Masked language modelling | Fifteen per cent of tokens are hidden, mostly behind [MASK], and predicted from both sides; the other 85 per cent stays as context | 2 |
| Next sentence prediction | Sentence pairs labelled IsNext or NotNext, half consecutive and half random, to force inter-sentence logic | 2 |
| Causal mask · | Entries where column j exceeds row i go to minus infinity before the softmax, so autoregression                  each predicted token is appended and fed back for the next step | 1, 3 |
| Scaling laws | Test loss falls linearly on a log-log scale as parameters N, data D or compute C rise, which lets small runs forecast large ones | 4 |
| Chinchilla constraint | Parameters alone leave a model undertrained; data must scale in proportion, with compute roughly C = 6ND | 4 |
| Emergent ability | A capability absent in smaller models that appears suddenly past a scale threshold, such as in-context learning | 4 |
| SFT · RLHF | Supervised fine-tuning then reinforcement learning from human feedback; what turns a base model that autocompletes into an assistant | 4 |
| Memory-bandwidth bound | The GPU waits on data movement rather than arithmetic, which is why attention is an input and output problem before it is a maths problem | 5 |
| FlashAttention | Exact attention made fast by tiling Q, K and V into on-chip SRAM and recomputing the attention map on the backward pass | 5 |
| Sparse attention · MoE | DSA selects the top k tokens at runtime and NSA enforces fixed windows, shortening the sequence; a Mixture of Experts router adds capacity without adding compute | 5 |
| Byte Pair Encoding | Merges the most frequent adjacent pair repeatedly; unhappiness becomes un, happi, ness. The GPT tokeniser | 6 |
| WordPiece · SentencePiece | Merges that maximise likelihood, marking continuation with ##; against a raw Unicode stream with spaces as a meta character | 6 |
| Greedy · beam search | The single best token at each step, against k parallel hypotheses scored cumulatively; both deterministic, both prone to dull text | 7 |
| Temperature · top k · top p | Divide the logits by T to flatten or sharpen; restrict sampling to the k best; or take the smallest set whose cumulative mass reaches p, so the pool resizes with confidence | 7 |
| Transfer learning | One expensive pre-training run on unlabelled text, then a small task layer and a little labelled data for each downstream task | 2, 8 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** What single decision separates the three Transformer families?
> What a token is permitted to see. The self-attention and feed-forward layers are the same in all three; only the attention
> permission changes. Topic 1
**Q2.** Bidirectional reading creates a training problem. What is it, and how does BERT solve it?
> The model would read the answer it is predicting. Masked language modelling hides 15 per cent of the tokens, so the
> blank must be filled from surrounding context. Topic 2
**Q3.** What does next sentence prediction add that masked language modelling does not?
> Document-level coherence. Pairs labelled IsNext or NotNext, half consecutive and half random, force inter-sentence
> logic, which question answering relies on. Topic 2
**Q4.** Write the causal mask rule, and say when it is applied.
> Set every entry where column j exceeds row i to minus infinity, before the softmax. After the softmax those positions
> carry exactly zero weight. Topics 1, 3
**Q5.** A lab doubles its parameter count and keeps the dataset fixed. What does Chinchilla predict?
> An undertrained, compute-inefficient model. Data volume must scale in proportion to parameters, at roughly C = 6ND.
> Topic 4
**Q6.** What is an emergent ability, and what is the counter-argument?
> A capability absent below a scale threshold and present above it, such as in-context learning. The counter-argument
> is that it may be an artefact of rigid accuracy measures hiding steady gains. Topic 4
**Q7.** Profiling shows the GPU idle during attention. What is the cause, and what does FlashAttention change?
> The device is memory-bandwidth bound, waiting on data movement. FlashAttention tiles Q, K and V into fast on-chip
> SRAM and recomputes the attention map, keeping the result exact. Topic 5
**Q8.** Why not tokenise by whole words, and why not by single characters?
> Words give out-of-vocabulary failures on any rare term or typo. Characters give no unknowns but make sequences
> explode in length and dilute meaning. Topic 6
**Q9.** What does SentencePiece do that BPE and WordPiece cannot?
> It reads a raw Unicode stream with the space as just another character, so it needs no language-specific pre-
> tokenisation and works for Chinese, Japanese or Thai. Topic 6
**Q10.** Top k and top p both prune the vocabulary. Why is top p the modern default?
> A fixed k admits noise when the model is confident and cuts valid options when it is not. The nucleus resizes, shrinking
> on confidence and expanding on uncertainty. Topic 7
**Q11.** State the two limits that made large-scale general language training unfeasible before the Transformer.
> Static embeddings, one rigid vector per word regardless of context, and the RNN bottleneck, sequential processing
> that could not be parallelised and lost context over length. Topic 8
