# Deep Learning — Story-Based Learning
## The Luminarium: Grinding Living Lenses from Raw Light

---

> *"A deep network is not a spell—it is a lens you grind by passing light through it, measuring the blur, and turning the wheel one notch at a time until the world comes into focus."*

---

**The running world.** Beneath Meridian Hill sits the **Luminarium**, an underground guild where apprentices train **Living Lenses**—stacked glass plates (layers) whose curves are not carved by hand but **learned from photons** (data). Master **Elena** guides apprentice **Kai** through **thirteen chambers**. Each chamber teaches a new way to bend light: from the grinding bench (foundations) through magnifiers for grids (CNNs), scroll-readers for time (RNNs), ballroom mirrors where every word sees every word (Transformers), dream-forges (generative models), and finally the **Control Room**, where lenses **act** under reward and **borrow pages** instead of re-grinding (RL, RAG, agents). Every concept below is one plate in Kai's lens.

---

# PART 1: THE GRINDING BENCH (Week 1)
*Foundations — Forward, Loss, Backprop, Update*

---

## Deep Learning vs Traditional Machine Learning — Rulebook vs Apprentice Eyes

**The Story:** The old guild copied feature recipes into ledgers—edges by hand, thresholds by committee. Kai's first task is to stop writing recipes and let the **Living Lens** discover its own internal maps. Raw pixels and waveforms enter; **representation learning** clusters similar examples and draws class boundaries the scribes never programmed.

**Key mechanics:**
- Traditional ML: experts engineer features; the machine tunes weights on structured, smaller data.
- Deep learning: a deep stack is a **universal approximator**; hierarchy emerges (edges, textures, objects).
- Trade-off: DL needs massive data and GPUs; interpretability drops versus tabular classics.
- Still domains where classical ML wins on small structured sets.

| Aspect | Traditional ML | Deep learning |
| --- | --- | --- |
| Features | Hand-crafted | Learned representations |
| Data | Tabular, modest size | Unstructured, large scale |
| Compute | Lighter | GPU-heavy |
| Transparency | Higher | Closer to black box |

**Exam Tip:** Claiming DL is always better—on small structured data, classical methods are often cheaper and clearer.

> **Deep Learning vs Traditional ML** = Representation learning replaces manual feature engineering at the cost of data and compute.

---

## The Four-Step Training Loop — Throw, Measure, Trace, Turn

**The Story:** Kai throws light through random glass (**forward pass**), reads how wrong the image is (**loss**), traces blame backward through every plate (**backpropagation**, chain rule), then nudges each curve downhill (**weight update**). Repeat until the blur no longer improves on unseen light.

**Key mechanics:**
- Forward: inputs to prediction through layers.
- Loss: gap between prediction and target.
- Backprop: efficient reverse pass giving $\partial L / \partial w$ for every weight.
- Update: gradient descent steps **against** the gradient toward lower loss.

| Step | Guild name | Mathematics |
| --- | --- | --- |
| 1 | Forward pass | $y = f(x; W)$ |
| 2 | Error | $L(y, \hat{y})$ |
| 3 | Backprop | Chain rule through graph |
| 4 | Update | $W \leftarrow W - \eta \nabla_W L$ |

**Exam Tip:** Forgetting the loop is cyclic—one epoch is many batches of these four steps.

> **The Four-Step Training Loop** = Forward, loss, backprop, update—training is this cycle until validation stops improving.

---

## Vanishing Gradients and Activations — Mud Between Early Plates

**The Story:** Early plates stop learning when each layer multiplies derivatives below 1—the error **vanishes** before it reaches the front of the lens. **Sigmoid** saturates flat at the edges; **ReLU** keeps slope 1 for positive inputs; **batch norm** stabilises activations; **skip connections** (previewed in ResNet week) let light bypass sticky layers.

**Key mechanics:**
- Chain rule products shrink exponentially if local derivatives $< 1$.
- ReLU: $\max(0,x)$; Leaky ReLU and ELU keep small negative slopes alive.
- Without non-linear activations, deep stacks collapse to one linear map.
- Batch norm: normalise mini-batch, learnable $\gamma$, $\beta$.

| Activation | Issue / benefit |
| --- | --- |
| Sigmoid / Tanh | Saturate, kill gradients |
| ReLU | Fast default; dead neurons possible |
| Leaky ReLU / ELU | Negative-side gradient |

**Exam Tip:** Vanishing gradients are a multiplicative pathology—clipping fixes **explosion**, not vanishing; structural fixes (ReLU, LSTM, skips) fix vanishing.

> **Vanishing Gradients** = Repeated small derivatives in backprop starve early layers; ReLU, batch norm, and skips are the usual cures.

---

## Learning Rate, Hyperparameters, and Optimisers — Stride Length on a Foggy Hill

**The Story:** Kai's **learning rate** is stride length on a foggy loss landscape: too small and training crawls in local pockets; too large and the apprentice leaps over the valley. **Hyperparameters** (epochs, batch size, $\eta$, dropout) are the curriculum; **parameters** are what the lens learns.

**Key mechanics:**
- Epoch = one full pass; batches trade variance vs memory.
- Decay schedules shrink $\eta$ near minima; early stopping watches validation.
- SGD + **momentum** damps oscillation; **RMSProp** adapts per-parameter rates; **Adam** combines both.

| Learning rate | Effect |
| --- | --- |
| Too low | Slow; stuck in shallow minima |
| Just right | Smooth convergence |
| Too high | Oscillation or divergence |

**Exam Tip:** Learning rate is a **hyperparameter**, not learned by backprop.

> **Learning Rate and Optimisers** = $\eta$ sizes each update; Adam = momentum + RMSProp—the default workhorse.

---

## Cost Functions and Regularisation — Picking the Right Ruler

**The Story:** Measuring blur with the wrong ruler teaches the wrong skill. **MSE** punishes squared error for regression; **cross-entropy** $-\log p(\text{true class})$ punishes confident wrong classes in classification. **L2** shrinks weights smoothly; **L1** drives sparsity; the loss **landscape** holds global minima, local traps, plateaus, and saddles.

**Key mechanics:**
- Loss = per-example error; cost = average over training set.
- Softmax + cross-entropy for multi-class; focal loss for imbalance.
- L2 (Ridge) vs L1 (Lasso) change the feasible set of weights.
- Low training loss with rising validation loss signals **overfitting**.

| Term | Effect |
| --- | --- |
| L2 | Small, smooth weights |
| L1 | Sparse weights (exact zeros) |
| Dropout / augmentation | Raise barrier to memorisation |

**Exam Tip:** MSE for regression, cross-entropy for classification—swapping them mis-trains the lens.

> **Cost Functions** = The loss defines what "wrong" means; regularisation reshapes which minima are reachable.

---

## Linear Layers and Parameter Counting — The Mixing Console

**The Story:** A **fully connected** plate blends every input channel into every output: $y = f(Wx + b)$. Counting knobs matters for memory bills: **$M(N+1)$** parameters for $N$ inputs and $M$ outputs (weights plus biases).

**Key mechanics:**
- $W$ is $M \times N$; $b$ is $M \times 1$.
- Example: 3 inputs, 2 outputs $\Rightarrow 2 \times 3 + 2 = 8$ parameters.
- Forward and backward reuse GEMM geometry on GPUs.

| Quantity | Formula |
| --- | --- |
| Weights | $M \times N$ |
| Biases | $M$ |
| Total | $M(N+1)$ |

**Exam Tip:** Swap $N$ and $M$ and shapes break—even if you accidentally count the same product sometimes.

> **Linear Layer Parameters** = Every input connects to every output; count is $M(N+1)$.

---

## Efficiency and the Memory Wall — Fridge Across Town

**The Story:** The forge's bottleneck is not arithmetic but **moving tensors** from memory to cores. The **Roofline** separates memory-bound from compute-bound kernels; **Tensor Cores**, **quantisation**, **batching**, and **kernel fusion** feed the grinders faster.

**Key mechanics:**
- Runtime $\approx \max(\text{compute}/\text{peak FLOPs}, \text{bytes}/\text{bandwidth})$.
- GPUs win on throughput; CPUs on latency.
- 32-bit to 8-bit quantisation shrinks memory ~4$\times$ for inference.

| Remedy | Role |
| --- | --- |
| Tensor Cores | Fused matrix multiply |
| Quantisation | Smaller weights at inference |
| Batching | Amortise weight loads |

**Exam Tip:** Peak TFLOPS on the spec sheet lie when the kernel is memory-bound.

> **Efficiency** = Deep learning speed is usually limited by memory bandwidth, not raw FLOPs.

---

# PART 2: THE MAGNIFYING HALL (Week 2)
*CNNs — Local Windows, Shared Weights, Global Verdict*

---

## Why CNNs Exist — Shattered Maps in a Flat Ledger

**The Story:** Flattening a $256 \times 256$ image into 65,536 unrelated numbers destroys neighbourhood—pixels that were adjacent become distant indices. A **dense** lens would need billions of links and memorise cats only in the centre. CNNs slide the **same small stencil** everywhere so edges can appear in any corner.

**Key mechanics:**
- **Filters** (kernels) detect local patterns; depth spans all input channels.
- **Weight sharing**: one filter's weights reused at every spatial location.
- Hierarchy: edges, textures, parts, objects—like the visual cortex.
- Translation **equivariance** from conv; **invariance** largely from pooling.

| Dense on images | CNN fix |
| --- | --- |
| Spatial structure destroyed | Local receptive fields preserved |
| Parameter explosion | Shared kernels |

**Exam Tip:** Convolution alone shifts activations with the object; pooling delivers approximate translation invariance.

> **Introduction to CNNs** = Look locally, share weights, preserve spatial structure.

---

## Convolutional Layers — The Sliding Stencil

**The Story:** At each position Kai dot-products a small weight grid with the pixels beneath it, writing one number per location into a **feature map**. Sixteen filters yield sixteen maps. **Stride** and **padding** control output size; valid conv shrinks unless padded.

**Key mechanics:**
- Output size (no padding): $\lfloor (N-F)/S \rfloor + 1$ for input $N$, filter $F$, stride $S$.
- Same padding keeps spatial size; valid padding shrinks.
- Output **channels** = number of filters, not input depth.

| Control | Effect |
| --- | --- |
| Stride 1 | Full resolution, heavier |
| Stride 2 | ~half size, faster |
| Same padding | Preserve $N$ |

**Exam Tip:** A $5 \times 5$ filter on $32 \times 32$, stride 1, valid $\Rightarrow$ $28 \times 28$ maps.

> **Convolutional Layers** = Dot-product stencil over full depth; output channels equal filter count.

---

## Pooling and Receptive Field — Zooming Out Without Forgetting

**The Story:** **Max pooling** keeps the strongest activation in each $2 \times 2$ window—"a feature was here, exact coordinates matter less." Receptive fields grow with depth so late units see large image patches.

**Key mechanics:**
- Max pool (stride 2): translation tolerance, fewer activations, wider context.
- Average pool: smoother summaries; **global average pooling** often replaces huge FC layers.
- Typical block: Conv-ReLU-Pool repeated, then classify.

| Pool type | Behaviour |
| --- | --- |
| Max | Strongest signal per window |
| Average | Mean intensity per window |

**Exam Tip:** Pooling has **no learnable weights**—pure downsampling.

> **Pooling** = Shrink spatial maps; max pool is the default path to invariance.

---

## Flatten, Dense Head, Softmax — The Chief Detective

**The Story:** After local detectives report feature maps ($7 \times 7 \times 512 = 25{,}088$ clues), Kai **flattens** them into one vector—no information lost, only layout changed—and a **dense funnel** (4096 $\to$ 1024 $\to$ classes) plus **Softmax** yields class probabilities summing to 1.

**Key mechanics:**
- Flatten is rearrangement only.
- Dense layers cross-reference all features globally.
- Softmax: exponential normalisation for mutually exclusive classes.

| Stage | Role |
| --- | --- |
| Conv/pool | Local feature extraction |
| Flatten + dense | Global decision |

**Exam Tip:** Spatial structure is deliberately abandoned only at the head—that trade buys global reasoning.

> **Fully Connected Head** = Flatten 3D maps, funnel through dense layers, Softmax for class probabilities.

---

## Transfer Learning — Borrowing a Trained Eye

**The Story:** ImageNet lenses already know edges and textures. Kai **freezes** the base (feature extraction) and trains only a new head on small medical sets; or **fine-tunes** with tiny learning rate when data is larger or tasks differ.

**Key mechanics:**
- Feature extraction: freeze base, train head—fast, resists overfit on tiny data.
- Fine-tuning: unfreeze layers, small $\eta$—risk of catastrophic forgetting if $\eta$ too large.

| Data | Similar task | Different task |
| --- | --- | --- |
| Small | Freeze base | Freeze early layers |
| Large | Fine-tune | Deep fine-tune or scratch |

**Exam Tip:** Large LR during fine-tuning destroys pre-trained features.

> **Transfer Learning** = Reuse a pre-trained CNN; freeze vs fine-tune depends on data size and task similarity.

---

## Metrics Beyond Accuracy — Smoke Alarms That Never Ring

**The Story:** A tumour screen that always says "healthy" scores 99% accuracy yet catches nothing. Kai tracks **precision** $\frac{TP}{TP+FP}$, **recall** $\frac{TP}{TP+FN}$, and **F1** $= \frac{2PR}{P+R}$—harmonic mean punishes lopsided performance.

**Key mechanics:**
- Confusion matrix: TP, TN, FP (false alarm), FN (miss).
- Precision: quality of positive predictions; recall: coverage of true positives.
- F1 balances both; accuracy misleading on imbalance.

| Metric | When it matters |
| --- | --- |
| Precision | False positives costly |
| Recall | False negatives disastrous |
| F1 | Need balance |

**Exam Tip:** Do not swap denominators—precision is over predicted positives, recall over actual positives.

> **Evaluation Metrics** = Accuracy lies on imbalance; F1 is the harmonic mean of precision and recall.

---

## Regularisation in CNNs — Changing the Exam Every Epoch

**The Story:** **Dropout** randomly silences neurons so no single feature co-adapts; **batch norm** stabilises layer inputs; **augmentation** flips and jitters images so memorising exact pixels fails. Augmentation must preserve labels (don't flip ambiguous digits).

**Key mechanics:**
- Dropout $p \approx 0.5$ training; scale weights at test time.
- Batch norm fixes internal covariate shift; mild regulariser.
- Augmentation: geometric + photometric diversity.

| Method | Mechanism |
| --- | --- |
| Dropout | Random neuron mask |
| Batch norm | Normalise activations per batch |
| Augmentation | Label-preserving transforms |

**Exam Tip:** Batch norm can reduce need for dropout; both fight overfitting differently.

> **CNN Regularisation** = Dropout, batch norm, and augmentation force generalisation past memorisation.

---

# PART 3: THE ARCHITECT'S GALLERY (Week 3)
*Deeper CNNs, YOLO, U-Net*

---

## Evolution of CNN Architectures — Relay Runners Fixing Stumbles

**The Story:** Each famous blueprint fixes the last stumble: **AlexNet** scales on GPUs; **VGG** stacks $3 \times 3$ instead of one $7 \times 7$; **GoogLeNet** parallelises Inception modules; **ResNet** adds **skip connections** past ~20 layers; **DenseNet** densely reuses features; **EfficientNet** compound-scales width, depth, resolution.

**Key mechanics:**
- Innovation shifted from raw depth to structural wiring (Inception, skips, dense blocks).
- ResNet skips fix degradation **and** gradient paths in very deep nets.

| Model | Key idea |
| --- | --- |
| AlexNet | ReLU, dropout, GPU scale |
| VGG | Stacked $3 \times 3$ |
| ResNet | Skip connections |
| EfficientNet | Compound scaling $\phi$ |

**Exam Tip:** ResNet skips address accuracy degradation in depth—not merely "more filters."

> **CNN Evolution** = Each architecture names the bottleneck the previous generation exposed.

---

## AlexNet — Satellite Imagery Replaces Hand Maps

**The Story:** **2012 ImageNet**: AlexNet's top-5 error **15.3%** vs ~**26%** runner-up—a **10.8** point margin on top-5. ReLU, dropout $p=0.5$, heavy augmentation, two GPUs—proof that big CNNs beat hand features.

**Key mechanics:**
- ~60M parameters; local response normalisation (legacy); PCA colour jitter.
- Trained ~one week on two NVIDIA GPUs with SGD + momentum.
- Seeded modern depth, transfer learning, and GPU training culture.

| Innovation | Effect |
| --- | --- |
| ReLU | Faster than tanh; less saturation |
| Dropout | Curb FC overfitting |
| Augmentation | 2048 crops from rescaling |

**Exam Tip:** Quote **top-5** for the famous 15.3% vs 26% gap—not top-1.

> **AlexNet** = 2012 breakthrough: ReLU, dropout, GPUs, 15.3% top-5 error.

---

## VGG — Three Small Windows Beat One Large One

**The Story:** Three stacked $3 \times 3$ convolutions give a $7 \times 7$ receptive field with **27 vs 49** parameters per channel and three ReLUs. **VGG-16** (~138M params) is the practical sweet spot vs **VGG-19** (~144M).

**Key mechanics:**
- Uniform blocks: conv stacks then $2 \times 2$ max-pool; channels 64$\to$512.
- Still heavy FC layers—memory and inference cost remain high.
- Backbone for detection (Faster R-CNN) and perceptual losses in style transfer.

| Variant | Conv layers | Params |
| --- | --- | --- |
| VGG-16 | 13 | ~138M |
| VGG-19 | 16 | ~144M |

**Exam Tip:** Parameter savings of stacked $3 \times 3$ are **per-channel**; VGG overall is still huge.

> **VGG** = Depth via uniform $3 \times 3$ stacks—same receptive field, fewer params per channel.

---

## YOLO — One Glance, All Boxes

**The Story:** Two-stage detectors propose then classify—accurate but slow. **YOLO** regresses the entire grid of boxes and class scores in **one forward pass**. Each cell owning an object's **centre** is responsible for detecting it.

**Key mechanics:**
- Grid $S \times S$; each cell predicts boxes $(x,y,w,h)$, confidence $= P(\text{object}) \times \text{IoU}$, and class probs.
- YOLOv1 tensor example: $7 \times 7 \times 30$ for $B=2$ boxes and 20 classes.
- Loss weights: $\lambda_{coord}=5$, $\lambda_{noobj}=0.5$.

| Paradigm | Passes | Latency |
| --- | --- | --- |
| R-CNN family | Two-stage | Slow |
| YOLO | One regression pass | Real-time FPS |

**Exam Tip:** Confidence mixes **objectness and box quality**, not class correctness alone.

> **YOLO** = Detection as single-shot grid regression—speed over two-stage accuracy trade-offs.

---

## NMS, IoU, and mAP — Duplicate Shouts in the Crowd

**The Story:** Many cells shout overlapping boxes; Kai keeps high-confidence detections and **NMS** drops boxes with **IoU** $> 0.5$ against a better neighbour. $\text{IoU} = \frac{\text{overlap}}{\text{union}}$. **mAP50** is lenient; **mAP50-95** averages tight thresholds and is usually **lower**.

**Key mechanics:**
- Pipeline: forward $\to$ threshold confidence $\to$ sort $\to$ NMS $\to$ evaluate vs ground truth.
- Precision/recall for detection mirror classification logic on boxes.
- Medical and robotics often demand high IoU thresholds.

| Metric | Strictness |
| --- | --- |
| mAP50 | IoU $\geq 0.5$ |
| mAP50-95 | 0.5–0.95 sweep |

**Exam Tip:** mAP50-95 stricter than mAP50—never expect it to be higher.

> **YOLO Evaluation** = IoU measures overlap; NMS deduplicates; mAP aggregates precision–recall over classes.

---

## U-Net — Zoom Out, Then Trace Every Pixel

**The Story:** Classification names the disease; **segmentation** colours each pixel. U-Net **contracts** (encoder) to understand context, then **expands** (decoder) with **skip concatenations** copying fine edges—like tracing an outline with the original photo clipped beside you.

**Key mechanics:**
- Encoder: conv + pool, channels rise, resolution falls.
- Decoder: transposed conv upsampling; skip **concatenate** encoder features (not ResNet addition).
- Elastic deformations and border-weighted loss help tiny biomedical datasets.

| Task | Output | Architecture |
| --- | --- | --- |
| Classification | One label | VGG/AlexNet head |
| Detection | Boxes | YOLO |
| Segmentation | Per-pixel mask | U-Net |

**Exam Tip:** U-Net skips **concatenate**; ResNet skips **add**—exam favourite distinction.

> **U-Net** = Encoder–decoder plus skip copies restore sharp boundaries for dense prediction.

---

# PART 4: THE SCROLL CHAMBER (Week 4)
*RNNs, LSTM, Seq2Seq, Attention Prelude*

---

## Why Sequences Break Feedforward Lenses — Cards Shuffled from a Sentence

**The Story:** "Bank" by the river is not "bank" by money unless order is remembered. MLPs fix input size, forget history, and relearn patterns at every position. **RNNs** carry **hidden state** $h_t$ forward with **shared** weights $U, W, V$.

**Key mechanics:**
- Patterns: sequence-to-vector (sentiment), vector-to-sequence (captioning), seq2seq (translation).
- Update: $h_t = f(W h_{t-1} + U x_t)$; output via $V h_t$.
- Unrolling over time does **not** multiply parameter count—only activation memory grows.

| Paradigm | Example |
| --- | --- |
| Many-to-one | Sentiment |
| Many-to-many | Translation |
| One-to-many | Image caption |

**Exam Tip:** Three MLP limits: fixed length, no memory, no weight sharing across positions.

> **Sequence Modelling** = Order carries meaning; hidden state + shared weights handle variable length.

---

## BPTT and Gradient Pathologies — Photocopies of Photocopies

**The Story:** Backprop through $T$ steps multiplies Jacobians containing $W$. Spectral radius $\rho(W) > 1$ **explodes** gradients; $\rho(W) < 1$ **vanishes** early timesteps. **Gradient clipping** caps explosion; **truncated BPTT** limits backward steps ($k \approx 20$–200) for memory—neither fixes vanishing alone.

**Key mechanics:**
- $\frac{\partial L}{\partial h_1}$ involves product over $T-1$ factors.
- Clip: if $\|g\| > \tau$, scale $g$ to norm $\tau$ (typical $\tau \in [1,5]$).
- Vanishing needs **gated cells** (LSTM/GRU), not clipping.

| Regime | Symptom | Partial fix |
| --- | --- | --- |
| $\rho(W) > 1$ | Explode | Clipping |
| $\rho(W) < 1$ | Vanish | LSTM/GRU |

**Exam Tip:** Clipping does **not** cure vanishing—structural gates do.

> **BPTT** = Gradients through time multiply by $W$; explosion clips, vanishing needs gates.

---

## LSTM — The Protected Conveyor Belt

**The Story:** Vanilla RNNs dilute memory every step. **LSTM** keeps a **cell state** $C_t$ updated by **additive** gated writes: forget gate $f_t$, input gate $i_t$, candidate $\tilde{C}_t$, output gate $o_t$. Update $C_t = f_t \odot C_{t-1} + i_t \odot \tilde{C}_t$ lets gradients flow across additions.

**Key mechanics:**
- Gates sigmoid in $[0,1]$; cell uses tanh.
- Solves ~10-step amnesia of vanilla RNNs for hundred-step dependencies (with caveats).
- Four matrix bundles per step—heavier than GRU.

| Gate | Role |
| --- | --- |
| Forget | Erase cell content |
| Input | Write candidate |
| Output | Expose $h_t$ |

**Exam Tip:** Additive cell path is the anti-vanishing mechanism—not "magic," but avoided repeated $W$ multiplication on the cell highway.

> **LSTM** = Cell state with gated additive updates protects long memory.

---

## GRU and Bidirectional RNNs — Slimmer Notebook, Two Directions

**The Story:** **GRU** merges cell into $h_t$ with **update** gate $z$ and **reset** gate $r$—fewer params, similar power. **Bidirectional** RNNs read forward and backward so "bank" sees "muddy" behind it—but need the **full** sequence (no streaming).

**Key mechanics:**
- BiRNN / BiGRU: concat $\overrightarrow{h_t}$ and $\overleftarrow{h_t}$ at each step.
- GRU faster to train; choose by validation on task.

| Model | Gates / state |
| --- | --- |
| LSTM | Cell + 3 gates |
| GRU | 2 gates, no separate cell |

**Exam Tip:** Bidirectional models cannot run true online streaming inference.

> **GRU and BiRNN** = GRU trades LSTM complexity for speed; bidirectional adds future context at cost of latency.

---

## Seq2Seq Bottleneck and Attention Bridge — One Summarised Page

**The Story:** Encoder–decoder translation squeezes a long sentence into **one context vector**—performance collapses beyond ~20 tokens. **Attention** lets the decoder query all encoder states each step: scores $e_{ti}$, weights $\alpha_{ti} = \text{softmax}(e_{ti})$, context $c_t = \sum_i \alpha_{ti} h_i$. This bridge leads directly to the Transformer ballroom.

**Key mechanics:**
- Alignment scores learn which source tokens matter per output step.
- Differentiable end-to-end—no hard alignment tables.
- Still serial decoding in RNN decoders until Week 5.

| Problem | Symptom | Fix |
| --- | --- | --- |
| Fixed context | Long sentences fail | Attention per step |

**Exam Tip:** Attention in seq2seq is the conceptual ancestor of self-attention—different wiring, same "look back" idea.

> **Seq2Seq and Attention** = One vector bottleneck breaks long sequences; attention re-reads the encoder every step.

---

# PART 5: THE BALLROOM OF MIRRORS (Week 5)
*Transformers — Structure Learned via Attention*

---

## Why Recurrence Hit a Wall — Telephone Chain vs Round Table

**The Story:** RNNs process token $t$ only after $t-1$—no GPU parallelism, path length grows with distance, gradients decay over hundreds of steps. **Transformers** let every token attend to every token in **one parallel layer**—path length $O(1)$ per hop, at cost $O(T^2)$ attention.

**Key mechanics:**
- 2017 "Attention Is All You Need" discards recurrence in the stack.
- BERT (2018), GPT scale, ViT (2020), AlphaFold 2 (2021) follow.
- Hardware parallelism drove the design as much as elegance.

| RNN layer | Self-attention layer |
| --- | --- |
| Serial | Parallel over tokens |
| Path length $\sim T$ | Path length 1 per layer |
| Gradient decay | Direct pairwise routes |

**Exam Tip:** The hinge week: **before W5** structure is baked into architecture; **after** data supplies structure.

> **Transformer Motivation** = Parallel global attention replaces serial recurrence; quadratic cost buys long-range links.

---

## Scaled Dot-Product Attention — Library Query, Key, Value

**The Story:** Each token projects to **Query**, **Key**, **Value**: $Q=XW_q$, $K=XW_k$, $V=XW_v$. Attention $\text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$ blends values by compatibility. Scale by $\sqrt{d_k}$ stops dot products from saturating softmax.

**Key mechanics:**
- Rows of softmax are attention weights summing to 1.
- **Causal mask**: upper triangle $-\infty$ before softmax → position $i$ sees only $j \leq i$.
- Mask applies **before** softmax, not after.

| Step | Operation |
| --- | --- |
| Score | $QK^\top$ |
| Scale | $\div \sqrt{d_k}$ |
| Mix | softmax $\times V$ |

**Exam Tip:** Write the formula with $\sqrt{d_k}$, not $d_k$, in the denominator.

> **Self-Attention** = $\text{softmax}(QK^\top/\sqrt{d_k})V$ reweights values by query–key similarity.

---

## Multi-Head Attention — Panel of Specialists

**The Story:** One head spotlights a single relationship; **multi-head** runs $h$ parallel attentions in subspaces, **concatenates**, projects with $W_o$. Heads specialise (syntax, coreference, semantics) without adding depth.

**Key mechanics:**
- Each head has own $W_i^Q, W_i^K, W_i^V$.
- Output width $h \cdot d_v$ then $W_o$ restores $d_{model}$.
- Used in encoder, decoder, and cross-attention with different Q/K/V routing.

| Misconception | Truth |
| --- | --- |
| Heads deepen network | Heads widen representation |
| One head enough | Multiple relations coexist |

**Exam Tip:** Multi-head adds **capacity sideways**, not layers downward.

> **Multi-Head Attention** = Parallel attention subspaces merged by $W_o$.

---

## Positional Encoding — Seat Tickets for Order-Blind Attention

**The Story:** Attention is permutation-invariant—without tags, "dog chased cat" equals "cat chased dog." **Positional encodings** $PE_{pos}$ add to embeddings (sinusoidal or learned); newer models use **RoPE**, **ALiBi** on scores.

**Key mechanics:**
- Sinusoidal: wavelengths vary across dimensions; extrapolates length somewhat.
- Learned positions (early BERT) cap max length.
- ALiBi biases attention logits, not embeddings.

| Scheme | Trade-off |
| --- | --- |
| Sinusoidal | No extra params, extrapolation |
| Learned | Flexible, fixed max length |
| RoPE / ALiBi | Long-context LLM tricks |

**Exam Tip:** Position is **added** to token embeddings in the classic design—not concatenated.

> **Positional Encoding** = Injects order into otherwise permutation-invariant attention.

---

## Encoder and Decoder Blocks — Meeting Then Desk Work

**The Story:** **Encoder** block: multi-head self-attention $\to$ residual + LayerNorm $\to$ position-wise FFN (often $4\times$ expansion) $\to$ residual + LayerNorm. **Decoder** adds **masked** self-attention, then **cross-attention** where **Q** from decoder, **K/V** from encoder memory.

**Key mechanics:**
- Residual: $\text{Sublayer}(x) + x$ gradient highway.
- LayerNorm per token across features (not batch norm over batch).
- Pre-LN vs post-LN changes training stability in deep stacks.

| Attention type | Q source | K,V source |
| --- | --- | --- |
| Encoder self | encoder | encoder |
| Decoder masked self | decoder | decoder |
| Cross | decoder | encoder |

**Exam Tip:** Cross-attention Q from **decoder**, K and V from **encoder**—reversing is wrong.

> **Transformer Blocks** = Attention + FFN, wrapped in residuals and LayerNorm; decoder cross-links to encoder memory.

---

## Full Transformer and Training — Reader and Writer Share One Trick

**The Story:** Source tokens + PE pass through encoder $\times N$; target tokens + PE through decoder $\times N$; linear + softmax predict next token. Training uses causal mask + **parallel** cross-entropy on all positions—predictable scaling with data and compute.

**Key mechanics:**
- Same Q/K/V primitive; routing defines self, masked self, cross.
- Dropout on attention, FFN, embeddings common ($p \approx 0.1$).
- Inference autoregressive: append tokens until EOS.

```mermaid
flowchart LR
  S[Source + PE] --> E[Encoder xN] --> M[(memory K,V)]
  T[Target + PE] --> D[Decoder xN] --> L[Linear + softmax]
  M --> D
```

**Exam Tip:** Encoder sees full source at once; decoder generates one token at a time at inference.

> **Complete Transformer** = Encoder memory feeds decoder cross-attention; one attention primitive, three masks/routings.

---

# PART 6: THE TOWER OF MASKS (Week 6)
*BERT, GPT, LLMs, Efficiency, Decoding*

---

## Three Transformer Families — Exam Page, Essay, Summary

**The Story:** Same glass blocks, different **visibility masks**. **Encoder-only** (BERT): bidirectional understanding, not open generation. **Decoder-only** (GPT): causal mask, autoregressive chat. **Encoder–decoder** (T5): read whole source, write target with cross-attention.

**Key mechanics:**
- Pick family by task: understanding vs generation vs transformation.
- Masking defines what tokens may attend to—not different FFN maths.

| Family | Mask | Best for |
| --- | --- | --- |
| Encoder-only | Full | Classification, NER |
| Decoder-only | Causal | Generation |
| Enc–dec | Both | Translation, summarisation |

**Exam Tip:** Families differ in **attention visibility**, not in abandoning feed-forward sublayers.

> **Transformer Variants** = One blueprint; masking and stack layout define BERT vs GPT vs T5.

---

## BERT — Fill-in-the-Blank With Both Neighbours

**The Story:** **Masked LM**: hide 15% of tokens, predict from both sides. **NSP**: is sentence B truly next? Pre-train on BooksCorpus + Wikipedia (~3.3B words); fine-tune with small task heads on labelled data in minutes.

**Key mechanics:**
- MLM forces deep bidirectional context—cannot cheat by seeing answer.
- NSP teaches discourse—useful for QA and inference tasks.
- No open-ended story generation—comprehension specialist.

| Objective | Teaches |
| --- | --- |
| MLM | Token context |
| NSP | Sentence relationships |

**Exam Tip:** BERT predicts masked tokens—it does **not** autoregressively write novels.

> **BERT** = Encoder-only; MLM + NSP pre-training, then cheap fine-tune.

---

## GPT and Decoder-Only Scaling — Autocomplete Cathedral

**The Story:** Drop encoder and cross-attention; stack causal blocks; train **next-token** prediction. At inference, sample, append, repeat. Causal mask: set $j > i$ entries to $-\infty$ **before** softmax.

**Key mechanics:**
- Uniform depth scales cleanly—one objective, all parameters serve generation.
- Training parallel over positions; generation serial.

```mermaid
flowchart LR
  A[Tokenise] --> B[Embed + positions] --> C[N causal blocks] --> D[Softmax sample]
  D --> B
```

**Exam Tip:** Apply mask to **logits pre-softmax**—post-softmax masking breaks normalisation.

> **GPT** = Decoder-only next-token loop with causal attention.

---

## LLMs, Scaling Laws, and Alignment — Library Then Coaching

**The Story:** Scale parameters $N$, data $D$, compute $C$ and loss falls predictably as power laws. **Chinchilla**: $C \approx 6ND$—do not grow model without data. **Emergent** abilities (in-context learning) appear past thresholds—partly metric artefacts. **SFT + RLHF** shape behaviour after pre-training.

**Key mechanics:**
- Scaling laws predict **loss**, not every capability.
- SFT: imitation on instructions; RLHF: reward model + PPO (Week 11 link).
- Efficiency: FlashAttention, MoE, KV compression attack $O(T^2)$ memory traffic.

| Predictable | Less predictable |
| --- | --- |
| Loss vs scale | Emergent jumps on brittle metrics |

**Exam Tip:** Chinchilla says co-scale **data and parameters**—undertrained giants underperform.

> **LLMs** = Massive causal pre-training plus alignment; Chinchilla balances $N$ and $D$.

---

## Tokenisation and Decoding — Bricks, Not Letters

**The Story:** **BPE** merges frequent pairs (GPT); **WordPiece** maximises likelihood (BERT); **SentencePiece** tokenises raw Unicode (T5, multilingual). **Decoding**: greedy, beam search for facts; **temperature**, **top-k**, **top-p** for creative diversity.

**Key mechanics:**
- Subword trade-off: vocabulary size vs sequence length.
- Temperature scales logits before softmax; top-p adapts candidate pool size.
- Top-p preferred over fixed top-k when confidence varies.

| Strategy | Behaviour |
| --- | --- |
| Greedy | Fast, repetitive |
| Beam | Better reasoning paths |
| Top-p | Adaptive nucleus sampling |

**Exam Tip:** Temperature is **not** a filter—it reshapes the whole distribution before sampling.

> **Tokenisation and Decoding** = Subword tokenisers feed causal models; decoding rules trade faithfulness vs diversity.

---

## Transfer Learning with Transformers — Study Once, Apprentice Many Jobs

**The Story:** Pre-train once on unlabelled oceans of text; fine-tune small heads per task. Contextual embeddings beat static Word2Vec—every layer rewrites token meaning from surroundings.

**Key mechanics:**
- Phase 1 expensive; phase 2 cheap on one GPU for many benchmarks.
- Fine-tune still needs some labels—pre-training is not magic on zero labels.

| Phase | Data | Cost |
| --- | --- | --- |
| Pre-train | Unlabelled text | Huge |
| Fine-tune | Task labels | Small |

**Exam Tip:** PEFT (Week 12) extreme version—here full fine-tune still possible on smaller encoders.

> **Transformer Transfer** = Pre-train representation; fine-tune task head—labels needed only at phase 2.

---

# PART 7: THE SKY DOME (Week 7)
*Vision Transformers — Patches as Tokens*

---

## CNN Priors vs ViT Freedom — Magnifying Glass vs Table of Tiles

**The Story:** CNNs assume **locality** and **translation equivariance**—efficient on small data. **ViT** chops images into **patches**, treats them as tokens, applies **global self-attention**—no convolutional prior, hungry for data, scales on hundred-million-image regimes.

**Key mechanics:**
- CNN receptive field grows with depth; ViT global from layer 1.
- ViT "wins" only with enough pre-training data.

| Regime | Winner |
| --- | --- |
| Small/medium data | CNN |
| Very large data | ViT |

**Exam Tip:** Low inductive bias is a **liability** on small data, strength at scale.

> **CNN vs ViT Motivation** = Built-in spatial priors vs learned global attention.

---

## ViT Pipeline — Jigsaw Pieces and the CLS Reporter

**The Story:** $224 \times 224$ image, $16 \times 16$ patches $\Rightarrow$ $N = 196$ tokens. Linear embed to $D$; prepend **CLS** token ($197$ tokens); add **position embeddings**; encoder; classify from **CLS** only.

**Key mechanics:**
- $N = HW/P^2$ for patch size $P$.
- Self-attention permutation-invariant without positions.
- MLP head on final CLS representation.

| Stage | Count |
| --- | --- |
| Patches | 196 |
| With CLS | 197 tokens |

**Exam Tip:** Encoder sequence length is **patches + 1** for CLS.

> **ViT Architecture** = Patchify, embed, CLS + positions, Transformer encoder, CLS classifier.

---

## Quadratic Attention Cost — Everyone Chats with Everyone

**The Story:** Attention is $O(N^2)$ in tokens—double resolution quadruples compute. **Window attention** is linear but misses cross-window links; **Swin** shifts windows on alternate layers; **NAT** uses local neighbourhoods.

**Key mechanics:**
- $512^2$ images $\Rightarrow$ impractical global attention counts.
- Swin hierarchical stages + patch merging mimic CNN pyramids.

| Strategy | Complexity | Recovery |
| --- | --- | --- |
| Global | $O(N^2)$ | — |
| Window + shift | $O(N)$ | Shifted windows |

**Exam Tip:** Quadratic in **token count**, not pixel count directly—patch size trades $N$.

> **ViT Attention Cost** = Global attention scales as $N^2$; Swin windows + shifts approximate global context cheaply.

---

## Training ViTs Without JFT — Tutors, Puzzles, Curriculum

**The Story:** ViTs need recipes: **masked autoencoding** (hide 75% patches, reconstruct), **DeiT distillation** from CNN teacher, **resolution curriculum**, **stochastic depth**, **LayerScale**, heavy **augmentation**.

**Key mechanics:**
- DeiT: distillation token absorbs teacher soft labels on ImageNet-1k without JFT.
- Stochastic depth / LayerScale stabilise very deep ViTs—not data substitutes.

| Problem | Technique |
| --- | --- |
| Data hunger | MAE, DeiT distillation |
| Deep instability | Stochastic depth, LayerScale |

**Exam Tip:** Do not use LayerScale to fix **small datasets**—that's DeiT/MAE territory.

> **Training ViTs** = Data-scale tricks (MAE, distillation) differ from depth tricks (LayerScale).

---

## DeiT, Swin, and Hybrids — Tutor Token vs Sliding Windows

**The Story:** **DeiT** answers data appetite with distillation; **Swin** answers quadratic cost with shifted windows and hierarchy; **CvT / CoAtNet** blend conv early, attention late.

**Key mechanics:**
- DeiT changes **inputs** (extra token); Swin changes **attention pattern**.
- Neither changes the fundamental FFN-inside-block design.

| Variant | Fixes |
| --- | --- |
| DeiT | Limited data |
| Swin | High-res cost |
| Hybrids | Sample efficiency + global context |

**Exam Tip:** DeiT vs Swin fix **different** bottlenecks—exam pairing question.

> **ViT Variants** = DeiT for data; Swin for cost; hybrids reimport conv locality.

---

## ViT Applications — Same Reader, Different Pages

**The Story:** Medical scans, satellite tiles, video **tubelets**—only **tokenisation** changes; encoder blocks stay. Global context helps boundaries spanning organs or continents.

**Key mechanics:**
- ViViT: temporal attention over 3D patches.
- Remote sensing: multi-spectral channels embed like extra dimensions.

| Domain | Token unit |
| --- | --- |
| Medical | Tissue patches |
| Satellite | Ground patches |
| Video | Spatio-temporal tubes |

**Exam Tip:** Encoder unchanged—**what is a token** is the application design choice.

> **ViT Applications** = Patch (or tube) tokenisation carries ViT to new modalities.

---

# PART 8: THE COMPRESSION VAULT (Week 8)
*Autoencoders and VAEs*

---

## Discriminative vs Generative — Bouncer vs Forger

**The Story:** Discriminative lenses learn $P(Y \mid X)$—boundaries only. **Generative** lenses learn $P(X)$ (or joint)—can **sample** new worlds. Latent spaces compress structure for downstream diffusion (Week 10).

**Key mechanics:**
- Generative strict superset: classification possible, generation added.
- Latent: low-D code capturing factors of variation.

| Model | Learns | Sample? |
| --- | --- | --- |
| Discriminative | $P(Y \mid X)$ | No |
| Generative | $P(X)$ | Yes |

**Exam Tip:** You cannot sample from a decision boundary—objectives differ, not just architecture labels.

> **Generative vs Discriminative** = Boundaries vs distributions.

---

## Autoencoder and Bottleneck — Ten Words for a Painting

**The Story:** Encoder $z = f(x)$, decoder $\hat{x} = g(z)$, loss = reconstruction MSE. **Bottleneck** forces compression; without it the network copies identity and learns nothing.

**Key mechanics:**
- Self-supervised: input is its own label.
- Uses: denoising, anomaly detection (high error on novel), dimensionality reduction.

```mermaid
flowchart LR
  X[x] --> E[Encoder] --> Z[z bottleneck] --> D[Decoder] --> Xh[x-hat]
  Xh -.->|MSE| X
```

**Exam Tip:** Remove bottleneck $\Rightarrow$ identity map "success" with zero insight.

> **Autoencoder** = Narrow pipe forces informative codes; MSE reconstruction loss.

---

## Sparse, Denoising, Contractive — Three Ways to Forbid Cheating

**The Story:** **Sparse**: penalise activations (L1/KL) for selective units. **Denoising**: reconstruct clean $x$ from corrupted $\tilde{x}$. **Contractive**: penalise encoder Jacobian norm—flat off manifold, sensitive on it.

**Key mechanics:**
- Sparse can be **overcomplete** in width yet still compressed in activation.
- Denoising anchors manifold like input-layer augmentation.

| Variant | Constraint site |
| --- | --- |
| Sparse | Activations |
| Denoising | Input corruption |
| Contractive | Encoder Jacobian |

**Exam Tip:** Sparse constraint is on **activations**, not necessarily narrow width.

> **AE Variants** = Same encoder–decoder; penalty location defines the variant.

---

## VAE — Fuzzy Blobs Instead of Pins

**The Story:** Encoder outputs Gaussian $q(z \mid x)$ with $\mu$, $\sigma$. Sample $z = \mu + \sigma \odot \epsilon$, $\epsilon \sim \mathcal{N}(0,I)$ (**reparameterisation**). Train **ELBO** = reconstruction $-$ KL$(q(z|x)\,\|\,\mathcal{N}(0,I))$ for overlap and coverage.

**Key mechanics:**
- Plain AE latents are isolated islands—gaps decode to garbage.
- KL pulls posteriors toward prior—smooth, sampleable space.
- $\epsilon$ carries randomness outside gradient path to $\mu,\sigma$.

| | AE | VAE |
| --- | --- | --- |
| Code | Point | Distribution |
| Sample gaps | Noise | Coherent |

**Exam Tip:** Reparameterisation moves random node to $\epsilon$—gradients flow to $\mu,\sigma$.

> **VAE** = Probabilistic latents + ELBO + $z = \mu + \sigma\epsilon$.

---

## ELBO and Beta-VAE — Climb a Guaranteed Lower Slope

**The Story:** True $\log p(x)$ needs intractable integrals. **ELBO** is Jensen lower bound—maximising it tightens likelihood proxy. **Beta-VAE** weights KL higher for **disentanglement** at blur cost.

**Key mechanics:**
- Reconstruction alone $\Rightarrow$ islands; KL alone $\Rightarrow$ blurry codes.
- BCE common for images; MSE for continuous data.

| Term | Prevents |
| --- | --- |
| Reconstruction | Useless codes |
| KL | Holes in latent space |

**Exam Tip:** ELBO optimises a **bound**, not exact marginal likelihood.

> **ELBO** = Reconstruction minus KL; beta trades fidelity vs disentanglement.

---

## Latent Walks and Applications — Mixing Desk Sliders

**The Story:** Interpolate $z(t) = (1-t)z_A + t z_B$ or **slerp** on sphere. **Anomaly detection**: train on normal only—high reconstruction error flags faults. **Drug discovery**: navigate molecular latents toward properties.

**Key mechanics:**
- Entangled latents move many attributes at once; disentangled enable surgical edits.
- Generation: sample $z \sim \mathcal{N}(0,I)$, decode.

| Application | Mechanism |
| --- | --- |
| Anomaly | Reconstruction error threshold |
| Generation | Prior sampling |
| Molecules | Latent optimisation |

**Exam Tip:** Anomaly models never see anomalies at train time—that is the point.

> **VAE Applications** = Smooth latent geometry powers interpolation, generation, and anomaly scores.

---

# PART 9: THE DUELING FORGE (Week 9)
*GANs — Forger and Detective*

---

## Game Theory — Zero-Sum Duel

**The Story:** **Generator** forges; **Discriminator** detects. Payoffs sum to zero; **minimax** and **maximin** meet at the **value of the game**; **Nash equilibrium** when neither improves by deviating alone—target $D(x) = 0.5$ everywhere.

**Key mechanics:**
- $\min_G \max_D V(D,G)$ with log-probability terms on real vs fake.
- Alternating updates: freeze one network while training the other.

| Concept | Role in GANs |
| --- | --- |
| Zero sum | G gain = D loss |
| Nash eq. | Stable $D = 0.5$ |

**Exam Tip:** Maximin $\neq$ minimax as strategies—theorem equates their **values**, not the moves.

> **GAN Game Theory** = Minimax zero-sum game; equilibrium at indistinguishable fakes.

---

## GAN Training Loop — Arms Race With Frozen Judge

**The Story:** Noise $z \to G(z)$ fake; real and fake to $D$; update $D$ to maximise objective; freeze $D$, update $G$ to fool it. $D$ is a **learned loss** unlike fixed MSE.

**Key mechanics:**
- Analysis-by-synthesis: model data by generating.
- No invertibility required for $G$.

```mermaid
flowchart LR
  Z[z] --> G[Generator]
  G --> F[fake]
  R[real] --> D[Discriminator]
  F --> D
```

**Exam Tip:** Train **one** network per step—the other frozen as opponent.

> **GAN Algorithm** = Alternate $\max_D$ then $\min_G$ with frozen partner.

---

## Failures — Harsh Teacher, Lazy Student

**The Story:** **Vanishing gradients** when $D$ too confident; **mode collapse** when $G$ finds one winning mode; **oscillation** under simultaneous updates. Fixes: **WGAN**, noise injection, spectral norm, minibatch discrimination.

**Key mechanics:**
- Mode collapse can drop majority of modes (~72% in pathology examples).
- Code alone rarely fixes objective pathology.

| Failure | Symptom |
| --- | --- |
| Vanishing G grad | $D(G(z)) \to 0$ saturates |
| Mode collapse | Low diversity |

**Exam Tip:** Deepest fix is **change divergence/distance** (Wasserstein), not more epochs.

> **GAN Failures** = Opposed objectives cause saturation, collapse, oscillation.

---

## WGAN and WGAN-GP — Earth-Mover Distance

**The Story:** **JS divergence** on disjoint supports gives zero gradient. **Wasserstein** (Earth Mover) measures transport cost—always informative. Critic must be **1-Lipschitz**; **WGAN-GP** penalises gradient norm $\neq 1$ on interpolates with $\lambda \approx 10$.

**Key mechanics:**
- Critic outputs score, not probability.
- Weight clipping was early Lipschitz hack—GP preferred.

| | JS GAN | WGAN |
| --- | --- | --- |
| Signal when apart | Saturates | Differentiable cost |

**Exam Tip:** WGAN critic needs Lipschitz constraint—without it, duality invalid.

> **WGAN** = Wasserstein distance + Lipschitz critic + gradient penalty.

---

## DCGAN and Conditional GAN — Press Blueprint and Order Form

**The Story:** **DCGAN**: strided convs, no FC hidden, batch norm, ReLU/Tanh in G, LeakyReLU in D. **cGAN**: concatenate label $y$ with $z$ in $G$; inject $y$ in $D$ so realism **and** class match.

**Key mechanics:**
- Spatial generation: noise $\to$ reshape $\to$ transposed conv pyramid.
- DCGAN architecture orthogonal to conditioning—combine in BigGAN/Pix2Pix.

| Piece | Purpose |
| --- | --- |
| Strided conv | Learn down/up sampling |
| $y$ in G/D | Class-controlled generation |

**Exam Tip:** Good DCGAN without labels still samples randomly—conditioning gives control.

> **DCGAN and cGAN** = Convolutional recipe plus label channels for guided synthesis.

---

## CycleGAN and InfoGAN — Round Trip and Hidden Dials

**The Story:** **CycleGAN**: unpaired domains $X,Y$; generators $G,F$; cycle $F(G(x)) \approx x$. **InfoGAN**: latent code $c$ with mutual information maximised via auxiliary $Q$—disentanglement without labels.

**Key mechanics:**
- Cycle consistency prevents arbitrary colour-swapping maps.
- InfoGAN separates noise $z$ from semantic code $c$.

| | Needs pairs? | Mechanism |
| --- | --- | --- |
| CycleGAN | No | Cycle loss |
| InfoGAN | No | MI with $c$ |

**Exam Tip:** Without cycle loss, unpaired translation wanders arbitrarily.

> **CycleGAN and InfoGAN** = Structure without paired labels via cycles or mutual information.

---

## BiGAN — Return Lane from Image to Noise

**The Story:** Standard GAN lacks encoder. **BiGAN** adds $E$; $D$ judges pairs $(x, E(x))$ vs $(G(z), z)$—learns approximate inverse for features and anomaly detection.

**Key mechanics:**
- $E$ and $G$ cooperate against $D$.
- Reconstruction errors flag OOD inputs.

| | GAN | BiGAN |
| --- | --- | --- |
| Maps | $z \to x$ | Also $x \to z$ |

**Exam Tip:** Encoder teams with generator—does not compete with it.

> **BiGAN** = Joint discrimination aligns encoder with generator.

---

# PART 10: THE MIST STAIRS (Week 10)
*Diffusion — Add Noise Forward, Learn Denoise Back*

---

## Diffusion Idea — Ink in Water, Film Reversed

**The Story:** **Forward** process slowly adds Gaussian noise (fixed, no learnable weights). **Reverse** learns to peel one noise layer at a time. Because noise is known at train time, each $x_t$ carries a **free label** $\epsilon$—supervised regression without human annotation.

**Key mechanics:**
- Stable vs GAN adversary; explicit likelihood path; diversity strong.
- Cost: hundreds of sequential steps at sample time.

| Process | Learned? |
| --- | --- |
| Forward $q$ | No |
| Reverse $p_\theta$ | Yes (U-Net) |

**Exam Tip:** Forward diffusion has **zero** trainable parameters.

> **Diffusion Overview** = Fixed noising forward; learned denoising backward.

---

## Forward Schedule and Closed Form — Thousand Gentle Blurs

**The Story:** $q(x_t \mid x_{t-1}) = \mathcal{N}(\sqrt{1-\beta_t}\,x_{t-1}, \beta_t I)$ with $\beta_t$ ramping ~0.0001 to 0.02 over ~1000 steps. Closed form: $x_t = \sqrt{\bar{\alpha}_t}\,x_0 + \sqrt{1-\bar{\alpha}_t}\,\epsilon$ lets jump to any $t$ in one draw.

**Key mechanics:**
- $\alpha_t = 1 - \beta_t$, $\bar{\alpha}_t = \prod_{s \leq t} \alpha_s$.
- $x_T \approx \mathcal{N}(0,I)$ starting point for sampling.

| Symbol | Meaning |
| --- | --- |
| $\beta_t$ | Noise increment |
| $\bar{\alpha}_t$ | Signal retention |

**Exam Tip:** Training uses closed-form $x_t$—do not unroll 500 forward steps per example.

> **Forward Diffusion** = Markov Gaussian noise; closed form $x_t$ from $x_0$ and $\epsilon$.

---

## Reverse Step and Noise Prediction — Gentle Breeze Retrace

**The Story:** Exact reverse needs full data distribution—intractable. Small $\beta_t$ makes reverse ~Gaussian; **predict noise** $\epsilon_\theta(x_t, t)$ with MSE stabler than predicting $x_0$. U-Net gets **timestep embedding** so one network serves all noise levels.

**Key mechanics:**
- DDPM update subtracts scaled predicted noise plus small stochastic term.
- U-Net skips preserve multi-scale detail.

| Target | Training stability |
| --- | --- |
| $\epsilon$ | Stable (standard) |
| $x_0$ | Early, abandoned |

**Exam Tip:** Network predicts **noise** $\epsilon$, not always the clean image directly.

> **Reverse Diffusion** = Small steps justify Gaussian reverse; $\epsilon$-prediction + time conditioning.

---

## DDPM Training vs Sampling — One Random t vs Full Countdown

**The Story:** Train: pick random $t$, sample $\epsilon$, form $x_t$, minimise $\|\epsilon - \epsilon_\theta(x_t,t)\|^2$. Sample: start $x_T \sim \mathcal{N}(0,I)$, iterate $T \to 1$. Training one step per batch; sampling needs full chain.

**Key mechanics:**
- Loss expectation over $x_0$, $t$, $\epsilon$.
- Langevin intuition: nudge toward data manifold each step.

```mermaid
flowchart LR
  A[x0] -->|random t, eps| B[x_t]
  B --> C[U-Net]
  C --> D[MSE vs eps]
  E[x_T noise] --> F[denoise loop]
  F --> G[image]
```

**Exam Tip:** Training randomises $t$; inference walks **all** timesteps.

> **DDPM** = MSE on noise; sample by iterative denoising from pure noise.

---

## Latent Diffusion — Sketch in Thumbnail Space

**The Story:** Freeze **VAE** encoder/decoder; run diffusion in **latent** space orders of magnitude smaller. Text (CLIP) enters via **cross-attention**. Stable Diffusion class lives here—consumer GPUs viable.

**Key mechanics:**
- Cuts per-step cost, **not** step count.
- Decoder frozen restores pixels after latent denoise.

| | Pixel | Latent |
| --- | --- | --- |
| Space size | Huge | Compact |

**Exam Tip:** Latent diffusion saves **dimensionality per step**, not necessarily $T$.

> **Latent Diffusion** = VAE compresses; diffusion denoises latents; cross-attn conditions on text.

---

## Guidance and ControlNet — Steering Wheels

**The Story:** **Classifier-free guidance** blends conditional and null predictions: $(1+w)\epsilon_\theta(x_t,c) - w\epsilon_\theta(x_t,\varnothing)$—higher $w$ sharper, less diverse. **ControlNet** clones encoder with **zero-init convolutions** adding edge/pose maps without wrecking base weights at step zero.

**Key mechanics:**
- Classifier guidance needs separate noise-aware classifier—obsolete vs CFG for text.
- Zero convs start contributing nothing—safe fine-grain control.

| Method | Control type |
| --- | --- |
| CFG | Text strength $w$ |
| ControlNet | Spatial maps |

**Exam Tip:** Zero-initialised branches are **intentional**—random init would corrupt a trained base immediately.

> **Guidance and ControlNet** = CFG trades diversity for prompt adherence; ControlNet adds spatial conditioning safely.

---

## VAE vs GAN vs Diffusion — Speed, Sharpness, Stability

**The Story:** **VAE**: stable, blurry (mode averaging). **GAN**: sharp, one pass, unstable. **Diffusion**: sharp and stable, **slow** (~1000 steps). Latent diffusion and distillation attack speed.

**Key mechanics:**
- Pick by priority: control vs latency vs coverage.

| | Stability | Quality | Speed |
| --- | --- | --- | --- |
| VAE | High | Blurry | Fast |
| GAN | Low | Sharp | Fast |
| Diffusion | High | SOTA | Slow |

**Exam Tip:** No single winner—**three different optimization goals**.

> **Generative Comparison** = Quality/stability vs inference speed trade-off across families.

---

# PART 11: THE REWARD GARDEN (Week 11)
*Reinforcement Learning — Learn From Consequences*

---

## Agent–Environment Loop — Treats, Not Instructions

**The Story:** Kai's lens **acts** ($a_t$); world returns **reward** $r_t$ and **state** $s_{t+1}$. No teacher gives correct moves—only **return** $G_t = \sum_k \gamma^k r_{t+k+1}$ matters. Policy $\pi$ maps observations to actions.

**Key mechanics:**
- **State** vs **observation**: full truth vs partial sensor view.
- Agent optimises **return**, not single-step reward.
- Chess sacrifices piece for future win—negative now, positive $G_t$.

| Pair | Distinction |
| --- | --- |
| Reward vs return | Instant vs discounted sum |
| State vs observation | Full vs partial |

**Exam Tip:** Negative immediate reward can still be optimal if $G_t$ rises—do not confuse step reward with objective.

> **RL Introduction** = Learn policy from scalar consequences, not labelled actions.

---

## MDP and Markov Property — Board Rules on an Index Card

**The Story:** MDP $(S, A, T, R)$: stochastic transitions $T(s,a,s')$, rewards, discount $\gamma$. **Markov**: future depends only on current state—history folded into state design.

**Key mechanics:**
- Plans break under noise; **policies** survive stochasticity.
- $\gamma \to 0$ myopic; $\gamma \to 1$ far-sighted.

| Object | Role |
| --- | --- |
| $\pi(a|s)$ | Action probabilities |
| $\pi^*$ | Maximises expected return |

**Exam Tip:** Optimal object is **policy**, not fixed action sequence—environment randomises outcomes.

> **MDP** = Markov property + stochastic transitions define RL problems.

---

## Bellman and Dynamic Programming — Value Flows Backward

**The Story:** $V^\pi(s)$ expected return from $s$; $Q^\pi(s,a)$ after taking $a$. **Bellman**: $V(s) = \mathbb{E}[R + \gamma V(s')]$. Value/policy iteration need full model—rare outside simulators.

**Key mechanics:**
- $Q$ more useful for control: pick $\arg\max_a Q(s,a)$.
- DP converges by repeated backups.

| Method | Needs model? |
| --- | --- |
| Value iteration | Yes |
| Q-learning | No |

**Exam Tip:** Bellman needs $T,R$—real robots push us to model-free methods.

> **Bellman Equation** = $V(s) = \mathbb{E}[R + \gamma V(s')]$—backups propagate value.

---

## Q-Learning and DQN — Cheat Sheet at Atari Scale

**The Story:** Q-table for small MDPs; **DQN** neural Q for pixels. **Experience replay** breaks correlated frames; **target network** frozen copy every $C$ steps stops moving targets.

**Key mechanics:**
- $\epsilon$-greedy explores vs exploits.
- Replay + target net stabilise, not magically improve asymptotic optimum alone.

| Trick | Fixes |
| --- | --- |
| Replay | Correlated data |
| Target net | Bootstrap instability |

**Exam Tip:** Removing replay or target network typically **breaks** DQN training.

> **DQN** = Q-learning + replay buffer + periodic target network.

---

## Policy Gradients and Advantage — Tune the Rule, Not the Table

**The Story:** **REINFORCE** differentiates expected return w.r.t. policy params—high variance, episode-long waits. **Baseline** and **advantage** $A = Q - V$ centre signal: reinforce better-than-average actions.

**Key mechanics:**
- Causality: credit only post-action rewards.
- Unbiased but noisy gradients can be useless in practice.

| Fix | Effect |
| --- | --- |
| Baseline | Lower variance |
| Advantage | Relative action quality |

**Exam Tip:** REINFORCE is unbiased yet often too noisy without critic.

> **Policy Gradients** = Optimise $\pi_\theta$ directly; advantage centres updates.

---

## Actor–Critic and PPO — Player and Coach

**The Story:** **Actor** chooses actions; **critic** estimates $V(s)$. **A2C** bootstraps for faster updates. **PPO** clips probability ratio $r(\theta)$ to $[1-\epsilon, 1+\epsilon]$ so one bad batch cannot wreck policy.

**Key mechanics:**
- Bootstrapping trades bias for variance reduction.
- PPO production default for continuous control and RLHF fine-tuning.

| Algorithm | Safety mechanism |
| --- | --- |
| PPO | Clipped ratio |

**Exam Tip:** PPO arc limits damage per update—clip is the exam keyword.

> **Actor–Critic and PPO** = Critic reduces variance; PPO clips policy steps.

---

## RLHF — Apprentice, Critic, Leashed Practice

**The Story:** **SFT** on instructions; **reward model** from human rankings (Bradley–Terry); **PPO** improves policy against reward with **KL penalty** to stay near SFT start—limits exploiting imperfect proxy.

**Key mechanics:**
- LM policy; tokens as actions; reward model not ground truth.
- KL mitigates drift, does not remove hack incentives.

```mermaid
flowchart LR
  A[Base LM] --> B[SFT]
  B --> C[Reward model]
  C --> D[PPO + KL]
  B --> D
  D --> E[Aligned model]
```

**Exam Tip:** Hinge week 2: models **describe/generate** before W11; **act under preference** after.

> **RLHF** = SFT baseline, learned reward, PPO with KL leash—same RL loop on language.

---

# PART 12: THE SCRIBE'S WORKSHOP (Week 12)
*LoRA, RAG, Agents*

---

## Full Fine-Tune vs PEFT — Renovate House vs Removable Wing

**The Story:** Full update touches every weight—hundreds of GB optimiser states for 70B models. **PEFT** trains ~0.1–1% parameters; backbone frozen; comparable accuracy on many tasks.

**Key mechanics:**
- Catastrophic forgetting risk in full fine-tune.
- Families: LoRA, adapters, prompt/prefix tuning.

| | Full FT | PEFT |
| --- | --- | --- |
| Params updated | All | Tiny fraction |
| Hardware | Cluster | Consumer GPU |

**Exam Tip:** PEFT default, not law—full FT still wins some proprietary high-stakes fits.

> **Fine-Tuning Overview** = PEFT adapts cheaply; full FT for maximum precision at scale.

---

## LoRA — Transparent Overlay on Weight Maps

**The Story:** Update $\Delta W = BA$, rank $r \ll n,m$. Trainable count $r(n+m)$ vs $nm$. **$A$** Gaussian, **$B$** zero so start equals pre-trained. **Merge** $W_0 + BA$ before deploy—**no extra latency**.

**Key mechanics:**
- Usually on attention $W_Q, W_V$.
- Rank 4–16 typical trade-off.

| Init | Purpose |
| --- | --- |
| $B=0$ | Identity start |
| $A$ random | Gradient directions |

**Exam Tip:** Both zero init kills learning; both random breaks identity start.

> **LoRA** = $W = W_0 + BA$; merge removes inference overhead.

---

## QLoRA — Microfiche Library, Paper Notes

**The Story:** Freeze base in **4-bit NF4**; train LoRA adapters in higher precision. ~70B: ~840 GB full FT vs ~46 GB QLoRA—fits single large consumer card class per course numbers.

**Key mechanics:**
- Dominant savings: quantised frozen weights + tiny trainable set.
- Adapters remain ~16-bit for stable gradients.

| Strategy | When |
| --- | --- |
| LoRA | Default |
| QLoRA | Hardware-bound |

**Exam Tip:** QLoRA saves memory on **base weights**, not merging maths at inference after merge.

> **QLoRA** = 4-bit frozen backbone + LoRA trainers—extreme memory relief.

---

## Fine-Tuning Pipeline — Prep Beats Oven Time

**The Story:** Curate instruction/context/output JSONL; consistent **prompt templates** train and infer; SFT cross-entropy; evaluate with held-out loss **and** human spot checks—metrics can rise while usability falls.

**Key mechanics:**
- Template mismatch #1 silent killer.
- Clean small data beats noisy big data.

| Stage | Failure mode |
| --- | --- |
| Formatting | Train/infer template drift |
| Eval | Metrics-only blindness |

**Exam Tip:** Watch train/val **divergence** for early stopping on overfit.

> **Fine-Tuning Pipeline** = Data curation and template parity dominate outcomes.

---

## RAG — Librarian Slides Pages at Question Time

**The Story:** Offline: ingest, chunk (e.g. 1000 chars, overlap 200), embed, store vector DB. Online: retrieve top-$k$, stuff chunks into prompt, generate **only from context**—weights frozen, hallucinations reduced, citations possible.

**Key mechanics:**
- Same embedding model at index and query—spaces must match.
- Temperature 0 for factual RAG common; $k \approx 4$ starting knob.

```mermaid
flowchart LR
  D[Docs] --> S[Split] --> E[Embed] --> V[(Vector DB)]
  Q[Query] --> R[Retrieve] --> P[Prompt] --> G[LLM] --> A[Answer]
  V --> R
```

**Exam Tip:** RAG updates knowledge by **changing documents**, not retraining.

> **RAG** = Retrieve, augment prompt, generate—open-book grounding.

---

## Agents and Agentic RAG — Errand Runner, Not Vending Machine

**The Story:** **PEAS**: performance, environment, actuators, sensors. Loop: observe, reason, act, refine with **tools**. **Agentic RAG** adds **evaluator**—re-route or reformulate if retrieval weak; costs more latency, wins on multi-hop cites.

**Key mechanics:**
- Missing any of decomposition, planning, tools, self-correction $\Rightarrow$ pipeline, not agent.
- Agentic vs fixed RAG: search only when needed.

| | Fixed RAG | Agentic RAG |
| --- | --- | --- |
| Retrieval | Always | Conditional |
| Bad chunks | Pass through | Retry/re-route |

**Exam Tip:** Use agentic RAG when queries are multi-hop; single lookup prefers plain RAG.

> **Agents** = LLM + tool loop; agentic RAG adds evaluation feedback on retrieval quality.

---

## Orchestration — Project Manager and Specialists

**The Story:** Patterns: **prompt chaining**, **routing**, **parallelisation**, **orchestrator–workers**. **MCP** connects tools; **A2A** connects agents. Production layers: governance, hybrid retrieval, security auditing.

**Key mechanics:**
- Partition context per specialist—fixes pollution, not sequential latency alone.
- Chained agents still serial unless parallel pattern used.

| Bottleneck | Pattern |
| --- | --- |
| Context pollution | Specialist agents |
| Latency | Parallel fan-out |

**Exam Tip:** Orchestrator flexible but costly—start with prompt chaining.

> **Orchestration** = Divide labour across agents; pick pattern for bottleneck type.

---

# PART 13: THE CARTOGRAPHER'S MAP ROOM (Week 13)
*Recap — Two Hinges, One Storyline*

---

## The Course Arc — Recipe, Taste, Running the Kitchen

**The Story:** Weeks 1–4 **bake structure into glass** (convolution, recurrence). Week **5 hinge**: structure **learned** via attention. Weeks 8–10 **generative relay** repairs each family's fatal flaw. Week **11 hinge**: models **act** under reward. Week 12 **adapts and grounds** without full re-grind.

**Key mechanics:**
- Universal definition: deep net = big function optimised by backprop; weeks differ in **constraints** and **objectives**.
- PyTorch labs trace theory (DQN CartPole, LoRA PEFT).

| Outcome block | Weeks |
| --- | --- |
| Foundations | 1 |
| Vision | 2–3 |
| Sequence & attention | 4–7 |
| Generative | 8–10 |
| Adaptive AI | 11–12 |

**Exam Tip:** Name hinges: **W5** structure out of architecture; **W11** description to action.

> **Course Arc** = Built-in structure gives way to learned structure, then to consequence-driven action.

---

## Structure Built In — CNN and RNN Templates

**The Story:** CNN hardcodes **locality** and translation tolerance; RNN hardcodes **order** via shared temporal weights. LSTM/GRU fix gradient decay but **not** serial dependence—GPUs still idle between timesteps.

**Key mechanics:**
- Sample efficiency gift; global context and parallelism debts.

| | CNN | RNN |
| --- | --- | --- |
| Bias | Spatial locality | Temporal order |
| Fatal limit (exam) | Receptive field growth | **Serial** dependency |

**Exam Tip:** RNN's killer is **non-parallelism**, not vanishing gradients post-LSTM.

> **Built-In Structure** = CNN and RNN trade flexibility for data efficiency.

---

## Structure Learned — Transformer and ViT

**The Story:** Attention $\text{softmax}(QK^\top/\sqrt{d_k})V$ with positions injected; cost $O(T^2)$ or $O(N^2)$ tokens. ViT: $N = HW/P^2$; smaller $P$ means more tokens and sharper spatial detail at quadratic price.

**Key mechanics:**
- DeiT/Swin reintroduce efficiency/locality without returning to pure CNN stacks.

| Model | Bias | Data hunger |
| --- | --- | --- |
| Transformer | Low | High |
| ViT | Lower | Very high |

**Exam Tip:** On **small** data CNN still wins—hardware parallelism favours attention at scale.

> **Learned Structure** = Attention removes hand bias; data and compute repay the debt.

---

## Generative Relay — AE to Diffusion

**The Story:** **AE** cannot sample gaps. **VAE** samples but blurs. **GAN** sharpens but unstable. **Diffusion** stable and sharp, pays in steps. Latent diffusion and guidance buy practicality.

**Key mechanics:**
- Read stability/quality/speed triangle together.

```mermaid
flowchart LR
  AE[AE: no sample] -.->|KL latent| VAE[VAE: blurry]
  VAE -.->|adversary| GAN[GAN: unstable]
  GAN -.->|denoise chain| DIF[Diffusion: slow]
```

**Exam Tip:** Each arrow names the **defect fixed** and **new cost** introduced.

> **Generative Chain** = Each family fixes the previous flaw and imports a new one.

---

## Decision Guide — Least Structure Your Data Can Afford

**The Story:** Match tool to data volume and objective: CNN+transfer for small images; **YOLO** detect; **U-Net** segment; **ViT/Swin** at scale; BERT vs GPT by understanding vs generation; **VAE** anomalies; **GAN** one-shot sharp; **diffusion** best coverage; **DQN/PPO** control; **LoRA/QLoRA** adapt LLM; **RAG** private facts; **agents** multi-step tools.

**Key mechanics:**
- Transformer exists because recurrence could not saturate GPUs—not because attention is inherently "more correct."

| Problem | First reach |
| --- | --- |
| Small images | Pretrained CNN |
| Real-time boxes | YOLO |
| Pixel masks, little data | U-Net |
| Domain LLM, one GPU | QLoRA |
| Fresh private facts | RAG |

**Exam Tip:** "ViT always beats CNN" is false—conditional on **data scale**.

> **Decision Guide** = Pick the minimum inductive bias compatible with dataset size and task.

---

## Recurring Patterns — Enemies and Trades

**The Story:** **Bias for data** at every hinge. **Proxies exploited** (GAN $D$, RLHF reward). **Variance** fought with batch norm, baselines, PPO clip, target nets. **Pay offline once**: LoRA merge, diffusion forward labels.

**Key mechanics:**
- Ask of each new paper: which named defect does it fix, which does it introduce?

| Pattern | Example |
| --- | --- |
| Bias $\leftrightarrow$ data | CNN vs ViT |
| Proxy gaming | KL in RLHF |
| Variance reduction | Advantage, PPO |

**Exam Tip:** Guards **mitigate** proxy hacking—they do not erase incentive.

> **Recurring Patterns** = Same tensions repeat: efficiency, stability, exploitation of surrogates.

---

# WHOLE-COURSE RECAP MAP

**Kai's journey in one breath:** Grind a lens on the **bench** (W1: forward, loss, backprop, $M(N+1)$, memory wall). Slide **stencils** for images (W2–3: conv, pooling, AlexNet/VGG/ResNet story, YOLO grid, U-Net skips). Read **scrolls** in order (W4: $h_t$, LSTM gates, seq2seq attention bridge). Enter the **ballroom** (W5–6: $\text{softmax}(QK^\top/\sqrt{d_k})V$, masks define BERT/GPT/T5, Chinchilla, decoding). Tile the **sky** (W7: 197 tokens, $O(N^2)$, DeiT/Swin). **Compress** light in the vault (W8: bottleneck, ELBO, $z=\mu+\sigma\epsilon$). **Duel** forger vs detective (W9: minimax, WGAN, CycleGAN). Climb **mist stairs** denoising $\epsilon$ (W10: $\bar{\alpha}_t$, latent diffusion, CFG). Train in the **reward garden** (W11: Bellman, DQN replay/target, PPO, RLHF). Finish in the **scribe's workshop** (W12: $W=W_0+BA$, RAG, agents). Read the **map room** (W13: hinges W5 & W11, generative relay, decision table).

```mermaid
flowchart TD
  W1[W1 Foundations<br/>train loop] --> W2[W2 CNN]
  W1 --> W4[W4 RNN]
  W2 --> W3[W3 YOLO U-Net]
  W4 --> W5[W5 Transformer hinge]
  W5 --> W6[W6 BERT GPT LLM]
  W5 --> W7[W7 ViT]
  W1 --> W8[W8 AE VAE]
  W8 --> W9[W9 GAN]
  W9 --> W10[W10 Diffusion]
  W1 --> W11[W11 RL hinge]
  W6 --> W12[W12 LoRA RAG agents]
  W11 --> W12
  W12 --> W13[W13 Synthesis]
```

| Week | Chamber | One-line memory hook |
| --- | --- | --- |
| 1 | Grinding bench | Big learnable function; nudge weights down loss |
| 2 | Magnifying hall | Local stencil, shared weights, pool, dense verdict |
| 3 | Architect's gallery | Deeper CNNs; one-pass detect; pixel paint |
| 4 | Scroll chamber | Hidden state through time; gates; attention prelude |
| 5 | Ballroom | All tokens see all tokens in parallel |
| 6 | Tower of masks | Mask chooses BERT vs GPT; scale laws |
| 7 | Sky dome | Patches are tokens; data pays for no conv prior |
| 8 | Compression vault | Bottleneck, then Gaussian latents via ELBO |
| 9 | Dueling forge | Minimax sharpness; Wasserstein stability |
| 10 | Mist stairs | Fixed forward noise labels; learned reverse |
| 11 | Reward garden | Policy from return; RLHF aligns language |
| 12 | Scribe's workshop | LoRA overlay; RAG pages; agent loops |
| 13 | Map room | Two hinges; generative relay; pick least bias |

**Formula spine (inline, for closed-book panic):**

| Item | Formula |
| --- | --- |
| Conv output size | $\lfloor (N-F)/S \rfloor + 1$ |
| Linear params | $M(N+1)$ |
| Cross-entropy | $-\sum y \log p$ |
| F1 | $2PR/(P+R)$ |
| Attention | $\text{softmax}(QK^\top/\sqrt{d_k})V$ |
| ViT tokens | $N = HW/P^2$ (+1 CLS) |
| VAE sample | $z = \mu + \sigma \odot \epsilon$ |
| GAN objective | $\min_G \max_D \mathbb{E}[\log D(x)] + \mathbb{E}[\log(1-D(G(z)))]$ |
| Diffusion corruption | $x_t = \sqrt{\bar{\alpha}_t}\,x_0 + \sqrt{1-\bar{\alpha}_t}\,\epsilon$ |
| Return | $G_t = \sum_k \gamma^k r_{t+k+1}$ |
| LoRA | $W = W_0 + BA$ |

---

*When Elena dismisses Kai for the night, the Living Lens still turns on the bench—waiting for the next batch of light. Your exam is not to memorise the chambers, but to know which chamber answers which question, and which formula is the wheel you turn when the blur stubbornly remains.*
