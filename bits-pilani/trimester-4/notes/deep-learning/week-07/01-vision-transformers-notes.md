# Week 7: Vision Transformers (ViTs)

## Where this fits
Week 6 took the Transformer encoder and decoder apart and asked which pieces a language task needs (BERT, GPT and large language models). This week asks a different question: can the same encoder, unchanged, read pictures? A Vision Transformer (ViT) says yes. It cuts an image into square patches, turns each patch into a token, and feeds the token sequence to a standard encoder. No convolution is used.

That choice has a price. A convolution gives spatial locality for free, and a ViT gives it up, so it has to learn spatial structure from a very large amount of data, and its attention over all patch pairs becomes expensive at high resolution. The rest of the week is the answer to those two costs, followed by where the global view pays off. Week 8 moves from classifying images to generating them, starting with autoencoders.

**Running example:** one $224 \times 224$ photograph. We follow it from pixels to tokens, count its attention cost, and then ask what changes if the picture is a $512 \times 512$ medical scan.

## What you will learn
- Explain why fixed-size convolution kernels struggle with long-range context, and what an image gives up when it is cut into patches.
- Trace the ViT pipeline: patch embedding, class (CLS) token, position embeddings, encoder, classification head.
- Account for the quadratic cost of global attention and how window, shifted-window and neighbourhood attention reduce it.
- Choose a training recipe (pre-training, distillation, augmentation, regularisation) that makes a ViT trainable without a JFT-scale dataset.
- Choose between a CNN, ViT, DeiT, Swin or hybrid, and describe how ViTs adapt to medical, satellite and video tasks.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Patch | A small square cut from the image | $16 \times 16$ pixels |
| Token | One item in the sequence the Transformer reads | One flattened, projected patch |
| Embedding dimension $D$ | Length of the vector that represents a token | 768 |
| CLS token | An extra learnable token that collects an image-level summary | Position 0 of the sequence |
| Position embedding | A learnable vector added to a token to tell the model where it came from | One per token |
| Inductive bias | Built-in assumption about the data that the model does not have to learn | Locality in a CNN |
| Receptive field | The region of the input that one output can depend on | A $3 \times 3$ kernel sees 9 pixels |
| Pre-training | Training on a very large dataset first, then adapting to the real task | ImageNet-21K |
| Distillation | Training a small or data-poor "student" to copy a trained "teacher" | DeiT, TinyViT |
| Window attention | Attention restricted to a small group of tokens | Swin |
| Hybrid | A model that uses convolution early and attention late | CvT, CoAtNet |

## Part 1: What a convolution gives you, and why the field moved on

A convolutional neural network (CNN) slides a small filter over the image. Three properties come with that design:

- **Sliding kernels** detect local patterns such as edges, textures and gradients anywhere in the image.
- **Inductive bias:** locality and translation invariance are built in. A cat's ear looks the same in the centre as in a corner, and the network does not need data to learn this. That is why CNNs are efficient on small datasets.
- **Pooling** reduces spatial resolution to save computation while keeping the strongest activations.

![CNN local kernel versus ViT global attention over patches](diagrams/01-cnn-vs-vit.svg)

Three reasons pushed the field to look beyond this:

1. **Limited receptive field.** Kernels are small and fixed, so seeing across the image takes many stacked layers, which is costly and still imperfect.
2. **The NLP catalyst.** Transformers showed that global self-attention learns richer relationships than local convolution.
3. **Scaling.** Trained on more than 100 million images, ViTs consistently beat CNNs, because the missing priors stop mattering once there is enough data to learn them.

| Property | CNN | ViT |
| --- | --- | --- |
| Spatial prior | Locality and translation invariance built in | None; every spatial relationship is learned from data |
| Receptive field | Small and fixed, widened by stacking layers | Global from the first layer |
| Small datasets | Efficient: the prior substitutes for examples | Underperforms |
| Beyond 100M images | Gains flatten | Outperforms |

So the trade is clear: a ViT gives up a free head start in exchange for flexibility. Neither is universally better; Swin and the hybrids in Part 5 try to keep the benefits of both. Next we need to see how an image is actually made readable by a Transformer.

## Part 2: From pixels to a token sequence

A standard Transformer reads a one-dimensional sequence. An image is a two-dimensional grid. Patch embedding bridges the two, in four steps:

1. **Partition** the image into non-overlapping $16 \times 16$ patches.
2. **Embed:** flatten each patch into a vector and project it linearly to dimension $D$.
3. **Encode position:** add learnable position information.
4. **Attend globally:** self-attention relates all patch pairs at once, with no distance limit.

For our running photograph: $224 / 16 = 14$ patches along each side, so $N = 14 \times 14 = 196$ patches. Each is projected to $D$ (for example 768), giving 196 tokens.

![ViT pipeline from image patches to 197 tokens and class output](diagrams/02-vit-architecture.svg)

**The CLS token.** A Transformer has no built-in way to produce an image-level answer. ViT adds one learnable vector, the CLS token, in front of the patch tokens, so the sequence length becomes $N + 1 = 197$. Through attention the CLS token absorbs context from every patch, and only its final hidden state is sent to the classification head. The patch tokens do the work; the CLS token carries the answer.

**Position embeddings.** Self-attention is permutation-invariant: it treats the tokens as an unordered set, so on its own it cannot tell the top-left patch from the bottom-right one. Learnable one-dimensional position embeddings are added element-wise to every token, including the CLS token. Because they are learned rather than hand-crafted, the model discovers which spatial relationships matter.

**Inside the encoder.** Each block applies normalisation, multi-head attention and an MLP (multi-layer perceptron), with residual connections joining the stages. Convolution is removed entirely.

```mermaid
flowchart LR
A[Image 224x224] --> B[Patchify and flatten: 196 vectors]
B --> C[Linear projection: 196 tokens of dim D]
C --> D[Prepend CLS and add position: N+1 tokens]
D --> E[Transformer encoder]
E --> F[CLS output to MLP head]
F --> G[Class probabilities]
```

| Stage | Output | Why it is needed |
| --- | --- | --- |
| Patchify, flatten | 196 vectors | The encoder takes a sequence |
| Linear projection | 196 tokens of dimension $D$ | The embedding space the encoder expects |
| CLS and position | $N+1$ positioned tokens | An image-level summary; attention ignores order |
| Encoder and MLP head | Class probabilities | Standard blocks; only the CLS output is read |

Three of the four stages exist only to present an image to an unmodified encoder. The encoder now has 197 tokens in which every token may look at every other. That is powerful, but it is also where the first cost appears.

## Part 3: The cost of attention, and how to reduce it

**How patches communicate.** Each patch forms three vectors: a **query** (what it is looking for in other patches), a **key** (what it offers to be matched against) and a **value** (the information that actually gets aggregated). The flow is: compute similarity between queries and keys, apply softmax to turn the scores into weights, then take the weighted sum of values to get a context output.

**The bill.** Every token scores every other token, so the number of scores grows as $O(N^2)$ in the number of tokens $N$. The module states that doubling the resolution quadruples the compute. Our $224 \times 224$ photograph with $16 \times 16$ patches has only 196 tokens, which is cheap. But if every pixel of a $512 \times 512$ image is a token, there are $512^2 = 262{,}144$ tokens, and the attention matrix is too large for real-time inference. This limits deployment in medical imaging, satellite analysis and any task needing fine detail.

![Global, window and shifted-window attention cost](diagrams/03-attention-cost-and-windows.svg)

**Locality is worth borrowing back.** Neighbouring pixels share texture, colour and meaning, and humans understand scenes through directed glimpses rather than the whole field at once. Windowed attention copies this: attention is limited to local groups, which keeps spatial coherence without the runaway cost.

| Strategy | Complexity | What it gives up, and how it recovers |
| --- | --- | --- |
| Global attention | $O(N^2)$ | Nothing is lost; infeasible at high resolution |
| Window attention | Linear | Loses context across windows; merging window outputs restores some |
| Shifted windows (Swin) | Linear | Cyclic shifts on alternating layers rebuild cross-window links at no extra cost |
| Neighbourhood attention (NAT) | Linear | Each token attends to a fixed neighbourhood, so receptive field size stays constant |

Cutting the cost is half the problem. The other half is that a ViT with no spatial priors needs a great deal of data, which is the subject of the next part.

## Part 4: Training a ViT

A ViT has no convolutional prior, so it must learn spatial structure from scratch. That is why it is data-hungry. Building general visual representations needs extensive pre-training on datasets such as ImageNet-21K (14 million images) or JFT-300M. As parameters and data grow together, performance improves predictably.

- **Supervised pre-training** uses large labelled sets: high accuracy, high cost.
- **Self-supervised pre-training** uses masked autoencoding: reconstruct missing patches and learn features without labels.

![Training techniques grouped by the problem they solve](diagrams/04-training-vits.svg)

Two different problems appear, and they need different tools.

**Problem A: the data or compute bill is too high.**
- **Masked autoencoding:** mask up to 75% of the patches and reconstruct them. This forces the model to learn whole-image structure rather than texture shortcuts.
- **Knowledge distillation:** compress a high-capacity instructor (DeiT-III) into a small pupil (TinyViT), keeping accuracy at lower compute.
- **Resolution curriculum:** pre-train at $192 \times 192$, then fine-tune at $224 \times 224$. This cuts memory and speeds convergence.

**Problem B: a deep stack is unstable or overfits.**
- **Stochastic depth:** skip whole layers at random during training, so each layer must contribute on its own. It acts as a strong regulariser.
- **LayerScale:** learnable per-channel scaling that stabilises gradient flow in very deep ViTs (ViT-H, 32 or more layers).

| Problem | Symptom | Technique |
| --- | --- | --- |
| Short of data or compute | Underperforms a CNN | Masked autoencoding, distillation, resolution curriculum |
| Deep and unstable | Will not converge | Stochastic depth, LayerScale |

**Augmentation decides what gets learned.** ViTs are less sensitive to fine edges than CNNs, so augmentation steers them towards global shape rather than colour or texture cues. Colour jittering, blurring, grayscaling and solarisation break hue shortcuts. Random cropping with calibrated offsets keeps the subject while varying the viewpoint. Light augmentation suffices on large datasets; heavier policies such as MixUp help in smaller regimes and prevent overfitting.

With the costs and the remedies in view, we can compare ViTs with CNNs directly.

## Part 5: CNN or ViT, and the variants in between

![CNN versus ViT accuracy as pre-training data grows](diagrams/05-cnn-vs-vit-data-scale.svg)

A prior is a loan: it helps now and costs flexibility later. CNNs use locality and translation equivariance, with shared kernel weights that find features regardless of position and learn edges, textures and patterns hierarchically. ViTs learn all spatial correlations from patch tokens and multi-head attention, and with more data and compute their performance scales almost linearly.

| Criterion | CNN | ViT |
| --- | --- | --- |
| Small data | Wins | Struggles |
| Large data (ImageNet-21K, JFT-300M) | Gains flatten | Scales and surpasses |
| Data efficiency | Wins | Needs massive pre-training |
| Robustness (noise, shift, corruption) | Relies on its priors | More robust |

**Hybrids** (CvT, CoAtNet, EfficientViT) put convolution early, to produce rich local feature maps, and attention late, to reason globally over them. They close the gap across data regimes and are state of the art on many benchmarks.

**Variants of the original ViT.** The original ViT ($16 \times 16$ patches, global attention) has two constraints: it needs a JFT-300M-scale dataset, and its $O(N^2)$ attention is prohibitive at high resolution. Each constraint has a descendant.

![ViT, DeiT and Swin with hierarchical patch merging](diagrams/06-vit-variants.svg)

- **DeiT** answers the data constraint. It adds a distillation token so a transformer student absorbs inductive bias from a pre-trained CNN teacher through soft labels. It reaches state-of-the-art results on ImageNet-1k trained from scratch, with no massive pre-training.
- **Swin** answers the cost constraint. It builds a feature pyramid over four stages, like a CNN backbone. Patch merging concatenates and projects adjacent patches, halving spatial resolution while doubling semantic richness. Window attention gives linear cost, and shifting the windows by half a stride on alternating layers gives cross-window context at no extra cost. After several layers each token indirectly sees the whole image.

| Variant | Constraint it answers | Mechanism | Use when |
| --- | --- | --- | --- |
| ViT | None; the baseline | Global attention over flat tokens | Very large data, classification |
| DeiT | Data appetite | Distillation token, CNN teacher | Limited data, no JFT-scale pre-training |
| Swin | Quadratic cost | Hierarchy, patch merging, shifted windows | High resolution; detection and segmentation |

DeiT changes what enters the sequence; Swin changes which tokens may attend to which. Neither changes the encoder block.

## Part 6: Where the global view pays off

![Medical, remote sensing and video inputs feeding one encoder](diagrams/07-vit-applications.svg)

Because ViTs turn pixels into tokens, the encoder can be borrowed intact from NLP. The only real design choice is what counts as one token.

| Domain | What convolution misses | What the adaptation changed |
| --- | --- | --- |
| Medical imaging | Pathologies spanning distant tissue regions | Nothing structural: each patch is a diagnostic token for pixel-level segmentation; ViTs outperform local CNNs at organ boundary delineation |
| Remote sensing | Consistency across a huge, varied span with several spectral bands | Nothing structural: global attention keeps classification uniform (land cover: forest, urban, water, agriculture; disaster assessment: flood, wildfire) |
| Video | An action that only exists across frames | ViViT adds temporal attention over 3-D tubelets that encode space and time together |

In none of the three did the encoder change. Hybrids and efficient scaling (Swin, DeiT) are what carry these from demonstration to deployment.

## How the pieces connect

```mermaid
flowchart LR
A[Drop convolution priors] --> B[Need huge data]
A --> C[Quadratic attention cost]
B --> D[Pre-training, distillation, DeiT]
C --> E[Windows, shifts, Swin]
D --> F[Hybrids and applications]
E --> F
```

One decision, declining the convolutional priors, creates both problems. DeiT and the training recipe answer the first; windowed attention and Swin answer the second; the applications show the payoff.

## Common mistakes
- Saying "no inductive bias" is simply better. It only helps when there is enough data to learn what a CNN gets for free.
- Counting 196 tokens at the encoder. It is 197: the CLS token is added, and position embeddings go onto it too.
- Using stochastic depth or LayerScale to cut the data bill. They stabilise and regularise; they do not reduce data or compute needs.
- Claiming "ViT beats CNN" without a data regime. The comparison reverses with scale.
- Mixing up DeiT and Swin: DeiT is the data fix, Swin is the cost fix.
- Reading $N$ in $O(N^2)$ as image side length. It is the token count.

## Quick recall
**Q:** How many tokens reach the encoder for a $224^2$ image with $16 \times 16$ patches? **A:** 197 (196 patches plus the CLS token).
**Q:** Why add position embeddings? **A:** Self-attention is permutation-invariant and cannot tell patch positions apart.
**Q:** What happens to attention cost when resolution doubles? **A:** It quadruples, since cost is $O(N^2)$ in tokens.
**Q:** What does window attention give up and how does Swin recover it? **A:** Cross-window context; shifting windows by half a stride on alternating layers.
**Q:** CNN or ViT on small data? **A:** CNN, because its priors substitute for examples.
**Q:** Masked autoencoding vs distillation? **A:** Masking hides up to 75% of patches and reconstructs them (self-supervised); distillation compresses a teacher into a pupil.
**Q:** Which constraint does DeiT answer, and which does Swin? **A:** DeiT the data appetite; Swin the quadratic attention cost.
**Q:** What changed in ViT adaptations to medical, satellite and video work? **A:** What counts as a token, not the encoder.

## One-line summary
ViTs decline the convolutional priors and pay in data and compute; pre-training, distillation and windowed attention repay that cost, and the global view earns its keep where context spans a scan, a continent or time.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**ViT Pipeline — `P-A-T-C-H`**
- **P**atchify & flatten ($224 \times 224 \to 196$ patches of $16 \times 16$)
- **A**dd linear projection to embedding dimension $D$
- **T**ack on `[CLS]` token + 1-D Position embeddings ($N + 1 = 197$ tokens)
- **C**onnect through Transformer Encoder (norm, multi-head attention, MLP, residuals)
- **H**ead (MLP) reads `[CLS]` only $\to$ Class probabilities

**ViT vs. CNN — `S-C-A-L-E`**
- **S**mall data $\to$ CNN wins (built-in locality & translation invariance)
- **C**NN = local kernel widened by stacking; ViT = global attention from layer 1
- **A**ttention costs $O(N^2)$ (double resolution $\implies 4\times$ compute)
- **L**arge data ($>100\text{M}$ images) $\to$ ViT surpasses CNN
- **E**arly conv + late attention = Hybrids (CvT, CoAtNet) bridge both regimes

### Catchy Acronyms & Visual Hooks

| What to Remember | Acronym / Hook | Breakdown |
| --- | --- | --- |
| **Cut data & compute bill** | **M-K-R** | **M**asked autoencoding (75% masked), **K**nowledge distillation, **R**esolution curriculum ($192^2 \to 224^2$) |
| **Stabilise deep ViTs (32+ layers)** | **S-L** | **S**tochastic depth (skip layers), **L**ayerScale (per-channel scaling) |
| **DeiT** vs. **Swin** | **D**ata vs. **S**peed | **DeiT** = **D**istillation token (fixes data appetite); **Swin** = **S**hifted windows + hierarchy (fixes $O(N^2)$ cost) |
| **ViT in new domains** | **Same Reader, New Tokens** | Medical (organ patches), Satellite (spectral patches), Video/ViViT (3-D **tubelets**) — encoder never changes |

**Quick Memory Rules:**
- **197, not 196:** Position embeddings are added to **every** token, including `[CLS]`.
- **DeiT** changes *what enters* the sequence; **Swin** changes *who attends to whom*; neither touches the encoder block.
