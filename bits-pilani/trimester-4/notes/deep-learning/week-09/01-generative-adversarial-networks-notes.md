# Week 9: Generative Adversarial Networks (GANs)

## Where this fits
Week 8 generated data by modelling the distribution explicitly: a VAE replaces an intractable likelihood with a bound, and pays for that tractability with blurrier samples. This week takes the opposite route. A Generative Adversarial Network (GAN) never writes the distribution down. Two networks are set against each other: a Generator that turns random noise into samples, and a Discriminator that tries to tell those samples from real data. Neither is told what a good sample looks like; the competition does the work.

That makes the Discriminator the interesting part: it is the loss function, and it is a loss function that learns. The idea rests on game theory, so we start there. We then build the training loop, look at the three ways it fails and the distance (Earth Mover) that fixes the deepest failure, and finish with designs that add structure and control. Week 10 moves to diffusion models, another way to generate.

**Running example:** generating handwritten digit images, as in Week 8. A forger (Generator) learns to draw digits; a detective (Discriminator) learns to spot forgeries. Every variant below is a change to this forger-and-detective setup.

## What you will learn
- Define a two-player zero-sum game, and say what maximin, minimax and a Nash equilibrium guarantee.
- Write the adversarial objective and trace one training cycle, naming which network is frozen at each step.
- Explain vanishing gradients, mode collapse and oscillation as consequences of the objective, not coding faults.
- Explain why Earth Mover distance gives gradients where Jensen-Shannon divergence does not, and what the 1-Lipschitz constraint costs.
- Choose between DCGAN, conditional GAN, CycleGAN, InfoGAN and BiGAN by the control or representation each buys.

## Key terms

| Term | Plain meaning | Example |
| --- | --- | --- |
| Generator $G$ | Maps noise $z$ to a sample in one forward pass | Noise to a digit image |
| Discriminator $D$ | Outputs a score $D(x)$: near 1 real, near 0 fake | The detective |
| Latent code $z$ | Random noise vector from a simple prior | 100 random numbers |
| Zero-sum game | One player's gain is exactly the other's loss | The two payoffs in a cell add to 0 |
| Nash equilibrium | A state where nobody gains by changing strategy alone | $D(x) = 0.5$ everywhere |
| Mode | One distinct type of output in the data | Each digit class |
| Mode collapse | $G$ covers only a few modes | Draws only 1s |
| JS divergence | A distance that measures overlap of two distributions | Vanilla GAN's hidden objective |
| Earth Mover (Wasserstein) distance | Minimum cost of moving one distribution into another | Moving piles of earth |
| Critic | A WGAN's Discriminator, outputting a continuous score | Score, not probability |
| 1-Lipschitz | Output changes no faster than input changes (slope at most 1) | Required of the Critic |

## Part 1: The game behind a GAN

A game is a framework for strategic interaction in which your outcome depends not only on your choice but on what your opponent chooses at the same moment. In normal form it is a payoff matrix: one player picks a row, the other a column, and the cell gives the payoffs. A **zero-sum** game is one where the two numbers in each cell sum to zero, so the conflict is purely adversarial and cooperation is impossible.

![Payoff matrix of a zero-sum game showing maximin, minimax and the saddle point](diagrams/01-minimax-game.svg)

Assume the opponent plays optimally against you. Two strategies follow:
- **Maximin:** for each of your choices find the worst the opponent can force, then pick the choice whose worst case is best.
- **Minimax:** for each of the opponent's choices find their strongest outcome, then play to minimise the best of those.

**Worked example (illustrative).** Row player's payoffs (the column player gets the negative):

| | Col 1 | Col 2 | Row minimum |
| --- | --- | --- | --- |
| Row 1 | 3 | -1 | -1 |
| Row 2 | 2 | 1 | 1 |
| Column maximum | 3 | 1 | |

Maximin: the best row minimum is $\max(-1, 1) = 1$ (Row 2). Minimax: the smallest column maximum is $\min(3, 1) = 1$ (Col 2). Both equal 1, and the cell (Row 2, Col 2) is the saddle point. The shared number is the Value of the Game.

That equality is von Neumann's **Minimax Theorem**: in every finite two-player zero-sum game, the maximin value equals the minimax value. Where no saddle point exists in pure strategies, mixed (randomised) strategies always supply one. A **Nash equilibrium** is a strategy profile where no player can improve by deviating alone. In two-player zero-sum games the pair of minimax strategies is a Nash equilibrium, so two networks playing defensively against each other have a stable outcome to head towards.

| Result | What it says | Use for GANs |
| --- | --- | --- |
| Zero-sum | Payoffs in each cell sum to 0 | One network's gain is the other's loss |
| Maximin / minimax | Raise your worst case / cap the opponent's best case | The two directions $D$ and $G$ move |
| Minimax Theorem | The two values are equal | An optimal strategy exists |
| Nash equilibrium | No one gains by deviating alone | A stable training target |

Maximin and minimax are different strategies; the theorem says their values coincide. With this target defined, the next part builds the two players.

## Part 2: The GAN algorithm

A GAN works by analysis by synthesis: model the data distribution $P(x)$ well enough to generate convincing samples from scratch. The forger and the detective push each other: as the detective sharpens, the forger must adapt, and neither is handed a definition of realism.

![GAN training loop: noise to generator, fake and real samples to discriminator, with update paths](diagrams/02-gan-loop.svg)

**Generator $G$.** Its only goal is to produce samples indistinguishable from real data, starting from a latent code $z$. It needs no invertibility, so the mapping from low-dimensional noise to high-dimensional data can be as expressive as the architecture allows, and it runs in a single forward pass, which makes sampling fast.

**Discriminator $D$.** It classifies a sample and returns a scalar $D(x)$: near 1 means confidently real, near 0 means fake. Its important role is as an adaptive, learned loss. A static metric such as MSE runs out of useful things to say; a learned critic keeps finding the next weakness as $G$ improves.

**The objective.** The interaction is a zero-sum game:

$$\min_G \max_D V(D, G) = \mathbb{E}_{x}\big[\log D(x)\big] + \mathbb{E}_{z}\big[\log\big(1 - D(G(z))\big)\big]$$

The first term is the log-probability that $D$ labels real data correctly; the second that it catches fakes. Numeric feel (natural log): if $D(x) = 0.9$ on a real sample and $D(G(z)) = 0.1$ on a fake, then $V = \ln 0.9 + \ln 0.9 \approx -0.21$, close to the maximum of 0 for $D$. At the equilibrium where $D = 0.5$ everywhere, $V = 2\ln 0.5 \approx -1.39$: $D$ is reduced to guessing.

**One training cycle.** Only one network is updated at a time; the other is frozen so it acts as a stable loss.

| Step | Frozen | What happens |
| --- | --- | --- |
| 1 | $G$ | Show $D$ a batch of real and fake samples |
| 2 | $G$ | Update $D$ to maximise the objective (ordinary classification for one step) |
| 3 | $D$ | Pass fresh noise $z$ through $G$ |
| 4 | $D$ | Update $G$ to minimise the second term, pushing $D(G(z))$ toward 1; the gradient reaches $G$ through the frozen $D$ |

```mermaid
flowchart LR
Z[Noise z] --> G[Generator]
G --> F[Fake sample]
R[Real sample] --> D[Discriminator]
F --> D
D --> S[Real or fake score]
S -.->|update D| D
S -.->|update G via frozen D| G
```

Theoretical equilibrium is $D(x) = 0.5$ for every input, the Nash equilibrium of Part 1 expressed as an output. Training rarely gets there, as the next part shows.

## Part 3: Why training fails

The two networks optimise completely opposed objectives, so any slight imbalance in their strengths can break learning. The three failures below come from the minimax objective itself, not from implementation mistakes.

![Vanishing gradients, mode collapse and oscillation with their fixes](diagrams/03-training-failures.svg)

- **Vanishing gradients.** Early on, $G$'s outputs are chaotic, so $D$ quickly becomes very accurate and labels fakes with near certainty. As $D(G(z)) \to 0$ the cross-entropy gradient saturates and flattens, leaving $G$ almost no learning signal. The fix is to change the objective: Wasserstein loss.
- **Mode collapse.** If $G$ finds one output that reliably fools the current $D$, it may stop exploring and over-optimise that blind spot. Empirical studies report up to 72% of data modes dropped (in our digits, perhaps only drawing 1s). Countermeasures: unrolled GANs, where $G$ accounts for $D$'s future states so the blind spot stops paying; and minibatch discrimination, where $D$ judges a batch together so lack of variety is visible.
- **Oscillation.** The networks chase each other around the loss landscape. Simultaneous minimax is hard for standard gradient descent because neither network has a fixed loss surface; each update destabilises the other. Countermeasures: input noise injection (smooths $D$'s gradients), spectral normalisation (penalises extreme weights to cap $D$'s capacity), and unrolled GANs.

| Failure | Mechanism | Countermeasure |
| --- | --- | --- |
| Vanishing gradients | $D$ too confident; $D(G(z)) \to 0$; cross-entropy saturates | Wasserstein loss |
| Mode collapse | $G$ exploits one output that fools current $D$ | Unrolled GANs; minibatch discrimination |
| Oscillation | No fixed loss surface | Input noise; spectral normalisation; unrolled GANs |

Since all three follow from the objective, the fix that matters most is a change of objective rather than better code. That fix is next.

## Part 4: Wasserstein GANs

A vanilla GAN effectively minimises the Jensen-Shannon (JS) divergence between real and generated distributions. Early in training the two have non-overlapping supports, and on disjoint supports JS saturates to a constant, so the gradient is zero and $G$ receives no signal. That single fact accounts for the stalling and for $G$ exploiting narrow cracks.

![JS divergence flattens while Earth Mover distance keeps a gradient as two distributions move apart](diagrams/04-wasserstein.svg)

**Earth Mover distance.** Picture two piles of earth. The distance is the minimum total cost of moving and reshaping one into the other, where cost is the amount of earth times the distance it travels. Overlap says "zero" however close the piles get; transport cost shrinks as they approach. Because it measures transport, not statistical overlap, it is always differentiable, giving a smooth gradient even when the distributions are fully separate.

**Duality and the Critic.** Computing the exact transport plan in high dimensions is intractable. Kantorovich-Rubinstein duality avoids it: maximise the expected score difference between real and generated samples. The binary Discriminator becomes a **Critic** that outputs a continuous score instead of a probability. The duality only holds if the Critic is 1-Lipschitz.

**Enforcing 1-Lipschitz.** The original WGAN used weight clipping, which caused severe optimisation bottlenecks. WGAN-GP replaces it with a gradient penalty: penalise the Critic whenever its gradient norm departs from 1, measured at points sampled uniformly along straight lines between real and generated pairs, with penalty coefficient $\lambda$ typically 10.

| Property | JS divergence | Earth Mover distance |
| --- | --- | --- |
| Measures | Statistical overlap | Cost of transporting one distribution into the other |
| Disjoint supports | Saturates to a constant; gradient 0 | Differentiable and meaningful |
| Second network | Discriminator (probability) | Critic (continuous score) |
| Constraint | None beyond architecture | Critic must be 1-Lipschitz |

The training is now more stable. The next part moves from "does it train" to "can we steer what it draws".

## Part 5: Building better images and asking for what you want

**DCGAN** (Deep Convolutional GAN) replaced early fully connected GANs, which struggled with complex images, with a convolutional design under four constraints:
1. Strided convolutions replace pooling, so the networks learn their own resampling.
2. No fully connected hidden layers, allowing deeper convolutional stacks.
3. Batch normalisation in both networks to stabilise gradient flow.
4. Fixed activations: ReLU in $G$ with Tanh at the output; LeakyReLU throughout $D$ to avoid dead neurons.

![DCGAN generator and discriminator pipelines with the class label conditioning](diagrams/05-dcgan-cgan.svg)

*Spatial pipeline.* $G$ starts with a 100-dimensional noise vector, projected and reshaped into a small, deep feature map, then upsampled through four transposed convolutions, each doubling resolution and reducing channels, ending at a $64 \times 64$ RGB image. $D$ reverses this with four strided convolutions and LeakyReLU down to a single scalar probability.

A DCGAN draws good images but at random: the user has no control. A **conditional GAN (cGAN)** adds a conditioning variable $y$, typically a class label, to both networks. In $G$, the label embedding is concatenated with $z$ before the first layer, so the request shapes generation from the start. In $D$, $y$ joins a hidden layer next to the image features, so $D$ checks both realism and whether the image matches the requested class (for us: "draw a 7").

| Decision | From | Purpose |
| --- | --- | --- |
| Strided convs, no dense hidden layers | DCGAN | Learn resampling; deeper stacks |
| ReLU and Tanh in $G$, LeakyReLU in $D$ | DCGAN | Stable gradients; no dead neurons |
| $y$ concatenated with $z$ | cGAN | Guide generation from the start |
| $y$ in a hidden layer of $D$ | cGAN | Penalise a realistic image of the wrong class |

The two ideas are independent: DCGAN is how to build a good generator, conditioning is how to ask for a particular output. Together they underlie BigGAN, Pix2Pix image translation and latent-space manipulation.

## Part 6: Control without labels, translation without pairs

Conditioning needs labels. Two designs remove other kinds of supervision.

![CycleGAN with two generators, two discriminators and the cycle-consistency loop](diagrams/06-cyclegan.svg)

**CycleGAN.** Pix2Pix needs paired data (a photograph with its exact sketch), which is expensive and often impossible. CycleGAN trains on two unordered collections, say horses (domain $X$) and zebras (domain $Y$), with no matching pairs. The architecture is dual: two generators $G$ and $F$ and two discriminators, enforcing realism in both directions. With no pairs, nothing stops the model mapping images arbitrarily, so a **cycle-consistency** constraint is added:

$$F(G(x)) \approx x$$

Like translating English to French and back and recovering the original sentence, an image mapped $X \to Y$ by $G$ and back by $F$ must return unchanged. This bidirectional reconstruction loss, alongside the adversarial losses, preserves structure without paired supervision.

![InfoGAN with structured code c, shared D and Q layers and the mutual information objective](diagrams/07-infogan.svg)

**InfoGAN.** In a standard GAN the input noise is an entangled black box: you cannot change facial hair without also altering skin tone or age. InfoGAN splits the input into incompressible noise $z$ and a structured latent code $c$, and adds a mutual-information term $I(c; G(z, c))$ to the minimax objective so the code leaves a predictable trace in the image. To compute it, an auxiliary network $Q$ shares early convolutional layers with $D$ and acts as a decoder: it takes the generated image and predicts the code $c$. Training $G$ to make $c$ easy for $Q$ to recover forces each dimension onto a clear concept. Attributes such as digit rotation, stroke thickness and facial expression emerge and become independently controllable, with no human labelling.

| | CycleGAN | InfoGAN |
| --- | --- | --- |
| Removes need for | Paired examples | Labelled attributes |
| Mechanism | Cycle-consistency | Mutual information with $c$ |
| Extra machinery | Two generators, two discriminators | Auxiliary network $Q$ |
| Gain | Unpaired translation | Disentangled controls |

Both change the objective rather than adding supervision. One limitation remains: all GANs so far only go from $z$ to $x$.

## Part 7: Adversarial encoders (BiGAN)

A standard GAN is a one-way street. $G$ maps $z$ to $x$, but there is no way back from a real image to its latent vector, so no features can be extracted from real data. That rules the architecture out for classification, retrieval and structural encoding.

![BiGAN generator, encoder and joint-pair discriminator](diagrams/08-bigan.svg)

A **Bidirectional GAN (BiGAN)** adds a third network, the Encoder $E$. The key change is what $D$ judges: instead of single samples, it receives joint data-latent pairs from two sources, a real image with its extracted code, $(x, E(x))$, and a synthetic image with its seed, $(G(z), z)$. Making those pairings indistinguishable aligns the distributions in both directions. $E$ and $G$ are not rivals: they play as a team against $D$ in one minimax game. At the optimum, $E \approx G^{-1}$ almost everywhere, so encoding a generated image recovers the code that made it. No annotation is used.

| | Standard GAN | BiGAN |
| --- | --- | --- |
| Networks | $G$, $D$ | $G$, $D$, $E$ |
| $D$ evaluates | Samples alone | Joint data-latent pairs |
| At equilibrium | $D(x) = 0.5$ | $E$ inverts $G$ |
| Downstream | Synthesis only | Features, interpolation, attribute editing, anomaly scores |

Uses of the reverse mapping:
- **Unsupervised feature learning.** BiGANs assume nothing about data structure (no grid locality, no sequence), so latent features transfer across domains and act as free labels for classification and retrieval. They have been shown competitive with state-of-the-art self-supervised methods on standard image benchmarks.
- **Anomaly detection.** Pass an input through $E$ then $G$ and measure reconstruction error. A normal sample reconstructs with low error; an unseen input gives high error, which becomes the detection score, with no labelled anomalies. Validated on MRI imaging and network intrusion data.

## How the pieces connect

```mermaid
flowchart LR
A[Zero-sum game and Nash equilibrium] --> B[G and D with minimax loop]
B --> C[Failures: vanishing gradients, mode collapse, oscillation]
C --> D[Wasserstein: change the distance]
D --> E[DCGAN and cGAN: build and ask]
E --> F[CycleGAN and InfoGAN: less supervision]
F --> G[BiGAN: reverse mapping]
```

Three threads run through the week. The loss function is another network, which keeps improving but also fails in ways a fixed loss would not. The failures are the objective, not the code. And each advance removes a requirement: DCGAN removes architectural guesswork, conditioning removes randomness, CycleGAN removes paired data, InfoGAN removes labelled attributes, BiGAN removes the one-way restriction.

## Common mistakes
- Treating maximin and minimax as the same strategy. The theorem says their values coincide.
- Updating both networks at once. One is frozen while the other trains.
- Blaming vanishing gradients or mode collapse on bugs. They follow from the minimax objective.
- Describing the Critic as outputting a probability. It outputs a score and needs the 1-Lipschitz constraint.
- Forgetting that without cycle-consistency CycleGAN can map images arbitrarily.
- Thinking $E$ competes with $G$ in a BiGAN. They are teammates against $D$.
- Expecting a plain DCGAN to follow a request. It is fully random without conditioning.

## Quick recall
**Q:** What do maximin and minimax each do? **A:** Maximin maximises your worst case; minimax minimises the opponent's best case; values are equal in finite two-player zero-sum games.
**Q:** What is the GAN objective? **A:** $\min_G \max_D V(D, G)$, with equilibrium at $D(x) = 0.5$.
**Q:** Which network is frozen when? **A:** $G$ while $D$ updates; $D$ while $G$ updates.
**Q:** Why do gradients vanish? **A:** $D$ becomes too confident, $D(G(z)) \to 0$, cross-entropy saturates.
**Q:** Why does JS divergence fail early? **A:** On disjoint supports it saturates to a constant with zero gradient.
**Q:** What constraint does a WGAN Critic need and how is it enforced? **A:** 1-Lipschitz, via a gradient penalty ($\lambda$ typically 10) at interpolated points.
**Q:** What keeps CycleGAN from mapping arbitrarily? **A:** Cycle-consistency, $F(G(x)) \approx x$.
**Q:** What does a BiGAN Discriminator receive? **A:** Joint pairs: $(x, E(x))$ and $(G(z), z)$.

## One-line summary
Two networks in a minimax game learn to generate without an explicit density; the failures come from the objective itself, so the deepest fix is a better distance (Earth Mover), and later variants add structure, control, unpaired translation and an inverse mapping without extra supervision.

## Memorizing Tips & Mnemonics

### Vertical Acrostics

**G-A-N** (The Minimax Game):
- **G**enerator maps noise $z$ to fake samples, trying to **minimise** $D$ catching it ($\min_G$).
- **A**lternating freeze: freeze $G$ to train $D$, then freeze $D$ to train $G$ (never both at once).
- **N**ash equilibrium at $D(x) = 0.5$ — the **maximin / minimax** saddle point where neither gains by deviating.

**V-M-O** (Training Failures & Fixes):
- **V**anishing gradients — $D$ is too confident ($D(G(z)) \to 0$), cross-entropy saturates $\rightarrow$ fix with **Wasserstein loss**.
- **M**ode collapse — $G$ repeats one winning trick (drops up to 72% of modes) $\rightarrow$ fix with **Unrolled GANs** & **Minibatch discrimination**.
- **O**scillation — no fixed loss surface $\rightarrow$ fix with **Input noise**, **Spectral normalisation**, & **Unrolled GANs**.

**W-G-A-N** (Wasserstein Fix):
- **W**asserstein (Earth Mover) distance measures transport cost, never saturates on disjoint supports.
- **G**radient penalty ($\lambda = 10$ at interpolated points) replaces weight clipping.
- **A**daptive **Critic** outputs a continuous score (not a probability).
- **N**eeds **1-Lipschitz** constraint for Kantorovich-Rubinstein duality to hold.

**S-N-B-A** (DCGAN's 4 Architectural Rules):
- **S**trided convolutions replace pooling.
- **N**o fully connected hidden layers.
- **B**atch normalisation in both $G$ and $D$.
- **A**ctivations fixed: **ReLU** + **Tanh** in $G$; **LeakyReLU** in $D$.

---

### Catchy Acronyms & Visual Hooks

| Variant / Concept | Memory Hook | Core Mechanism |
| --- | --- | --- |
| **cGAN** | **C**ondition = **C**lass order form | Concatenate label $y$ with $z$ in $G$, and inject $y$ into hidden layer of $D$ |
| **CycleGAN** | **Cycle** = **Round-trip** translation | Unpaired sets; two $G$, two $D$; $F(G(x)) \approx x$ |
| **InfoGAN** | **Info** = **I**ncompressible $z$ + **C**ode $c$ | Auxiliary $Q$ (shares early layers with $D$) maximises $I(c; G(z,c))$ |
| **BiGAN** | **Bi** = **B**oth ways ($G$ + **E**ncoder) | $E$ and $G$ team up against $D$ on joint pairs $(x, E(x))$ vs $(G(z), z)$ |

**Quick Memory Rules:**
- **JS vs. Earth Mover:** *JS* = **J**ust **S**aturates when distributions don't overlap; *Earth Mover* = **M**oves **E**arth, always gives a slope.
- **BiGAN Teammates:** $E$ and $G$ are **allies**, not rivals — together they fool $D$ into thinking $(x, E(x))$ and $(G(z), z)$ are indistinguishable.
