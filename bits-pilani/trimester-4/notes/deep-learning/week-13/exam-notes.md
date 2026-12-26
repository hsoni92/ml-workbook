<!-- exam-notes-nav -->
[← Previous: Week 12](../week-12/exam-notes.md) | [Course Home](../README.md)

---

# Week 13 — Course Recap & Model Selection (Exam Notes)

## 🎯 What you must be able to do
- Connect the course as a sequence of architectural choices and trade-offs.
- Select an appropriate model for a problem and justify the choice.
- Compare discriminative, generative and reinforcement-learning approaches.
- Structure an integrated 10-mark answer with assumptions, method, calculations and limitations.

## Course map
- **W1 Foundations:** training loop, loss, backprop, optimisation.
- **W2–3 Vision CNNs:** locality, weight sharing, architectures, detection and segmentation.
- **W4 Sequence models:** RNN/LSTM/GRU carry information through time.
- **W5–6 Attention and LLMs:** Transformers parallelise token interaction; BERT understands bidirectionally, GPT generates causally.
- **W7 Vision Transformer:** image patches become tokens.
- **W8–10 Generation:** AE/VAE compress; GANs learn adversarially; diffusion denoises iteratively.
- **W11 Reinforcement learning:** agent learns actions from reward.
- **W12 Adaptation and systems:** LoRA fine-tunes efficiently, RAG grounds responses, agents use tools.

## Model comparison
| Model | Built-in structure | Strength | Limitation |
|---|---|---|---|
| MLP | Little/no domain structure | Simple tabular mappings | Ignores spatial/sequence structure |
| CNN | Locality and shared filters | Image efficiency | Global context less direct |
| RNN/LSTM/GRU | Order and recurrence | Sequential signals | Serial processing; long-range gradients |
| Transformer | Attention over tokens | Parallel, long-range context | Attention cost/data hunger |
| ViT | Image patches + attention | Global visual relationships | Often data-hungry |
| VAE | Probabilistic latent space | Smooth sampling | Can produce blurrier samples |
| GAN | Adversarial game | Sharp samples | Unstable/mode collapse |
| Diffusion | Iterative denoising | Stable high-quality generation | Slow sampling |
| DQN/PPO | Reward-driven policy/value | Sequential decisions | Needs reward design and interaction |

## Decision guide
- Small image dataset: pretrained CNN and feature extraction.
- Real-time object detection: YOLO.
- Pixel masks/medical segmentation: U-Net.
- Text understanding/classification: BERT-like encoder.
- Text generation: GPT-like decoder; use RAG for external knowledge.
- Large image corpus/global context: ViT or Swin.
- Anomaly detection: AE reconstruction error.
- High-quality image generation: diffusion when sampling cost is acceptable; GAN when speed/sharpness trade-offs fit.
- Discrete action-value control: DQN; broader policy optimisation: PPO/actor-critic.
- Domain adaptation with limited GPU memory: QLoRA.

## Integrated exam answer pattern
1. Identify task: classification, detection, segmentation, generation, language, or sequential decision.
2. Identify data constraints: size, labels, sequence length, compute, latency and privacy.
3. Select architecture and explain its inductive bias.
4. State training objective/loss and optimiser.
5. State evaluation metric appropriate to task.
6. Mention risks: overfitting, imbalance, hallucination, instability, latency or bias.
7. Give a practical mitigation and justify trade-offs.

## Exam-style prompts
1. Choose between CNN and ViT for a small labelled image dataset; justify.
2. Compare VAE, GAN and diffusion for image generation.
3. Choose BERT or GPT for document classification versus report generation.
4. Explain why RL differs from supervised learning.
5. Propose an architecture, objective, metric and risk mitigation for an end-to-end application.

## Model answers
1. Start with a pretrained CNN: locality bias and transfer learning make it more data-efficient; ViT may need more data/pretraining.
2. VAE offers structured latent sampling but may blur; GAN can be sharp but unstable; diffusion is stable/high quality but slower to sample.
3. BERT is suited to bidirectional understanding/classification; GPT is suited to causal generation.
4. Supervised learning has target labels; RL learns through actions and reward feedback, often delayed.
5. A strong answer links task → model → objective → metric → risk. For example, detection uses YOLO, box/localisation loss, mAP/IoU and NMS; address class imbalance and deployment latency.

## Common traps
- Do not choose a model by popularity; match it to task, data and compute.
- Distinguish detection (boxes), semantic segmentation (class pixels) and instance segmentation (object-specific pixels).
- A model score is not enough: explain metric and deployment constraints.
- RAG, fine-tuning and agents solve different problems.

## Quick recall
The course moves from learned representations → structured vision/sequence models → attention → generation → action → deployed systems.

---

[← Previous: Week 12](../week-12/exam-notes.md) | [Course Home](../README.md)
<!-- /exam-notes-nav -->
