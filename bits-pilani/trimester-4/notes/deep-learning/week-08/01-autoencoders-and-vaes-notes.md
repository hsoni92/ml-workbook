# Week 8: Autoencoders and Variational Autoencoders (VAEs)

## Where this fits
Every model so far in the course took an input and produced a label or a prediction. Week 7 ended with Vision Transformers classifying images. This week changes the goal: instead of asking "which class is this?", we ask "what does this kind of data look like, and can we make more of it?" That is generative modelling.

The tool for this week is the autoencoder, a network that squeezes its input through a narrow layer and rebuilds it. Squeezing forces it to learn a compact description of the data, called a latent space. A plain autoencoder learns a space that is good for compression but not for generating new data, and the variational autoencoder (VAE) repairs exactly that. Week 9 then takes a different route to generation, adversarial training with GANs, and Week 10 returns to latent spaces with diffusion models.

**Running example:** a collection of $28 \times 28$ handwritten digit images (784 pixels each; an illustrative dataset). We compress each one to a handful of numbers, rebuild it, then ask what happens if we pick a point in that compressed space and decode it.

## What you will learn
- Separate a discriminative objective from a generative one, and say what a latent space is for.
- Trace an autoencoder from input to reconstruction and explain why the bottleneck is the whole design.
- Choose between sparse, denoising and contractive variants by where each puts its constraint.
- Explain how a VAE encodes distributions instead of points, derive the ELBO as the answer to an intractable likelihood, and use the reparameterisation trick.
- Use a structured latent space for interpolation, controllable editing, generation, drug discovery and anomaly detection.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Discriminative model | Learns $P(Y \mid X)$: the label given the input | A digit classifier |
| Generative model | Learns the data distribution, so it can sample new data | A model that draws new digits |
| Latent space | A small, structured representation that keeps what matters and drops redundancy | 10 numbers instead of 784 pixels |
| Encoder / decoder | Network that compresses / network that rebuilds | $f$ and $g$ |
| Bottleneck | The narrowest layer, which holds the latent code | The 10-number layer |
| Reconstruction | The decoder's output $\hat{x}$, compared with the input $x$ | A rebuilt digit |
| Manifold | The thin region of input space where real data actually lies | Valid digit images |
| Posterior $q(z \mid x)$ | The encoder's distribution over codes for an input | Gaussian with mean $\mu$, std $\sigma$ |
| Prior | The distribution we want codes to follow | $\mathcal{N}(0, I)$ |
| KL divergence | A measure of how far one distribution is from another | $q(z \mid x)$ vs prior |
| ELBO | Evidence Lower Bound: the trainable lower bound on $\log p(x)$ | Reconstruction minus KL |
| Disentangled | Each latent dimension controls one independent factor | One slider for stroke thickness |

## Part 1: Generative modelling and why a latent space helps

A **discriminative** model learns the conditional probability $P(Y \mid X)$: given an input, the most likely class. Support vector machines, logistic regression and most modern classifiers belong here. What it learns is a boundary between classes, and nothing new can be drawn from a line. A **generative** model learns the joint distribution $P(X, Y)$ or the full data distribution $P(X)$. That lets it model how the data came to look the way it does and sample new, realistic instances. It can still classify, so it is a strict superset of the discriminative family.

![Discriminative decision boundary versus generative probability landscape](diagrams/01-generative-vs-discriminative.svg)

| Question | Discriminative | Generative |
| --- | --- | --- |
| What is learned | $P(Y \mid X)$ | $P(X)$ or $P(X, Y)$ |
| Mental picture | A boundary | A probability landscape |
| Can classify | Yes, and only that | Yes, as one operation among several |
| Can generate | No | Yes |

Modelling raw digits means modelling 784 numbers at once, which is hard. The way out is a **latent space**: a lower-dimensional representation that removes redundancy while keeping structure. It has three useful properties:

- **Compact:** thousands of pixels become tens of dimensions.
- **Structured:** similar inputs cluster, and smooth interpolation between concepts is possible.
- **Generative:** sampling a point and decoding it produces a new, realistic output.

Modern systems use two stages. Stage one, compression: an autoencoder maps raw inputs into a compact latent space, cutting the cost of everything after it. Stage two, generation: a diffusion model or autoregressive model works on the latent codes. This week is stage one, and what must be true of the space before stage two is worth attempting. The next part builds the compressor.

## Part 2: The autoencoder

An autoencoder is a network trained to reconstruct its own input. The input $x$ goes through the **encoder** to a latent code $z$, and the **decoder** expands $z$ into the reconstruction $\hat{x}$. No labels are supplied. The gap between input and output is the training signal, so the method is self-supervised.

![Encoder, bottleneck, decoder and reconstruction loss](diagrams/02-autoencoder-architecture.svg)

```mermaid
flowchart LR
X[Input x] --> E[Encoder f]
E --> Z[Latent z: bottleneck]
Z --> D[Decoder g]
D --> XH[Reconstruction x-hat]
XH -.->|MSE vs x| X
```

| Part | What it does | Why it is there |
| --- | --- | --- |
| Encoder | $z = f(x)$, high dimension to low, using convolutional or dense layers with non-linear activations (ReLU, sigmoid) | Learns a compression that keeps non-linear structure a linear projection would miss |
| Bottleneck | The narrowest layer | Removes the identity mapping as an option |
| Decoder | $\hat{x} = g(z)$, typically mirroring the encoder | Tests whether the code kept enough; noise that cannot fit through is discarded |
| Loss | Mean squared error (MSE) between $x$ and $\hat{x}$ | The only supervision; the input is its own label |

$$\mathcal{L} = \frac{1}{n}\sum_{i=1}^{n}(x_i - \hat{x}_i)^2$$

**Why the bottleneck is the design.** If every layer were wide, the network would learn the identity mapping, because copying the input through is the shortest path to zero loss, and it would understand nothing. Narrowing one layer removes that path. The bottleneck is the most information-dense layer, and it is where the network's understanding lives.

**Small numeric check of the loss.** Take three pixels with $x = (1, 0, 2)$ and $\hat{x} = (0.8, 0.1, 1.5)$. The differences are $0.2, -0.1, 0.5$, the squares are $0.04, 0.01, 0.25$, and the mean is $0.30 / 3 = 0.10$. Every deviation raises the loss, so the encoder must keep what is vital.

Uses of the plain architecture: feature extraction, denoising, dimensionality reduction and unsupervised anomaly detection. The narrowness is one way of blocking copying. Part 3 shows three others.

## Part 3: Other ways to stop the network cheating

All variants share the encoder, bottleneck and decoder: $h = f(x)$, the dimension of $h$ is smaller than that of $x$ (undercomplete), and $x' = g(h)$. What separates them is where the obstruction is applied, and each placement buys a different robustness.

![Undercomplete, sparse, denoising and contractive autoencoders](diagrams/03-autoencoder-types.svg)

- **Sparse autoencoder.** The hidden layer may even be wider than the input, but a penalty $\Omega(h)$ (an L1 norm, or a KL divergence from a low target activation rate) keeps most units near zero. Few units fire for any one input, so features are selective and disentangled rather than memorised.
- **Denoising autoencoder.** The input is corrupted through $C(\tilde{x} \mid x)$ (Gaussian noise, masking, salt-and-pepper noise), and the network must output the clean $x$, not $\tilde{x}$. This anchors the model to the data manifold and acts like aggressive augmentation or dropout at the input layer. In our digits, smudge a few pixels and ask for the clean digit.
- **Contractive autoencoder.** The loss penalises the Frobenius norm of the encoder Jacobian, which measures how sensitive $h$ is to small changes in $x$. Moves off the manifold barely change the code, while moves along it still do. The representation resists noise without becoming blind to real variation.

| Variant | Constraint sits on | What it buys |
| --- | --- | --- |
| Undercomplete | Width of the hidden layer | Compression; no identity mapping |
| Sparse | Activations (L1 or KL penalty) | Selective, high-level features, even when overcomplete |
| Denoising | The input, via $C(\tilde{x} \mid x)$ | Manifold-anchored; generalises like augmentation |
| Contractive | Encoder mapping, via the Jacobian norm | Flat off the manifold, sensitive along it |

None of these four fixes one problem: the latent space is still a set of points with nothing guaranteed between them. That is what the VAE addresses.

## Part 4: Variational autoencoders

**Why a plain autoencoder cannot generate.** It maps each input to one fixed vector. The latent space becomes isolated islands with nothing meaningful between them. Pick a random point in a gap and decoding it almost always gives noise or artefacts. There is no continuous manifold, hence no basis for generation.

**The VAE fix: encode a distribution.** The encoder outputs a recognition model $q(z \mid x)$, a Gaussian described by a mean $\mu$ and a standard deviation $\sigma$. A code is drawn from it, and the decoder is the generative model $p(x \mid z)$. Each input now covers a region rather than a point, so regions overlap and gaps close. Think of pins on a map versus overlapping paint splashes: pins leave empty land, splashes cover it.

![VAE encoder outputs mu and sigma, reparameterised sampling and latent space](diagrams/04-variational-autoencoder.svg)

| Property | Autoencoder | VAE |
| --- | --- | --- |
| Encoder output | One fixed vector $z$ | Gaussian $q(z \mid x)$: $\mu$, $\sigma$ |
| Latent space | Isolated islands with gaps | Overlapping regions, a continuous manifold |
| A random sample decodes to | Noise or artefacts | A coherent output |
| Objective | Reconstruction error alone | ELBO: reconstruction minus KL |

**The two forces in the objective.** Training maximises the ELBO: a reconstruction term minus $\mathrm{KL}\big(q(z \mid x) \,\|\, \mathcal{N}(0, I)\big)$. Reconstruction makes the decoder keep enough information to rebuild the input. The KL term pulls each posterior toward the standard Gaussian prior, giving compact, overlapping, centred codes and preventing the model from memorising individual inputs. Together they produce a continuous, complete latent space where a small step in $z$ gives a smooth change in the output, which is what makes digit interpolation and face morphing possible.

**The reparameterisation trick.** Drawing $z$ from $\mathcal{N}(\mu, \sigma^2)$ is a random node, and gradients cannot flow through a random operation during backpropagation. The fix moves the randomness outside:

$$z = \mu + \sigma \cdot \epsilon, \qquad \epsilon \sim \mathcal{N}(0, I)$$

$\epsilon$ is fixed external noise with no parameters, so $z$ becomes a differentiable function of $\mu$ and $\sigma$. Example: if the encoder gives $\mu = 2$, $\sigma = 0.5$ and the draw is $\epsilon = 0.6$, then $z = 2 + 0.5 \times 0.6 = 2.3$. Gradients reach $\mu$ and $\sigma$, and the encoder trains end to end. The trick does not remove the randomness; it relocates it.

Next: where the ELBO comes from, and why it is a bound.

## Part 5: The VAE loss function

The true goal is to maximise the marginal likelihood $p(x)$, which needs an integral over the entire latent space. That is intractable for complex, high-dimensional distributions. The true posterior $p(z \mid x)$ is out of reach for the same reason, since its denominator contains that same integral. Better hardware does not remove this; it is why the training objective is a bound.

![ELBO as a lower bound made of reconstruction and KL terms](diagrams/05-vae-loss-elbo.svg)

Since $\log p(x)$ cannot be maximised directly, a surrogate is maximised. Jensen's inequality bounds $\log p(x)$ from below, giving the Evidence Lower Bound (ELBO); raising the ELBO tightens the gap to the true likelihood. The route has three steps: recognise the likelihood as intractable, derive the bound, then train the encoder and decoder jointly by gradient ascent on it.

| Term | What it measures | Failure it prevents |
| --- | --- | --- |
| Reconstruction (binary cross-entropy for images, or MSE) | Fidelity of the reconstruction to $x$ | A code so compressed it cannot rebuild the input |
| KL to $\mathcal{N}(0, I)$ | Distance of $q(z \mid x)$ from the prior | Posteriors drifting into isolated islands with gaps |
| Both (ELBO) | The bound on $\log p(x)$ | Both failures, at some cost to sharpness |

Drop either term and one failure returns. Reconstruction alone gives a plain autoencoder; KL alone gives codes that ignore the input. The reparameterisation trick is the third piece: stochastic node blocks gradients (problem), $z = \mu + \sigma\epsilon$ (solution), end-to-end backpropagation (result). With a trained space in hand, we can explore it.

## Part 6: Exploring the latent space

Every data point lies on a complex high-dimensional manifold. The encoder compresses it into a latent vector and the decoder rebuilds it, which forces the model to keep only meaningful features.

![Latent interpolation and entangled versus disentangled dimensions](diagrams/06-latent-space-exploration.svg)

**Interpolation.** To morph one digit into another, encode both, move between the codes, and decode each step.
- Linear: $z(t) = (1 - t)\,z_A + t\,z_B$. Example: $z_A = (0, 4)$, $z_B = (10, 0)$, $t = 0.25$ gives $0.75 \times (0,4) + 0.25 \times (10,0) = (2.5, 3)$.
- Spherical (slerp): follows the manifold's curvature and gives more natural transitions.
- Both need smoothness: each step in $z$ must give a gradual, meaningful change, which a well-trained VAE supplies.

**Entanglement.** In a standard autoencoder, changing one latent dimension alters several output attributes at once, so nothing can be edited cleanly. **Disentanglement** puts each generative factor in its own independent dimension. VAEs and beta-VAEs encourage it with a heavier KL penalty that pushes dimensions toward statistical independence.

| Operation | Entangled | Disentangled |
| --- | --- | --- |
| Move one dimension | Several attributes shift together | One factor changes |
| Interpolate | Works only where the space happens to be smooth | Linear or spherical paths stay meaningful |
| Edit an attribute | Unrelated features degrade | Surgical control (age, lighting, pose) |
| Explain a dimension | No stable meaning | A statable factor |

Why it is worth the trade: controllability, better downstream classification, clustering and transfer learning, and interpretability. The price is reconstruction fidelity: a larger KL weight $\beta$ gives cleaner disentanglement and blurrier reconstructions.

## Part 7: Applications

![VAE uses in generation, drug discovery and anomaly detection](diagrams/07-vae-applications.svg)

All three applications depend on one property: in a good latent space, distance means something.

- **Image generation.** Nearby points decode to similar images, so sampling gives novel, realistic ones. Latent arithmetic shifts features smoothly (add a smile, change lighting, blend identities). Synthetic images augment small training sets. Sampled outputs support generative art.
- **Drug discovery.** Molecules are encoded into a continuous latent space, turning a vast discrete chemical space into something that can be walked through. Sample around known active molecules for structurally similar but novel candidates, move toward regions with desired properties (solubility, binding affinity), and generate thousands of candidates in silico, cutting wet-lab cost and time.
- **Anomaly detection.** Train only on normal data. At inference, anomalies give high reconstruction loss because the model never learned them. A human-chosen threshold turns the error into a flag. Nothing about the anomaly is modelled, so it works when labelled faults are scarce: fraud detection, quality control, rare pathologies in medical imaging.

| Application | Uses the space for | Why a VAE rather than a plain autoencoder |
| --- | --- | --- |
| Generation | Sampling and latent arithmetic | A sampled gap decodes to noise in a plain autoencoder |
| Drug discovery | Navigating toward a property | Navigation needs continuity |
| Anomaly detection | Reconstruction failure as the signal | No anomalies are ever shown; the probabilistic encoder gives a reconstruction probability rather than a raw error |

None of these needed a new architecture; each needed a space where distance means something.

## How the pieces connect

```mermaid
flowchart LR
A[Generative goal] --> B[Autoencoder: bottleneck]
B --> C[Variants: sparse, denoising, contractive]
B --> D[Limit: islands and gaps]
D --> E[VAE: distributions, ELBO, reparameterisation]
E --> F[Smooth, disentangled space]
F --> G[Generation, drugs, anomalies]
```

## Common mistakes
- Saying discriminative and generative models differ in architecture. They differ in objective: boundary versus distribution.
- Believing an autoencoder without a bottleneck learns something useful. It learns the identity.
- Treating sparse autoencoders as narrow. They are constrained through activations and can be overcomplete.
- Thinking the ELBO is the likelihood. It is a lower bound; dropping a term brings back one of the two failures.
- Thinking reparameterisation removes randomness. It moves it to $\epsilon$.
- Raising $\beta$ and expecting free gains. Disentanglement costs reconstruction quality.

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
