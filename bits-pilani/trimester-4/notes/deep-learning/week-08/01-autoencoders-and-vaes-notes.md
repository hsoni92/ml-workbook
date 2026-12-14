# Week 8: Autoencoders and Variational Autoencoders (VAEs)

## What you will learn
- The difference between discriminative and generative models, and why a latent space matters.
- How an autoencoder works and why its bottleneck is the whole design.
- Sparse, denoising and contractive variants: where each puts its constraint.
- How a VAE turns points into distributions, derives the ELBO, and uses the reparameterisation trick.
- How to use a structured latent space: interpolation, disentanglement, generation, drug discovery, anomaly detection.

## Introduction to generative modelling

![Discriminative decision boundary versus generative probability landscape](diagrams/01-generative-vs-discriminative.svg)

**Simple idea:** A discriminative model only learns where to draw a line between classes. A generative model learns what the data itself looks like, so it can also make new examples.

**Analogy:** A discriminative model is a bouncer who only checks tickets. A generative model is a forger who could print new tickets, and can still check them.

- Discriminative: learns $P(Y \mid X)$; classifies only; cannot generate.
- Generative: learns $P(X)$ or $P(X, Y)$; samples new instances; classification is one operation among several (a strict superset).

| Question | Discriminative | Generative |
| --- | --- | --- |
| What is learned | $P(Y \mid X)$ | $P(X)$ or $P(X,Y)$ |
| Picture | A boundary | A probability landscape |
| Classify | Yes, only that | Yes |
| Generate | No | Yes |

- Latent space: a lower-dimensional representation that keeps structure and drops redundancy. Compact (thousands of pixels to tens of dimensions), structured (similar inputs cluster, smooth interpolation), generative (decode a sampled point to get a new output).
- Two-stage modern pipeline: (1) an autoencoder compresses to a latent space; (2) a diffusion or autoregressive model generates on the latent codes. This module covers stage one.

**Gotcha:** A line cannot be sampled from; "learn the boundary" and "learn the distribution" are different objectives, not different architectures.

## Autoencoder architecture

![Encoder, bottleneck, decoder and reconstruction loss](diagrams/02-autoencoder-architecture.svg)

**Simple idea:** Squeeze the input through a very narrow pipe and then try to rebuild it. To rebuild well, the network must keep only what matters.

**Analogy:** Describing a painting over the phone in ten words so a friend can redraw it: you keep only the essentials.

- Encoder: $z = f(x)$, high dimension to low, with non-linear layers (conv or dense).
- Bottleneck: the narrowest layer; deliberate. Without it the network learns the identity mapping, since copying is the shortest path to zero loss.
- Decoder: $\hat{x} = g(z)$, typically mirrors the encoder.
- Loss: reconstruction error, usually mean squared error, $\frac{1}{n}\sum_i (x_i - \hat{x}_i)^2$. The input is its own label, so training is self-supervised and needs no labels.
- Uses: feature extraction, denoising, dimensionality reduction, unsupervised anomaly detection.

```mermaid
flowchart LR
X[Input x] --> E[Encoder f]
E --> Z[Latent z: bottleneck]
Z --> D[Decoder g]
D --> XH[Reconstruction x-hat]
XH -.->|MSE vs x| X
```

**Gotcha:** Remove the bottleneck and the network "succeeds" by copying while learning nothing.

## Types of autoencoders

![Undercomplete, sparse, denoising and contractive autoencoders](diagrams/03-autoencoder-types.svg)

**Simple idea:** All variants share the same pipe; they differ in where you make life hard for the network so it cannot cheat.

**Analogy:** Three ways to stop a student copying: limit how many words they may use (sparse), give them a smudged page to recover (denoising), or require their notes not to change for small slips (contractive).

- Shared setup: $h = f(x)$, code dimension smaller than $x$ (undercomplete), $x' = g(h)$.
- Sparse: hidden layer can be wider than the input, but a penalty $\Omega(h)$ (L1 norm or KL divergence from a low target activation rate) keeps most units near zero. Few units fire per input; features are selective and disentangled.
- Denoising: corrupt the input via $C(\tilde{x} \mid x)$ (Gaussian noise, masking, salt-and-pepper), then ask for the clean $x$. Anchors the model to the data manifold; acts like augmentation or input-layer dropout.
- Contractive: penalise the Frobenius norm of the encoder Jacobian. Code barely changes for perturbations off the manifold but still responds along it.

| Variant | Constraint on | Buys |
| --- | --- | --- |
| Undercomplete | Hidden width | Compression; no identity |
| Sparse | Activations (L1 or KL) | Selective high-level features |
| Denoising | The input | Manifold-anchored, generalises like augmentation |
| Contractive | Encoder mapping (Jacobian) | Locally flat off-manifold, sensitive along it |

**Gotcha:** Sparse autoencoders are constrained through activations, not width; they can be overcomplete.

## Variational autoencoders

![VAE encoder outputs mu and sigma, reparameterised sampling and latent space](diagrams/04-variational-autoencoder.svg)

**Simple idea:** Instead of storing each input as one exact point, store it as a small fuzzy blob. The blobs overlap, so there are no empty gaps, and any point you pick decodes to something sensible.

**Analogy:** Pins on a map versus coloured splashes of paint: pins leave empty land between them; overlapping splashes cover the whole map.

- Why a plain autoencoder cannot generate: each input maps to one fixed vector, so the space is isolated islands with undefined gaps; sampling a gap gives noise or artefacts.
- VAE encoder outputs a recognition model $q(z \mid x)$: a Gaussian with mean $\mu$ and standard deviation $\sigma$. Decoder is the generative model $p(x \mid z)$.
- Objective: maximise the ELBO = reconstruction term minus $\mathrm{KL}(q(z \mid x) \,\|\, \mathcal{N}(0, I))$.
  - Reconstruction keeps the code informative.
  - KL pulls posteriors toward the standard Gaussian prior, giving compact, overlapping, centred codes (prevents memorising).
- Result: a continuous, complete latent space where small steps in $z$ give smooth changes in output.
- Reparameterisation trick: sampling is a random node with no gradient. Write $z = \mu + \sigma \cdot \epsilon$, $\epsilon \sim \mathcal{N}(0, I)$. Randomness moves into $\epsilon$ (no parameters), so gradients reach $\mu$ and $\sigma$.

| Property | Autoencoder | VAE |
| --- | --- | --- |
| Encoder output | One vector $z$ | Gaussian $q(z \mid x)$: $\mu$, $\sigma$ |
| Latent space | Islands with gaps | Overlapping, continuous |
| Random sample decodes to | Noise | Coherent output |
| Objective | Reconstruction | ELBO: reconstruction minus KL |

**Gotcha:** The trick does not remove randomness; it relocates it to $\epsilon$ so backpropagation can pass through $\mu$ and $\sigma$.

## VAE loss function

![ELBO as a lower bound made of reconstruction and KL terms](diagrams/05-vae-loss-elbo.svg)

**Simple idea:** What we really want to maximise cannot be computed, so we maximise a number that is guaranteed to be no bigger than it. Pushing that number up pushes the real one up too.

**Analogy:** You cannot measure a mountain's true height in fog, but you can measure a guaranteed-lower marker on its slope and keep climbing it.

- True goal: maximise marginal likelihood $p(x)$, which requires integrating over the whole latent space (intractable). The true posterior $p(z \mid x)$ is inaccessible as its denominator holds the same integral.
- Jensen's inequality gives a lower bound on $\log p(x)$: the ELBO. Maximising it tightens the gap to the true likelihood.
- Route: recognise the intractability, derive the bound, train encoder and decoder jointly by gradient ascent on it.

| Term | Measures | Prevents |
| --- | --- | --- |
| Reconstruction (BCE for images, or MSE) | Fidelity of $x$ vs reconstruction | Code too compressed to rebuild |
| KL to $\mathcal{N}(0, I)$ | Distance of posterior from prior | Isolated islands and gaps |
| Both (ELBO) | Bound on $\log p(x)$ | Both failures, at some cost to sharpness |

- Reparameterisation in three steps: problem (stochastic node blocks gradients), solution ($z = \mu + \sigma\epsilon$), result (end-to-end backprop).

**Gotcha:** The ELBO is a bound, not the likelihood. Drop either term and one of the two failures returns.

## Latent space exploration

![Latent interpolation and entangled versus disentangled dimensions](diagrams/06-latent-space-exploration.svg)

**Simple idea:** If the latent space is well organised, walking from one code to another gives a smooth morph, and turning one knob changes one thing.

**Analogy:** A mixing desk where each slider controls exactly one instrument, versus a tangled desk where every slider changes everything.

- Interpolation:
  - Linear: $z(t) = (1 - t)\,z_A + t\,z_B$; simplest, works in structured spaces.
  - Spherical (slerp): follows the manifold's curvature; more natural transitions.
  - Both need smoothness: each step in $z$ gives a gradual, meaningful change.
- Entangled: moving one dimension changes several attributes.
- Disentangled: each factor in its own independent dimension. Encouraged in VAEs and beta-VAEs by a heavier KL penalty, at the cost of reconstruction fidelity.
- Why it pays: controllability (edit age, lighting, pose cleanly), better downstream classification/clustering/transfer, interpretability.

| Operation | Entangled | Disentangled |
| --- | --- | --- |
| Move one dimension | Several attributes shift | One factor changes |
| Edit an attribute | Unrelated features degrade | Surgical control |
| Explain a dimension | No stable meaning | Statable factor |

**Gotcha:** Raising the KL weight (beta) buys disentanglement but lowers reconstruction quality.

## Applications of VAEs

![VAE uses in generation, drug discovery and anomaly detection](diagrams/07-vae-applications.svg)

**Simple idea:** All three uses rely on one thing: in a good latent space, distance means something.

**Analogy:** A city map where nearby streets really are close: you can wander to find a new cafe, or notice a street that does not belong.

- Image generation: sample for novel images; latent arithmetic (add a smile, change lighting, blend identities); augmentation for low-data regimes; generative art.
- Drug discovery: molecules in a continuous latent space; explore neighbourhoods of known actives, optimise toward properties (solubility, binding affinity), screen thousands of candidates in silico.
- Anomaly detection: train only on normal data; anomalies show high reconstruction loss. Used for fraud, quality control, medical imaging. A human-chosen threshold turns the error into a flag.

| Application | Uses the space for | Why VAE |
| --- | --- | --- |
| Generation | Sampling, latent arithmetic | No gaps decoding to noise |
| Drug discovery | Navigating toward a property | Needs continuity |
| Anomaly detection | Reconstruction failure | No anomalies ever shown |

**Gotcha:** Anomaly detection models only normal data; it works precisely when labelled faults are scarce.

## Quick recall
**Q:** What can a discriminative model never do? **A:** Generate; it learns a boundary, not the distribution.
**Q:** What does an autoencoder learn without a bottleneck? **A:** The identity mapping.
**Q:** Why is an autoencoder called unsupervised? **A:** The input is its own target, so no labels are used.
**Q:** Where do denoising and contractive autoencoders put the constraint? **A:** Denoising on the input; contractive on the encoder mapping (Jacobian norm).
**Q:** Why can a plain autoencoder not generate? **A:** Its latent space is isolated points with gaps that decode to noise.
**Q:** What are the two ELBO terms for? **A:** Reconstruction keeps the code informative; KL keeps the space smooth and overlapping.
**Q:** Why maximise the ELBO instead of $\log p(x)$? **A:** $p(x)$ needs an intractable integral; Jensen's inequality gives an optimisable lower bound.
**Q:** What does reparameterisation do? **A:** $z = \mu + \sigma\epsilon$ moves randomness to $\epsilon$ so gradients flow to $\mu$ and $\sigma$.

## One-line summary
Block the shortcut of copying and the network learns structure; encode distributions instead of points and that structure becomes a smooth, sampleable space trained through the ELBO and reparameterisation.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**1. Autoencoder Bottleneck — `NARROW`**
- **N**o identity shortcut (forces compression, not copying)
- **A**llows only essential structure to pass
- **R**econstructs $\hat{x} = g(z)$ from compact $z = f(x)$
- **R**educes dimensions (high-D input $\rightarrow$ low-D code)
- **O**wn input acts as the label (self-supervised MSE)
- **W**ithout it, the network just memorizes

**2. VAE Objective (ELBO) — `ELBO`**
- **E**xpectation of reconstruction (keeps $z$ informative)
- **L**ower bound on intractable $\log p(x)$ (via Jensen's inequality)
- **B**alances fidelity vs. smoothness (drop either term and it breaks)
- **O**verlapping Gaussians via $-\mathrm{KL}(q(z \mid x) \,\|\, \mathcal{N}(0, I))$

**3. Reparameterization Trick — `SHIFT`**
- **S**tochastic sampling blocks backprop gradients
- **H**and off randomness to $\epsilon \sim \mathcal{N}(0, I)$
- **I**solate parameters $\mu$ and $\sigma$ as deterministic nodes
- **F**ormula: $z = \mu + \sigma \cdot \epsilon$
- **T**rain end-to-end with standard gradient ascent

---

### Catchy Acronyms & Visual Hooks

| Concept | Acronym / Hook | Quick Memory Rule |
| --- | --- | --- |
| **4 AE Variants** | **U-S-D-C** (*"Use Smart Data Constraints"*) | **U**ndercomplete (width) · **S**parse (activations) · **D**enoising (input) · **C**ontractive (Jacobian) |
| **AE vs. VAE** | **Pins vs. Paint** | Plain AE = isolated **pins** (gaps = noise). VAE = overlapping **paint splashes** (smooth = generative) |
| **$\beta$-VAE Trade-off** | **Big $\beta$ = Better Breakup** | Higher KL weight $\beta$ $\rightarrow$ cleaner **disentanglement**, slightly blurrier **reconstruction** |
| **Latent Interpolation** | **L**ine vs. **S**phere | **L**erp = straight line; **S**lerp = curved manifold path |
| **VAE Applications** | **G-D-A** (*"Generate, Drug, Anomaly"*) | **G**eneration (sample) · **D**rug discovery (navigate) · **A**nomaly detection (high reconstruction error) |
