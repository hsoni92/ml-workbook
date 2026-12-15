# Deep Learning: Revision Mind Map

> Weeks 1-13 on one page. Each week exists because the week before left one problem unsolved. Read the blocks in order as a single story; detail lives in the weekly notes.

## The big picture

The course has a direction: structure that people build into a model (locality in images, order in text) gives way to structure the model learns from data (attention), and models move from describing data to generating it and then to acting. Each arrow below is labelled with the problem that forces the next step.

```mermaid
flowchart TD
    W1["W1 Foundations<br/>forward, loss, backprop, update"] -->|"dense layers ignore image layout"| W2["W2 CNN<br/>structure: locality"]
    W2 -->|"which designs, and where and which pixels"| W3["W3 Architectures, YOLO, U-Net"]
    W3 -->|"images only; text is ordered"| W4["W4 RNN, LSTM, GRU<br/>structure: order"]
    W4 -->|"serial, forgets early words"| W5["W5 Transformer<br/>structure learned: attention"]
    W5 -->|"one blueprint, which parts to keep"| W6["W6 BERT, GPT, LLMs"]
    W5 -->|"same encoder on pictures"| W7["W7 ViT<br/>attention on image patches"]
    W7 -->|"classify to generate"| W8["W8 AE and VAE<br/>compress, then sample"]
    W8 -->|"VAE samples are blurry"| W9["W9 GAN<br/>generator vs critic"]
    W9 -->|"unstable training"| W10["W10 Diffusion<br/>denoise step by step"]
    W10 -->|"no dataset gives the answer"| W11["W11 RL<br/>learn by reward"]
    W6 -->|"adapt a pretrained LLM"| W12["W12 Fine-tune, RAG, agents"]
    W11 -->|"RLHF reshapes models"| W12
    W12 --> W13["W13 Recap"]
```

| Week | Topic | Core sentence |
| --- | --- | --- |
| 1 | Foundations | A network is a big learnable function; training is a loop that nudges weights down the loss |
| 2 | CNN | Look locally, share weights, shrink the map, decide globally |
| 3 | CNN architectures, YOLO, U-Net | Deeper and smarter blocks; detect in one pass; segment per pixel with skips |
| 4 | RNN, LSTM, GRU | Carry a hidden state through time; gates protect long memory |
| 5 | Transformer | Every token looks at every token in parallel via attention |
| 6 | BERT, GPT, LLMs | Same block, different masks: encoder-only, decoder-only; scale gives LLMs |
| 7 | Vision Transformer | Cut image into patches, treat them as tokens |
| 8 | Autoencoder, VAE | Squeeze to a latent code; VAE makes the code a distribution you can sample |
| 9 | GAN | Forger vs detective until the forger wins |
| 10 | Diffusion | Learn to remove a little noise at a time, then run it from pure noise |
| 11 | Reinforcement learning | Act, get reward, improve the policy |
| 12 | Fine-tuning, RAG, agents | Adapt cheaply (LoRA), ground with retrieval, act with tools |
| 13 | Recap | Structure built in gives way to structure learned |

---

## Week 1: Foundations

*Question: how does any network get better at a task?*

- A network is a large flexible function that learns its own features (**representation learning**) instead of using hand-built ones.
- It improves by a **training loop**: forward pass (make a prediction), loss (score the error), backprop (use the chain rule to find each weight's share of blame), update (nudge weights).
- Deep stacks starve early layers of signal (**vanishing gradients**: updates shrink toward zero); ReLU, batch norm and skip connections repair this.
- **Learning rate** is the step size: too big diverges, too small stalls. Optimisers (SGD, momentum, RMSProp, Adam) steer the steps.
- **Loss** matches the task: MSE for numbers, cross-entropy $-\log p$ for classes; L1 pushes weights to zero, L2 keeps them small.
- A linear layer has $M(N+1)$ parameters; speed is limited by memory traffic (Roofline, GPU, quantisation).
- **Left open:** these dense layers connect every input to every output, a poor fit for images.

## Week 2: CNN

*Fix for dense layers on images: use the picture's layout.*

- A **filter** is a small window slid over the image, a dot product over the full depth; **weight sharing** reuses it everywhere, and each result grid is a **feature map**.
- **Output size:** $\lfloor (N-F)/S \rfloor + 1$; padding is same (keeps size) or valid (none).
- **Pooling** shrinks the map: max keeps the strongest response, average smooths; it adds translation invariance (a shifted object still gives the same answer) and widens the receptive field (the input area one value sees).
- **Head:** flatten, dense funnel, Softmax (turns scores into probabilities).
- **Transfer learning:** reuse a trained base, either frozen (feature extraction) or tuned at a tiny learning rate; choose by data size and task similarity.
- **Metrics:** confusion matrix, precision, recall, F1 (harmonic mean); accuracy lies on imbalanced classes.
- **Regularise** (limit memorising): dropout ($p=0.5$), batch norm, data augmentation.
- **Left open:** how to arrange these parts, and how to say where objects are.

## Week 3: Architectures, YOLO, U-Net

*One photo, three questions: what, where, which pixels.*

- **What:** each classifier fixed its predecessor's bottleneck: LeNet, AlexNet (ReLU, dropout, GPU), VGG (stacked $3\times3$: 27 vs 49 weights per channel for the same view), GoogLeNet, ResNet, DenseNet, EfficientNet.
- **Where:** **YOLO** does detection in one pass; output grid $7\times7\times30$; loss weights $\lambda_{coord}=5$, $\lambda_{noobj}=0.5$. **IoU** (box overlap) scores a box, **NMS** (non-max suppression) removes duplicates, mAP50 vs mAP50-95 compares detectors.
- **Which pixels:** **U-Net** is an encoder-decoder with skip connections (copy early detail to the decoder); elastic augmentation helps small data.
- **Left open:** all of this assumes a fixed picture; text and signals arrive in order.

## Week 4: RNN family

*Fix for ordered data: carry a memory.*

- **Hidden state** $h_t = f(Wh_{t-1}+Ux_t)$ is the memory passed along; **unrolling** shows one cell reused at every step with shared weights.
- **BPTT** (backprop through time) multiplies by $W$ repeatedly, so gradients explode or vanish (spectral radius); clip gradients, use truncated BPTT.
- **LSTM** repairs forgetting with a cell state and forget/input/output gates and an additive update; **GRU** is a lighter version with update and reset gates; **BiRNN** also reads right to left.
- **Seq2seq:** an encoder squeezes the input into one vector and a decoder unrolls it; many-to-one (sentiment) and many-to-many (translation) are the patterns.
- **Left open:** that single fixed vector is a bottleneck, and reading is serial. Attention is the cure.

## Week 5: Transformer

*Drop recurrence; build everything from attention.*

- Attention lets a token read any other token directly (path length 1) and all tokens in parallel: $\text{softmax}(QK^T/\sqrt{d_k})V$, where the scale stops softmax saturating.
- **Masked attention** adds $-\infty$ above the diagonal so a token cannot see the future.
- **Multi-head** runs several attentions in different subspaces, then concatenates and applies $W_o$.
- **Positional encoding** (sinusoidal, learned, RoPE, ALiBi) restores word order because attention alone ignores it.
- **Blocks:** encoder = attention + feed-forward (FFN) with residuals and LayerNorm; decoder adds masked self-attention and cross-attention.
- **Left open:** one blueprint; which parts do real tasks keep?

## Week 6: BERT, GPT, LLMs

*Same block, different masks, then scale.*

| Family | Mask | Pretraining | Best for |
| --- | --- | --- | --- |
| Encoder-only (BERT) | sees both sides | masked LM, NSP | classification, understanding |
| Decoder-only (GPT) | causal | next-token | generation |
| Encoder-decoder | both | seq2seq | translation, summarisation |

- **Tokenisers** (BPE, WordPiece, SentencePiece) turn text into pieces the model can read.
- **Pre-train once, fine-tune cheaply** for each task.
- **LLMs:** scaling laws, Chinchilla $C=6ND$ (compute from parameters $N$ and tokens $D$), emergent abilities, SFT + RLHF.
- **Cost:** attention is $O(T^2)$ in length, so FlashAttention, sparse attention, MoE (mixture of experts) and KV compression help.
- **Decoding:** greedy, beam, temperature, top-$k$, top-$p$.
- **Left open:** all of this is text; can the same encoder read images?

## Week 7: Vision Transformer

*Same encoder, no convolution.*

- **Pipeline:** $224^2$ image, $16\times16$ patches, 196 tokens, linear embed, CLS token (a summary slot), position embeddings, encoder, MLP head.
- **Price 1, cost:** global attention is $O(N^2)$; Swin (shifted windows) and NAT make it linear.
- **Price 2, data hunger:** no built-in locality, so it needs DeiT (distillation), masked autoencoding, augmentation, stochastic depth, LayerScale.
- **CNN vs ViT:** CNN has built-in locality (data efficient); ViT learns structure (needs data, scales better). Hybrids: CvT, CoAtNet, EfficientViT; uses: medical, remote sensing, video (ViViT).
- **Left open:** every model so far outputs a label. Can one make new images?

## Week 8: Autoencoders and VAE

*From predicting labels to modelling the data itself.*

- **Discriminative** models learn $P(Y|X)$ (label given input); **generative** models learn $P(X)$ (what data looks like).
- An **autoencoder** squeezes input through a bottleneck (the **latent space**, a compact code) and rebuilds it; the bottleneck stops it copying; loss = reconstruction error. Variants: sparse (activations), denoising (input), contractive (Jacobian).
- **Problem:** a plain autoencoder's latent space has gaps, so random points decode to junk.
- **VAE:** encode to a distribution $q(z|x)$; ELBO = reconstruction $-$ KL to $\mathcal N(0,I)$ (KL keeps the space smooth); reparameterisation $z=\mu+\sigma\epsilon$ keeps training differentiable.
- **Latent space:** interpolate (linear, slerp); beta-VAE disentangles at a fidelity cost. Uses: anomaly detection by reconstruction error, drug discovery, image generation.
- **Left open:** VAE samples are blurry.

## Week 9: GAN

*Replace the likelihood with a game.*

- A **Generator** makes samples from noise and a **Discriminator** (critic) tells them from real data; $\min_G\max_D V(D,G)$, with Nash equilibrium (neither side can improve alone) at $D(x)=0.5$. Train by alternating, freezing one side.
- Samples are sharp, but training **fails** in three ways: vanishing gradient, mode collapse (few outputs repeated), oscillation.
- **WGAN** fixes the deepest failure with Earth Mover distance and a 1-Lipschitz critic; WGAN-GP adds a gradient penalty ($\lambda\approx10$).
- **Variants add structure:** DCGAN (conv rules), cGAN (label to G and D), CycleGAN ($F(G(x))\approx x$, unpaired translation), InfoGAN (mutual information), BiGAN (encoder $E\approx G^{-1}$).
- **Left open:** can we get sharp images without an adversary?

## Week 10: Diffusion

*One network, one plain loss.*

- **Forward:** fixed noising, $\beta$ from 0.0001 to 0.02 over about 1000 steps; $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon$, so any noise level is one shortcut away and labels are free.
- **Reverse:** small steps keep the undo Gaussian; a U-Net with timestep embedding predicts the noise $\epsilon_\theta$ (MSE loss); sampling starts from pure noise.
- **Price:** about 1000 sampling steps. **Latent diffusion** works in a frozen VAE's space, with cross-attention for text, to cut cost.
- **Steering:** classifier guidance, classifier-free (scale $w$), ControlNet (zero convs).
- **Trade-off:** VAE blurry but fast, GAN sharp but unstable, diffusion sharp and stable but slow.
- **Left open:** every model so far learned from a dataset of answers.

## Week 11: Reinforcement learning

*No answer key, only a delayed score.*

- **MDP** $(S,A,T,R)$: states, actions, transitions, rewards; the Markov property (the present is enough); discount $\gamma$; **return** is the discounted sum of future rewards, reward is one step's score.
- **Bellman equation** links a state's value to its successors; value and policy iteration need a known model.
- **Value route:** Q-learning / DQN (epsilon-greedy exploration, experience replay, target network).
- **Policy route:** REINFORCE, baseline, advantage $A=Q-V$; **actor-critic** (A2C) bootstraps; PPO clips the update ratio.
- **RLHF:** SFT, reward model (Bradley-Terry), PPO with KL penalty. This hands the idea back to LLMs.

## Week 12: Fine-tuning, RAG, agents

*Three levers to make a pretrained LLM useful.*

- **Change weights:** PEFT vs full fine-tuning; **LoRA** trains a small update, $W_0+BA$ with $B=0$ at start, mergeable with no extra latency; **QLoRA** stores the base in 4-bit NF4 (70B from 840 GB to 46 GB). Pipeline: instruction/context/output data, templates, three ways to evaluate.
- **Change context:** **RAG** (retrieval-augmented generation): offline load, split, embed, store; online retrieve, augment, generate.
- **Change the system:** **agents** (PEAS: performance, environment, actuators, sensors) loop observe, reason, act, refine; agentic RAG adds evaluator feedback. Orchestration: four patterns; MCP vs A2A; production needs governance, security, audit.

## Week 13: Recap

*The whole course as one chain.*

- **Two hinges:** W5 (structure learned) and W11 (describing becomes acting).
- **Generative chain:** AE (cannot sample) -> VAE (blurry) -> GAN (unstable) -> diffusion (slow).
- **Recurring patterns:** bias traded for data; proxies get exploited; variance is the standing enemy.

---

## Model comparison

| Model | Inductive bias | Strength | Weakness |
| --- | --- | --- | --- |
| MLP | none | simple, tabular | no structure, many params |
| CNN | locality, translation invariance | images, data efficient | limited global context |
| RNN/LSTM | order, recurrence | short sequences | serial, long-range loss |
| Transformer | none (learned via attention) | parallel, long range, scales | $O(N^2)$, data hungry |
| ViT | patches + attention | scales with data | needs large data or DeiT tricks |

## Decision guide

| Problem | First choice |
| --- | --- |
| Small image set | pre-trained CNN, feature extraction |
| Real-time detection | YOLO |
| Pixel labels with little data | U-Net |
| Text understanding | BERT-style encoder |
| Text generation | GPT-style decoder, then RAG or LoRA for domain |
| Large image data, global context | ViT / Swin |
| Anomaly detection | autoencoder reconstruction error |
| Sharp image synthesis | diffusion (stable) or GAN (fast) |
| Sequential decisions with reward | RL (DQN discrete, PPO general) |
| Domain adapt big LLM on one GPU | QLoRA |

## Formula sheet

| Item | Formula |
| --- | --- |
| Conv output | $\lfloor (N-F)/S \rfloor + 1$ |
| Linear layer params | $M(N+1)$ |
| Cross-entropy | $-\sum y\log p$ |
| F1 | $2PR/(P+R)$ |
| Attention | $\text{softmax}(QK^T/\sqrt{d_k})V$ |
| ViT tokens | $N=HW/P^2$ |
| VAE sample | $z=\mu+\sigma\odot\epsilon$ |
| GAN | $\min_G\max_D\ \mathbb E[\log D(x)]+\mathbb E[\log(1-D(G(z)))]$ |
| Diffusion | $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon$ |
| Return | $G_t=\sum_k\gamma^k r_{t+k+1}$ |
| LoRA | $W=W_0+BA$ |
