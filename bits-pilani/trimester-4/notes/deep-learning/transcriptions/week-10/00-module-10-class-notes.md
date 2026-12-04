# Module 10: Diffusion Models

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Seven topics in three parts, following the module's four lessons. Each part assumes the one before it.
- **Part A.** Destroying the data on purpose · Lesson 1
  - **1.** Introduction to diffusion models: destroy slowly, then learn to rebuild
  - **2.** Forward diffusion process: the chain, the schedule and the shortcut
- **Part B.** Learning to undo it · Lesson 2
  - **3.** Reverse diffusion process: an intractable step, and the approximation that rescues it
  - **4.** DDPM: the simplified objective, the U-Net backbone and the sampling loop
- **Part C.** Cost, control and comparison · Lessons 3 and 4
  - **5.** Latent diffusion models: moving the expensive loop somewhere cheaper
  - **6.** ControlNet and guided diffusion: three generations of steering
  - **7.** Comparison and applications: three families, three sets of trade-offs

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
The previous module set two networks against each other and spent two lessons on the instability that followed.
This module takes a route with no adversary at all. A diffusion model destroys its own training data, adding a little
Gaussian noise at a time until an image is indistinguishable from static, and then learns to undo one step of that
corruption.
The move that makes it work is deciding the destruction in advance. Because the forward process is fixed rather
than learned, it can be written down in closed form, which means every corrupted sample arrives paired with the
noise that produced it. The hardest problem in generative modelling, where to find a supervision signal, is solved
by vandalising the data deliberately. What remains is one network, one mean squared error, and no equilibrium to
balance. The price is paid at sampling time, roughly a thousand steps where a GAN needs one, and the second half
of the module is largely about buying that cost down and learning to steer what comes out.

### Learning objectives
By the end of this module, you will be able to:
1. Trace the forward diffusion process as a fixed Markov chain, and say what the variance schedule beta t governs across T timesteps.
2. Use the closed-form shortcut to sample any noisy timestep directly from x zero, and explain why sequential computation would be unaffordable.
3. Explain why the true reverse step is intractable, and what the Gaussian approximation buys when the forward steps are kept small.
4. Set out the DDPM training objective and the role of the U-Net and its timestep embedding in iterative denoising.
5. Choose between pixel-space and latent diffusion, and between classifier, classifier-free and ControlNet conditioning, by what each one costs.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Both halves of the idea, the beta schedule, and why the field left GANs                                                                   purpose | 1 · Destroying the data on | LO 1 |
| 2 | The Markov chain, the transition kernel, and the closed-form shortcut                                                               purpose | 1 · Destroying the data on | LO 2 |
| 3 | Intractability, the Gaussian approximation, and predicting noise instead of data | 2 · Learning to undo it | LO 3 |
| 4 | The simplified objective, the U-Net backbone, training and sampling loops | 2 · Learning to undo it | LO 4 |
| 5 | The pixel-space bottleneck, the two stage split, and cross-attention | 3 · Cost and control | LO 5 |
| 6 | Classifier guidance, classifier-free guidance, and ControlNet | 3 · Cost and control | LO 5 |
| 7 | VAEs, GANs and diffusion compared, and where all three now work | 4 · Comparison | LO 5 |

## Introduction to Diffusion Models

### Part A: Lesson 1
*Topic 1 of 7 · Serves learning objective 1*

### The forward process destroys structure
Inspired by non-equilibrium statistical physics, the forward process takes a clean data point x zero and incrementally
corrupts it, injecting a small amount of Gaussian noise at each of T timesteps. The trajectory runs smoothly from
high-fidelity data to completely unstructured noise, like a drop of ink diffusing into water. Nobody has to learn this
process; it is fixed, mathematically tractable and reversible, because we know exactly what noise was added at
every step.

### The reverse process rebuilds it
This is where the machine learning happens. A U-Net is trained to look at a noisy image x t together with the
timestep t, and estimate the noise component that was added. Subtract that estimate and you take one step back
towards a cleaner image. Iterating the denoising operation across all T steps sculpts a coherent image out of
probabilistic chaos, guided by learned score functions that track the data manifold.
> *TWO PROCESSES, AND WHAT EACH ONE IS RESPONSIBLE FOR*
Question                     Forward process                                    Reverse process
Learned?                     No. Fixed in advance, no parameters at all         Yes. A U-Net trained to predict the injected
noise
What it does                 Adds Gaussian noise over T steps until             Predicts the noise at each step and subtracts it
structure is gone
Starts from                  A real data point x zero                           Pure Gaussian noise x T, with no structure
Why it matters               Being fixed makes it tractable, and                It is the generative half, and the only part that is
tractable makes it a label source                  trained
The whole method in one sentence break the data in a way you wrote down in advance, and every broken sample arrives labelled with
the noise that broke it, which turns generation into supervised regression
*Figure 1.1 The two halves of the diffusion framework set against each other, with the reason the split is the method rather than an*
implementation detail.

### Three pieces of mathematics
First, the beta schedule. Beta t controls how much noise is added at each step, with linear or cosine schedules the
common choices. Second, the reparameterisation trick: rather than adding noise T times in sequence, x t equals
root alpha bar t times x zero plus root one minus alpha bar t times epsilon, which gives any noisy version in one
shot and is what makes training cheap. Third, the training objective, the expected squared difference between the
true noise epsilon and the prediction epsilon theta. No discriminator, no game, just a regression on noise.

### Why the field moved here from GANs
Four reasons. Training stability: there is no adversarial game, which eliminates mode collapse and discriminator
instability entirely. Explicit likelihood: diffusion provides tractable density estimation where GANs are likelihood-
free and harder to evaluate. Superior quality: higher sample diversity and perceptual fidelity on complex, high-
resolution datasets. And an elegant objective: a simple score-based denoising loss in place of a minimax game.
Everything Module 9 spent two lessons managing simply does not arise, because there is one network solving a
plain regression.

## Forward Diffusion Process

### 2      Forward Diffusion Process
*Topic 2 of 7 · Serves Learning Objective 2*

### A fixed, non-learned Markov chain
The input is a real data point x zero drawn from an empirical distribution q of x zero. The process is a fixed Markov
chain that incrementally corrupts structure over T steps. The output is a sequence x one through x T, where x T
approximates isotropic Gaussian noise with zero mean and identity covariance. No weights are involved
anywhere in this half.

### The transition kernel and the schedule
Each transition is a Gaussian: q of x t given x t minus one has mean root one minus beta t times x t minus one, and
variance beta t times the identity. In words, the mean shrinks the signal while the variance injects noise. The
variance schedule keeps beta t small, running from one ten-thousandth up to two hundredths and increasing over
one thousand steps, which ensures gradual, stable destruction. The Markov property means each state depends
only on the one before it, which keeps the chain tractable and memory-efficient.
> *THREE PROPERTIES THE REVERSE PROCESS GETS TO LEAN ON*
Property                            What it says                                   Why it matters downstream
Fixed and non-learned               No parameters, no optimisation,                Nothing can go wrong with it, and it can be
decided before training begins                 written in closed form
Tractable to sample                 x t is drawn straight from x zero using        Training at any timestep costs one operation
alpha bar t                                    rather than t of them
Known end state                     After T steps the distribution of x T is       Sampling has somewhere to start, and that
approximately a standard Gaussian              prior needs no learning
Markov                              Each state depends only on the state           No history to carry, so the chain stays
before it                                      memory-efficient
The schedule in numbers beta t runs from 0.0001 to 0.02 across roughly one thousand steps. Keeping each step small is what later
licenses the Gaussian approximation on the way back
*Figure 1.2 The forward chain's four properties, each paired with the thing it makes possible later in the module.*

### The closed-form shortcut
Training at timestep five hundred would, under a naive reading, mean sequentially computing steps one through
four hundred and ninety-nine first. Across millions of images that is unviable. The shortcut removes it: x t equals
root alpha bar t times x zero plus root one minus alpha bar t times epsilon, where epsilon is standard
Gaussian noise and alpha bar t is the cumulative product of the alphas, the signal retention factor. Any timestep can
now be sampled directly from x zero in a single operation.

### Watching the signal vanish
As t advances towards T, the coefficient on the original signal, root alpha bar t, decays towards zero, so the
contribution of x zero systematically vanishes. Meanwhile the noise coefficient grows towards one, and the output
converges to a standard Gaussian regardless of what the original data was. This controlled destruction is not
wasted work: it manufactures supervised pairs of a noisy sample and the noise that produced it, and those pairs
are exactly what train the reverse network.

## Reverse Diffusion Process

### Part B: Lesson 2
*Topic 3 of 7 · Serves learning objective 3*

### Why the exact reverse is impossible
To calculate the true reverse step q of x t minus one given x t exactly, you would need to know the distribution of the
entire underlying dataset. For real-world images that is completely intractable. This is not a computational
inconvenience that better hardware removes; it is a property of the problem.

### The approximation that makes it work
Here is the result the method rests on. If the noise added at each individual step is small enough, the true
reverse transition can be approximated by a simple Gaussian. That approximation is what makes neural
network parameterisation possible at all, and it is the mathematical heart of diffusion models. It also explains why
the beta schedule from Topic 2 keeps each step so small: the approximation is only safe when the steps are tiny.
> *TWO WAYS TO PARAMETERISE THE SAME PROBLEM*
Question                           Predict the clean image                        Predict the noise
What the network outputs           An estimate of x zero from the noisy           An estimate of the epsilon that was added
input
Training behaviour                 Highly unstable, and results come out          Stable, and the loss is a plain mean squared
blurry                                         error
Information available              The same. Either output determines             The same. The choice is about the signal, not
the other                                      the content
Status                             The early approach, now abandoned              The standard, and what DDPM formalises in
Topic 4
One network, every noise level the sinusoidal timestep embedding tells the U-Net where it sits in the denoising timeline, which is what
lets a single set of weights adapt from coarse noise removal to fine structural detail
*Figure 2.1 The reparameterisation that turned an unstable objective into a stable one, with the information content unchanged on both sides.*

### Predict the noise, not the image
Early frameworks asked the network to predict the clean image x zero directly from a noisy input, and got unstable
training and blurry results. The modern solution reparameterises the objective: the network predicts the noise
epsilon that was added, which is a simpler and far more stable target. The loss is the mean squared error between
the actual and the predicted noise across all timesteps. The same information is available either way; what changes
is the quality of the training signal.

### The denoising update, and why the timestep matters
At each step of generation the model passes its current noisy tensor x t through the U-Net. The update is x t minus
one equals one over root alpha t times x t minus the scaled predicted noise, plus sigma t times z, where z is
standard Gaussian noise adding controlled stochasticity. Crucially, the U-Net is also conditioned on the timestep t
via a sinusoidal positional embedding. One network serves every noise level, so it has to be told where it is:
early steps call for removing coarse, high-frequency noise, later steps for fine structural detail.

## DDPM

### 4       Denoising Diffusion Probabilistic Models (DDPM)
*Topic 4 of 7 · Serves Learning Objective 4*

### The physical intuition, and the two phase setup
DDPMs are inspired by non-equilibrium thermodynamics, the study of how physical systems move away from
structure towards thermal equilibrium. The architecture has two phases: a fixed forward process that corrupts
data and a learned reverse process that cleans it. The insight is simple. If we can learn the reverse of a
destruction process, we gain a generative model.

### The simplified training objective
This is the mathematical core, introduced by Ho and colleagues in 2020. Rather than modelling full probability
distributions, DDPM trains a network epsilon theta to predict the exact noise epsilon that was added to x zero to
produce x t, and that simplification dramatically stabilises training. The model minimises the mean squared error
between the ground-truth noise and the prediction. Epsilon is the noise sampled at training time, epsilon theta of x t
and t is the network prediction, and alpha bar t is the cumulative product of the schedule, controlling the corruption
level at step t.
TRAINING AND SAMPLING, SIDE BY SIDE
Stage                        Training                                         Sampling
Starts with                  A clean image x zero from the data loader        Pure Gaussian noise x T, no structure at all
Timestep                     One random t, drawn fresh each iteration         Every t in turn, counting down from T to 1
The network does             Predicts the noise that was injected into x t    Predicts the noise, which is then subtracted
Ends with                    A mean squared error, backpropagated             A synthesised image that was never in the data
Why the U-Net skip connections carry fine texture past the bottleneck that would otherwise discard it, so one network handles coarse
structure and fine detail at once. Sinusoidal timestep embeddings tell it which noise level it is working at
*Figure 2.2 The two loops that make up a DDPM, which share a network and a loss but almost nothing else.*

### Inside the training loop
Each iteration pulls a clean image x zero, samples a random timestep t between one and one thousand along with
a fresh vector of standard normal noise, and blends them using the alpha coefficients to produce x t. The model
receives that noisy image and the timestep, and learns to predict the noise injected. The U-Net is the standard
backbone because its encoder-decoder structure with skip connections captures both coarse structure and fine-
grained texture at multiple scales, and the timestep enters via sinusoidal embeddings.

### Sampling: making something from nothing
Inference starts at step T with pure Gaussian noise drawn from a standard normal. There is no image structure
present at all. At each step the U-Net predicts epsilon theta of x t and t, and that prediction is used to estimate x t
minus one via the reverse posterior formula. Langevin dynamics is the idea behind it: the predicted noise guides
each step towards the high-probability data manifold, with optional stochasticity for diversity. After T reverse steps a
high-fidelity image has been synthesised. Stable Diffusion, DALL-E and Imagen all descend from this.

## Latent Diffusion Models

### Part C: Lessons 3 and 4
*Topic 5 of 7 · Serves learning objective 5*

### The pixel-space bottleneck
Standard models perform all of their denoising calculations, between one hundred and one thousand steps, directly
on the raw pixel grid at full resolution. A one thousand by one thousand image contains over three million values,
and the model spends compute on imperceptible high-frequency detail the human eye never notices. The cost
shows up in both places: training can take up to one thousand GPU days for a single high-resolution run, and
inference needs thousands of sequential forward passes on massive tensors per sample.

### Divide and conquer
Rather than forcing one network to learn both the semantic meaning of an image and its high-frequency pixel detail,
the LDM architecture uncouples the two tasks into independent stages. In stage one, compression, a pre-
trained variational autoencoder encodes high-resolution images into a compact, perceptually rich latent
representation. In stage two, generation, the diffusion model denoises entirely in that latent space, which is orders of
magnitude smaller. The result is a dramatic reduction in compute at state-of-the-art fidelity.
> *WHERE THE COMPUTE GOES, BEFORE AND AFTER*
Property                        Pixel-space diffusion                             Latent diffusion
What the loop runs on           The raw pixel grid, over three million            A compact latent tensor, orders of magnitude
values at 1000 by 1000                            smaller
What it spends on               Semantic structure and imperceptible              Semantic structure only; detail is the frozen
high-frequency detail together                    decoder's job
Training cost                   Up to one thousand GPU days for a high-           A fraction of that, for the same perceptual
resolution run                                    fidelity
Who can run it                  Research labs with large clusters                 Consumer-grade GPUs, which is why Stable
Diffusion spread
Conditioning enters by cross-attention text embeddings are injected at each resolution level of the denoising core, steering the latent
trajectory. The mechanism is general: text is one signal among several
*Figure 3.1 The two stage split that moved image generation off research clusters, and what each stage is responsible for.*

### Stage one: the autoencoder bottleneck
The goal is a latent space perceptually equivalent to the pixel data: discard redundant clutter, preserve semantic
layout and structural meaning. Three design choices matter. A variational autoencoder gives a continuous latent
space with smooth interpolation. A vector-quantised variant, VQGAN, gives discrete tokens instead and is used in
masked generation. And the decoder stays frozen: during diffusion training only the latent space is used, so the
decoder acts as a lightweight reconstructor.

### Stage two: conditioning and generation
The diffusion model now operates entirely within that efficient latent environment, guided by conditioning signals
injected via cross-attention: text embeddings, for example from CLIP, enter at each resolution level and steer the
latent trajectory. The denoising core has itself evolved, from convolutional U-Nets towards diffusion transformers,
or DiTs, which scale better. The efficiency gain is dramatic: fifty thousand samples in minutes, with Stable Diffusion
and FLUX running on consumer-grade GPUs.

## Controlnet and Guided Diffusion

### 6      ControlNet and Guided Diffusion
*Topic 6 of 7 · Serves Learning Objective 5*

### The guidance problem
An unconditional diffusion model generates data completely at random. The images may look plausible, but the
model has no target anchor, so its outputs are unpredictable. Conditional generation anchors the output to a class,
a prompt or a structural input, which leaves one question: how do you steer the denoising process towards a target
without retraining the entire model from scratch?

### Classifier guidance
The earliest practical answer relies on a factorisation using Bayes rule: the gradient of the conditional distribution
splits into the unconditional score plus the gradient of the classifier likelihood. At each denoising step the
classifier computes a gradient that pushes the output towards the target class. There are costs. A noise-aware
classifier must be trained separately, one per target class, and the method is tightly coupled to a fixed label set, so it
cannot generalise to open-ended text prompts.
> *THREE GENERATIONS OF CONTROL, IN ORDER OF HOW INVASIVE THEY ARE*
Method                         How it steers                                   What it costs
Classifier guidance            Bayes rule splits the score; a classifier       A separate noise-aware network per class,
gradient pushes towards the class               and a fixed label set
Classifier-free guidance       One model trained on both conditioned           Two forward passes per denoising step, and
and null inputs, blended at inference           nothing else
ControlNet                     A trainable clone of the encoder, wired         Memory for the cloned branch. No original
back through zero convolutions                  weight is touched
The guidance scale w sets how strongly the output must adhere to the prompt. Turning it up sharpens the result and narrows the
distribution, so quality and diversity are traded against each other on one dial
*Figure 3.2 Three answers to the guidance problem, each less invasive than the one before it.*

### Classifier-free guidance
The breakthrough was to drop the external network entirely. One diffusion model is trained to handle both
conditioned and unconditioned inputs, achieved by randomly replacing the text prompt with an empty null token
during training. At inference the two predictions are blended: one plus w times the conditioned prediction, minus w
times the unconditioned one. The scalar w, the guidance scale, controls the strength of conditioning, and higher
values sharpen adherence to the prompt. It works for any text prompt with no per-class retraining. The trade-off is
two forward passes per step.

### ControlNet and zero convolutions
Language alone cannot specify precise spatial grounding: the exact placement of an edge, a depth map or a
skeletal pose. ControlNet solves this with an architectural extension. It clones the encoder of the pre-trained
model into a trainable branch and connects that branch back through zero convolutions, initialised with zero
weights and biases. At the start of training the branch contributes nothing at all, which preserves base model quality;
as training progresses it learns to inject precise spatial constraints without corrupting the original capabilities.

## Comparison and Applications

### 7       Comparison and Applications
*Topic 7 of 7 · Serves Learning Objective 5*

### Variational autoencoders
VAEs operate on an encoder-decoder paradigm, maximising the evidence lower bound and balancing
reconstruction loss against a KL divergence that regularises the latent space. The key strength is a smooth,
structured latent space, ideal for controlled interpolation and disentangled representation learning. The core
limitation is blurriness: Gaussian assumptions make the decoder average over modes, sacrificing sharpness for
distributional coverage.

### Generative adversarial networks
GANs discard explicit density modelling for a competitive minimax objective: a generator manufactures data to fool
a discriminator while the discriminator learns to tell real from fake. The key strength is photorealism with fast
inference, a single forward pass through the generator at runtime. The core limitations are mode collapse, which
narrows output variety, and training instability that makes convergence notoriously hard.
> *THREE FAMILIES, COMPARED ON WHAT YOU WOULD ACTUALLY CHOOSE BETWEEN*
Property                    VAE                                 GAN                                 Diffusion
Core design                 Encoder and decoder,                Adversarial minimax                 Noise reversal over many
maximising the ELBO                 between two networks                learned steps
Training stability          Stable                              Notoriously unstable, with          Stable, with no adversary at
mode collapse                       all
Output fidelity             Blurry, because the decoder         Photorealistic                      State of the art, and full
averages over modes                                                     distribution coverage
Inference cost              One forward pass                    One forward pass                    Around one thousand
denoising steps
No family wins outright latent control, inference speed and distribution coverage are three different things to want, and each architecture
buys one of them with another. The table is the point
*Figure 3.3 The three generative families of Modules 8, 9 and 10 set side by side, on the four axes that decide a real choice.*

### Diffusion models
Instead of single-step synthesis, diffusion models learn the score function of the data distribution over hundreds of
iterative steps. Coverage is the headline: they avoid mode collapse entirely, capturing the full data distribution,
and they outperform GANs on FID scores for image benchmarks. The cost is speed, around one thousand
denoising steps against a GAN's single forward pass, which is the trade-off the whole of Lesson 3 was spent
reducing.

### Where all three now work
In imagery, GANs and diffusion drive style transfer, super-resolution and semantic inpainting, and power systems
such as Stable Diffusion and DALL-E. In drug design, diffusion models generate novel small molecules with
desired binding affinity, accelerating ligand-based discovery pipelines. In protein engineering, RFDiffusion designs
novel protein backbones while AlphaFold 3 integrates diffusion for structure prediction, shifting the field from
discriminative prediction towards de novo generation.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
DIFFUSION MODELS
Destroy the data in a way you wrote down in advance, and you have manufactured the supervision signal you needed

### Part A: Destroying the Data on Purpose · Lesson 1
> *TOPIC 1                                                             TOPIC 2*
Introduction to diffusion                                           Forward diffusion
forward adds noise over T steps and is fixed                        Markov chain, mean shrinks the signal, beta t injects noise
reverse is a learned U-Net predicting the noise                     schedule 0.0001 to 0.02 across a thousand steps
no adversary, so no mode collapse and no balancing act              closed form jumps straight to any t from x zero

### Part B: Learning to Undo It · Lesson 2
> *TOPIC 3                                                             TOPIC 4*
Reverse diffusion                                                   DDPM
the exact reverse needs the whole data distribution                 random t, fresh epsilon, blend, regress on the noise
small steps make the reverse transition Gaussian                    U-Net with skip connections carries coarse and fine
predict the noise, not the image, and condition on t                sampling starts at pure noise and runs T steps down

### Part C: Cost, Control and Comparison · Lessons 3 and 4
TOPIC 5 TOPIC 6 TOPIC 7
Latent diffusion                             Guidance and ControlNet                      Comparison
pixel space costs up to a thousand           classifier guidance: a separate              VAE: smooth latent, blurry output
GPU days                                     network per class                            GAN: photorealism in one pass,
frozen VAE compresses, diffusion             classifier-free: one model, null token,      mode collapse
runs in the latent                           scale w                                      diffusion: best quality, a thousand
cross-attention injects text at every        ControlNet: cloned encoder, zero             steps to sample
resolution                                   convolutions, weights safe
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
The supervision is                             Fixed is what makes learned                 The cost is paid at sampling
manufactured                                   possible                                    A thousand steps against a single
Break the data in a way decided in             Because the forward chain has no            forward pass is the standing
advance and every corrupted                    parameters it can be written in             objection. Latent diffusion answers
sample arrives labelled with the               closed form, sampled at any step,           it by shrinking the space, and
noise that broke it. The hardest               and trusted to end in a known               guidance answers the separate
problem in generative modelling is             Gaussian. Every one of those                complaint that the output could not
solved by vandalism.                           properties is something the reverse         be steered.
process leans on.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Forward process | A fixed, non-learned Markov chain that adds Gaussian noise over T steps until structure is gone. Being fixed is what makes it analytically tractable | 1, 2 |
| Beta schedule | The variance parameters controlling how much noise enters at each step, kept small and increasing, typically 0.0001 to 0.02 across a thousand steps. Linear and cosine are common | 1, 2 |
| Reparameterisation trick | x t equals root alpha bar t times x zero plus root one minus alpha bar t times epsilon, which samples any timestep directly from x zero and is what makes training affordable | 1, 2 |
| Alpha bar t | The cumulative product of the alphas, the signal retention factor. As t grows it decays towards zero, so the contribution of the original data vanishes | 2 |
| Markov property | Each state depends only on the state immediately before it, not on the full history, which keeps the chain tractable and memory-efficient | 2 |
| Reverse process | The learned half. A U-Net predicts the noise at each step and subtracts it, walking from pure Gaussian noise back to a coherent sample over T steps | 1, 3 |
| Gaussian approximation | The result the method rests on: if each forward step is small enough, the true reverse transition can be approximated by a Gaussian, which is what allows neural parameterisation | 3 |
| Noise prediction objective | The network predicts the epsilon that was added rather than the clean image. The same information, a far more stable training signal, and a plain mean squared error | 3, 4 |
| Timestep embedding | A sinusoidal positional embedding telling the U-Net which noise level it is working at, so one set of weights serves every step from coarse noise to fine detail | 3, 4 |
| U-Net · skip connections | The standard backbone. Its encoder-decoder structure with skip connections carries both coarse structure and fine texture, which is what effective denoising needs | 4 |
| Langevin dynamics | The idea behind the sampling step: the predicted noise guides each move towards the high-probability data manifold, with optional stochasticity for diversity | 4 |
| Latent diffusion | Running the denoising loop inside a compressed latent space rather than on the pixel grid. A frozen VAE or VQGAN does the compression, which cuts compute by orders of magnitude | 5 |
| Cross-attention | The route by which conditioning enters a latent diffusion model. Text embeddings are injected at each resolution level and steer the latent trajectory | 5 |
| Classifier-free guidance | One model trained on both conditioned and null inputs, with predictions blended at inference by a guidance scale w. No external network, at the cost of two forward passes per step | 6 |
| ControlNet · zero | A trainable clone of the encoder wired back through convolutions initialised at convolutions                  zero, so the branch contributes nothing at first and base model quality is preserved | 6 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** What is learned in the forward diffusion process?
> Nothing. It is a fixed Markov chain with no parameters, decided before training begins. That is precisely what makes it
> analytically tractable and lets any timestep be written in closed form. Topic 1, 2
**Q2.** A corrupted sample is not wasted work. Why not?
> Because you know exactly what noise you added. Each corrupted sample arrives paired with the noise that produced it,
> which is a supervised training pair manufactured out of unlabelled data. Topic 1, 2
**Q3.** Name two things the field gained by leaving GANs for diffusion.
> Any two of: training stability, since there is no adversarial game and so no mode collapse; explicit likelihood, where
> GANs are likelihood-free; higher sample diversity and fidelity; and a simpler objective, a denoising regression in
> place of a minimax game. Topic 1
**Q4.** Training at timestep 500 does not require computing 499 steps first. What makes that true?
> The closed-form shortcut: x t equals root alpha bar t times x zero plus root one minus alpha bar t times epsilon. Any
> timestep is one operation away from x zero, which is what keeps training affordable across millions of images. Topic 2
**Q5.** Why can the true reverse step not be computed exactly?
> It would require knowing the distribution of the entire underlying dataset. For real images that is intractable, and no
> amount of hardware changes it. Topic 3
**Q6.** What rescues the reverse step, and what does the beta schedule have to do with it?
> If each forward step is small enough, the reverse transition can be approximated by a Gaussian. That is why the
> schedule keeps beta t small: the approximation is only safe when the steps are tiny. Topic 3
**Q7.** Early models predicted the clean image and failed. What is predicted instead, and why does it help?
> The noise epsilon that was added. The information available is identical either way, but the noise is a far more stable
> regression target, and the loss becomes a plain mean squared error. Topic 3, 4
**Q8.** Why does the U-Net need to be told the timestep?
> One network serves every noise level, so it must know which one it is at. Early steps call for removing coarse, high-
> frequency noise and later steps for fine structural detail. A sinusoidal embedding carries t in. Topic 3, 4
**Q9.** What does sampling start from in a DDPM?
> Pure Gaussian noise drawn from a standard normal, with no structure at all. That the forward chain ends in a known
> prior is exactly what makes starting from nothing possible. Topic 4
**Q10.** Latent diffusion does not make the diffusion process cheaper. What does it make cheaper?
> The space it runs in. A frozen autoencoder compresses images into a perceptually equivalent latent representation first,
> so the same number of steps run on tensors orders of magnitude smaller than the pixel grid. Topic 5
**Q11.** Why are ControlNet's convolutions initialised at zero?
> So the trainable branch contributes nothing at the start. A randomly initialised branch would inject noise into a working
> model from the first step; starting at zero means base quality is preserved while the branch learns. Topic 6
