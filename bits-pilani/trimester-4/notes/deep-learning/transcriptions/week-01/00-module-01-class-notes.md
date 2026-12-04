# Module 1: Deep Learning Foundations

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Six topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** Foundations of deep learning — Lesson 1
  - **1.** Deep learning versus traditional machine learning
  - **2.** The neural network training pipeline
- **Part B.** Optimisation and loss functions — Lesson 2
  - **3.** Learning rate and optimisation challenges
  - **4.** Cost functions
- **Part C.** Neural network architecture and efficiency — Lesson 3
  - **5.** Linear layers and parameter counting
  - **6.** Efficiency of neural networks

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
This module lays the foundations of deep learning. It begins with the shift from human-engineered features
to representation learning, then opens up the training pipeline — the forward pass, error, backpropagation
and update — and the obstacles that stop it learning.
It then turns to the levers an engineer controls: hyperparameters, the learning rate, modern optimisers and the
choice of cost function, before closing with the linear layer as the building block of every architecture and the
physical limits of the hardware that runs it. One idea runs through all six topics: a neural network is a giant,
flexible function; training is an iterative search down a loss landscape; and efficiency is set by physics as much
as by maths.

### Learning objectives
By the end of this module, you will be able to:
1. Explain how deep learning differs from traditional machine learning, and why representation learning replaces manual feature engineering.
2. Describe the training pipeline — forward pass, error calculation, backpropagation and weight update — and the vanishing gradient problem with its remedies.
3. Distinguish parameters from hyperparameters, and choose learning rates, batch sizes, optimisers and stability tools.
4. Select the appropriate cost function for regression and classification, and read the loss landscape it creates.
5. Compute weight-matrix shapes and parameter counts for linear layers, and explain how memory bandwidth, the Roofline model and acceleration strategies dictate real execution speed.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Rulebooks versus learned representations; a network as a function; applications | 1 · Foundations | LO 1 |
| 2 | The four-step loop; gradient descent; vanishing gradients; activations; overfitting | 1 · Foundations | LO 2 |
| 3 | Parameters vs hyperparameters; epochs and batches; learning rate; optimisers | 2 · Optimisation and loss | LO 3 |
| 4 | Loss vs cost; MSE and cross-entropy; the landscape; L1/L2; specialised losses | 2 · Optimisation and loss | LO 4 |
| 5 | The fully connected layer; W as M × N; M(N + 1) parameters; GEMMs | 3 · Architecture and efficiency | LO 5 |
| 6 | The memory wall; CPU vs GPU; the Roofline model; Tensor Cores; quantisation | 3 · Architecture and efficiency | LO 5 |

## Deep Learning Versus Traditional Machine Learning

### Part A: Foundations of Deep Learning — Lesson 1
*Topic 1 of 6 · Serves learning objective 1*

### A rulebook for every face
A rulebook for every variation of a human face — every shadow, angle and expression — is impossible, yet
traditional machine learning spent decades building exactly that. Deep learning flipped the script: instead of telling
the computer the rules, we build massive functions that learn the rules themselves.

### The traditional way, and its flaw
In conventional machine learning, features — the measurable attributes an algorithm decides on — are discovered,
isolated and coded by human experts; the machine only tunes weights within that boundary. Humans overspecify:
a rule that works in the lab breaks when lighting shifts or noise rises, and raw pixels, audio and documents resist
deterministic rules. Relying on experts is expensive, domain-dependent and slow.

### A neural network is a function
Neural networks take raw data at the input layer, transform it through hidden layers and produce the answer at the
output layer, extracting their own degrees of abstraction. Stripped of hype, a network is a giant, flexible function:
input, function, output. Its power comes from layers, parameters and depth — deep enough, it is a universal
approximator.
> *WRITE THE RULES, OR LEARN THEM — TRADITIONAL ML VERSUS DEEP LEARNING*
TRADITION AL ML · human-engineered features                                                                      DEEP LEARNING · features learned from raw data
raw                    expert                  algorithm                    output
raw data                 input layer             hidden layers ×n      output layer
data                designs features           tunes weights
works on clean lab data, breaks when lighting shifts or noise rises                                              a giant, flexible function: input → function → output
the expert is the bottleneck: expensive, domain-bound, slow to scale                                             deep enough, it is a universal approximator of non-linear relationships
> *AHIERARCHYOFLEARNEDFE AT URES — EACHLEVELBUI LT FROMTHEONEBE LO W, NONEDESIGNED BY HAND*
> *EAR LY L AY ERSI NT ERMEDI AT EL AY ERSDEEPESTL AY ERS*
raw edges, sharp corners, simple textures                                   components, curves, specific shapes                                    cars, human faces, entire scenes
SIDE BY SIDE
TRAD IT IONALML DEEP LEARNING
Data                                                structured, tabular; works with limited data                                      unstructured — images, audio, text; needs massive data
Cost                                                faster and cheaper to train                                                       expensive training, GPU compute
Features                                            intensive manual engineering                                                      fully automated representation learning
Transparency                                        highly interpretable                                                              closer to a black box
*Figure 1.1 Two pipelines, the hierarchy of learned features, and the paradigms side by side.*

### Representation learning
Deep networks construct an internal representation of their environment. Raw examples that sit jumbled are
reshaped into a semantic representation where similar examples cluster and clean boundaries divide the
categories — nobody told the network what each looks like. The hierarchy is built upwards: edges, corners and
textures; then curves and shapes; then cars, faces and scenes.

### Where it is used, and where it is going
Representation learning powers self-driving cars and tumour detection in vision; large language models and
translation in language; voice assistants in audio; drug discovery and AlphaFold in healthcare; AlphaGo and
robotic control; climate, particle physics and genomics in science. The shift is from writing programs to curating
data and designing objectives.

## The Neural Network Training Pipeline
*Topic 2 of 6 · Serves Learning Objective 2*

### Born blind
A network starts life with random weights, so its first predictions are guesses. It becomes useful through a four-
step feedback loop repeated until it works — and when gradients vanish, the loop stalls.

### The loop and backpropagation
Data travels forward through the layers to a prediction; a loss function quantifies the gap from the ground truth.
Backpropagation then tells every node how much it contributed to that error, tracing it from the output layer back
to the input and computing the gradient of the error with respect to every weight. It reuses the forward pass's
architecture in reverse, which is what makes it efficient. Gradient descent treats the errors as a loss landscape of
peaks and valleys: the gradient points uphill, so stepping against it reduces cost step by step until a minimum.
> *THEFOUR - STEPFEEDBACK LO OP — ANDWH AT STOPSITLEARNING*
> *1 · FOR WA RD PA SS2 · ERROR 3 · B AC KPRO PAG AT ION4 · UP DAT E*
data flows through the layers                  a loss function measures the                           trace the error back; the gradient                the optimiser adjusts the weights;
to a prediction                                gap from the true target                               for every weight, via the chain rule              repeat until useful
GRADIENT DESCENT · cost vs one weight                              VANISHING GRADIENTS · the chain rule multiplies local derivatives
start
> *0.9                0.7                  0.4                0.2           ≈0*
output layer ← … ← earliest layers: almost no signal to learn from
Sigmoid flattens near 0 and 1 — saturated zones with tiny derivatives
fixes:      ReLU (derivative 1 when positive) · Batch Normalisation · skip connections
step against the gradient    minimum                               without activations, any depth collapses to one linear equation
ACTI VAT IONSANDOVERFITTING
> *SIGMOID · TA NHRe LU LEAKYRe LU · E LU OV ERF IT TINGSIGNS*
0 to 1 · −1 to 1 (centred)                     the workhorse: fast, simple                            a small gradient survives                         train ↑ while validation ↓;
both saturate                                  can leave “dead neurons”                               for negative inputs                               curves diverge; fails in production
Regularisation: dropout · L1 and L2 penalties · early stopping · data augmentation
*Figure 2.1 The feedback loop, a walk down the cost curve, how gradients vanish, and the activations and regularisers that keep training*
healthy.

### Vanishing gradients and their fixes
In deep architectures the chain rule multiplies local derivatives layer after layer; if each is slightly below one the
product shrinks exponentially, and the earliest layers receive almost no signal. Sigmoid is the worst offender: it
flattens near 0 and 1, where its derivative is tiny. Three upgrades fix it — ReLU, which passes positive inputs with a
constant derivative of one; batch normalisation, which stabilises activations across mini-batches; and skip
connections, alternative pathways that let gradients bypass roadblocks.

### Activation functions
Activations give networks non-linear power — without them any stack of layers collapses into one linear equation.
Sigmoid squashes to 0–1, Tanh centres on −1 to 1 but still saturates, ReLU is the fast workhorse though it can
leave dead neurons, and Leaky ReLU and ELU keep a small gradient alive for negative inputs.

### Overfitting and regularisation
The goal is generalisation to unseen data. A model that scores perfectly on training data but fails in production
has overfit: training accuracy stays high while validation drops and the loss curves diverge. Dropout deactivates
random neurons to force redundant representations, L1 and L2 penalties keep weights small, early stopping halts
training when validation loss stops improving, and data augmentation widens the training set.

## Learning Rate and Optimisation Challenges

### Part B: Optimisation and Loss Functions — Lesson 2
*Topic 3 of 6 · Serves learning objective 3*

### The Goldilocks problem
Too small a learning rate and the model takes an eternity and gets trapped in local dead-ends; too large and it
overshoots and destabilises. Finding the rate that is just right is the Goldilocks problem of AI.

### Parameters versus hyperparameters
Parameters — weights and biases — are the knowledge the model accumulates during training, like a student over
a semester. Hyperparameters are the settings fixed before training: the textbooks, curriculum and study schedule.
An epoch is one full pass of the dataset, split into batches: small ones give fast, frequent, volatile updates; large
ones smoother, delayed updates with more memory overhead.
> *THELEVERSYOUCONTROL — HYPER PA RAMETERS , THEGOLDI LO CKSR AT E , ANDSMA RT EROPTIMISERS*
PARAME TERS · learned by the model                                                                                HYPERPARAME TERS · set by you, before training
weights and biases — the knowledge a student gains over a semester                                                the textbooks, curriculum and study schedule
set automatically during training                                                                                 epochs · batch size · learning rate · optimiser · dropout rate
THE RHYTHM OF TRAINING
EPOCH          one complete pass of the whole dataset — one full revision                                         THE LOOP
BATCH          small → fast, frequent, volatile updates
load a batch      compute gradients      update weights      repeat
large → smooth, stable, delayed, memory-hungry
> *THELEARNINGR AT E — STEPSIZEDOWNTHE LO SSLANDSCAPE*
> *TO O LO WSWEETSP OT HIGH MUCH TO OHIGH*
microscopic steps; painfully slow;                    converges smoothly and efficiently                        overshoots the valley;                                   bounces upward;
trapped in local dips                                 to the lowest loss                                        loss oscillates                                          training destabilises
BEYOND SGD
> *SGD                                                   + MOMENTUM                                                RMSProp                                                  ADAM*
the foundation                                        velocity from past gradients                              per-parameter adaptive rate                              momentum + RMSProp — the default
stability: learning-rate decay (step, 1/t) · early stopping on validation error · shuffle every epoch · dropout 20–50% · batch norm allows higher rates
*Figure 3.1 What the model learns versus what you set, the training rhythm, four learning-rate scenarios, and the optimiser family tree.*

### The learning rate
The learning rate is the most critical hyperparameter: the step size down the loss landscape. Too low and training
crawls into suboptimal dips; too high and it overshoots the valley, the loss oscillates or destabilises. The sweet
spot converges smoothly to the lowest loss.

### Stability tools
Learning-rate decay takes large strides early and slows — step or 1/t decay — as the valley nears; early stopping
halts when validation error plateaus; data shuffling randomises order every epoch so the network cannot
memorise a sequence.

### Beyond SGD
SGD with momentum adds a velocity term from past gradients — a ball gaining speed downhill — damping
oscillation. RMSProp adapts the rate per parameter using a running average of recent squared gradients, suited to
non-stationary problems such as recurrent networks. Adam combines both and is the default. With L1/L2, dropout
at 20–50%, batch normalisation — which permits higher rates — and augmentation, models generalise rather than
memorise.

## Cost Functions
*Topic 4 of 6 · Serves Learning Objective 4*

### A mathematical compass
How does a network know it made a mistake, and how severe? It uses a cost function — and the wrong one is a
map of New York for navigating London.

### Loss versus cost, MSE versus cross-entropy
A loss function measures the error of one data point; a cost function averages those losses over the whole
training set and is what optimisers minimise. For regression, MSE averages the squared differences between
predictions and truth — squaring keeps errors positive and punishes large deviations most. For classification,
cross-entropy measures the "surprise" between predicted and true distributions; with Softmax turning scores into
probabilities, the loss is −log of the probability given to the true class, climbing steeply as it falls.
> *THEM AT HEM AT ICALCOM PA SS — WHICH LO SS , ANDTHETERRAINITCRE AT ES*
LOSS FUNCTION                  error of one data point — local feedback                                        REGRESSION → MSE               mean squared error; big misses hurt most
COST FUNCTION                  the average over the whole training set — what optimisers minimise              CLASSIFICATION → CROSS-ENTROPY                with Softmax; “surprise”
> *CROSS-ENTROPY = −log p(true class)                                         THE LOSS LANDSCAPE*
GLOBAL MINIMUM            the true optimum
LOCAL MINIMUM             traps plain optimisers
confident and wrong:                                                                                                  PLATEAU                   gradients ≈ 0, stagnation
the loss climbs steeply
SADDLE POINT              up one way, down another
p→0                                              p→1                  ADAM reads curvature and momentum to cross plateaus and saddles
> *REGULARIS AT IONRESHAPESTHETERRAIN · ANDTHESPECIALISED LO SSES*
> *L2 · RIDGE                                            L1 · LASSO                                             MAE · HUBER                                  FOCAL · KL*
sum of squared weights —                              sum of absolute weights —                              robust to outliers · quadratic               down-weights easy cases ·
smooths; keeps weights small                          sharp corners; sparse models                           near zero, linear far away                   divergence between distributions
Choosing: define the task → inspect for imbalance, noise, outliers → shortlist MSE, MAE, cross-entropy, focal, Huber → monitor the curves
*Figure 4.1 The two core losses, the cross-entropy curve, the features of a loss landscape, and how regularisation and specialised losses*
reshape it.

### The loss landscape
Gradient descent navigates a multi-dimensional terrain. Global minima are the true optimum; local minima are
deceptive pockets that trap optimisers without momentum; plateaus stall progress because gradients drop near
zero. In high dimensions the primary obstacle is the saddle point, sloping up in one direction and down in another.
Gradients give direction, not curvature, so Adam adds momentum and curvature-like information analogous to the
Hessian.

### Regularisation reshapes the terrain
A low training loss can hide overfitting. L2 (Ridge) adds the sum of squared weights, smoothing the landscape
and keeping weights small; L1 (Lasso) adds the sum of absolute weights, whose sharp corners drive unimportant
weights to zero for sparse models.

### Choosing the loss
Define the task — regression, classification or ranking; inspect the data for imbalance, noise and outliers; shortlist
MSE, MAE, cross-entropy, Focal or Huber loss; then monitor the curves. MAE penalises linearly and resists outliers
but is non-differentiable at zero; Huber is quadratic for small errors and linear for large; Focal loss down-weights
easy examples for severe class imbalance; KL divergence compares whole distributions and underpins variational
autoencoders and knowledge distillation.

## Linear Layers and Parameter Counting

### Part C: Neural Network Architecture and Efficiency — Lesson 3
*Topic 5 of 6 · Serves learning objective 5*

### The building block behind every model
Every model, from basic vision networks to the largest transformers, relies on the linear layer — and a model
whose parameters you cannot count can balloon and exhaust GPU memory.

### The fully connected layer
Every input neuron connects to every output neuron, and the layer projects the input vector into a new
representation. The input x is multiplied by the weight matrix W, a bias vector b shifts each result independently,
and an activation f adds non-linearity: y = f(Wx + b). The layer's whole design is expressed by the shape of W:
columns correspond to inputs and rows to outputs, so a layer producing M outputs from N inputs has an M × N
matrix, and an N × 1 input gives an M × 1 output. Each row holds the connection weights of one output neuron.
> *EVERYINPUTTOEVERYOUTPUT — THELINEARL AY ERANDHOWTOCOUNTITS PA RAMETERS*
N = 3 inputs → M = 2 outputs                                            THE L AYER
6 weights
y = f( W · x + b )

### x: N × 1 input · W: M × N weights — columns = inputs, rows = outputs
+2 biases   b: M × 1 bias, one shift per output neuron · f: activation for non-linearity
PARAME TER COUNT
weights M×N + biases M = M(N + 1)
x (N × 1)                             y (M × 1)
always identify N and M first · illustration above: 2 × 3 + 2 = 8
> *FORWARD AND BACKWARD THROUGH THE SAME GEOME TRY*
> *FORWARD PASS                                                                                                    BACKPROPAGATION*
one unified matrix multiplication; the bias is broadcast                                                        gradients flow back through the transpose Wᵀ —
across the whole batch automatically                                                                            error responsibility distributed without recomputing geometry
W H Y G E M M s M AT T E R            linear layers run as General Matrix Multiplications — the most optimised operation on a GPU. Wider layers parallelise
better; batch size changes how data is tiled across cores; contiguous memory layouts give fast, coalesced reads.
*Figure 5.1 A small fully connected layer, the formula and the parameter count, and why the same geometry serves forward and backward*
passes.

### Counting parameters
Every learnable value is a weight or a bias. Multiply the N inputs by the M outputs for the weight parameters; add
one bias per output neuron, M in all. The master formula is M × N + M, or M(N + 1). Always identify the input and
output dimensions before calculating — a layer with 3 inputs and 2 outputs, as in the figure, has 2 × 3 + 2 = 8
parameters.

### Forward and backward through one geometry
In the forward pass the computation is a single matrix multiplication, with frameworks broadcasting the bias
across whole batches. In backpropagation the gradients flow back through the same structure via the transpose
of W, distributing error responsibility without recomputing the geometry.

### Why GEMMs matter
Linear layers execute as General Matrix Multiplications, the most intensely optimised operation on modern GPUs.
Wider layers improve parallel efficiency and memory throughput, batch size changes how data is tiled across
cores even when the parameter count is fixed, and contiguous memory layouts give rapid, coalesced reads.

## Efficiency of Neural Networks
*Topic 6 of 6 · Serves Learning Objective 5*

### A hidden crisis
Transistors are hitting physical limits, and moving data from memory to the processing units consumes far more
energy than the arithmetic itself. A single autonomous car prototype generates roughly 6 gigabytes every 30
seconds and needs liquid cooling to stay operational. The future is not only larger models but efficient ones.

### The memory wall
Silicon gains have slowed, so transistor improvements no longer match software scaling. The energy to move a
tensor from High Bandwidth Memory across the chip to the compute core is orders of magnitude greater than the
energy to compute with it — the primary physical bottleneck of deep learning.

### CPUs versus GPUs
A CPU has a few complex cores built for sequential logic, branching and flow control, tuned for low latency on
interactive tasks. A GPU has thousands of simpler cores that execute millions of matrix calculations
simultaneously, tuned for throughput — the architecture deep learning needs. Programs written for sequential
CPUs need additional software to run in parallel on a GPU.
> *THEHIDDENCRISIS — MOVINGD ATA COSTSMORETHANCOMPUTINGWITHIT*
THE MEMORY WALL                                                                                           CPU           a few complex cores · sequential logic, branching · low latency
silicon gains have slowed; moving tensors from High Bandwidth                                             GPU           thousands of simple cores · millions of matrix ops at once · throughput
Memory to the compute core costs orders of magnitude more energy
than the arithmetic itself · one test car: ~6 GB every 30 s, liquid-cooled                                sequential programs need extra software to run in parallel on a GPU
> *THE ROOFLINE MODEL PURPOSE - BUI LT HARD WA RE*
perf
NVIDIA Tensor Cores: matrix-matrix multiply in one clock cycle;
compute-bound                               H100 — hundreds of TFLOPs with mixed precision
the flat ceiling — peak FLOPs                    Google TPUs: systolic arrays — data flows through a grid, few memory trips
memory-bound
waiting for data
THREESOFTWARESTR AT EGIES
> *QUANTISATION                          BATCHING                           KERNEL FUSION*
arithmetic intensity (ops per byte) →
32-bit float → 8-bit int:             many inputs in one operation;      several ops in one GPU pass;
runtime = max( compute ÷ peak compute , data moved ÷ peak bandwidth )                                   4× smaller, faster inference          amortise loading the weights       intermediates stay in registers
Peak TFLOPS deceive: real speed is set by the balance of compute and bandwidth — the future is hardware–software co-design
*Figure 6.1 The memory wall, two processor designs, the Roofline model, purpose-built hardware and three software strategies.*

### The Roofline model
The Roofline model charts performance against arithmetic intensity — operations per byte of data moved. On the
steep diagonal a program is trapped by the memory wall, bandwidth-limited and waiting for data; no raw
processing power helps. On the flat ceiling it is compute-bound. Formally, runtime is the larger of compute ÷ peak
compute and data moved ÷ peak bandwidth: a kernel that cannot reuse data in registers or caches gains nothing
from more FLOPs.

### Hardware and software for the wall
NVIDIA Tensor Cores execute matrix-matrix multiplications in a single clock cycle — the H100 delivers hundreds
of TFLOPs with mixed precision — and Google's TPUs use systolic arrays through which data flows in a pipelined
wave with few trips to memory. On the software side, quantisation compresses 32-bit floats to 8-bit integers for a
4× smaller footprint and faster inference; batching amortises the cost of loading weights across many inputs;
kernel fusion combines sequential operations into one GPU pass with intermediates cached in registers. Peak
TFLOPS deceive: real speed is set by the balance of compute and bandwidth, and the future of AI depends on co-
designing algorithms and hardware.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *MODULE1ONONE PA GE — FROMAGIANTFUNCTIONTOTHEHARDWARETH AT RUNSIT*
DEEP LEARNING FOUNDATIONS
a network is a function; training is a loop; efficiency is physics
> *PA RT A · FOUND AT IONSOFDEEPLEARNING*
> *TOPIC 1                                                                                            TOPIC 2*
Deep learning vs traditional ML                                                                    The training pipeline
rules written by experts vs representation learned from raw data                                   forward pass → error → backpropagation → update
a neural network is a giant flexible function — a universal approximator                           gradient descent walks downhill; chain-rule products can vanish
edges → shapes → objects, none designed by hand                                                    ReLU, batch norm, skip connections · dropout, L1/L2, early stopping
> *PA RT B · OPTIMIS AT IONAND LO SSFUNCTIONS*
> *TOPIC 3                                                                                            TOPIC 4*
Learning rate and optimisation                                                                     Cost functions
parameters are learned; hyperparameters are set — epochs, batches                                  loss per point, cost over the set · MSE for regression
too low crawls, too high overshoots; decay, early stopping, shuffling                              cross-entropy = −log p(true class) for classification
SGD → momentum → RMSProp → Adam                                                                    landscape: minima, plateaus, saddles · L2 smooths, L1 sparsifies
PA RT C · ARCHITECTUREANDEFFICIENCY
> *TOPIC 5                                                                                            TOPIC 6*
Linear layers and parameters                                                                       Efficiency of neural networks
y = f(Wx + b), W is M × N                                                                          moving data costs more than computing; CPU latency vs GPU throughput
parameters = M × N + M = M(N + 1)                                                                  Roofline: memory-bound slope, compute-bound ceiling
backprop reuses Wᵀ · layers run as GEMMs on GPUs                                                   Tensor Cores, systolic arrays · quantisation, batching, kernel fusion
> *THREADSTH AT RUNTHROUGHTHEWHOLEMODULE*
LET THE DATA WRITE THE RULES
Deep learning replaces hand-engineered features with representations learned layer by layer — at the price of data,
compute and interpretability.
> *TRAINING IS A SEARCH DOWN A LANDSCAPE*
The loss creates the terrain, gradients give the direction, the learning rate sets the stride, and optimisers,
regularisation and activations keep the search stable and honest.
> *COUNT THE PARAMETERS, THEN COUNT THE BYTES*
M(N + 1) tells you the size of a layer; arithmetic intensity tells you whether hardware can feed it — model design and
hardware design are one problem.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Feature engineering | Human experts discovering and coding the attributes an algorithm uses — the traditional ML bottleneck | 1 |
| Representation learning | A network building its own hierarchical internal representation of the data — edges, then shapes, then objects | 1 |
| Backpropagation | Tracing the error from output to input to compute the gradient for every weight, reusing the forward architecture | 2 |
| Gradient descent | Stepping against the gradient down the loss landscape to reduce cost | 2 |
| Vanishing gradient | Chain-rule products of small derivatives shrinking to near zero, starving early layers of signal | 2 |
| ReLU / batch normalisation / | The three stability upgrades: constant-derivative activation, normalised skip connections                 activations, gradient bypasses | 2 |
| Overfitting | Memorising training data — high training accuracy, falling validation accuracy, diverging loss curves | 2 |
| Hyperparameter | An external setting fixed before training — epochs, batch size, learning rate — unlike learned parameters | 3 |
| Learning rate | The step size down the loss landscape — too low crawls and traps, too high overshoots | 3 |
| Momentum / RMSProp / | Velocity from past gradients; per-parameter adaptive rates; both combined Adam                             — the default optimiser | 3 |
| Mean Squared Error | Average squared difference between prediction and truth — the regression standard | 4 |
| Cross-entropy | −log of the probability assigned to the true class; the classification standard, used with Softmax | 4 |
| Saddle point | A landscape region sloping up in one direction and down in another — the main high-dimensional obstacle | 4 |
| L1 / L2 regularisation | Penalties on absolute or squared weights; L1 drives weights to zero (sparse), L2 keeps them small | 2, 4 |
| Linear (fully connected) layer | y = f(Wx + b), W of shape M × N; parameters = M(N + 1) | 5 |
| Arithmetic intensity / | Operations per byte moved; the model that shows whether a workload is Roofline                         memory-bound or compute-bound | 6 |
| Quantisation / batching / | 32-bit to 8-bit weights; many inputs per operation; several operations in kernel fusion                    one GPU pass | 6 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** What does deep learning automate that traditional machine learning leaves to human experts, and what does
> it cost?
> Feature engineering — replaced by representation learning. The price: massive data, expensive training and less
> interpretability. Topic 1
**Q2.** Name the four steps of the training loop in order.
> Forward pass → error calculation → backpropagation → weight update, repeated. Topic 2
**Q3.** Why do gradients vanish in deep Sigmoid networks, and give the three fixes.
> The chain rule multiplies derivatives below one, and Sigmoid saturates near 0 and 1. Fixes: ReLU, batch normalisation, skip
> connections. Topic 2
**Q4.** Is the learning rate a parameter or a hyperparameter? What happens when it is far too high?
> A hyperparameter. The model overshoots the valley; loss oscillates, bounces upward or destabilises. Topic 3
**Q5.** What does Adam combine, and why is it the default?
> Momentum and RMSProp — velocity from past gradients plus a per-parameter adaptive rate, giving reliable, fast
> convergence. Topic 3
**Q6.** Which loss for house prices, which for image classes, and what is the cross-entropy of a prediction that gives
> the true class near-zero probability?
> MSE; cross-entropy. −log p climbs steeply — a confident wrong answer is punished severely. Topic 4
**Q7.** Which penalty produces sparse models, and how?
> L1 (Lasso) — the sum of absolute weights adds sharp corners that drive unimportant weights to exactly zero. Topic 4
**Q8.** A linear layer takes N inputs and produces M outputs. Give W's shape and the parameter count; evaluate for N
> = 3, M = 2.
> W is M × N; parameters = M(N + 1). For 3 → 2: 2 × 3 + 2 = 8. Topic 5
**Q9.** A kernel sits on the diagonal of the Roofline. What limits it, and which of quantisation, batching or kernel
> fusion attacks that limit?
> Memory bandwidth — it waits for data. All three reduce data movement: fewer bytes per weight, amortised weight loads,
> and intermediates kept in registers. Topic 6
