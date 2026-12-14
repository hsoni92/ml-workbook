# Week 3: CNN Architectures, YOLO and U-Net

## What you will learn
- How CNN architectures evolved (LeNet to EfficientNet) and which bottleneck each design solved.
- What AlexNet introduced (ReLU, dropout, augmentation, GPUs) and why 2012 was a turning point.
- Why VGG uses stacked 3x3 filters, the VGG block, and VGG-16 vs VGG-19 trade-offs.
- How YOLO turns detection into one-pass regression, plus IoU, NMS, precision, recall and mAP.
- How U-Net does pixel-level segmentation with an encoder-decoder and skip connections.

## Evolution of CNN architectures
![Timeline from LeNet-5 to EfficientNet](diagrams/01-cnn-evolution.svg)

![Inception, residual skip and dense block connection patterns](diagrams/02-structural-ideas.svg)

**Simple idea:** Each famous network fixed the problem the previous one exposed: not just faster computers, but smarter wiring.

**Analogy:** A relay race where each runner fixes the stumble of the last one.

| Model | Year | Problem solved / key idea |
| --- | --- | --- |
| LeNet-5 | earlier | Blueprint: 2 conv + 2 pool + FC (LeCun, digits) |
| AlexNet | 2012 | Scale on GPUs; ReLU vs vanishing gradients; dropout; 8 layers, 60M params |
| VGG | 2014 | Depth via uniform stacked 3x3 filters |
| GoogLeNet | 2014 | Inception module: 1x1, 3x3, 5x5 in parallel, concatenated; 22 layers, far fewer params |
| ResNet | 2015 | Accuracy degraded past about 20 layers; skip connections; 152 layers, top-5 error 3.57% |
| DenseNet | later | Every layer to every later layer in a block: $L(L+1)/2$ connections; feature reuse |
| EfficientNet | later | Compound scaling of width, depth, resolution together via coefficient $\phi$; NAS baseline |

- Pattern: innovation moved from raw depth to structural connections (Inception, skips, dense blocks), enabled by GPUs and ImageNet.

**Gotcha:** ResNet's skip connections fix degradation (and gradients) in very deep nets; they are not about adding more filters.

## AlexNet
![AlexNet layer stack: 5 conv layers, two 4096 FC layers and softmax](diagrams/03-alexnet.svg)

**Simple idea:** AlexNet showed that a big CNN trained on lots of images with GPUs beats hand-made features by a huge margin.

**Analogy:** Swapping a hand-drawn map for satellite imagery.

- ImageNet: 15M+ labelled images; ILSVRC subset has 1.2M training images across 1,000 categories.
- Anatomy: 5 conv layers (max pooling after key stages, depth grows), two 4096-unit FC layers, 1000-way softmax. 60M parameters, 650K neurons, about 630M connections.
- ReLU $f(x)=\max(0,x)$: no saturation for positive inputs; trained 6x faster than tanh in the paper.
- Dropout $p=0.5$ in the first two FC layers to curb overfitting.
- Augmentation: random $224 \times 224$ crops from $256 \times 256$ plus flips (x2048 patches), PCA colour jitter, ten-crop test averaging.
- Local Response Normalisation (lateral inhibition between channels); augmentation + LRN cut top-1 error by about 2.4%.
- Training: SGD with momentum, two NVIDIA GPUs, about a week.
- Result: ILSVRC 2012 top-5 error 15.3% vs about 26% runner-up (10.8-point margin).
- Legacy: seeded VGG's depth, GoogLeNet's parallel efficiency, ResNet's skips; normalised GPU training and transfer learning.

**Gotcha:** The 10.8-point gap is top-5 error (15.3% vs about 26%), not top-1.

## VGG
![One 7x7 filter versus three stacked 3x3 filters](diagrams/04-vgg-stacked-filters.svg)

![VGG-16 five conv stages and three FC layers](diagrams/05-vgg-architecture.svg)

![Top-5 error of AlexNet, VGG and ResNet](diagrams/06-top5-error-timeline.svg)

**Simple idea:** Instead of big filters, stack many tiny 3x3 filters: same view, fewer weights, more thinking steps.

**Analogy:** Reading a page through three small windows in sequence instead of one huge window, with a decision after each.

- Authors: Simonyan and Zisserman, Oxford VGG, ILSVRC 2014 (first in localisation, second in classification).
- Parameters per channel: one $7 \times 7$ filter = 49; three stacked $3 \times 3$ = $3 \times 9 = 27$; same $7 \times 7$ receptive field, 45% fewer, and three ReLUs.
- VGG block: stacks of 3x3 conv + ReLU then $2 \times 2$ max-pool; channels double after each pool: 64, 128, 256, 512.

| Variant | Conv layers | FC layers | Params |
| --- | --- | --- | --- |
| VGG-11 | 8 | 3 | minimal baseline |
| VGG-16 | 13 | 3 | 138M |
| VGG-19 | 16 | 3 | 144M |

- Both: five conv stages, three FC, softmax. VGG-19 gives minor accuracy gain but more memory and slower; VGG-16 is the sweet spot.
- Training: mini-batch SGD, batch 256, momentum 0.9, lr 0.01 halved when validation plateaus, L2 weight decay $5 \times 10^{-4}$, dropout 0.5 on the 4096-unit FC layers; train shallow VGG-11 first to seed deeper models; multi-scale training (scales 256 to 512, flips, RGB shifts).
- Timeline top-5 errors: AlexNet 15.3%, VGG 7.3% (runner-up), GoogLeNet won with 6.8M params, ResNet 3.57%.
- Transfer learning: freeze conv base (small data) or unfreeze later blocks at low learning rate. Uses: Faster R-CNN backbone (VGG-16), style transfer (feature maps as perceptual loss), medical, face, satellite.
- Price: about 140M parameters, heavy memory, slow inference.

**Gotcha:** Fewer parameters from stacking 3x3 holds per channel comparison; VGG overall is still huge because of its FC layers.

## Introduction to YOLO
![Two-stage detector pipeline versus single-pass YOLO](diagrams/07-two-stage-vs-yolo.svg)

![YOLO 7x7 grid with the responsible cell for an object centre](diagrams/08-yolo-grid.svg)

**Simple idea:** Older detectors propose thousands of boxes and check each. YOLO looks at the whole picture once and outputs all boxes and labels together.

**Analogy:** Glancing at a room and naming everything at once instead of inspecting one corner at a time.

- Two-stage (R-CNN): propose regions, classify each with a CNN; accurate but slow, not end-to-end, unfit for real time.
- YOLO: detection as one regression problem; pixels to boxes and class probabilities in one forward pass (starts with $7 \times 7$ stride-2 conv, ends with two FC layers).
- $S \times S$ grid: the cell containing an object's centre is solely responsible for it. Each cell predicts a fixed number of boxes (x, y, w, h) each with confidence $= P(\text{object}) \times \text{IoU}$, plus class probabilities.
- Speed: YOLO 45 FPS, Fast YOLO 155 FPS.
- Trade-offs: higher resolution catches small objects but lowers FPS; grouped small objects struggle; global context reduces background false positives.
- Loss: localisation (use $\sqrt{w}, \sqrt{h}$ to balance small/large boxes, $\lambda_{coord}=5$), confidence (empty cells $\lambda_{noobj}=0.5$), classification.

**Gotcha:** YOLO confidence mixes objectness and box quality, not class correctness.

## YOLO architecture and working mechanism
![YOLOv1 output tensor 7x7x30 broken into boxes and class probabilities](diagrams/09-yolo-output-tensor.svg)

![Confidence filtering and non-maximum suppression keep the best box](diagrams/10-yolo-nms.svg)

**Simple idea:** The network fills a fixed-size grid of numbers; reading it gives every box. Then we throw away weak and duplicate boxes.

**Analogy:** Many people shout the same answer; keep the most confident and ignore those who say the same thing.

- YOLOv1: $7 \times 7$ grid, B boxes per cell, each with 5 values: x, y (centre relative to cell), w, h (relative to image), confidence.
- Output tensor $7 \times 7 \times 30$: per cell $B$ boxes ($5$ values each) plus 20 conditional class probabilities (so $2 \times 5 + 20 = 30$ for $B=2$).
- Weighted loss: MSE on x, y, w, h with $\lambda_{coord}=5$; object cells $\lambda_{obj}=1$; empty cells $\lambda_{noobj}=0.5$; class loss only for responsible cells.

```mermaid
flowchart LR
  A[Image] --> B[CNN: 7x7x30 tensor] --> C[Drop boxes below confidence threshold] --> D[Sort by confidence] --> E[NMS: remove boxes with IoU > 0.5] --> F[Final detections]
```

- Four limitations: small objects (downsampling erases detail; fixed in v3 with pyramids); crowded scenes (fixed boxes, one class per cell); unusual aspect ratios (v2 anchor boxes); MSE treats small and large deviations alike.
- Versions: v1 (2016) 45 FPS; v2 (2017, YOLO9000) anchors, batch norm, multi-scale; v3 (2018) Darknet-53, three scales, binary cross-entropy for multi-label; v4 and v5 (2020) CSPNet, mosaic augmentation; v8 anchor-free, unified CLI/API.

**Gotcha:** NMS removes boxes with IoU above 0.5 relative to a higher-confidence box, after confidence filtering.

## YOLO applications and evaluation
![Intersection over union worked example and mAP thresholds](diagrams/11-iou-and-map.svg)

**Simple idea:** A box counts as right only if it overlaps the truth enough; IoU measures that overlap.

**Analogy:** Two overlapping sticky notes: overlap area divided by total covered area.

- $\text{IoU} = \dfrac{\text{area of overlap}}{\text{area of union}}$, from 0 (none) to 1 (perfect). Production usually requires IoU $\ge 0.5$.
- Precision: fraction of detections that are correct (false alarms). Recall: fraction of real objects found (misses).
- mAP50: mean average precision at IoU 0.5 (lenient). mAP50-95: averaged over thresholds 0.5 to 0.95 (demands tight boxes).
- Inference loop: pixels, forward pass, filter low confidence, NMS, score vs IoU threshold; robotics and medical imaging push threshold toward 0.95.
- Domains: autonomous vehicles, medical imaging, manufacturing (sub-millisecond defect checks), retail, security, sports analytics.

**Gotcha:** A higher mAP50-95 than mAP50 is impossible in practice; mAP50-95 is stricter and normally lower.

## U-Net
![U-Net encoder, bottleneck, decoder and skip connections](diagrams/12-unet.svg)

![Classification, detection and segmentation outputs compared](diagrams/13-task-comparison.svg)

**Simple idea:** Instead of saying "tumour somewhere", U-Net colours every pixel as tumour or healthy, by squeezing the image to understand it, then expanding to place things exactly.

**Analogy:** Zoom out to recognise the building, then zoom in with the original photo as a guide to trace its outline.

- Semantic segmentation: dense pixel-level prediction; mask has same spatial size as input; biomedical data often has only tens of annotated images.
- Old way: sliding-window patch classification; slow and loses global context. U-Net: one end-to-end encoder-decoder pass.
- Contracting path (encoder, "what"): repeated 3x3 conv + ReLU, 2x2 max-pool; halves size, doubles channels (64 up to 1024 at the bridge/bottleneck).
- Expanding path (decoder, "where"): transposed convolutions upsample; final 1x1 conv maps to class mask.
- Skip connections: copy and concatenate high-resolution encoder features into the matching decoder level to recover fine boundaries.
- Unpadded convolutions make the output slightly smaller than the input tile.
- Small-data tricks: elastic deformations (smooth random warps mimicking tissue), rotations, flips; weighted loss with higher penalty on border pixels to separate touching cells.

| Task | Output | Model |
| --- | --- | --- |
| Classification | One label per image | VGG, AlexNet |
| Detection | Boxes + labels | YOLO |
| Segmentation | Label per pixel | U-Net |

**Gotcha:** Skip connections in U-Net concatenate (copy) features; ResNet skips add them.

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

**CNN Evolution — `L-A-V-G-R` ("Let All Vision Grow Resilient")**
- **L**eNet-5 (1998): Digits, tanh/sigmoid, foundational Conv → Pool → FC.
- **A**lexNet (2012): **A**ccelerated on GPUs + ReLU + Dropout (15.3% top-5 error).
- **V**GG (2014): **V**ery uniform **3×3** convs stacked deep (3×3×3 = 7×7 field, 45% fewer params).
- **G**oogLeNet (2014): **G**rouped parallel 1×1, 3×3, 5×5 Inception branches.
- **R**esNet (2015): **R**esidual skip connections ($F(x) + x$) defeat degradation at 152 layers.

**YOLO Detection Pipeline — `G-I-N` ("Grid, IoU, NMS")**
- **G**rid cells: Image split into $S \times S$ ($7 \times 7$); the cell holding the object's **centre** predicts it.
- **I**oU confidence: $\text{Confidence} = P(\text{object}) \times \text{IoU}$ measures box + class certainty.
- **N**MS cleanup: Drop low-confidence boxes, sort, suppress overlaps with $\text{IoU} > 0.5$.

**U-Net Segmentation — `C-U-S-P` ("Contract, Upsample, Skip, Pixel-mask")**
- **C**ontracting path (Encoder): Downsamples to capture **"what"** (context).
- **U**psampling path (Decoder): Transposed convs recover **"where"** (location).
- **S**kip connections: **Concatenate** high-res encoder maps to restore sharp boundaries.
- **P**ixel-mask output: Final $1 \times 1$ conv assigns a class label to every pixel.

---

### Catchy Acronyms & Visual Hooks

| Concept | Memory Hook | Key Fact |
| --- | --- | --- |
| **ResNet vs. U-Net Skips** | **R**esNet **A**dds (`+`), **U**-Net **C**oncats (`\|\|`) | ResNet: $F(x) + x$ (element-wise); U-Net: `[encoder, decoder]` |
| **YOLO vs. Faster R-CNN** | **Y**OLO = **Y**ou **O**nly **L**ook **O**nce (1-stage) | Fast real-time grid regression vs. 2-stage Region Proposals + RoI |
| **VGG 3×3 Trick** | **3** of **3×3** = **27** < **49** | Same $7 \times 7$ receptive field, 45% fewer weights, 3× ReLUs |
| **U-Net Small Data** | **E**lastic + **B**order **W**eights | Elastic warps mimic tissue; border penalty separates touching cells |

**Quick Memory Rules:**
- **Centre-Cell Rule (YOLO):** *No centre, no detection* — only the grid cell containing the object's centre is responsible.
- **1×1 Conv Rule:** *Channel mixer, spatial preserver* — shrinks depth (GoogLeNet) or maps features to class masks (U-Net).
- **Degradation ≠ Vanishing Gradient:** ResNet's >20-layer accuracy drop happened *even with* BatchNorm; identity skips fixed optimization.
