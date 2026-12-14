# Week 7: Vision Transformers (ViTs)

## What you will learn
- Why a Transformer encoder can replace convolution, and what an image gives up when it is cut into patches.
- The full ViT pipeline: patch embedding, CLS token, position embeddings, encoder, MLP head.
- Why global attention costs $O(N^2)$ and how window, shifted-window and neighbourhood attention fix it.
- How to train a ViT without a JFT-scale dataset (pre-training, distillation, augmentation, regularisation).
- When to pick a CNN, ViT, DeiT, Swin or a hybrid, and how ViTs are adapted to medical, satellite and video tasks.

## From CNNs to Vision Transformers

![CNN local kernel versus ViT global attention over patches](diagrams/01-cnn-vs-vit.svg)

**Simple idea:** A CNN looks at a picture through a small sliding window, so it only sees nearby pixels at first. A ViT chops the picture into tiles and lets every tile talk to every other tile straight away.

**Analogy:** A CNN is a person reading a map through a magnifying glass and moving it around. A ViT lays all the map tiles on a table and looks at them all at once.

- What a convolution gives for free:
  - Sliding kernels detect local patterns (edges, textures) anywhere in the image.
  - Inductive bias: locality and translation invariance are built in, so CNNs are efficient on small datasets.
  - Pooling downsamples to cut compute while keeping dominant activations.
- Why the field moved anyway:
  - Limited receptive field: small fixed kernels need many stacked layers to reach long-range context.
  - NLP catalyst: Transformers showed global self-attention learns richer relationships.
  - Scaling: trained on more than 100M images, ViTs consistently beat CNNs.
- Patches become tokens in four steps: partition, embed, encode position, attend globally.

| Property | CNN | ViT |
| --- | --- | --- |
| Spatial prior | Locality, translation invariance built in | None; learned from data |
| Receptive field | Small, fixed; widened by stacking | Global from layer 1 |
| Small datasets | Efficient (prior substitutes for examples) | Underperforms |
| Beyond 100M images | Gains flatten | Outperforms |

**Gotcha:** "No inductive bias" is not simply better. It is a strength only when you have enough data to learn what a CNN gets for free.

## ViT architecture

![ViT pipeline from image patches to 197 tokens and class output](diagrams/02-vit-architecture.svg)

**Simple idea:** A Transformer reads a list of items, but a picture is a grid. So cut the grid into squares, flatten each square into a list of numbers, and feed that list in. Add a special "summary" item and a note of where each square came from.

**Analogy:** Cut a photo into jigsaw pieces, number each piece's position on its back, and add one blank "reporter" piece that asks every other piece what it sees and writes the final answer.

- Patch embedding: a $224 \times 224$ image with $16 \times 16$ patches gives $N = 196$ patches. Each is flattened and linearly projected to dimension $D$ (for example 768).
- CLS token: a single learnable vector prepended to the sequence, so length becomes $N+1 = 197$. Through attention it absorbs global context; only its final hidden state goes to the classification head.
- Position embeddings: learnable 1-D vectors added element-wise to every token (patches and CLS). Needed because self-attention is permutation-invariant (treats tokens as an unordered set).
- Each encoder block: normalisation, multi-head attention, MLP, with residual connections. Convolution is removed entirely.

```mermaid
flowchart LR
A[Image 224x224] --> B[Patchify and flatten: 196 vectors]
B --> C[Linear projection: 196 tokens of dim D]
C --> D[Prepend CLS and add position: N+1 tokens]
D --> E[Transformer encoder]
E --> F[CLS output to MLP head]
F --> G[Class probabilities]
```

| Stage | Output | Why |
| --- | --- | --- |
| Patchify, flatten | 196 vectors | Encoder takes a sequence |
| Linear projection | 196 tokens of dim $D$ | Embedding space the encoder expects |
| CLS + position | $N+1$ positioned tokens | Image-level summary; attention ignores order |
| Encoder + MLP head | Class probabilities | Standard blocks; read CLS only |

**Gotcha:** The encoder sees 197 tokens, not 196. Position embeddings are added to the CLS token too.

## Self-attention for images

![Global, window and shifted-window attention cost](diagrams/03-attention-cost-and-windows.svg)

**Simple idea:** Each patch asks "who is relevant to me?", scores every other patch, and then mixes their information according to those scores. The catch is that the number of scores grows with the square of the number of patches.

**Analogy:** In a room of $N$ people where everyone must have a one-to-one chat with everyone else, the number of chats explodes as the room grows.

- Query: what this patch is looking for. Key: what it offers to match. Value: the information actually aggregated.
- Flow: similarity, softmax, weighted sum of values, context output.
- Cost is $O(N^2)$ in tokens $N$; doubling resolution quadruples compute. A $512 \times 512$ image gives $262{,}144$ tokens, making real-time inference impractical.
- Locality is a prior worth borrowing back: adjacent pixels share texture and meaning, and humans understand scenes through directed glimpses.

| Strategy | Complexity | Trade-off |
| --- | --- | --- |
| Global attention | $O(N^2)$ | Nothing lost; infeasible at high resolution |
| Window attention | Linear | Loses cross-window context |
| Shifted windows (Swin) | Linear | Cyclic shifts on alternating layers restore cross-window links at no extra cost |
| Neighbourhood (NAT) | Linear | Each token attends a fixed neighbourhood; receptive field size constant |

**Gotcha:** The quadratic term is in the token count $N$. For the exam, use the module's statement: doubling resolution quadruples compute.

## Training ViTs

![Training techniques grouped by the problem they solve](diagrams/04-training-vits.svg)

**Simple idea:** A ViT starts knowing nothing about space, so it must see a huge number of pictures to learn what a CNN is born knowing. The training recipe is a set of tricks to make that cheaper and more stable.

**Analogy:** A CNN is a student handed a textbook on how pictures work. A ViT is a student who must work it all out from thousands of examples, so you give it a tutor (distillation), puzzles (masking) and exercises that stop it cheating (augmentation).

- Data appetite: pre-train on ImageNet-21K (14M images) or JFT-300M. Performance improves predictably as parameters and data grow together.
- Supervised pre-training: high accuracy, high cost. Self-supervised: masked autoencoding.
- Three strategies that cut the bill:
  - Masked autoencoding: mask up to 75% of patches and reconstruct them; forces whole-structure learning, not texture shortcuts.
  - Knowledge distillation: compress an instructor (DeiT-III) into a pupil (TinyViT) with accuracy kept at lower compute.
  - Resolution curriculum: pre-train at $192^2$, fine-tune at $224^2$; less memory, faster convergence.
- Regularise and stabilise (a different problem from data cost):
  - Stochastic depth: skip whole layers at random so each contributes separately.
  - LayerScale: learnable per-channel scaling that stabilises gradients at 32 or more layers (ViT-H).
- Augmentation: colour jittering, blurring, grayscaling and solarisation break hue shortcuts and push towards global shape. Random cropping with calibrated offsets keeps the subject. Light augmentation suffices on large data; heavier policies such as MixUp help smaller regimes.

| Problem | Symptom | Technique |
| --- | --- | --- |
| Short of data or compute | Underperforms a CNN | Masked autoencoding, distillation, resolution curriculum |
| Deep and unstable | Will not converge | Stochastic depth, LayerScale |

**Gotcha:** Do not reach for the wrong column: stochastic depth and LayerScale do not reduce the data or compute bill.

## CNNs against ViTs

![CNN versus ViT accuracy as pre-training data grows](diagrams/05-cnn-vs-vit-data-scale.svg)

**Simple idea:** A CNN starts with good guesses about pictures, which helps when examples are few. A ViT starts with no guesses, which hurts when examples are few but frees it when they are many.

**Analogy:** A prior is a loan: it gives you a head start now, and the interest is lost flexibility later.

- CNN: locality and translation equivariance; shared kernel weights find features regardless of position; hierarchical edges, textures, patterns.
- ViT: patch tokens plus multi-head self-attention learn all spatial correlations; with more data and compute performance scales almost linearly.

| Criterion | CNN | ViT |
| --- | --- | --- |
| Small data | Wins | Struggles |
| Large data (ImageNet-21K, JFT-300M) | Gains flatten | Scales and surpasses |
| Data efficiency | Wins | Needs massive pre-training |
| Robustness (noise, shift, corruption) | Relies on priors | More robust |

- Hybrids (CvT, CoAtNet, EfficientViT): convolution early for local feature maps, attention late for global reasoning. They close the gap across data regimes.

**Gotcha:** The comparison reverses with scale; "ViT beats CNN" is only true in the large-data regime.

## ViT variants

![ViT, DeiT and Swin with hierarchical patch merging](diagrams/06-vit-variants.svg)

**Simple idea:** The original ViT has two weaknesses: it needs huge data and its attention is too costly at high resolution. DeiT fixes the first; Swin fixes the second. Neither changes the encoder block.

**Analogy:** DeiT is a student with a tutor who passes on shortcuts. Swin reads a big wall poster section by section, shifting its frame so the seams are covered.

- ViT: $16 \times 16$ patches, global attention; needs JFT-300M; $O(N^2)$ cost.
- DeiT: a distillation token lets the transformer student absorb inductive bias from a pre-trained CNN teacher via soft labels; state of the art on ImageNet-1k trained from scratch, no massive pre-training.
- Swin:
  - Hierarchical feature maps over four stages (a feature pyramid, like a CNN backbone).
  - Patch merging: concatenate and project adjacent patches, halving spatial resolution while doubling semantic richness.
  - Local window attention: linear cost.
  - Shifted windows: alternate layers shift the partition by half a stride, giving cross-window context for free; after several layers each token indirectly sees the whole image.

| Variant | Answers | Mechanism | Use when |
| --- | --- | --- | --- |
| ViT | Baseline | Global attention over flat tokens | Very large data, classification |
| DeiT | Data appetite | Distillation token, CNN teacher | Limited data, no JFT-scale pre-training |
| Swin | Quadratic cost | Hierarchy, patch merging, shifted windows | High resolution; detection, segmentation |

**Gotcha:** DeiT changes what enters the sequence; Swin changes which tokens may attend to which. Neither touches the block itself.

## Applications of ViTs

![Medical, remote sensing and video inputs feeding one encoder](diagrams/07-vit-applications.svg)

**Simple idea:** Turn anything into a sequence of tokens and the same Transformer works. The only real design choice is what counts as one token.

**Analogy:** Same reader, different pages: a patch of tissue, a square kilometre of terrain, or a short clip of frames.

- Medical imaging: pathologies span distant regions; each patch is a diagnostic token for pixel-level segmentation; ViTs beat localised CNNs at organ boundary delineation.
- Remote sensing: huge extent, multiple spectral bands, heterogeneous terrain. Land cover classification (forest, urban, water, agriculture) and disaster assessment (flood, wildfire); global attention keeps classification uniform.
- Video (ViViT): temporal attention over 3-D tubelets that encode space and time together.

**Gotcha:** In none of these did the encoder change; only the tokenisation did.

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
