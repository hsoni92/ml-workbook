# Module 8: Autoencoders and Variational Autoencoders (VAEs)

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Seven topics in three parts, following the module's four lessons. Each part assumes the one before it.
- **Part A.** Generative modelling and the autoencoder · Lesson 1
  - **1.** Introduction to generative modelling: boundaries, distributions and latent space
  - **2.** Autoencoder architecture: the encoder, the bottleneck, the decoder and the loss
- **Part B.** Variants and the variational autoencoder · Lesson 2
  - **3.** Types of autoencoders: sparsity, corruption and the Jacobian penalty
  - **4.** Variational autoencoders: distributions over codes, the ELBO and reparameterisation
- **Part C.** The bound, the space and the applications · Lessons 3 and 4
  - **5.** VAE loss function: an intractable likelihood, and the bound that replaces it
  - **6.** Latent space exploration: interpolation, entanglement and disentangled factors
  - **7.** Applications: image generation, drug discovery and anomaly detection

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
Every model in this course so far has been handed an input and asked for a label. This module changes the
objective. A discriminative model learns the conditional probability of a label given an input, which is a question
about where a boundary falls and nothing more. A generative model learns the data distribution itself, which makes
it a strict superset: it can draw new instances and it can still classify.
The machinery that makes this tractable is the autoencoder, and its design is one deliberate obstruction. A layer too
narrow to pass the input through forces the network to discard everything but structure, supervised by nothing
except its own reconstruction error. Three variants move that obstruction elsewhere, to the activations, to the input,
and to the encoder mapping, and none of them fixes the limitation that matters: a latent space of isolated points
cannot be sampled from. The variational autoencoder closes it by encoding a distribution rather than a point, and
the rest of the module is the price of that: an intractable likelihood replaced by a bound, and a random node
rewritten so gradients can pass through it.

### Learning objectives
By the end of this module, you will be able to:
1. Separate a discriminative objective from a generative one, and say what a model holding the data distribution can do that a boundary never can.
2. Trace an autoencoder from input to reconstruction, and explain what the bottleneck forces the network to throw away.
3. Choose between sparse, denoising and contractive variants by the kind of robustness each constraint is buying.
4. Derive the Evidence Lower Bound as the answer to an intractable likelihood, and say what each of its two terms protects against.
5. Put a structured latent space to work for interpolation, controllable editing and reconstruction based anomaly detection.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | P of Y given X against P of X, latent spaces, the two stage pipeline the autoencoder | 1 · Generative modelling and | LO 1 |
| 2 | Encoder, bottleneck, decoder, and reconstruction loss as the only supervision                                                            the autoencoder | 1 · Generative modelling and | LO 2 |
| 3 | Sparse, denoising and contractive, and where each one puts the constraint                                                             autoencoder | 2 · Variants and the variational | LO 3 |
| 4 | Points against distributions, the ELBO, and the reparameterisation trick                                                                  autoencoder | 2 · Variants and the variational | LO 4 |
| 5 | The intractable integral, the bound, and the two terms pulling against each other | 3 · The bound and the space | LO 4 |
| 6 | Interpolation, entanglement, and what raising beta buys and costs | 3 · The bound and the space | LO 5 |
| 7 | Image generation, drug discovery and anomaly detection by reconstruction failure | 4 · Applications | LO 5 |

## Introduction to Generative Modelling

### Part A: Lesson 1
*Topic 1 of 7 · Serves learning objective 1*

### Discriminative models draw lines
The objective is the conditional probability of Y given X: given an input, what is the most likely class? Support vector
machines, logistic regression and most modern classifiers belong here, and the limitation follows from the objective
rather than from any weakness of the architecture. Such a model cannot generate new data; it can only
categorise inputs that already exist. What is learned is one surface separating class from class, and nothing new
can be drawn from a line.

### Generative models learn distributions
The objective here is the joint distribution of X and Y, or the full data distribution of X. Holding that makes it possible
to model how the data came to look the way it does, and so to sample entirely new, realistic instances. Classification
remains available as one operation among several, which is why this family is a strict superset. The picture to hold
is not a dividing line but a probability landscape.
> *TWO OBJECTIVES, AND WHAT EACH ONE MAKES POSSIBLE*
Question                            Discriminative                                      Generative
What is learned                     P of Y given X, the conditional probability         P of X, or P of X and Y, the distribution
of a label                                          itself
Mental picture                      A boundary separating one class from                A probability landscape that can be drawn
another                                             from
Can classify                        Yes, and only that                                  Yes, as one operation among several
Can generate                        No. Nothing new can be drawn from a line            Yes. Sampling is what defines the family
The latent space is what makes the right-hand column tractable thousands of pixels compressed into tens of meaningful dimensions,
compact enough to sample from and structured enough for the samples to mean something
*Figure 1.1 The two modelling objectives set against each other, and why the generative family is a strict superset rather than an alternative.*

### Why a latent space is necessary
A latent space is a lower-dimensional representation that removes redundancy while keeping structure, so that what
survives is the semantically significant part of high-dimensional data. Three properties follow. It is compact:
thousands of pixels become tens of meaningful dimensions. It is structured: similar inputs cluster, and smooth
interpolation between concepts becomes possible. And it is generative: sampling a point and decoding it produces
a new, realistic output.

### The two stage pipeline
Modern generative systems are built in two stages. In stage one, compression, an autoencoder maps raw high-
dimensional inputs into a compact, structured latent space, which cuts the computational load of everything
downstream. In stage two, generation, a process such as a diffusion model or an autoregressive model operates
directly on the latent codes, enabling fast synthesis of images, video and speech. This module is about stage one,
and about what has to be true of that space before stage two is worth attempting.

## Autoencoder Architecture

### 2      Autoencoder Architecture
*Topic 2 of 7 · Serves Learning Objective 2*

### A network trained to reconstruct its own input
An autoencoder learns what matters by compressing data and then recovering it. The input x passes through the
encoder, is compressed into the latent code z, and the decoder expands that code back out into the reconstruction
x-hat. No labels are supplied at any point. The difference between input and output is the training signal, a self-
supervised feedback loop that forces the network to extract only the essential structure.

### The encoder compresses reality
The encoder creates a lower-dimensional latent vector z equals f of x from a high-dimensional input, using
convolutional or dense layers with non-linear activations, and so behaves as a learnt compression function. Two
properties follow. Dimensionality reduction strips redundancy while retaining salient structure. Feature
extraction, through activations such as ReLU and sigmoid, captures abstract patterns a linear projection would
miss.
> *THREE PARTS, AND WHAT EACH ONE IS RESPONSIBLE FOR*
Part                       What it does                           Why it is there
Encoder                    z equals f of x, high dimension        Learns a compression function rather than applying a fixed
to low                                 one, so non-linear structure survives
Bottleneck                 The narrowest layer in the             Removes the identity mapping as an option. Without it the
network                                network copies the input and learns nothing
Decoder                    x-hat equals g of z, low               Tests whether the code kept enough. Noise is discarded
dimension to high                      because it could not fit through
Loss                       Mean squared error between x           The only supervision. The input is its own label, which is
and x-hat                              what makes the method unsupervised
Applications of the plain architecture feature extraction, image denoising, dimensionality reduction and unsupervised anomaly
detection, all of them downstream of one compressed representation
*Figure 1.2 The autoencoder taken apart, with the reason each component exists rather than only what it computes.*

### The bottleneck is the design, not a limitation
The bottleneck is the narrowest layer in the network and it is deliberate. Without it the model would simply learn the
identity mapping and understand nothing, because copying the input through is the shortest path to zero loss.
Narrowing the layer removes that path. The bottleneck is where the network's understanding lives, and it is the
most information dense layer in the architecture.

### The decoder, and the loss that teaches it
The decoder maps the compressed code back into the input space, x-hat equals g of z, expanding from narrow to
wide and typically mirroring the encoder in reverse. It reconstructs the core signal while discarding irrelevant noise,
and the closer x-hat is to x the better the latent representation has captured the data.
Training minimises a reconstruction loss, usually mean squared error for continuous inputs: the average squared
difference between x and x-hat across all n components. Every deviation raises the signal, which forces the encoder
to preserve only what is vital, and the input itself defines the target, so no labels are needed.

## Types of Autoencoders

### Part B: Lesson 2
*Topic 3 of 7 · Serves learning objective 3*

### One foundation, three places to put the constraint
Every variant rests on the same encoder, bottleneck and decoder. The encoder maps x to a compressed code h
equals f of x, the bottleneck constrains the dimension of h to be smaller than the dimension of x, and the decoder
reconstructs x prime equals g of h. What separates the variants is not the architecture but where the obstruction is
applied, and each choice buys a different kind of robustness.

### Sparse autoencoders constrain the activations
Even with an overcomplete hidden layer, wider than the input, sparsity constraints force most units to stay close to
zero for any given input. The loss becomes reconstruction error plus a penalty term omega of h, typically an L1
norm or a KL divergence from a target low activation rate. Only a handful of units fire for a given input, so the
model extracts meaningful, disentangled features instead of trivially memorising what it was shown.
> *FOUR VARIANTS, FOUR PLACES TO OBSTRUCT THE NETWORK*
Variant                         Where the constraint sits                     What it buys
Undercomplete                   The width of the hidden layer                 Compression. The identity mapping is unavailable
because the code is smaller than the input
Sparse                          How many units may fire, through an           Selective, high-level features, even when the
L1 or KL penalty                              hidden layer is wider than the input
Denoising                       The input, corrupted through C of x-          A representation anchored to the data manifold,
tilde given x                                 and generalisation that behaves like augmentation
Contractive                     The encoder mapping, through the              Codes that barely move off the manifold and still
Jacobian norm                                 respond along it
The shared refusal none of the four lets the network copy its input through. What differs is which kind of robustness the refusal is being
traded for
*Figure 2.1 The autoencoder variants arranged by where each one applies its constraint, rather than by architecture.*

### Denoising autoencoders constrain the input
The clean input x is corrupted through a conditional distribution C of x-tilde given x, using Gaussian noise, masking
or salt-and-pepper noise, before it reaches the encoder. The network is then asked for x rather than x-tilde. Learning
to recover the original from the damaged version forces the model onto the true data manifold, and in practice it
behaves like aggressive data augmentation or dropout applied at the input layer.

### Contractive autoencoders constrain the mapping
The regulariser here penalises the Frobenius norm of the encoder Jacobian, which measures how sensitive h is to
small changes in x. The effect is asymmetric and that is the point. Perturbations away from the data manifold
produce almost no change in the latent code, while movement along the manifold still does. The encoder
mapping is forced to be locally flat where the data does not live, so the representation resists noise without
becoming blind to genuine variation.

## Variational Autoencoders

### 4       Variational Autoencoders (VAEs)
*Topic 4 of 7 · Serves Learning Objective 4*

### Why a standard autoencoder cannot generate
A standard autoencoder maps each input to a single fixed vector. The resulting space is sparse and unorganised:
points cluster in isolated islands with nothing meaningful between them. Sampling a random point from the gaps
almost always produces noise or artefacts rather than a valid output. There is no guarantee of structure between
encoded points, no continuous manifold, and therefore no basis for generation.

### Mapping to distributions instead of points
The encoder learns a recognition model q of z given x: a Gaussian over z described by a mean and a standard
deviation. A latent code is drawn from that distribution, and the decoder learns the generative model p of x given z.
Because every input now covers a region rather than a point, the regions overlap and the gaps close.
> *WHAT CHANGES WHEN THE ENCODER OUTPUTS A DISTRIBUTION*
Property                          Standard autoencoder                           Variational autoencoder
Encoder output                    One fixed vector z per input                   A Gaussian q of z given x, a mean and a
standard deviation
Shape of the space                Isolated islands with undefined gaps           Overlapping regions forming a continuous
between them                                   manifold
Sampling a random point           Noise or artefacts, because the point          A coherent output, because there are no gaps
sits in a gap                                  left
Objective                         Reconstruction error alone                     ELBO: reconstruction minus KL divergence
from N of zero and one
Why the trick is needed at all a random draw has no gradient. Writing it as mu plus sigma times epsilon moves the randomness into
epsilon, which carries no parameters, leaving mu and sigma on a differentiable path
*Figure 2.2 The single substitution that turns an autoencoder into a generative model, and the two consequences that follow from it.*

### The ELBO, and the two forces inside it
Training maximises the Evidence Lower Bound: the reconstruction term minus the KL divergence. Reconstruction
forces the decoder to retain enough information to rebuild the input faithfully. KL divergence regularises the learned
posteriors toward a standard Gaussian prior, N of zero and one, preventing the model from memorising individual
inputs by forcing compact, overlapping, centred representations.
Together they produce the property that matters: a continuous, complete latent space in which small steps in z yield
smooth, meaningful transitions in the output, which is what makes face morphing, digit interpolation and controlled
generation possible at all.

### The reparameterisation trick
Sampling z from a normal distribution with mean mu and variance sigma squared is a stochastic node, and
gradients cannot flow through a random operation during backpropagation. The fix externalises the
randomness: write z as mu plus sigma times epsilon, with epsilon drawn from a standard normal. The draw is now a
deterministic, differentiable function of mu and sigma, gradients reach the encoder, and the model trains end to end.

## Vae Loss Function

### Part C: Lessons 3 and 4
*Topic 5 of 7 · Serves learning objective 4*

### Why direct optimisation fails
The true objective is to maximise the marginal likelihood p of x over all possible latent variables, and that requires
integrating over the entire latent space, which is mathematically intractable for complex high-dimensional
distributions. The true posterior p of z given x is inaccessible for the same reason, because its denominator contains
that same integral.
This is not a computational inconvenience that better hardware removes. It is why the objective in Topic 4 is a bound
rather than the quantity anyone actually wanted.

### The Evidence Lower Bound as a surrogate
Since log p of x cannot be maximised directly, a surrogate is maximised instead. Jensen's inequality bounds log p of
x from below, giving the Evidence Lower Bound, and maximising the ELBO tightens the gap between the
approximation and the true data likelihood. The route has three steps: recognise the likelihood as intractable,
derive the bound, then train the encoder and decoder jointly by gradient ascent on it.
> *THE OBJECTIVE, AND WHAT EACH HALF OF IT IS DEFENDING AGAINST*
Term                              What it measures                               The failure it prevents
Reconstruction                    Binary cross-entropy or mean squared           A code so compressed it no longer carries
error between x and its reconstruction         enough to rebuild the input
KL divergence                     Distance from q of z given x to the            Posteriors drifting into isolated islands, leaving
prior N of zero and the identity               gaps that decode to noise
Both together                     The Evidence Lower Bound on log p of           Neither failure, at the cost of some
x                                              reconstruction sharpness
Why a bound and not the thing itself p of x requires integrating over the whole latent space and p of z given x shares that integral in its
denominator. Jensen's inequality supplies a lower bound that can actually be optimised
*Figure 3.1 The two terms of the ELBO, read as the only two ways a latent space can fail rather than as a compromise between goals.*

### Two terms pulling in different directions
The reconstruction loss measures how faithfully the decoder recreates the input from a sampled latent vector. It is
implemented as binary cross-entropy for images, or mean squared error, and it forces the model to retain essential
features across the encode and decode cycle.
The KL divergence regulariser measures the distance between the learned posterior q of z given x and the
standard Gaussian prior, N of zero and the identity. It prevents over-fitting to specific points and keeps the space
smooth and organised. Remove either term and one of the two ways a latent space can fail is left open.

### Reparameterisation, in three steps
The problem: sampling z from q of z given x is a stochastic node, so gradients cannot flow through it. The solution:
rewrite the sample as z equals mu plus sigma times epsilon, where epsilon is drawn from N of zero and the identity
and acts as fixed external noise. The result: gradients now flow through mu and sigma cleanly, which enables full
end to end training of the encoder by standard backpropagation.

## Latent Space Exploration

### 6       Latent Space Exploration
*Topic 6 of 7 · Serves Learning Objective 5*

### The space, and why the bottleneck produces one
Every data point, an image, a sentence, a sound, lies on a complex high-dimensional manifold. The encoder
compresses an input x into a compact latent vector z and the decoder rebuilds the original from it, which forces the
model to keep only meaningful features. The bottleneck is intentional: pushing information through a narrow
channel is what produces an efficient, structured internal representation rather than a copy.

### Travelling through it
Linear interpolation, z of t equals one minus t times z A plus t times z B, is the simplest path and works well where
the space is structured. Spherical interpolation, or slerp, follows the curvature of the manifold and produces more
natural transitions. Both depend on a smoothness requirement that a well-trained model supplies: every step in z
should yield a gradual, perceptually meaningful change in the output.
> *WHAT A STRUCTURED SPACE ALLOWS, AND WHAT ENTANGLEMENT TAKES AWAY*
Operation                        Entangled representation                      Disentangled representation
Move one dimension               Several output attributes shift together      One factor changes and the rest hold still
Interpolate between codes        Works only where the space happens            Linear or spherical paths both stay
to be smooth                                  perceptually meaningful
Edit an attribute                Unrelated features degrade alongside          Surgical control over age, lighting or pose
the intended change
Explain the code                 No dimension has a stable meaning             Each dimension encodes a statable factor
How it is obtained, and what it costs a heavier KL penalty, as in a beta-VAE, pushes each dimension toward statistical independence.
Reconstruction fidelity is what pays for it
*Figure 3.2 Entangled and disentangled representations compared on the four operations a latent space is actually used for.*

### Entanglement is what limits control
In a standard autoencoder the features are entangled: changing one latent dimension alters several output
attributes at once, so nothing can be edited cleanly. Disentanglement isolates each generative factor into an
independent latent variable, which makes surgical control possible. VAEs and beta-VAEs encourage it by adding a
KL divergence penalty that pushes each dimension toward a statistically independent factor.

### Why disentanglement is worth the trade
Controllability: a single attribute such as age, lighting or pose can be edited without degrading image quality or
disturbing unrelated features. Downstream performance: independent latent features simplify classification,
clustering and transfer learning. Interpretability: it becomes possible to say precisely what each dimension of the
representation encodes, which is rarely true of a learned embedding.

## Applications of VAEs

### Part C: Lessons 3 and 4
Applications: Anomaly Detection, Image Generation, Drug
Discovery
*Topic 7 of 7 · Serves learning objective 5*

### Image generation and latent arithmetic
Because nearby points in a VAE latent space produce visually similar outputs, sampling from that space generates
novel but realistic images. Three uses follow. Latent arithmetic: shifting latent vectors manipulates features
smoothly, adding a smile, changing lighting or blending identities. Data augmentation: synthetic images extend
training sets and improve robustness in low-data regimes. Generative art: sampled outputs support creative
exploration and high-quality synthesis.

### Drug discovery as navigation
Molecules are encoded into a continuous latent space, which turns a vast discrete chemical space into something
that can be walked through. Three moves follow. Explore neighbourhoods: sample around known active
molecules to find structurally similar but chemically novel candidates. Property optimisation: navigate toward
regions satisfying desired properties such as solubility or binding affinity. Accelerated screening: generate
thousands of candidates in silico, cutting wet-lab cost and time.
> *THREE APPLICATIONS, ONE PROPERTY OF THE LATENT SPACE*
Application                    What it uses the space for                      Why a VAE rather than an autoencoder
Image generation               Sampling, and latent arithmetic on              A plain autoencoder has gaps, and a sampled
attributes                                      gap decodes to noise
Drug discovery                 Navigating from a known active                  Navigation needs continuity. A discrete chemical
compound toward a target property               space supplies none
Anomaly detection              Reconstruction failure as the signal,           A probabilistic encoder gives a reconstruction
with no anomalies ever shown                    probability rather than a raw error
The common requirement a space in which distance means something. Every property the module spent four lessons securing exists to
make that one sentence true
*Figure 4.1 The three application domains, each reduced to the property of the latent space it depends on.*

### Anomaly detection by reconstruction failure
VAEs are trained exclusively on normal data. At inference, anomalies reveal themselves through high
reconstruction loss, because the model cannot accurately reconstruct what it has never learned. Nothing about
the anomaly is modelled, which is exactly why the method works where labelled faults are scarce or do not exist.
Three settings put this to work. Fraud detection: flag transactions that deviate from established patterns of normal
behaviour. Quality control: identify defective products by abnormally high reconstruction error. Medical diagnosis:
detect rare pathologies in imaging where labelled anomalous examples are unavailable.

### What all three have in common
None of these applications required a new architecture, and none of them changed the encoder or the decoder.
What each one needed was a space in which distance means something, and that is the only object this module
has been building. VAEs remain a cornerstone of generative modelling precisely because that object is reusable.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*

### AUTOENCODERS AND VAEs
Stop the network copying its input, and whatever survives is a description of the data

### Part A: Generative Modelling and the Autoencoder · Lesson 1
> *TOPIC 1                                                             TOPIC 2*
Generative modelling                                                Autoencoder architecture
discriminative learns P of Y given X, a boundary only               encoder z equals f of x · decoder x-hat equals g of z
generative learns P of X, so sampling and classifying both          the bottleneck removes the identity mapping as an
follow                                                              option
latent space turns thousands of pixels into tens of                 mean squared error is the only supervision, so no labels
dimensions                                                          are needed

### Part B: Variants and the Variational Autoencoder · Lesson 2
> *TOPIC 3                                                             TOPIC 4*
Types of autoencoders                                               Variational autoencoders
sparse: an L1 or KL penalty on activations, even when               a point gives islands and gaps; a distribution closes
overcomplete                                                        them
denoising: corrupt the input, recover the clean version             ELBO equals reconstruction minus KL from N of zero and
contractive: penalise the Jacobian norm, flat off the               one
manifold                                                            z equals mu plus sigma epsilon moves the randomness out

### Part C: The Bound, the Space and the Applications · Lessons 3 and 4
TOPIC 5 TOPIC 6 TOPIC 7
VAE loss function                            Latent space exploration                     Applications
p of x needs an integral over the            linear interpolation, or slerp along         latent arithmetic · augmentation ·
whole latent space                           the curvature                                generative art
Jensen's inequality supplies a lower         entangled codes move several                 molecules as vectors, navigated
bound that can be optimised                  attributes at once                           toward a property
one term keeps the code informative,         beta-VAE buys disentanglement and            trained on normal data only,
the other keeps the space smooth             pays in reconstruction fidelity              anomalies reconstruct badly
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
The obstruction is the                       A point is a code, a                          The objective is a bound, not
method                                       distribution is a space                       the thing you wanted
Remove the bottleneck and the                Everything separating a VAE from              The marginal likelihood requires an
shortest path to zero loss is to copy        an autoencoder follows from what              intractable integral, so the ELBO
the input through and understand             the encoder is asked to output.               stands in for it, and the method
nothing. Sparse, denoising,                  Continuity, sampleability and                 only runs because a random draw
contractive and variational are four         controllable editing are one                  was rewritten as a fixed shape plus
answers to one question: where to            substitution seen from three                  external noise. Both are
put the obstruction.                         angles.                                       workarounds, and both are load
bearing.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Discriminative model | A model of P of Y given X. It learns where the boundary between classes falls and can only categorise inputs that already exist | 1 |
| Generative model | A model of P of X, or of P of X and Y. Holding the distribution makes sampling possible, and classification remains available as one operation among several | 1 |
| Latent space | A lower-dimensional representation that removes redundancy while keeping structure. Compact, structured and generative, which is what makes high- dimensional synthesis tractable | 1, 6 |
| Encoder · decoder | z equals f of x compresses the input into a latent code; x-hat equals g of z expands it back out. The decoder typically mirrors the encoder in reverse | 2 |
| Bottleneck | The narrowest layer in the network, placed deliberately. Without it the model learns the identity mapping, because copying the input is the shortest path to zero loss | 2 |
| Reconstruction loss | The quantified discrepancy between an input and its reconstruction, usually mean squared error. The only supervision an autoencoder receives, which is what makes it self-supervised | 2, 5 |
| Sparse autoencoder | Keeps a wide hidden layer and adds a penalty, an L1 norm or a KL divergence from a low target activation rate, so only a handful of units fire for any input | 3 |
| Denoising autoencoder | Corrupts the input through C of x-tilde given x, then asks for the clean version back. Behaves like aggressive augmentation and anchors the representation to the data manifold | 3 |
| Contractive autoencoder | Penalises the Frobenius norm of the encoder Jacobian, so the code barely moves for perturbations off the manifold and still responds to movement along it | 3 |
| Recognition model | q of z given x, the Gaussian the encoder of a VAE outputs in place of a point. A learned approximation to the true posterior, which is itself inaccessible | 4, 5 |
| Evidence Lower Bound | The surrogate objective that replaces the intractable log p of x. Reconstruction minus the KL divergence, maximised jointly over encoder and decoder | 4, 5 |
| KL divergence term | Pulls each learned posterior toward the standard Gaussian prior, N of zero and the identity, which closes the gaps that would otherwise decode to noise | 4, 5 |
| Reparameterisation trick | Rewriting a random draw as z equals mu plus sigma times epsilon, with epsilon external noise. Moves the randomness off the gradient path so the encoder can be trained | 4, 5 |
| Marginal likelihood | p of x, the quantity actually wanted. Computing it means integrating over the entire latent space, which is intractable, and the true posterior inherits the same integral | 5 |
| Interpolation · slerp | Linear interpolation takes the straight path between two codes; spherical interpolation follows the curvature of the manifold and gives more natural transitions | 6 |
| Disentanglement · beta-VAE | Isolating each generative factor into an independent latent dimension, encouraged by a heavier KL penalty. Bought at the cost of reconstruction fidelity | 6 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** A model learns P of Y given X. Name one thing it can never do, and say why.
> It can never generate. The objective is a boundary between classes, and nothing new can be drawn from a line. Only a
> model that holds the data distribution can sample from it. Topic 1
**Q2.** Remove the bottleneck from an autoencoder. What does the network learn?
> The identity mapping. Copying the input straight through drives the reconstruction loss to zero, so without a layer too
> narrow to pass the input the network has no reason to represent anything at all. Topic 2
**Q3.** What supervises an autoencoder, and why is the method still called unsupervised?
> The reconstruction loss, usually mean squared error between x and x-hat. It is unsupervised because the input itself
> defines the target, so no labels are needed. Topic 2
**Q4.** A sparse autoencoder has a hidden layer wider than its input. How is it still constrained?
> Through the activations rather than the width. A penalty term, an L1 norm or a KL divergence from a low target
> activation rate, keeps most units near zero for any given input. Topic 3
**Q5.** A denoising and a contractive autoencoder both resist noise. Where does each apply its constraint?
> The denoising autoencoder constrains the input, corrupting it and asking for the clean version back. The contractive
> autoencoder constrains the mapping, penalising the Jacobian norm so the code is flat off the manifold. Topic 3
**Q6.** Sample a random point from a trained standard autoencoder's latent space and decode it. What comes out?
> Noise or artefacts. Each input was mapped to a fixed point, so the space is isolated islands with undefined gaps, and a
> sampled gap carries no meaning the decoder can express. Topic 4
**Q7.** What does the KL term in the ELBO do, and what fails without it?
> It pulls each posterior toward N of zero and the identity, forcing compact, overlapping, centred representations. Without
> it the posteriors drift apart and the gaps between them return, which is exactly the failure a VAE exists to fix. Topic 4, 5
**Q8.** Why is the ELBO maximised rather than log p of x itself?
> Because log p of x requires integrating over the entire latent space, which is intractable, and the true posterior shares
> that integral in its denominator. Jensen's inequality supplies a lower bound that can be optimised instead. Topic 5
**Q9.** Gradients will not flow through a sampling step. What is the fix, in one line?
> Write the draw as z equals mu plus sigma times epsilon, with epsilon drawn from a standard normal. The randomness
> now sits in epsilon, which carries no parameters, leaving mu and sigma on a differentiable path. Topic 5
**Q10.** One latent dimension is moved and three attributes of the output change. Name the problem and the remedy.
> The representation is entangled. A heavier KL penalty, as in a beta-VAE, pushes each dimension toward a statistically
> independent factor, and reconstruction fidelity is what pays for it. Topic 6
**Q11.** A VAE flags a manufacturing defect it was never shown. How?
> It was trained only on normal data, so it cannot express the defect in the vocabulary it learned. The reconstruction error
> is high, and a threshold chosen by a person turns that error into a flag. Topic 7
