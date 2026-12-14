# Week 1: Deep Learning Foundations

## What you will learn
- How deep learning replaces hand-built features with representations learned from raw data.
- The four-step training loop (forward, error, backprop, update) and why gradients vanish.
- Parameters vs hyperparameters, the learning rate, and the optimiser family (SGD to Adam).
- Which cost function to use (MSE, cross-entropy) and how regularisation reshapes the loss landscape.
- How to count parameters of a linear layer and why memory movement, not arithmetic, limits speed.

## Deep learning vs traditional ML
![Who finds the features: traditional ML hand-codes them, deep learning learns a feature hierarchy](diagrams/01-traditional-vs-deep-learning.svg)

**Simple idea:** Instead of a human writing down the rules for spotting a face, we build a huge flexible function and let it find the rules from examples.

**Analogy:** Traditional ML is giving a new employee a thick rulebook; deep learning is letting them learn the job by watching thousands of cases.

- Feature: a measurable attribute the algorithm decides on. In traditional ML, experts find and code features; the machine only tunes weights.
- Flaw: hand rules are expensive, domain-bound, slow, and break when lighting or noise changes.
- A neural network is a giant function: input layer, hidden layers, output layer. Deep enough, it is a universal approximator of non-linear relationships.
- Representation learning: the network builds its own internal representation; similar examples cluster and class boundaries become clean.
- Learned hierarchy: edges/corners/textures, then curves/shapes, then cars/faces/scenes.

| Aspect | Traditional ML | Deep learning |
| --- | --- | --- |
| Data | Structured, tabular; works with limited data | Unstructured (images, audio, text); needs massive data |
| Cost | Faster, cheaper | Expensive, needs GPUs |
| Features | Manual engineering | Automatic representation learning |
| Transparency | Highly interpretable | Closer to a black box |

- Uses: vision (self-driving, tumour detection), language (LLMs, translation), audio, healthcare (AlphaFold), games/robotics (AlphaGo), science.

**Gotcha:** Deep learning is not "better" everywhere; with small structured data, traditional ML is cheaper and more interpretable.

## The neural network training pipeline
![Training loop: forward pass, loss, backpropagation, weight update](diagrams/02-training-loop.svg)

**Simple idea:** A network starts with random weights, so it guesses badly. It gets better by repeatedly checking how wrong it was and nudging its weights to be less wrong.

**Analogy:** Learning to throw darts blindfolded: throw, hear how far off you were, adjust your arm, repeat.

```mermaid
flowchart LR
  A[1 Forward pass] --> B[2 Error via loss]
  B --> C[3 Backpropagation]
  C --> D[4 Weight update]
  D --> A
```

- **F**orward pass: data flows through layers to a prediction.
- **E**rror: a loss function measures the gap from the true target.
- **B**ackpropagation: traces the error from output back to input, giving the gradient of the error w.r.t. every weight (via the chain rule); it reuses the forward architecture in reverse, which makes it efficient.
- **U**pdate: gradient descent steps against the gradient (which points uphill) down the loss landscape until a minimum.

### Vanishing gradients
![Gradient shrinking as it is multiplied by factors below 1 on the way back to early layers](diagrams/03-vanishing-gradients.svg)

- Chain rule multiplies local derivatives layer by layer; if each is below 1 the product shrinks exponentially (illustration: 0.9, 0.7, 0.4, 0.2, then about 0), so early layers learn almost nothing.
- Sigmoid is the worst offender: it flattens near 0 and 1 where its derivative is tiny.
- Three fixes (**RBS**): **R**eLU (derivative 1 for positive input), **B**atch normalisation (stabilises activations across mini-batches), **S**kip connections (alternative paths bypassing roadblocks).

### Activation functions
![Plots of sigmoid, tanh, ReLU and leaky ReLU](diagrams/04-activation-functions.svg)

| Activation | Range / behaviour | Note |
| --- | --- | --- |
| Sigmoid | 0 to 1 | Saturates |
| Tanh | -1 to 1, zero-centred | Still saturates |
| ReLU | $\max(0,x)$ | Fast workhorse; can leave dead neurons |
| Leaky ReLU / ELU | Small gradient for negatives | Keeps gradient alive |

**Gotcha:** Without activations, any stack of layers collapses into a single linear equation.

### Overfitting
![Training loss falls while validation loss rises after the early-stopping point](diagrams/05-overfitting.svg)

- Goal is generalisation to unseen data. Signs: training accuracy stays high while validation drops; loss curves diverge.
- Remedies (**DLED**): **D**ropout (random neurons off, forces redundancy), **L**1/L2 penalties, **E**arly stopping, **D**ata augmentation.

## Learning rate and optimisation
![Descent into a valley with too low, just right and too high learning rates](diagrams/06-learning-rate.svg)

**Simple idea:** Training is walking down a foggy hill. The learning rate is your stride length: too short and you barely move, too long and you leap over the valley.

**Analogy:** Goldilocks and the porridge: the stride must be just right.

- Parameters (weights, biases): learned automatically, like knowledge gained over a semester.
- Hyperparameters: set before training - epochs, batch size, learning rate, optimiser, dropout rate - like the curriculum and schedule.
- Epoch: one full pass over the dataset, split into batches. Loop: load batch, compute gradients, update weights, repeat.
- Small batch: fast, frequent, volatile updates. Large batch: smooth, delayed updates, more memory.

| Learning rate | Effect |
| --- | --- |
| Too low | Crawls; trapped in local dips |
| Just right | Smooth convergence to lowest loss |
| Too high | Overshoots valley; loss oscillates or destabilises |

### Stability tools
- Learning-rate decay (step or $1/t$): big strides early, smaller near the valley.
- Early stopping when validation error plateaus.
- Shuffle data each epoch so the network cannot memorise order.
- Dropout 20-50%; batch norm allows higher learning rates.

### Optimiser family
![Optimiser family tree: SGD, momentum, RMSProp and Adam](diagrams/07-optimiser-family.svg)

| Optimiser | Idea |
| --- | --- |
| **S**GD | Foundation: step against the gradient |
| SGD + **M**omentum | Velocity from past gradients (ball rolling downhill); damps oscillation |
| **R**MSProp | Per-parameter rate from running average of squared gradients; good for non-stationary problems such as RNNs |
| **A**dam | **M**omentum + **R**MSProp; the default |

**Gotcha:** Learning rate is a hyperparameter, not a parameter - you set it, the model does not learn it.

## Cost functions
![MSE parabola and cross-entropy loss curve against predicted probability](diagrams/08-cost-functions.svg)

**Simple idea:** A cost function is the network's score for "how wrong am I?". Pick the wrong scorer and the network learns the wrong lesson.

**Analogy:** Using a map of New York to navigate London.

- Loss: error of one data point. Cost: average of losses over the training set; this is what optimisers minimise.
- Regression: MSE, the mean of squared differences between prediction and truth; squaring keeps errors positive and punishes big misses most.
- Classification: cross-entropy, measuring "surprise" between predicted and true distributions. With Softmax turning scores into probabilities, loss for one example is $-\log p(\text{true class})$.
- Intuition: $p \to 1$ gives loss near 0; $p \to 0$ makes loss climb steeply, so a confident wrong answer is punished severely.

### Loss landscape
![Loss curve with local minimum, plateau and global minimum](diagrams/09-loss-landscape.svg)

- Global minimum: true optimum. Local minimum: pocket that traps plain optimisers.
- Plateau: gradients near zero, progress stalls.
- Saddle point: up in one direction, down in another; the main obstacle in high dimensions.
- Gradients give direction, not curvature; Adam adds momentum and curvature-like information (analogous to the Hessian) to cross plateaus and saddles.

### Regularisation and specialised losses
![Shapes of L2, L1 and Huber penalties](diagrams/10-regularisation-and-losses.svg)

| Term | Effect |
| --- | --- |
| L2 (Ridge) | Adds sum of squared weights; smooths, keeps weights small |
| L1 (Lasso) | Adds sum of absolute weights; sharp corners drive weights to exactly 0 (sparse) |
| MAE | Linear penalty, robust to outliers, non-differentiable at 0 |
| Huber | Quadratic for small errors, linear for large |
| Focal | Down-weights easy examples; for severe class imbalance |
| KL divergence | Compares whole distributions; used in VAEs, knowledge distillation |

- Choosing a loss: define the task, inspect for imbalance/noise/outliers, shortlist (MSE, MAE, cross-entropy, focal, Huber), monitor curves.

**Gotcha:** Low training loss can hide overfitting; check validation curves.

## Linear layers and parameter counting
![Linear layer with 3 inputs and 2 outputs showing weights, biases and parameter count](diagrams/11-linear-layer.svg)

**Simple idea:** A linear layer connects every input to every output with a weight, then adds a nudge (bias) per output.

**Analogy:** A sound mixing desk: each output channel is a custom blend of all input channels, plus a volume offset.

- Formula: $y = f(Wx + b)$ with $x$ of shape $N \times 1$, $W$ of shape $M \times N$ (columns = inputs, rows = outputs), $b$ of shape $M \times 1$, $y$ of shape $M \times 1$.
- Each row of $W$ holds one output neuron's weights.
- Parameters: weights $M \times N$ plus biases $M$, so $M(N+1)$.
- Worked example: $N=3$, $M=2$: $2 \times 3 + 2 = 8$ parameters (6 weights + 2 biases).
- Forward pass: one matrix multiply, bias broadcast across the batch. Backprop: gradients flow back through $W^T$, reusing the same geometry.
- Linear layers run as GEMMs (General Matrix Multiplications), the most optimised GPU operation. Wider layers parallelise better; batch size changes tiling not parameter count; contiguous memory gives coalesced reads.

**Gotcha:** Identify $N$ (input) and $M$ (output) first; swapping them gives the wrong shape, though the count $M(N+1)$ depends on which is which.

## Efficiency of neural networks
![Memory wall: moving data from HBM to the compute core costs more than computing](diagrams/12-memory-wall.svg)

**Simple idea:** Moving numbers around the chip costs far more energy than adding them up, so speed is mostly about how well data is fed to the calculators.

**Analogy:** A fast chef is useless if the fridge is across town.

- Memory wall: silicon gains slowed; energy to move a tensor from High Bandwidth Memory to the compute core is orders of magnitude more than computing with it.
- Example: a self-driving prototype generates about 6 GB every 30 s and needs liquid cooling.
- CPU: few complex cores, sequential logic, low latency. GPU: thousands of simple cores, millions of matrix ops at once, high throughput.

### Roofline model
![Roofline plot with memory-bound slope and compute-bound ceiling](diagrams/13-roofline.svg)

- Axes: performance vs arithmetic intensity (operations per byte moved).
- Steep diagonal = memory-bound (waiting for data); flat ceiling = compute-bound (peak FLOPs).
- Runtime $= \max\left(\frac{\text{compute}}{\text{peak compute}}, \frac{\text{data moved}}{\text{peak bandwidth}}\right)$.

### Hardware and software remedies
| Remedy | What it does |
| --- | --- |
| Tensor Cores (NVIDIA) | Matrix-matrix multiply in one clock cycle; H100 reaches hundreds of TFLOPs with mixed precision |
| TPU systolic arrays | Data flows through a grid; few trips to memory |
| Quantisation | 32-bit float to 8-bit int: 4x smaller, faster inference |
| Batching | Many inputs per operation; amortises weight loading |
| Kernel fusion | Several ops in one GPU pass; intermediates stay in registers |

**Gotcha:** Peak TFLOPS deceive; a memory-bound kernel gains nothing from more FLOPs.

## Quick recall
**Q:** What does deep learning automate? **A:** Feature engineering, via representation learning; cost is data, compute, interpretability.
**Q:** Four training steps in order? **A:** Forward pass, error, backpropagation, weight update.
**Q:** Why do gradients vanish and how to fix? **A:** Chain-rule products of derivatives below 1 and saturating Sigmoid; use ReLU, batch norm, skip connections.
**Q:** Learning rate: parameter or hyperparameter, and what if too high? **A:** Hyperparameter; it overshoots and loss oscillates or diverges.
**Q:** What does Adam combine? **A:** Momentum and RMSProp.
**Q:** Loss for house prices vs image classes? **A:** MSE vs cross-entropy ($-\log p$ of true class).
**Q:** Which penalty gives sparse weights? **A:** L1 (Lasso).
**Q:** Parameters in a layer from 3 inputs to 2 outputs? **A:** $M(N+1) = 2 \times 4 = 8$.

## One-line summary
A network is a flexible function learned by a loop of forward pass, loss, backprop and update, steered by loss and learning rate, sized by $M(N+1)$, and limited in speed by memory movement.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**Training Loop — F-E-B-U**
- **F**orward pass: compute prediction
- **E**rror: measure gap with loss
- **B**ackpropagation: chain-rule gradients backward
- **U**pdate: step downhill against the gradient

**Vanishing Gradient Fixes — R-B-S** *(Run Backprop Smoothly)*
- **R**eLU: derivative = 1 for $x > 0$ (no shrinking)
- **B**atch norm: stabilises activations per mini-batch
- **S**kip connections: highway bypassing dead layers

**Overfitting Remedies — D-L-E-D**
- **D**ropout: randomly mute neurons (20–50%)
- **L**1/L2: penalise large weights
- **E**arly stopping: halt when validation loss rises
- **D**ata augmentation: expand training variety

**Optimiser Family — S-M-R-A**
- **S**GD: plain step against gradient
- **M**omentum: ball rolling downhill (damps oscillation)
- **R**MSProp: per-parameter adaptive rate
- **A**dam: **M**omentum + **R**MSProp (the default)

**Memory-Wall Remedies — T-S-Q-B-K**
- **T**ensor Cores: 1-cycle matrix multiply (mixed precision)
- **S**ystolic arrays (TPU): grid flow, fewer memory trips
- **Q**uantisation: FP32 → INT8 (4× smaller, faster)
- **B**atching: amortise weight loads across inputs
- **K**ernel fusion: keep intermediates in registers

---

### Catchy Acronyms & Visual Hooks

| Concept | Quick Memory Rule | Visual / Mental Hook |
| --- | --- | --- |
| **L1 vs L2** | **L1 = Lasso = Zero**; **L2 = Ridge = Shrink** | L1 has sharp diamond corners (hits 0, sparse); L2 is a smooth circle (shrinks evenly) |
| **Adam** | **Ada**ptive **M**omentum = **Momentum + RMSProp** | Combines velocity (direction) + per-weight brake/gas |
| **Parameter Count** | **$M(N + 1)$** | **M** outputs × (**N** inputs + **1** bias each) |
| **Roofline Model** | **Slope = Memory**, **Ceiling = Compute** | Steep ramp = starving for data; flat roof = max FLOPs |
| **Loss Picker** | **MSE** (regression) vs **Cross-Entropy** (classes) | Outliers? Use **MAE/Huber**. Imbalanced classes? Use **Focal** |
| **Param vs Hyperparam** | **Learned** vs **Set** | Weights/biases = learned in class; LR/batch/epochs = syllabus |
