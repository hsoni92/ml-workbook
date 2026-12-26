<!-- exam-notes-nav -->
[← Previous: Week 11](../week-11/exam-notes.md) | [Course Home](../README.md) | [Next: Week 13 →](../week-13/exam-notes.md)

---

# Week 12 — LLM Fine-Tuning, RAG & Agents (Exam Notes)

## 🎯 What you must be able to do
- Compare full fine-tuning and parameter-efficient fine-tuning.
- Explain LoRA and QLoRA.
- Describe the offline and online RAG pipelines.
- Explain agent loops, orchestration and tool protocols.

## Core concepts
- **Full fine-tuning** updates all model weights; expensive but flexible.
- **PEFT** updates a small subset or added parameters. **LoRA** freezes base W0 and learns a low-rank update BA: W=W0+BA. This reduces trainable parameters and can be merged for inference.
- **QLoRA** combines LoRA with a quantised frozen base (e.g. 4-bit NF4) to reduce memory.
- **RAG:** offline: load documents → split/chunk → embed → index/store. Online: retrieve relevant chunks → add context to prompt → generate answer. Retrieval improves grounding but depends on corpus quality and retrieval.
- **Agents** observe, reason/plan, act using tools, inspect results and iterate. PEAS describes Performance measure, Environment, Actuators and Sensors.
- Orchestration can delegate subtasks to specialist agents; the orchestrator combines outputs. Governance includes tool permissions, security, audit logs and evaluation.
- MCP is a protocol for connecting models/clients to tools and context; A2A supports communication between agents.

## Formula bank
LoRA update:

$$
W=W_0+BA
$$

where B and A are low-rank trainable matrices; base W0 is frozen.

## Exam-style prompts
1. Compare full fine-tuning, PEFT and LoRA.
2. Explain how QLoRA reduces memory requirements.
3. Draw/describe the RAG offline and online pipeline.
4. Define hallucination and explain how RAG can reduce it.
5. Explain the observe-plan-act loop and orchestrator-specialist pattern.

## Model answers
1. Full fine-tuning updates all weights; PEFT updates a small parameter set; LoRA learns low-rank matrices while freezing the base.
2. It stores the base model in low-bit quantised form and trains LoRA adapters, reducing memory for base weights and trainable parameters.
3. Offline: ingest, chunk, embed and index documents. Online: retrieve relevant chunks, augment prompt, generate grounded response.
4. Hallucination is unsupported/fabricated output; RAG supplies relevant source context, though retrieval and generation still need evaluation.
5. Agent observes request/state, plans, calls tools, checks outputs and iterates. Orchestrator decomposes work and routes to specialists, then combines results.

## Common traps
- RAG changes context, not model weights.
- LoRA is not full fine-tuning; base weights remain frozen.
- Quantised weight memory is not total runtime memory.
- Tool-using agents need permission boundaries and auditability.

## Quick recall
Three levers: change weights (LoRA), change context (RAG), change system (agents).

---

[← Previous: Week 11](../week-11/exam-notes.md) | [Course Home](../README.md) | [Next: Week 13 →](../week-13/exam-notes.md)
<!-- /exam-notes-nav -->
