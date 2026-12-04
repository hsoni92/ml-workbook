# Module 3: CNN Architectures for Image Classification & YOLO

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Eight topics in three parts, following the module's five lessons. Each part assumes the one before it.
- **Part A.** Evolution of CNN architectures and AlexNet — Lesson 1
  - **1.** Introduction to CNN architectures
  - **2.** AlexNet — architecture, ReLU, dropout, the ImageNet breakthrough
- **Part B.** VGG networks: deep CNN design and transfer learning — Lesson 2
  - **3.** VGG (Part 1) — deeper networks, 3×3 filters, architecture design
  - **4.** VGG (Part 2) — VGG-16 vs VGG-19, computational cost, transfer learning
- **Part C.** YOLO and U-Net — Lessons 3, 4 and 5
  - **5.** Introduction to YOLO
  - **6.** YOLO architecture and working mechanism
  - **7.** YOLO applications
  - **8.** U-Net

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
This module traces how convolutional networks went from reading handwritten digits to outperforming
human vision, and then beyond classification into detection and segmentation.
It traces the evolution from LeNet-5 to EfficientNet, studies AlexNet and VGG in depth, turns to YOLO — the single-
shot detector that reframed object detection as one regression pass — and closes with U-Net, the encoder–
decoder that delivers pixel-level segmentation from scarce medical data. One idea runs through all eight topics:
each architecture solved the bottleneck the previous one exposed — vanishing gradients, parameter cost,
detection speed, lost resolution — and the fixes are structural, not merely deeper.

### Learning objectives
By the end of this module, you will be able to:
1. Trace the evolution of CNN architectures and explain what LeNet-5, AlexNet, VGG, GoogLeNet, ResNet, DenseNet and EfficientNet each contributed.
2. Explain AlexNet's layer structure and why ReLU, dropout and data augmentation made its 2012 result a turning point.
3. Analyse why stacked 3×3 filters outperform large kernels, compare VGG-16 with VGG-19, and deploy pre- trained VGG for transfer learning.
4. Describe YOLO's grid-based single-pass detection, its bounding-box and confidence formulation, loss function, NMS post-processing and evolution.
5. Evaluate detectors with IoU, precision, recall and mAP, and explain how U-Net's encoder–decoder and skip connections achieve pixel-level segmentation.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | LeNet-5 to EfficientNet — what each architecture solved | 1 · Evolution and AlexNet | LO 1 |
| 2 | AlexNet's anatomy, ReLU, dropout, augmentation, the 2012 margin | 1 · Evolution and AlexNet | LO 2 |
| 3 | Why 3×3, the VGG block, the training regime, applications | 2 · VGG networks | LO 3 |
| 4 | VGG-16 vs VGG-19, cost, the CNN timeline, transfer learning | 2 · VGG networks | LO 3 |
| 5 | Two-stage vs single-shot, the grid, performance, loss, v1 to v8 | 3 · Introduction to YOLO | LO 4 |
| 6 | Boxes, confidence, the 7×7×30 tensor, loss weights, NMS, limitations | 3 · Introduction to YOLO | LO 4 |
| 7 | IoU, precision, recall, mAP, the inference loop, deployments | 4 · YOLO applications | LO 5 |
| 8 | Encoder–decoder, skip connections, elastic augmentation, weighted loss | 5 · U-Net | LO 5 |

## Introduction to CNN Architectures

### Part A: Evolution of CNN Architectures and Alexnet — Lesson 1
*Topic 1 of 8 · Serves learning objective 1*

### An architectural revolution
Faster computers helped, but the leap was architectural — a sequence of designs, each solving the bottleneck the
previous one had exposed.

### LeNet-5 and AlexNet
Created by Yann LeCun's team for handwritten digit and document recognition, LeNet-5 set the blueprint every
modern CNN still honours: two convolutional layers for spatial features, interleaved with two pooling layers for
downsampling, and a fully connected layer for classification. Progress then stalled until 2012, when AlexNet
shattered the ILSVRC benchmarks by scaling the formula on GPUs, introducing ReLU to mitigate vanishing
gradients in deeper layers, dropout against overfitting, and an eight-layer network of 60 million parameters.

### VGG, GoogLeNet and ResNet
VGGNet (2014) argued for depth through uniformity: discard large, diverse filters and stack 3×3 convolutions,
simulating large receptive fields with more non-linearity and fewer parameters. GoogLeNet pursued structural
intelligence with the Inception module — 1×1, 3×3 and 5×5 convolutions run in parallel and concatenated,
approximating sparse connectivity with dense filter banks — reaching 22 layers with far fewer parameters than
AlexNet. Past about 20 layers accuracy degraded, and ResNet (2015) answered with the skip connection, letting
gradients bypass layers: 152 layers deep, it won ILSVRC with a top-5 error of 3.57%.
> *FROM DIGIT READER TO SUPERHUMAN CLASSIFIER — THE EVOLUTION OF CNN ARCHITECTURES*
LeNet-5                               AlexNet · 2012                 VGG · 2014                         GoogLeNet · 2014                         ResNet · 2015                  DenseNet · EfficientNet
LeCun · 2 conv, 2 pool, 1 FC               8 layers · 60M params           uniform 3×3 stacks                     22 layers · Inception             152 layers · skip connections        feature reuse · compound
the blueprint                        ReLU, dropout, GPUs             depth as the driver                 1×1, 3×3, 5×5 in parallel                 3.57% top-5 error                      scaling
WH AT EACHONESO LV ED
AlexNet                     progress had stalled                     scale on GPUs; ReLU mitigates vanishing gradients; dropout against overfitting
VGG                         how to go deeper                         replace large filters with stacked uniform 3×3 — large receptive fields, more non-linearity, fewer parameters
GoogLeNet                   depth without cost                       Inception module approximates sparse connectivity with dense parallel filter banks — far fewer parameters than AlexNet
ResNet                      accuracy fell past ~20 layers            skip connections let gradients flow straight backward, bypassing layers
DenseNet                    feature reuse                            every layer connected to every later layer in a dense block — L(L+1)/2 connections; growth rate k; transition layers
EfficientNet                naive one-dimensional scaling            compound scaling of width, depth and resolution together, from a NAS-derived baseline with coefficient φ
The shift: from raw depth to structural connection — Inception modules, skip layers, dense blocks — enabled by GPUs and ImageNet
*Figure 1.1 The timeline of architectures and the specific problem each one solved.*

### DenseNet and EfficientNet
DenseNet (Huang and colleagues) links every layer to every later layer within a dense block — L(L + 1)/2
connections — so each layer receives all preceding feature maps and passes its own onward, maximising reuse
and significantly alleviating vanishing gradients with fewer parameters. EfficientNet (Tan and Le) replaced naive
one-dimensional scaling with compound scaling of width, depth and resolution together, from a baseline found by
neural architecture search and governed by the coefficient φ.

### The pattern
Innovation shifted from raw depth to elegant structural connections — Inception modules, skip layers, dense
blocks — enabled by GPU parallelism and large datasets such as ImageNet.

## Alexnet
AlexNet — Architecture, ReLU, Dropout, the ImageNet

### Breakthrough
*Topic 2 of 8 · Serves Learning Objective 2*

### Why 2012 was different
Before 2012, training deep CNNs on large real-world datasets seemed nearly impossible, and hand-crafted
features dominated vision. ImageNet changed that: over 15 million labelled images, with the ILSVRC subset of 1.2
million training images across 1,000 categories creating a big-data stress test on which deep architectures could
finally prove themselves.
Anatomy
AlexNet has eight learnt layers. Five convolutional layers extract features hierarchically, with max-pooling after key
stages for spatial downsampling and feature depth increasing with depth; the representations funnel into two
4096-unit dense layers and a final 1000-way softmax classifier.
> *ALEXNET — EIGHTLEARNTL AY ERS , THREEINNO VAT IONS , ONEHISTORICMARGIN*
AN AT OMY · convolutionalstack → denseheads
conv 1                      conv 2                       conv 3                 conv 4                     conv 5                    FC 4096                  FC 4096                 softmax 1000
max-pooling after key conv stages · feature depth grows with depth · 60M parameters · 650K neurons · ~630M connections
> *Re LU DROPOUT p = 0.5 DATA AU GME NTAT ION + LRN*
f(x) = max(0, x) — no saturation in the positive                       in the first two FC layers, half the hidden                              random 224×224 crops from 256×256 and flips
regime; trained 6× faster than tanh in the                             units zeroed each iteration — robust,                                    — ×2048 patches; PCA colour jitter; ten-crop
paper’s trials                                                         redundant features, no fragile co-adaptation                             test averaging; local response normalisation
THE SETUP THERESU LT · ILSVRC2012
ImageNet: 15M+ labelled images; ILSVRC subset of 1.2M
training images across 1,000 categories
top-5 error 15.3%                         vs ~26% runner-up — a 10.8-point margin
SGD with momentum on two NVIDIA GPUs for about a week
hand-crafted features made redundant overnight; augmentation + LRN cut top-1 error by ~2.4%
Legacy: seeded VGG’s depth, GoogLeNet’s parallel efficiency, ResNet’s skips — and normalised GPU training and transfer learning
*Figure 2.1 The eight layers, the three innovations, the engineering scale, and the result that launched the modern era.*

### ReLU and dropout
Replacing saturating tanh and sigmoid with the Rectified Linear Unit, f(x) = max(0, x), was a critical breakthrough:
in the paper's trials ReLU trained six times faster than tanh, because it does not saturate in the positive regime, so
gradients flow cleanly and complex input normalisation is unnecessary. With 60 million parameters, overfitting
was a serious threat, so dropout at p = 0.5 was applied inside the first two fully connected layers, zeroing half the
hidden units each iteration and forcing robust, redundant features rather than fragile co-adaptations.

### Data augmentation and normalisation
Random horizontal reflections and random 224×224 crops from 256×256 images multiplied the training patches
by 2048; PCA-based colour jittering added RGB variance; at test time predictions were averaged over ten crops;
and Local Response Normalisation encouraged lateral inhibition between channels. Together augmentation and
LRN cut top-1 error by roughly 2.4%.

### The engineering, the result, the legacy
The network held 650 thousand neurons and about 630 million connections, trained by SGD with momentum
across two NVIDIA GPUs for roughly a week. It won ILSVRC 2012 with a top-5 error of 15.3% against a runner-up
near 26% — a 10.8-point margin that made hand-crafted feature engineering redundant overnight. Its layout
seeded VGG's depth, GoogLeNet's parallel efficiency and ResNet's skip connections, and normalised both GPU
training and fine-tuning large pre-trained models.

## Vgg (Part 1)

### Part B: Vgg Networks: Deep CNN Design and Transfer Learning — Lesson 2
VGG (Part 1) — Deeper Networks, 3×3 Filters, Architecture
Design
*Topic 3 of 8 · Serves learning objective 3*
Is bigger always better?
AlexNet left open whether to go wider or deeper. In 2014 Oxford's team threw out large, hand-tuned filters and
replaced them with the smallest odd kernel. At ILSVRC 2014 VGG took first place in localisation and second in
classification, confirming that a depth-first, uniform design was the way forward.

### Why 3×3 filters
A single 7×7 filter needs 49 parameters per channel. Three stacked 3×3 filters cover exactly the same 7×7
receptive field with only 27 — a 45% reduction. More importantly, each 3×3 layer carries its own ReLU, so the
network learns far more complex, highly non-linear representations at every stage.
> *WHYTHESMALLESTODDKERNEL — VGG ’ S3 × 3FI LT ERS , ITSB LO CK , ANDITSTRAININGDISCIPLINE*
ONE7 × 7FI LT ERTHE VG GB LO CK
=                                                              64                  128             256                 512               512
49 parameters
per channel                                                                          stacks of 3×3 conv + ReLU, then 2×2 max-pool; channels double after each pool
3 × 3×3 = 27 parameters
same 7×7 receptive field · 45% fewer · three ReLUs          VGG-11: 8 conv + 3 FC · VGG-16: 13 + 3 · VGG-19: 16 + 3
> *TRAININGVGG · RIGOURASIMPO RTA NTASDEPTH*
> *OPTIMISER DROPOUT 0.5 PROGRESSIVEIN IT MU LT I - SCALE*
mini-batch SGD, momentum 0.9,                         protects the high-parameter                           train a shallow VGG-11 first;                        random resizing, flips, RGB
L2 weight decay                                       fully connected layers                                its weights seed deeper models                       shifts → scale-invariant features
BEYOND IMAGENET
ILSVRC 2014: first in localisation, second in classification · ~140M parameters — heavy on memory and inference, yet the universal feature extractor
tumour detection · Faster R-CNN backbone (VGG-16) · face recognition · neural style transfer (perceptual loss) · satellite land-use classification
*Figure 3.1 The 3×3 arithmetic, the VGG block with its doubling channels, the three variants, the training discipline and where VGG is deployed.*

### The VGG block
The uniform approach produced the VGG block, the network's repeating unit. After each 2×2 max-pooling stage
the number of channels doubles — 64, 128, 256, then 512 — building ever richer feature maps. The blueprint
yielded VGG-11 (8 convolutional and 3 fully connected layers, the minimal baseline), VGG-16 (13 convolutional
and 3 dense) and VGG-19 (16 convolutional layers).

### Training discipline
Millions of parameters were optimised with mini-batch gradient descent at momentum 0.9 and L2 weight decay;
the large fully connected layers were protected by dropout at 0.5. Because deep networks initialise poorly, a
shallow VGG-11 was trained first and its weights seeded the deeper models. Multi-scale training — random
resizing, horizontal flips and RGB colour shifts — forced scale-invariant features.

### Beyond ImageNet, and the price of simplicity
VGG's uniform convolutional layers are exceptional universal feature extractors: freeze the base to extract
features for small datasets, or unfreeze later blocks and retrain at a small learning rate. It powers tumour
detection, the VGG-16 backbone in Faster R-CNN, face recognition, neural style transfer — where intermediate
feature maps act as a perceptual loss, typically without batch normalisation — and satellite land-use
classification. The price: roughly 140 million parameters, heavy GPU memory and slow inference.

## Vgg (Part 2)
VGG (Part 2) — VGG-16 vs VGG-19, Computational Cost,

### Transfer Learning
*Topic 4 of 8 · Serves Learning Objective 3*

### The Oxford breakthrough
VGG was proposed by Karen Simonyan and Andrew Zisserman of Oxford's Visual Geometry Group for ILSVRC
2014. Its philosophy was to eliminate massive kernels such as AlexNet's 11×11 filters and replace them with deep
stacks of uniform 3×3 filters: depth, not filter size, drives accuracy.

### VGG-16 versus VGG-19
Both share the same foundation: five convolutional stages, three fully connected layers and a softmax classifier.
The divergence is purely depth. VGG-16 holds 13 convolutional layers and 138 million parameters; VGG-19 adds
three more convolutional layers in the deeper blocks, reaching 16 and 144 million. The extra depth yields only a
minor accuracy gain but a direct spike in memory and slower training and inference — a law of diminishing returns
that makes VGG-16 the production sweet spot.
> *VGG-16 VERSUS VGG-19 — DIMINISHING RETURNS, AND VGG’S PLACE IN THE TIMELINE*
SHAREDFOUN DAT ION five conv stages → three FC layers → softmax HOW VG G WA STRAINED
mini-batch SGD · batch 256 · momentum 0.9
VGG-16                       VGG-19
learning rate 0.01, halved when validation plateaus
conv layers                            13                           16
L2 weight decay 5 × 10⁻⁴ · dropout 0.5 on the 4096-unit layers
parameters                             138M                         144M
flips, RGB shifts, scales drawn between 256 and 512
accuracy                               near-identical               marginally higher
cost                                   the sweet spot               more memory, slower
> *THE CNN TIMELINE — TOP-5 ERROR ON ILSVRC*
2012 · AlexNet                                           2014 · VGG                                  2014 · GoogLeNet                                                 2015 · ResNet
11×11 filters, 5 conv, 60M                              16–19 layers · runner-up                       22 layers · 6.8M · winner                                    152 layers · skip connections
15.3%                                                 7.3%                                         efficiency                                                       3.57%
WHY VGG ENDURES
> *BENCHMARK                                                            TEACHING MODEL                                                     BACKBONE*
the standard for comparing new                                       uniform, modular — ideal for                                       default feature extractor for
architectures and transfer frameworks                                mastering CNN mechanics                                            pipelines such as Faster R-CNN
*Figure 4.1 The two variants side by side, the training recipe, VGG's place in the CNN timeline, and why it endures.*

### How VGG was trained
Stable convergence needed a disciplined regime: mini-batch SGD with batch size 256 and momentum 0.9; an
initial learning rate of 0.01 halved whenever validation accuracy plateaued; L2 weight decay of 5×10⁻⁴ on all
parameters; dropout at 0.5 on the 4096-unit dense layers; and multi-scale training with flips, RGB shifts and scales
drawn between 256 and 512.

### VGG in the CNN timeline
AlexNet (2012) won ILSVRC with 15.3% top-5 error using 11×11 filters and 60 million parameters. VGG (2014) cut
the error to 7.3% as runner-up, while GoogLeNet won that year with only 6.8 million parameters across 22
Inception layers. ResNet (2015) used residual skip connections to reach 152 layers and 3.57%.

### Transfer learning
Trained on ImageNet's 1.2 million photos across 1,000 categories, VGG's early layers encode generic edges,
shapes and textures. Feature extraction freezes the convolutional base and trains a new classifier — ideal for
small datasets; fine-tuning unfreezes the later blocks and retrains them at a very low rate. Both are used in
medical imaging, art generation and industrial quality assurance.

## Introduction to Yolo

### Part C: Yolo and U-Net — Lessons 3, 4 and 5
*Topic 5 of 8 · Serves learning objective 4*

### The slow jigsaw
Two-stage detectors such as R-CNN first propose thousands of candidate locations, then run a heavy CNN
classifier over every proposal — accurate, but slow, hard to optimise end-to-end and useless for real-time robotics.

### One network, one pass
You Only Look Once reframes detection as a single unified regression problem: one convolutional network
processes the entire image in one forward pass, mapping raw pixels straight to bounding boxes and class
probabilities. A stack of convolutions — opening with a 7×7, stride-2 layer — feeds two fully connected layers that
output the detections.
> *YOUON LY LO OKONCE — ONENETWORK , ONE PA SS , BOXESANDCLASSESTOGETHER*
> *TWO - S TAG E · R - CNNSINGLE - SH OT · YO LO*
propose thousands of regions                     classify each proposal with a CNN                             image            7×7 stride-2 conv → conv stack             2 FC layers   boxes + classes
accurate but slow — a bottleneck impossible to optimise end-to-end or deploy in real time                          detection as one regression problem: pixels → bounding boxes and class probabilities in one forward pass
INSIDE THE GRID
S × S grid; each cell predicts a fixed number of boxes — centre x, y and width, height —
each with a confidence = P(object) × IoU with the true box, plus class probabilities
per cell: position-aware multi-object detection from one unified tensor
PERFORMANCE
> *base YOLO 45 FPS · Fast YOLO 155 FPS*
trade-offs: resolution vs speed · grouped small objects · strong on background (few false positives)
the cell holding the object’s centre owns it
> *THEMU LT I - COMPONENT LO SS · ANDTHERAPIDEVOLUTION*
localisation (√w, √h balance small and large boxes) · λ_coord = 5                                                  v1 2016: 7×7 grid, 45 FPS, PASCAL VOC 20 classes
confidence (“objectness”) · empty cells weighted λ_noobj = 0.5                                                     v2 2017 (YOLO9000): anchors, multi-scale, batch norm · v3: Darknet-53, pyramids
classification — precise category mapping                                                                          v4 2020: CSPNet + PANet + mosaic · v5 PyTorch · v8: anchor-free, segmentation, pose
*Figure 5.1 Two stages against one pass, the grid rule, the speed figures, the loss weights and the version history.*

### Inside the grid
YOLO divides the image into an S × S grid, and responsibility is absolute: the cell containing an object's centre is
solely responsible for detecting it. Each cell predicts a fixed number of boxes — centre, width and height
normalised to the cell — each with a confidence score equal to the probability that an object is present multiplied
by how closely the box overlaps the true object, plus class probabilities for every category.

### Performance and trade-offs
Base YOLO runs at 45 frames per second and the lightweight Fast YOLO at 155 — at and beyond the frame rates
of standard video. Higher input resolution captures smaller objects but lowers FPS; the grid struggles when small
objects are tightly grouped; and global context sharply reduces false positives on background.

### The loss, and the years since
Training combines a localisation loss on box coordinates, using square roots of width and height to balance small
and large objects and weighted by λ_coord = 5; a confidence loss that down-weights empty cells with λ_noobj =
0.5; and a classification loss. From v1's 7×7 grid on PASCAL VOC's 20 classes (2016) through YOLO9000's anchor
boxes, v3's Darknet-53 feature pyramids and v4's CSPNet and mosaic augmentation to Ultralytics' PyTorch v5 and
anchor-free v8, the evolution is traced in Figure 5.1.

## Yolo Architecture and Working Mechanism
*Topic 6 of 8 · Serves Learning Objective 4*

### Grid cells and the five values
Baseline YOLOv1 divides the image into a 7×7 grid, and the cell holding an object's centre owns its detection. Each
cell predicts B bounding boxes, every one defined by five values: x and y, the centre relative to the cell; w and h, the
width and height relative to the full image; and a confidence equal to the probability an object exists times the
Intersection over Union with the ground truth.

### The 7×7×30 tensor
The whole pipeline maps to one end-to-end architecture: the convolutional network outputs a single 7 × 7 × 30
tensor packing every box coordinate, confidence value and twenty conditional class probabilities into one block,
so the entire scene is decoded in a single forward pass.
> *INSIDETHEMECHANISM — FIVE VA LUESPERBOX , ONE7 × 7 × 30TENSOR , THENNMS*
> *E AC HBOUNDINGB OX = FIVE VA LU ESTHEOUTPUTTENSOR · YO LO v1*
x, y                   centre, relative to the cell           conf = 1: certain and
perfectly aligned
7 × 7 × 30
w, h                   size, relative to the image
B box predictions (5 values each) + 20 conditional class
conf = 0: nothing there
conf                   P(object) × IoU                                                                 probabilities per cell — the whole scene decoded in one pass
TRAINING · THEWEIGHTED LO SS
> *LOCALISATION                                            CONFIDENCE · object                           CONFIDENCE · no object                              CLASSIFICATION*
MSE on x, y, w, h                                       cells that hold an object                     empty cells — fewer false alarms                    conditional class probabilities
λ_coord = 5                                             λ_obj = 1                                     λ_noobj = 0.5                                       responsible cells only
> *AFTER INFERENCE · NON-MAXIMUM SUPPRESSION*
discard boxes below the confidence threshold                sort the rest, highest confidence first       drop overlapping boxes with IoU > 0.5                         clean final detections
> *FOURSTRUCTURALLIMI TAT IONS — ANDWH AT V2ANDV3DIDABOUTTHEM*
> *SMALLOBJE CT S CROWDED SCENES ASPE CT R AT IOSMSE LO CALIS AT ION*
coarse grid; down-sampling                              fixed boxes, one class per cell               unusual shapes localise poorly                      small and large deviations
erases fine detail → v3 pyramids                        — overlapping targets missed                  → v2 anchor boxes                                   treated alike; cell boundaries
*Figure 6.1 What each box carries, the output tensor, the weighted loss, the three NMS steps and the four structural limitations.*

### The weighted loss and NMS
The multi-part loss weights mean-squared localisation error on x, y, w and h by λ_coord = 5, penalises empty cells
by only λ_noobj = 0.5 to limit false alarms, weights cells that do contain an object by λ_obj = 1, and adds a
classification loss over the conditional class probabilities for responsible cells. After inference, Non-Maximum
Suppression discards predictions below a confidence threshold, sorts the rest from highest to lowest, and
removes overlapping boxes whose IoU exceeds 0.5.

### Four limitations
Small objects: progressive downsampling destroys fine detail, so targets smaller than a cell are missed. Crowded
scenes: each cell predicts a fixed number of boxes and one class, so overlapping targets cause systematic
misses. Aspect ratios: unusual shapes unseen in training localise poorly, partly fixed by YOLOv2's anchor boxes.
MSE localisation: small and large deviations are treated equally, hurting tiny targets, especially at cell boundaries.

### From v1 to v3
These challenges drove the evolution: v1 (2016) proved 45 FPS single-pass regression on a 7×7 grid; v2 (2017)
added anchor boxes, batch normalisation and multi-scale training; v3 (2018) predicted at three resolutions from a
feature-pyramid backbone and switched to binary cross-entropy for multi-label classification, greatly improving
small-object detection.

## Yolo Applications
*Topic 7 of 8 · Serves Learning Objective 5*

### From overlap to decisions
Intersection over Union is the ratio of the overlapping area to the total combined area of a predicted box and the
ground truth, from 0 for no overlap to 1 for a perfect match. A box is correct only if it overlaps enough, not merely
if it is nearby; production pipelines typically require IoU ≥ 0.5 to count a true detection.

### Precision, recall and mAP
Precision asks what fraction of all detections were correct — the false-alarm rate. Recall asks how many of the
real objects were found — the missed detections. Mean Average Precision combines them: mAP50 scores at the
lenient IoU threshold of 0.5, while mAP50-95 averages precision across thresholds from 0.5 to 0.95 and so
demands tight localisation.
> *FROMOVERLAPTODECISION — IoU , mA P, THEINFERENCE LO OPANDWHEREYO LO ISDEP LO YED*
> *INTERSECTION OVER UNION                                                                THREE METRICS*
PRECISION               of all detections made, the fraction that are correct — the false-alarm rate
truth
IoU =                               RECALL                  of all real objects, the fraction found — missed detections
overlap ÷
mAP50                   mean average precision at a lenient IoU threshold of 0.5
combined area
mAP50-95                averaged across thresholds 0.5 → 0.95 — demands tight localisation
predicted
0 = no overlap · 1 = perfect · correct if ≥ 0.5
> *THEFULLINFERENCE + E VA LU AT ION LO OP*
dataset & training                            forward pass                        filter low confidence                        NMS                         score vs IoU threshold         refine, loop back
robotics and medical imaging tighten the threshold toward 0.95 — small box deviations can be catastrophic
WHEREDETECTIONMEETSDEP LO YMENT
> *AUTONOMOUS VEHICLES                                                                MEDICAL IMAGING                                                           MANUFACTURING*
pedestrians, traffic signs at speed                                                tumours, lesions, anatomy in X-ray, MRI                                   sub-millisecond defect spotting
> *RETAIL                                                                             SECURITY                                                                  SPORTS ANALYTICS*
automated checkout, inventory                                                      crowds, intrusion, anomalies                                              players, ball, key events
*Figure 7.1 IoU as a decision, the three metrics, the inference and evaluation loop, and six deployment domains.*

### The inference and evaluation loop
In production IoU drives the whole cycle: dataset and training, then inference, filtering and evaluation, looping back
to refine the model. Raw pixels stream in, the network runs a forward pass, low-confidence results are filtered,
NMS suppresses duplicates, and surviving boxes are scored against the IoU threshold. In robotics and medical
imaging engineers tighten the threshold toward 0.95, because even minor box deviations could cause
catastrophic failures.
Versions in brief
v1 (2016) delivered 45 FPS on a GPU from a 7×7 grid; v2 added anchor boxes, batch normalisation and multi-scale
training; v3 placed three detection heads on Darknet-53; v4 and v5 (2020) brought Cross Stage Partial backbones,
mosaic augmentation and refined NMS; and Ultralytics' YOLOv8 is anchor-free with a unified CLI and API.

### Where detection meets deployment
Autonomous vehicles track pedestrians and traffic signs at speed; medical imaging flags tumours, lesions and
anatomical structures in X-rays and MRI scans; manufacturing lines use sub-millisecond latency to spot defects;
retail runs automated checkouts and inventory management; security powers crowd analysis, intrusion detection
and anomaly flagging; and sports analytics tracks players and the ball to recognise key events in broadcast
footage.

## U-Net
*Topic 8 of 8 · Serves Learning Objective 5*

### Which pixel is disease
A surgeon does not need "there is a tumour in this image"; they need to know which pixel is healthy tissue and
which is disease. Semantic segmentation demands dense pixel-level prediction, with the output mask the same
spatial size as the input — and biomedical datasets often hold only tens of annotated images.

### Why earlier approaches struggled
Early segmentation used sliding-window networks that classified local patches one at a time. That was very slow,
and isolated patches discarded global context. U-Net replaces the patch-by-patch overhead with a single end-to-
end encoder–decoder pass that captures context and outputs a complete dense mask at once.
> *U - NET — CONTRACTFOR “ WH AT ” , EX PA NDFOR “ WHERE ” , COPYACROSSTOKEEPTHEEDGES*
> *64                                                                                                                                                         64*
> *128                                                                                                                                             128*
> *256                                                                                                                                   256*
> *512                                                                                                                             512*
1024 · bridge
CONTRACTING PATH · encoder · “what”                                                                                                                            EXPANDING PATH · decoder · “where”
skip connections: copy and concatenate
3×3 conv + ReLU, 2×2 max-pool: halve size, double channels                                                                                                  transposed convolutions upsample; final 1×1 conv → class mask
high-resolution features across
WHY IT WORKS ON TENS OF IMAGES
> *DENSEPREDI CT IONEND - TO - ENDELASTICDEFORM AT IONWEIG HT ED LO SS*
a label for every pixel; input and                         replaces slow sliding windows that                       smooth random warps mimic tissue;             border pixels weigh more — packed
mask share spatial dimensions                              discarded global context                                 plus rotations and flips                      cells separate cleanly
unpadded convolutions make the output map slightly smaller than the input tile
*Figure 8.1 The contracting and expanding paths with their channel counts, the skip connections across the U, and the four reasons it works on*
scarce data.

### The "U" architecture
The contracting path on the left is an encoder of repeated 3×3 convolutions, ReLU and 2×2 max-pooling that
halves spatial size and doubles channels — 64 rising to 1024 at the bottleneck — capturing the contextual "what".
A bridge leads to the expanding path, a decoder of transposed convolutions that upsample back toward the
original resolution, recovering the spatial "where"; because the convolutions are unpadded the output map is
smaller than the input tile. A final 1×1 convolution maps the features onto the class channels to produce the
mask.

### Skip connections
Downsampling inevitably loses fine detail. At each resolution level the high-resolution feature maps from the
contracting path are copied and concatenated into the matching layer of the expanding path, so the decoder can
draw accurate boundaries.

### Making limited labels go far
U-Net pioneered aggressive augmentation: elastic deformations — smooth random spatial warps that mimic
organic tissue variation — combined with rotations and flips. A weighted loss assigns higher penalties to border
pixels, forcing clean separation of closely packed cells. The loop runs continuously: augment the annotated
images, forward pass, score against the weighted loss, backpropagate, repeat.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *MODULE3ONONE PA GE — DEEPERCLASSIFIERS , ONE - PA SSDETECTION , PIXEL - LEVELSEGMEN TAT ION*
ARCHITECTURES & YOLO
each design solved the bottleneck the last one exposed
> *PA RT A · EVO LU TIONOFCNNARCHITECTURESANDALEXNET*
> *TOPIC 1                                                                                        TOPIC 2*
Introduction to CNN architectures                                                              AlexNet
LeNet-5 blueprint → AlexNet → VGG → GoogLeNet → ResNet                                         8 layers, 60M parameters, two GPUs, one week
DenseNet feature reuse · EfficientNet compound scaling                                         ReLU · dropout 0.5 · augmentation ×2048 · LRN
from raw depth to structural connection                                                        ILSVRC 2012: 15.3% vs ~26% top-5 error
PA RT B · VGGNETWORKS
> *TOPIC 3                                                                                        TOPIC 4*
VGG part 1                                                                                     VGG part 2
three 3×3 = one 7×7 field with 27 not 49 parameters                                            VGG-16 13 conv 138M vs VGG-19 16 conv 144M
blocks: 64 → 128 → 256 → 512; VGG-11/16/19                                                     diminishing returns — VGG-16 is the production sweet spot
SGD momentum 0.9, dropout, progressive init, multi-scale                                       benchmark, teaching model, transfer backbone
PA RT C · YO LO ANDU - NET
TOPIC 5 TOPIC 6 TOPIC 7 TOPIC 8
Introduction to YOLO                           Architecture and mechanism                     YOLO applications                                U-Net
R-CNN two stages → one pass                    box = x, y, w, h, conf = P(obj) × IoU          IoU: overlap ÷ union, correct if ≥ 0.5           encoder “what”, decoder “where”
S × S grid; 45 / 155 FPS                       7 × 7 × 30 tensor; weighted loss               precision, recall, mAP50, mAP50-95               skip connections copy fine detail
λ_coord 5, λ_noobj 0.5; v1 → v8                NMS at IoU > 0.5; four limitations             vehicles, medicine, retail, security, sport      elastic deformation, weighted borders
> *THREADSTH AT RUNTHROUGHTHEWHOLEMODULE*
DEPTH NEEDS A STRUCTURAL FIX
Stacking layers alone stalls past twenty — small filters, Inception modules, skip connections and dense blocks are
what let networks grow and still train.
ONE PASS BEATS MANY
YOLO turned detection into a single regression over a grid; speed came from architecture, and its limitations drove
anchors, pyramids and anchor-free heads.
KEEP THE RESOLUTION YOU THREW AWAY
Downsampling learns context but loses position; U-Net’s skips, like YOLO’s pyramids, hand fine spatial detail back to
the layers that decide.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| LeNet-5 | LeCun's digit-recognition blueprint: two convolutional layers, two pooling layers, a fully connected classifier | 1 |
| Inception module | GoogLeNet's unit running 1×1, 3×3 and 5×5 convolutions in parallel and concatenating the results | 1 |
| Skip (residual) connection | ResNet's bypass letting gradients skip layers, enabling 152 layers and 3.57% top-5 error | 1 |
| Compound scaling | EfficientNet's balanced scaling of width, depth and resolution together, governed by φ | 1 |
| ReLU | f(x) = max(0, x); non-saturating, so AlexNet trained six times faster than with tanh | 2 |
| Dropout | Zeroing half the hidden units (p = 0.5) in the dense layers each iteration to prevent co-adaptation | 2, 3 |
| VGG block | Stacked 3×3 convolutions with ReLU, then 2×2 max-pooling; channels double 64 → 128 → 256 → 512 | 3 |
| Receptive-field equivalence | Three 3×3 filters see the same 7×7 field as one 7×7 filter with 27 parameters instead of 49 | 3 |
| Feature extraction vs fine- | Freeze the convolutional base and train a new head; or unfreeze later tuning                         blocks and retrain at a very low rate | 3, 4 |
| Confidence score | P(object) × IoU with the ground truth — one of the five values per predicted box | 5, 6 |
| λ_coord / λ_obj / λ_noobj | Loss weights of 5, 1 and 0.5 on localisation, object cells and empty cells | 5, 6 |
| Non-Maximum Suppression | Drop low-confidence boxes, sort the rest, remove overlaps with IoU above 0.5 | 6, 7 |
| Intersection over Union | Overlap area ÷ combined area of predicted and true boxes, 0 to 1; correct if ≥ 0.5 | 7 |
| mAP50 / mAP50-95 | Mean Average Precision at IoU 0.5; or averaged over thresholds from 0.5 to 0.95 | 7 |
| Semantic segmentation | Dense pixel-level prediction where the output mask matches the input's spatial dimensions | 8 |
| Contracting / expanding path | U-Net's encoder (convolution and pooling, 64 to 1024 channels) and decoder (transposed convolutions) | 8 |
| Elastic deformation | Smooth random spatial warps that mimic tissue variation, expanding scarce biomedical datasets | 8 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** What problem did ResNet solve, and how?
> Accuracy degraded past about 20 layers; skip connections let gradients bypass layers, reaching 152 layers and 3.57% top-5
> error. Topic 1
**Q2.** Name AlexNet's three innovations and the 2012 margin.
> ReLU (six times faster than tanh), dropout at 0.5 in the dense layers, and augmentation (×2048 patches) plus LRN; 15.3%
> top-5 error against about 26%. Topic 2
**Q3.** Why do three 3×3 filters beat one 7×7 filter?
> Same 7×7 receptive field with 27 parameters instead of 49 (45% fewer), and three ReLUs instead of one add non-linearity.
> Topic 3
**Q4.** How do VGG-16 and VGG-19 differ, and which is preferred in production?
> 13 vs 16 convolutional layers, 138M vs 144M parameters; the gain is marginal and the cost steep, so VGG-16 is the sweet
> spot. Topic 4
**Q5.** Which grid cell is responsible for an object, and what is a box's confidence?
> The cell containing the object's centre; confidence = P(object) × IoU with the ground truth. Topics 5, 6
**Q6.** State the three YOLO loss weights and why empty cells are down-weighted.
> λ_coord = 5, λ_obj = 1, λ_noobj = 0.5 — most cells are empty, so a lower weight stops background from dominating training.
> Topic 6
**Q7.** List the three steps of Non-Maximum Suppression.
> Discard boxes below the confidence threshold; sort the rest highest to lowest; remove overlapping boxes with IoU > 0.5.
> Topic 6
**Q8.** What is the difference between mAP50 and mAP50-95, and when is the IoU threshold raised toward 0.95?
> mAP50 scores at IoU 0.5; mAP50-95 averages across 0.5 to 0.95, demanding tight boxes. Robotics and medical imaging
> tighten toward 0.95. Topic 7
**Q9.** What do U-Net's skip connections do, and how does it learn from tens of images?
> They copy and concatenate high-resolution encoder maps into the matching decoder layer to restore boundaries; elastic
> deformations, rotations and flips expand the data, and a weighted loss stresses border pixels. Topic 8
