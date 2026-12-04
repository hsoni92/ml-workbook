# Module 12: LLM Fine-Tuning, LoRA and Agent Orchestration

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Nine topics in four parts, following the module's five lessons. Each part assumes the one before it.
- **Part A.** Adapting a pre-trained model · Lesson 1
  - **1.** LLM fine-tuning overview: full against parameter-efficient, and what separates them
  - **2.** LoRA: the factorisation, where it attaches, how it starts, and why merging is free
- **Part B.** Making adaptation affordable · Lesson 2
  - **3.** QLoRA and advanced PEFT: four-bit base weights, three families, and virtual tokens
  - **4.** The fine-tuning pipeline: curation, the training loop, and three kinds of evidence
- **Part C.** Changing the context instead · Lesson 3
  - **5.** Retrieval-augmented generation: the offline index, the online chain, and grounding
  - **6.** AI agents: PEAS, the reasoning engine, four behaviours, and the loop
- **Part D.** Systems that act · Lessons 4 and 5
  - **7.** Agentic RAG: retrieval as a decision, the five-stage loop, and the evaluator
  - **8.** Agent orchestration: the single-agent bottleneck, four patterns, and the protocols
  - **9.** Applications in production: why generic chatbots fail, and what approval requires

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
A pre-trained large language model already knows a great deal. This module is about the three things that can be
done with that knowledge, and they are genuinely different from one another.
The first is to change the weights, which is fine-tuning: LoRA learns a low-rank correction beside frozen weights and
merges it back before inference, and QLoRA holds the frozen base in four bits. The second is to leave the weights
alone and change what the model is given, which is retrieval-augmented generation. The third is to stop treating
the model as the system, building agents that perceive, decide, call tools and correct themselves, and coordinating
them. The module finishes on deployment.

### Learning objectives
By the end of this module, you will be able to:
1. Differentiate full parameter fine-tuning from parameter-efficient fine-tuning, in architecture and in the trade-offs each one accepts.
2. Explain the LoRA low-rank factorisation, where it attaches inside a transformer layer, how A and B are initialised, and why merging leaves inference unchanged.
3. Choose a strategy for a given hardware budget, placing QLoRA, prompt tuning and prefix tuning within the additive, reparameterisation and selective families.
4. Run a fine-tuning pipeline end to end, from instruction and response curation through the supervised loop to quantitative and qualitative evaluation.
5. Build a retrieval-augmented generation system with LangChain, then extend it with agents, agentic retrieval and the four orchestration patterns.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Full fine-tuning against PEFT, and the cost that separates them model | 1 · Adapting a pre-trained | LO 1 |
| 2 | The factorisation, where it attaches, how A and B start, and merging model | 1 · Adapting a pre-trained | LO 2 |
| 3 | Four-bit NF4, the three families, and virtual-token methods affordable | 2 · Making adaptation | LO 3 |
| 4 | Curation, templates, the training loop, and three kinds of evidence affordable | 2 · Making adaptation | LO 4 |
| 5 | The offline index, the online chain, top k and temperature instead | 3 · Changing the context | LO 5 |
| 6 | PEAS, four behaviours, and the observe to refine loop instead | 3 · Changing the context | LO 5 |
| 7 | Retrieval as a decision, and what the evaluator buys | 4 · Systems that act | LO 5 |
| 8 | The single-agent bottleneck, four patterns, MCP against A2A | 4 · Systems that act | LO 5 |
| 9 | Why generic chatbots fail, and what auditability decides | 4 · Systems that act | LO 5 |

## Llm Fine-Tuning Overview

### Part A: Lesson 1
*Topic 1 of 9 · Serves learning objective 1*

### The direct approach, and what it costs
Full fine-tuning updates every weight and bias in the model during backpropagation. No layers are frozen, so the
gradient flows end to end, from the embeddings to the output head, reshaping the learned representations for the
target task. The consequence is that compute and memory mirror pre-training, often hundreds of gigabytes of GPU
memory, because optimiser states and gradients must be held for every parameter.

### Its upside and its two risks
The upside is maximum adaptability: the best available performance ceiling for a highly specialised domain,
provided there is enough data. The first risk is catastrophic forgetting, where over-training distorts the
foundational features learned during pre-training. The second is the resource bar, which makes the approach
infeasible on consumer or mid-tier hardware without model parallelism. Cost scales linearly with model size, which
rules it out beyond roughly seven billion parameters on ordinary infrastructure.
CHOOSING BETWEEN THE TWO ROUTES
Question                              Full fine-tuning                                      PEFT, and LoRA in particular
What changes                          Every weight and bias in the network                  A small set of added parameters; the
backbone stays frozen
What it costs                         Pre-training scale compute and memory                 Feasible on one consumer GPU
When it wins                          Maximum precision, a large proprietary                Rapid domain adaptation, limited
dataset, high-resource infrastructure                 hardware, several task-specific variants
What it risks                         Catastrophic forgetting of pre-trained                A small accuracy gap where the last few
features                                              points matter
The practical default PEFT delivers more than ninety-five per cent of the performance at a fraction of the cost, so it is the default for
most applications. That is a default, not a law: where the last few points of accuracy carry real value and the infrastructure exists, full fine-
tuning still wins
*Figure 1.1 The two routes compared on the four questions that actually decide the choice.*

### The opposite stance
Parameter-efficient fine-tuning, or PEFT, freezes the vast majority of the original weights and trains only a small
subset: either newly added modules or a few selected layers. Three numbers make the case. Roughly nought
point one to one per cent of parameters are trained. Training becomes feasible on a consumer GPU with sixteen
gigabytes. And accuracy is comparable to full fine-tuning on most benchmarks, which is the figure that turned PEFT
from a compromise into standard practice.

### Three families, and the one examined in detail
LoRA injects low-rank decomposition matrices into the attention layers. Adapter modules are small bottleneck
layers inserted between transformer sub-layers, projecting down to a narrow middle and back up. Prompt and
prefix tuning prepend learnable tokens to the input and never touch the weights at all. LoRA is the one most widely
deployed, and the rest of Part A is about it.

## LoRA, Low-Rank Adaptation

### 2       LoRA, Low-Rank Adaptation
*Topic 2 of 9 · Serves Learning Objective 2*

### The problem, stated in memory
Fine-tuning a model with one hundred and seventy five billion parameters means storing full gradients and optimiser
states for all of them, which consumes hundreds of gigabytes. LoRA's answer is to freeze the pre-trained weights
entirely and train only small task-specific additions, measured against an explicit goal: match full fine-tuning
quality at a fraction of the cost.

### The factorisation, and why it is reasonable
The method rests on an empirical observation: weight updates during fine-tuning tend to lie in a low-dimensional
subspace. A rank r factorisation captures that structure without spending capacity on directions that do not matter.
So rather than a full n by m update, LoRA learns A, of shape r by m, and B, of shape n by r, with r very much
smaller than either. The adapted weight is W nought plus BA, and trainable parameters fall from n times m to r times
n plus m, often a hundredfold to a thousandfold reduction.
> *THE FIVE PIECES, AND WHAT EACH ONE IS RESPONSIBLE FOR*
Piece                         What it does
W nought                      The pre-trained weight matrix. Frozen, receives no gradient, so nothing learned in pre-
training can be overwritten, and no optimiser state is stored for it
A, r by m                     The down projection, to the small rank r. Initialised with random Gaussian values so
gradients have a direction to flow in from the first step
B, n by r                     The up projection, back to the full dimension. Initialised at zero, so the initial update BA is
exactly zero and training starts at the pre-trained model
The rank r                    Typically four to sixteen. It sets how much task-specific change is expressible, and it is
where the parameter count reduction comes from
The merge                     W nought plus BA, computed once before deployment. The served model is structurally
identical to the original, so there is no added latency
The asymmetry is deliberate B at zero and A Gaussian cannot be swapped and cannot both be zero. One makes training start exactly at
the pre-trained model; the other gives the gradient somewhere to go
*Figure 2.1 LoRA in five parts, with the frozen and trainable halves separated.*

### Where it attaches, and how it starts
LoRA sits as a parallel branch beside the frozen weights, most commonly on the query and value projections of
self-attention and optionally in the MLP layers. It does not extend depth and it adds no sequential layers; the two
paths are simply summed. The initialisation matters: B starts at zero, so BA is exactly zero and the adapted model
begins identical to the pre-trained one, while A is Gaussian, so gradients have a direction to flow in. Starting near
identity is what avoids the instability typical of randomly initialised adapters.

### The payoff, and the contrast with adapters
Trainable parameters for a one hundred and seventy five billion parameter model fall to roughly thirty seven million,
GPU memory drops about threefold, and latency is unchanged because W nought plus BA is computed offline
before deployment. Classic adapter layers insert new sequential modules, so every request pays for the extra
depth. That structural difference is why LoRA displaced them.

## QLoRA and Advanced Peft

### Part B: Lesson 2
*Topic 3 of 9 · Serves learning objective 3*

### The number that changed who can fine-tune
A seventy billion parameter model in full fine-tuning demands roughly eight hundred and forty gigabytes of video
memory once gradients and optimiser states are counted, far beyond a single node. With QLoRA, the same model
fits in roughly forty six. The requirement falls by more than an order of magnitude, which is what put large model
fine-tuning within reach of individuals.

### The two things that make it possible
The frozen base model is held in four-bit NF4 precision rather than sixteen bit, which cuts the dominant memory
term, while the adapters themselves still train in sixteen bit so the learning is unaffected. Separately, trainable
parameters stay under nought point one per cent of the original, so gradients and optimiser states, which dominate
full fine-tuning, become almost negligible. Neither alone would be enough; together they put a seventy billion
parameter model on a single consumer card.
WHICH STRATEGY FOR WHICH CONSTRAINT
Strategy                   Use it when                               What it does
LoRA                       The default for most use cases            Near full fine-tuning quality at a fraction of the compute.
Reparameterisation family
QLoRA                      Hardware is the binding constraint        Four-bit NF4 base plus sixteen-bit adapters. Fine-tunes
seventy billion parameter models on one RTX 4090
class card
Adapters                   Sequential insertion is acceptable        Bottleneck layers between transformer blocks. Additive
family, and they do add inference depth
Prompt or prefix           Ultra-light tasks where memory is         Learned virtual tokens, no weight change at all, and no
tuning                     critical and task complexity is low       adapter overhead
Memory, side by side seventy billion parameters in full fine-tuning: about 840 GB. The same model under QLoRA: about 46 GB. The
ratio, rather than either figure, is the point
*Figure 3.1 The parameter-efficient options arranged by the constraint that selects them.*

### Three structural families
Every parameter-efficient method met in practice belongs to one of three families, and holding the map is more
useful than memorising methods. Additive methods insert adapter layers between transformer blocks, adding
parameters in sequence. Reparameterisation methods, of which LoRA is the leading example, decompose the
weight update into low-rank matrices beside the frozen weights. Selective methods add nothing and instead
unfreeze a few chosen layers.

### Virtual tokens, and their honest caveat
Prompt tuning and prefix tuning share one intuition: rather than hand-crafting text prompts, learn the optimal
continuous embedding instructions directly in vector space, which is far more expressive than a sequence of
discrete words. Prompt tuning has the lightest footprint, modifying only the input layer; prefix tuning gives richer
control by affecting activations at every layer. Both are significantly less expressive than adapter-based approaches
on complex tasks, which is why LoRA rather than prompt tuning is the default recommendation for demanding work.

## The Fine-Tuning Pipeline

### 4       The Fine-Tuning Pipeline
*Topic 4 of 9 · Serves Learning Objective 4*

### Stage one, and why it decides the outcome
Curation is the foundation of every successful run. Structure every sample as instruction, context and output: the
instruction says what to do, the context supplies what to do it with, and the output is the target the loss is computed
against. Serialise the records as JSONL, one record per line, for standardised and scalable ingestion. Then quality
control, because low-quality or repetitive data causes overfitting and degrades generalisation. Most disappointing
fine-tuning runs are data problems wearing the costume of a modelling problem.

### The boundary where data becomes model input
Tokenisation maps text to the integers the model consumes. Instruction formatting wraps each input in the
prompt template, so every sample presents itself in the shape it will meet at inference. Batching groups samples for
GPU throughput. If any of these is inconsistent between training and deployment, and prompt formatting is the usual
culprit, the model will appear to have learned less than it really has.
> *WHAT EACH STAGE CONSUMES AND PRODUCES*
Stage                        In                                           Out, and the failure mode to watch
Curation                     Raw documents and examples                   Instruction, context and output triples. Fails on
repetition and narrow coverage, not on volume
Serialisation                Curated samples                              JSONL, one record per line. Fails quietly when a
context field is empty and nothing handles the case
Formatting                   JSONL records                                Tokenised, templated, batched input. Fails when the
template differs between training and inference
Training                     Batches plus a full or LoRA choice           Updated weights or adapters. Fails on a budget
decided too late to change
Evaluation                   A held-out set and a human                   A go or no-go judgement. Fails when only the metrics
are consulted
Data quality wins a smaller clean dataset consistently outperforms a large noisy one. Note how much of the pipeline is finished before
any gradient is taken
*Figure 4.1 The pipeline as five stages, each named with the way it most often goes wrong.*

### Stage two, the training loop
The objective is supervised fine-tuning: minimise cross-entropy against ground truth labels, shifting the weight
distribution towards task-specific outputs. Within that objective the compute budget can be spent two ways, and they
are the two routes from Topic 1. Full fine-tuning updates every parameter, giving maximum flexibility for significant
memory and compute. LoRA freezes the base and trains injected low-rank matrices. The choice is made once,
before training starts, and it decides both the hardware needed and how many task variants can be maintained
afterwards.

### Stage three, and why one metric is never enough
Evaluation needs three kinds of evidence. A held-out validation set confirms generalisation. Quantitative metrics
track training and validation loss together, and the point where the two diverge is where overfitting begins and the
signal to stop. Qualitative review, by hand, assesses instruction-following quality, coherence and edge cases,
because a model can improve on every metric and still be unusable.

## Retrieval-Augmented Generation

### Part C: Lesson 3
*Topic 5 of 9 · Serves learning objective 5*

### Three problems, one answer
Large language models are frozen in time, with fixed training cut-offs. They have no access to private or proprietary
data. And they hallucinate: they generate plausible but fabricated answers, confidently, when the information they
need is missing. RAG does not retrain the model. It injects verified external context at query time, grounding every
response in real, current facts, which is also what makes citation possible.

### The offline pipeline, which runs once
Ingest: document loaders pull from PDFs, URLs, databases and CSV files. Split: a recursive character text splitter
with a chunk size of one thousand and an overlap of two hundred, where the overlap is what stops a sentence
being cut in half across two chunks. Embed: an embeddings model turns each chunk into a dense vector. Store:
the vectors are written to a vector database such as Chroma, FAISS, Pinecone or Weaviate. Nothing here touches
the model weights, and the script need not run again until the documents change.
THE TWO HALVES OF A RAG SYSTEM
Half                  What happens                                       The setting that most often needs changing
Offline, once         Load, split, embed, store. Chunk size about        The overlap. Too little and sentences are cut across
one thousand, overlap about two hundred            chunks; too much and the index bloats
Online, per           Retrieve, augment, generate. The answer            Top k and temperature. Four chunks and
query                 comes from the retrieved context alone             temperature zero are the usual starting pair
Both                  The same embedding model must be used              Nothing. This is not a tuning knob: two different
at index time and at query time                    models give incompatible vector spaces
Returning the sources is not optional setting return source documents to true brings back the chunks that produced the answer, which
is what makes the grounding auditable rather than merely claimed
*Figure 5.1 Offline indexing against the online chain, with what to change when answers are wrong.*

### The online path, which runs per query
Retrieval comes first: semantic search finds the most relevant chunks. Augmentation follows: a prompt template
merges the query with the retrieved context into a single prompt. Then generation: the model responds exclusively
from the provided context, which is what removes the opportunity to hallucinate. Two settings deserve attention. Top
k sets how many chunks are fetched, commonly four. Temperature zero is recommended for factual work, because
it reduces randomness and keeps answers consistent. Those two numbers are the first things to adjust when a
system answers badly.

### What the architecture buys
No retraining is required. Accuracy improves because the model can cite sources from your own data. The
architecture is modular, so embedding models, vector databases and language models can each be swapped
independently. And updates are effectively real time: change the documents and the available knowledge changes
at once.

## Introduction to Ai Agents

### 6      Introduction to AI Agents
*Topic 6 of 9 · Serves Learning Objective 5*

### PEAS, the classical definition
Every agent is defined by four components describing its operational context and its decision-making boundaries.
The performance measure states the objective criteria defining success; without it there is no way to say whether
the agent is working. The environment is the operational space, which may be the web, the physical world or a
software system. Actuators are its outputs: API calls, motor signals, code execution or text responses. Sensors are
its inputs: cameras, microphones, text prompts or database queries. Specifying all four before writing code is what
stops an agent project drifting.

### What large language models changed
Traditional agents ran on hard-coded rules and fixed state machines, with no generalisation beyond the logic
programmed into them. In a language model agent, the model serves as a flexible reasoning engine: dynamic,
context-aware and able to handle inputs its designer never enumerated. That flexibility is what makes the four
behaviours below possible at all.
READING PEAS ON A REAL AGENT
Component                  What it names                                 Examples
Performance                The objective criteria defining success       Task completed within budget; answer supported
measure                                                                  by a retrieved source
Environment                The operational space acted in                The web, a software system, the physical world
Actuators                  Outputs: the agent acting back on the         An API call, code run in a sandbox, a drafted reply,
world                                         a motor signal
Sensors                    Inputs: information arriving from the         A text prompt, a camera feed, a microphone, a
world                                         database query result
A query is an action; its result is a perception issuing a database query or running code is an actuator, and what comes back arrives
through a sensor on the next turn. That pairing is the observe and act loop in miniature
*Figure 6.1 The PEAS framework, which applies equally to a thermostat and to a language model agent.*

### Four behaviours, and the loop they compress into
Goal decomposition breaks complex objectives into manageable subtasks. Planning sequences those actions.
Tool use calls external APIs, runs searches and executes code, which is what connects reasoning to the world.
Self-correction closes the loop by evaluating outputs and retrying. Compressed, these are one cycle: observe,
reason, act and refine, then repeat. A model call ends when the text is produced; an agent keeps going until its
performance measure is satisfied or its budget runs out. Remove any one of the four and the system stops being an
agent and becomes a pipeline.

### One framework, and why it is worth knowing
Google's Agent Development Kit matters for one reason above all: most enterprise systems are not written in
Python. It is Java-native, supports sequential, parallel and loop-based multi-agent flows, provides memory and
guardrails nobody wants to implement twice, and integrates with MCP servers so tools can be extended without
changing the agent.

## Agentic RAG

### Part D: Lessons 4 and 5
*Topic 7 of 9 · Serves learning objective 5*

### The open-book exam
A weak candidate looks up every single question, including the ones they already know, and runs out of time. A
strong candidate answers what they know and consults their notes only where needed. That is the whole idea: the
agent decides when to retrieve rather than doing so reflexively. Three consequences follow. A decision layer
evaluates each query. True autonomy means the system controls what to search, when to retry and when to stop.
And token efficiency means wasted compute on simple queries is avoided.

### The five-stage loop
Query input: the user submits a complex question. Router and planner: the model selects the tool and the
strategy. Tool execution: the chosen tool searches a vector database, a SQL store or the live web. Evaluator: the
retrieved context is checked for sufficiency. Synthesiser: a grounded, cited answer is generated. The power of the
loop lies in the evaluator and its return path: insufficient or irrelevant context sends the agent to a different tool or a
reformulated query, and it iterates until a grounded answer is achievable. A conventional pipeline has no such path.
> *FIXED PIPELINE AGAINST AGENTIC RETRIEVAL*
Question                        Fixed RAG pipeline                          Agentic RAG
When does it search             Every query, without exception              Only when the decision layer judges that it must
Which source                    The one it was built against                Chosen per sub-task: SQL, vector store or live
web
If results are poor             Whatever the first search returned is       The evaluator re-routes or reformulates, and
what the user gets                          iterates
What it costs                   One retrieval, predictable latency          Several model calls, higher latency and more to
debug
Choose by query shape multi-hop questions needing cross-source reasoning and citation grounding justify the loop. A single lookup
does not, and building one anyway is the most common mistake here
*Figure 7.1 What the evaluator and its return path actually change.*

### Three capabilities doing the work
Planning and decomposition breaks multi-part questions into discrete sub-tasks, which is what makes multi-hop
questions answerable at all. Multi-source integration routes each sub-task to the most appropriate tool: a SQL
database for structured facts, a vector store for semantic similarity, live web search for anything current. Self-
correction evaluates results in real time and iterates until the context is sufficiently grounded. The intelligence is not
inside any one model call; it is in the workflow deciding which call to make next.

### Where the trade is worth making
Design the system as a flowchart, assigning specialised models to the planner, evaluator and generator roles rather
than using one large model for everything. The approach earns its latency and complexity on complex, multi-hop
queries where citation grounding and cross-source reasoning are non-negotiable. For a simple lookup, the plain
pipeline from Topic 5 remains the better engineering choice.

## Agent Orchestration

### 8       Agent Orchestration
*Topic 8 of 9 · Serves Learning Objective 5*

### Three failure modes that compound
Context pollution: overloaded prompts mix unrelated tasks, and reasoning quality degrades across the board, not
only on the task added last. Expertise mismatch: a generalist model handles coding, retrieval and analysis with no
domain depth, so each is done adequately and none is done well. Sequential latency: tasks are forced into linear
paths, which makes the system both slow and brittle, since a failure anywhere stalls everything behind it.

### Partitioning the problem space
A multi-agent system gives each agent a focused role with its own system prompt, its own tools and its own context
window. The arrangement that appears again and again is an orchestrator accepting the request and splitting the
work, a coder agent, a researcher agent, a reviewer agent, and an aggregation step combining the outputs.
Because each agent keeps its own context, the orchestrator can synthesise results without context pollution. The
trade-off is honest: higher coordination complexity, offset by increased reliability and parallelism.
> *EACH BOTTLENECK, AND THE PATTERN THAT ANSWERS IT*
Bottleneck                      What goes wrong                              The remedy
Context pollution               One prompt mixes unrelated concerns          Partition context: each agent gets its own
and reasoning degrades everywhere            prompt, tools and window
Expertise mismatch              A generalist does specialist work            Specialisation: a coder, a researcher, a reviewer,
adequately and nothing well                  each with its own role
Sequential latency              Linear paths with no concurrency, and        Parallelisation: fan out, then aggregate
a failure anywhere stalls the rest
All three at scale              A working prototype that cannot be           State management for memory, MCP for tools,
operated or observed                         A2A for peers
Start simple and escalate deliberately prefer prompt chaining before reaching for orchestrator and workers. Every added agent is
another thing to observe and debug
*Figure 8.1 The three bottlenecks map one to one onto the orchestration patterns.*

### Four patterns cover almost everything
Prompt chaining is a fixed sequence with quality gates between steps, predictable and auditable, and it is where
every design should start. Routing puts a classifier in front, dispatching each request to one best-fit specialist.
Parallelisation fans out to several agents at once, buying both multi-perspective analysis and speed. Orchestrator
with workers is the most flexible and the most expensive: a central model plans, delegates and synthesises, with
the plan itself decided at runtime. Read them as shapes: a line, a switch, a fan and a hub.

### The layer underneath
State management provides persistent memory across steps, without which every step starts blind. The Model
Context Protocol standardises how agents discover and invoke external tools, so adding a tool does not mean
changing the agent. The agent-to-agent protocol handles peer coordination and task handoff. MCP is how an
agent reaches a tool; A2A is how it reaches another agent.

## Applications in Production

### 9       Applications in Production
*Topic 9 of 9 · Serves Learning Objective 5*

### Why a generic chatbot disappoints
It has no domain context, so it guesses instead of knowing product policies, internal workflows or the knowledge
that never got written down. There is a hallucination gap: under-specified, models generate confident but factually
incorrect prose, which is critical wherever answers carry consequences. And there are cost and scale limits,
because a model cannot hold vast, changing proprietary documents in context and paying for a long context on
every request is expensive. RAG addresses all three by connecting a fluent model to a governed, updatable source
of truth.

### Indexing, where the system is won or lost
Three concepts carry the offline half. Chunking strategy uses overlapping passages so sentence context survives
chunk boundaries. Embeddings convert cleaned text into dense vectors capturing semantic meaning rather than
surface wording. The vector database stores and indexes them for similarity search in milliseconds. Get these
three right and retrieval is largely solved; get the chunking wrong and no amount of prompt engineering afterwards
will repair it.
> *THREE OF THE THIRTEEN PRODUCTION LAYERS, EXAMINED*
Layer                        What it requires                                  The failure it prevents
Data governance              Authorised, versioned sources, with role-         A user retrieving a passage they are not entitled
based access control enforced at                  to see, which display-time filtering does not
retrieval time                                    prevent
Retrieval quality            Hybrid dense and sparse search,                   Plausible but irrelevant passages reaching the
metadata filtering, cross-encoder                 prompt, which no later stage can detect
reranking
Security                     Personal data redaction, prompt injection         Leakage, instruction hijacking, and an incident
defences, immutable audit logs                    nobody can reconstruct afterwards
Auditability is usually what decides approval grounding answers in governed enterprise data is what enables citation trails, policy
enforcement and compliance, and that is what makes deployment possible in regulated industries at all
*Figure 9.1 The three production layers examined in the lesson, each with the failure it exists to prevent.*

### Query execution, and the step that must not vary
Embed the query using the same model used at indexing, because two different models produce incompatible
vector spaces and retrieval silently degrades to noise. Top-k retrieval returns the most semantically relevant
passages by cosine similarity, which are semantic rather than keyword matches. The augmented prompt injects
that context alongside the query, constraining the model to known facts. Grounded generation synthesises from
the snippets alone, and because the snippets are known, citation and audit trails become possible.

### Beyond the prototype
A production retrieval system is conventionally described as thirteen layers, each addressing a distinct failure
mode. Three are worth naming. Data governance: load only from authorised, versioned sources, with role-based
access enforced at retrieval time rather than at display time. Retrieval quality: hybrid dense and sparse search,
metadata filtering and cross-encoder reranking. Security: redaction of personal data, prompt injection defences,
and immutable audit logs.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *LLM FINE-TUNING, LoRA AND AGENT ORCHESTRATION*
Change the weights, change the context, or change what counts as the system

### Part A: Adapting a Pre-Trained Model · Lesson 1
> *TOPIC 1                                                                   TOPIC 2*
LLM fine-tuning overview                                                  LoRA, low-rank adaptation
full fine-tuning updates every weight                                     updates lie in a low-dimensional subspace
risks: catastrophic forgetting, a high resource bar                       B at zero, A Gaussian, merged back: no added latency

### Part B: Making Adaptation Affordable · Lesson 2
> *TOPIC 3                                                                   TOPIC 4*
QLoRA and advanced PEFT                                                   The fine-tuning pipeline
four-bit NF4 base: 840 GB becomes 46 GB                                   instruction, context, output, serialised as JSONL
additive, reparameterisation, selective families                          templates must match; evaluation needs metrics and a
human

### Part C: Changing the Context Instead · Lesson 3
> *TOPIC 5                                                                   TOPIC 6*
Retrieval-augmented generation                                            Introduction to AI agents
offline: load, split with overlap, embed, store                           PEAS: performance measure, environment, actuators,
online: retrieve top k, augment, generate, return the                     sensors
sources                                                                   the loop is observe, reason, act, refine, then repeat

### Part D: Systems That Act · Lessons 4 and 5
TOPIC 7 TOPIC 8 TOPIC 9
Agentic RAG                                   Agent orchestration                               Applications in production
retrieval becomes a decision, not a           pollution, mismatch, latency: three               chunking decides retrieval; nothing
reflex                                        bottlenecks, three remedies                       later repairs it
the evaluator and its return path are         chaining, routing, parallelisation,               governance, retrieval quality,
the whole difference                          orchestrator with workers                         security decide approval
> *THREE THREADS THAT RUN THROUGH THE MODULE*
Three levers, not three                           Pay the cost once, offline                     The intelligence moves
answers                                           The LoRA merge is the pattern:                 outward
Fine-tuning changes behaviour,                    flexibility while training, nothing at         From weights, to context, to the
retrieval changes knowledge,                      inference. A per-request cost                  workflow choosing the next call. By
orchestration changes the system                  moved to build time.                           Part D no single model call decides
itself.                                                                                          anything important.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Full fine-tuning | Every weight and bias is updated during backpropagation, with no layers frozen. The highest performance ceiling, at pre-training scale compute and memory | 1 |
| PEFT | Parameter-efficient fine-tuning: the backbone is frozen and roughly 0.1 to 1 per cent of parameters are trained, giving comparable accuracy on most benchmarks | 1, 3 |
| LoRA · low-rank adaptation | Two thin matrices A and B are learned beside a frozen weight matrix, so the task-specific update is BA. Trainable parameters fall from n times m to r times n plus m | 1, 2 |
| Rank r | The inner dimension of the LoRA factorisation, typically four to sixteen. It sets how much task-specific change is expressible and where the parameter reduction comes from | 2 |
| Merging | Computing W nought plus BA once before deployment. The served model is structurally identical to the original, so LoRA adds no inference latency, unlike sequential adapters | 2 |
| QLoRA · NF4 | The frozen base is quantised to four-bit NormalFloat while adapters train in sixteen bit, taking a seventy billion parameter model from about 840 GB to about 46 GB | 3 |
| RAG | Retrieval-augmented generation: verified external context is injected at query time, leaving the weights untouched, which grounds answers and makes citation possible | 5, 9 |
| Chunk overlap | Neighbouring chunks share a passage, commonly two hundred characters against a chunk size of one thousand, so a sentence straddling a boundary still appears whole somewhere | 5, 9 |
| Top k · temperature | How many chunks are retrieved, commonly four, and how random generation is, commonly zero for factual work. The first two settings to adjust when a RAG system answers badly | 5, 9 |
| PEAS | Performance measure, environment, actuators and sensors: the four components defining any agent, from a thermostat to a language model agent | 6 |
| Evaluator · return path | The stage of agentic retrieval that checks whether the retrieved context is sufficient, and sends the agent back to another tool or a reformulated query when it is not | 7 |
| Single-agent bottleneck | Context pollution, expertise mismatch and sequential latency: three compounding failure modes answered respectively by partitioning, specialisation and parallelisation | 8 |
| The four patterns | Prompt chaining, routing, parallelisation, and orchestrator with workers. They differ mainly in how much of the plan is fixed before runtime | 8 |
| MCP · A2A | The Model Context Protocol is how an agent reaches a tool; the agent-to-agent protocol is how it reaches a peer. State management, which is neither, holds memory across steps | 8 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Why is the cost of full fine-tuning described as a pre-training cost?
> Because no layers are frozen, so gradients and optimiser states must be held for every parameter. The memory bill
> scales linearly with model size, which is what rules the approach out beyond roughly seven billion parameters on ordinary
> hardware. Topic 1
**Q2.** What empirical claim does LoRA rest on, and what would break if it were false?
> That fine-tuning updates lie in a low-dimensional subspace. If updates needed full rank, a rank r factorisation would be
> unable to express them and the method would lose accuracy rather than merely parameters. Topic 2
**Q3.** Why is B initialised at zero and A with random Gaussian values?
> So that BA is exactly zero at the first step and the adapted model starts identical to the pre-trained one, while A still
> gives gradients a direction to flow in. Both at zero and nothing ever learns. Topic 2
**Q4.** LoRA adds no inference latency but classic adapters do. Why?
> Adapters insert new sequential modules, so every request pays for the extra depth. LoRA is a parallel branch whose
> product is merged into W nought before deployment, leaving a model structurally identical to the original. Topic 2
**Q5.** Name the two things that together make QLoRA's memory saving.
> The frozen base is held in four-bit NF4 rather than sixteen bit, which cuts the dominant term, and trainable parameters
> stay under 0.1 per cent, which makes gradients and optimiser states almost negligible. Neither alone is enough. Topic 3
**Q6.** Why does chunk overlap exist, and what does getting it wrong cost?
> Overlap means a sentence straddling a chunk boundary still appears whole in at least one chunk. Too little and retrieval
> misses split context; too much and the index bloats. Chunking wrong cannot be repaired by prompt engineering
> afterwards. Topic 5, 9
**Q7.** What distinguishes an agent from a single model call?
> The loop. A model call ends when the text is produced. An agent observes, reasons, acts and refines, repeating until its
> performance measure is satisfied or its budget runs out. Remove the loop and it is a pipeline. Topic 6
**Q8.** In agentic RAG, which stage carries the difference from a fixed pipeline?
> The evaluator, and specifically its return path. Insufficient or irrelevant context sends the agent to a different tool or a
> reformulated query. A conventional pipeline has no such path: whatever the first search returns is what the user gets.
> Topic 7
**Q9.** Partitioning context across agents fixes one bottleneck. Which, and what does it not fix?
> It fixes context pollution. It does not fix expertise mismatch, which needs specialisation, or sequential latency, which
> needs parallelisation. A chained multi-agent system partitions context and stays entirely sequential. Topic 8
**Q10.** What decides whether a production RAG deployment is approved?
> Usually auditability. Grounding answers in governed, versioned data enables citation trails, role-based access enforced
> at retrieval time, and immutable logs, which is what makes deployment possible in a regulated industry at all. Topic 9
