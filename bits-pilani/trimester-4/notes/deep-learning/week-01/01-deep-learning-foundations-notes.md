# Week 1: Deep Learning Foundations

## Where this fits
This is the first note of the course, so it answers the most basic question: what is deep learning, and how does a neural network actually get better at a task? Everything later in the course is a variation on the machinery introduced here. Weeks 2 and 3 specialise the network for images (convolutional networks, then famous architectures such as VGG, YOLO and U-Net). Week 4 specialises it for sequences (recurrent networks), and Weeks 5 to 7 replace recurrence with attention (Transformers, BERT, GPT, Vision Transformers). Weeks 8 to 10 use networks to generate data (autoencoders, GANs, diffusion), Week 11 uses them to choose actions (reinforcement learning), Week 12 covers adapting large models (fine-tuning, retrieval, agents), and Week 13 revises the lot.

Every one of those models is trained with the same loop, scored with a cost function, tuned with a learning rate, built from layers whose parameters you can count, and run on hardware that has physical limits. This week teaches exactly those five things, in that order.

A single running example is used throughout: a **photo-tagging network** that looks at a picture and says "cat", "dog" or "car". A second, smaller example, predicting a house price, appears where a number (regression) is more natural than a label.

## What you will learn
- Explain how deep learning replaces hand-written features with representations the network learns from raw data.
- Walk through the four-step training loop (forward pass, error, backpropagation, update) and explain why gradients can vanish and how to prevent it.
- Tell parameters from hyperparameters, and explain how the learning rate and the optimiser (SGD to Adam) steer training.
- Choose a cost function (MSE, cross-entropy and others) and read the loss landscape it creates, including how regularisation changes it.
- Count the parameters of a linear layer with $M(N+1)$ and explain why moving data, not arithmetic, usually limits speed.

## Key terms

| Term | Plain meaning | Example in the photo tagger |
| --- | --- | --- |
| Feature | A measurable attribute the algorithm uses to decide | "Has pointed ears", "pixel brightness at row 10" |
| Neural network | A large, flexible function built from layers: input, hidden, output | Pixels in, "cat/dog/car" scores out |
| Parameter | A number the network learns (weights and biases) | The strength of one connection between two neurons |
| Hyperparameter | A setting you choose before training | Learning rate, batch size, number of epochs |
| Loss / cost | Score of how wrong the network is: loss for one example, cost averaged over the training set | "It gave the true class only 5% probability" |
| Gradient | The direction and steepness in which the cost changes if a weight changes | Tells a weight whether to go up or down |
| Epoch / batch | One full pass over the data / the small group of examples processed together | 10,000 photos split into batches of 32 |
| Overfitting | Memorising the training data instead of learning a rule that generalises | Perfect on training photos, poor on new ones |

## Part 1: What deep learning is, and how a network learns

### 1.1 Rules written by people versus rules learned from data
![Who finds the features: traditional ML hand-codes them, deep learning learns a feature hierarchy](diagrams/01-traditional-vs-deep-learning.svg)

Suppose you want software that tags faces in photos. In **traditional machine learning**, an expert decides which **features** matter (the measurable attributes the algorithm will look at), codes them, and the machine only tunes how much weight each feature gets. This is expensive, slow and tied to one domain. It is also brittle: a rule that works in the lab breaks when the lighting changes or noise increases, and raw pixels, audio and documents do not reduce neatly to hand-written rules. Writing a rule for every shadow, angle and expression of a face is impossible.

**Deep learning** removes the expert from that step. A neural network takes raw data at its input layer, transforms it through hidden layers, and produces the answer at the output layer. Stripped of hype, it is a giant, flexible function: input, function, output. Its power comes from layers, parameters and depth; deep enough, it can approximate any non-linear relationship (it is a universal approximator).

What happens inside is called **representation learning**. The network builds its own internal description of the data. Examples that start out jumbled end up reshaped so that similar ones cluster together and the boundaries between classes are clean, even though nobody told the network what a cat looks like. The description is built in a hierarchy, each level from the one below:

- early layers: edges, sharp corners, simple textures;
- middle layers: components, curves, specific shapes;
- deepest layers: cars, human faces, entire scenes.

| Aspect | Traditional ML | Deep learning |
| --- | --- | --- |
| Data | Structured, tabular; works with limited data | Unstructured (images, audio, text); needs massive data |
| Cost | Faster and cheaper to train | Expensive; needs GPU compute |
| Features | Intensive manual engineering | Learned automatically (representation learning) |
| Transparency | Highly interpretable | Closer to a black box |

The table shows that deep learning is a trade, not an upgrade everywhere: you give up data, compute and interpretability to avoid feature engineering. With a small, structured dataset, traditional ML is usually the better choice. Where the trade pays off, the uses are broad: vision (self-driving cars, tumour detection), language (large language models, translation), audio (voice assistants), healthcare (drug discovery, AlphaFold), games and robotics (AlphaGo, robot control) and science (climate, particle physics, genomics). The work shifts from writing programs to curating data and designing objectives.

That describes what a trained network does. The next section describes how it gets there.

### 1.2 The training loop
![Training loop: forward pass, loss, backpropagation, weight update](diagrams/02-training-loop.svg)

A new network starts with random weights, so the photo tagger's first guesses are no better than chance. It improves through a four-step feedback loop, repeated until it works. Think of throwing darts blindfolded: throw, hear how far off you were, adjust your arm, throw again.

```mermaid
flowchart LR
  A[1 Forward pass] --> B[2 Error via loss]
  B --> C[3 Backpropagation]
  C --> D[4 Weight update]
  D --> A
```

1. **Forward pass.** A photo flows through the layers and comes out as a prediction.
2. **Error.** A loss function measures the gap between the prediction and the true label.
3. **Backpropagation.** The error is traced from the output layer back to the input, telling every weight how much it contributed. Using the chain rule it computes the gradient of the error with respect to every weight. It reuses the forward architecture in reverse, which makes it efficient.
4. **Update.** Gradient descent changes each weight a small step against its gradient. Picture the error as a landscape of peaks and valleys: the gradient points uphill, so stepping the opposite way lowers the cost, step by step, towards a minimum.

The loop only works if gradients actually reach every layer. Sometimes they do not, which is the next problem.

### 1.3 When the loop stalls: vanishing gradients and activations
![Gradient shrinking as it is multiplied by factors below 1 on the way back to early layers](diagrams/03-vanishing-gradients.svg)

Backpropagation multiplies local derivatives layer after layer. If each factor is below 1, the product shrinks exponentially. For example, with four layers contributing 0.9, 0.7, 0.4 and 0.2:

$$0.9 \times 0.7 = 0.63,\quad 0.63 \times 0.4 = 0.252,\quad 0.252 \times 0.2 = 0.0504$$

and each further layer shrinks it more, towards zero. The earliest layers, which learn the edges and textures everything else depends on, receive almost no signal and barely learn. This is the **vanishing gradient** problem.

The main culprit is the **activation function**, the non-linear function applied after each layer's sums. Activations are essential: without them, any stack of layers collapses into a single linear equation. Different activations behave differently:

![Plots of sigmoid, tanh, ReLU and leaky ReLU](diagrams/04-activation-functions.svg)

| Activation | Range / behaviour | Note |
| --- | --- | --- |
| Sigmoid | 0 to 1 | Flattens (saturates) near 0 and 1, where its derivative is tiny: the worst offender |
| Tanh | -1 to 1, zero-centred | Better centred but still saturates |
| ReLU | $\max(0,x)$ | Derivative is 1 for positive input; fast workhorse; can leave "dead" neurons |
| Leaky ReLU / ELU | Small slope for negative input | Keeps a small gradient alive |

Three upgrades fix vanishing gradients: **ReLU** (constant derivative of 1 for positive inputs, so no shrinking), **batch normalisation** (stabilises the activations across each mini-batch) and **skip connections** (alternative paths that let gradients bypass roadblocks).

### 1.4 When the loop works too well: overfitting
![Training loss falls while validation loss rises after the early-stopping point](diagrams/05-overfitting.svg)

Once gradients flow, a different failure appears. The goal is **generalisation**, doing well on photos the network has never seen. A model that scores perfectly on training data but fails in production has **overfit**. The signs: training accuracy stays high while validation accuracy drops, and the two loss curves diverge.

Four remedies are standard: **dropout** (switch off random neurons during training to force redundant representations), **L1/L2 penalties** (keep weights small), **early stopping** (halt when validation loss stops improving) and **data augmentation** (widen the training set with varied copies, such as flipped photos).

So far the loop has been described as if its settings were given. Part 2 covers the settings you control and how they are chosen.

## Part 2: Steering training: learning rate, optimisers and cost functions

### 2.1 What you set versus what the network learns
**Parameters** (weights and biases) are the knowledge the model accumulates, like a student over a semester; the optimiser sets them automatically. **Hyperparameters** are fixed before training: epochs, batch size, learning rate, optimiser choice and dropout rate, like the textbooks and study schedule.

Training data is processed in rhythm. An **epoch** is one complete pass over the dataset, which is split into **batches**. Each cycle loads a batch, computes gradients, updates the weights, and repeats. Small batches give fast, frequent but volatile updates; large batches give smoother, delayed updates and need more memory.

### 2.2 The learning rate
![Descent into a valley with too low, just right and too high learning rates](diagrams/06-learning-rate.svg)

The **learning rate** is the step size taken down the loss landscape, the most critical hyperparameter. Think of walking down a foggy hill: strides too short and you barely move; strides too long and you leap across the valley. A small illustration (not from a real model): let the cost be $w^2$ with the weight at $w=4$, so the gradient is $2w = 8$ and one step gives $w_{\text{new}} = 4 - \text{lr} \times 8$. With lr $=0.1$, $w$ becomes $3.2$, a steady move towards the minimum at 0. With lr $=1.1$, $w$ becomes $-4.8$, further from 0 than it started, so the loss grows.

| Learning rate | Effect |
| --- | --- |
| Too low | Crawls; gets trapped in small dips |
| Just right | Smooth convergence to the lowest loss |
| Too high | Overshoots the valley; loss oscillates or destabilises |

Several **stability tools** make the choice less delicate:
- Learning-rate decay (step or $1/t$ schedules): large strides early, smaller ones near the valley.
- Early stopping when validation error plateaus.
- Shuffling the data every epoch, so the network cannot memorise the order.
- Dropout at 20-50% and batch normalisation, which also allows higher learning rates.

### 2.3 Optimisers
![Optimiser family tree: SGD, momentum, RMSProp and Adam](diagrams/07-optimiser-family.svg)

The optimiser decides how the gradient becomes a step. Each member of the family fixes a weakness of the one before.

| Optimiser | Idea | Fixes |
| --- | --- | --- |
| SGD (stochastic gradient descent) | Step against the gradient | The foundation |
| SGD with momentum | Adds velocity from past gradients, like a ball rolling downhill | Damps oscillation |
| RMSProp | Per-parameter rate from a running average of squared gradients | Suits non-stationary problems such as recurrent networks |
| Adam | Momentum plus RMSProp | The default choice |

The learning rate and optimiser need a score to descend. That score is the cost function.

### 2.4 Cost functions: telling the network how wrong it is
![MSE parabola and cross-entropy loss curve against predicted probability](diagrams/08-cost-functions.svg)

A **loss** is the error on one data point; the **cost** is the average loss over the training set, and the cost is what the optimiser minimises. Choosing the wrong one is like navigating London with a map of New York: the network learns the wrong lesson.

- **Regression** (predict a number, such as a house price): **mean squared error (MSE)**, the average of squared differences between prediction and truth. Squaring keeps errors positive and punishes big misses most.
- **Classification** (predict a class, such as our cat/dog/car): **cross-entropy**, which measures the "surprise" between the predicted and true distributions. A Softmax step first turns scores into probabilities; then the loss for one example is $-\log p(\text{true class})$.

For the photo tagger, if the network gives the true class a probability of 0.9, the loss is $-\ln 0.9 \approx 0.105$; at 0.5 it is about $0.693$; at 0.01 it is about $4.605$. A confident wrong answer is punished severely, which is the point.

### 2.5 The loss landscape
![Loss curve with local minimum, plateau and global minimum](diagrams/09-loss-landscape.svg)

The cost, viewed across all weights, forms a terrain the optimiser must cross.

- **Global minimum:** the true optimum.
- **Local minimum:** a pocket that traps plain optimisers.
- **Plateau:** gradients near zero, so progress stalls.
- **Saddle point:** slopes up in one direction and down in another; in high dimensions this is the main obstacle.

A gradient gives direction, not curvature. Adam adds momentum and curvature-like information (analogous to the Hessian, the matrix of second derivatives) to cross plateaus and saddles. This is why optimiser choice from 2.3 matters.

### 2.6 Regularisation and specialised losses
![Shapes of L2, L1 and Huber penalties](diagrams/10-regularisation-and-losses.svg)

A low training loss can hide overfitting, so the cost itself can be reshaped. Adding a penalty on the weights smooths the terrain and keeps the model simple. Other losses suit specific data problems.

| Term | Effect |
| --- | --- |
| L2 (Ridge) | Adds the sum of squared weights; smooths and keeps weights small |
| L1 (Lasso) | Adds the sum of absolute weights; sharp corners drive weights to exactly 0 (sparse model) |
| MAE (mean absolute error) | Linear penalty, robust to outliers, non-differentiable at 0 |
| Huber | Quadratic for small errors, linear for large ones |
| Focal | Down-weights easy examples; for severe class imbalance |
| KL divergence | Compares whole distributions; used in variational autoencoders (Week 8) and knowledge distillation |

To choose a loss: define the task (regression, classification or ranking), inspect the data for imbalance, noise and outliers, shortlist (MSE, MAE, cross-entropy, focal, Huber), then monitor the loss curves.

With a loop, a learning rate and a cost in hand, we can now look at the object being trained.

## Part 3: The layer being trained, and the hardware that runs it

### 3.1 The linear layer and counting its parameters
![Linear layer with 3 inputs and 2 outputs showing weights, biases and parameter count](diagrams/11-linear-layer.svg)

Every model, from small vision networks to the largest Transformers, is built from the **linear (fully connected) layer**: every input neuron connects to every output neuron, and the layer projects the input vector into a new representation. The layer computes

$$y = f(Wx + b)$$

where $x$ is the input ($N \times 1$), $W$ is the weight matrix, $b$ is a bias vector that shifts each output independently, and $f$ is an activation that adds non-linearity. The shape of $W$ encodes the design: columns correspond to inputs and rows to outputs, so $N$ inputs to $M$ outputs gives $W$ of shape $M \times N$, $b$ of shape $M \times 1$ and $y$ of shape $M \times 1$. Each row of $W$ holds the weights of one output neuron.

Every learnable value is a weight or a bias. There are $M \times N$ weights and one bias per output, $M$ in all:

$$\text{parameters} = M \times N + M = M(N+1)$$

Worked example from the figure: 3 inputs, 2 outputs. Weights: $2 \times 3 = 6$. Biases: $2$. Total: $6 + 2 = 8$. Always identify $N$ and $M$ first. A layer from 1,000 inputs to 10 class scores has $10 \times (1000 + 1) = 10{,}010$ parameters, which is how a model's size can balloon until it exhausts GPU memory.

The same geometry serves both directions. In the forward pass the layer is one matrix multiplication, with the bias broadcast across the whole batch. In backpropagation the gradients flow back through the transpose $W^T$, distributing error responsibility without recomputing the geometry. Linear layers run as **GEMMs** (General Matrix Multiplications), the most heavily optimised operation on a GPU: wider layers parallelise better, batch size changes how data is tiled across cores without changing the parameter count, and contiguous memory gives fast, coalesced reads.

Knowing the size of a layer says how much work and memory it needs. Whether the hardware can supply that data fast enough is the last question.

### 3.2 The memory wall
![Memory wall: moving data from HBM to the compute core costs more than computing](diagrams/12-memory-wall.svg)

Transistor improvements have slowed, and moving data now costs more than using it. The energy to move a tensor from High Bandwidth Memory (HBM) across the chip to the compute core is orders of magnitude greater than the energy to compute with it. This **memory wall** is the main physical bottleneck of deep learning. As a scale: one self-driving prototype generates about 6 GB every 30 seconds and needs liquid cooling. The future is not only larger models but efficient ones.

A **CPU** has a few complex cores built for sequential logic and low latency. A **GPU** has thousands of simpler cores that run millions of matrix operations at once, tuned for throughput, which is what deep learning needs. Sequential programs need extra software to run in parallel on a GPU.

### 3.3 The Roofline model
![Roofline plot with memory-bound slope and compute-bound ceiling](diagrams/13-roofline.svg)

The **Roofline model** plots performance against **arithmetic intensity**, the number of operations performed per byte of data moved. On the steep diagonal a program is **memory-bound**: it waits for data, and extra processing power does not help. On the flat ceiling it is **compute-bound**, limited by peak FLOPs (floating-point operations per second). Formally:

$$\text{runtime} = \max\left(\frac{\text{compute}}{\text{peak compute}}, \frac{\text{data moved}}{\text{peak bandwidth}}\right)$$

A kernel that cannot reuse data in registers or caches gains nothing from more FLOPs.

### 3.4 Hardware and software remedies

| Remedy | What it does |
| --- | --- |
| Tensor Cores (NVIDIA) | Matrix-matrix multiply in one clock cycle; the H100 reaches hundreds of TFLOPs with mixed precision |
| TPU systolic arrays (Google) | Data flows through a grid in a pipelined wave, with few trips to memory |
| Quantisation | 32-bit floats to 8-bit integers: 4x smaller, faster inference |
| Batching | Many inputs per operation; amortises the cost of loading weights |
| Kernel fusion | Several operations in one GPU pass; intermediates stay in registers |

All three software strategies reduce data movement, which is the actual limit. Peak TFLOPS can deceive: real speed depends on the balance of compute and bandwidth, so algorithms and hardware are best designed together.

## How the pieces connect
```mermaid
flowchart LR
  A[Network = flexible function] --> B[Training loop: forward, error, backprop, update]
  B --> C[Loss and learning rate steer the loop]
  C --> D[Layers sized by M times N plus 1]
  D --> E[Memory movement limits speed]
```
The network is a function (Part 1); the loop trains it, guided by the cost, learning rate and optimiser (Part 2); and the layers that make it up have a countable size and a hardware speed limit (Part 3).

## Common mistakes
- Treating deep learning as better everywhere; with small structured data, traditional ML is cheaper and more interpretable.
- Removing activation functions: the whole stack collapses into one linear equation.
- Calling the learning rate a parameter. It is a hyperparameter; you set it and the model does not learn it.
- Trusting low training loss: it can hide overfitting, so check validation curves.
- Swapping $N$ and $M$ when sizing a layer; identify input and output dimensions first.
- Judging hardware by peak TFLOPS: a memory-bound kernel gains nothing from more FLOPs.

## Quick recall
**Q:** What does deep learning automate? **A:** Feature engineering, via representation learning; the cost is data, compute and interpretability.
**Q:** Four training steps in order? **A:** Forward pass, error, backpropagation, weight update.
**Q:** Why do gradients vanish and how to fix? **A:** Chain-rule products of derivatives below 1 and saturating Sigmoid; use ReLU, batch norm, skip connections.
**Q:** Learning rate: parameter or hyperparameter, and what if too high? **A:** Hyperparameter; it overshoots and loss oscillates or diverges.
**Q:** What does Adam combine? **A:** Momentum and RMSProp.
**Q:** Loss for house prices vs image classes? **A:** MSE vs cross-entropy ($-\log p$ of true class).
**Q:** Which penalty gives sparse weights? **A:** L1 (Lasso).
**Q:** Parameters in a layer from 3 inputs to 2 outputs? **A:** $M(N+1) = 2 \times 4 = 8$.
**Q:** A kernel sits on the diagonal of the Roofline. What limits it? **A:** Memory bandwidth; quantisation, batching and kernel fusion all cut data movement.

## One-line summary
A network is a flexible function learned by a loop of forward pass, loss, backprop and update, steered by the loss and learning rate, sized by $M(N+1)$, and limited in speed by memory movement.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**Training Loop - F-E-B-U**
- **F**orward pass: compute prediction
- **E**rror: measure gap with loss
- **B**ackpropagation: chain-rule gradients backward
- **U**pdate: step downhill against the gradient

**Vanishing Gradient Fixes - R-B-S** *(Run Backprop Smoothly)*
- **R**eLU: derivative = 1 for $x > 0$ (no shrinking)
- **B**atch norm: stabilises activations per mini-batch
- **S**kip connections: highway bypassing dead layers

**Overfitting Remedies - D-L-E-D**
- **D**ropout: randomly mute neurons (20-50%)
- **L**1/L2: penalise large weights
- **E**arly stopping: halt when validation loss rises
- **D**ata augmentation: expand training variety

**Optimiser Family - S-M-R-A**
- **S**GD: plain step against gradient
- **M**omentum: ball rolling downhill (damps oscillation)
- **R**MSProp: per-parameter adaptive rate
- **A**dam: **M**omentum + **R**MSProp (the default)

**Memory-Wall Remedies - T-S-Q-B-K**
- **T**ensor Cores: 1-cycle matrix multiply (mixed precision)
- **S**ystolic arrays (TPU): grid flow, fewer memory trips
- **Q**uantisation: FP32 to INT8 (4x smaller, faster)
- **B**atching: amortise weight loads across inputs
- **K**ernel fusion: keep intermediates in registers

---

### Catchy Acronyms & Visual Hooks

| Concept | Quick Memory Rule | Visual / Mental Hook |
| --- | --- | --- |
| **L1 vs L2** | **L1 = Lasso = Zero**; **L2 = Ridge = Shrink** | L1 has sharp diamond corners (hits 0, sparse); L2 is a smooth circle (shrinks evenly) |
| **Adam** | **Ada**ptive **M**omentum = **Momentum + RMSProp** | Combines velocity (direction) + per-weight brake/gas |
| **Parameter Count** | **$M(N + 1)$** | **M** outputs x (**N** inputs + **1** bias each) |
| **Roofline Model** | **Slope = Memory**, **Ceiling = Compute** | Steep ramp = starving for data; flat roof = max FLOPs |
| **Loss Picker** | **MSE** (regression) vs **Cross-Entropy** (classes) | Outliers? Use **MAE/Huber**. Imbalanced classes? Use **Focal** |
| **Param vs Hyperparam** | **Learned** vs **Set** | Weights/biases = learned in class; LR/batch/epochs = syllabus |
