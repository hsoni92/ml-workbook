# Module 13: Course Recap and Review

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Nine topics in four parts, one part per lesson. Parts A and B recap the course; Parts C and D read it as an
argument.
- **Part A.** The course, week by week · Lesson 1
  - **1.** The shape of the course: five outcomes, one evolutionary path, and the hands-on core
  - **2.** Weeks 1 to 6: training mechanics, convolutional vision, YOLO, sequences and attention
  - **3.** Weeks 7 to 12: vision transformers, the generative half, reinforcement learning and adaptation
- **Part B.** The course, module by module · Lesson 2
  - **4.** Modules 1 to 4: the claims that carry foundations, vision, sequences and transformers
  - **5.** Modules 5 to 7: vision transformers, the generative core, and adaptive AI
- **Part C.** The evolution of architectures · Lesson 3
  - **6.** Structure built in: locality and translation invariance, and sequential order
  - **7.** Structure learned: self-attention, patches, and the matrix that settles the comparison
- **Part D.** The generative landscape · Lesson 4
  - **8.** Compression and regularisation: why an autoencoder cannot sample, and the VAE repair
  - **9.** Competition and reversal: sharpness at the cost of stability, and the diffusion answer

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
Twelve weeks have been taught, each as a self-contained unit, which is the right way to learn them and the wrong
way to remember them. This module puts the course back together.
Parts A and B recap it twice: once week by week, and once module by module, reduced to the claims that would fit
on a revision card. Parts C and D take the four architectures and the four generative families and show that each
one exists to repair a named defect in the one before it. Seen that way the syllabus has a direction, from structure
hand-engineered into a model towards structure learned from data, and that direction outlasts any architecture
along it.

### Learning objectives
By the end of this module, you will be able to:
1. Walk all twelve weeks in order, restating what each one set out to do, the concepts it introduced and the PyTorch laboratory that accompanied it.
2. State, for any of the seven modules, what its territory was and the three or four claims that carry its content.
3. Read convolutional networks, recurrent networks, transformers and vision transformers as four answers to one question about how much structure to build in.
4. Compare the four architectures on inductive bias, compute profile, context scaling and data requirement, and say which wins at which data volume.
5. Trace the generative landscape from autoencoders through VAEs and GANs to diffusion, naming the defect each family repairs and the one it introduces.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | The five course-level outcomes, the path, and the hands-on core | 1 · The course, week by week | LO 1 |
| 2 | Weeks 1 to 6: training mechanics, convolution, YOLO, sequences, attention | 1 · The course, week by week | LO 1 |
| 3 | Weeks 7 to 12: vision transformers, the generative half, RL and adaptation | 1 · The course, week by week | LO 1 |
| 4 | Modules 1 to 4: the claims that carry foundations, vision, sequences, transformers                                                              module | 2 · The course, module by | LO 2 |
| 5 | Modules 5 to 7: vision transformers, the generative core, RL and adaptation                                                                module | 2 · The course, module by | LO 2 |
| 6 | Structure built in: locality and translation invariance, and sequential order                                                                     architectures | 3 · The evolution of | LO 3 |
| 7 | Structure learned: self-attention, patches, and the matrix that settles it                                                                        architectures | 3 · The evolution of | LO 4 |
| 8 | Compression and regularisation: why an autoencoder cannot sample, and the VAE repair | 4 · The generative landscape | LO 5 |
| 9 | Competition and reversal: sharpness at the cost of stability, and the diffusion answer | 4 · The generative landscape | LO 5 |

## The Shape of the Course

### Part A: Lesson 1
*Topic 1 of 9 · Serves learning objective 1*

### Five outcomes span the whole syllabus
Foundations and optimisation: explain core deep learning principles, training pipelines, cost functions and
optimisation techniques. Computer vision execution: implement convolutional architectures from scratch or by
transfer learning, and configure YOLO-based single-shot detection. Sequence and attention modelling: build
recurrent architectures alongside transformer models for language and vision. Generative framework synthesis:
construct and evaluate VAEs, GANs and diffusion models. Advanced adaptive AI and alignment: deep
reinforcement learning agents, parameter-efficient fine-tuning, and multi-agent orchestration.

### The evolutionary path
Every week maps onto one of those five, and the order is not arbitrary. The syllabus begins with foundational
networks, advances to computer vision with convolutional networks and YOLO, moves to sequential modelling with
recurrent networks, and then to transformers and vision transformers. The second half pivots to the generative
frameworks, variational autoencoders, generative adversarial networks and diffusion models, and concludes with
practical reinforcement learning, language model fine-tuning and agent orchestration.
> *THE TWELVE WEEKS, GROUPED BY COURSE-LEVEL OUTCOME*
Outcome                                  Weeks               Territory
Foundations and optimisation             1                   Networks as parameterised functions, backpropagation, loss
landscapes, hyperparameters, GPU acceleration
Computer vision execution                2 and 3             Convolutional building blocks, regularisation, transfer learning,
AlexNet and VGG, YOLO detection, U-Net segmentation
Sequence and attention                   4 to 7              Recurrence and gating, self-attention, transformer archetypes,
modelling                                                    scaling and tokenisation, vision transformers
Generative framework                     8 to 10             Autoencoders and VAEs, adversarial training and its failure
synthesis                                                    modes, diffusion and latent diffusion
Adaptive AI and alignment                11 and 12           Markov decision processes, deep Q-networks, policy gradients,
RLHF, LoRA and QLoRA, RAG and agent orchestration
Read the rail left to right hand-engineered spatial and temporal structure gives way to general attention, and discriminative modelling
gives way to generation and then to action
*Figure 1.1 The whole syllabus on one page, grouped by the outcome each week serves.*

### The hands-on core
Underneath all of it sits a weekly PyTorch engineering laboratory, built in Google Colab and in virtual environments.
Theory was never left standing on its own. The laboratories are listed with their weeks in Topics 2 and 3, and are
worth revisiting, because the detail that stays longest is usually the detail you had to debug.

### How to use this document
Parts A and B recap the course at two levels of compression, built for revision rather than for a first reading. Parts C
and D read the syllabus as an argument, in which each architecture and each generative family exists to repair a
named defect in the one before it. If time is short, the two matrices in Topics 7 and 9 carry more than any other
pages here.

## Weeks 1 to 6
2 Weeks 1 to 6
*Topic 2 of 9 · Serves Learning Objective 1*

### Weeks 1 to 3, the mechanics and the eye
Week 1 established why deep networks are large parameterised functions, the forward and backward pipeline,
gradient descent, vanishing gradients, hyperparameter tuning, loss metrics and GPU acceleration. Week 2 moved
to images: spatial hierarchy and translation invariance, convolutional layers and pooling, dropout and batch
normalisation, the confusion matrix, and transfer learning. Week 3 deepened it with AlexNet, VGG, YOLO and U-
Net.

### Week 4, sequences
Variable-length patterns require recurrent architectures with weight sharing, and hidden state dynamics were traced
through unrolled computational graphs. The vanishing and exploding gradient problem pinpointed the limits of
backpropagation through time, which the gated architectures answer: LSTM cell states with forget, input and output
gates, and the more parameter-efficient GRU. Bidirectional processing and sequence to sequence models closed
the week, exposing the encoder-decoder bottleneck that made attention necessary. The laboratory built an LSTM for
text generation or sentiment classification.
> *WEEKS 1 TO 6: WHAT EACH WEEK ADDED, AND THE LABORATORY THAT WENT WITH IT*
Week           What it added                                                  Laboratory
1              Backpropagation, loss landscapes, hyperparameters,             Standalone network, custom training loop and cost
GPU acceleration                                               functions, optimiser comparison
2              Convolution, pooling, dropout and batch norm,                  Scratch CNN on CIFAR-10, then the same task with
transfer learning                                              a pretrained backbone
3              AlexNet, VGG, YOLO grid regression, U-Net                      AlexNet and VGG from scratch; real-time detection
segmentation                                                   with Ultralytics YOLO
4              Recurrence, backpropagation through time, LSTM                 LSTM for autoregressive text generation or
and GRU gating                                                 sentiment classification
5              Self-attention, multi-head projection, positional              Self-attention and multi-head blocks written from
encodings                                                      scratch in tensors
6              Encoder-only and decoder-only archetypes, scaling,             DistilBERT fine-tuned for downstream classification
tokenisation, decoding                                         with Hugging Face
Note the hinge at Week 5 everything before it builds structure into the architecture; everything after it takes structure out and relies on
data to supply it instead
*Figure 2.1 The first half of the course, with each week's laboratory beside it.*

### Week 5, attention
Removing recurrence allows complete training parallelisation. Scaled dot-product self-attention maps query, key
and value matrices; multi-head attention projects into several subspaces at once; sinusoidal positional encodings
put back the order that parallelism destroys. The encoder block was examined for layer normalisation and residual
connections, the decoder block for causal masking and cross-attention.

### Week 6, transformer archetypes
Encoder-only, decoder-only and full encoder-decoder designs were compared. BERT illustrated masked language
modelling for bidirectional embeddings; GPT illustrated causal masking and autoregressive prediction. Scaling laws
and emergent capabilities, tokenisation by byte-pair encoding, WordPiece and SentencePiece, and decoding by
greedy, beam, top-k and nucleus sampling completed the week, with DistilBERT fine-tuned in the lab.

## Weeks 7 to 12
3        Weeks 7 to 12
*Topic 3 of 9 · Serves Learning Objective 1*

### Week 7, closing the loop between vision and language
Patch-based tokenisation unrolls an image into localised patch embeddings, with a classification token and
positional embeddings, and global self-attention then computes dependencies across the whole canvas without
convolution. The week contrasted the spatial biases of convolutional networks with the relationships a vision
transformer must learn, and covered the efficiency variants DeiT and Swin.

### Weeks 8 to 10, the generative half
Week 8 separated generative from discriminative modelling, covered autoencoders and their variants, then
variational autoencoders with the reparameterisation trick and the evidence lower bound. Week 9 covered
adversarial training: the minimax objective, mode collapse, Wasserstein GANs, DCGANs, conditional GANs,
CycleGANs and InfoGANs. Week 10 covered diffusion: the forward chain, the reverse network, DDPMs, latent
diffusion and the conditioning mechanisms.
> *WEEKS 7 TO 12: WHAT EACH WEEK ADDED, AND THE LABORATORY THAT WENT WITH IT*
Week          What it added                                                Laboratory
7             Patch tokenisation, discarded spatial bias, data scale,      Patch embedding layer built, pretrained model fine-
DeiT and Swin                                                tuned with timm
8             Autoencoders and their variants, VAEs,                       Complete VAE on MNIST, latent space walked by
reparameterisation, the ELBO                                 interpolation
9             The minimax game, mode collapse, Wasserstein,                Full DCGAN synthesising faces or digits from latent
DCGAN, cGAN, CycleGAN, InfoGAN                               noise
10            Forward and reverse diffusion, DDPM, latent                  Working DDPM script with the Hugging Face
diffusion, guidance and ControlNet                           diffusers library
11            MDPs, Bellman, deep Q-networks, policy gradients,            Deep Q-network agent trained in the Gymnasium
actor-critic, RLHF                                           CartPole environment
12            Full fine-tuning against PEFT, LoRA and QLoRA,               LoRA fine-tune with Hugging Face PEFT, then a
RAG, agents, orchestration                                   working tool-calling agent
The second hinge is at Week 11 everything before it describes or generates data; everything after it acts in a world and is judged by
consequence
*Figure 3.1 The second half of the course, with each week's laboratory beside it.*

### Weeks 11 and 12, from describing to acting
Week 11 changed the question. The agent and environment cycle, Markov decision processes, the Bellman
equation, deep Q-networks with replay and target networks, policy gradients, actor-critic methods and RLHF. Week
12 applied everything to large language models: full fine-tuning against PEFT, LoRA and QLoRA, prompt and prefix
tuning, retrieval-augmented generation, agent patterns, and agentic RAG with orchestration.

### Four points that hold the course together
Foundational optimisation: stability rests on loss landscapes, hyperparameters and gradient degradation. From
local primitives to global attention: design moves to parallelised self-attention over text and tokenised images
alike. Generative evolution: from probabilistic mapping, through unstable adversarial setups, to iterative noise
reversal. Adaptive AI: past text prediction to decision making and orchestration.

## Modules 1 to 4

### Part B: Lesson 2
*Topic 4 of 9 · Serves learning objective 2*

### Module 1, week 1: the foundation
Three claims carry it. Deep networks act as large, high-dimensional parameterised functions, optimised iteratively
through backpropagation; that single sentence is the working definition used for the rest of the course. Training
success depends on balancing learning rates, batch sizes and epochs in order to navigate complex loss landscapes
and mitigate vanishing gradients. And throughput depends on aligning the right cost function with hardware-level
GPU acceleration. Two of the three are practical rather than theoretical, which is characteristic of the whole course.

### Module 2, weeks 2 and 3: images
Convolutional networks process visual data by exploiting translation invariance, localised filter kernels and spatial
downsampling hierarchies; the architecture encodes its assumptions about images before any training
happens. The progression from AlexNet to the stacked three by three filters of VGG showed that uniform depth
improves feature quality. And real-time detection shifted from slow multi-stage proposals to the unified grid
regression of YOLO, which optimises bounding boxes and confidence scores simultaneously.
> *MODULES 1 TO 4, EACH REDUCED TO ONE CARD*
Module                      Weeks                The claim that carries it
1 Foundations               1                    A network is a large parameterised function optimised by backpropagation,
and most of the difficulty is in navigating the loss landscape
2 Convolutional             2 and 3              The architecture encodes its assumptions about images before any training
vision                                           happens, which is both its strength and its ceiling
3 Sequences                 4                    The same weights at every step are what allow variable length; gating repairs
gradient decay, and the bottleneck is what attention removed
4 Transformers              5 and 6              What buys parallelism also destroys order, so positional information has to be
put back by hand
The test for this part given only a module name, the territory and the claims should be reconstructable without notes. If a claim does not
come back, go to the week it belongs to in Part A
*Figure 4.1 The first four modules as revision cards, one claim each.*

### Module 3, week 4: sequences
Variable-length patterns require recurrent architectures that use weight sharing to pass a hidden state across time
steps; the same parameters at every step are what make variable length possible at all. Standard backpropagation
through time fails over long sequences because of gradient degradation, which is what the gating cells of LSTM and
GRU were designed to resolve. And encoder-decoder frameworks support translation but introduce a bottleneck on
long inputs, which is precisely what attention was introduced to remove.

### Module 4, weeks 5 and 6: transformers
Four claims. Replacing recurrence with scaled dot-product self-attention maps query, key and value matrices
simultaneously, enabling fully parallelised training. Because tokens are processed simultaneously, the mechanism
that buys parallelism also destroys order, so positional encodings must be injected. Transformers specialise into
encoder-only, decoder-only and encoder-decoder archetypes. And subword tokenisation combined with massive
scaling triggers emergent capabilities.

## Modules 5 to 7

### 5 Modules 5 to 7
*Topic 5 of 9 · Serves Learning Objective 2*

### Module 5, week 7: bridging the domains
Three claims. Images can be processed as language sequences by flattening the canvas into structured, localised
patch embeddings: a picture becomes a sentence of patches. Vision transformers bypass the native
convolutional inductive biases, relying instead on global self-attention to compute spatial relationships across the
whole image. And pure vision transformers require extensive pretraining data and aggressive augmentation, which
is what led to hierarchical designs such as Swin that reintroduce a measure of locality in order to regain data
efficiency.

### Module 6, weeks 8 to 10: the generative core
Four claims. Variational autoencoders convert deterministic bottlenecks into continuous probabilistic latent spaces,
using the reparameterisation trick and the evidence lower bound. Generative adversarial networks frame synthesis
as a competitive minimax game, and require structural adjustments such as Wasserstein distances to prevent mode
collapse. Denoising diffusion probabilistic models establish state of the art stability by learning to reverse, step by
step, a forward chain that injects Gaussian noise. And latent diffusion improves efficiency by moving that process
out of pixel space into compact latents.
> *MODULES 5 TO 7, EACH REDUCED TO ONE CARD*
Module                    Weeks                The claim that carries it
5 Vision                  7                    An image becomes a sentence of patches, and the engine built for text
transformers                                   accepts it unchanged at the price of data hunger
6 The generative          8 to 10              Each family repairs the defect of the one before it: cannot sample, then blurry,
core                                           then unstable, then slow
7 Adaptive AI             11 and 12            The question changes from describing data to acting in a world, and
adaptation becomes cheaper than retraining
Seven modules, one line structure hand-engineered into the architecture is progressively replaced by structure learned from data. Every
module above is a step along it, including the ones that look unrelated
*Figure 5.1 The last three modules as revision cards, closing the single line the course traces.*

### Module 7, weeks 11 and 12: acting and adapting
Four claims. Reinforcement learning optimises action sequences within Markov decision processes, using deep
approximations such as DQN or policy gradient methods such as PPO to maximise long-term reward. Generative
models achieve preference alignment through RLHF. Low-rank adaptation and its quantised variant QLoRA cut
memory overhead by injecting compact matrices into frozen attention weights. And enterprise application requires
moving past static text prediction to dynamic knowledge grounding through RAG and automated multi-agent
planning.

### One story, read end to end
Read as a sequence, the takeaways tell a single story: structure that was once hand-engineered into the
architecture is progressively replaced by structure learned from data, given enough data and enough
compute. Modules 2 and 3 build structure in. Module 4 takes it out and has to restore order by hand. Module 5
proves the engine transfers between modalities. Module 6 runs the same move through the generative half, and
Module 7 carries it into systems that act.

## Structure Built in

### Part C: Lesson 3
*Topic 6 of 9 · Serves learning objective 3*

### Two assumptions, hardcoded
Convolutional networks were designed for fixed-grid tensors, and they hardcode two human-engineered
assumptions. Locality: adjacent pixels share high semantic relevance. Translation invariance: a learned feature
such as an edge keeps its meaning wherever it appears. The engine follows: parameter-sharing filter kernels slide
across the input and compute feature maps at progressively more abstract depths.

### What that buys, and what it costs
It buys a hierarchical progression, early layers extracting edges and deeper layers stacking them into object parts,
and it buys high sample efficiency on small and medium datasets, precisely because the rigid constraints prevent
the model from learning invalid pixel combinations at all. It costs reach: receptive fields expand only linearly with
depth, so relating distant parts of an image means stacking many layers, with steep overhead and still no natural
way to capture long-range context.
> *THE TWO HIGH-BIAS ARCHITECTURES, SIDE BY SIDE*
Attribute                    Convolutional networks                                Recurrent networks
Data type                    Fixed-grid multi-dimensional tensors                  Elastic, variable-length one-dimensional
sequences
Hardcoded                    Locality, and translation invariance of a             Sequential order, carried in an evolving hidden
assumption                   learned feature                                       state
Shared parameters            One kernel visits every spatial position              The same two matrices are applied at every
time step
What it buys                 High sample efficiency on small and                   Variable-length input from a fixed-size network
medium datasets
What it costs                Receptive fields grow only linearly with              Gradient decay, which gating repaired, and a
depth, so long-range context is awkward               sequential dependency, which it could not
The decisive limit is the second one gating fixed the gradients. Nothing fixes a loop that cannot be run in parallel, and that is the
problem the next topic begins with
*Figure 6.1 Convolution and recurrence as two forms of the same move: assumptions built in rather than learned.*

### Recurrence, the temporal analogue
The data type changes from fixed grids to elastic, variable-length sequences. The engine abandons spatial patches
for a continuous hidden state acting as temporal working memory, blending each incoming token with the history of
all previous steps. The same two matrices are reused at every step, which is the sequential analogue of weight
sharing and what allows any sequence length.

### Two limits, and only one of them is fixable
The first is gradient decay: backpropagation through time decays or explodes over long sequences. Gated variants
answered it, with LSTM cell states and GRU pathways carrying information across longer timelines. The second
cannot be fixed by gating, because it is a hardware bottleneck: step t cannot run until t minus one has completed,
so no parallel GPU cluster can process the array at once. That second problem is what the transformer was
invented to solve.

## Structure Learned

### 7      Structure Learned
*Topic 7 of 9 · Serves Learning Objective 4*

### One engine, no assumptions
The transformer eliminates spatial convolution and temporal recurrence completely, substituting a single non-
sequential engine: scaled dot-product self-attention. Every token is mapped to every other token simultaneously
across the whole array, which enables complete training parallelisation and allows models to scale to billions of
parameters. The inputs are projected into query, key and value spaces, and the attention distribution is the softmax
of Q times K transpose divided by the square root of d k, multiplied by V. That division is what keeps the softmax
well conditioned as dimensionality grows.

### Three refinements, one of them a bill
Multi-head attention projects into several subspaces so the network can resolve a long-range pronoun reference
while tracking a subject-verb link at the same time. Positional encodings are needed because pure self-attention
treats its input as an unordered bag of tokens, so order has to be injected into the embeddings. And the bill:
computing global all-to-all interactions scales quadratically with sequence length, which is the central engineering
problem of modern long-context models.
> *FOUR ARCHITECTURES AGAINST FIVE ATTRIBUTES*
Attribute               CNN                          RNN                         Transformer                   Vision transformer
Operational             Weight-sharing local         Hidden state feedback       Scaled dot-product            Patch tokenisation
engine                  kernels                      loops                       self-attention                plus self-attention
Native inductive        High: locality,              High: recurrence,           None: tokens map              Low: spatial
bias                    translation invariance       sequential order            permutation-                  configuration learned
invariantly                   from data
Compute profile         Parallel across local        Strictly sequential         Massively parallel,           Massively parallel,
regions                      loops                       global                        over patches
Context scaling         Weak                         Moderate                    Excellent                     Excellent
Data                    Efficient on small and       Efficient on short          Large pretraining sets        Extremely data-
requirement             medium sets                  ordered sequences                                         hungry
This is the single most useful page in Part C read any row across and the trend is visible; read the last row and the qualification on it is
visible too
*Figure 7.1 The comparison matrix that settles the architecture question, and the page to revise from.*

### Vision transformers close the circle
The same engine is turned back on images. Convolutional kernels are discarded entirely and the image is sliced
into a grid of non-overlapping patches, each flattened, projected into a vector, given a classification token and one-
dimensional positional encodings. The patch size P is the single knob, because the sequence length N is H times W
divided by P squared: spatial detail trades directly against sequence length. Having discarded locality and
translation invariance, the architecture must learn spatial structure entirely from data.

### The trend, and the two qualifications on it
The structural transition from convolutional networks to recurrent networks to transformers to vision transformers is
a move away from rigid human-engineered biases towards generic, flexible, highly parallelisable attention that
scales when supplied with data. Two qualifications matter. It depends on data volume, so on small datasets the
older, more constrained designs still win. And it depends on hardware, because the parallelism of attention is only
an advantage on machines built to exploit it. The driver was never elegance.

## Compression and Regularisation

### Part D: Lesson 4
*Topic 8 of 9 · Serves learning objective 5*

### The autoencoder, and why it is well behaved
A classical autoencoder is a deterministic, self-supervised dimensionality reduction network: an encoder
compresses the input into a lower-dimensional vector, and a decoder maps it back. The latent bottleneck is the
mechanism, forcing data through a restricted middle layer that strips high-frequency noise and retains the significant
statistical features. Both sets of parameters are updated by minimising a plain reconstruction loss, mean squared
error or binary cross-entropy. Everything about that objective is stable and well behaved.

### Which is exactly why it is not a generator
Classical autoencoders fail as generative models because their latent space is unregularised. The encoder maps
each example to an isolated coordinate, leaving vast regions where the distribution is undefined, and sampling from
those gaps yields meaningless output. The denoising, sparse and contractive variants each regularise the
bottleneck differently, but none repairs this defect.
> *THE FIRST TWO FAMILIES, AND THE DEFECT EACH ONE LEAVES BEHIND*
Family                     What it does                                      The defect it leaves
Autoencoder                Deterministic bottleneck compression,             The latent space is unregularised, so sampling
trained on a plain reconstruction loss            lands in undefined gaps. It compresses; it cannot
generate
Denoising, sparse,         Regularise the bottleneck through                 Better representations, but the coordinate gaps
contractive                corruption, activation penalties or a             remain, so none of them makes the model a
Jacobian term                                     generator
Variational                A probabilistic bottleneck,                       Pixel-wise loss averages over the possibilities, so
autoencoder                reparameterised sampling, and a KL                samples are smooth where they should be sharp
penalty towards a Gaussian prior
The pattern starts here each row repairs the defect of the row above and introduces exactly one of its own. The next topic continues the
same table
*Figure 8.1 The first half of the generative sequence, read by the defect each family leaves behind.*

### The variational autoencoder, in three changes
The probabilistic shift turns the deterministic bottleneck into a continuous regularised distribution, so any point can
be sampled. Distribution parameterisation is how: the encoder emits a mean and a log-variance rather than a
fixed vector. And the reparameterisation trick solves the technical problem that follows, because random sampling
inside the graph is non-differentiable; the stochasticity is isolated into an external noise vector epsilon and z is
computed as mu plus sigma times epsilon, so gradients flow through mu and sigma as normal.

### What it gains, and the defect it introduces
The objective maximises the evidence lower bound, balancing reconstruction accuracy against a Kullback-Leibler
penalty that pulls the latent space towards a standard Gaussian. Because the space is regularised, smooth
interpolation and disentangled representation learning become possible, which is useful in anomaly detection and
molecular design. The failure mode is the price: a pixel-wise reconstruction loss averages the possible variations to
find a mathematical midpoint, so outputs blur and lose high-frequency detail. That blur is what the adversarial
approach was built to remove.

## Competition and Reversal

### 9       Competition and Reversal
*Topic 9 of 9 · Serves Learning Objective 5*

### The adversarial game
Generative adversarial networks abandon encoder pipelines and explicit densities entirely, framing generation as a
zero-sum game. The generator maps noise into synthetic data; the discriminator decides whether an input is real
or generated, and its judgement is the gradient that trains the generator. The objective is the minimax expression
over classifying real data correctly and rejecting generated data.

### Sharpness, and the instability that comes with it
Nothing averages, so detail returns. What arrives instead is a loop that fails often: vanishing gradients when the
discriminator becomes too strong too quickly, and mode collapse, where the generator produces a narrow set of
near-identical outputs and ignores the diversity of the distribution. Wasserstein GANs replace the divergence metric
with the Earth Mover distance and gradient penalties; DCGANs add spatial convolutions; conditional GANs add
class labels. All of them mitigate rather than cure, and the absence of an explicit latent density mapping makes the
family hard to scale reliably.
> *ALL FOUR FAMILIES, ON THE ATTRIBUTES THAT SEPARATE THEM*
Attribute               Autoencoder                 VAE                          GAN                          Diffusion
Paradigm                Deterministic               Probabilistic explicit       Implicit adversarial         Iterative denoising of
bottleneck                  density mapping              zero-sum game                a noise chain
compression
Latent space            Unregularised, with         Smooth continuous            No encoder mapping;          Raw pixel space or a
wide coordinate gaps        Gaussian, via the KL         driven by the prior          compressed latent
term
Training                Highly stable               Highly stable,               Highly unstable, mode        Very stable, a simple
stability                                           bounded by the ELBO          collapse and gradient        predictive noise loss
failure
Sample quality          Poor: blurred or            Low to moderate:             High fidelity, but short     Excellent detail,
distorted                   oversmoothed                 on variety                   realism and diversity
Inference               Fast, single pass           Fast, single pass            Fast, single pass            Slow: hundreds of
sequential passes
Read the last two rows together quality and stability run one way, sampling speed the other. That inversion is the trade-off the whole
generative half of the course comes down to
*Figure 9.1 The generative comparison matrix, and the second page worth keeping from this module.*

### Diffusion, generation as inversion
Diffusion replaces both the game and the direct bottleneck map with a two-stage process. The forward process is
a non-learned Markov chain that destroys structure by injecting small increments of Gaussian noise on a predefined
schedule until the input is pure noise. The reverse process is where the learning happens: a network, typically a U-
Net, is trained to predict the noise increment added at each forward step and works backward to clean the array.
The training loss is a plain mean squared error between the true injected noise and the predicted noise.

### Stability, and the bill that replaces it
Diffusion produces state of the art quality and stability, outperforming adversarial networks on most vision
benchmarks. The cost is inference: hundreds of sequential evaluations, slow next to a single-pass generator. Latent
diffusion runs the process inside a pretrained autoencoder latent space, lowering the cost of each step without
removing the steps. Sampling cost is the open defect.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
COURSE RECAP AND REVIEW
Structure hand-engineered into the architecture gives way to structure learned from data

### Part A: The Course, Week By Week · Lesson 1
TOPIC 1 TOPIC 2 TOPIC 3
The shape of the course                      Weeks 1 to 6                                  Weeks 7 to 12
five outcomes, and every week maps           mechanics, convolution, YOLO,                 patches, the generative half, RL and
onto one                                     recurrence, attention                         adaptation
a weekly PyTorch laboratory under            the hinge is Week 5: structure starts         the second hinge is Week 11:
all of it                                    coming out                                    describing becomes acting

### Part B: The Course, Module By Module · Lesson 2
> *TOPIC 4                                                              TOPIC 5*
Modules 1 to 4 Modules 5 to 7
a network is a parameterised function; vision builds                 an image becomes a sentence of patches
assumptions in                                                       each generative family repairs the one before it; then
weight sharing buys variable length; parallelism costs               acting
order

### Part C: The Evolution of Architectures · Lesson 3
> *TOPIC 6                                                              TOPIC 7*
Structure built in                                                   Structure learned
CNN hardcodes locality and translation invariance                    attention maps every token to every other, at quadratic
RNN hardcodes order; its fatal limit is not parallelisable           cost
ViT turns the same engine on patches, and is data-hungry

### Part D: The Generative Landscape · Lesson 4
> *TOPIC 8                                                              TOPIC 9*
Compression and regularisation                                       Competition and reversal
AE is stable, and therefore cannot sample                            GAN removes the blur and becomes unstable
VAE regularises the space and gets blur                              diffusion removes the instability and becomes slow
> *THREE THREADS THAT RUN THROUGH THE COURSE*
Bias traded for data                          Hardware drove the design                     Each step repairs the last
Every architecture here chooses               The transformer exists because                Ask of any new model which
how much to assume. Assume                    recurrence cannot be parallelised,            named defect it fixes and which
more and win on small data;                   not because attention is a more               one it introduces. That habit
assume less and win at scale.                 elegant idea.                                 outlives the syllabus.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Inductive bias | The assumptions an architecture makes before it sees data. High in convolutional and recurrent networks, absent in transformers, learned from data in vision transformers | 6, 7 |
| Locality · translation | The two assumptions a convolutional network hardcodes: adjacent pixels are invariance                    semantically related, and a learned feature keeps its meaning wherever it appears | 6 |
| Weight sharing | One kernel visiting every spatial position, or the same two matrices applied at every time step. It is what lets a fixed-size network accept variable-size input | 6 |
| The sequential dependency | Time step t cannot run until t minus one has finished, so a recurrent network cannot use a parallel GPU. Gating fixed gradient decay; nothing fixes this, which is why the transformer exists | 6 |
| Scaled dot-product self- | The softmax of Q times K transpose over the square root of d k, multiplied by V. attention                     Every token maps to every other at once, which is what buys full training parallelisation | 7 |
| Positional encoding | Order information injected into the embeddings, because self-attention treats its input as an unordered bag of tokens. The mechanism that buys parallelism destroys order | 7 |
| Quadratic attention cost | Computing all-to-all interactions scales with the square of sequence length. It is the central engineering problem of long-context models | 7 |
| Patch tokenisation | An image cut into non-overlapping patches, each flattened and projected into a vector. The patch size P sets the sequence length, trading spatial detail against length | 7 |
| Latent bottleneck | The restricted middle layer of an autoencoder. It strips high-frequency noise and keeps the significant features, and it is well behaved precisely because it is deterministic | 8 |
| Reparameterisation trick | Moving the random draw outside the computational graph, computing z as mu plus sigma times epsilon, so gradients flow through mu and sigma while the sampling stays stochastic | 8 |
| Evidence lower bound | The VAE objective, balancing reconstruction accuracy against a Kullback-Leibler penalty that pulls the latent space towards a standard Gaussian prior | 8 |
| Mode collapse | A generator producing a narrow set of near-identical outputs and ignoring the diversity of the distribution. Wasserstein distances and gradient penalties mitigate rather than cure it | 9 |
| Forward and reverse process | A non-learned Markov chain injects Gaussian noise on a schedule; a network is trained to predict the noise added at each step and works backward. The loss is a plain mean squared error | 9 |
| Latent diffusion | Running the denoising process inside the latent space of a pretrained autoencoder rather than in pixel space. It lowers the cost of each step without removing the steps | 9 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Name the five course-level outcomes without looking.
> Foundations and optimisation, computer vision execution, sequence and attention modelling, generative
> framework synthesis, and advanced adaptive AI and alignment. Every week of the course maps onto exactly one of
> them. Topic 1
**Q2.** Two weeks are hinges in the syllabus. Which, and what turns at each?
> Week 5, where structure starts coming out of the architecture and attention takes over from built-in assumptions. And
> Week 11, where the question changes from describing or generating data to acting in a world and being judged by
> consequence. Topic 2, 3
**Q3.** What single sentence is the working definition of a neural network used all course?
> A deep network is a large, high-dimensional parameterised function, optimised iteratively through backpropagation.
> Everything from Week 2 onwards is a decision about how to constrain that function before training starts. Topic 4
**Q4.** Why is it said that what buys parallelism also destroys order?
> Removing recurrence lets every token be processed simultaneously, which is the whole gain. But a set of tokens
> processed at once carries no sequence, so positional encodings have to be injected to put the order back by hand.
> Topic 4, 7
**Q5.** A recurrent network's fatal limit is often said to be gradient decay. Why is that wrong?
> Gradient decay was repaired by gating, through LSTM cell states and GRU pathways. The limit that could not be repaired
> is the sequential dependency: step t waits for step t minus one, so no GPU can parallelise the loop. That is what the
> transformer was invented to solve. Topic 6
**Q6.** Convolutional networks are more sample efficient than vision transformers. Why?
> Because their rigid constraints, locality and translation invariance, prevent the model from learning invalid pixel
> combinations in the first place. A vision transformer has no such assumptions and must learn spatial structure from
> data, which takes a great deal of it. Topic 6, 7
**Q7.** What is the single knob in a vision transformer, and what does it trade?
> The patch size P. Sequence length N equals H times W divided by P squared, so a smaller patch buys spatial detail and
> costs sequence length, which costs quadratically in attention. Topic 7
**Q8.** A classical autoencoder is stable and well behaved. Why is that exactly why it cannot generate?
> Its latent space is unregularised, because nothing in a plain reconstruction loss constrains where examples land. Each
> one maps to an isolated coordinate, leaving gaps where the distribution is undefined, and sampling from a gap gives
> meaningless output. Topic 8
**Q9.** Why do VAEs blur?
> Because a pixel-wise reconstruction loss averages over the plausible variations to find a midpoint, and the midpoint of
> many sharp possibilities is a smooth image. Topic 8
**Q10.** State the four generative families in the order of the argument, with the defect each repairs.
> Autoencoder: compresses but cannot sample. VAE: repairs that by regularising the space, and blurs. GAN: repairs the
> blur with a minimax game, and becomes unstable. Diffusion: repairs the instability by inverting a noise chain, and
> becomes slow. Topic 8, 9
