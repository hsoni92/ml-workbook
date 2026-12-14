# Week 12: LLM Fine-Tuning, LoRA, RAG and Agent Orchestration

## What you will learn
- When to use full fine-tuning versus parameter-efficient fine-tuning (PEFT).
- How LoRA and QLoRA work, and why they cost so little memory and no extra latency.
- How to run a fine-tuning pipeline and evaluate it honestly.
- How RAG grounds answers by changing the context instead of the weights.
- How agents, agentic RAG and orchestration patterns turn a model into a system.

## LLM fine-tuning overview
![Full fine-tuning of every layer versus PEFT with a frozen backbone and small add-ons](diagrams/01-full-vs-peft.svg)

**Simple idea:** A pre-trained model already knows a lot. You can retune every dial (expensive) or freeze most dials and tune a small add-on (cheap).

**Analogy:** Renovating a whole house versus adding a removable extension.

- Full fine-tuning updates every weight and bias, no frozen layers. Compute and memory mirror pre-training (often hundreds of GB) because gradients and optimiser states are held for every parameter. Cost scales linearly with model size, ruling it out beyond roughly 7B parameters on ordinary hardware.
- Risks: catastrophic forgetting of pre-trained features, and the resource bar.
- PEFT freezes most weights and trains about 0.1 to 1 per cent of parameters; feasible on a 16 GB consumer GPU; accuracy comparable on most benchmarks.
- Three PEFT families in practice: LoRA (low-rank matrices in attention), adapters (bottleneck layers between sublayers), prompt/prefix tuning (learnable tokens, weights untouched).

| | Full fine-tuning | PEFT (LoRA) |
| --- | --- | --- |
| Changes | Every weight | Small added set; backbone frozen |
| Cost | Pre-training scale | One consumer GPU |
| Wins when | Maximum precision, large proprietary data, big infrastructure | Fast adaptation, limited hardware, several task variants |
| Risk | Catastrophic forgetting | Small accuracy gap on last few points |

**Gotcha:** PEFT is a default (over 95 per cent of performance at a fraction of cost), not a law.

## LoRA, low-rank adaptation
![LoRA: frozen W0 in parallel with low-rank matrices A and B, with parameter counts](diagrams/02-lora.svg)

**Simple idea:** Instead of rewriting a giant table of numbers, learn a small correction made from two thin tables multiplied together.

**Analogy:** A transparent overlay placed on a printed map: the map stays untouched, the overlay carries the changes, and you can fuse them into one print before delivery.

- Premise: fine-tuning weight updates lie in a low-dimensional subspace.
- Adapted weight: $W = W_0 + BA$, with $A\in\mathbb{R}^{r\times m}$, $B\in\mathbb{R}^{n\times r}$, $r\ll n,m$.
- Trainable parameters fall from $n\times m$ to $r(n+m)$, often a 100x to 1000x reduction.
- Worked example (computed, not from source): $n=m=4096$, $r=8$ gives $16{,}777{,}216$ versus $65{,}536$ trainable, a 256x reduction.

| Piece | Role |
| --- | --- |
| $W_0$ | Frozen pre-trained weight; no gradient, no optimiser state |
| $A$ ($r\times m$) | Down projection; random Gaussian init so gradients have a direction |
| $B$ ($n\times r$) | Up projection; zero init so $BA=0$ and training starts at the pre-trained model |
| Rank $r$ | Typically 4 to 16; sets expressible change and parameter count |
| Merge | $W_0+BA$ computed once before deployment; no added latency |

- Attaches as a parallel branch, most commonly on query and value projections of self-attention, optionally MLP layers. Adds no sequential depth.
- Payoff: a 175B-parameter model trains roughly 37M parameters; GPU memory drops about threefold; latency unchanged.
- Classic adapters insert sequential modules, so every request pays for extra depth. That is why LoRA displaced them.

**Gotcha:** $A$ Gaussian and $B$ zero is deliberate. Both zero means nothing ever learns; both random breaks the identity start.

## QLoRA and advanced PEFT
![Memory for a 70B model: full fine-tuning versus QLoRA](diagrams/03-qlora-memory.svg)

**Simple idea:** Squeeze the frozen big model into 4-bit numbers to save memory, and keep only the tiny add-on in higher precision.

**Analogy:** Storing a huge library on microfiche while writing new notes on normal paper.

- Full fine-tuning of a 70B model needs about 840 GB of GPU memory; with QLoRA about 46 GB (fits on one RTX 4090 class card, per the module).
- Two ingredients: frozen base in 4-bit NF4 instead of 16-bit (cuts the dominant memory term), and trainable parameters under 0.1 per cent (gradients and optimiser states become negligible). Adapters train in 16-bit.
- Three structural families: additive (adapters), reparameterisation (LoRA), selective (unfreeze a few layers).
- Prompt tuning modifies only the input layer; prefix tuning affects activations at every layer. Both are less expressive than adapter-based approaches on complex tasks.

| Strategy | Use when |
| --- | --- |
| LoRA | Default for most uses |
| QLoRA | Hardware is the binding constraint |
| Adapters | Extra inference depth is acceptable |
| Prompt / prefix tuning | Ultra-light, simple tasks, memory-critical |

## The fine-tuning pipeline
![Fine-tuning pipeline stages with failure modes and a train versus validation loss curve](diagrams/04-finetune-pipeline.svg)

**Simple idea:** Most of the work is preparing clean, consistent examples; training is the short part, and judging the result needs both numbers and human eyes.

**Analogy:** Cooking: shopping and prep decide the dish more than the oven time.

- Curate each sample as instruction, context, output; store as JSONL (one record per line). Low-quality or repetitive data causes overfitting.
- Tokenise, apply the prompt template, batch. Template mismatch between training and inference is the usual culprit when the model seems to have learned less.
- Objective: supervised fine-tuning, minimise cross-entropy against ground truth. Choose full or LoRA once, before training.
- Evaluation needs three kinds of evidence: held-out validation set; train and validation loss together (divergence marks overfitting and the stop point); manual qualitative review of instruction following, coherence and edge cases.

| Stage | Typical failure |
| --- | --- |
| Curation | Repetition and narrow coverage |
| Serialisation | Empty context field unhandled |
| Formatting | Template differs between train and inference |
| Evaluation | Only metrics consulted |

**Gotcha:** A smaller clean dataset beats a large noisy one. A model can improve on every metric and still be unusable.

## Retrieval-augmented generation
![RAG offline indexing and online retrieval and generation](diagrams/05-rag.svg)

**Simple idea:** Instead of teaching the model new facts, hand it the relevant pages right when you ask the question.

**Analogy:** An open-book exam where a librarian slides the right pages onto your desk.

- Problems solved: frozen training cut-off, no access to private data, hallucination. Weights are never retrained.
- Offline (once): ingest (PDFs, URLs, databases, CSVs), split (recursive character splitter, chunk size 1000, overlap 200), embed, store in a vector database (Chroma, FAISS, Pinecone, Weaviate).
- Online (per query): retrieve top-$k$ chunks by semantic search, augment via prompt template, generate from the retrieved context only.
- Typical settings: top $k=4$, temperature 0 for factual work. First knobs to tune when answers are bad.
- Return source documents to make grounding auditable.

```mermaid
flowchart LR
    D[Documents] --> S[Split] --> E[Embed] --> V[(Vector DB)]
    Q[Query] --> R[Retrieve top k] --> P[Prompt template] --> G[LLM] --> A[Grounded answer]
    V --> R
```

- Benefits: no retraining, citable sources, modular components, near real-time updates by changing documents.

**Gotcha:** The same embedding model must be used at index and query time; different models give incompatible vector spaces.

## Introduction to AI agents
![Agent loop of goal decomposition, planning, tool use and self-correction with its environment](diagrams/06-agent-loop.svg)

**Simple idea:** A model call answers once and stops. An agent keeps looking, thinking, doing and checking until the job is done or its budget runs out.

**Analogy:** A chatbot is a vending machine; an agent is an assistant who keeps working on your errand.

- PEAS: performance measure, environment, actuators (outputs: API calls, code, text), sensors (inputs: prompts, queries, camera).
- LLM as flexible reasoning engine replaces hard-coded rules and fixed state machines.
- Four behaviours: goal decomposition, planning, tool use, self-correction. Together: observe, reason, act, refine, repeat.
- Google Agent Development Kit: Java-native, sequential/parallel/loop multi-agent flows, memory and guardrails, MCP integration.

**Gotcha:** Remove any one of the four behaviours and the system is a pipeline, not an agent.

## Agentic RAG
![Agentic RAG five stages with an evaluator feedback loop](diagrams/07-agentic-rag.svg)

**Simple idea:** Look things up only when needed, and check whether what you found is good enough before answering.

**Analogy:** A strong exam candidate answers what they know and consults notes only where needed.

- Five-stage loop: query input, router and planner, tool execution (vector DB, SQL, live web), evaluator, synthesiser.
- The evaluator and its return path drive the difference: insufficient context sends the agent to another tool or a reformulated query.

| | Fixed RAG | Agentic RAG |
| --- | --- | --- |
| Search | Every query | Only when judged necessary |
| Source | The one built in | Chosen per sub-task |
| Poor results | Returned as-is | Re-route or reformulate |
| Cost | One retrieval, predictable | Several model calls, higher latency |

**Gotcha:** Use it for multi-hop, cross-source, citation-critical queries. For a single lookup the plain pipeline is better.

## Agent orchestration
![Prompt chaining, routing, parallelisation and orchestrator-worker patterns](diagrams/08-orchestration.svg)

**Simple idea:** One agent doing everything gets confused, shallow and slow. Split the job among focused specialists and coordinate them.

**Analogy:** A project manager (orchestrator) handing work to a coder, researcher and reviewer.

- Single-agent bottlenecks: context pollution, expertise mismatch, sequential latency.

| Bottleneck | Remedy |
| --- | --- |
| Context pollution | Partition context per agent |
| Expertise mismatch | Specialisation |
| Sequential latency | Parallelisation (fan out, aggregate) |

- Four patterns: prompt chaining (fixed sequence with quality gates; start here), routing (classifier dispatches to one specialist), parallelisation (fan out), orchestrator with workers (central model plans at runtime; most flexible and costly). Shapes: line, switch, fan, hub.
- Underlying layer: state management (memory), MCP (agent to tool), A2A (agent to peer agent).
- Production: generic chatbots lack domain context, hallucinate, and hit cost limits. A production RAG system is described as 13 layers; three named are data governance (role-based access at retrieval time), retrieval quality (hybrid dense and sparse search, metadata filtering, cross-encoder reranking), and security (PII redaction, prompt-injection defences, immutable audit logs). Auditability often decides approval.

**Gotcha:** Partitioning context fixes only context pollution; a chained multi-agent system is still fully sequential.

## Quick recall
**Q:** Why is full fine-tuning expensive? **A:** Gradients and optimiser states are held for every parameter, scaling linearly with model size.
**Q:** What is LoRA's update? **A:** $W=W_0+BA$ with rank $r$ much smaller than $n,m$; parameters drop from $nm$ to $r(n+m)$.
**Q:** Why $B=0$, $A$ Gaussian? **A:** $BA=0$ at start so the model begins identical to pre-trained, while $A$ lets gradients flow.
**Q:** Why no inference latency for LoRA? **A:** $BA$ is merged into $W_0$ before deployment.
**Q:** What gives QLoRA its saving? **A:** 4-bit NF4 frozen base plus under 0.1 per cent trainable parameters (about 840 GB to 46 GB for 70B).
**Q:** RAG offline vs online? **A:** Offline: load, split, embed, store; online: retrieve top $k$, augment, generate.
**Q:** What separates an agent from a model call? **A:** The observe, reason, act, refine loop.
**Q:** What makes agentic RAG different? **A:** The evaluator's return path to re-route or reformulate.

## One-line summary
Adapt a model by changing weights cheaply (LoRA, QLoRA), changing its context (RAG), or changing the system around it (agents and orchestration), paying costs once offline wherever possible.

---

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**LoRA / QLoRA — `L O R A`**
- **L**ow-rank matrices $A$ (Gaussian) and $B$ (zero-init) run in parallel with frozen $W_0$
- **O**nly ~0.1–1% of parameters train; QLoRA squeezes $W_0$ to **4-bit NF4** (70B: 840 GB → 46 GB)
- **R**ank $r$ (typically 4–16) shrinks trainable params from $nm$ to $r(n+m)$
- **A**dded latency is **zero** after merging $W = W_0 + BA$ before deployment

**Fine-Tuning Pipeline — `S T E P`**
- **S**erialize clean `(instruction, context, output)` JSONL — small & clean beats large & noisy
- **T**emplate match between training and inference (mismatch is the #1 silent failure)
- **E**valuate with **3** signals: held-out val set, train/val loss divergence, and human eyes
- **P**ick Full vs. LoRA once before training; minimize cross-entropy on ground truth

**RAG Pipeline — `R A G S`**
- **R**etrieve top-$k$ chunks ($k \approx 4$) using the **exact same** embedding model as indexing
- **A**ugment the prompt template with retrieved context (offline: **I**ngest → **S**plit → **E**mbed → **V**ector DB)
- **G**enerate at temperature `0` for factual grounding without touching model weights
- **S**ources returned alongside the answer make grounding auditable

**Agent Loop — `R E A C T`**
- **R**eason over the goal and decompose it into sub-tasks
- **E**xecute tools (vector DB, SQL, live web, APIs) as **actuators**
- **A**ssess results with an **evaluator** (the Agentic RAG return path!)
- **C**orrect course: re-route or reformulate if context is insufficient
- **T**erminate only when the goal is met or the budget runs out

### Catchy Acronyms & Visual Hooks

| Hook | Stands For / Rule | Instant Recall |
| --- | --- | --- |
| **PEAS** | **P**erformance, **E**nvironment, **A**ctuators, **S**ensors | What turns an LLM into an agent |
| **$A$ = G, $B$ = 0** | **G**aussian $A$, **0**-init $B$ | $BA=0$ at step 0 (safe start) + gradients still flow |
| **Line → Switch → Fan → Hub** | Chaining → Routing → Parallel → Orchestrator | The 4 agent orchestration shapes in rising flexibility & cost |
| **MCP vs A2A** | **M**odel-to-Tool vs **A**gent-to-**A**gent | Tools plug in via MCP; peers talk via A2A |

**Quick Memory Rules:**
- **Weights vs. Context vs. System:** Change *weights* cheaply (**LoRA/QLoRA**), change *context* (**RAG**), or change the *system* (**Agents**).
- **4 Agent Behaviours:** **G**oal decomposition, **P**lanning, **T**ool use, **S**elf-correction — drop any one and it's just a pipeline.
- **Pay Once Offline:** Chunking/embedding (RAG) and merging $W_0 + BA$ (LoRA) happen *before* the user ever sends a query.
