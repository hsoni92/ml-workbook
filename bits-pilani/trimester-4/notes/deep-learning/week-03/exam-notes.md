<!-- exam-notes-nav -->
[← Previous: Week 02](../week-02/exam-notes.md) | [Course Home](../README.md) | [Next: Week 04 →](../week-04/exam-notes.md)

---

# Week 3 — CNN Architectures, YOLO & U-Net (Exam Notes)

## 🎯 What you must be able to do
- Compare major CNN architecture ideas.
- Explain residual connections and depthwise separable convolution.
- Apply IoU and non-maximum suppression (NMS).
- Distinguish detection from semantic and instance segmentation; interpret AP/mAP.

## Core concepts
- **LeNet:** early convolution/pooling classifier. **AlexNet:** ReLU, dropout and GPU training. **VGG:** repeated small 3×3 filters. **GoogLeNet:** inception branches. **ResNet:** residual/skip connections. **DenseNet:** feature reuse through dense connections. **EfficientNet:** balanced scaling.
- **Degradation:** very deep plain networks can show increasing training and test error. ResNet learns residual F(x), with y=F(x)+x, making identity mapping and gradient flow easier.
- **Depthwise separable convolution:** spatial filtering per input channel, followed by 1×1 pointwise channel mixing.
- **YOLO:** one-stage detector predicts boxes/classes in one pass. **IoU** measures box overlap. **NMS** keeps the highest-confidence box and suppresses highly overlapping duplicates.
- **U-Net:** encoder-decoder for pixel-level segmentation; skip connections bring fine spatial detail to the decoder.
- Semantic segmentation labels pixels by class; instance segmentation also distinguishes individual objects.

## Formula bank
Residual block:
$$y=F(x)+x$$
Standard convolution weights:
$$K^2C_{in}C_{out}$$
Depthwise separable weights:
$$K^2C_{in}+C_{in}C_{out}$$
Intersection over Union:
$$IoU=\frac{\text{Area of intersection}}{\text{Area of union}}$$
Mean AP:
$$mAP=\frac{1}{N}\sum_{i=1}^{N}AP_i$$

## Worked example
For K=3, C_in=32, C_out=64: standard weights = 9×32×64=18,432. Separable weights = 9×32 + 32×64 = 2,336. Reduction = 18,432/2,336 ≈ 7.89×.
NMS at threshold 0.5: keep A (0.9); suppress B if IoU(A,B)=0.7; keep C if IoU(A,C)=0.2.

## Exam-style prompts
1. Explain degradation and how ResNet skip connections help.
2. Compare standard and depthwise separable convolution parameter counts.
3. Apply NMS to three boxes with scores 0.9, 0.8, 0.6 and IoUs 0.7 and 0.2 against the best box.
4. Define AP and mAP.
5. Distinguish semantic from instance segmentation.

## Model answers
1. Deeper plain networks can become harder to optimise; residual blocks learn a correction F(x) and retain an identity path for information and gradients.
2. Standard=18,432; separable=2,336; about 7.89 times fewer weights.
3. Keep the highest-score box A; suppress B (0.7>0.5); keep C (0.2≤0.5).
4. AP summarises the precision-recall curve for one class; mAP averages AP across classes.
5. Semantic labels each pixel by category; instance also gives separate IDs to same-class objects.

## Common traps
- Degradation is not simply overfitting; training error can rise too.
- NMS threshold comparison is based on IoU and confidence ordering.
- AP is per class; mAP averages across classes.
- Detection boxes and segmentation masks are different outputs.

## Quick recall
What / where / which pixels = classification / detection / segmentation. YOLO detects; U-Net segments.

---

[← Previous: Week 02](../week-02/exam-notes.md) | [Course Home](../README.md) | [Next: Week 04 →](../week-04/exam-notes.md)
<!-- /exam-notes-nav -->
