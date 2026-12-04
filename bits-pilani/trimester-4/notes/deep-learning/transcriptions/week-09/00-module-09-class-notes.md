# Module 9: Generative Adversarial Networks (GANs)

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Seven topics in three parts, following the module's four lessons. Each part assumes the one before it.
- **Part A.** The game, and two networks inside it · Lesson 1
  - **1.** Mathematical preliminaries: zero sum games, minimax and Nash equilibrium
  - **2.** GAN algorithms: the two networks, the objective and the alternating loop
- **Part B.** What goes wrong, and the distance that fixes it · Lesson 2
  - **3.** Issues in training GANs: vanishing gradients, mode collapse and oscillation
  - **4.** Wasserstein GANs: Earth Mover distance, the Critic and the gradient penalty
- **Part C.** Control, translation and the reverse mapping · Lessons 3 and 4
  - **5.** Conditional GANs and DCGANs: four constraints, and a handle on the output
  - **6.** CycleGANs and InfoGANs: translation without pairs, control without labels
  - **7.** Adversarial encoders: the missing inverse, and what the reverse mapping buys

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
The previous module modelled the data distribution explicitly, replaced an intractable likelihood with a bound, and
paid for the tractability with blurred samples. This module takes the opposite route and never writes the distribution
down at all. Two networks are set against each other, one mapping noise to samples and one trying to tell those
samples from real data, and the competition is left to do the work. Neither network is given a definition of a good
sample.
That makes the Discriminator the interesting object. It is not an evaluation step attached to the end of a generator; it
is the loss function, and it is a loss function that learns. The idea rests on game theory that predates deep learning
by decades, so the module opens with two player zero sum games, maximin and minimax, and the Nash equilibrium
that tells you what a stable outcome would even be. It is then honest about the cost. Three distinct failure modes
follow from the adversarial objective itself rather than from any implementation mistake, and the deepest fix
is not better code but a different distance between distributions.

### Learning objectives
By the end of this module, you will be able to:
1. Define a two player zero sum game, and say what maximin, minimax and a Nash equilibrium each guarantee about its outcome.
2. Write down the adversarial objective and trace one full training cycle, naming which network is frozen at each step.
3. Diagnose vanishing gradients, mode collapse and oscillation as consequences of the objective rather than as implementation faults.
4. Explain why the Earth Mover distance supplies gradients where Jensen-Shannon divergence saturates, and what enforcing the 1-Lipschitz constraint costs.
5. Choose between DCGAN, conditional, CycleGAN, InfoGAN and BiGAN designs by the control or the representation each one buys.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Zero sum games, maximin and minimax, the Minimax Theorem and Nash equilibrium                                                        networks inside it | 1 · The game, and two | LO 1 |
| 2 | Generator, Discriminator, the minimax objective and the alternating training loop                                                           networks inside it | 1 · The game, and two | LO 2 |
| 3 | Vanishing gradients, mode collapse, oscillation, and the five stabilisers                                                             distance that fixes it | 2 · What goes wrong, and the | LO 3 |
| 4 | Jensen-Shannon saturation, Earth Mover distance, the Critic and the gradient penalty                                                    distance that fixes it | 2 · What goes wrong, and the | LO 4 |
| 5 | The four DCGAN constraints, the spatial pipeline, and conditioning on a label | 3 · Control and translation | LO 5 |
| 6 | Cycle-consistency without paired data, and mutual information for disentanglement | 3 · Control and translation | LO 5 |
| 7 | The missing inverse, joint pair discrimination, transferable features and anomaly scores | 4 · The reverse mapping | LO 5 |

## Mathematical Preliminaries

### Part A: Lesson 1
Introduction and Mathematical Preliminaries
*Topic 1 of 7 · Serves learning objective 1*

### A game, in the mathematical sense
In mathematics a game is a framework for strategic interaction, and the defining feature is that your outcome does
not depend on your choices alone but on what your opponent chooses at the same moment. The normal form
representation is a matrix: one player picks a row, the other a column, and where they meet you read the payoff
pair. The games this module needs are zero sum: the two numbers in any cell sum to zero, so one player's gain is
exactly the other's loss. Cooperation is impossible and the conflict is purely adversarial.

### Two strategies for a rational opponent
Assume your opponent will play optimally against you at every turn and two strategies follow. Maximin maximises
your worst case guaranteed utility: for each of your choices find the minimum the opponent could force, then pick
the choice whose minimum is highest. Minimax works the other way: for each of their choices find their strongest
outcome, and play so as to minimise the best of them, keeping their potential victories as small as possible.
> *THREE RESULTS, AND WHAT EACH ONE GUARANTEES*
Result                           What it says                                      Why the module needs it
Zero sum property                Gain plus loss equals zero in every cell          Makes the interaction purely adversarial, so
of the matrix                                     one network's improvement is the other's loss
Maximin and minimax              Maximise your worst case; minimise your           Names the two directions the Generator and
opponent's best case                              the Discriminator each move in the objective
Minimax Theorem                  The two values are equal in any finite two        Guarantees an optimal strategy exists even
player zero sum game                              under the most adversarial conditions
Nash equilibrium                 No player gains by deviating alone from           Supplies the definition of a stable outcome,
the profile                                       and the target training is said to aim at
Mixed strategies close the gap where no saddle point exists in pure strategies, randomised strategies always supply one, so an
equilibrium value exists for every finite game of this kind
*Figure 1.1 The game theory the module rests on, stated as four results with the use each one is put to later.*

### Von Neumann's Minimax Theorem
In every finite two player zero sum game the maximin value equals the minimax value, and that shared number
is the Value of the Game. Solving such a game means constructing the matrix, computing the two values
independently from the rows and the columns, and locating where they converge: the saddle point. Where no
saddle point exists in pure strategies, mixed strategies always supply one, so an equilibrium value always exists.

### Nash equilibrium, and the connection that matters
A Nash equilibrium is a strategy profile where no player can improve by deviating alone, with the opponent held
fixed: neither player regrets their choice. The connection the module runs on is that in two player zero sum games
the pair of minimax strategies always constitutes a Nash equilibrium, so minimax optimality implies Nash
stability. Two networks playing defensively against each other therefore have a stable outcome to converge towards.

## Gan Algorithms

### 2         GAN Algorithms
*Topic 2 of 7 · Serves Learning Objective 2*

### Analysis by synthesis
Traditional deep models are discriminative: they take data and predict a label. A GAN inverts the aim through
analysis by synthesis, modelling the true data distribution P of x well enough to generate new, convincing samples
from scratch. The working picture is a counterfeiter and a detective: as the detective sharpens, the counterfeiter
must adapt. The competitive loop forces both networks to improve, and neither is ever handed a definition of
realism.

### The Generator
Its only objective is to synthesise samples indistinguishable from real training data, starting from a latent code z, a
random noise vector drawn from a simple prior. Two properties matter. No invertibility is required, so the mapping
from low-dimensional latent space to high-dimensional data space can be as expressive as the architecture allows.
And it runs in a single forward pass with no iterative refinement, which is why sampling is fast.
> *ONE FULL ADVERSARIAL CYCLE, AND WHAT IS FROZEN WHEN*
Step         Frozen                    What happens                                    Why it has to be this way
1          Generator                 A batch of real and fake samples is             Both kinds are needed because the
shown to the Discriminator                      objective has one term for each
2          Generator                 D is updated to maximise the                    With G fixed this is ordinary supervised
objective, sharpening the detective             classification for one step
3          Discriminator             Fresh noise vectors z are passed                D must be fixed so it behaves as a learned
through the Generator                           loss rather than a moving target
4          Discriminator             G is updated to minimise the second             The gradient reaches G back through the
term, improving the counterfeiter               frozen D, which is what makes the critic
adaptive
The stopping condition is a number you can watch at equilibrium D of x sits at 0.5 everywhere, which is the Nash equilibrium of Topic
1 expressed as an output. Topic 3 is about why training so rarely gets there
*Figure 1.2 The training loop as four steps, with the reason one network is always held still while the other learns.*

### The Discriminator, which is really the loss function
It classifies a sample as real or fake, returning a scalar D of x: approaching 1 means confident real, approaching 0
means fake. That much is ordinary binary classification. The important point is its role: instead of a static metric such
as mean squared error, the Discriminator acts as an adaptive, learned critic, supplying gradient feedback that
keeps evolving as the Generator improves. A fixed metric runs out of anything useful to say; a learned one does not.

### One objective, and the alternating loop
The interaction is a two player zero sum game, min over G of max over D of V of D and G. The first term is the
log-probability that D correctly identifies real data, the second that it correctly catches fakes. Training alternates:
freeze G and update D to maximise the whole value; freeze D and update G to minimise the second term, pushing
D of G of z towards 1. Theoretical equilibrium arrives when D of x flattens to 0.5 for every input.

## Issues in Training GANs

### Part B: Lesson 2
*Topic 3 of 7 · Serves learning objective 3*

### Why any imbalance is fatal
Two networks optimise opposed objectives until a theoretical Nash equilibrium is reached. Because the objectives
are completely opposed, any slight imbalance in their relative capabilities can break the learning dynamic
entirely. The three failures below are properties of that arrangement, not implementation bugs, and no amount of
careful coding removes them.

### Vanishing gradients, from a Discriminator that is too good
Early in training the Generator's outputs are chaotic, so the Discriminator becomes highly accurate very quickly and
labels fakes with near-absolute certainty. As D of G of z approaches 0 the cross-entropy gradient saturates and
flattens, leaving the Generator with almost no learning signal. The fix is to change the objective: Wasserstein loss
replaces binary cross-entropy with a continuous metric that keeps supplying gradients even when the distributions
are entirely distinct.
> *THREE FAILURES, AND WHICH STABILISER IS AIMED AT WHICH*
Failure                           Mechanism                                      Countermeasure
Vanishing gradients               D becomes confident too quickly, D of          Wasserstein loss, a continuous metric that does not
G of z approaches 0 and cross-                 flatten on disjoint supports
entropy saturates
Mode collapse                     One output fools the current D, so G           Unrolled GANs for foresight; minibatch
over-optimises a blind spot and stops          discrimination so lack of variety is detectable
covering the distribution
Oscillation                       Simultaneous minimax gives neither             Input noise injection to smooth gradients; spectral
network a fixed loss surface, so each          normalisation to cap D's capacity
update destabilises the other
None of these is a bug all three follow from the adversarial minimax objective itself, which is why the fix that matters most is a change of
objective rather than a change of code
*Figure 2.1 The three classic GAN failure modes, each traced to its mechanism and to the stabilisers built for it.*

### Mode collapse, from a Generator that stops exploring
If the Generator discovers a single output that reliably fools the current Discriminator snapshot, it may stop exploring
and over-optimise that narrow blind spot, with empirical studies reporting up to 72 per cent of the data modes
dropped. Two countermeasures attack it from opposite sides. Unrolled GANs make the Generator account for the
Discriminator's future states, removing the payoff from a blind spot about to close. Minibatch discrimination lets
the Discriminator judge a batch together, so lack of variety becomes visible.

### Oscillation, from a loss surface that will not hold still
Instead of converging, the two networks often chase each other around the loss landscape indefinitely.
Simultaneous minimax optimisation is fundamentally difficult for standard gradient descent: neither network
has a fixed loss surface, because an update to one destabilises the other. Input noise injection smooths the
Discriminator's gradients, spectral normalisation penalises extreme weight magnitudes to cap its capacity, and
unrolled GANs again prevent short-sighted strategies.

## Wasserstein GANs

### 4      Wasserstein GANs
*Topic 4 of 7 · Serves Learning Objective 4*

### What a vanilla GAN is really minimising
Vanilla GANs minimise the Jensen-Shannon divergence between the real and generated distributions. Early in
training the two have completely non-overlapping supports, and on disjoint supports the JS divergence saturates
to a fixed constant. The gradient drops to zero and the Generator is given no learning signal. That single fact
accounts for both failures from Topic 3: training that stalls, and a Generator that exploits narrow cracks instead of
learning the full variety of the data.

### The Earth Mover distance
The Wasserstein metric, or Earth Mover distance, measures something different. Picture two piles of earth; the
distance is the minimum total cost of moving and reshaping the first into the exact shape of the second, cost being
the amount of earth multiplied by the distance it travels. Because it measures transport rather than statistical
overlap, the metric is always differentiable, supplying a smooth gradient even when the distributions are
completely separate, and the number it returns is geometrically meaningful.
> *TWO DISTANCES, AND THE CONSEQUENCES OF CHOOSING EACH*
Property                            Jensen-Shannon divergence                     Earth Mover distance
What it measures                    Statistical overlap between the two           The minimum cost of transporting one
distributions                                 distribution into the other
On disjoint supports                Saturates to a constant, so the               Stays differentiable and keeps returning a
gradient is zero                              meaningful value
What the second network             A Discriminator outputs a probability         A Critic outputs a continuous score for relative
does                                between 0 and 1                               realness
Constraint required                 None beyond the architecture itself           The Critic must be 1-Lipschitz for the duality to
hold
WGAN-GP in one line penalise the Critic whenever its gradient norm departs from 1, measured at points interpolated between real and
generated pairs, with lambda typically 10. Weight clipping, the original enforcement, is replaced entirely
*Figure 2.2 The choice of distance, which is the deepest of the fixes, set out against the objective it replaces.*

### Duality, and the Critic that replaces the Discriminator
Computing the exact transport plan in high dimensions is intractable. WGAN avoids it with Kantorovich-Rubinstein
duality, which converts the problem into a neural network formulation: instead of minimising a binary classification
loss, the expected score difference between real and generated samples is maximised. The binary Discriminator
therefore becomes a Critic outputting a continuous scalar score rather than a probability, and the duality holds only
if that Critic obeys the 1-Lipschitz constraint.

### Enforcing 1-Lipschitz, and what it costs
Early WGAN papers used weight clipping, which caused severe optimisation bottlenecks of its own. The modern
solution is WGAN-GP, which adds a gradient penalty: a regulariser penalising the Critic whenever its gradient norm
deviates from 1, enforced at interpolated points sampled uniformly along straight lines between real and generated
pairs, with the penalty coefficient lambda typically set to 10. This replaces brittle weight clipping entirely.

## Conditional GANs and Dcgans

### Part C: Lessons 3 and 4
*Topic 5 of 7 · Serves learning objective 5*

### Four architectural constraints
Early implementations used fully connected networks that struggled to scale to complex images. DCGANs replaced
them with a principled convolutional design under four constraints. Strided convolutions replace spatial pooling,
so the networks learn their own resampling. Fully connected hidden layers are eliminated, allowing deeper
convolutional stacks. Batch normalisation across both networks stabilises gradient flow. And the activations are
fixed: ReLU in the Generator with Tanh at the output, LeakyReLU throughout the Discriminator to prevent
dead neurons.

### The spatial pipeline
The Generator begins with a 100-dimensional noise vector z, projected and reshaped into a small, deep feature
map, then upsampled through four transposed convolutional layers, each doubling the spatial resolution while
reducing channel depth, ending at a 64 by 64 pixel RGB image. The Discriminator reverses it exactly, with four
strided convolutional layers and LeakyReLU down to a single scalar probability.
> *ARCHITECTURAL RULE, OR CONTROL MECHANISM?*
Design decision                 Comes from             What it is for
Strided convolutions,           DCGAN                  The networks learn their own resampling, and deeper convolutional
and no dense hidden                                    stacks become possible
layers
ReLU with Tanh out,             DCGAN                  Stabilises gradient flow and prevents dead neurons in the Discriminator
LeakyReLU
throughout D
y concatenated with z           cGAN                   Guides generation from the start, so the requested class shapes every
before layer one                                       layer
y injected into a               cGAN                   Lets the Discriminator penalise a realistic image of the wrong class
hidden layer of D
The two sets are orthogonal DCGAN answers how to build a generator that produces a good image; conditioning answers how to ask
for a particular one. Together they are the foundation under BigGAN and Pix2Pix
*Figure 3.1 Five design decisions sorted by what each is for, which is also how the two architectures separate.*

### Conditioning, and why it was needed
DCGANs give high-quality images and remain completely stochastic: the Generator samples randomly and the
user has no control. Conditional GANs inject a conditioning variable y into both networks, typically a class label. In
the Generator the label embedding is concatenated with z before the very first layer, guiding generation from the
start. In the Discriminator the same y joins a hidden layer alongside the image features, so it checks not only
whether the image looks real but whether it matches the requested class.

### Why these two ideas compose
The DCGAN constraints and the conditioning variable are independent. One answers how to build a generator that
produces a good image; the other, how to ask for a particular one. Neither requires the other, which is why they are
used together, and the conditional paradigm scales up to BigGAN, to Pix2Pix image translation and to latent
space manipulation.

## Cyclegans and Infogans

### 6      CycleGANs and InfoGANs
*Topic 6 of 7 · Serves Learning Objective 5*

### The paired data problem
Models such as Pix2Pix require paired training data: a photograph matched to its exact architectural sketch.
Collecting such datasets is expensive, slow and often impossible. CycleGAN removes the requirement, training on
two completely unordered collections, a set of horses as domain X and a separate set of zebras as domain Y,
with no matching pairs. The architecture is dual: two generators G and F and two discriminators, enforcing realism
in both directions at once.

### Cycle-consistency
With no pairs to guide it, nothing stops the model mapping images arbitrarily. The key innovation is the cycle-
consistency constraint, F of G of x approximately equals x. The analogy is language translation: render an
English sentence into French, translate it back, and you should recover the original unchanged. An image is
mapped from X to Y by G and reconstructed back by F, and enforcing this bidirectional reconstruction loss alongside
the adversarial losses preserves structural content without any paired supervision.
> *TWO ARCHITECTURES, TWO SUPERVISION REQUIREMENTS REMOVED*
Question                     CycleGAN                                         InfoGAN
What it removes              The need for paired training examples            The need for anyone to label the attributes
across two domains                               worth controlling
The mechanism                Cycle-consistency, F of G of x                   Maximising mutual information between a
approximately equals x                           structured code c and the output
Extra machinery              Two generators G and F, and two                  An auxiliary network Q sharing early layers
discriminators                                   with the Discriminator
What you gain                Translation between unordered                    Disentangled dimensions such as rotation,
collections, with structure preserved            thickness or expression
Both push GANs the same way from simple random generation towards structured, controllable and transferable visual intelligence, and
both do it by changing the objective rather than by adding supervision
*Figure 3.2 Two architectures compared by the supervision each one makes unnecessary and the mechanism that replaces it.*

### InfoGAN, and the entangled black box
Standard GANs treat the input noise vector as an uninterpretable black box with hopelessly entangled features: you
cannot alter facial hair without accidentally changing skin tone or age. InfoGAN decomposes the input instead,
splitting it into incompressible noise z and a structured latent code c, and maximising the mutual information
between c and the Generator's output. Attributes such as digit rotation, stroke thickness and facial expression are
then discovered automatically and become independently controllable, with zero human supervision.

### How the information term is computed
The standard minimax objective gains a mutual information regularisation term, I of c and G of z and c, which
guarantees the structured codes hold a predictable relationship with the generated image. Computing it efficiently
requires an auxiliary network Q, sharing early convolutional layers with the Discriminator and acting as a structural
decoder: it takes the generated image and predicts the codes c that produced it. Training the Generator to make c
easy for Q to recover is what forces each dimension onto a clear visual concept.

## Adversarial Encoders

### 7      Adversarial Encoders and Summary
*Topic 7 of 7 · Serves Learning Objective 5*

### A classic GAN is a one-way street
The Generator maps a latent vector z to a realistic sample x and the Discriminator evaluates realness. That is
excellent for synthesis and completely lacks an inverse mapping mechanism: there is no functional way to travel
backward from a real image to its latent vector. Because no Encoder exists, meaningful low-dimensional features
cannot be extracted from real input data, which rules the architecture out of classification, feature retrieval and
structural encoding.

### BiGANs, and a Discriminator that judges pairs
Bidirectional GANs add a third network, the Encoder E, creating a simultaneous bridge between data space and
latent space. The key innovation is what the Discriminator is given: in a standard GAN it evaluates samples alone,
while in a BiGAN it evaluates joint data and latent tuples. It receives pairs from two sources, a real image x with
its extracted code E of x, and a synthetic image G of z with its original seed z. Forcing those pairings to become
indistinguishable aligns the distributions in both directions at once.
WHAT THE THIRD NETWORK CHANGES
Property                         Standard GAN                                 Bidirectional GAN
Networks                         Generator and Discriminator                  Generator, Discriminator and Encoder E
What D evaluates                 Data samples alone, real against             Joint data and latent pairs, from the Encoder or
fake                                         the Generator path
At equilibrium                   D of x sits at 0.5 for every input           E is the functional inverse of G almost
everywhere
Available downstream             Synthesis only. No code can be               Transferable features, interpolation, attribute
extracted from real data                     editing, anomaly scores
The module in one arc game theory and Nash equilibria, then the standard training loop, then the failures and the Wasserstein fix, then
structural control through DCGAN and conditioning, then unpaired translation with CycleGAN, and finally a bidirectional feature bridge
*Figure 3.3 The effect of adding an Encoder, and of changing what the Discriminator is asked to judge.*

### One minimax game, and what sits at its equilibrium
The Encoder and the Generator do not compete with each other. They compete together, as a team, against the
Discriminator in a single minimax game. At the optimal Nash equilibrium the Encoder becomes the functional
inverse of the Generator, E approximately equals G inverse, almost everywhere: encoding a generated image
recovers the code that produced it. Note what is absent throughout, since no annotation is used at any point.

### What the reverse mapping is for
The first use is unsupervised feature learning. Because BiGANs assume nothing about data structure, no grid
locality and no sequence, the latent features transfer broadly across domains and function as free labels for
classification and retrieval, and BiGAN representations have been shown competitive with state of the art self-
supervised methods on standard image benchmarks. The second is anomaly detection: push an input through E
then G and measure the reconstruction error. A normal sample reconstructs with low error; an unseen input
produces a high one, and that error becomes the detection score, requiring no labelled anomalies at all, validated
on MRI imaging and network intrusion datasets.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
GENERATIVE ADVERSARIAL NETWORKS
Set two networks against each other and neither one ever needs to be told what a good sample looks like

### Part A: The Game, and Two Networks Inside It · Lesson 1
> *TOPIC 1                                                            TOPIC 2*
Mathematical preliminaries                                         GAN algorithms
zero sum: add the two payoffs in any cell and you get zero         G maps z to a sample in one forward pass, no invertibility
maximin raises your worst case, minimax caps your                  D returns a scalar and acts as a learned loss function
opponent's best                                                    freeze one, update the other, until D of x flattens to 0.5
the two are equal, and the pair of them is a Nash
equilibrium

### Part B: What Goes Wrong, and the Distance That Fixes It · Lesson 2
> *TOPIC 3                                                            TOPIC 4*
Issues in training GANs                                            Wasserstein GANs
D too good: cross-entropy saturates, the gradient                  JS divergence saturates on disjoint supports
vanishes                                                           Earth Mover measures transport, so it never flattens
mode collapse drops up to 72 per cent of the data modes            duality gives a Critic; WGAN-GP holds it to 1-Lipschitz
simultaneous minimax leaves neither loss surface still

### Part C: Control, Translation and the Reverse Mapping · Lessons 3 and 4
TOPIC 5 TOPIC 6 TOPIC 7
Conditional GANs and                        CycleGANs and InfoGANs                        Adversarial encoders
DCGANs                                      two generators, two discriminators, F         a standard GAN has no route back
four constraints: strided                   of G of x equals x                            from x to z
convolutions, no dense hidden               no paired data needed, only two               BiGAN adds E, and D judges joint
layers,                                     unordered collections                         pairs rather than samples
batch norm, and fixed activations in        InfoGAN maximises mutual                      at the optimum E inverts G, so
each network                                information with a code c                     features and anomaly scores follow
y joins z in G and a hidden layer in
D, so you can ask
> *THREE THREADS THAT RUN THROUGH THE WHOLE MODULE*
The loss function is another                 The failures are the objective,               Every advance removes a
network                                      not the code                                  requirement
A fixed metric stops saying                  All three failures follow from the            DCGAN removes architectural
anything useful once the obvious             adversarial minimax objective,                guesswork, conditioning removes
errors are gone. An adversarial              which is why the deepest fix is not           randomness, CycleGAN removes
critic keeps finding the next                better code but a different distance          paired data, InfoGAN removes
weakness, which is why a GAN                 between distributions.                        labelled attributes and BiGAN
goes on improving and also why it                                                          removes the one-way restriction.
fails in ways no fixed loss ever                                                           None adds supervision.
would.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Zero sum game | A game in which the payoffs in any cell sum to zero, so one player's gain is exactly the other's loss. Cooperation is impossible and the conflict is purely adversarial | 1 |
| Maximin · minimax | Maximin maximises your worst case guaranteed payoff; minimax minimises your opponent's best case. Von Neumann proved the two are equal in any finite two player zero sum game, and that shared number is the Value of the Game | 1 |
| Nash equilibrium | A strategy profile where no player gains by deviating alone. In two player zero sum games the pair of minimax strategies always constitutes one | 1, 2 |
| Generator · latent code | The Generator maps a random noise vector z, drawn from a simple prior, to a full sample in a single forward pass. No invertibility is required of the mapping | 2 |
| Discriminator | Returns a scalar D of x, the probability a sample is real, and acts as a learned loss function rather than a fixed metric. The objective is min over G of max over D of V of D and G | 2 |
| Vanishing gradients | A Discriminator that becomes confident too quickly drives D of G of z towards 0, where the cross-entropy gradient saturates and the Generator is left with no learning signal | 3, 4 |
| Mode collapse | The Generator over-optimises one output that fools the current Discriminator and stops covering the distribution, dropping up to 72 per cent of modes. Unrolled GANs and minibatch discrimination are the remedies | 3, 4 |
| Jensen-Shannon divergence | What a vanilla GAN is really minimising. On non-overlapping supports it saturates to a constant, and a constant has no gradient, which is the root of the trouble | 4 |
| Earth Mover distance | The Wasserstein metric: the minimum cost of transporting one distribution into the other, mass multiplied by distance travelled. Stays differentiable on disjoint supports | 4 |
| Critic · 1-Lipschitz | Kantorovich-Rubinstein duality replaces the binary Discriminator with a Critic returning a continuous score. The duality holds only while that Critic is 1- Lipschitz | 4 |
| WGAN-GP · gradient penalty | Penalises the Critic whenever its gradient norm departs from 1, measured at points interpolated between real and generated pairs, lambda typically 10 | 4 |
| Conditioning variable y | A class label concatenated with z before the Generator's first layer and injected into a Discriminator hidden layer, so D judges class match as well as realism. DCGAN supplies the four architectural constraints it sits on | 5 |
| Cycle-consistency | F of G of x approximately equals x. Translating an image across and back should return it unchanged, which is what stops the mapping being arbitrary when no pairs exist | 6 |
| Mutual information · code c | InfoGAN splits the input into noise z and a structured code c, and maximises I of c and the output so each dimension of c lands on a distinct, controllable visual concept | 6 |
| Bidirectional GAN · Encoder | Adds a third network E and has the Discriminator judge joint data and latent pairs. At the optimum E is the functional inverse of G, with no labels used | 7 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Maximin and minimax describe opposite instincts. State each in one line.
> Maximin maximises your own worst case guaranteed payoff. Minimax minimises your opponent's best case outcome.
> Von Neumann proved the two values are equal in any finite two player zero sum game. Topic 1
**Q2.** What is the Discriminator's real contribution, beyond classifying samples?
> Maximin maximises your own worst case guaranteed payoff; minimax minimises your opponent's best case. Von
> Neumann proved the two are equal in any finite two player zero sum game. Topic 2
**Q3.** In one adversarial training cycle, which network is frozen and when?
> The Generator is frozen while the Discriminator is updated to maximise the objective; then the Discriminator is frozen
> while the Generator is updated to minimise the second term. Nothing can be trained against a target that is also moving.
> Topic 2
**Q4.** A Discriminator that is too good causes a failure. Name it and give the mechanism.
> Vanishing gradients. Early outputs are chaotic, so D becomes confident quickly; as D of G of z approaches 0 the cross-
> entropy loss saturates, the gradient flattens, and the Generator stalls. Topic 3
**Q5.** Why does Jensen-Shannon divergence fail early in training?
> The real and generated distributions have non-overlapping supports, and on disjoint supports JS divergence saturates
> to a constant. A constant has zero gradient, so the Generator is given nothing to learn from. Topic 4
**Q6.** What does the Earth Mover distance measure, and why does that help?
> The minimum cost of transporting one distribution into the other, mass multiplied by distance travelled. Because it
> measures transport rather than overlap it stays differentiable and keeps returning a meaningful value when the
> distributions are entirely separate. Topic 4
**Q7.** Why does a WGAN need a Critic rather than a Discriminator, and what constrains it?
> Duality turns the transport problem into maximising an expected score difference, which is not a classification task, so
> the output is a continuous score. It holds only while the Critic is 1-Lipschitz, enforced by the gradient penalty. Topic 4
**Q8.** CycleGAN has no paired data. What stops it mapping images arbitrarily?
> The cycle-consistency constraint, F of G of x approximately equals x. Translate across and back and you should
> recover what you started with, which preserves structural content without any paired supervision. Topic 6
**Q9.** One latent dimension is moved and three attributes change. Name the problem and InfoGAN's remedy.
> The representation is entangled. InfoGAN splits the input into noise z and a structured code c and maximises the mutual
> information between c and the output, forcing each dimension onto a distinct concept with no human supervision. Topic 6
**Q10.** What does a BiGAN Discriminator receive, and why does that change everything?
> Joint data and latent pairs: x with E of x from the Encoder path, G of z with z from the Generator path. Making those
> two pairings indistinguishable aligns the distributions in both directions, and at the optimum E becomes the inverse of G.
> Topic 7
**Q11.** A BiGAN flags an input it was never trained on. How?
> Encode it and decode it, then measure the reconstruction error. A normal sample reconstructs faithfully; an input the
> model has no account of does not, and that error is the detection score. No labelled anomalies are needed. Topic 7
