# Week 3: CNN Architectures, YOLO and U-Net

## Where this fits
Week 2 gave us the parts of a convolutional neural network (CNN): filters, pooling, a dense head, and the tools to train and judge it. This week asks two further questions. First, how did people arrange those parts into networks that eventually beat human-level image recognition, and what did each design fix? Second, once a network can say what is in a picture, how do we make it say where things are (detection) and which pixels belong to them (segmentation)?

So the week has three parts. Part 1 follows the history of classification networks, with a close look at AlexNet and VGG. Part 2 moves to YOLO, a detector built from the same ideas. Part 3 covers U-Net, which labels every pixel. Week 4 then leaves images for sequences (recurrent networks), where a different structural idea is needed.

The running thread is **one photograph, three questions**, each asked of a different kind of network: *what is in this picture?* (classification: AlexNet, VGG), *where are the objects?* (detection: YOLO), and *which pixels belong to which thing?* (segmentation: U-Net).

## What you will learn
- Trace how CNN architectures evolved from LeNet-5 to EfficientNet and name the bottleneck each design solved.
- Explain what AlexNet introduced (ReLU, dropout, augmentation, GPUs) and why 2012 was a turning point.
- Show why stacked $3 \times 3$ filters beat one large filter, and compare VGG-16 with VGG-19.
- Describe how YOLO turns detection into one forward pass, and use IoU, NMS, precision, recall and mAP.
- Explain how U-Net's encoder-decoder and skip connections produce a per-pixel mask.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| ILSVRC | ImageNet Large Scale Visual Recognition Challenge, the yearly image classification contest | 1.2M training images, 1,000 categories |
| Top-5 error | Fraction of images where the true class is not among the model's five best guesses | AlexNet: 15.3% |
| Skip (residual) connection | A path that lets a layer's input bypass layers and be added to a later output | ResNet |
| Bounding box | A rectangle $(x, y, w, h)$ around an object | A box around a pedestrian |
| IoU (Intersection over Union) | Overlap area divided by combined area of two regions | 1 = perfect match, 0 = no overlap |
| NMS (Non-Maximum Suppression) | Removing duplicate boxes that overlap a more confident one | Keep one box per object |
| mAP | Mean average precision, a single score for a detector | mAP50, mAP50-95 |
| Semantic segmentation | Giving every pixel a class label | Tumour pixel vs healthy pixel |

## Part 1: Classification networks: each design fixed the last one's bottleneck

### 1.1 The evolution of CNN architectures
![Timeline from LeNet-5 to EfficientNet](diagrams/01-cnn-evolution.svg)

Faster computers helped, but the leap was architectural: a sequence of designs, each solving a problem the previous one exposed. The sequence below is the thread of the whole part.

| Model | Year | Problem it addressed and its key idea |
| --- | --- | --- |
| LeNet-5 | earlier | Yann LeCun's digit recogniser; the blueprint every CNN still follows: two conv layers, two pooling layers, a fully connected layer |
| AlexNet | 2012 | Progress had stalled; scaled the formula on GPUs, used ReLU against vanishing gradients and dropout against overfitting; 8 layers, 60M parameters |
| VGG | 2014 | How to go deeper: replace large filters with uniform stacked $3 \times 3$ filters |
| GoogLeNet | 2014 | Depth without cost: the Inception module runs $1 \times 1$, $3 \times 3$ and $5 \times 5$ convolutions in parallel and concatenates them; 22 layers, far fewer parameters than AlexNet |
| ResNet | 2015 | Accuracy degraded past about 20 layers; skip connections let gradients bypass layers; 152 layers, top-5 error 3.57% |
| DenseNet | later | Feature reuse: every layer connects to every later layer in a block, giving $L(L+1)/2$ connections; each layer receives all earlier feature maps, which also eases vanishing gradients with fewer parameters |
| EfficientNet | later | Naive scaling in one dimension is wasteful; compound scaling grows width, depth and resolution together, from a baseline found by neural architecture search, governed by a coefficient $\phi$ |

Read the table top to bottom and a pattern appears: innovation moved from raw depth to structural connection (parallel branches, skips, dense blocks), made possible by GPU parallelism and large datasets such as ImageNet.

![Inception, residual skip and dense block connection patterns](diagrams/02-structural-ideas.svg)

Two of these designs are worth studying in detail: AlexNet, which started the era, and VGG, which made depth a clean design rule.

### 1.2 AlexNet: the 2012 breakthrough
![AlexNet layer stack: 5 conv layers, two 4096 FC layers and softmax](diagrams/03-alexnet.svg)

Before 2012, training deep CNNs on large real-world datasets seemed nearly impossible, and hand-crafted features dominated vision. **ImageNet** changed the situation: over 15 million labelled images, with the ILSVRC subset giving 1.2 million training images across 1,000 categories, a big-data test on which deep networks could finally prove themselves.

**Structure.** AlexNet has eight learned layers: five convolutional layers extract features hierarchically (max pooling after key stages, feature depth growing with depth), followed by two 4096-unit dense layers and a 1000-way softmax. It has 60 million parameters, 650 thousand neurons and about 630 million connections.

**Three ideas made it trainable and accurate.**
- **ReLU**, $f(x) = \max(0, x)$, replaced saturating tanh and sigmoid. Because it does not saturate for positive inputs, gradients flow cleanly (the Week 1 vanishing-gradient fix); in the paper's trials it trained 6 times faster than tanh.
- **Dropout** with $p = 0.5$ in the first two dense layers zeroes half the hidden units each iteration, which counters overfitting with 60 million parameters by forcing redundant, robust features.
- **Augmentation and normalisation.** Random $224 \times 224$ crops from $256 \times 256$ images plus horizontal flips multiplied the training patches by 2048; PCA-based colour jitter added RGB variation; at test time predictions were averaged over ten crops. **Local Response Normalisation** encouraged competition between neighbouring channels. Augmentation and LRN together cut top-1 error by about 2.4%.

**Engineering and result.** Training used SGD with momentum on two NVIDIA GPUs for about a week. At ILSVRC 2012, AlexNet reached a top-5 error of 15.3% against about 26% for the runner-up, a margin of 10.8 percentage points that made hand-crafted features redundant almost overnight. Its layout seeded VGG's depth, GoogLeNet's parallel efficiency and ResNet's skips, and it normalised GPU training and fine-tuning of pre-trained models (Week 2).

AlexNet left an open question: should networks be wider or deeper? VGG answered with a rule.

### 1.3 VGG: depth through uniform 3x3 filters
![One 7x7 filter versus three stacked 3x3 filters](diagrams/04-vgg-stacked-filters.svg)

VGG was proposed by Karen Simonyan and Andrew Zisserman of Oxford's Visual Geometry Group for ILSVRC 2014, where it took first place in localisation and second in classification. Its philosophy: eliminate large kernels such as AlexNet's $11 \times 11$ filters, and let depth, not filter size, drive accuracy.

The arithmetic explains why. Count weights per channel. One $7 \times 7$ filter has $7 \times 7 = 49$ weights. Three stacked $3 \times 3$ filters cover exactly the same $7 \times 7$ receptive field and have $3 \times 9 = 27$ weights, which is $(49 - 27)/49 \approx 45\%$ fewer. In addition, each $3 \times 3$ layer carries its own ReLU, so the stack has three non-linearities instead of one and learns more complex representations.

![VGG-16 five conv stages and three FC layers](diagrams/05-vgg-architecture.svg)

The repeating unit is the **VGG block**: stacks of $3 \times 3$ convolution plus ReLU, then a $2 \times 2$ max-pool. After each pooling stage the channels double: 64, 128, 256, 512. The variants differ only in depth:

| Variant | Conv layers | FC layers | Parameters |
| --- | --- | --- | --- |
| VGG-11 | 8 | 3 | minimal baseline |
| VGG-16 | 13 | 3 | 138M |
| VGG-19 | 16 | 3 | 144M |

All share five conv stages, three dense layers and a softmax. VGG-19 adds three conv layers in the deeper blocks for only a minor accuracy gain, but memory use rises and training and inference slow down. Diminishing returns make VGG-16 the production sweet spot.

**Training recipe.** Mini-batch SGD with batch size 256 and momentum 0.9; initial learning rate 0.01, halved whenever validation accuracy plateaus; L2 weight decay of $5 \times 10^{-4}$; dropout 0.5 on the 4096-unit dense layers; multi-scale training (scales drawn between 256 and 512, flips, RGB shifts) to force scale-invariant features. Deep networks initialise poorly, so a shallow VGG-11 was trained first and its weights seeded the deeper models.

![Top-5 error of AlexNet, VGG and ResNet](diagrams/06-top5-error-timeline.svg)

**Where it sits in the timeline.** Top-5 errors: AlexNet 15.3% (2012, $11 \times 11$ filters, 60M parameters); VGG 7.3% as runner-up (2014); GoogLeNet won in 2014 with only 6.8M parameters across 22 Inception layers; ResNet 3.57% (2015).

**Uses and price.** Trained on ImageNet, VGG's early layers encode generic edges, shapes and textures, so it is a strong universal feature extractor. As in Week 2, freeze the conv base for small datasets or unfreeze the later blocks and retrain at a low learning rate. It serves as the backbone of Faster R-CNN (VGG-16), and is used in tumour detection, face recognition, neural style transfer (intermediate feature maps act as a perceptual loss), satellite land-use classification and industrial quality checks. The price is about 140 million parameters, heavy GPU memory and slow inference. Note that the 45% saving applies per filter stack; VGG overall is still huge, largely because of its dense layers.

That completes the question "what is in the picture?". The next part asks where.

## Part 2: Detection with YOLO

### 2.1 From many passes to one pass
![Two-stage detector pipeline versus single-pass YOLO](diagrams/07-two-stage-vs-yolo.svg)

Classification gives one label per image, but a street photo contains many objects, and we need a box around each. **Two-stage detectors** such as R-CNN first propose thousands of candidate regions, then run a heavy CNN classifier on every proposal. They are accurate but slow, hard to optimise end to end and unsuited to real-time robotics. Think of a slow jigsaw, checking one piece at a time.

**YOLO (You Only Look Once)** treats detection as one regression problem: a single convolutional network sees the whole image in one forward pass and maps raw pixels straight to bounding boxes and class probabilities. It opens with a $7 \times 7$, stride-2 convolution, continues with a conv stack, and ends with two dense layers that output the detections. Base YOLO runs at 45 frames per second and the lightweight Fast YOLO at 155. Because it sees the whole image, global context sharply reduces false positives on background.

### 2.2 The grid and what each cell predicts
![YOLO 7x7 grid with the responsible cell for an object centre](diagrams/08-yolo-grid.svg)

YOLO divides the image into an $S \times S$ grid, and responsibility is absolute: the cell that contains an object's centre is solely responsible for detecting it. Each cell predicts $B$ boxes, and each box carries five values:

- $x, y$: the box centre, relative to the cell;
- $w, h$: width and height, relative to the whole image;
- **confidence** $= P(\text{object}) \times \text{IoU}$ with the true box (0 means nothing there, 1 means certain and perfectly aligned).

Each cell also predicts conditional class probabilities for every category. Confidence therefore mixes "is something here" and "is the box tight"; it does not say whether the class is right.

![YOLOv1 output tensor 7x7x30 broken into boxes and class probabilities](diagrams/09-yolo-output-tensor.svg)

For YOLOv1 (7x7 grid, 20 PASCAL VOC classes, $B = 2$), everything is packed into one output tensor of size $7 \times 7 \times 30$, because per cell there are $2 \times 5 = 10$ box values plus 20 class probabilities, $10 + 20 = 30$. The whole scene is decoded in one forward pass.

### 2.3 Training loss and cleaning up the output
The loss has three parts, weighted so that training behaves well:

| Part | Detail | Weight |
| --- | --- | --- |
| Localisation | MSE on $x, y, w, h$ (square roots of $w$ and $h$ balance small and large boxes) | $\lambda_{coord} = 5$ |
| Confidence, cells with an object | Objectness loss | $\lambda_{obj} = 1$ |
| Confidence, empty cells | Lower weight, because most cells are empty and would otherwise dominate | $\lambda_{noobj} = 0.5$ |
| Classification | Conditional class probabilities, for responsible cells only | n/a |

The raw output contains many overlapping boxes, so a clean-up step called **Non-Maximum Suppression (NMS)** follows. Like many people shouting the same answer, keep the most confident and ignore duplicates.

![Confidence filtering and non-maximum suppression keep the best box](diagrams/10-yolo-nms.svg)

```mermaid
flowchart LR
  A[Image] --> B[CNN: 7x7x30 tensor] --> C[Drop boxes below confidence threshold] --> D[Sort by confidence] --> E[NMS: remove boxes with IoU > 0.5] --> F[Final detections]
```

NMS discards boxes below a confidence threshold, sorts the rest from highest to lowest confidence, and removes boxes whose IoU with a higher-confidence box exceeds 0.5. IoU is defined in the next section, since it also measures whether a detection is correct.

### 2.4 Limits and the versions that fixed them
YOLOv1 has four structural limits, and each drove a later version:

| Limitation | Why it happens | Later fix |
| --- | --- | --- |
| Small objects | Progressive downsampling erases fine detail, so targets smaller than a cell are missed | v3 feature pyramids |
| Crowded scenes | Each cell predicts a fixed number of boxes and one class, so overlapping targets are missed | later versions |
| Unusual aspect ratios | Shapes unseen in training localise poorly | v2 anchor boxes |
| MSE localisation | Small and large deviations are treated alike, hurting tiny targets, especially at cell boundaries | later versions |

Version history: v1 (2016) proved 45 FPS single-pass regression on a $7 \times 7$ grid. v2 (2017, YOLO9000) added anchor boxes, batch normalisation and multi-scale training. v3 (2018) used the Darknet-53 backbone, predicted at three resolutions and switched to binary cross-entropy for multi-label classification, greatly improving small objects. v4 and v5 (2020) brought Cross Stage Partial (CSPNet) backbones, mosaic augmentation and refined NMS, with v5 being a PyTorch implementation. v8 is anchor-free with a unified command-line and API.

Resolution also trades against speed: higher input resolution catches smaller objects but lowers FPS, and the grid struggles when small objects are tightly grouped.

### 2.5 Measuring a detector: IoU, precision, recall and mAP
![Intersection over union worked example and mAP thresholds](diagrams/11-iou-and-map.svg)

A box counts as correct only if it overlaps the true object enough, not merely if it is nearby. **Intersection over Union** measures that:

$$\text{IoU} = \frac{\text{area of overlap}}{\text{area of union}}$$

It runs from 0 (no overlap) to 1 (perfect). Illustrative numbers: two $4 \times 4$ boxes (area 16 each) shifted by 1 unit overlap in $3 \times 4 = 12$ units, so the union is $16 + 16 - 12 = 20$ and IoU $= 12/20 = 0.60$; shifted by 2 units, overlap is 8, union is 24 and IoU $\approx 0.33$. Production pipelines usually require IoU $\ge 0.5$ for a true detection.

**Precision** is the fraction of detections that are correct (it reflects false alarms); **recall** is the fraction of real objects that were found (it reflects misses), the same ideas as Week 2. **Mean Average Precision** combines them: **mAP50** scores at the lenient IoU threshold of 0.5, while **mAP50-95** averages across thresholds from 0.5 to 0.95 and so demands tight boxes; it is therefore stricter and normally the lower number.

In production the cycle is: raw pixels, forward pass, filter low-confidence boxes, NMS, score boxes against the IoU threshold, then refine the model and repeat. Robotics and medical imaging tighten the threshold toward 0.95, because small box errors can be catastrophic. Detection is deployed in autonomous vehicles (pedestrians, traffic signs), medical imaging (tumours, lesions), manufacturing (sub-millisecond defect checks), retail (checkout, inventory), security (crowds, intrusion) and sports analytics (players, ball, key events).

A box says where an object is roughly. When exact outlines matter, as in medicine, we need a label for every pixel.

## Part 3: Segmentation with U-Net

### 3.1 From boxes to pixels
![U-Net encoder, bottleneck, decoder and skip connections](diagrams/12-unet.svg)

A surgeon does not need "there is a tumour in this image"; they need to know which pixel is healthy tissue and which is disease. **Semantic segmentation** is dense, pixel-level prediction: the output mask has the same spatial size as the input. Biomedical datasets often contain only tens of annotated images. Earlier approaches used sliding-window networks that classified one local patch at a time, which was very slow and discarded global context. **U-Net** replaces that with a single end-to-end encoder-decoder pass that captures context and outputs a complete mask.

### 3.2 The U shape
The network is shaped like a "U":

- **Contracting path (encoder, "what").** Repeated $3 \times 3$ convolution plus ReLU and $2 \times 2$ max pooling halve the spatial size and double the channels, from 64 up to 1024 at the bottom (the bridge or bottleneck). This captures context.
- **Expanding path (decoder, "where").** Transposed convolutions upsample back toward the original resolution, recovering position. Convolutions are unpadded, so the output map is slightly smaller than the input tile. A final $1 \times 1$ convolution maps the features to the class channels, giving the mask.
- **Skip connections.** Downsampling inevitably loses fine detail. At each resolution level, the high-resolution encoder feature maps are copied and concatenated into the matching decoder layer, so the decoder can draw accurate boundaries.

### 3.3 Making a few labels go a long way
U-Net pioneered aggressive augmentation: **elastic deformations** (smooth random warps that mimic variation in organic tissue), plus rotations and flips. A **weighted loss** gives higher penalties to border pixels, which forces clean separation of closely packed cells. The loop is: augment the annotated images, forward pass, score with the weighted loss, backpropagate, repeat.

![Classification, detection and segmentation outputs compared](diagrams/13-task-comparison.svg)

| Task | Output | Model |
| --- | --- | --- |
| Classification | One label per image | VGG, AlexNet |
| Detection | Boxes with labels | YOLO |
| Segmentation | A label per pixel | U-Net |

## How the pieces connect
Stacking layers alone stalls past about twenty, so small filters, Inception modules, skip connections and dense blocks were needed to let networks grow and still train. YOLO showed that one pass beats many, with its limits driving anchors, pyramids and anchor-free heads. U-Net shows the shared lesson of downsampling: it learns context but loses position, so skip connections hand fine spatial detail back to the layers that decide. Week 4 moves to data with order, where the structural fix is different again.

## Common mistakes
- Thinking ResNet's skip connections add more filters; they let gradients bypass layers and fix degradation in very deep networks.
- Quoting AlexNet's 10.8-point margin as top-1 error; it is top-5 (15.3% against about 26%).
- Concluding VGG is small because $3 \times 3$ stacks save weights; VGG is still about 140M parameters, mostly in dense layers.
- Treating YOLO confidence as class correctness; it is objectness times IoU.
- Expecting mAP50-95 to exceed mAP50; it averages stricter thresholds.
- Mixing up skips: ResNet adds features, U-Net concatenates them.

## Quick recall
**Q:** What was AlexNet's ILSVRC 2012 top-5 error? **A:** 15.3%, vs about 26% for the runner-up.
**Q:** Why use three 3x3 filters instead of one 7x7? **A:** Same $7 \times 7$ receptive field with 27 vs 49 parameters per channel (45% fewer) and three ReLUs.
**Q:** Parameters of VGG-16 vs VGG-19? **A:** 138M vs 144M; 13 vs 16 conv layers.
**Q:** What problem did ResNet solve? **A:** Accuracy degradation past about 20 layers, via skip connections; 152 layers, 3.57% top-5 error.
**Q:** Which YOLO cell detects an object? **A:** The one containing the object's centre.
**Q:** YOLOv1 output tensor and confidence definition? **A:** $7 \times 7 \times 30$; confidence $= P(\text{object}) \times \text{IoU}$.
**Q:** What does NMS do? **A:** Drops low-confidence boxes, sorts by confidence, removes overlapping boxes with IoU above 0.5.
**Q:** Why does U-Net need skip connections? **A:** Downsampling loses fine detail; copying encoder features to the decoder restores sharp boundaries.

## One-line summary
CNN design progressed from LeNet and AlexNet (GPUs, ReLU, dropout) through VGG's uniform 3x3 depth to ResNet's skips; YOLO detects in one pass using grids, IoU and NMS, and U-Net segments pixels with an encoder-decoder and skip connections.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**CNN Evolution - `L-A-V-G-R` ("Let All Vision Grow Resilient")**
- **L**eNet-5: digits, the blueprint Conv, Pool, FC.
- **A**lexNet (2012): **A**ccelerated on GPUs + ReLU + Dropout (15.3% top-5 error).
- **V**GG (2014): **V**ery uniform **3x3** convs stacked deep (3 of 3x3 = 7x7 field, 45% fewer params).
- **G**oogLeNet (2014): **G**rouped parallel 1x1, 3x3, 5x5 Inception branches.
- **R**esNet (2015): **R**esidual skip connections ($F(x) + x$) defeat degradation at 152 layers.

**YOLO Detection Pipeline - `G-I-N` ("Grid, IoU, NMS")**
- **G**rid cells: image split into $S \times S$ ($7 \times 7$); the cell holding the object's **centre** predicts it.
- **I**oU confidence: $\text{Confidence} = P(\text{object}) \times \text{IoU}$ measures box certainty.
- **N**MS cleanup: drop low-confidence boxes, sort, suppress overlaps with $\text{IoU} > 0.5$.

**U-Net Segmentation - `C-U-S-P` ("Contract, Upsample, Skip, Pixel-mask")**
- **C**ontracting path (encoder): downsamples to capture **"what"** (context).
- **U**psampling path (decoder): transposed convs recover **"where"** (location).
- **S**kip connections: **concatenate** high-res encoder maps to restore sharp boundaries.
- **P**ixel-mask output: final $1 \times 1$ conv assigns a class label to every pixel.

---

### Catchy Acronyms & Visual Hooks

| Concept | Memory Hook | Key Fact |
| --- | --- | --- |
| **ResNet vs. U-Net Skips** | **R**esNet **A**dds (`+`), **U**-Net **C**oncats | ResNet: $F(x) + x$ (element-wise); U-Net: `[encoder, decoder]` |
| **YOLO vs. Faster R-CNN** | **Y**OLO = **Y**ou **O**nly **L**ook **O**nce (1-stage) | Fast real-time grid regression vs. two-stage region proposals |
| **VGG 3x3 Trick** | **3** of **3x3** = **27** < **49** | Same $7 \times 7$ receptive field, 45% fewer weights, 3x ReLUs |
| **U-Net Small Data** | **E**lastic + **B**order **W**eights | Elastic warps mimic tissue; border penalty separates touching cells |

**Quick Memory Rules:**
- **Centre-Cell Rule (YOLO):** *No centre, no detection*: only the grid cell containing the object's centre is responsible.
- **1x1 Conv Rule:** *Channel mixer, spatial preserver*: used in Inception branches and in U-Net's final layer that maps features to class masks.
- **Degradation is not vanishing gradient:** ResNet's skip connections address the accuracy drop in networks deeper than about 20 layers and also let gradients flow.
