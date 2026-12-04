# Deep Learning: Revision Mind Map

> Weeks 1-13 on one page. One idea per week, then the threads that connect them. Detail lives in the weekly notes.

## The big picture

```mermaid
flowchart TD
    W1["W1 Foundations<br/>train = forward, loss, backprop, update"] --> W2["W2 CNN<br/>structure: locality"]
    W1 --> W4["W4 RNN/LSTM<br/>structure: order"]
    W2 --> W3["W3 Architectures, YOLO, U-Net<br/>detection, segmentation"]
    W4 --> W5["W5 Transformer<br/>structure learned: attention"]
    W5 --> W6["W6 BERT, GPT, LLMs"]
    W5 --> W7["W7 ViT<br/>attention on image patches"]
    W1 --> W8["W8 AE and VAE<br/>compress, then sample"]
    W8 --> W9["W9 GAN<br/>generator vs critic"]
    W9 --> W10["W10 Diffusion<br/>denoise step by step"]
    W1 --> W11["W11 RL<br/>learn by reward"]
    W6 --> W12["W12 Fine-tune, RAG, agents"]
    W11 --> W12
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

- **Representation learning** replaces hand-built features; network = giant flexible function
- **Training loop:** forward pass, loss, backprop (chain rule), weight update
- **Vanishing gradients** fixed by ReLU, batch norm, skip connections
- **Learning rate** too big diverges, too small stalls; optimisers: SGD, momentum, RMSProp, Adam
- **Loss:** MSE (regression), cross-entropy $-\log p$ (classification); L1 sparse, L2 small weights
- **Linear layer** has $M(N+1)$ parameters; speed limited by memory (Roofline, GPU, quantisation)

## Week 2: CNN

- **Filter** = dot product over full depth; **weight sharing**; **feature map**
- **Output size:** $\lfloor (N-F)/S \rfloor + 1$; padding same vs valid
- **Pooling:** max (strongest) vs average; gives translation invariance, receptive field growth
- **Head:** flatten, dense funnel, Softmax
- **Transfer learning:** freeze base (feature extraction) or fine-tune at tiny learning rate; choose by data size and task similarity
- **Metrics:** confusion matrix, precision, recall, F1 (harmonic mean); accuracy lies on imbalance
- **Regularise:** dropout ($p=0.5$), batch norm, data augmentation

## Week 3: Architectures, YOLO, U-Net

- **Timeline:** LeNet, AlexNet (ReLU, dropout, GPU), VGG (stacked $3\times3$: 27 vs 49 params), GoogLeNet, ResNet, DenseNet, EfficientNet
- **YOLO:** one pass, grid output $7\times7\times30$; loss weights $\lambda_{coord}=5$, $\lambda_{noobj}=0.5$; IoU, NMS, mAP50 vs mAP50-95
- **U-Net:** encoder-decoder + skip connections; pixel-wise segmentation; elastic augmentation for small data

## Week 4: RNN family

- **Hidden state** $h_t = f(Wh_{t-1}+Ux_t)$; unrolling; shared weights
- **BPTT:** repeated multiplication by $W$ explodes or vanishes (spectral radius); clip gradients; truncated BPTT
- **LSTM:** cell state, forget/input/output gates, additive update
- **GRU:** update and reset gates; **BiRNN** reads both directions
- **Seq2seq:** encoder-decoder; fixed-vector bottleneck motivates attention
- **Patterns:** many-to-one (sentiment), many-to-many (translation)

## Week 5: Transformer

- **Why:** RNN is serial, loses early info; attention has path length 1 and is parallel
- **Attention:** $\text{softmax}(QK^T/\sqrt{d_k})V$; scale stops softmax saturation
- **Masked attention:** upper-triangular $-\infty$ before softmax; hides the future
- **Multi-head:** several subspaces, concat, $W_o$
- **Positional encoding:** sinusoidal or learned (RoPE, ALiBi) because attention is order-blind
- **Blocks:** encoder = attention + FFN with residual and LayerNorm; decoder adds masked self-attn and cross-attn

## Week 6: BERT, GPT, LLMs

| Family | Mask | Pretraining | Best for |
| --- | --- | --- | --- |
| Encoder-only (BERT) | sees both sides | masked LM, NSP | classification, understanding |
| Decoder-only (GPT) | causal | next-token | generation |
| Encoder-decoder | both | seq2seq | translation, summarisation |

- **LLMs:** scaling laws, Chinchilla $C=6ND$, emergent abilities, SFT + RLHF
- **Efficiency:** attention is $O(T^2)$; FlashAttention, sparse attention, MoE, KV compression
- **Tokenisers:** BPE, WordPiece, SentencePiece
- **Decoding:** greedy, beam, temperature, top-$k$, top-$p$
- **Transfer:** pre-train once, fine-tune cheaply

## Week 7: Vision Transformer

- **Pipeline:** $224^2$ image, $16\times16$ patches, 196 tokens, linear embed, CLS token, position embeddings, encoder, MLP head
- **Cost:** global attention $O(N^2)$; Swin (shifted windows) and NAT make it linear
- **Data hunger:** fixed by DeiT (distillation), masked autoencoding, augmentation, stochastic depth, LayerScale
- **Hybrids:** CvT, CoAtNet, EfficientViT; uses: medical, remote sensing, video (ViViT)
- **CNN vs ViT:** CNN has built-in locality (data efficient); ViT learns structure (needs data, scales better)

## Week 8: Autoencoders and VAE

- **Discriminative** $P(Y|X)$ vs **generative** $P(X)$
- **Autoencoder:** bottleneck blocks identity copy; loss = reconstruction
- **Variants:** sparse (activations), denoising (input), contractive (Jacobian)
- **VAE:** encode $q(z|x)$; ELBO = reconstruction $-$ KL to $\mathcal N(0,I)$; reparameterisation $z=\mu+\sigma\epsilon$
- **Latent space:** interpolation (linear, slerp); beta-VAE disentangles at a fidelity cost
- **Uses:** anomaly detection by reconstruction error, drug discovery, image generation

## Week 9: GAN

- **Game:** $\min_G\max_D V(D,G)$; Nash equilibrium at $D(x)=0.5$; alternate freeze-and-update
- **Failures:** vanishing gradient, mode collapse, oscillation
- **WGAN:** Earth Mover distance, 1-Lipschitz critic; WGAN-GP penalty ($\lambda\approx10$)
- **Variants:** DCGAN (conv rules), cGAN (label to G and D), CycleGAN ($F(G(x))\approx x$), InfoGAN (mutual information), BiGAN (encoder $E\approx G^{-1}$)

## Week 10: Diffusion

- **Forward:** fixed noising, $\beta$ from 0.0001 to 0.02 over about 1000 steps; $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon$
- **Reverse:** Gaussian for small steps; net predicts noise $\epsilon_\theta$ (MSE loss), U-Net with timestep embedding
- **Latent diffusion:** frozen VAE + cross-attention for text; cheaper
- **Guidance:** classifier, classifier-free (scale $w$), ControlNet (zero convs)
- **Trade-off:** VAE blurry but fast, GAN sharp but unstable, diffusion sharp and stable but slow

## Week 11: Reinforcement learning

- **MDP** $(S,A,T,R)$; Markov property; discount $\gamma$; return vs reward
- **Bellman equation;** value and policy iteration need a model
- **Q-learning / DQN:** epsilon-greedy, experience replay, target network
- **Policy gradient:** REINFORCE, baseline, advantage $A=Q-V$
- **Actor-critic:** A2C bootstrapping; PPO clipped ratio
- **RLHF:** SFT, reward model (Bradley-Terry), PPO with KL penalty

## Week 12: Fine-tuning, RAG, agents

- **PEFT vs full FT;** **LoRA:** $W_0+BA$, $B=0$ init, merge = no extra latency
- **QLoRA:** 4-bit NF4; 70B from 840 GB to 46 GB
- **Pipeline:** instruction/context/output data, templates, evaluate three ways
- **RAG:** offline load, split, embed, store; online retrieve, augment, generate
- **Agents:** PEAS; loop observe, reason, act, refine; **agentic RAG** adds evaluator feedback
- **Orchestration:** four patterns; MCP vs A2A; production: governance, security, audit

## Week 13: Recap

- **Two hinges:** W5 (structure learned) and W11 (describing becomes acting)
- **Generative chain:** AE (cannot sample) -> VAE (blurry) -> GAN (unstable) -> diffusion (slow)
- **Recurring patterns:** bias traded for data; proxies get exploited; variance is the standing enemy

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
