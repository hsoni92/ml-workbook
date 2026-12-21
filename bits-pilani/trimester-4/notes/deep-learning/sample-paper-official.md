# Deep Learning — Sample Question Paper

| Field | Value |
|-------|-------|
| Trimester | Trimester 4 |
| Course | Deep Learning |
| Maximum Marks | 40 |
| Questions | 4 (all compulsory, 10 marks each) |

---

## Q1. Neural Network Foundations & Optimization `[5 + 5 = 10]`

### (a) `[5]`

A school is building a neural network to recognise handwritten digits (0 to 9) from scanned answer sheets. The final layer uses softmax activation.

- **(i)** For a three-class example, the output layer produces the logits $z = [2, 1, 0]$. Calculate the softmax probabilities and the cross-entropy loss if the true class is the first class. Show your working. `[2]`
- **(ii)** Some neurons in the hidden layers always output zero after a few epochs of training with ReLU. Name this problem and suggest one activation function that reduces it. `[1]`
- **(iii)** A student initialises all weights of the network to zero. Explain why the network fails to learn, and name one weight initialization method that should be used instead. `[2]`

### (b) `[5]`

A streaming company is training a deep recommendation model with millions of sparse input features. The team is comparing optimizers.

- **(i)** In SGD with momentum, the velocity is updated as $v = \beta v + g$ and the weight as $w = w - \eta v$. Given $w = 1$, previous velocity $v = 2$, gradient $g = 4$, $\beta = 0.9$ and learning rate $\eta = 0.1$, calculate the updated velocity and weight. `[2]`
- **(ii)** Name the two moving averages maintained by Adam and explain why an adaptive optimizer is helpful for sparse features. `[2]`
- **(iii)** Explain how L2 regularization (weight decay) helps reduce overfitting. `[1]`

### Answer

#### (a)(i) Softmax Probabilities and Cross-Entropy Loss `[2]`

The softmax function converts logits $z = [z_1, z_2, z_3]$ into probabilities:

$$p_i = \frac{e^{z_i}}{\sum_{j} e^{z_j}}$$

Given $z = [2, 1, 0]$:

- $e^2 \approx 7.3891$
- $e^1 \approx 2.7183$
- $e^0 = 1.0000$
- Denominator: $\sum e^{z_j} = 7.3891 + 2.7183 + 1.0000 = 11.1073$

Softmax probabilities:

- $p_1 = \dfrac{7.3891}{11.1073} \approx \mathbf{0.665}$
- $p_2 = \dfrac{2.7183}{11.1073} \approx \mathbf{0.245}$
- $p_3 = \dfrac{1.0000}{11.1073} \approx \mathbf{0.090}$

*(Check: $0.665 + 0.245 + 0.090 = 1.000$)*

Cross-entropy loss when the true class is the first class ($y = [1, 0, 0]$):

$$L = -\ln(p_1) = -\ln(0.6652) \approx \mathbf{0.408}$$

#### (a)(ii) Dying ReLU Problem `[1]`

- **Problem:** **Dying ReLU** (dead neurons). Because $\text{ReLU}(x) = \max(0, x)$ has a gradient of $0$ for all $x \le 0$, if a neuron's pre-activation becomes negative for all training samples (e.g., due to a large learning rate), its weights never update again and it permanently outputs zero.
- **Activation function that reduces it:** **Leaky ReLU** (e.g., $\max(\alpha x, x)$ with small $\alpha \approx 0.01$), which keeps a small non-zero slope for negative inputs. *(PReLU, ELU, or GELU are also valid alternatives.)*

#### (a)(iii) Zero Weight Initialization `[2]`

- **Why the network fails to learn:** Initializing all weights to zero causes the **symmetry problem**. Every neuron in a given hidden layer receives the exact same weighted sum during the forward pass, outputs the same activation, and receives the exact same gradient during backpropagation. As a result, all neurons update identically and collapse to computing the same single feature, preventing the network from learning diverse representations.
- **Recommended initialization method:** **He (Kaiming) initialization** (preferred for ReLU networks) or **Xavier (Glorot) initialization** (preferred for sigmoid/tanh networks).

#### (b)(i) SGD with Momentum Update `[2]`

Given $w = 1$, $v_{\text{prev}} = 2$, $g = 4$, $\beta = 0.9$, $\eta = 0.1$:

1. **Updated velocity:**
   $$v = \beta v_{\text{prev}} + g = (0.9)(2) + 4 = 1.8 + 4 = \mathbf{5.8}$$

2. **Updated weight:**
   $$w = w - \eta v = 1 - (0.1)(5.8) = 1 - 0.58 = \mathbf{0.42}$$

#### (b)(ii) Adam Moving Averages & Sparse Features `[2]`

- **Two moving averages maintained by Adam:**
  1. **First moment estimate ($m_t$):** Exponentially decaying average of past **gradients** (mean / momentum).
  2. **Second moment estimate ($v_t$):** Exponentially decaying average of past **squared gradients** (uncentered variance).
- **Why adaptive optimizers help with sparse features:** Sparse features receive gradients infrequently, while dense features receive gradients on almost every step. Because Adam scales each parameter's learning rate inversely by the square root of its accumulated squared gradient ($\sqrt{\hat{v}_t}$), rarely occurring features receive relatively **larger updates** while frequently occurring features receive **smaller, damped updates**, allowing both to converge smoothly.

#### (b)(iii) L2 Regularization (Weight Decay) `[1]`

L2 regularization adds a penalty proportional to the sum of squared weights ($\frac{\lambda}{2} \sum w_i^2$) to the loss function, which shrinks large weights toward zero during gradient updates. By discouraging the network from relying heavily on any single feature or fitting noise in the training set, it produces a smoother, simpler model that generalizes better to unseen data.

---

## Q2. CNNs, Object Detection & Segmentation `[5 + 5 = 10]`

### (a) `[5]`

A start-up is developing a mobile app that identifies plant diseases from leaf photos, running directly on a low-power smartphone.

- **(i)** Explain the degradation problem observed in very deep plain networks and how the skip connection in a ResNet addresses it. `[2]`
- **(ii)** To make the model lightweight, the team replaces a standard $3 \times 3$ convolution (32 input channels, 64 output channels) with a depthwise separable convolution. Calculate the number of weights in each case (ignore biases) and state how many times fewer weights the separable version needs. `[2]`
- **(iii)** State one use of a $1 \times 1$ convolution in a CNN. `[1]`

### (b) `[5]`

A supermarket chain uses an object detector to locate products on shelf images and a segmentation model to measure the shelf space occupied by each brand.

- **(i)** For the same product, a detector outputs three boxes with confidence scores 0.9 (Box A), 0.8 (Box B) and 0.6 (Box C). The IoU of Box B with Box A is 0.7, and the IoU of Box C with Box A is 0.2. Apply non-maximum suppression with an IoU threshold of 0.5 and state which boxes remain. Justify your answer. `[2]`
- **(ii)** Explain what Average Precision (AP) measures for one class and how mean Average Precision (mAP) is obtained. `[2]`
- **(iii)** Differentiate between semantic segmentation and instance segmentation. `[1]`

### Answer

#### (a)(i) Degradation Problem & ResNet Skip Connections `[2]`

- **Degradation problem:** As plain (non-residual) neural networks get deeper, accuracy saturates and then **degrades rapidly**—not due to overfitting, since both **training error and test error increase**. Deeper networks struggle to learn even a simple identity mapping across many layers due to optimization difficulty.
- **How skip connections help:** A ResNet block adds the input $x$ directly to the output of stacked layers via an identity shortcut: $y = F(x) + x$. Instead of forcing the layers to learn the full mapping $H(x)$, they only learn the **residual** $F(x) = H(x) - x$. If extra layers are not needed, pushing $F(x) \to 0$ easily recovers the identity mapping, and gradients flow unimpeded backward through the skip path.

#### (a)(ii) Standard vs Depthwise Separable Convolution Weights `[2]`

Given $K = 3$, $C_{\text{in}} = 32$, $C_{\text{out}} = 64$:

1. **Standard $3 \times 3$ convolution:**
   $$K \times K \times C_{\text{in}} \times C_{\text{out}} = 3 \times 3 \times 32 \times 64 = \mathbf{18{,}432\text{ weights}}$$

2. **Depthwise separable convolution:**
   - Depthwise convolution ($3 \times 3$ per input channel):
     $$K \times K \times C_{\text{in}} = 3 \times 3 \times 32 = 288\text{ weights}$$
   - Pointwise convolution ($1 \times 1$ across channels):
     $$1 \times 1 \times C_{\text{in}} \times C_{\text{out}} = 1 \times 1 \times 32 \times 64 = 2{,}048\text{ weights}$$
   - Total:
     $$288 + 2{,}048 = \mathbf{2{,}336\text{ weights}}$$

3. **Reduction factor:**
   $$\frac{18{,}432}{2{,}336} \approx \mathbf{7.89\text{ times fewer weights}}$$

#### (a)(iii) Use of $1 \times 1$ Convolution `[1]`

A $1 \times 1$ convolution is used for **channel-wise dimensionality reduction (or expansion)**—combining information across channels to reduce computation in bottleneck layers without changing spatial dimensions $(H \times W)$. *(Also adds non-linearity when paired with an activation function.)*

#### (b)(i) Non-Maximum Suppression (NMS) `[2]`

Given IoU threshold $= 0.5$:

1. Sort detections by confidence score (descending): **Box A (0.9)**, **Box B (0.8)**, **Box C (0.6)**.
2. Select **Box A** (highest confidence) and **keep** it.
3. Compare remaining boxes with Box A:
   - **Box B:** $\text{IoU}(B, A) = 0.7 > 0.5 \implies$ **suppressed** (overlaps too heavily with Box A).
   - **Box C:** $\text{IoU}(C, A) = 0.2 \le 0.5 \implies$ **kept** (sufficiently distinct detection).

**Remaining boxes:** **Box A** and **Box C**.

#### (b)(ii) Average Precision (AP) and mean Average Precision (mAP) `[2]`

- **Average Precision (AP):** For a single class, AP is the **area under the Precision–Recall (PR) curve** computed across varying confidence thresholds (at a chosen IoU threshold). It summarizes how well the detector balances precision and recall for that class.
- **mean Average Precision (mAP):** Obtained by computing the **AP for every object class** and taking the **arithmetic mean** across all $N$ classes:
  $$\text{mAP} = \frac{1}{N} \sum_{i=1}^{N} \text{AP}_i$$

#### (b)(iii) Semantic vs Instance Segmentation `[1]`

- **Semantic segmentation** assigns a class label to every pixel, grouping all pixels of the same class together (e.g., all bottles share one label).
- **Instance segmentation** assigns both a class label **and** a unique object ID to every pixel, distinguishing separate objects of the same class (e.g., Bottle 1 vs Bottle 2).

---

## Q3. Large Language Models & Deployment `[5 + 5 = 10]`

### (a) `[5]`

A hospital plans to use a large language model to summarise doctors’ notes.

- **(i)** Explain the difference between the masked language modelling objective and the causal (next-token) language modelling objective, with a short example for each. `[2]`
- **(ii)** At the output, the model produces logits $[3, 1]$ for two candidate tokens. Calculate the probability of the first token when the softmax temperature is $T = 1$ and when $T = 2$. What does this show about the effect of a higher temperature? `[2]`
- **(iii)** Define hallucination in LLMs and state one technique to reduce it. `[1]`

### (b) `[5]`

An e-commerce company wants to use an LLM to classify customer feedback as positive, negative or neutral and is deciding how to deploy it.

- **(i)** Differentiate between zero-shot, few-shot and chain-of-thought prompting, giving a brief example of how each could be used for this task. `[2]`
- **(ii)** Explain how key-value (KV) caching speeds up autoregressive text generation. `[2]`
- **(iii)** A 7-billion-parameter model is stored in 16-bit precision. Estimate the memory needed for its weights, and the memory needed after 4-bit quantization. `[1]`

### Answer

#### (a)(i) Masked LM vs Causal LM `[2]`

- **Masked Language Modelling (MLM):** Randomly masks tokens in a sequence and trains the model to predict them using **bidirectional context** (both left and right surrounding tokens). Used by encoder models like **BERT**.
  - *Example:* Input `"The patient was prescribed [MASK] for fever."` → Predict `"paracetamol"`.
- **Causal (Next-Token) Language Modelling (CLM):** Trains the model to predict the next token using only **unidirectional (left-to-right) context** (past tokens only). Used by decoder models like **GPT**.
  - *Example:* Input `"The patient was prescribed"` → Predict `"paracetamol"`.

#### (a)(ii) Softmax Temperature Scaling `[2]`

Temperature-scaled softmax probability for the first token given logits $[z_1, z_2] = [3, 1]$:

$$p_1 = \frac{e^{z_1 / T}}{e^{z_1 / T} + e^{z_2 / T}}$$

1. **When $T = 1$:**
   $$p_1 = \frac{e^{3}}{e^{3} + e^{1}} = \frac{e^2}{e^2 + 1} = \frac{7.3891}{8.3891} \approx \mathbf{0.881}$$

2. **When $T = 2$:**
   $$p_1 = \frac{e^{3/2}}{e^{3/2} + e^{1/2}} = \frac{e^{1}}{e^{1} + 1} = \frac{2.7183}{3.7183} \approx \mathbf{0.731}$$

- **Effect of higher temperature:** Raising $T$ **flattens (softens)** the probability distribution—the top token becomes less dominant and lower-logit tokens gain probability mass, increasing output diversity and randomness.

#### (a)(iii) Hallucination `[1]`

- **Definition:** Hallucination occurs when an LLM generates fluent, confident-sounding text that is **factually incorrect, fabricated, or unsupported** by the source context/input.
- **Technique to reduce it:** **Retrieval-Augmented Generation (RAG)**—grounding the model's response in retrieved, verified documents. *(Other valid answers: grounding/citations, lowering temperature, fine-tuning/RLHF.)*

#### (b)(i) Prompting Strategies `[2]`

- **Zero-shot prompting:** Gives the task instruction with **no examples**.
  - *Example:* `"Classify the following review as Positive, Negative, or Neutral: 'Delivery was late and box was torn.'"`
- **Few-shot prompting:** Provides a few **input–output examples** in the prompt before the query.
  - *Example:* Giving 2–3 labeled reviews (`"Great quality!" → Positive`, `"Broken item." → Negative`), then asking the model to classify the new review.
- **Chain-of-thought (CoT) prompting:** Encourages the model to **reason step by step** before giving the final label.
  - *Example:* `"Analyze the tone and key complaints/praise in the review step by step, then conclude with Positive, Negative, or Neutral."`

#### (b)(ii) Key-Value (KV) Caching `[2]`

During autoregressive generation, attention requires the **Key ($K$)** and **Value ($V$)** projections for all previous tokens at every new step. Without caching, the model recomputes $K$ and $V$ for the entire prefix on every generated token (redundant quadratic work). **KV caching** stores previously computed $K$ and $V$ matrices in memory so that at each new step, the model only computes $Q, K, V$ for the **single newly generated token** and appends its $K, V$ to the cache, greatly reducing latency per token.

#### (b)(iii) Model Weight Memory & 4-bit Quantization `[1]`

- **16-bit precision (2 bytes per parameter):**
  $$7 \times 10^9 \times 2\text{ bytes} = \mathbf{14\text{ GB}}$$
- **4-bit quantization (0.5 bytes per parameter):**
  $$7 \times 10^9 \times 0.5\text{ bytes} = \mathbf{3.5\text{ GB}}$$

*(About **4× less memory** for the model weights.)*

---

## Q4. Generative Models, RL & Multi-Agent Systems `[5 + 5 = 10]`

### (a) `[5]`

A game studio wants to generate character artwork from text descriptions and to convert hand-drawn sketches into painted images.

- **(i)** Explain how a conditional GAN differs from an unconditional GAN. How is the condition provided to the generator and the discriminator? `[2]`
- **(ii)** In a text-to-image diffusion model such as Stable Diffusion, explain the role of the text encoder and cross-attention in guiding image generation. `[2]`
- **(iii)** For sketch-to-painting conversion without paired training images, the studio uses CycleGAN. State the purpose of the cycle-consistency loss. `[1]`

### (b) `[5]`

A logistics company trains an agent using tabular Q-learning to choose delivery routes. The company is also designing a multi-agent AI system for handling customer requests.

- **(i)** For a state-action pair, the current value is $Q(s, a) = 2$. The agent receives a reward $r = 3$ and the next state has a maximum Q-value of $5$. Using learning rate $\alpha = 0.5$ and discount factor $\gamma = 0.9$, calculate the updated $Q(s, a)$. `[2]`
- **(ii)** Explain the exploration–exploitation trade-off and how an epsilon-greedy policy handles it. `[1]`
- **(iii)** In the multi-agent system, a planner (orchestrator) agent assigns sub-tasks to specialist agents such as billing and shipping. Explain this orchestration pattern and state one benefit over a single agent doing everything. `[2]`

### Answer

#### (a)(i) Conditional GAN (cGAN) vs Unconditional GAN `[2]`

- **Difference:** An **unconditional GAN** generates samples purely from random noise $z$ with no control over which class or attributes are produced. A **conditional GAN (cGAN)** conditions generation on extra side information $y$ (e.g., class label, text prompt, or sketch), enabling **controlled generation**.
- **How the condition $y$ is provided:**
  - **Generator $G(z, y)$:** Receives the condition $y$ (e.g., concatenated with noise $z$ or injected via normalization layers) alongside the noise vector.
  - **Discriminator $D(x, y)$:** Receives the condition $y$ alongside the image $x$ (real or generated) and judges both whether the image looks realistic **and** whether it matches the condition $y$.

#### (a)(ii) Text Encoder & Cross-Attention in Diffusion Models `[2]`

- **Text encoder:** Converts the input text prompt (e.g., `"a knight in red armor"`) into a sequence of dense numerical embeddings that capture its semantic meaning.
- **Cross-attention:** Inside the denoising U-Net (or DiT), cross-attention layers use the **image latent features as Queries ($Q$)** and the **text embeddings as Keys ($K$) and Values ($V$)**. This lets each spatial region of the noisy image attend to the relevant words in the prompt, steering every denoising step toward matching the text description.

#### (a)(iii) Cycle-Consistency Loss in CycleGAN `[1]`

Without paired training images, CycleGAN uses two generators ($G: \text{Sketch} \to \text{Painting}$ and $F: \text{Painting} \to \text{Sketch}$). The **cycle-consistency loss** enforces that translating an image to the target domain and back again recovers the original image ($F(G(x)) \approx x$ and $G(F(y)) \approx y$), preserving the underlying structure/content of the input sketch.

#### (b)(i) Tabular Q-Learning Update `[2]`

The Q-learning update rule is:

$$Q(s, a) \leftarrow Q(s, a) + \alpha \left[ r + \gamma \max_{a'} Q(s', a') - Q(s, a) \right]$$

Given $Q(s, a) = 2$, $r = 3$, $\max_{a'} Q(s', a') = 5$, $\alpha = 0.5$, $\gamma = 0.9$:

1. **Target:** $r + \gamma \max_{a'} Q(s', a') = 3 + (0.9)(5) = 3 + 4.5 = 7.5$
2. **TD error:** $7.5 - 2 = 5.5$
3. **Updated Q-value:**
   $$Q(s, a) = 2 + (0.5)(5.5) = 2 + 2.75 = \mathbf{4.75}$$

#### (b)(ii) Exploration–Exploitation Trade-off & $\epsilon$-Greedy Policy `[1]`

- **Trade-off:** The agent must balance **exploitation** (choosing the currently best-known action to maximize immediate reward) against **exploration** (trying lesser-known actions that might lead to better long-term routes).
- **$\epsilon$-greedy policy:** With probability $\epsilon$, the agent selects a **random action** (explore); with probability $1 - \epsilon$, it selects the action with the **highest current Q-value** (exploit).

#### (b)(iii) Orchestrator–Specialist Multi-Agent Pattern `[2]`

- **Pattern:** A central **planner/orchestrator agent** interprets the user's request, decomposes it into sub-tasks, routes each sub-task to the appropriate **specialist agent** (e.g., billing or shipping) equipped with domain-specific tools/prompts, and aggregates their results into a final response.
- **Benefit over a single agent:** **Modularity and specialization**—each specialist has a smaller, focused context and toolset, which reduces prompt complexity, improves accuracy, and makes individual components easier to test, maintain, and scale.
