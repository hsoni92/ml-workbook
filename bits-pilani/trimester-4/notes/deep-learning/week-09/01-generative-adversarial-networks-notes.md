# Week 9: Generative Adversarial Networks (GANs)

## What you will learn
- The game theory behind GANs: zero sum games, maximin, minimax and Nash equilibrium.
- The Generator, the Discriminator, the minimax objective and the alternating training loop.
- Why GAN training fails (vanishing gradients, mode collapse, oscillation) and how Wasserstein GANs fix the distance.
- Design variants: DCGAN, conditional GAN, CycleGAN, InfoGAN and BiGAN, and the control each one buys.

## Mathematical preliminaries
![Payoff matrix of a zero-sum game showing maximin, minimax and the saddle point](diagrams/01-minimax-game.svg)

**Simple idea:** A GAN is a contest between two players where one's win is exactly the other's loss. Game theory tells us what a stable ending to such a contest looks like.

**Analogy:** A forger and a detective: every trick the forger learns is a lesson the detective must answer.

- Game: strategic interaction where your outcome depends on your opponent's simultaneous choice. Normal form is a payoff matrix (row player, column player).
- Zero sum: the two payoffs in any cell sum to zero; purely adversarial, no cooperation.
- Maximin: maximise your worst-case guaranteed payoff. Minimax: minimise your opponent's best-case outcome.
- Minimax Theorem (von Neumann): in any finite two-player zero sum game, maximin value equals minimax value; that number is the Value of the Game. Where no saddle point exists in pure strategies, mixed strategies always supply one.
- Nash equilibrium: a strategy profile where no player gains by deviating alone. In two-player zero sum games the pair of minimax strategies is a Nash equilibrium.

| Result | Says | Used for |
| --- | --- | --- |
| Zero sum | Payoffs sum to 0 | One network's gain is the other's loss |
| Maximin / minimax | Raise worst case / cap opponent's best | The two directions G and D move |
| Minimax Theorem | The two values are equal | An optimal strategy exists |
| Nash equilibrium | No one gains by deviating alone | Defines a stable training target |

**Gotcha:** Maximin and minimax are different strategies; the theorem says their values coincide, not that they are the same thing.

## GAN algorithms
![GAN training loop: noise to generator, fake and real samples to discriminator, with update paths](diagrams/02-gan-loop.svg)

**Simple idea:** One network (Generator) makes fake samples from random noise. Another (Discriminator) guesses real or fake. As the guesser improves, the maker must improve; nobody is told what "realistic" means.

**Analogy:** A counterfeiter and a detective locked in an arms race.

- Analysis by synthesis: model $P(x)$ well enough to generate convincing samples from scratch.
- Generator G: maps a latent code $z$ (noise from a simple prior) to a sample in a single forward pass; no invertibility required.
- Discriminator D: returns a scalar $D(x)$; near 1 means real, near 0 means fake. It acts as an adaptive, learned loss function instead of a static metric like MSE.
- Objective: $\min_G \max_D V(D, G)$. Terms: log-probability that D identifies real data, plus log-probability that D catches fakes.
- Equilibrium: $D(x) = 0.5$ for every input.

| Step | Frozen | What happens |
| --- | --- | --- |
| 1 | G | Show D a batch of real and fake samples |
| 2 | G | Update D to maximise the objective |
| 3 | D | Pass fresh noise $z$ through G |
| 4 | D | Update G to minimise the second term (push $D(G(z))$ toward 1) via the frozen D |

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

**Gotcha:** Only one network is trained at a time; the other is frozen so it acts as a stable loss.

## Issues in training GANs
![Vanishing gradients, mode collapse and oscillation with their fixes](diagrams/03-training-failures.svg)

**Simple idea:** Because the two networks have completely opposed goals, any imbalance can wreck learning. These failures come from the objective, not from coding mistakes.

**Analogy:** A teacher so harsh that the student gets zero feedback, or a student who learns one trick that always passes the teacher.

| Failure | Mechanism | Countermeasure |
| --- | --- | --- |
| Vanishing gradients | D too confident; $D(G(z)) \to 0$, cross-entropy saturates | Wasserstein loss |
| Mode collapse | G finds one output that fools current D and stops exploring (up to 72% of modes dropped) | Unrolled GANs; minibatch discrimination |
| Oscillation | Simultaneous minimax: neither has a fixed loss surface | Input noise injection; spectral normalisation; unrolled GANs |

- Unrolled GANs: G accounts for D's future states, removing payoff from a blind spot about to close.
- Minibatch discrimination: D judges a batch together so lack of variety is visible.
- Input noise injection smooths D's gradients; spectral normalisation penalises extreme weights to cap D's capacity.

**Gotcha:** The fix that matters most is a change of objective (distance), not better code.

## Wasserstein GANs
![JS divergence flattens while Earth Mover distance keeps a gradient as two distributions move apart](diagrams/04-wasserstein.svg)

**Simple idea:** The usual GAN measures how much two distributions overlap, which gives no signal when they do not overlap at all. Wasserstein measures how far you must move one pile to match the other, which always gives a direction to improve.

**Analogy:** Two piles of earth far apart: overlap says "zero" no matter how close you get, but "cost to move earth" shrinks the closer they are.

- Vanilla GAN minimises Jensen-Shannon (JS) divergence. On disjoint supports (early training) it saturates to a constant, so the gradient is zero.
- Earth Mover (Wasserstein) distance: minimum cost to transform one distribution into the other, cost = mass times distance. Always differentiable.
- Kantorovich-Rubinstein duality avoids computing the transport plan: maximise the expected score difference between real and generated samples. The Discriminator becomes a Critic outputting a continuous score.
- Duality holds only if the Critic is 1-Lipschitz.
- Enforcement: weight clipping (original; severe optimisation bottlenecks) replaced by WGAN-GP: penalise the Critic when its gradient norm departs from 1, at points interpolated between real and generated pairs, with $\lambda$ typically 10.

| Property | JS divergence | Earth Mover |
| --- | --- | --- |
| Measures | Statistical overlap | Transport cost |
| Disjoint supports | Saturates; gradient 0 | Differentiable, meaningful |
| Second network | Discriminator (probability) | Critic (continuous score) |
| Constraint | None | Critic 1-Lipschitz |

**Gotcha:** The Critic outputs a score, not a probability, and is only valid under the 1-Lipschitz constraint.

## Conditional GANs and DCGANs
![DCGAN generator and discriminator pipelines with the class label conditioning](diagrams/05-dcgan-cgan.svg)

**Simple idea:** DCGAN is a recipe for building a generator that draws good images. Conditioning lets you ask for a particular kind of image, such as "a 7".

**Analogy:** DCGAN is a well-built printing press; the condition label is the order form telling it what to print.

- DCGAN four constraints:
  - Strided convolutions replace pooling.
  - No fully connected hidden layers.
  - Batch normalisation in both networks.
  - Fixed activations: ReLU in G with Tanh at the output; LeakyReLU throughout D.
- Spatial pipeline: 100-d noise $z$ projected and reshaped to a small deep feature map, then four transposed convolutions, each doubling resolution and reducing channels, ending at $64 \times 64$ RGB. D reverses it with four strided convolutions and LeakyReLU down to one scalar.
- Conditional GAN: add conditioning variable $y$ (class label) to both networks. In G, the label embedding is concatenated with $z$ before layer one. In D, $y$ joins a hidden layer, so D checks realism and class match.
- The two ideas are orthogonal: DCGAN is how to build, conditioning is how to ask. Together they underlie BigGAN and Pix2Pix.

| Decision | From | Purpose |
| --- | --- | --- |
| Strided convs, no dense hidden | DCGAN | Learn resampling; deeper stacks |
| ReLU/Tanh in G, LeakyReLU in D | DCGAN | Stable gradients; no dead neurons |
| $y$ concatenated with $z$ | cGAN | Guide generation from the start |
| $y$ in hidden layer of D | cGAN | Penalise realistic image of wrong class |

**Gotcha:** Without conditioning, even a good DCGAN is fully random; the user has no control.

## CycleGANs and InfoGANs
![CycleGAN with two generators, two discriminators and the cycle-consistency loop](diagrams/06-cyclegan.svg)
![InfoGAN with structured code c, shared D and Q layers and the mutual information objective](diagrams/07-infogan.svg)

**Simple idea:** CycleGAN translates images between two styles without matching pairs, by insisting you can go there and back and get the original. InfoGAN finds controllable attributes by itself by forcing a code to leave a readable trace in the image.

**Analogy:** CycleGAN: translate English to French and back; you should recover your sentence. InfoGAN: a hidden message must be recoverable from the picture.

- Pix2Pix needs paired data (photo with its exact sketch); expensive or impossible. CycleGAN trains on two unordered sets (horses as X, zebras as Y).
- Dual architecture: generators G and F, plus two discriminators, one per direction.
- Cycle-consistency: $F(G(x)) \approx x$. Added alongside adversarial losses; preserves structure with no pairs.
- InfoGAN: split input into incompressible noise $z$ and structured code $c$; maximise mutual information $I(c; G(z,c))$. Attributes like rotation, stroke thickness, expression emerge with zero human supervision.
- Auxiliary network Q shares early layers with D and predicts $c$ from the generated image; training G to make $c$ easy for Q to recover forces each dimension onto a clear concept.

| | CycleGAN | InfoGAN |
| --- | --- | --- |
| Removes need for | Paired examples | Labelled attributes |
| Mechanism | Cycle-consistency | Mutual information with $c$ |
| Extra machinery | Two G, two D | Auxiliary network Q |
| Gain | Unpaired translation | Disentangled controls |

**Gotcha:** Without cycle-consistency, nothing stops CycleGAN mapping images arbitrarily.

## Adversarial encoders
![BiGAN generator, encoder and joint-pair discriminator](diagrams/08-bigan.svg)

**Simple idea:** A normal GAN can turn noise into a picture but cannot turn a picture back into noise. Add a third network, an Encoder, that learns the way back.

**Analogy:** A one-way street versus a road with a return lane.

- Standard GAN lacks an inverse mapping: no way from real $x$ to its latent $z$, so no feature extraction.
- BiGAN adds Encoder E. D judges joint (data, latent) pairs: a real image with $E(x)$, versus a synthetic $G(z)$ with its seed $z$. Making these indistinguishable aligns both directions.
- E and G cooperate as a team against D in one minimax game. At the optimum $E \approx G^{-1}$ almost everywhere. No annotation used.
- Uses:
  - Unsupervised feature learning: features transfer across domains, competitive with state-of-the-art self-supervised methods on standard image benchmarks.
  - Anomaly detection: encode with E, decode with G, measure reconstruction error; high error flags unseen inputs. Validated on MRI and network intrusion data.

| | Standard GAN | BiGAN |
| --- | --- | --- |
| Networks | G, D | G, D, E |
| D evaluates | Samples alone | Joint data-latent pairs |
| At equilibrium | $D(x) = 0.5$ | E inverts G |
| Downstream | Synthesis only | Features, interpolation, editing, anomaly scores |

**Gotcha:** E does not compete with G; they are teammates against D.

## Quick recall
**Q:** What do maximin and minimax each do? **A:** Maximin maximises your worst case; minimax minimises the opponent's best case; values are equal in finite two-player zero sum games.
**Q:** What is the GAN objective? **A:** $\min_G \max_D V(D, G)$, with equilibrium at $D(x) = 0.5$.
**Q:** Which network is frozen when? **A:** G while D updates; D while G updates.
**Q:** Why do gradients vanish? **A:** D becomes too confident, $D(G(z)) \to 0$, cross-entropy saturates.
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
