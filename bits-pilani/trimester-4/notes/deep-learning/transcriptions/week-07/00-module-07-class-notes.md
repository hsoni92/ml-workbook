# Module 7: Vision Transformers (ViTs)

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Seven topics in three parts, following the module's four lessons. Each part assumes the one before it.
- **Part A.** The architecture · Lesson 1
  - **1.** From CNNs to vision transformers: what a convolution assumes, and what it costs
  - **2.** ViT architecture: patch embedding, the class token and position
- **Part B.** Attention and training · Lesson 2
  - **3.** Self-attention for images: the mechanism, the bottleneck and the windows
  - **4.** Training ViTs: the data appetite, and the recipe that answers it
- **Part C.** Variants, comparison and applications · Lessons 3 and 4
  - **5.** CNNs against ViTs: inductive bias, dataset scale and the hybrids
  - **6.** ViT variants: the original, the distilled and the hierarchical
  - **7.** Applications of ViTs: tissue, terrain and time

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
Module 6 took one architecture apart and asked which pieces a language job needs. This module takes the same
encoder and hands it something it was never built for. An image is cut into non-overlapping sixteen-by-sixteen
patches, each patch is flattened and projected into a token, and the sequence that comes out is fed to a
Transformer encoder with no modification at all.
What follows is the consequence of one refusal. A convolution supplies spatial locality and translation equivariance
for free; the Vision Transformer declines them, and pays twice. It pays at training, where a model with no spatial
priors has to learn them from an enormous corpus, and it pays at inference, where attention across every pair of
patches grows as the square of the resolution. Pre-training, distillation and a careful augmentation recipe answer
the first. Windowed, shifted and neighbourhood attention answer the second. The module closes where the global
view is actually earning its keep: tissue that spans a scan, terrain that spans a continent, and actions that only
exist across time.

### Learning objectives
By the end of this module, you will be able to:
1. Explain why fixed-receptive-field convolutions fall short for long-range dependencies, and what an image gives up when it is cut into patches instead.
2. Trace the full ViT pipeline from pixels to class prediction, including patch embedding, the learnable class token and one-dimensional position embeddings.
3. Account for the quadratic cost of global attention on images, and what windowed, shifted and neighbourhood attention each do about it.
4. Select a pre-training, augmentation and regularisation strategy that makes a ViT trainable without a JFT-scale corpus.
5. Choose between a CNN, a pure ViT, a distilled variant and a hierarchical one for a stated dataset size and vision task.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Sliding kernels, the limited receptive field, patches as tokens | 1 · The architecture | LO 1 |
| 2 | Patch embedding, the class token, position embeddings, the pipeline | 1 · The architecture | LO 2 |
| 3 | Query, key and value for patches, the quadratic bottleneck, windowing | 2 · Attention and training | LO 3 |
| 4 | The data appetite, pre-training strategies, augmentation, regularisation | 2 · Attention and training | LO 4 |
| 5 | Inductive bias as a trade, the two data regimes, hybrid architectures | 3 · Variants and comparison | LO 5 |
| 6 | ViT, DeiT and Swin, the distillation token, the shifted window | 3 · Variants and comparison | LO 5 |
| 7 | Medical imaging, remote sensing, video, and what each adaptation changed | 4 · Applications | LO 5 |

## From CNNs to Vision Transformers

### Part A: Lesson 1
*Topic 1 of 7 · Serves learning objective 1*

### What a convolution gives you for free
The CNN era rests on three properties. Sliding kernels: small filters scan the whole image, detecting local patterns
such as edges, textures and gradients. Inductive bias: spatial locality and translation invariance are baked into the
architecture, which makes CNNs highly efficient on small datasets. And pooling: downsampling spatial resolution
reduces computation while preserving the dominant activations.
None of that has to be learned. A convolution already knows that a cat's ear looks the same in the centre of the
frame as in the corner, and that is knowledge the data never supplies.

### Three reasons the field moved anyway
The limited receptive field came first: CNN kernels are spatially small and fixed, so capturing long-range
dependencies means stacking many layers, which is expensive and still imperfect. The NLP catalyst came second,
Transformers having shown that global self-attention learns richer relationships than local convolution. The scaling
advantage settled it: trained on more than one hundred million images, Vision Transformers consistently outperform
CNNs, and their lack of hard-coded spatial priors becomes a strength at that scale.
> *WHAT EACH ARCHITECTURE ASSUMES, AND WHAT THAT ASSUMPTION COSTS*
Property                        Convolutional network                               Vision Transformer
Spatial prior                   Locality and translation invariance, built in       None. Every spatial relationship is learned
from data
Receptive field                 Small and fixed, widened only by stacking           Global from the first layer, with no distance
layers                                              limit
Small datasets                  Highly efficient, because the prior                 Underperforms, with nothing to fall back on
substitutes for examples
Past 100M images                Gains flatten                                       Consistently outperforms, because the prior
is no longer needed
A two-twenty-four square image at patch size sixteen gives 196 patches, each flattened, projected, and given a learnable position
encoding before any attention runs
*Figure 1.1 The convolutional priors a Vision Transformer declines, and the dataset size at which declining them starts to pay.*

### Patches become tokens, in four steps
Partition: divide the image into a grid of non-overlapping sixteen-by-sixteen pixel patches, which gives one hundred
and ninety-six patches for a two-twenty-four square image. Embed: flatten each patch into a one-dimensional vector
and project it linearly into a fixed-dimension embedding space. Encode position: add learnable positional
encodings so the model knows where each patch came from. Attend globally: self-attention computes
relationships between all patch pairs simultaneously, with no distance limit.

### Neither approach is universally superior
The Swin Transformer exemplifies the hybrid era, using local windowed attention and hierarchical feature maps to
replicate CNN efficiency while keeping the flexible global modelling power of Transformers. The field is moving
towards architectures that adapt their receptive field dynamically, neither purely local nor globally uniform.

## Vit Architecture

### 2       ViT Architecture
*Topic 2 of 7 · Serves Learning Objective 2*

### From pixels to patches
The core challenge is that a standard Transformer operates on one-dimensional sequences while an image is a two-
dimensional grid. Patch embedding bridges the gap. The flow runs from the input image through patchify and
flatten to a linear projection: a two-twenty-four square image at patch size sixteen produces N equals one hundred
and ninety-six patches, and each patch vector is linearly projected to an embedding dimension D, for example
seven hundred and sixty-eight. That is the token sequence the encoder receives.

### The global representative
A standard Transformer has no built-in mechanism for producing an image-level summary. ViT solves it with a single
learnable vector, the CLS token, prepended to the sequence before the patch embeddings, which makes the total
length N plus one. Through self-attention the CLS token learns to attend across all patch tokens and absorb global
context, and its final hidden state is what reaches the classification head. The patch tokens do the work; the CLS
token carries the answer.
THE PIPELINE, STAGE BY STAGE
Stage                              What it produces                        Why it has to happen here
Patchify and flatten               196 vectors from a 224 square           A Transformer takes a sequence; an image is a
image                                   grid
Linear projection                  196 tokens of dimension D, for          Puts every patch into the embedding space the
example 768                             encoder expects
Prepend CLS, add position          N plus 1 tokens, each positioned        Nothing else gives an image-level summary, and
attention is permutation-invariant
Encoder, then MLP head             Class probabilities                     Standard blocks throughout. Only the CLS output is
read
Three of the four stages exist only to present an image to an unmodified encoder which is the whole contribution
*Figure 2.1 Each stage of the ViT pipeline, what it produces, and why it cannot be moved or skipped.*

### Preserving space
Self-attention is permutation-invariant: it treats all tokens as an unordered set. Without positional information the
model cannot distinguish patch one at the top left from patch one hundred and ninety-six at the bottom right.
Learnable one-dimensional position embeddings are added element-wise to every token in the sequence, patches
and CLS alike, injecting spatial structure before the encoder sees anything. They are learned during training rather
than hand-crafted, so the model discovers which spatial relationships matter for the task.

### The complete pipeline
The image is split into patches; the flattened patches pass through the linear projection; patch plus position
embeddings, with the extra learnable class embedding, form the token sequence; the Transformer encoder
processes all tokens; and the MLP head maps the CLS output to class probabilities. Inside each encoder block the
embedded patches flow through normalisation, multi-head attention and an MLP, with residual connections joining
each stage. Convolution is replaced entirely, and what replaces it is a clean, scalable architecture.

## Self-Attention for Images

### Part B: Lesson 2
*Topic 3 of 7 · Serves learning objective 3*

### How patches communicate
Self-attention lets every image patch interact dynamically with every other patch, treating pixels as tokens much as
words are treated in a sentence. The query is what this patch is looking for in others; the key is what this patch
offers to match queries against; and the value is the actual information extracted and aggregated. The attention flow
runs from computing similarity, through applying softmax and weighting values, to the output context.

### The bill arrives immediately
Cost grows as order N squared, where N is the number of image tokens, so doubling the resolution quadruples
the compute. A five-twelve square image creates two hundred and sixty-two thousand one hundred and forty-four
tokens, generating attention matrices too large for real-time inference. The practical consequence is a limit on
deployment in medical imaging, satellite analysis and any domain that needs fine-grained detail.
> *THREE WAYS TO SPEND THE ATTENTION BUDGET*
Strategy                        Complexity                What it gives up, and what it recovers
Global attention                Order N squared           Gives up nothing, and becomes infeasible at high resolution
Window attention                Linear                    Gives up cross-window context; merging outputs restores some of
it
Shifted windows (Swin)          Linear                    Cyclic shifts on alternating layers rebuild cross-window
connections at no extra cost
Neighbourhood (NAT)             Linear                    Each token attends to a fixed neighbourhood, so receptive field
size stays constant
A five-twelve square image creates 262,144 tokens, and the attention matrix over them is what makes real-time inference impossible
without one of the rows above
*Figure 3.1 What each attention strategy costs, and what the cheaper ones have to do to recover the context they gave up.*

### Locality is a prior worth borrowing back
Images have inherent local structure: adjacent pixels share texture, colour and semantic content, and that regularity
is itself a powerful inductive bias. Humans build scene understanding through directed glimpses rather than taking in
the whole field at once, and windowed attention replicates that foveal pattern, maintaining spatial coherence without
the runaway compute cost.

### Windows, shifts and neighbourhoods
Restricting self-attention to fixed local windows reduces quadratic complexity to linear. Each window computes
attention over its own patch set independently, and merging the outputs restores global spatial context while
keeping memory and compute tractable at high resolution. Two refinements go further. Shifted windows, as in
Swin, apply cyclic boundary shifts that create cross-window connections every other layer, giving global context
without full attention. Neighbourhood attention, as in NAT, has each token attend to a fixed neighbourhood,
preserving locality and keeping receptive field size constant.

## Training ViTs

### 4       Training ViTs
*Topic 4 of 7 · Serves Learning Objective 4*

### Why bigger is better here
ViTs have to learn spatial structure from scratch in the absence of convolutional priors, which is the whole reason
they are data-hungry. Building generic, transferable visual representations requires extensive pre-training on
datasets such as ImageNet-21K, with fourteen million pictures, or JFT-300M. As model parameters and data
volume increase together, performance improves predictably. Supervised pre-training with large label sets brings
high accuracy at high cost; self-supervised pre-training uses masked autoencoding to reconstruct missing patches
and learn robust features without annotations.

### Three strategies that cut the bill
Masked autoencoding randomly masks up to seventy-five per cent of the patches, which forces the model to learn
whole visual structure rather than texture shortcuts. Knowledge distillation compresses high-capacity instructor
models such as DeiT-III into effective pupils such as TinyViT, preserving accuracy at lower compute. And the
resolution curriculum, pre-training at one-ninety-two squared before fine-tuning at two-twenty-four squared,
meaningfully cuts memory use and accelerates convergence.
> *TWO DIFFERENT PROBLEMS, AND THE TECHNIQUES THAT ADDRESS EACH*
Reduces the data or compute bill              Regularises, or stabilises a deep stack

### Masked autoencoding                           Stochastic depth
Up to 75 per cent of patches masked.          Whole layers skipped at random, so each must contribute separately
Self-supervised, so no annotations
needed

### Knowledge distillation                        LayerScale
DeiT-III into TinyViT. Accuracy               Learnable per-channel scaling. Stabilises gradient flow at 32 or more layers
preserved at lower compute
Resolution curriculum                         Colour jittering and solarisation
Pre-train at 192 squared, fine-tune at        Breaks hue shortcuts, pushing the model towards global shape
224 squared
The symptoms differ a ViT short of data underperforms a CNN outright; a ViT that is deep but unstable will not converge at all
*Figure 4.1 The training recipe split by the problem each technique solves, because reaching for the wrong column is a common way to lose a*
week.

### Augmentation decides what gets learned
ViTs are inherently less sensitive to fine-grained edges than CNNs, and strategic augmentation corrects that by
pushing the model towards global shape reasoning rather than superficial colour or texture cues. Colour jittering,
blurring, grayscaling and solarisation break local colour correlations and prevent shortcut learning on hue alone.
Random cropping with carefully calibrated offsets retains subject integrity while exposing the model to diverse
viewpoints. On large datasets light augmentation suffices; heavier policies such as MixUp benefit smaller regimes
and prevent overfitting.

### Keeping a deep stack trainable
Stochastic depth skips whole Transformer layers at random during training, which requires separate contributions
from each layer and acts as a potent regulariser. LayerScale applies learnable per-channel scaling weights that
stabilise gradient flow in very deep ViTs, for example ViT-H at thirty-two or more layers. The full training flow steps
from dataset through augmentation and tokenisation to the Transformer and pre-training.

## CNNs Against ViTs

### Part C: Lessons 3 and 4
*Topic 5 of 7 · Serves learning objective 5*

### The power of a prior
Spatial locality and translation equivariance are two strong presumptions that convolutional networks incorporate
explicitly into their architecture. Because of those priors the network does not need to learn from scratch that a cat's
ear appears the same whether it sits in the centre of the image or the top left. Filters learn edges, textures and
patterns hierarchically by working on small receptive fields, and shared kernel weights guarantee that features are
discovered regardless of position, which is exactly what helps on tiny datasets.

### The ViT paradigm
Vision Transformers eliminate those manually constructed spatial priors completely. By slicing an image into fixed-
size patch tokens they allow multi-head self-attention to learn all spatial correlations from the data instead. Every
patch can attend to every other patch globally, with no locality assumption, and with more data and compute
performance scales almost linearly.
> *THE SAME COMPARISON, READ AT TWO DATASET SIZES*
Criterion                          Convolutional network                       Vision Transformer
Small data                         Wins. Strong priors substitute for          Struggles. Nothing is supplied in advance
examples
Large data                         Gains flatten                               Scales better and surpasses the CNN
Data efficiency                    Wins, for the same reason                   Requires massive pre-training
Robustness                         Relies on its priors                        More robust to noise, shift and corruption
A prior is knowledge you did not have to learn and cannot revise which is why CvT, CoAtNet and EfficientViT put convolution early
and attention late rather than choosing a side
*Figure 5.1 The two families compared on four criteria, and why the hybrid stack is the answer to a comparison that reverses with scale.*

### Scale is the key variable
In the small data regime CNNs predominate, because strong inductive priors make up for the small number of
training examples. In the large data regime, pre-trained on datasets such as ImageNet-21K or JFT-300M, ViTs
outperform CNNs. And on robustness, ViTs show better generalisation against noise, distribution shifts and picture
corruptions.

### Why the hybrids lead
On smaller datasets ViTs have trouble with data efficiency. Hybrid models give the model a solid spatial base by
introducing convolutional locality into the early stages of a transformer before global attention is applied: CNN layers
provide rich local feature maps, and transformer blocks then reason globally over those representations. CvT,
CoAtNet and EfficientViT represent the current state of the art on many benchmarks, and the reason is that they
eliminate the performance gap across regimes rather than winning in one.

## Vit Variants

### 6         ViT Variants
*Topic 6 of 7 · Serves Learning Objective 5*

### The original, and its two constraints
ViT views a picture as a series of sixteen-by-sixteen pixel patches, each flattened into a token and fed into a
conventional Transformer encoder, much like words in a phrase, with every patch attending to every other across
the full image. Two constraints follow. It requires massive pre-training datasets such as JFT-300M to generalise
well, and its order N squared attention cost makes high-resolution inputs computationally prohibitive.

### DeiT answers the data constraint
ViT's data appetite is the main obstacle, and DeiT removes the need for a JFT-scale dataset by offering a
distillation token that lets a transformer student absorb inductive biases from a pre-trained CNN instructor. The
problem is that ViT needs millions of labelled images to generalise; the solution is a CNN teacher guiding the
transformer through soft label distillation; and the outcome is state of the art on ImageNet-1k trained from scratch,
with no massive pre-training.
WHICH VARIANT, AND WHEN
Variant             The constraint it answers                The mechanism                       Reach for it when
ViT                 Neither. It is the baseline both         Global attention over flat          Very large datasets are
others react to                          patch tokens                        available and classification is
the task
DeiT                The data appetite                        A distillation token, with a        Data is limited and JFT-scale
CNN teacher giving soft             pre-training is not possible
labels
Swin                The quadratic attention cost             Hierarchical stages, patch          Inputs are high resolution, or
merging, shifted local              the task is detection or
windows                             segmentation
Both descendants kept the encoder DeiT changed what goes into the sequence, Swin changed which tokens may attend to which, and
neither touched the block itself
*Figure 6.1 The two constraints on the original ViT, the descendant that answers each, and the task that should send you to it.*

### Swin answers the resolution constraint
Unlike ViT's single-scale global view, Swin builds a feature pyramid, processing visual information at progressively
coarser resolutions much as a CNN backbone does. Hierarchical feature maps across four stages produce the
multi-scale representations that dense prediction tasks need. Patch merging concatenates and projects adjacent
patches at each stage, doubling semantic richness while halving spatial resolution. And local window attention
confines self-attention to non-overlapping windows, breaking the quadratic bottleneck.

### From order N squared to order N
Standard global attention scales quadratically with resolution, a crippling cost for dense tasks. Swin's windowed
approach solves it in three moves. Local self-attention has each token attend only within its fixed-size window,
reducing computation to linear scale. Shifted windows have alternating layers shift the partition by half a stride,
enabling cross-window context at zero extra cost. And after multiple layers every token indirectly attends to the
entire image, giving a global receptive field without global expense.

## Applications of ViTs

### 7       Applications of ViTs
*Topic 7 of 7 · Serves Learning Objective 5*

### The architecture, borrowed intact
By transforming image pixels into flat token sequences, ViTs take the Transformer encoder directly from NLP and
modify it to handle two-dimensional spatial data. Multi-head self-attention enables each patch to attend to every
other patch concurrently, capturing long-range structure from the very first layer, in contrast to CNNs that process
local neighbourhoods. The flow runs from raw pixels divided into a grid, through patch embedding and positional
encoding, to a classification head that predicts the label.

### Medical imaging
CNNs excel locally, but subtle pathologies often span distant tissue regions, and ViTs capture the long-range
dependencies convolution misses. Each image patch becomes a diagnostic token for pixel-level segmentation; self-
attention links anatomically related regions across the full scan; and ViTs outperform localised CNNs in organ
boundary delineation tasks.
THREE DOMAINS, ONE ENCODER
Domain                       What a convolution misses there                What the adaptation changed
Medical imaging              Pathologies spanning distant tissue            Nothing structural. Each patch doubles as a
regions in one scan                            diagnostic token for pixel-level segmentation
Remote sensing               Consistency across an enormous,                Nothing structural. Global attention keeps
heterogeneous span                             classification uniform across the tile
Video                        An action that only exists across              ViViT adds temporal attention over three-
frames                                         dimensional tubelets
Deciding what counts as a token is the whole adaptation a patch of tissue, a square kilometre of terrain, or a tubelet spanning several
frames
*Figure 7.1 What each domain needed that convolution could not supply, and how little of the architecture had to change to supply it.*

### Remote sensing, and video
Satellite imagery presents enormous spatial extent, multiple spectral bands and the need for consistent reasoning
across heterogeneous terrain. Land cover classification distinguishes forest, urban, water and agricultural zones
at scale, disaster assessment rapidly maps flood damage or wildfire extent, and global attention is what keeps
classification uniform across a vast geographic span. Video adds the temporal dimension: standard ViTs process
single frames, and ViViT extends this with temporal attention, treating a video as a sequence of spatiotemporal
tokens where three-dimensional tubelets encode space and time simultaneously and temporal blocks model how
actions evolve.

### What the three domains have in common
ViTs convert pixels into tokens, enabling global context that convolution structurally cannot achieve. The domain-
specific adaptations, medical, geospatial and video, show that transformers are architecture-agnostic: in none of the
three did the encoder change. Hybrid models and efficient scaling, as in Swin and DeiT, are what carry these from
demonstration to deployment, and they represent the next frontier.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
VISION TRANSFORMERS
Decline the convolutional priors, pay for it twice, and get a global view in return

### Part A: The Architecture · Lesson 1
> *TOPIC 1                                                              TOPIC 2*
From CNNs to ViTs                                                    ViT architecture
sliding kernels give locality and translation invariance             224 square at patch 16 gives 196 tokens, projected to D =
for free                                                             768
a fixed receptive field reaches far only by stacking                 CLS prepended makes N plus 1 and carries the answer
past 100M images the missing priors become the                       attention is permutation-invariant, so position must be
advantage                                                            added

### Part B: Attention and Training · Lesson 2
> *TOPIC 3                                                              TOPIC 4*
Self-attention for images                                            Training ViTs
query, key, value, then softmax and a weighted sum                   ImageNet-21K at 14M pictures, or JFT-300M
order N squared: 512 square gives 262,144 tokens                     masked autoencoding at 75 per cent · distillation ·
windows go linear · shifted windows and NAT restore reach            resolution curriculum
augmentation picks shape over hue; stochastic depth and
LayerScale hold the stack

### Part C: Variants, Comparison and Applications · Lessons 3 and 4
TOPIC 5 TOPIC 6 TOPIC 7
CNNs against ViTs                             ViT variants                                   Applications
small data favours priors; large data         DeiT: a distillation token, a CNN              tissue spanning a scan · terrain
favours scale                                 teacher, no JFT                                spanning a continent
ViTs more robust to noise, shift and          Swin: four stages, patch merging,              ViViT adds temporal attention over
corruption                                    local windows                                  tubelets
CvT, CoAtNet, EfficientViT take               shifted by half a stride on alternating        the encoder never changed in any
locality early, attention late                layers                                         of them
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
A prior is a loan, and the                     The bill arrives twice                        The adaptation is in the
interest is flexibility                        Declining the priors costs data at            tokens, not the encoder
Locality and translation                       training and costs compute at                 Nothing in the medical, geospatial
equivariance are knowledge the                 inference. Pre-training, distillation         or video work changed a
data never has to supply, and                  and the resolution curriculum                 Transformer block. What changed
knowledge the model is never                   answer the first; windowed, shifted           was the decision about what counts
allowed to revise. Which of those              and neighbourhood attention                   as a token, which is also what the
two facts matters more is decided              answer the second. Every variant              original patch embedding decided.
entirely by how many examples                  in this module is one of those two
you hold.                                      payments.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Inductive bias | An assumption built into an architecture rather than learned. In a CNN, spatial locality and translation equivariance, which help on small data and cap performance on large | 1, 5 |
| Patch embedding | Splitting an image into fixed-size patches, flattening each one and projecting it linearly into the encoder's embedding dimension. 224 square at patch 16 gives 196 tokens | 1, 2 |
| CLS token | A single learnable vector prepended to the patch sequence. Through attention it absorbs global context, and only its final hidden state reaches the classification head | 2 |
| Position embeddings | Learnable one-dimensional vectors added element-wise to every token, patches and CLS alike, because self-attention is permutation-invariant and would otherwise read the tokens as an unordered set | 2 |
| Query · key · value | What a patch is looking for, what it offers to match against, and the information actually aggregated. Similarity, then softmax, then a weighted sum | 3 |
| Quadratic bottleneck | Attention cost growing as order N squared in the token count, so doubling resolution quadruples compute. A 512 square image gives 262,144 tokens | 3 |
| Window attention | Confining self-attention to fixed non-overlapping windows, which reduces the cost to linear at the price of cross-window context | 3, 6 |
| Shifted windows | Swin's answer to that price: alternating layers shift the partition by half a stride, so cross-window connections form at no extra cost. NAT's alternative is a fixed neighbourhood per token | 3, 6 |
| Masked autoencoding | Self-supervised pre-training that masks up to 75 per cent of patches and reconstructs them, forcing whole visual structure rather than texture shortcuts | 4 |
| Knowledge distillation | Training a smaller pupil against a high-capacity instructor's outputs. DeiT-III into TinyViT, preserving accuracy at lower compute | 4, 6 |
| Resolution curriculum | Pre-training at 192 squared and fine-tuning at 224 squared, which cuts memory use and speeds convergence without changing the data | 4 |
| Stochastic depth · | Skipping whole layers at random as a regulariser, against learnable per-channel LayerScale                      scaling that stabilises gradient flow in a 32 layer stack | 4 |
| Distillation token | DeiT's second learnable token, trained against a CNN teacher's predictions, which is how a transformer student acquires the priors it discarded | 6 |
| Patch merging | Swin's downsampling step: adjacent patches are concatenated and projected at each stage, halving spatial resolution while doubling semantic richness | 6 |
| Hierarchical feature maps | Multi-scale representations across four stages, in the manner of a CNN backbone, which dense prediction tasks need and single-scale ViT does not provide | 6 |
| ViViT · tubelets | The video extension: three-dimensional tubelets encode space and time together, and temporal blocks model how an action evolves across frames | 7 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Name the three properties that define the CNN era, and what each one buys.
> Sliding kernels detect local patterns anywhere in the image. Inductive bias, locality and translation invariance, makes
> the network efficient on small datasets. Pooling downsamples to cut computation while preserving dominant activations.
> Topic 1
**Q2.** A 224 square image at patch size 16. How many tokens reach the encoder, and why is it not that number?
> The partition gives 196 patches, but the sequence is 197 tokens, because the learnable CLS token is prepended before
> the encoder sees anything. Topic 2
**Q3.** Why can a Vision Transformer not simply be handed the patch sequence as it is?
> Self-attention is permutation-invariant and treats the tokens as an unordered set, so it cannot tell the top left patch from
> the bottom right one. Learnable one-dimensional position embeddings are added element-wise to every token, CLS
> included. Topic 2
**Q4.** Doubling the input resolution. What happens to the attention cost, and why?
> It quadruples. Cost grows as order N squared in the number of tokens, and doubling the resolution quadruples the token
> count. A 512 square image produces 262,144 tokens. Topic 3
**Q5.** Window attention reduces the cost to linear. What does it give up, and how does Swin get it back?
> It gives up cross-window context, because each window attends only within itself. Swin shifts the window partition by
> half a stride on alternating layers, so cross-window connections form at no extra computational cost. Topic 3
**Q6.** A ViT and a CNN on the same small labelled dataset. Which wins, and what is the reason?
> The CNN. Its priors substitute for training examples, so it never has to learn from data that a feature means the same
> thing wherever it appears. The ViT has nothing supplied in advance and too few examples to discover it. Topic 5
**Q7.** Masked autoencoding and knowledge distillation both cut the training bill. How do they differ?
> Masked autoencoding is self-supervised: it masks up to 75 per cent of patches and reconstructs them, so no
> annotations are needed. Distillation compresses a high-capacity teacher into a smaller pupil, and from a CNN teacher it
> also transfers the inductive biases the student architecture discarded. Topic 4
**Q8.** Stochastic depth and LayerScale sit in a different column from the techniques above. Why?
> Neither reduces the data or compute bill. They regularise and stabilise: skipping layers at random forces each to
> contribute separately, and learnable per-channel scaling keeps gradient flow stable in a very deep stack such as ViT-H.
> Topic 4
**Q9.** DeiT and Swin each answered one of ViT's two constraints. Match them.
> DeiT answered the data appetite, with a distillation token and a CNN teacher, reaching the state of the art on ImageNet-
> 1k with no JFT-scale pre-training. Swin answered the quadratic cost, with hierarchical stages, patch merging and shifted
> local windows. Topic 6
**Q10.** Medical, satellite and video work all adapted the ViT. What did none of them change?
> The encoder. Multi-head self-attention, normalisation and the MLP blocks are untouched in all three. What changed was
> the decision about what counts as a token: a patch of tissue, a stretch of terrain, or a three-dimensional tubelet spanning
> several frames. Topic 7
