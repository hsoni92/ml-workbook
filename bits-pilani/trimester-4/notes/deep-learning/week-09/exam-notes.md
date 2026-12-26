<!-- exam-notes-nav -->
[← Previous: Week 08](../week-08/exam-notes.md) | [Course Home](../README.md) | [Next: Week 10 →](../week-10/exam-notes.md)

---

# Week 9 — Generative Adversarial Networks (Exam Notes)

## 🎯 What you must be able to do
- Explain the generator-discriminator minimax game.
- Describe alternating training and common failure modes.
- Compare GAN variants: DCGAN, cGAN, CycleGAN, InfoGAN and WGAN.
- Explain Wasserstein distance and gradient penalty at a high level.

## Core concepts
- Generator G maps noise z to synthetic samples. Discriminator D distinguishes real from generated samples.
- Training alternates: update D to distinguish real/fake; update G to fool D. The objective is adversarial/minimax.
- At ideal equilibrium, generated and real distributions match and D cannot distinguish them (output around 0.5 in the standard balanced setup).
- Common failures: vanishing gradients, mode collapse (limited repeated outputs), and oscillatory/unstable training.
- **DCGAN:** convolutional design rules for stable image generation.
- **cGAN:** condition y is provided to both G(z,y) and D(x,y), enabling controlled output.
- **CycleGAN:** two mappings between domains with cycle consistency; works without paired examples.
- **InfoGAN:** encourages interpretable latent codes through mutual information.
- **WGAN:** uses Wasserstein/Earth Mover distance and a 1-Lipschitz critic; WGAN-GP enforces this with a gradient penalty.

## Formula bank
Adversarial objective (conceptual):

$$
\min_G\max_D\;\mathbb E_{x\sim p_{data}}[\log D(x)]+\mathbb E_{z}[\log(1-D(G(z)))]
$$

Cycle consistency:

$$
F(G(x))\approx x,\qquad G(F(y))\approx y
$$

## Exam-style prompts
1. Explain the roles of G and D and how training alternates.
2. Define mode collapse and vanishing-gradient failure.
3. Explain how a cGAN supplies its condition to G and D.
4. Why is cycle consistency useful in unpaired image translation?
5. What problem does WGAN-GP aim to address?

## Model answers
1. G creates fake samples; D scores real versus fake. Update D to classify, then update G to make fakes harder to distinguish.
2. Mode collapse means G produces only a narrow subset of possible outputs; vanishing gradients leave G with little useful learning signal.
3. Provide y with noise to G and with image x to D; D checks realism and condition match.
4. Mapping to the other domain and back should recover the original structure, allowing learning without paired images.
5. It improves training signal/stability using Wasserstein distance and a gradient penalty to encourage a 1-Lipschitz critic.

## Common traps
- The discriminator is not the generator's output layer; it is a competing network.
- cGAN condition is used by both networks.
- CycleGAN is designed for unpaired domain translation.
- WGAN uses a critic score, not a conventional probability discriminator.

## Quick recall
GAN = forger vs detector. cGAN controls; CycleGAN translates unpaired; WGAN-GP stabilises the critic.

---

[← Previous: Week 08](../week-08/exam-notes.md) | [Course Home](../README.md) | [Next: Week 10 →](../week-10/exam-notes.md)
<!-- /exam-notes-nav -->
