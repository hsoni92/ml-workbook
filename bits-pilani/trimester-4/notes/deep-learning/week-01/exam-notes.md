<!-- exam-notes-nav -->
[Course Home](../README.md) | [Next: Week 02 →](../week-02/exam-notes.md)

---

# Week 1 — Deep Learning Foundations & Optimization (Exam Notes)

## 🎯 What you must be able to do
- Explain the training loop, backpropagation and vanishing gradients.
- Choose activations, losses, optimisers and initialisation methods.
- Calculate softmax/cross-entropy and one momentum update.
- Explain overfitting, regularisation and parameter counts.

## Core concepts
- **Training loop:** forward pass → loss → backpropagation (chain rule) → weight update; repeat over batches and epochs.
- **Parameters** (weights/biases) are learned. **Hyperparameters** (learning rate, batch size, epochs, dropout) are set.
- **Vanishing gradients:** products of small derivatives shrink toward zero in early layers. ReLU, batch normalisation and skip connections help.
- **Dying ReLU:** a neuron remains in the negative region and outputs zero; Leaky ReLU keeps a small negative slope.
- **Initialisation:** all-zero weights preserve symmetry; neurons learn identical features. Use He/Kaiming for ReLU; Xavier/Glorot for sigmoid/tanh.
- **Overfitting:** training performance improves while validation performance worsens. Use dropout, L1/L2, early stopping and augmentation.
- **Optimisers:** SGD; momentum smooths updates; RMSProp adapts by squared-gradient averages; Adam combines momentum and adaptive scaling.
- **Loss:** MSE for regression; cross-entropy for classification. L1 encourages sparse weights; L2 shrinks weights.

## Formula bank
Softmax:

$$
p_i=\frac{e^{z_i}}{\sum_j e^{z_j}}
$$

Cross-entropy for one-hot target:

$$
L=-\sum_i y_i\log p_i=-\log p_{\text{true}}
$$

Momentum:

$$
v_t=\beta v_{t-1}+g_t,\qquad w_t=w_{t-1}-\eta v_t
$$

Linear-layer parameters for N inputs and M outputs:

$$
\text{Parameters}=MN+M=M(N+1)
$$

## Worked examples
For logits [2,1,0], exponentials are 7.389, 2.718 and 1. Softmax is approximately [0.665, 0.245, 0.090]. If class 1 is correct, loss = −ln(0.665) ≈ 0.408.
Momentum example: w=1, v=2, g=4, β=0.9, η=0.1. New v=0.9(2)+4=5.8; new w=1−0.1(5.8)=0.42.

## Exam-style prompts
1. Calculate softmax and cross-entropy for logits [2,1,0], true class 1.
2. Explain dying ReLU and suggest a remedy.
3. Why does zero initialisation fail? Name a suitable initialiser.
4. Calculate one SGD-with-momentum update and explain Adam's two moments.
5. Explain how L2 reduces overfitting.

## Model answers
1. Probabilities ≈ [0.665,0.245,0.090]; loss ≈ 0.408.
2. A neuron stuck with negative pre-activation has zero ReLU gradient; Leaky ReLU allows a small negative-side gradient.
3. Identical zero weights make neurons symmetric and produce identical gradients; use He for ReLU or Xavier for tanh/sigmoid.
4. v=5.8 and w=0.42. Adam tracks an exponential average of gradients and squared gradients; per-parameter scaling helps sparse features.
5. L2 adds a squared-weight penalty, discouraging very large weights and reducing sensitivity to training noise.

## Common traps
- Learning rate is a hyperparameter, not a learned weight.
- High training accuracy alone does not prove generalisation.
- Softmax probabilities sum to one; cross-entropy uses the true-class probability.
- Zero initialisation is not the same as small random initialisation.

## Quick recall
Forward → loss → backprop → update. Adam = first moment + second moment. ReLU can die; Leaky ReLU keeps gradient alive.

---

[Course Home](../README.md) | [Next: Week 02 →](../week-02/exam-notes.md)
<!-- /exam-notes-nav -->
