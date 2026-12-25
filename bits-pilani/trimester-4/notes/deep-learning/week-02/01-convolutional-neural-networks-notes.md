# Week 2: Convolutional Neural Networks

## Where this fits
Week 1 built a general-purpose network: layers of the form $y = f(Wx + b)$, trained by a loop of forward pass, loss, backpropagation and update. Those layers connect every input to every output, which is fine for small tables of numbers but a poor match for images. This week asks: how do we build a network that sees, recognising an object wherever it sits in a picture, without an exploding parameter count?

The answer is the **convolutional neural network (CNN)**. We build one in the order data flows through it: local filters, pooling, then a dense classification head. Then we ask three practical questions: how to reuse a pre-trained CNN instead of training from scratch, how to judge a classifier honestly, and how to stop it memorising. Week 3 then looks at famous CNN designs (AlexNet, VGG) and CNN-based systems for detection (YOLO) and segmentation (U-Net), all assembled from the parts below.

The running example is a **cat-or-dog photo classifier** working on $256 \times 256$ colour photos.

## What you will learn
- Explain why dense networks fail on images and how filters, weight sharing and pooling fix this.
- Compute feature-map sizes from filter size, stride and padding, and pool by hand.
- Trace how flattening, dense layers and Softmax turn a 3D feature map into class probabilities.
- Choose between feature extraction and fine-tuning for a pre-trained model.
- Evaluate a classifier (confusion matrix, precision, recall, F1) and regularise it (dropout, batch norm, augmentation).

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Filter (kernel) | A small grid of learnable weights that slides over the image to detect one pattern | A $3 \times 3$ vertical-edge detector |
| Feature map (activation map) | The output of one filter: high where the pattern is found, low elsewhere | A map that lights up on whiskers |
| Weight sharing | Using the same filter weights at every position | One edge detector scans the whole photo |
| Stride | How many pixels the filter jumps each step | Stride 2 halves the map |
| Padding | A border of zeros added around the input | Keeps the output the same size |
| Pooling | Summarising each small block into one number | Max pooling keeps the strongest value |
| Receptive field | The patch of the original image that one unit effectively sees | A deep unit sees a $64 \times 64$ patch |
| Feature extraction / fine-tuning | Two ways to reuse a pre-trained model | Freeze all, or gently retrain some |

## Part 1: How a CNN sees: filters, feature maps and pooling

### 1.1 Why a dense network fails on photos
![Dense network flattening versus a small shared convolution filter](diagrams/01-why-cnn.svg)

To your brain, a cat shifted ten pixels is still a cat. To a dense network those ten pixels change everything. Three problems explain why:

- **Spatial structure is destroyed.** A $256 \times 256$ image flattens into $256 \times 256 = 65{,}536$ numbers in a line. A pixel and the one directly below it end up thousands of positions apart.
- **Parameters explode.** Every pixel connects to every neuron, so even a few hidden layers need millions or billions of weights. With that much capacity the model memorises its training images instead of learning features. (Using the Week 1 formula, just 65,536 inputs into 1,000 neurons already needs $1000 \times (65{,}536 + 1) = 65{,}537{,}000$ parameters.)
- **No tolerance to position.** A cat learned in the centre is not recognised in the corner.

A convolutional filter avoids all three. Instead of staring at the whole image, it studies it section by section, like a magnifying glass moved across a page. A **filter** is a compact grid of learnable weights, for example $3 \times 3$, and each filter is an independent pattern detector tuned to something like vertical edges, colour gradients or circular textures. The same filter is applied at every location, which is **weight sharing**: the parameter count stays tiny because one pattern is searched for everywhere with the same weights. A restricted **receptive field** (each output looks only at a small patch) keeps lines, curves and neighbouring detail together.

Stacking filters builds a **spatial hierarchy**, similar to the visual cortex: early layers detect edges and orientations, middle layers assemble textures, shapes and motifs, and the deepest layers combine motifs into faces, cars or animals. This is the same hierarchy of learned features introduced in Week 1, now built from structure suited to images.

The first thing to understand is how one filter computes, which comes next.

### 1.2 The convolution operation
![Convolution: 3x3 filter multiplied and summed over a 5x5 input to give a feature map](diagrams/02-convolution-operation.svg)

Place the filter over a patch of the image. Multiply each filter weight by the pixel beneath it, then add everything up: that is an element-wise multiply and sum (a dot product), giving **one number**. Slide the filter to the next position and repeat. The grid of numbers produced is the **feature map**: high where the pattern was found, low where it was not.

A filter always spans the full depth of its input. On an RGB image, which has three colour channels, a $5 \times 5$ filter is really a $5 \times 5 \times 3$ block, so all three channels are processed together. Using many filters gives many maps. For instance, 16 filters on a handwritten "9" give 16 maps: one highlights the top curve, another the straight tail, another the empty loop. Six filters turn a $28 \times 28$ image into a $28 \times 28 \times 6$ volume.

### 1.3 Controlling the output size: stride and padding
![Effect of valid padding, same padding and stride 2 on output size](diagrams/03-padding-and-stride.svg)

Two settings control how the filter moves and what happens at the borders.

**Stride** is the step size. At stride 1 the filter moves one pixel at a time, which preserves maximum detail but gives a large, heavy output. At stride 2 it jumps two pixels, roughly halving the map and cutting compute a lot, at the cost of a little fine-grained accuracy.

**Padding** deals with borders. Centre pixels are covered by many filter positions but edge pixels by only one, so every layer shrinks the image and loses edge information. Padding adds a border of neutral values, usually zeros. **Same padding** adds enough that the output keeps the input's size; **valid padding** adds none, so the image shrinks.

| Control | Effect |
| --- | --- |
| Stride 1 | Maximum detail, large output |
| Stride 2 | Roughly halves the map, far less compute, a little accuracy lost |
| Same padding | Zero border; output keeps input size |
| Valid padding | No border; image shrinks |

For input size $N$, filter size $F$, stride $S$ and no padding, the output size is

$$\left\lfloor \frac{N - F}{S} \right\rfloor + 1$$

With $P$ pixels of zero padding on each side it becomes $\lfloor (N - F + 2P)/S \rfloor + 1$. For example, $N=32$, $F=5$: stride 1, no padding gives $(32-5)/1 + 1 = 28$; stride 2 gives $\lfloor 27/2 \rfloor + 1 = 14$; stride 1 with $P=2$ (same padding) gives $(32-5+4)/1 + 1 = 32$.

### 1.4 One full convolutional layer
![Worked layer: 32x32x3 input with six 5x5x3 filters gives 28x28x6](diagrams/04-worked-conv-layer.svg)

Every convolutional layer runs the same steps: take an input volume, pass a bank of filters with a chosen stride and padding, produce one feature map per filter, apply ReLU (the Week 1 activation) to suppress negatives, and hand the output volume to the next layer.

Worked example: a $32 \times 32 \times 3$ RGB image goes through six $5 \times 5 \times 3$ filters, stride 1, valid padding. Each filter gives $(32 - 5)/1 + 1 = 28$, so a $28 \times 28$ map. Six filters give six maps, stacked as a $28 \times 28 \times 6$ volume, which is the next layer's input. The number of output channels equals the number of filters, not the input depth.

A conv layer finds features but holds their exact positions too tightly: shift the cat one pixel and every activation moves. Pooling addresses that.

### 1.5 Pooling: "a feature is here", not "exactly where"
![Max and average pooling of a 4x4 map into 2x2](diagrams/05-pooling.svg)

**Pooling** summarises each small block of a feature map by one number, so the network cares whether a feature exists in a neighbourhood rather than its exact coordinate. It has four advantages:

- **Translation invariance:** small shifts, rotations and distortions no longer confuse the model. (Convolution on its own is translation-equivariant: activations move with the object. Invariance mostly comes from pooling.)
- **Spatial compression:** smaller maps mean deeper layers process far fewer numbers.
- **Larger receptive fields:** as maps shrink, later filters cover more of the original image.
- **Less overfitting:** redundant detail is discarded, so the model keeps core concepts.

**Max pooling** (default in AlexNet, VGG and ResNet) keeps the largest value in each window: one strong response is enough. With a $2 \times 2$ window at stride 2 on a $4 \times 4$ slice, the top-left quadrant $1, 1, 5, 6$ gives 6, the top-right $2, 4, 7, 8$ gives 8, and the lower quadrants give 3 and 4. The $4 \times 4$ grid becomes $2 \times 2$.

**Average pooling** sums the window and divides by the number of cells, so it keeps diffuse signals and smooth textures that max pooling wipes away. Quadrants $2, 2, 9, 4$ and $7, 3, 6, 1$ and $8, 5, 3, 1$ each average $17/4 = 4.25$, and $2, 4, 2, 6$ averages $14/4 = 3.5$. It is rare in middle layers; **global average pooling** at the very end collapses each map to one number per channel, and it suits segmentation and captioning. Pooling has no learnable weights; it only downsamples.

Repeating convolution and pooling shrinks the map while each unit's receptive field grows: early units see a tiny patch of edges and blobs, but by layer 4 one unit can see a $64 \times 64$ patch of the original.

![Typical CNN pipeline: conv, ReLU, pool repeated, then flatten, dense and softmax](diagrams/06-cnn-pipeline.svg)

```mermaid
flowchart LR
  I[Image] --> C[Conv + ReLU] --> P[Pool] --> C2[Conv + ReLU] --> P2[Pool] --> F[Flatten] --> D[Dense layers] --> S[Softmax]
```

The feature-extraction half is now complete. What remains is the part that turns the final feature map into a decision.

## Part 2: From features to a decision, and reusing a trained network

### 2.1 Flatten, dense layers and Softmax
![Flattening a 7x7x512 feature grid into 25,088 values and a dense funnel to softmax](diagrams/07-flatten-and-dense.svg)

Convolution and pooling build understanding locally, because no neuron sees the whole image. Their output is still a 3D grid (height x width x depth), and a grid cannot map directly to category labels. Deciding "cat" requires cross-referencing every detected feature against all the others: whiskers at top left, fur texture in the middle, pointy ears at top right.

**Flattening** bridges the two. It unrolls the 3D grid into a 1D vector and loses nothing; only the arrangement changes. A final map of height 7, width 7 and depth 512 gives $7 \times 7 \times 512 = 25{,}088$ elements, a numerical fingerprint of the photo.

The vector then feeds **fully connected (dense) layers**, the same layers as Week 1. If the convolutional layers are the eyes, these are the brain: every neuron connects to every neuron in the next layer, so the whole feature vector arrives at once. Each layer computes $\text{output} = f(Wx + b)$, with ReLU in hidden layers. The layers narrow like a funnel, for example 4096, then 1024, then 256, then the number of classes (10 for a digit recogniser; 2 for our cat-or-dog task). The final scores go through **Softmax**, which turns them into a probability distribution summing to 100%.

Flattening throws away spatial layout, but only after the convolutional stages have already encoded what is where; dense layers trade that layout for global reasoning.

### 2.2 Transfer learning: borrow a network that already sees
![Transfer learning: frozen pre-trained base, new head, feature extraction versus fine-tuning](diagrams/08-transfer-learning.svg)

Training a vision model from zero needs millions of labelled images, weeks of GPU time and thousands of dollars of energy. A cat-or-dog classifier built from fifty photos would fail badly. But someone who can read does not relearn the alphabet for a medical textbook; they learn only the new terms. In the same way, a **pre-trained model** (for example one trained on the ImageNet dataset) has already learned edges, textures and shapes, and **transfer learning** applies that to a new task.

The recipe splits the network into two blocks. The **featuriser base** (the conv and pool layers) is **frozen**, meaning its weights are locked so its visual vocabulary stays intact. The old classification head is sliced off and replaced by a new task-specific head, which is trained on your data. Learning transfers from the source domain to your target domain.

There are two strategies:
- **Feature extraction:** freeze every base layer and train only the new head. Only a small fraction of parameters updates, so training takes minutes, needs little compute and resists overfitting. Best for very small datasets.
- **Fine-tuning:** unfreeze some or all of the deep convolutional layers and train them with a very small learning rate, a gentle nudge that specialises the network to your data without forgetting its foundations.

![Decision grid by dataset size and task similarity](diagrams/09-transfer-decision-grid.svg)

Which one to use depends on two variables, dataset size and similarity to the original task:

| Dataset size | Similar task | Different task |
| --- | --- | --- |
| Small | Feature extraction (freeze base) | Tricky: freeze the earliest layers, which detect basic lines, and retrain the rest |
| Large | Fine-tune for maximum accuracy | Deep fine-tune or train from scratch |

A new animal breed after ImageNet is small and similar; ultrasound images are small and different. A large learning rate during fine-tuning would destroy the pre-trained features.

Once we have a trained classifier, whether from scratch or transferred, we need to know how good it is and whether it will hold up on new data. Part 3 handles both.

## Part 3: Judging a classifier and keeping it honest

### 3.1 Evaluation metrics
![Confusion matrix with accuracy, precision, recall and F1](diagrams/10-evaluation-metrics.svg)

A model that says "healthy" for every patient can be 99% accurate and still useless. Raw accuracy hides the kind of mistakes made, so we first sort predictions into a **confusion matrix**, comparing predicted with actual:

- **True positive (TP):** predicted yes, actually yes.
- **True negative (TN):** predicted no, actually no.
- **False positive (FP, Type I error):** predicted yes, actually no; it "cries wolf".
- **False negative (FN, Type II error):** predicted no, actually yes; it misses the case.

| Metric | Formula | Use when |
| --- | --- | --- |
| Accuracy | $\frac{TP+TN}{\text{total}}$ | Classes are balanced only |
| Precision | $\frac{TP}{TP+FP}$ | False alarms are costly (spam filter, unnecessary medical procedure, false legal red flag) |
| Recall | $\frac{TP}{TP+FN}$ | Misses are disastrous (rare disease, fraud, a hazard at a nuclear plant) |
| F1 | $\frac{2PR}{P+R}$ | You need a balance between precision and recall |

Precision asks: when the model says yes, how often is it right? Recall asks: of all real positives, how many were caught? Precision is about predicted positives (FP in the denominator); recall is about actual positives (FN in the denominator).

The accuracy trap: if fraud is 1% of transactions, a model that always says "no fraud" scores 99% and catches no fraud. Precision and recall trade off, since raising one usually lowers the other. **F1** balances them as a harmonic mean, not a plain average, because a plain average lets a high number hide a low one. With precision 100% and recall 0%, the plain average is a passing 50% but F1 is 0.

Illustrative example: out of 100 photos, a "cat" detector gives $TP=8$, $FP=2$, $FN=4$, $TN=86$. Accuracy is $94/100 = 94\%$, precision is $8/10 = 0.80$, recall is $8/12 \approx 0.67$, and F1 is $2 \times 0.80 \times 0.67 / (0.80 + 0.67) \approx 0.73$.

### 3.2 Regularisation: making memorisation harder
![Dropout masks during training and all neurons on at test time](diagrams/11-dropout.svg)

With millions of parameters, a model can take a shortcut: memorise the quirks, lighting and background artefacts of the training set. The sign (introduced as overfitting in Week 1) is flawless training accuracy and a collapse on unfamiliar data. **Regularisation** does not make the model less capable; it adds constraints that bias it toward simpler, more transferable solutions. Three methods are standard in CNNs.

**Dropout.** Neighbouring neurons can come to rely on each other (co-adaptation), producing brittle paths where a feature is recognised only when a particular pair fires. Dropout breaks this by applying a Bernoulli mask on each training pass, typically $p = 0.5$, silencing half the hidden neurons. A neuron that cannot count on its neighbours becomes a robust, independent detector, and the network builds redundant representations. At test time every neuron is on and the weights are scaled by $p$, which behaves like averaging an ensemble of many sub-networks.

![Batch normalisation flow and data augmentation types](diagrams/12-batchnorm-augmentation.svg)

**Batch normalisation.** As earlier weights update, the distribution of each layer's inputs shifts, so deeper layers chase a moving target; this is **internal covariate shift**. Batch norm normalises each layer's inputs to mean 0 and variance 1 across the mini-batch, then applies a learnable scale $\gamma$ and shift $\beta$ so the layer keeps its expressive range. It permits faster learning rates without divergence, and the slight noise from each batch makes it a mild regulariser that can reduce or remove the need for dropout.

**Data augmentation.** More data is the best cure for overfitting but is slow and costly to collect, so random transformations of existing samples are used instead. Geometric changes (crop, rotate, scale) teach spatial invariance; pixel-level changes (brightness, contrast, colour jitter) build robustness to lighting. Augmentations must preserve the label: flipping a road scene is fine, but flipping a handwritten 6 may turn it into a 9.

## How the pieces connect
Look locally (filters with shared weights), shrink the map (pooling), decide globally (flatten, dense, Softmax). Reuse a pre-trained version when data is scarce. Then measure the result with precision, recall and F1, and constrain it with dropout, batch norm and augmentation. Week 3 shows how these same parts were stacked into landmark architectures.

## Common mistakes
- Thinking convolution alone gives translation invariance; it is equivariant, and pooling supplies most of the invariance.
- Thinking output channels equal input depth; they equal the number of filters.
- Believing flattening loses information; it only rearranges values.
- Fine-tuning with a large learning rate, which destroys pre-trained features.
- Swapping the denominators of precision ($TP+FP$) and recall ($TP+FN$).
- Using augmentations that change the label, such as flipping a handwritten 6.

## Formula bank

Keep each display equation on its own line so Markdown math renderers recognize it.

**Convolution output size** for input size $N$, filter size $F$, stride $S$ and padding $P$ on each side:

$
O = \\left\\lfloor \\frac{N - F + 2P}{S} \\right\\rfloor + 1
$

For a rectangular input and filter, apply the formula independently to height and width, using $H,F_h$ and $W,F_w$. With valid padding, $P=0$. With same padding and stride 1, the output spatial size matches the input.

**Convolution parameters**, with input channels $C_{in}$, output channels $C_{out}$, filter height $F_h$ and width $F_w$:

$
\\text{weights} = F_h F_w C_{in} C_{out}
$

$
\\text{parameters with bias} = F_h F_w C_{in} C_{out} + C_{out}
$

There is one bias per output channel. For a $3 \\times 3$ filter, 16 input channels and 32 output channels, the layer has $3 \\cdot 3 \\cdot 16 \\cdot 32 = 4{,}608$ weights, or 4,640 parameters when biases are included. The output spatial size does not change this parameter count.

**Pooling output size** follows the same spatial rule when the pooling operation has no padding:

$
O = \\left\\lfloor \\frac{N - K}{S} \\right\\rfloor + 1
$

Here $K$ is the pooling window size. A $2 \\times 2$ window with stride 2 maps a $4 \\times 4$ feature map to $2 \\times 2$.

**Flattened feature count** for a feature volume of height $H$, width $W$ and depth $C$:

$
N_{flat} = HWC
$

**Classification metrics** from true positives (TP), true negatives (TN), false positives (FP) and false negatives (FN):

$
\\text{Accuracy} = \\frac{TP + TN}{TP + TN + FP + FN}
$

$
\\text{Precision} = \\frac{TP}{TP + FP}, \\qquad
\\text{Recall} = \\frac{TP}{TP + FN}, \\qquad
F_1 = \\frac{2\\,\\text{Precision}\\,\\text{Recall}}{\\text{Precision} + \\text{Recall}
$

## Quick recall
**Q:** Why do dense nets struggle on images? **A:** Flattening destroys spatial structure, parameters explode, and there is no translation tolerance.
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

**CNN Pipeline - `C-R-P-F-D-S` ("Cats Run Past Fast Dogs Safely")**
- **C**onvolution: slide small shared filters to extract local patterns
- **R**eLU: zero out negatives, keep strong activations
- **P**ooling: downsample spatial size, add translation invariance
- **F**latten: unroll 3D feature grid ($H \times W \times D$) into a 1D vector
- **D**ense: combine all global clues via $f(Wx + b)$
- **S**oftmax: convert final logits into class probabilities summing to 100%

**Convolution Output Size - `N-F-S-P` ("Never Forget Size & Padding")**
- **N**: Input width/height
- **F**: Filter (kernel) size
- **S**: Stride (step size)
- **P**: Padding (zero border; `Same` keeps size, `Valid` shrinks)
> Formula: $\lfloor (N - F + 2P) / S \rfloor + 1$ (with $P = 0$ for valid padding)

**Why Pooling Works - `T-C-R-O` ("Tiny Cats Run Outside")**
- **T**ranslation invariance: cares *that* a feature exists, not *where*
- **C**ompression: shrinks spatial dimensions, fewer numbers deeper
- **R**eceptive field growth: deeper units see larger regions of the original image
- **O**verfitting reduction: fewer parameters, no learnable weights

**Regularisation Trio - `D-B-A` ("Don't Be Anxious")**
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
