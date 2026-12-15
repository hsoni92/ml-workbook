# Week 13: Course Recap and Synthesis

## Where this fits
Twelve weeks were taught as separate units, which is a good way to learn them and a poor way to remember them. This week puts the course back together. The claim is that the syllabus has a direction: structure that humans hand-engineered into a model gives way, step by step, to structure the model learns from data, and then the models move from describing the world to acting in it. Each architecture and each generative family exists to repair one named defect of the one before it. Week 12 ended with adapting and orchestrating large language models; this note goes back to week 1 and walks forward, so that every earlier week can be seen as one step in the same story. There is no next week; this is the note to revise from.

One thread runs through the note, a single photograph and what we might ask of it. Classify it (CNN, weeks 2 and 3). Find objects in it in real time (YOLO) or label every pixel (U-Net). Describe it in words (RNN, then transformer). Treat it as a sentence of patches (ViT). Compress it and sample new ones (autoencoder to diffusion). Then stop describing and start acting: an agent that decides, adapts and looks things up.

## What you will learn
- Walk all twelve weeks in order and say what each one set out to do and which lab went with it.
- Reduce each module to the one claim that carries it.
- Read CNN, RNN, Transformer and ViT as four answers to one question: how much structure to build in.
- Read autoencoder, VAE, GAN and diffusion as a chain where each repairs the previous defect.
- Choose a model for a problem from data volume, task and cost.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Inductive bias | Assumptions built into an architecture before any training | A CNN assumes nearby pixels are related |
| Locality | Nearby inputs matter most to each other | Adjacent pixels |
| Translation invariance | A feature means the same wherever it appears | An edge in any corner |
| Sample efficiency | How little data is needed to learn well | CNNs on small datasets |
| Self-attention | Every token weighs every other token | $\text{softmax}(QK^\top/\sqrt{d_k})V$ |
| Positional encoding | Order information added back because attention ignores order | Sinusoidal codes |
| Latent space | The compressed internal representation of an input | Bottleneck of an autoencoder |
| Mode collapse | A GAN produces only a narrow set of outputs | Many near-identical faces |
| PEFT / LoRA | Cheap adaptation by training a small add-on to frozen weights | Week 12 |
| Hinge | A week where the course changes direction | Week 5 and week 11 |

## Part 1: The course in one map
![Timeline of course weeks with the two hinges](diagrams/01-course-map.svg)

The syllabus has five outcomes, and every week serves one of them.

| Outcome | Weeks | Territory |
| --- | --- | --- |
| Foundations and optimisation | 1 | Parameterised functions, backpropagation, loss landscapes, hyperparameters, GPU acceleration |
| Computer vision | 2, 3 | Convolution, pooling, regularisation, transfer learning, AlexNet, VGG, YOLO, U-Net |
| Sequence and attention | 4 to 7 | Recurrence and gating, self-attention, transformer archetypes, scaling, tokenisation, ViT |
| Generative synthesis | 8 to 10 | Autoencoders, VAEs, adversarial training, diffusion and latent diffusion |
| Adaptive AI and alignment | 11, 12 | MDPs, DQN, policy gradients, RLHF, LoRA and QLoRA, RAG, agents |

The working definition used all course: a deep network is a large, high-dimensional parameterised function optimised by backpropagation. Success depends on balancing learning rate, batch size and epochs to navigate loss landscapes and avoid vanishing gradients, and on matching the cost function to GPU acceleration. Everything after week 1 is a decision about how to constrain that function or what to ask of it.

Each week came with a PyTorch lab:

| Week | What it added | Lab |
| --- | --- | --- |
| 1 | Backpropagation, loss landscapes, hyperparameters, GPUs | Standalone network, custom training loop, optimiser comparison |
| 2 | Convolution, pooling, dropout, batch norm, transfer learning | Scratch CNN on CIFAR-10, then a pretrained backbone |
| 3 | AlexNet, VGG, YOLO grid regression, U-Net | AlexNet and VGG from scratch; real-time YOLO with Ultralytics |
| 4 | Recurrence, backpropagation through time, LSTM and GRU | LSTM for text generation or sentiment |
| 5 | Self-attention, multi-head attention, positional encoding | Attention blocks written from scratch |
| 6 | Encoder-only and decoder-only models, scaling, tokenisation, decoding | DistilBERT fine-tuned for classification |
| 7 | Patch tokenisation, data scale, DeiT, Swin | Patch embedding layer; pretrained model fine-tuned with timm |
| 8 | Autoencoders, VAE, reparameterisation, ELBO | VAE on MNIST, latent space interpolation |
| 9 | Minimax game, mode collapse, Wasserstein, DCGAN, cGAN, CycleGAN, InfoGAN | DCGAN generating faces or digits |
| 10 | Forward and reverse diffusion, DDPM, latent diffusion, guidance, ControlNet | DDPM with Hugging Face diffusers |
| 11 | MDPs, Bellman, DQN, policy gradients, actor-critic, RLHF | DQN agent in Gymnasium CartPole |
| 12 | Full fine-tuning versus PEFT, LoRA, QLoRA, RAG, agents, orchestration | LoRA with Hugging Face PEFT; a tool-calling agent |

Two hinges give the story its shape. Before week 5, structure is built into the architecture; after it, structure is taken out and data supplies it. Before week 11, models describe or generate data; after it, they act in a world and are judged by consequence. The next four parts follow the story: structure built in, structure learned, the generative chain, and acting and adapting.

## Part 2: Structure built in (weeks 2 to 4)
![CNN shared kernel versus RNN recurrent hidden state](diagrams/02-cnn-rnn.svg)

Week 1 gave a generic learner. The cheapest way to make it learn well from limited data is to tell it in advance what the data looks like. That is the idea behind the first two architectures. A convolutional network (CNN) is designed for fixed-grid tensors such as our photograph and hardcodes two assumptions: locality (adjacent pixels are semantically related) and translation invariance (an edge keeps its meaning wherever it appears). A kernel shared across every position slides over the input, and early layers find edges while deeper layers combine them into object parts. Because the constraints rule out invalid pixel combinations, CNNs are sample efficient on small and medium datasets. The cost is reach: the receptive field grows only linearly with depth, so relating distant parts of the image needs many stacked layers. Weeks 3's AlexNet and VGG showed that depth improves features (VGG's stacked $3\times3$ filters), YOLO replaced slow multi-stage proposals with one-pass grid regression of boxes and confidence, and U-Net handled dense per-pixel prediction.

A recurrent network (RNN) applies the same idea to variable-length sequences, such as a caption. It hardcodes order through a hidden state that mixes each new token with the history, and it reuses the same two matrices at every step, which is the sequential form of weight sharing and what allows any length.

| | CNN | RNN |
| --- | --- | --- |
| Data | Fixed-grid tensors | Variable-length sequences |
| Hardcoded | Locality, translation invariance | Sequential order via hidden state |
| Shared parameters | One kernel at every position | Same matrices at every time step |
| Buys | Sample efficiency on small and medium data | Variable length from a fixed-size network |
| Costs | Receptive field grows only linearly with depth | Gradient decay (fixed by gating) and the sequential dependency (not fixable) |

The RNN has two limits and only one is fixable. Backpropagation through time makes gradients decay or explode over long sequences; LSTM cell states with forget, input and output gates, and the lighter GRU, repaired that. The second is that step $t$ cannot start until step $t-1$ finishes, so no parallel hardware can process the sequence at once. Encoder-decoder models also squeeze long inputs through a single bottleneck. Gating fixed the gradients; nothing fixes a loop that cannot be parallelised. That is the problem the next part begins with.

## Part 3: Structure learned (weeks 5 to 7)
![Self-attention connections and ViT patch tokenisation of a 224 by 224 image](diagrams/03-transformer-vit.svg)

The transformer removes both convolution and recurrence and substitutes one engine: scaled dot-product self-attention. Every token is projected into query, key and value spaces and attends to every other token at once:

$$\text{Attention}(Q,K,V)=\text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$$

The division by $\sqrt{d_k}$ keeps the softmax well conditioned as the dimension grows. Because all positions are processed together, training parallelises completely and models scale to billions of parameters. Three refinements follow. Multi-head attention uses several subspaces at once, so the network can resolve a long-range pronoun while tracking a subject-verb link. Positional encodings are needed because pure attention treats its input as an unordered bag, so what buys parallelism destroys order and order must be put back by hand. And the bill: all-to-all interaction costs quadratically in sequence length, the central problem of long-context models. Week 6 split the design into encoder-only (BERT, masked language modelling, bidirectional embeddings), decoder-only (GPT, causal masking, autoregressive prediction) and full encoder-decoder, with scaling laws, emergent capabilities, subword tokenisation (byte-pair encoding, WordPiece, SentencePiece) and decoding (greedy, beam, top-k, nucleus).

Week 7 turned the same engine back on images. The Vision Transformer (ViT) discards kernels, slices the image into non-overlapping $P\times P$ patches, flattens and projects each, adds a class token and positional encodings. A picture becomes a sentence of patches. The sequence length is

$$N = \frac{H\,W}{P^2}$$

Worked example (computed, not from the source). Our $224\times224$ photograph with $P=16$ gives $N = 224\cdot224/256 = 196$ tokens. With $P=8$, $N = 784$, four times as many tokens. Since attention compares every pair, the pair count goes from $196^2=38{,}416$ to $784^2=614{,}656$, sixteen times more. Smaller patches buy spatial detail at a quadratic cost.

| Attribute | CNN | RNN | Transformer | ViT |
| --- | --- | --- | --- | --- |
| Engine | Local kernels | Hidden-state loop | Self-attention | Patches + self-attention |
| Inductive bias | High | High | None | Low; learned |
| Compute | Parallel local | Strictly sequential | Massively parallel | Massively parallel |
| Context scaling | Weak | Moderate | Excellent | Excellent |
| Data need | Small to medium | Short ordered | Large pretraining | Extremely data-hungry |

Read across any row and the trend appears: less assumed, more learned, more parallel, more data needed. Having discarded locality and translation invariance, ViT must learn spatial structure from data, so it needs extensive pretraining and heavy augmentation. Swin and DeiT reintroduce some locality or efficiency to recover data efficiency. The trend carries two qualifications. It depends on data volume: on small datasets the constrained designs still win. And it depends on hardware, since attention's parallelism is an advantage only on machines built for it. The transformer exists because recurrence cannot be parallelised, not because attention is more elegant.

## Part 4: The generative chain (weeks 8 to 10)
![Chain from autoencoder to VAE to GAN to diffusion with strengths and flaws](diagrams/04-generative-chain.svg)

Up to now models described the photograph. Now they must produce new ones. The same pattern of repair appears: each family fixes the main flaw of the previous one and brings a new flaw.

```mermaid
flowchart LR
    AE[Autoencoder: stable, cannot sample] -->|regularise latent, KL| VAE[VAE: samples, blurry]
    VAE -->|adversarial game| GAN[GAN: sharp, unstable]
    GAN -->|invert a noise chain| DIF[Diffusion: stable and sharp, slow]
```

- Autoencoder. An encoder compresses the input through a bottleneck and a decoder reconstructs it, trained on plain reconstruction loss (MSE or cross-entropy). It is stable and self-supervised. But its latent space is unregularised: each example sits at an isolated coordinate with wide undefined gaps, and sampling from a gap yields nonsense. Denoising, sparse and contractive variants improve representations but do not fix this.
- VAE. The encoder outputs a mean $\mu$ and log-variance $\log\sigma^2$, and $z=\mu+\sigma\epsilon$ (the reparameterisation trick) keeps gradients flowing through the random sampling. The objective, the evidence lower bound (ELBO), balances reconstruction against a KL penalty pulling the latent space toward a standard Gaussian. Any point can now be sampled, with smooth interpolation and disentangled representations (useful in anomaly detection and molecular design). The pixel-wise loss averages the possibilities, so outputs blur.
- GAN. A generator maps noise to data and a discriminator judges real versus fake in a minimax game. Nothing averages, so detail returns. In exchange: vanishing gradients when the discriminator gets too strong, and mode collapse. Wasserstein GANs (Earth Mover distance, gradient penalties), DCGANs (convolutions) and conditional GANs mitigate, not cure.
- Diffusion. A fixed forward chain adds Gaussian noise on a schedule; a U-Net learns to predict the noise, trained with plain MSE. It is stable and state of the art, outperforming GANs on most vision benchmarks. The cost is inference: hundreds of sequential steps. Latent diffusion runs the loop inside a pretrained autoencoder's latent space, lowering the cost of each step but not removing steps. Sampling cost is the open defect.

| Attribute | AE | VAE | GAN | Diffusion |
| --- | --- | --- | --- | --- |
| Paradigm | Deterministic compression | Probabilistic density mapping | Implicit adversarial game | Iterative denoising |
| Stability | High | High | Unstable, mode collapse | Very stable |
| Quality | Poor | Low to moderate | High, less diverse | Excellent |
| Inference | Fast | Fast | Fast | Slow |

Read the last two rows together: quality and stability improve down the chain while sampling speed gets worse. That inversion is the trade-off the whole generative half comes down to.

## Part 5: Acting and adapting (weeks 11 and 12)
So far, every model learned from a dataset. Week 11 changed the question: the agent acts, an environment replies with reward, and consequence is the only teacher. Reinforcement learning optimises action sequences within Markov decision processes, using deep approximations (DQN with replay and target networks) or policy gradient methods (actor-critic, PPO) to maximise long-term reward. RLHF points the same machinery at human preference: supervised fine-tuning, a reward model from rankings, then PPO with a KL penalty, because values like helpfulness cannot be written as a loss.

Week 12 applied everything to large language models, with three levers. Change the weights cheaply: LoRA trains low-rank matrices beside frozen weights ($W=W_0+BA$) and merges them before inference; QLoRA stores the frozen base in 4 bits. Change the context: RAG retrieves relevant chunks from a vector database and puts them in the prompt. Change the system: agents observe, reason, act and refine, agentic RAG adds an evaluator that decides when to retrieve and whether results suffice, and orchestration patterns (prompt chaining, routing, parallelisation, orchestrator with workers) split work among specialists. The enterprise point is that practical systems move past static text prediction toward dynamic knowledge grounding and automated multi-agent planning.

## Part 6: Choosing a model
![Mapping of problem types to recommended models](diagrams/05-decision-guide.svg)

The rule that falls out of the story: pick the least structure your data volume can support, then match the objective to the task.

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
| Sequential decisions with delayed reward | RL (DQN for discrete actions, PPO for general) | Learns from consequence |
| Align an LLM to preferences | RLHF: SFT, reward model, PPO with KL | Preference cannot be written as a loss |
| Adapt an LLM cheaply | LoRA; QLoRA when hardware-bound | Frozen base, merged adapters |
| Add private or current knowledge | RAG; agentic RAG for multi-hop | Change context, not weights |
| Multi-step, tool-using workflows | Agents with orchestration, starting from prompt chaining | Partition context, specialise, parallelise |

## How the pieces connect: the recurring patterns
Seven modules, one line: structure hand-engineered into the architecture is progressively replaced by structure learned from data. Modules 2 and 3 build structure in. Module 4 takes it out and must restore order by hand. Module 5 shows the engine transfers between modalities. Module 6 runs the same move through the generative half, and Module 7 carries it into systems that act. Five patterns recur:
- Bias traded for data: assume more and win on small data; assume less and win at scale.
- Each step repairs the last: for any new model, ask which named defect it fixes and which it introduces.
- Pay once, offline: the LoRA merge, RAG indexing, and diffusion's free supervision from a fixed forward process.
- Proxies get exploited: GAN discriminators and RLHF reward models; guards (Wasserstein, KL penalty) mitigate rather than cure.
- Variance and instability are standing enemies: gating, batch norm, target networks, advantage baselines, PPO clipping.

## Common mistakes
- Saying the RNN's decisive limit is gradient decay. Gating fixed that; the sequential dependency is the real limit.
- Calling attention a replacement that is simply better. It scales with data and parallel hardware; on small data, CNNs and RNNs still win.
- Forgetting positional encodings: parallel attention sees an unordered bag.
- Claiming one generative family wins. Quality and stability gain, speed loses.
- Thinking latent diffusion reduces the number of denoising steps. It only shrinks the space each step works in.
- Thinking mitigations (WGAN, KL penalty) cure instability or reward hacking. They limit it.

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
