# Week 12: LLM Fine-Tuning, LoRA, RAG and Agent Orchestration

## Where this fits
Weeks 5 and 6 built the transformer and the large language models (LLMs) on top of it. Week 11 ended with RLHF, one way of reshaping a pretrained model after pretraining. This week widens that question: a pretrained LLM already knows a great deal, so how do you make it useful for your own task? There are three different levers. You can change its weights (fine-tuning, including the cheap versions LoRA and QLoRA). You can leave the weights alone and change what the model is shown (retrieval-augmented generation, RAG). Or you can stop treating the model as the whole system and build agents that plan, call tools and check their own work, then coordinate several of them. The note ends with what it takes to run these in production. Week 13 then looks back over the whole course.

Running example: a company wants an assistant that answers questions about its own product policies. We will meet it three times: first by adapting the model, then by giving it the policy documents, then by letting it act.

## What you will learn
- Choose between full fine-tuning and parameter-efficient fine-tuning (PEFT).
- Explain LoRA and QLoRA, why they use little memory, and why LoRA adds no latency.
- Run a fine-tuning pipeline and evaluate it with more than one metric.
- Build the RAG pipeline and say what to tune when answers are poor.
- Define an agent, explain agentic RAG, and pick an orchestration pattern for a given bottleneck.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Fine-tuning | Continuing training of a pretrained model on task data | Training on policy Q&A pairs |
| PEFT | Parameter-efficient fine-tuning: freeze most weights, train a small part | LoRA |
| LoRA | Low-rank adaptation: train two thin matrices whose product corrects a frozen weight | $W = W_0 + BA$ |
| Rank $r$ | Width of the thin matrices; sets how much change LoRA can express | 4 to 16 |
| NF4 | A 4-bit number format used to store the frozen base in QLoRA | 4 bits vs 16 bits |
| RAG | Retrieval-augmented generation: fetch relevant text and put it in the prompt | Pull the refund policy page |
| Embedding | A dense vector capturing the meaning of a text | One vector per chunk |
| Vector database | Store that finds the vectors nearest to a query vector | Chroma, FAISS, Pinecone, Weaviate |
| Agent | System that repeatedly observes, reasons, acts and checks | Assistant that searches, then verifies |
| MCP / A2A | Protocols for agent-to-tool and agent-to-agent communication | Plug in a tool; hand off a task |

## Part 1: Change the weights

### Full fine-tuning versus PEFT
![Full fine-tuning of every layer versus PEFT with a frozen backbone and small add-ons](diagrams/01-full-vs-peft.svg)

Full fine-tuning updates every weight and bias, with no frozen layers; the gradient flows from the embeddings to the output head. Because gradients and optimiser states must be held for every parameter, compute and memory mirror pre-training, often hundreds of gigabytes. Cost scales linearly with model size, which rules it out beyond roughly 7 billion parameters on ordinary hardware. Its upside is the highest performance ceiling for a specialised domain given enough data. Its risks are catastrophic forgetting (over-training distorts the features learned in pretraining) and the resource bar.

PEFT takes the opposite stance: freeze nearly all weights and train a small subset, about 0.1 to 1 per cent of parameters. It is feasible on a 16 GB consumer GPU and gives accuracy comparable to full fine-tuning on most benchmarks. Three families are used in practice: LoRA (low-rank matrices injected into attention layers), adapters (small bottleneck layers between sublayers, projecting down and back up), and prompt or prefix tuning (learnable tokens prepended to the input, weights untouched).

| | Full fine-tuning | PEFT (LoRA) |
| --- | --- | --- |
| Changes | Every weight | Small added set; backbone frozen |
| Cost | Pre-training scale | One consumer GPU |
| Wins when | Maximum precision, large proprietary data, big infrastructure | Fast adaptation, limited hardware, several task variants |
| Risk | Catastrophic forgetting | Small accuracy gap on the last few points |

PEFT delivers more than 95 per cent of the performance at a fraction of the cost, so it is the default. A default is not a law: where the last points of accuracy are valuable and the infrastructure exists, full fine-tuning still wins. LoRA is the most widely deployed PEFT method, so it comes next.

### LoRA
![LoRA: frozen W0 in parallel with low-rank matrices A and B, with parameter counts](diagrams/02-lora.svg)

Think of a transparent overlay on a printed map: the map is untouched, the overlay carries the changes, and the two can be fused into one print before delivery. LoRA rests on an empirical observation: the weight updates made during fine-tuning lie in a low-dimensional subspace. So instead of learning a full $n \times m$ update, LoRA learns two thin matrices, $A \in \mathbb{R}^{r\times m}$ and $B\in\mathbb{R}^{n\times r}$, with $r \ll n, m$. The adapted weight is

$$W = W_0 + BA$$

and trainable parameters fall from $n\times m$ to $r(n+m)$, often a 100x to 1000x reduction.

Worked example (computed, not from the source). Take a square weight with $n=m=4096$ and $r=8$. Full update: $4096 \times 4096 = 16{,}777{,}216$ parameters. LoRA: $8\times(4096+4096) = 8 \times 8192 = 65{,}536$. The ratio is $16{,}777{,}216 / 65{,}536 = 256$.

| Piece | Role |
| --- | --- |
| $W_0$ | Frozen pretrained weight; no gradient, no optimiser state, so pretraining knowledge cannot be overwritten |
| $A$ ($r\times m$) | Down projection to rank $r$; random Gaussian init so gradients have a direction from step one |
| $B$ ($n\times r$) | Up projection back to full dimension; zero init so $BA=0$ and training starts exactly at the pretrained model |
| Rank $r$ | Typically 4 to 16; sets how much task change is expressible and the parameter count |
| Merge | $W_0+BA$ computed once before deployment; the served model has the original structure, so no added latency |

LoRA attaches as a parallel branch beside the frozen weights, most commonly on the query and value projections of self-attention and optionally in the MLP layers. It adds no depth: the two paths are simply summed. Starting near the identity is what avoids the instability of randomly initialised adapters. For a 175-billion-parameter model, trainable parameters drop to roughly 37 million, GPU memory falls about threefold, and latency is unchanged. Classic adapters insert sequential modules, so every request pays for extra depth; that is why LoRA displaced them.

### QLoRA and the map of PEFT methods
![Memory for a 70B model: full fine-tuning versus QLoRA](diagrams/03-qlora-memory.svg)

LoRA reduces trainable parameters but the frozen base still takes memory. QLoRA attacks that. Full fine-tuning of a 70-billion-parameter model needs about 840 GB of GPU memory once gradients and optimiser states are counted. With QLoRA it fits in about 46 GB, within reach of a single RTX 4090 class card. Two things combine to do it:
- The frozen base is stored in 4-bit NF4 instead of 16-bit, cutting the dominant memory term. The adapters still train in 16-bit, so learning is unaffected.
- Trainable parameters stay under 0.1 per cent, so gradients and optimiser states become almost negligible.

Neither alone is enough; together they put a 70B model on one consumer card.

Every PEFT method belongs to one of three families. Additive methods (adapters) insert layers between blocks. Reparameterisation methods (LoRA) decompose the update into low-rank matrices beside frozen weights. Selective methods add nothing and unfreeze a few chosen layers. Prompt tuning and prefix tuning learn continuous embedding instructions directly in vector space, which is more expressive than hand-written words: prompt tuning modifies only the input layer, prefix tuning affects activations at every layer. Both are significantly less expressive than adapter-based methods on complex tasks.

| Strategy | Use when |
| --- | --- |
| LoRA | Default for most uses |
| QLoRA | Hardware is the binding constraint |
| Adapters | Extra inference depth is acceptable |
| Prompt / prefix tuning | Ultra-light, simple tasks where memory is critical |

### The fine-tuning pipeline
![Fine-tuning pipeline stages with failure modes and a train versus validation loss curve](diagrams/04-finetune-pipeline.svg)

For our policy assistant, the weights are only as good as the examples. Curation decides the outcome. Structure each sample as instruction (what to do), context (what to do it with) and output (the target the loss is computed against), and serialise as JSONL, one record per line. Low-quality or repetitive data causes overfitting, and many disappointing runs are data problems disguised as modelling problems. Then tokenise (text to integers), wrap each sample in the prompt template so it matches what the model will see at inference, and batch for GPU throughput. If the template differs between training and deployment, the model seems to have learned less than it did.

The objective is supervised fine-tuning: minimise cross-entropy against the ground-truth output. The full-or-LoRA choice is made once, before training, and fixes both the hardware needed and how many task variants can be kept afterwards.

Evaluation needs three kinds of evidence: a held-out validation set to confirm generalisation; training and validation loss together, where divergence marks the start of overfitting and the point to stop; and manual review of instruction following, coherence and edge cases, because a model can improve on every metric and still be unusable.

| Stage | Typical failure |
| --- | --- |
| Curation | Repetition and narrow coverage, not volume |
| Serialisation | Empty context field with nothing to handle it |
| Formatting | Template differs between training and inference |
| Training | Full-versus-LoRA choice made too late |
| Evaluation | Only metrics consulted |

A smaller clean dataset beats a large noisy one.

Fine-tuning bakes knowledge into weights, which are fixed once training ends. For facts that change, or that live in private documents, there is a cheaper lever: leave the weights alone and change the input.

## Part 2: Change the context (RAG)
![RAG offline indexing and online retrieval and generation](diagrams/05-rag.svg)

LLMs have three limits: training cut-offs freeze their knowledge, they cannot see private data, and they hallucinate (give confident, fabricated answers when information is missing). RAG does not retrain the model. It injects verified external text at query time, like an open-book exam where a librarian slides the right pages onto your desk. For the policy assistant, the policy documents are the book.

Offline, once:
1. Ingest: loaders pull from PDFs, URLs, databases and CSV files.
2. Split: a recursive character splitter with chunk size 1000 and overlap 200; the overlap stops a sentence being cut in two across chunks.
3. Embed: an embedding model turns each chunk into a dense vector.
4. Store: vectors go into a vector database (Chroma, FAISS, Pinecone, Weaviate).

Nothing here touches model weights, and it need not rerun until the documents change.

Online, per query:
1. Retrieve the top-$k$ most relevant chunks by semantic search (cosine similarity).
2. Augment: a prompt template merges the question with the retrieved context.
3. Generate: the model answers only from the provided context, which removes the opportunity to hallucinate.

```mermaid
flowchart LR
    D[Documents] --> S[Split] --> E[Embed] --> V[(Vector DB)]
    Q[Query] --> R[Retrieve top k] --> P[Prompt template] --> G[LLM] --> A[Grounded answer]
    V --> R
```

| Half | What happens | Setting that most often needs changing |
| --- | --- | --- |
| Offline | Load, split, embed, store; chunk about 1000, overlap about 200 | Overlap: too little cuts sentences, too much bloats the index |
| Online | Retrieve, augment, generate | Top $k$ (commonly 4) and temperature (0 for factual work) |
| Both | Same embedding model at index and query time | Nothing; different models give incompatible vector spaces |

Returning the source documents makes grounding auditable rather than merely claimed. Benefits: no retraining, answers can cite your own data, components (embedding model, vector database, LLM) are swappable, and updating the documents updates the knowledge almost at once.

RAG is a fixed pipeline: it always retrieves once, from one place. The next part removes that rigidity.

## Part 3: Change the system (agents)

### What an agent is
![Agent loop of goal decomposition, planning, tool use and self-correction with its environment](diagrams/06-agent-loop.svg)

A model call answers once and stops, like a vending machine. An agent is more like an assistant who keeps working on your errand. Classically, an agent is described by PEAS:
- Performance measure: the criteria that define success; without it you cannot say whether the agent works.
- Environment: the space it operates in (web, software system, physical world).
- Actuators: its outputs (API calls, code execution, text, motor signals).
- Sensors: its inputs (prompts, database queries, cameras, microphones).

Older agents ran on hard-coded rules and fixed state machines. In an LLM agent the model is a flexible reasoning engine that can handle inputs its designer never listed. It shows four behaviours: goal decomposition (break the objective into subtasks), planning (sequence the actions), tool use (APIs, search, code) and self-correction (evaluate outputs and retry). Compressed, that is a loop: observe, reason, act, refine, repeat, until the performance measure is met or the budget runs out. Remove any one behaviour and you have a pipeline, not an agent. Google's Agent Development Kit is a Java-native framework supporting sequential, parallel and loop multi-agent flows, with memory, guardrails and MCP integration, which matters because most enterprise systems are not written in Python.

### Agentic RAG
![Agentic RAG five stages with an evaluator feedback loop](diagrams/07-agentic-rag.svg)

Combine the two ideas: a strong exam candidate answers what they know and consults notes only where needed. In agentic RAG the system decides when to retrieve, and checks what it found. The loop has five stages: query input; router and planner (choose the tool and strategy); tool execution (vector database, SQL store or live web); evaluator (is the context sufficient?); synthesiser (grounded, cited answer). The evaluator and its return path are the difference: insufficient context sends the agent to another tool or a reformulated query, and it iterates.

| | Fixed RAG | Agentic RAG |
| --- | --- | --- |
| Search | Every query | Only when judged necessary |
| Source | The one built in | Chosen per sub-task (SQL, vectors, web) |
| Poor results | Returned as-is | Re-route or reformulate |
| Cost | One retrieval, predictable latency | Several model calls, higher latency, harder to debug |

Three capabilities do the work: planning and decomposition (multi-hop questions), multi-source integration (SQL for structured facts, vectors for semantic similarity, web for current information) and self-correction. Specialised models can fill the planner, evaluator and generator roles. Use it for multi-hop, cross-source, citation-critical queries; for a single lookup, the plain pipeline is better engineering.

### Orchestration
![Prompt chaining, routing, parallelisation and orchestrator-worker patterns](diagrams/08-orchestration.svg)

One agent doing everything hits three compounding problems. Context pollution: one overloaded prompt mixes unrelated tasks and degrades reasoning everywhere. Expertise mismatch: a generalist does coding, retrieval and analysis adequately and none well. Sequential latency: linear paths are slow and brittle, since a failure anywhere stalls everything behind it. The remedy is a multi-agent system where each agent has a focused role, its own prompt, tools and context window; an orchestrator splits the work among, say, a coder, a researcher and a reviewer, then aggregates. The cost is higher coordination complexity, offset by reliability and parallelism.

| Bottleneck | Remedy |
| --- | --- |
| Context pollution | Partition context per agent |
| Expertise mismatch | Specialisation |
| Sequential latency | Parallelisation (fan out, aggregate) |
| All three at scale | State management, MCP, A2A |

Four patterns cover almost everything, read as shapes:
1. Prompt chaining (a line): fixed sequence with quality gates; predictable and auditable; start here.
2. Routing (a switch): a classifier sends each request to one specialist.
3. Parallelisation (a fan): several agents at once for multi-perspective analysis and speed.
4. Orchestrator with workers (a hub): a central model plans, delegates and synthesises, with the plan decided at runtime; the most flexible and the most expensive.

Underneath: state management gives persistent memory across steps; the Model Context Protocol (MCP) standardises how an agent discovers and calls tools; the agent-to-agent protocol (A2A) handles peer coordination and task handoff. MCP is how an agent reaches a tool; A2A is how it reaches another agent.

## Part 4: Running it in production
A generic chatbot disappoints on the policy assistant for three reasons: no domain context, so it guesses; a hallucination gap, with confident but wrong answers where consequences matter; and cost and scale limits, since long, changing proprietary documents cannot be held in context on every request. RAG connects a fluent model to a governed, updatable source of truth.

Indexing is where the system is won or lost: a chunking strategy with overlapping passages, embeddings that capture meaning rather than wording, and a vector database searchable in milliseconds. If chunking is wrong, no later prompt engineering repairs it. Query execution must embed the query with the same model used at indexing, retrieve top-$k$ passages by cosine similarity, inject them into the prompt, and generate from the snippets alone, so citation and audit trails become possible.

A production retrieval system is conventionally described as 13 layers, each addressing a distinct failure. Three are named:

| Layer | Requires | Prevents |
| --- | --- | --- |
| Data governance | Authorised, versioned sources; role-based access enforced at retrieval time | A user retrieving a passage they may not see (display-time filtering does not prevent this) |
| Retrieval quality | Hybrid dense and sparse search, metadata filtering, cross-encoder reranking | Plausible but irrelevant passages reaching the prompt |
| Security | PII redaction, prompt-injection defences, immutable audit logs | Leakage, instruction hijacking, an incident nobody can reconstruct |

Auditability often decides approval: governed grounding is what permits citation trails, policy enforcement and compliance in regulated industries.

## How the pieces connect
Three levers on one pretrained model. Change weights cheaply (LoRA, QLoRA) when behaviour or style must change. Change context (RAG) when knowledge is private or fresh. Change the system (agents, orchestration) when the task needs decisions, tools and checks. Costs are paid once offline wherever possible: chunking and embedding for RAG, merging $W_0+BA$ for LoRA.

## Common mistakes
- Treating PEFT as always right. Full fine-tuning can still win with ample data and infrastructure.
- Initialising both LoRA matrices at zero (nothing learns) or both random (training no longer starts at the pretrained model).
- Assuming LoRA adds inference latency. It is merged before deployment; classic adapters do add depth.
- Using different embedding models for indexing and querying.
- Building agentic RAG for a single lookup.
- Thinking partitioned context fixes everything: it fixes context pollution only, and a chained multi-agent system is still fully sequential.
- Trusting metrics alone to judge a fine-tuned model.

## Quick recall
**Q:** Why is full fine-tuning expensive? **A:** Gradients and optimiser states are held for every parameter, scaling linearly with model size.
**Q:** What is LoRA's update? **A:** $W=W_0+BA$ with rank $r$ much smaller than $n,m$; parameters drop from $nm$ to $r(n+m)$.
**Q:** Why $B=0$, $A$ Gaussian? **A:** $BA=0$ at start so the model begins identical to pretrained, while $A$ lets gradients flow.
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
