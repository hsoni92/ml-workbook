# Week 10: Diffusion Models

## Where this fits
Week 9 set two networks against each other (a GAN) and spent two lessons on the instability that followed. This week asks a different question: can we generate images with a single network, one plain loss and no adversary? Diffusion models answer yes. They destroy training images on purpose, adding a little noise at a time, and then learn to undo one step of that damage. Starting from pure static and undoing the damage repeatedly produces a new image. The price is speed, because sampling takes roughly a thousand steps where a GAN needs one. The second half of the week is about buying that cost down (latent diffusion) and steering the output (guidance, ControlNet). Week 11 leaves generation behind and moves to reinforcement learning, where the model learns from rewards instead of data.

Running example for the whole note: one photograph of a cat, which we corrupt into static, then rebuild into a new cat-like image.

## What you will learn
- Trace the forward process as a fixed chain of noise additions and say what the schedule $\beta_t$ controls.
- Use the closed-form shortcut to produce the noisy image at any step in one operation.
- Explain why the exact reverse step cannot be computed and why small steps make a Gaussian approximation safe.
- Write the DDPM (Denoising Diffusion Probabilistic Model) training objective and describe the training and sampling loops.
- Choose between pixel-space and latent diffusion, and between classifier guidance, classifier-free guidance and ControlNet, by what each costs.
- Compare VAEs, GANs and diffusion on stability, quality and sampling speed.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Forward process | Fixed procedure that adds Gaussian noise to a clean image over $T$ steps | Cat photo to static |
| Reverse process | Learned procedure that removes noise step by step | Static to a new cat image |
| $\beta_t$ (noise schedule) | How much noise step $t$ adds; small and increasing | 0.0001 rising to 0.02 |
| $\alpha_t$, $\bar\alpha_t$ | $\alpha_t=1-\beta_t$; $\bar\alpha_t$ is the product of all $\alpha$ up to $t$, the fraction of signal kept | Near 1 early, near 0 late |
| Markov chain | A sequence where each state depends only on the one before it | $x_t$ depends only on $x_{t-1}$ |
| U-Net | Encoder-decoder network with skip connections, used as the denoiser | Input noisy image, output noise estimate |
| Timestep embedding | A sinusoidal code telling the network which step $t$ it is at | Same weights, different noise levels |
| Latent space | A compact summary of an image produced by an autoencoder | A small tensor instead of millions of pixels |
| Guidance | Steering generation toward a class, prompt or layout | "A cat in a hat" |
| FID | Score for how close generated images are to real ones; lower is better | Used to compare diffusion and GANs |

## Part 1: Destroy the data on purpose

### The idea in one picture
![Forward noising chain from x0 to xT and the learned reverse denoising chain](diagrams/01-diffusion-overview.svg)

Think of a drop of ink spreading in water. Watching it spread needs no learning; the clever part is learning to run the film backwards. Diffusion does the same with an image. The forward process takes a clean image $x_0$ and adds a small amount of Gaussian noise at each of $T$ steps until it is indistinguishable from static $x_T$. The reverse process starts from static and removes noise a step at a time.

| Question | Forward | Reverse |
| --- | --- | --- |
| Learned? | No, fixed in advance, no parameters | Yes, a U-Net |
| Starts from | A real image $x_0$ | Pure Gaussian noise $x_T$ |
| Job | Add noise until structure is gone | Predict the noise at each step and subtract it |

The key trick is that we chose the noise ourselves. Every corrupted image therefore comes with a label for free: the exact noise that was added. Generation, normally a hard unsupervised problem, becomes supervised regression: given a noisy image, predict the noise.

This is also why the field moved here from GANs: training is stable because there is no adversarial game (no mode collapse, no discriminator balancing); diffusion gives an explicit likelihood where GANs are likelihood-free; it gives better diversity and fidelity on complex high-resolution data; and the objective is a simple denoising loss instead of a minimax game.

### The forward chain
![Forward diffusion chain, closed-form formula and signal versus noise coefficients over time](diagrams/02-forward-process.svg)

The forward process is a Markov chain, meaning each image depends only on the previous one, so nothing about the history needs to be stored. Each transition is a Gaussian:

$$q(x_t \mid x_{t-1}) = \mathcal{N}\big(\sqrt{1-\beta_t}\,x_{t-1},\ \beta_t I\big)$$

In words, the mean $\sqrt{1-\beta_t}\,x_{t-1}$ shrinks the signal slightly and the variance $\beta_t I$ injects noise. The schedule keeps $\beta_t$ small, increasing from $0.0001$ to $0.02$ over about $1000$ steps (linear or cosine shape). After $T$ steps, $x_T$ is approximately standard Gaussian noise $\mathcal{N}(0, I)$, so the reverse process has a known place to start and no starting distribution has to be learned.

### The closed-form shortcut
Suppose we want a training example at step $t=500$. Computing it by applying the chain 499 times first is unaffordable across millions of images. Instead, define $\alpha_t = 1-\beta_t$ and $\bar\alpha_t = \prod_{s\le t}\alpha_s$, the fraction of signal retained after $t$ steps. Then any step is reached from $x_0$ in one operation:

$$x_t = \sqrt{\bar\alpha_t}\,x_0 + \sqrt{1-\bar\alpha_t}\,\epsilon,\quad \epsilon\sim\mathcal{N}(0,I)$$

Worked example with one pixel. Let the cat's pixel value be $x_0 = 0.8$, suppose at some step $\bar\alpha_t = 0.25$, and the sampled noise is $\epsilon = 1$.
1. Signal coefficient: $\sqrt{0.25} = 0.5$, so the signal part is $0.5 \times 0.8 = 0.4$.
2. Noise coefficient: $\sqrt{1-0.25} = \sqrt{0.75} \approx 0.866$, so the noise part is $0.866 \times 1 = 0.866$.
3. Result: $x_t \approx 0.4 + 0.866 = 1.266$.

As $t \to T$, $\bar\alpha_t \to 0$: the signal coefficient decays to zero and the noise coefficient grows to one, so the output becomes standard Gaussian whatever the original image was. This destruction is not wasted work: each $(x_t, \epsilon)$ pair is exactly the training example the reverse network needs.

The forward process has no learned weights. The only thing learned in the whole method is the reverse half, which is the next part.

## Part 2: Learn to undo it

### Why the exact reverse step is out of reach
Undoing one step exactly means computing $q(x_{t-1}\mid x_t)$, which requires knowing the distribution of the entire dataset. For real images that is intractable, and no amount of hardware fixes it because it is a property of the problem.

The rescue is this: if each forward step adds only a tiny amount of noise, the true reverse step is well approximated by a simple Gaussian. A neural network can then parameterise that Gaussian. This is why $\beta_t$ is kept small; the approximation is only safe when the steps are tiny. (Retracing a footprint after a gentle breeze is easy to guess; after a storm it is impossible.)

### Predict the noise, not the image
![Why small steps make the reverse step Gaussian, and predicting noise instead of x0](diagrams/03-reverse-process.svg)

The network could be asked to output the clean image $x_0$ or the noise $\epsilon$. Either determines the other, so the information is the same, but the training signal is not.

| | Predict clean image $x_0$ | Predict noise $\epsilon$ |
| --- | --- | --- |
| Training | Unstable, blurry results | Stable, plain mean squared error (MSE) |
| Information | Same | Same |
| Status | Early approach, abandoned | Standard (DDPM) |

One generation step then uses the predicted noise to move from $x_t$ to $x_{t-1}$:

$$x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\big(x_t - \text{scaled predicted noise}\big) + \sigma_t z,\quad z\sim\mathcal{N}(0,I)$$

The term $\sigma_t z$ adds controlled randomness. The same U-Net is used at every step, so it must be told where it is: the timestep $t$ enters through a sinusoidal embedding. Early steps remove coarse, high-frequency noise; later steps refine fine detail, all with one set of weights.

### DDPM: the full recipe
![DDPM training loop with one random timestep versus the sampling loop over all steps](diagrams/04-ddpm-train-sample.svg)

DDPM (Ho and colleagues, 2020) was inspired by non-equilibrium thermodynamics, the study of systems moving from structure toward equilibrium. It has the two phases we have built up: a fixed forward process and a learned reverse process. Its simplified objective is the MSE between the true and predicted noise:

$$L = \mathbb{E}_{x_0,\,t,\,\epsilon}\big[\,\lVert \epsilon - \epsilon_\theta(x_t, t)\rVert^2\,\big]$$

Here $\epsilon$ is the noise sampled during training, $\epsilon_\theta(x_t,t)$ is the network's prediction, and $\bar\alpha_t$ sets how corrupted $x_t$ is. The backbone is a U-Net: its encoder-decoder shape with skip connections captures both coarse structure and fine texture, because skips carry detail past the bottleneck that would otherwise discard it.

Training and sampling share the network and the loss but little else:

| Stage | Training | Sampling |
| --- | --- | --- |
| Starts with | Clean $x_0$ from the data loader | Pure noise $x_T$ |
| Timestep | One random $t$ per iteration (1 to 1000) | Every $t$, counting down from $T$ to 1 |
| Network does | Predicts the injected noise | Predicts noise, which is subtracted |
| Ends with | MSE, backpropagated | A new image not in the data |

```mermaid
flowchart LR
    A[x0 clean] -->|pick t, sample eps| B[x_t via closed form]
    B --> C[U-Net with t embedding]
    C --> D[MSE vs eps]
    E[x_T noise] --> F[U-Net predicts eps]
    F --> G[subtract, add small noise]
    G -->|repeat T to 1| F
    G --> H[new image]
```

In our running example: training shows the U-Net the cat at a random noise level and asks for the noise; sampling starts from static and removes predicted noise 1000 times. The idea behind sampling (Langevin dynamics) is that the predicted noise nudges each step toward the high-probability region of the data, while the optional randomness gives diversity. Stable Diffusion, DALL-E and Imagen all descend from this recipe.

The recipe works, but it is expensive. The next part addresses where the cost comes from and how to control the output.

## Part 3: Make it cheaper and steerable

### Latent diffusion: shrink the space
![Latent diffusion: VAE encoder, diffusion in latent space with text conditioning, VAE decoder](diagrams/05-latent-diffusion.svg)

Plain diffusion runs 100 to 1000 steps directly on pixels. A $1000\times1000$ image has over three million values, and effort goes into imperceptible high-frequency detail. Training can take up to 1000 GPU days for one high-resolution run. Latent diffusion splits the job in two:

1. Compression. A pretrained variational autoencoder (VAE, from week 8) maps images into a compact latent that keeps meaning and drops clutter. A vector-quantised variant, VQGAN, gives discrete tokens instead. The decoder stays frozen and acts as a lightweight reconstructor.
2. Generation. Diffusion runs entirely in that latent space, orders of magnitude smaller. Conditioning signals such as CLIP text embeddings enter by cross-attention at each resolution level and steer the latent trajectory.

The denoiser itself is evolving from convolutional U-Nets toward diffusion transformers (DiTs), which scale better. Stable Diffusion and FLUX run on consumer GPUs.

| | Pixel diffusion | Latent diffusion |
| --- | --- | --- |
| Loop runs on | Raw pixels | Compact latent |
| Spends compute on | Semantics and fine detail | Semantics only |
| Who can run it | Large clusters | Consumer GPUs |

Latent diffusion shrinks the space each step works in; it does not reduce the number of steps.

### Guidance: steer the output
![Classifier guidance, classifier-free guidance and ControlNet, plus the guidance scale trade-off](diagrams/06-guidance-controlnet.svg)

An unconditional model draws anything, so its output is unpredictable. Conditional generation anchors it to a class, a prompt or a layout. The question is how to steer without retraining the whole model. Three answers, each less invasive than the previous:

| Method | How it steers | Cost |
| --- | --- | --- |
| Classifier guidance | Bayes rule splits the conditional score into the unconditional score plus a classifier gradient that pushes toward the class | Separate noise-aware classifier per class; fixed label set, no open text |
| Classifier-free guidance | One model trained with prompts randomly replaced by a null token; two predictions blended at inference | Two forward passes per step |
| ControlNet | Trainable clone of the encoder joined to the base model by zero convolutions | Extra memory; original weights untouched |

Classifier-free guidance blends the conditioned and unconditioned predictions: $(1+w)\,\epsilon_\theta(x_t,c) - w\,\epsilon_\theta(x_t,\varnothing)$. The guidance scale $w$ is one dial: higher means sharper prompt adherence but narrower diversity, so quality trades against diversity.

Language cannot specify exact edges, depth maps or poses. ControlNet adds that spatial control. Its zero convolutions start with zero weights and biases, so the new branch contributes nothing at first, preserving the base model while it learns the constraints. A randomly initialised branch would inject noise into a working model from step one.

## Part 4: Where diffusion sits among generators
![Comparison of VAE, GAN and diffusion on stability, fidelity and inference cost](diagrams/07-vae-gan-diffusion.svg)

Weeks 8, 9 and 10 gave three families for generating data. Each buys one good thing with another.

| Property | VAE | GAN | Diffusion |
| --- | --- | --- | --- |
| Design | Encoder-decoder, maximise the ELBO (evidence lower bound) | Adversarial minimax | Noise reversal, many steps |
| Training | Stable | Unstable, mode collapse | Stable, no adversary |
| Fidelity | Blurry (decoder averages modes) | Photorealistic | State of the art, full coverage |
| Inference | One pass | One pass | About 1000 denoising steps |

The VAE's strength is a smooth, structured latent space for interpolation and disentangled representations, with blur as the cost. The GAN gives photorealism in one pass, at the cost of mode collapse and hard training. Diffusion learns the score function of the data over many iterative steps, avoids mode collapse, covers the full distribution and beats GANs on FID for image benchmarks; its cost is speed, which latent diffusion attacks.

Applications: style transfer, super-resolution and inpainting (GANs and diffusion); novel small molecules with desired binding affinity in drug design; RFDiffusion for protein backbones, and AlphaFold 3 integrating diffusion for structure prediction.

## How the pieces connect
Fixed noising gives free labels, which lets one U-Net learn denoising with a plain MSE. Small steps keep the reverse step Gaussian. Sampling pays about 1000 steps for stability and quality. Latent diffusion makes each step cheap; guidance and ControlNet make the output controllable.

## Common mistakes
- Saying something is learned in the forward process. Nothing is.
- Thinking training needs all $T$ steps. It uses one random $t$ per sample; only sampling runs all $T$.
- Believing latent diffusion reduces the number of steps. It shrinks the space, not the step count.
- Treating zero-initialised convolutions as an accident. They are deliberate.
- Declaring one family the winner. Latent control, sampling speed and distribution coverage are three different goals.

## Quick recall
**Q:** What is learned in forward diffusion? **A:** Nothing; it is a fixed Markov chain with no parameters.
**Q:** Why is a corrupted sample useful? **A:** It comes paired with the exact noise that made it, a free supervised label.
**Q:** What makes training at $t=500$ cheap? **A:** The closed form $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon$ jumps there in one step.
**Q:** Why is the exact reverse step intractable? **A:** It needs the entire data distribution; small steps let a Gaussian approximate it.
**Q:** What does the network predict, and why? **A:** The noise $\epsilon$, because it is a stabler MSE target than the clean image carrying the same information.
**Q:** Why does the U-Net get the timestep? **A:** One network serves all noise levels, so it must know which one it is at, via a sinusoidal embedding.
**Q:** What does latent diffusion make cheaper? **A:** The space the loop runs in, via a frozen VAE, not the number of steps.
**Q:** Why zero convolutions in ControlNet? **A:** The branch starts contributing nothing, preserving the base model while it learns.

## One-line summary
Break the data with a fixed noise schedule so every sample is labelled with its noise, train one U-Net to predict that noise, then sample from static, paying about a thousand steps for stability and quality that latent diffusion and guidance make affordable and steerable.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**FADE** — *Forward Noising (Fixed, No Learning)*
- **F**ixed Markov chain with no learned weights ($\beta_t$ schedule)
- **A**lpha-bar ($\bar\alpha_t$) jumps straight to any $t$ in one closed-form step
- **D**estroys $x_0$ into standard Gaussian static $x_T \sim \mathcal{N}(0, I)$
- **E**very corrupted $x_t$ comes pre-labelled with its exact $\epsilon$

**UNDO** — *Reverse Denoising (Learned U-Net)*
- **U**-Net (one shared network) conditioned on sinusoidal timestep $t$
- **N**oise $\epsilon_\theta(x_t, t)$ is predicted instead of clean $x_0$ (stabler MSE)
- **D**ata distribution is intractable, so small $\beta_t$ steps keep the reverse Gaussian
- **O**ne step at a time from $T \to 1$ (coarse structure first, fine detail last)

**DDPM** — *Training Objective & Noise Prediction*
- **D**raw clean $x_0$ and a single random timestep $t \in \{1, \dots, T\}$
- **D**irectly sample $x_t = \sqrt{\bar\alpha_t}x_0 + \sqrt{1-\bar\alpha_t}\epsilon$
- **P**redict the injected noise $\epsilon_\theta(x_t, t)$
- **M**inimize plain MSE: $\lVert \epsilon - \epsilon_\theta(x_t, t)\rVert^2$

**LATENT** — *Latent Diffusion (Stable Diffusion)*
- **L**ower-dimensional latent space instead of millions of raw pixels
- **A**utoencoder (VAE) is pretrained and frozen
- **T**ext conditioning (CLIP) enters via cross-attention
- **E**xpensive pixel detail is skipped; compute focuses on semantics
- **N**umber of denoising steps stays the same (only the space shrinks!)
- **T**ransformers (DiTs) are replacing U-Nets as the denoiser backbone

**GUIDE** — *Classifier-Free Guidance & ControlNet*
- **G**oes without a separate classifier (one model trained with random $\varnothing$ dropout)
- **U**nconditional $\epsilon_\theta(x_t, \varnothing)$ + conditional $\epsilon_\theta(x_t, c)$ blended at inference
- **I**nference costs 2 forward passes per step
- **D**ial $w$ in $(1+w)\epsilon_\theta(x_t, c) - w\epsilon_\theta(x_t, \varnothing)$ trades diversity for prompt adherence
- **E**xtra spatial control (edges, pose, depth) comes from ControlNet's **zero-initialized** convolutions

### Catchy Acronyms & Visual Hooks

| Concept | Memory Hook | Quick Rule |
| --- | --- | --- |
| **Forward vs Reverse** | **F**ixed **F**orward, **R**eally **L**earned **R**everse | Forward = 0 weights; Reverse = U-Net learns $\epsilon_\theta$. |
| **Closed-Form $x_t$** | **S**ignal **S**hrinks, **N**oise **G**rows | $\sqrt{\bar\alpha_t}\,x_0 + \sqrt{1-\bar\alpha_t}\,\epsilon$ — the squared weights sum to $1$. |
| **Train vs Sample** | **1** random $t$ to train; **A**ll $T$ steps to paint | Training is one-shot MSE; sampling is a $T \to 1$ loop. |
| **VAE vs GAN vs Diffusion** | **V**ery blurry, **G**reat but **G**litchy, **D**eeply **D**etailed | VAE = smooth/blurry; GAN = fast/mode-collapse; Diffusion = slow/SOTA. |
| **Zero Convs (ControlNet)** | **Z**ero at start = **Z**ero harm | Zero weights/biases preserve the base model from step 1. |
