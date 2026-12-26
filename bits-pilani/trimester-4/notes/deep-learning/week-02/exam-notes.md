<!-- exam-notes-nav -->
[← Previous: Week 01](../week-01/exam-notes.md) | [Course Home](../README.md) | [Next: Week 03 →](../week-03/exam-notes.md)

---

# Week 2 — Convolutional Neural Networks (Exam Notes)

## 🎯 What you must be able to do
- Explain filters, feature maps, stride, padding, pooling and weight sharing.
- Calculate convolution output dimensions and parameter counts.
- Explain why CNNs suit images better than dense layers.
- Select transfer learning and evaluation techniques.

## Core concepts
- A **filter/kernel** slides across an image; each location produces a dot product over the input channels. The outputs form a **feature map**.
- **Weight sharing** reuses the same filter at every location, reducing parameters and detecting the same pattern wherever it appears.
- **Stride** is the movement step. **Padding** adds border values: valid uses none; same aims to preserve spatial size (with suitable stride).
- **Pooling** reduces spatial dimensions. Max pooling keeps the strongest activation; average pooling smooths.
- Receptive field is the input region influencing one output. Deeper layers see larger regions.
- A typical classifier uses convolution/pooling blocks followed by flattening or global pooling and a dense/softmax head.
- Transfer learning: freeze a pretrained base for feature extraction, or fine-tune it with a small learning rate.

## Formula bank
For input size N, filter F, padding P and stride S:

$$
O=\left\lfloor\frac{N-F+2P}{S}\right\rfloor+1
$$

Convolution weights (bias excluded):

$$
F_hF_wC_{in}C_{out}
$$

With one bias per output channel, add C_out.

## Worked example
Input 32×32, 3×3 filter, stride 1, no padding: output is 30×30. With 16 input and 32 output channels, weights = 3×3×16×32 = 4,608 (plus 32 biases if included).

## Exam-style prompts
1. Explain why weight sharing reduces CNN parameters.
2. Calculate output size for N=32, F=3, P=0, S=1.
3. Calculate weights for a 3×3 convolution with 16 input and 32 output channels.
4. Compare max pooling and average pooling.
5. Explain frozen-feature extraction versus fine-tuning.

## Model answers
1. The same kernel is reused at every spatial location; parameters do not multiply with image width and height.
2. O=floor((32−3)/1)+1=30.
3. 3×3×16×32=4,608 weights; add 32 biases if used.
4. Max keeps strongest local response; average computes a local mean and smooths activations.
5. Feature extraction freezes the pretrained base and trains a new head; fine-tuning updates some/all base weights using a small learning rate.

## Common traps
- Include padding in the output-size formula.
- Distinguish number of filters (output channels) from kernel size.
- Pooling changes spatial size, not the learned filter count.
- Accuracy can mislead on imbalanced classes; use precision, recall and F1.

## Quick recall
CNN = local filters + shared weights + feature maps. Output size depends on N, F, P and S.

---

[← Previous: Week 01](../week-01/exam-notes.md) | [Course Home](../README.md) | [Next: Week 03 →](../week-03/exam-notes.md)
<!-- /exam-notes-nav -->
