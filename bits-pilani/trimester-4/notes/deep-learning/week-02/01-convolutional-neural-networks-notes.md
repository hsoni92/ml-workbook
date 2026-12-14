# Week 2: Convolutional Neural Networks

## What you will learn
- Why dense networks fail on images and how filters, weight sharing and pooling fix this.
- How to compute feature-map sizes from filter size, stride and padding, and pool by hand.
- How flattening, dense layers and Softmax turn a 3D feature map into class probabilities.
- When to use feature extraction vs fine-tuning with a pre-trained model.
- How to evaluate (confusion matrix, precision, recall, F1) and regularise (dropout, batch norm, augmentation).

## Introduction to CNNs
![Dense network flattening versus a small shared convolution filter](diagrams/01-why-cnn.svg)

**Simple idea:** A CNN looks at a picture through a small sliding window, so it learns local patterns like edges and can find them anywhere in the image.

**Analogy:** Scanning a page with a magnifying glass, one patch at a time, using the same lens everywhere.

- Dense network problems on images:
  - A $256 \times 256$ image flattens to 65,536 numbers; spatial relations are destroyed (a pixel and the one below are thousands of indices apart).
  - Every pixel connects to every neuron, so parameters reach millions or billions; the model memorises.
  - A cat learned in the centre is not recognised in the corner.
- Filter: a small learnable weight grid (e.g. $3 \times 3$), an independent pattern detector (vertical edges, colour gradients, circular textures).
- Weight sharing: the same filter weights apply at every position, so parameters stay tiny.
- Restricted receptive field keeps lines, curves and neighbouring detail together.
- Spatial hierarchy (like the visual cortex): edges and orientations, then textures and shapes, then faces/cars/animals.
- Translation invariance comes from max pooling: keep the strongest signal in a region, drop its exact coordinate.

**Gotcha:** Convolution alone is translation-equivariant (activations shift with the object); invariance is mostly delivered by pooling.

## Convolutional layers
![Convolution: 3x3 filter multiplied and summed over a 5x5 input to give a feature map](diagrams/02-convolution-operation.svg)

![Effect of valid padding, same padding and stride 2 on output size](diagrams/03-padding-and-stride.svg)

![Worked layer: 32x32x3 input with six 5x5x3 filters gives 28x28x6](diagrams/04-worked-conv-layer.svg)

**Simple idea:** Slide a small grid over the image; at each spot multiply the grid by the pixels beneath it and add them up to get one number. All those numbers form a new picture showing where the pattern was found.

**Analogy:** A stencil that lights up wherever the picture matches its shape.

- Filter (kernel) at each position: element-wise multiply and sum (a dot product).
- A filter spans the full input depth: a $5 \times 5$ filter on RGB is $5 \times 5 \times 3$.
- Output of one filter is an activation (feature) map: high where the feature is found.
- Example: 16 filters on a handwritten "9" give 16 maps (top curve, straight tail, empty loop...). Six filters turn $28 \times 28$ into $28 \times 28 \times 6$.

| Control | Effect |
| --- | --- |
| Stride 1 | Max detail, large heavy output |
| Stride 2 | Roughly halves the map, much less compute, a little accuracy lost |
| Same padding | Zero border; output keeps input size |
| Valid padding | No border; image shrinks |

- Padding reason: edge pixels are visited once, centre pixels many times; maps shrink and edge info is lost.
- Output size: $\lfloor (N - F)/S \rfloor + 1$ for input $N$, filter $F$, stride $S$ (no padding).
- Worked layer: $32 \times 32 \times 3$ image, six $5 \times 5 \times 3$ filters, stride 1, valid: $(32-5)/1+1 = 28$, so six $28 \times 28$ maps; ReLU suppresses negatives; output $28 \times 28 \times 6$ feeds the next layer.

**Gotcha:** The number of output channels equals the number of filters, not the input depth.

## Pooling layers
![Max and average pooling of a 4x4 map into 2x2](diagrams/05-pooling.svg)

![Typical CNN pipeline: conv, ReLU, pool repeated, then flatten, dense and softmax](diagrams/06-cnn-pipeline.svg)

**Simple idea:** Shrink the picture by summarising small blocks, so the network cares that a feature exists, not exactly where.

**Analogy:** Zooming out on a map: you still see the city, but not each street's exact position.

- Four advantages: translation invariance, spatial compression (fewer numbers deeper), larger receptive fields, less overfitting.
- Max pooling ($2 \times 2$, stride 2): keeps the largest value in each window; default in AlexNet, VGG, ResNet.
  - Example, $4 \times 4$ to $2 \times 2$: quadrant $1,1,5,6 \to 6$; $2,4,7,8 \to 8$; lower quadrants give 3 and 4.
- Average pooling: sums the window and divides by cells; keeps diffuse signals and smooth textures.
  - Example: quadrants $2,2,9,4$ and $7,3,6,1$ and $8,5,3,1$ each average 4.25; $2,4,2,6$ averages 3.5.
  - Rare in middle layers; global average pooling at the end gives one number per channel; suits segmentation and captioning.
- Receptive field grows with depth: early units see a tiny patch; by layer 4 one unit sees a $64 \times 64$ patch of the original.
- Block repeats: conv, activation, pool; then flatten, dense layers, output.

```mermaid
flowchart LR
  I[Image] --> C[Conv + ReLU] --> P[Pool] --> C2[Conv + ReLU] --> P2[Pool] --> F[Flatten] --> D[Dense layers] --> S[Softmax]
```

**Gotcha:** Pooling has no learnable weights; it only downsamples.

## Fully connected layers in CNNs
![Flattening a 7x7x512 feature grid into 25,088 values and a dense funnel to softmax](diagrams/07-flatten-and-dense.svg)

**Simple idea:** After finding many small clues, the network lays them all in one line and a normal dense network combines them into one answer.

**Analogy:** Detectives report clues (whiskers, fur, pointy ears); a chief reads all reports together and says "cat".

- Conv and pool output is a 3D grid (H x W x D); a grid cannot map to class labels, and the decision needs all features cross-referenced.
- Flattening only rearranges; nothing is lost. Example: $7 \times 7 \times 512 = 25{,}088$ elements.
- Dense layer: $\text{output} = f(Wx + b)$, ReLU in hidden layers.
- Funnel: 4096, then 1024, then 256, then number of classes (10 for digits).
- Softmax turns final scores into probabilities summing to 100%.

**Gotcha:** Flattening is not information loss; the loss of spatial structure is what dense layers accept in exchange for global reasoning.

## Transfer learning and fine-tuning
![Transfer learning: frozen pre-trained base, new head, feature extraction versus fine-tuning](diagrams/08-transfer-learning.svg)

![Decision grid by dataset size and task similarity](diagrams/09-transfer-decision-grid.svg)

**Simple idea:** Do not teach a network to see from zero; borrow one that already learned to see on millions of images and teach it only your new task.

**Analogy:** A reader learning medical terms does not relearn the alphabet.

- From scratch needs millions of labelled images, weeks of GPU time, thousands of dollars.
- Pre-trained models (e.g. ImageNet) already know edges, textures, shapes.
- Recipe: split into featuriser base and head; freeze the base (weights locked); slice off old head; train a new task-specific head.
- Feature extraction: freeze all base layers, train only the new head. Minutes of training, little compute, resists overfitting; good for tiny datasets.
- Fine-tuning: unfreeze some or all deep layers and train with a very small learning rate (gentle nudge, no forgetting).

| Dataset size | Similar task | Different task |
| --- | --- | --- |
| Small | Feature extraction (freeze base) | Tricky: freeze earliest layers, retrain the rest |
| Large | Fine-tune for max accuracy | Deep fine-tune or train from scratch |

- Examples: new animal breed after ImageNet (small, similar); ultrasound images (small, different).

**Gotcha:** Fine-tuning with a large learning rate destroys the pre-trained features.

## Evaluation metrics
![Confusion matrix with accuracy, precision, recall and F1](diagrams/10-evaluation-metrics.svg)

**Simple idea:** Accuracy can lie. A model that always says "healthy" is 99% accurate and catches no sick patient. We need metrics that look at the kinds of mistakes.

**Analogy:** A smoke alarm that never rings is "right" on all quiet days.

- Confusion matrix: predicted vs actual.
  - TP: predicted yes, actually yes. TN: predicted no, actually no.
  - FP (Type I, cries wolf): predicted yes, actually no.
  - FN (Type II, misses it): predicted no, actually yes.

| Metric | Formula | Use when |
| --- | --- | --- |
| Accuracy | $\frac{TP+TN}{\text{total}}$ | Classes balanced only |
| Precision | $\frac{TP}{TP+FP}$ | False alarms costly (spam, unnecessary procedure) |
| Recall | $\frac{TP}{TP+FN}$ | Misses disastrous (rare disease, fraud, hazard) |
| F1 | $\frac{2PR}{P+R}$ | Need balance between P and R |

- Accuracy trap: fraud is 1% of data; "no fraud" always scores 99%.
- F1 is a harmonic mean: precision 100% and recall 0% gives plain average 50% but F1 of 0.
- Precision and recall trade off; raising one usually lowers the other.

**Gotcha:** Precision is about predicted positives (FP); recall is about actual positives (FN). Do not swap denominators.

## Regularisation
![Dropout masks during training and all neurons on at test time](diagrams/11-dropout.svg)

![Batch normalisation flow and data augmentation types](diagrams/12-batchnorm-augmentation.svg)

**Simple idea:** A big network can memorise the training set like cramming answers. Regularisation makes memorising harder so it must learn real patterns.

**Analogy:** A teacher who changes the questions and randomly removes helpers so students cannot lean on one another.

- Overfitting: flawless training accuracy, collapse on unfamiliar data. Regularisation adds constraints toward simpler, transferable solutions; it does not reduce capability.

| Method | Mechanism | Detail |
| --- | --- | --- |
| Dropout | Bernoulli mask silences neurons each pass | Typically $p=0.5$; breaks co-adaptation; test time all neurons on, weights scaled by $p$ (like an ensemble) |
| Batch normalisation | Normalise layer inputs per mini-batch to mean 0, variance 1, then learnable scale $\gamma$ and shift $\beta$ | Fixes internal covariate shift; allows faster learning rates; mild regulariser, can replace dropout |
| Data augmentation | Random transforms of existing samples | Geometric (crop, rotate, scale) gives spatial invariance; pixel-level (brightness, contrast, colour jitter) gives lighting robustness |

- Internal covariate shift: each layer's input distribution shifts as earlier weights update, so deeper layers chase a moving target.

**Gotcha:** Augmentation must preserve labels: flipping a road scene is fine, flipping a handwritten 6 may make a 9.

## Quick recall
**Q:** Why do dense nets struggle on images? **A:** Flattening destroys spatial structure, parameters explode, and no translation tolerance.
**Q:** Output size for $N=32$, $F=5$, $S=1$, no padding? **A:** $(32-5)/1+1 = 28$.
**Q:** What is weight sharing? **A:** One filter's weights reused at every position, keeping parameters small.
**Q:** Max pool of $1,1,5,6$ with $2 \times 2$? **A:** 6.
**Q:** Flattened size of a $7 \times 7 \times 512$ map? **A:** 25,088.
**Q:** Small dataset, similar task: which strategy? **A:** Feature extraction with the base frozen.
**Q:** Why is F1 a harmonic mean? **A:** It punishes imbalance; precision 100% with recall 0% gives F1 = 0, not 50%.
**Q:** Name three defences against overfitting. **A:** Dropout, batch normalisation, data augmentation.

## One-line summary
A CNN looks locally, shares weights, shrinks the map with pooling and decides globally with dense layers; reuse pre-trained models for small data, judge with precision/recall/F1, and fight memorisation with dropout, batch norm and augmentation.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**CNN Pipeline — `C-R-P-F-D-S` ("Cats Run Past Fast Dogs Safely")**
- **C**onvolution: slide small shared filters to extract local patterns
- **R**eLU: zero out negatives, keep strong activations
- **P**ooling: downsample spatial size, add translation invariance
- **F**latten: unroll 3D feature grid ($H \times W \times D$) into a 1D vector
- **D**ense: combine all global clues via $f(Wx + b)$
- **S**oftmax: convert final logits into class probabilities summing to 100%

**Convolution Output Size — `N-F-S-P` ("Never Forget Size & Padding")**
- **N**: Input width/height
- **F**: Filter (kernel) size
- **S**: Stride (step size)
- **P**: Padding (zero border; `Same` keeps size, `Valid` shrinks)
> Formula: $\lfloor (N - F + 2P) / S \rfloor + 1$ (with $P = 0$ for valid padding)

**Why Pooling Works — `T-C-R-O` ("Tiny Cats Run Outside")**
- **T**ranslation invariance: cares *that* a feature exists, not *where*
- **C**ompression: shrinks spatial dimensions, fewer numbers deeper
- **R**eceptive field growth: deeper units see larger regions of the original image
- **O**verfitting reduction: fewer parameters, no learnable weights

**Regularisation Trio — `D-B-A` ("Don't Be Anxious")**
- **D**ropout: randomly silence neurons ($p=0.5$) to break co-adaptation
- **B**atch norm: normalise mini-batch inputs ($\mu=0, \sigma^2=1$) + learnable $\gamma, \beta$
- **A**ugmentation: random label-preserving transforms (crop, flip, jitter)

### Catchy Acronyms & Visual Hooks

| Concept | Hook / Acronym | Quick Memory Rule |
| --- | --- | --- |
| **Precision vs Recall** | **P**redicted vs **R**eal | **P**recision = $TP / \text{Predicted Pos}$ ($TP+FP$); **R**ecall = $TP / \text{Real Pos}$ ($TP+FN$) |
| **FP vs FN** | **FP** = False Alarm, **FN** = Miss | Type I (**FP**) cries wolf; Type II (**FN**) misses the sick patient |
| **F1 Score** | **H**armonic = **H**arsh | Punishes extreme imbalance ($P=1, R=0 \implies F_1 = 0$, not $0.5$) |
| **Output Channels** | **F**ilters = **D**epth | Number of output channels = number of **filters**, *not* input depth |
| **Transfer Learning** | **S**mall & **S**imilar $\to$ **F**reeze | Small + Similar = **Feature extraction** (freeze base); Large = **Fine-tune** (tiny LR) |
| **Max vs Avg Pool** | **M**ax = **M**ain, **A**vg = **A**ll | **Max** picks strongest signal (default); **Avg** blends smooth/diffuse textures |
