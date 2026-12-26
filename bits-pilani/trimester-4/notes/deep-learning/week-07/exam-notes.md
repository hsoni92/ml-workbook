<!-- exam-notes-nav -->
[← Previous: Week 06](../week-06/exam-notes.md) | [Course Home](../README.md) | [Next: Week 08 →](../week-08/exam-notes.md)

---

# Week 7 — Vision Transformers (Exam Notes)

## 🎯 What you must be able to do
- Describe the ViT image-to-token pipeline.
- Calculate the number of image patches/tokens.
- Compare ViT with CNNs and explain data/compute trade-offs.
- Identify methods that improve ViT efficiency and data efficiency.

## Core concepts
- ViT divides an image into fixed-size patches; each patch is flattened and linearly embedded as a token.
- Add positional embeddings and usually a learnable CLS token; pass the sequence through Transformer encoder blocks; use the CLS representation for classification.
- For image H×W and square patch size P, number of patches = HW/P² (before adding CLS).
- ViT has less built-in locality than CNNs, so it often needs more data or pretraining. It can model global relationships directly.
- **DeiT** uses distillation to improve data efficiency. **MAE** uses masked autoencoding. **Swin** uses shifted local windows to reduce attention cost. Stochastic depth and LayerScale aid training.
- CNNs have locality/translation bias and are data-efficient; ViTs learn relationships flexibly and scale well with data.

## Formula bank

$$
N_{patches}=\frac{HW}{P^2}
$$

Attention cost grows approximately quadratically with token count: O(N²).

## Worked example
A 224×224 image split into 16×16 patches gives (224/16)² = 14² = 196 patch tokens; with CLS, sequence length is 197.

## Exam-style prompts
1. Trace the ViT pipeline from image to class prediction.
2. Calculate patch count for a 224×224 image with 16×16 patches.
3. Why can ViT be more data-hungry than CNN?
4. Explain how Swin reduces attention cost.
5. Compare CNN and ViT inductive biases.

## Model answers
1. Split image into patches → flatten/embed → add position and CLS → Transformer encoder → classification head.
2. 196 patches, or 197 tokens with CLS.
3. CNNs build in locality and translation-related structure; ViT must learn more of this from data.
4. Swin computes attention within local windows and shifts windows between layers to connect regions without global N² attention at every layer.
5. CNN has built-in locality/weight sharing; ViT uses global attention and learns relationships from data.

## Common traps
- CLS token is additional to patch tokens.
- Patch size determines sequence length and attention cost.
- ViT does not mean attention is computed pixel-by-pixel; patches are tokens.

## Quick recall
ViT = image patches → embeddings + position → encoder → head. Smaller patches mean more tokens and higher attention cost.

---

[← Previous: Week 06](../week-06/exam-notes.md) | [Course Home](../README.md) | [Next: Week 08 →](../week-08/exam-notes.md)
<!-- /exam-notes-nav -->
