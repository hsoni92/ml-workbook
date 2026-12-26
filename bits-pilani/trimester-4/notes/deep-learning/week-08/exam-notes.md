<!-- exam-notes-nav -->
[← Previous: Week 07](../week-07/exam-notes.md) | [Course Home](../README.md) | [Next: Week 09 →](../week-09/exam-notes.md)

---

# Week 8 — Autoencoders & Variational Autoencoders (Exam Notes)

## 🎯 What you must be able to do
- Explain encoder, latent space and decoder.
- Distinguish discriminative and generative modelling.
- Explain AE variants and why a plain AE is not a reliable sampler.
- Describe VAE distributions, ELBO, KL divergence and reparameterisation.

## Core concepts
- An **autoencoder (AE)** maps input x to a compact latent code z (encoder), then reconstructs x-hat (decoder). Training minimises reconstruction error.
- The bottleneck forces a compressed representation. Variants: sparse AE (sparse activations), denoising AE (recover clean input from corrupted input), contractive AE (robust latent representation).
- A plain AE can reconstruct well but its latent space may contain gaps; random samples can decode to unrealistic outputs.
- A **VAE** encodes an input as a distribution q(z|x), commonly mean μ and variance (or log variance), rather than a single point.
- Reparameterisation z=μ+σ⊙ε, ε~N(0,I), allows gradient-based training through sampling.
- ELBO balances reconstruction quality and KL divergence from the learned latent distribution to a standard normal. β-VAE increases the KL weight to encourage disentanglement, often trading reconstruction fidelity.

## Formula bank
Reparameterisation:

$$
z=\mu+\sigma\odot\epsilon,\qquad \epsilon\sim\mathcal N(0,I)
$$

Conceptual ELBO:

$$
ELBO=\text{Reconstruction term}-D_{KL}(q(z|x)\|p(z))
$$

## Exam-style prompts
1. Explain the encoder-bottleneck-decoder architecture.
2. Why can a plain AE not simply sample arbitrary latent vectors?
3. Explain the two terms in the VAE objective.
4. Why is reparameterisation needed?
5. What does β-VAE encourage and what is the trade-off?

## Model answers
1. Encoder compresses input to latent z; decoder maps z back to a reconstruction; reconstruction loss measures the difference.
2. Its latent codes are not forced to follow a smooth known distribution, so random points may fall in empty regions.
3. Reconstruction term preserves input information; KL term regularises the latent distribution toward a prior such as N(0,I).
4. It moves randomness into ε while keeping μ and σ differentiable, enabling backpropagation.
5. It encourages disentangled latent factors; stronger regularisation can reduce reconstruction quality.

## Common traps
- AE reconstruction ability does not automatically imply good random generation.
- KL divergence is a distribution-matching penalty, not reconstruction error.
- VAE samples a distribution; it does not merely add random noise to the input.

## Quick recall
AE compresses and reconstructs. VAE makes latent space sampleable: distribution + KL + reparameterisation.

---

[← Previous: Week 07](../week-07/exam-notes.md) | [Course Home](../README.md) | [Next: Week 09 →](../week-09/exam-notes.md)
<!-- /exam-notes-nav -->
