# Week 10: Diffusion Models

## What you will learn
- How the forward process destroys data with a fixed noise schedule, and why that makes supervision free.
- Why the exact reverse step is intractable and how small steps make a Gaussian approximation safe.
- How DDPM trains a U-Net to predict noise, and how sampling runs from pure noise back to an image.
- How latent diffusion, classifier-free guidance and ControlNet cut cost and add control.
- How VAEs, GANs and diffusion trade off stability, quality and sampling speed.

## Introduction to diffusion models
![Forward noising chain from x0 to xT and the learned reverse denoising chain](diagrams/01-diffusion-overview.svg)

**Simple idea:** Slowly turn a picture into TV static by adding a pinch of noise many times. Then teach a network to undo one pinch at a time, so that starting from static it can draw a brand new picture.

**Analogy:** A drop of ink spreading in water. Watching it spread is easy and needs no learning; the clever part is learning to run the film backwards.

- Forward process: fixed, no parameters, turns $x_0$ into near-pure noise $x_T$ over $T$ steps.
- Reverse process: the only learned part. A U-Net sees $x_t$ and the timestep $t$, and estimates the noise that was added.
- Key trick: because we chose the noise, every corrupted sample comes labelled with the noise that made it. Generation becomes supervised regression.

| Question | Forward | Reverse |
| --- | --- | --- |
| Learned? | No | Yes (U-Net) |
| Starts from | Real data $x_0$ | Pure Gaussian noise $x_T$ |
| Job | Add noise until structure is gone | Predict and subtract noise |

Why the field left GANs:
- Stable training: no adversarial game, so no mode collapse or discriminator instability.
- Explicit likelihood, versus GANs being likelihood-free.
- Better diversity and fidelity on complex high-resolution data.
- A simple denoising loss instead of a minimax game.

## Forward diffusion process
![Forward diffusion chain, closed-form formula and signal versus noise coefficients over time](diagrams/02-forward-process.svg)

**Simple idea:** Each step shrinks the picture a little and adds a little random fuzz. After about a thousand steps nothing of the original is left, just standard noise.

**Analogy:** Photocopying a photocopy a thousand times, except the blur you add each time is known exactly.

- Fixed Markov chain: each state depends only on the previous one.
- Transition kernel: $q(x_t \mid x_{t-1}) = \mathcal{N}\big(\sqrt{1-\beta_t}\,x_{t-1},\ \beta_t I\big)$. The mean shrinks the signal, the variance injects noise.
- Schedule: $\beta_t$ small and increasing, from $0.0001$ to $0.02$ over about $1000$ steps (linear or cosine).
- End state: $x_T \approx \mathcal{N}(0, I)$, so sampling has a known place to start.

Closed-form shortcut. Let $\alpha_t = 1-\beta_t$ and $\bar\alpha_t = \prod_{s\le t}\alpha_s$ (signal retention). Then any timestep is one operation from $x_0$:

$$x_t = \sqrt{\bar\alpha_t}\,x_0 + \sqrt{1-\bar\alpha_t}\,\epsilon,\quad \epsilon\sim\mathcal{N}(0,I)$$

- As $t \to T$: $\sqrt{\bar\alpha_t}\to 0$ (signal vanishes), noise coefficient $\to 1$.
- Training at $t=500$ needs one step, not 499 sequential ones. Across millions of images the sequential route is unviable.

**Gotcha:** The forward process has no learned weights. If asked "what is learned in the forward process", the answer is nothing.

## Reverse diffusion process
![Why small steps make the reverse step Gaussian, and predicting noise instead of x0](diagrams/03-reverse-process.svg)

**Simple idea:** To undo a step exactly you would need to know every possible image there is. Nobody does. But if each step added only a tiny bit of noise, undoing it looks like a simple bell curve we can learn.

**Analogy:** Retracing a footprint in sand after one gentle breeze is easy to guess; after a storm it is impossible.

- Exact reverse $q(x_{t-1}\mid x_t)$ needs the whole data distribution: intractable, a property of the problem, not of hardware.
- Rescue: if each forward step is small, the true reverse transition is approximately Gaussian, so a network can parameterise it. This is why $\beta_t$ is kept small.
- Parameterisation choice:

| | Predict clean image $x_0$ | Predict noise $\epsilon$ |
| --- | --- | --- |
| Training | Unstable, blurry | Stable, plain MSE |
| Information | Same | Same |
| Status | Early, abandoned | Standard (DDPM) |

- Update step: $x_{t-1} = \frac{1}{\sqrt{\alpha_t}}\big(x_t - \text{scaled predicted noise}\big) + \sigma_t z$, with $z\sim\mathcal{N}(0,I)$ adding controlled randomness.
- The U-Net is told $t$ through a sinusoidal timestep embedding. One set of weights serves every noise level: early steps remove coarse noise, late steps refine fine detail.

## DDPM
![DDPM training loop with one random timestep versus the sampling loop over all steps](diagrams/04-ddpm-train-sample.svg)

**Simple idea:** Show the network a noisy image and tell it how noisy; ask it to guess the noise; grade the guess with a simple error. To draw, start from static and repeatedly subtract the guessed noise.

**Analogy:** A sculptor starting from a rough block and chipping, using coarse cuts first and fine cuts last.

- Introduced by Ho and colleagues, 2020; inspired by non-equilibrium thermodynamics.
- Simplified objective:

$$L = \mathbb{E}_{x_0,\,t,\,\epsilon}\big[\,\lVert \epsilon - \epsilon_\theta(x_t, t)\rVert^2\,\big]$$

- $\epsilon$ is the noise sampled at training time; $\epsilon_\theta(x_t,t)$ is the prediction; $\bar\alpha_t$ sets the corruption level.
- U-Net: encoder-decoder with skip connections, so coarse structure and fine texture are both captured at multiple scales.

| Stage | Training | Sampling |
| --- | --- | --- |
| Starts with | Clean $x_0$ from the data loader | Pure noise $x_T$ |
| Timestep | One random $t$ per iteration (1 to 1000) | Every $t$, counting down from $T$ to 1 |
| Network does | Predicts injected noise | Predicts noise, which is subtracted |
| Ends with | MSE, backpropagated | A new image never in the data |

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

- Sampling idea (Langevin dynamics): predicted noise nudges each step toward the high-probability data region; optional randomness gives diversity.
- Stable Diffusion, DALL-E and Imagen descend from this recipe.

**Gotcha:** Training uses one random $t$ per sample; sampling needs all $T$ steps. They share network and loss but little else.

## Latent diffusion models
![Latent diffusion: VAE encoder, diffusion in latent space with text conditioning, VAE decoder](diagrams/05-latent-diffusion.svg)

**Simple idea:** Do not denoise the full-size picture. First squash it into a small, meaningful summary, denoise that, then expand it back.

**Analogy:** Editing a thumbnail sketch of a painting, then having a frozen artist redraw it at full size.

- Pixel-space problem: a $1000\times1000$ image has over three million values; 100 to 1000 steps run on all of them, and effort goes into detail the eye barely notices. Training can take up to 1000 GPU days.
- Stage 1, compression: a pretrained VAE (or VQGAN for discrete tokens) maps images to a compact latent. The decoder stays frozen.
- Stage 2, generation: diffusion runs entirely in the latent space, orders of magnitude smaller.
- Conditioning (for example CLIP text embeddings) enters via cross-attention at each resolution level of the denoiser.
- The denoiser is evolving from U-Nets toward diffusion transformers (DiTs). Stable Diffusion and FLUX run on consumer GPUs.

| | Pixel diffusion | Latent diffusion |
| --- | --- | --- |
| Loop runs on | Raw pixels | Compact latent |
| Spends compute on | Semantics and fine detail | Semantics only |
| Who can run it | Large clusters | Consumer GPUs |

**Gotcha:** Latent diffusion does not reduce the number of steps; it shrinks the space each step works in.

## ControlNet and guided diffusion
![Classifier guidance, classifier-free guidance and ControlNet, plus the guidance scale trade-off](diagrams/06-guidance-controlnet.svg)

**Simple idea:** An unconditional model draws anything. Guidance is a steering wheel that pulls the drawing toward a class, a prompt, or a layout, without retraining the whole model.

**Analogy:** Classifier guidance is a separate coach per sport; classifier-free guidance is one coach who knows both "free play" and "follow the brief"; ControlNet is clipping a stencil onto the page.

| Method | How it steers | Cost |
| --- | --- | --- |
| Classifier guidance | Bayes rule splits the score; a classifier gradient pushes toward the class | Separate noise-aware classifier per class; fixed label set, no open text |
| Classifier-free guidance | One model trained with prompts randomly replaced by a null token; blend at inference | Two forward passes per step |
| ControlNet | Trainable encoder clone joined by zero convolutions | Extra memory; original weights untouched |

- Classifier-free blend: $(1+w)\,\epsilon_\theta(x_t,c) - w\,\epsilon_\theta(x_t,\varnothing)$. Guidance scale $w$ higher means sharper prompt adherence but narrower diversity: one dial trades quality against diversity.
- ControlNet gives precise spatial control (edges, depth maps, pose) that text cannot express.
- Zero convolutions start at zero weights and biases, so the new branch adds nothing at first and base quality is preserved while it learns constraints.

**Gotcha:** Zero-initialised convolutions are deliberate. A random branch would inject noise into a working model from step one.

## Comparison and applications
![Comparison of VAE, GAN and diffusion on stability, fidelity and inference cost](diagrams/07-vae-gan-diffusion.svg)

**Simple idea:** Three ways to make pictures, each buying one good thing with another: smooth control, speed, or coverage.

**Analogy:** A quick sketch artist (GAN: fast, striking, sometimes repetitive), a careful averager (VAE: smooth, blurry), and a patient painter (diffusion: best result, slow).

| Property | VAE | GAN | Diffusion |
| --- | --- | --- | --- |
| Design | Encoder-decoder, maximise ELBO | Adversarial minimax | Noise reversal, many steps |
| Training | Stable | Unstable, mode collapse | Stable, no adversary |
| Fidelity | Blurry (decoder averages modes) | Photorealistic | State of the art, full coverage |
| Inference | One pass | One pass | About 1000 denoising steps |

- VAE strength: smooth, structured latent space for interpolation and disentangled representations.
- Diffusion beats GANs on FID for image benchmarks and avoids mode collapse; its cost is speed, which latent diffusion attacks.
- Applications: style transfer, super-resolution, inpainting (GAN and diffusion); novel small molecules with desired binding affinity (drug design); RFDiffusion for protein backbones, and AlphaFold 3 integrating diffusion for structure prediction.

**Gotcha:** No family wins outright. Latent control, inference speed and distribution coverage are three different goals.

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
| **Closed-Form $x_t$** | **S**ignal **S**hrinks, **N**oise **G**rows | $\sqrt{\bar\alpha_t}\,x_0 + \sqrt{1-\bar\alpha_t}\,\epsilon$ — weights squared sum to $1$. |
| **Train vs Sample** | **1** random $t$ to train; **A**ll $T$ steps to paint | Training is one-shot MSE; sampling is a $T \to 1$ loop. |
| **VAE vs GAN vs Diffusion** | **V**ery blurry, **G**reat but **G**litchy, **D**eeply **D**etailed | VAE = smooth/blurry; GAN = fast/mode-collapse; Diffusion = slow/SOTA. |
| **Zero Convs (ControlNet)** | **Z**ero at start = **Z**ero harm | Zero weights/biases preserve the base model from step 1. |
