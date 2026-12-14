# Week 13: Course Recap and Synthesis

## What you will learn
- The one storyline of the course: structure built in by hand gives way to structure learned from data.
- How CNN, RNN, Transformer and ViT answer one question: how much to assume.
- How autoencoders, VAEs, GANs and diffusion each repair the defect of the one before.
- Where the two hinges fall (Week 5 and Week 11) and how to choose a model for a problem.

## The course in one map
![Timeline of course weeks with the two hinges](diagrams/01-course-map.svg)

**Simple idea:** Every week is a step along one line: first we tell the model how the world is shaped, later we let it work that out from data, finally we let it act.

**Analogy:** Learning to cook from a strict recipe, then from taste, then running a kitchen.

| Outcome | Weeks | Territory |
| --- | --- | --- |
| Foundations and optimisation | 1 | Parameterised functions, backprop, loss landscapes, GPUs |
| Computer vision | 2, 3 | CNNs, transfer learning, AlexNet, VGG, YOLO, U-Net |
| Sequence and attention | 4 to 7 | Recurrence, gating, self-attention, transformers, ViT |
| Generative synthesis | 8 to 10 | AE, VAE, GAN, diffusion |
| Adaptive AI and alignment | 11, 12 | RL, RLHF, LoRA, RAG, agents |

- Working definition all course: a deep network is a large parameterised function optimised by backpropagation. Later weeks are decisions about how to constrain it.
- Hinge 1 (Week 5): before it, structure is built into the architecture; after it, structure is removed and data supplies it.
- Hinge 2 (Week 11): before it, models describe or generate data; after it, they act and are judged by consequence.
- Every week had a PyTorch lab (for example DQN in CartPole at Week 11, LoRA with Hugging Face PEFT at Week 12).

## Structure built in: CNN and RNN
![CNN shared kernel versus RNN recurrent hidden state](diagrams/02-cnn-rnn.svg)

**Simple idea:** Tell the model up front what pictures or sentences are like, and it learns from far less data.

**Analogy:** Giving a student a worked template; fast to learn, but limited to what the template allows.

| | CNN | RNN |
| --- | --- | --- |
| Data | Fixed-grid tensors | Variable-length sequences |
| Hardcoded | Locality, translation invariance | Sequential order via hidden state |
| Shared parameters | One kernel at every position | Same matrices at every time step |
| Buys | Sample efficiency on small and medium data | Variable length from a fixed-size network |
| Costs | Receptive field grows only linearly with depth | Gradient decay (fixed by gating) and the sequential dependency (not fixable) |

**Gotcha:** The RNN's fatal limit is not gradient decay; LSTM and GRU fixed that. It is that step $t$ waits for $t-1$, so it cannot parallelise on a GPU.

## Structure learned: Transformer and ViT
![Self-attention connections and ViT patch tokenisation of a 224 by 224 image](diagrams/03-transformer-vit.svg)

**Simple idea:** Let every piece look at every other piece and learn which matters, instead of assuming neighbours matter.

**Analogy:** A meeting where everyone hears everyone, versus a game of telephone down a line.

- Attention: $\text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$. The $\sqrt{d_k}$ keeps softmax well conditioned as dimension grows.
- Parallelism destroys order, so positional encodings are injected; all-to-all interaction costs quadratically in sequence length.
- ViT: slice image into non-overlapping $P\times P$ patches, flatten, project, add a class token and positional encodings. Sequence length $N=HW/P^2$. Example (computed, not from source): $224\times224$ with $P=16$ gives $N=196$.
- Smaller $P$ buys spatial detail but lengthens the sequence, and attention cost grows quadratically with it.

| Attribute | CNN | RNN | Transformer | ViT |
| --- | --- | --- | --- | --- |
| Engine | Local kernels | Hidden-state loop | Self-attention | Patches + self-attention |
| Inductive bias | High | High | None | Low; learned |
| Compute | Parallel local | Strictly sequential | Massively parallel | Massively parallel |
| Context scaling | Weak | Moderate | Excellent | Excellent |
| Data need | Small to medium | Short ordered | Large pretraining | Extremely data-hungry |

- Two qualifications on the trend: it depends on data volume (on small data the constrained designs still win), and on hardware built for parallelism.
- Swin and DeiT reintroduce some locality or efficiency to recover data efficiency.

## The generative chain
![Chain from autoencoder to VAE to GAN to diffusion with strengths and flaws](diagrams/04-generative-chain.svg)

**Simple idea:** Each generative family fixes the main flaw of the previous one, and brings a new flaw.

**Analogy:** A relay where each runner fixes the last runner's stumble but has their own.

```mermaid
flowchart LR
    AE[Autoencoder: stable, cannot sample] -->|regularise latent, KL| VAE[VAE: samples, blurry]
    VAE -->|adversarial game| GAN[GAN: sharp, unstable]
    GAN -->|invert a noise chain| DIF[Diffusion: stable and sharp, slow]
```

- Autoencoder: unregularised latent leaves gaps; sampling a gap gives nonsense. Denoising, sparse and contractive variants do not repair this.
- VAE: encoder emits $\mu$ and $\log\sigma^2$; $z=\mu+\sigma\epsilon$ (reparameterisation) keeps gradients flowing. Objective ELBO: reconstruction plus KL to a Gaussian prior. Pixel-wise loss averages possibilities, so output blurs.
- GAN: minimax game; sharp but suffers vanishing gradients and mode collapse. WGAN, DCGAN, cGAN mitigate, not cure.
- Diffusion: fixed forward noise chain, U-Net predicts noise, MSE loss. Stable and state of the art; hundreds of sequential steps. Latent diffusion cuts per-step cost, not the step count.

| Attribute | AE | VAE | GAN | Diffusion |
| --- | --- | --- | --- | --- |
| Stability | High | High | Unstable | Very stable |
| Quality | Poor | Low to moderate | High, less diverse | Excellent |
| Inference | Fast | Fast | Fast | Slow |

- Read the last two rows together: quality and stability run one way, sampling speed the other.

## Decision guide: which model for which problem
![Mapping of problem types to recommended models](diagrams/05-decision-guide.svg)

**Simple idea:** Pick the least structure that your data volume can support, then match the objective to the task.

**Analogy:** Choosing a tool by the job and the materials on hand.

| Problem | Reach for | Why |
| --- | --- | --- |
| Small or medium image dataset | CNN, or transfer learning | Built-in bias gives sample efficiency |
| Real-time detection / segmentation | YOLO / U-Net | Single-pass grid regression; dense prediction |
| Large image corpus, long-range context | ViT (Swin for data efficiency) | Global attention, scales with data |
| Short ordered sequence, low resource | RNN (LSTM/GRU) | Efficient on short sequences |
| Language at scale | Transformer (encoder-only for embeddings, decoder-only for generation) | Parallel, scalable |
| Compress, interpolate, anomaly detection | VAE | Smooth latent space |
| Fast photorealistic sampling | GAN | One forward pass; accept instability |
| Best quality and coverage, can pay in steps | Diffusion (latent for cost; guidance and ControlNet for control) | Stable, full distribution |
| Sequential decisions with delayed reward | RL (DQN for discrete, PPO for general) | Learns from consequence |
| Align an LLM to preferences | RLHF: SFT, reward model, PPO with KL | Preference cannot be written as a loss |
| Adapt an LLM cheaply | LoRA, QLoRA when hardware-bound | Frozen base, merged adapters |
| Add private or current knowledge | RAG, agentic RAG for multi-hop | Change context, not weights |
| Multi-step, tool-using workflows | Agents with orchestration, starting from prompt chaining | Partition context, specialise, parallelise |

**Gotcha:** The transformer exists because recurrence cannot be parallelised, not because attention is more elegant. Hardware drove the design.

## Recurring patterns across the course
- Bias traded for data: assume more and win on small data; assume less and win at scale.
- Each step repairs the last: ask of any new model which named defect it fixes and which it introduces.
- Pay once, offline: the LoRA merge, and diffusion's free supervision from a fixed forward process.
- Proxies get exploited: GAN discriminators, RLHF reward models; guards (Wasserstein, KL penalty) mitigate rather than cure.
- Variance and instability are the standing enemies: gating, batch norm, target networks, advantage baselines, PPO clipping.

## Quick recall
**Q:** Name the five course outcomes. **A:** Foundations, computer vision, sequence and attention, generative synthesis, adaptive AI and alignment.
**Q:** What are the two hinges? **A:** Week 5 (structure comes out) and Week 11 (describing becomes acting).
**Q:** What does a CNN hardcode? **A:** Locality and translation invariance.
**Q:** What did recurrence's real limit turn out to be? **A:** The sequential dependency, not gradient decay.
**Q:** Why do positional encodings exist? **A:** Parallel self-attention treats tokens as an unordered bag.
**Q:** Why are CNNs more sample efficient than ViTs? **A:** Their constraints prevent invalid pixel combinations; ViTs must learn spatial structure from data.
**Q:** What defect does each generative family repair? **A:** AE cannot sample; VAE fixes that but blurs; GAN fixes blur but is unstable; diffusion fixes instability but is slow.
**Q:** What does ViT patch size $P$ trade? **A:** Spatial detail against sequence length $N=HW/P^2$.

## One-line summary
The course traces structure hand-built into architectures giving way to structure learned from data, repairing one named defect at a time from CNNs to ViTs and from autoencoders to diffusion, then extending to acting (RL), adapting (LoRA, RAG) and orchestrating (agents).

## Memorizing Tips & Mnemonics

### Vertical Acrostic: The Full Course Arc (**MASTERS**)
- **M**LP & Backprop — *Foundations* (Week 1): parameterised functions, loss landscapes, GPUs.
- **A**rchitectures with Bias — *Built-in Structure* (Weeks 2–4): CNNs (locality) & RNNs (sequential order).
- **S**elf-Attention & ViT — *Hinge 1: Structure Learned* (Weeks 5–7): parallel all-to-all attention, positional encodings, patches.
- **T**ransfer & Synthesis — *Generative Chain* (Weeks 8–10): AE → VAE → GAN → Diffusion.
- **E**nvironment & Reward — *Hinge 2: Describing → Acting* (Week 11): RL, DQN, PPO, delayed consequences.
- **R**efine & Align — *Cheap Adaptation* (Week 12): RLHF (preferences) & LoRA/QLoRA (frozen base + adapters).
- **S**ystems & Agents — *Orchestration* (Week 12): RAG (context over weights) & multi-step tool-using agents.

### Catchy Acronyms & Visual Hooks
- **AVGD** (*"**A** **V**ery **G**ood **D**eal"* — Generative Relay):
  - **A**E: **A**lways stable, can't sample gaps.
  - **V**AE: **V**ariational ELBO samples, but blurs.
  - **G**AN: **G**ame (minimax) sharpens, but destabilises.
  - **D**iffusion: **D**enoises stably & sharply, but samples slowly.
- **The 5–11 Hinges**:
  - **Week 5**: *Structure comes OUT* (CNN/RNN bias → Transformer/ViT data-driven).
  - **Week 11**: *Action comes IN* (Passive prediction/generation → RL/Agents acting on consequence).

| Hook | Core Rule |
| --- | --- |
| **CNN vs RNN** | **C**NN = **C**onstant grid (spatial); **R**NN = **R**ecursive wait (sequential bottleneck). |
| **Transformer** | **QKV** = **Q**uery asks, **K**ey matches, **V**alue delivers (scaled by $\sqrt{d_k}$). |
| **Model Choice** | Small data → **high bias** (CNN/RNN); Huge data → **low bias** (Transformer/ViT). |
| **LLM Adaptation** | Need *style/skill* → **LoRA**; Need *facts/recency* → **RAG**; Need *values* → **RLHF**. |
