<!-- exam-notes-nav -->
[← Previous: Week 09](../week-09/exam-notes.md) | [Course Home](../README.md) | [Next: Week 11 →](../week-11/exam-notes.md)

---

# Week 10 — Diffusion Models (Exam Notes)

## 🎯 What you must be able to do
- Explain forward noising and reverse denoising.
- Interpret the closed-form noisy sample equation.
- Describe the U-Net noise predictor and training objective.
- Explain latent diffusion and text-conditioning mechanisms.

## Core concepts
- **Forward process:** gradually adds Gaussian noise to training data using a fixed schedule. At large t, the sample approaches noise.
- **Reverse process:** a neural network learns to predict noise at each timestep; generation starts from random noise and repeatedly denoises.
- A timestep embedding tells the network the current noise level. A U-Net commonly predicts ε; MSE compares predicted and actual noise.
- **Latent diffusion** runs the diffusion process in a compressed VAE latent space, reducing compute.
- Text-to-image: text encoder creates embeddings; cross-attention injects text information into the denoiser. Classifier-free guidance adjusts prompt adherence.
- Trade-off: diffusion is typically stable and high quality but sampling is iterative and slow; latent diffusion reduces cost.

## Formula bank
Forward noising:

$$
x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon,\qquad \epsilon\sim\mathcal N(0,I)
$$

Noise prediction loss:

$$
L=\mathbb E\left[\|\epsilon-\epsilon_\theta(x_t,t)\|^2\right]
$$

## Exam-style prompts
1. Describe forward and reverse diffusion.
2. Explain the meaning of each term in the x_t equation.
3. Why does the denoiser need a timestep embedding?
4. Explain latent diffusion and why it is cheaper.
5. Explain the text encoder and cross-attention in text-to-image generation.

## Model answers
1. Forward adds noise by a fixed schedule; reverse learns to remove noise step-by-step from a random initial sample.
2. x0 is clean data; ε is Gaussian noise; α-bar controls how much clean signal remains at timestep t.
3. The denoiser must know the current noise level to predict the appropriate correction.
4. It performs diffusion on compressed latent representations rather than full-resolution pixels, reducing memory and compute.
5. Text encoder turns prompt into embeddings; cross-attention lets spatial image features query those embeddings during denoising.
 
## Common traps
- The forward process is fixed; the learned network is used for reverse denoising.
- α-bar is cumulative signal retention, not a new noise sample.
- Text conditioning is not merely appended as a caption after generation.

## Quick recall
Diffusion learns to remove noise. Forward = fixed corruption; reverse = learned denoising; latent diffusion saves compute.

---

[← Previous: Week 09](../week-09/exam-notes.md) | [Course Home](../README.md) | [Next: Week 11 →](../week-11/exam-notes.md)
<!-- /exam-notes-nav -->
