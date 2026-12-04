# Module 2: Convolutional Neural Networks

> BITS Pilani Deep Learning study notes. For enrolled learners' personal study only.

## Contents
Seven topics in three parts, following the three lessons of the module. Each part assumes the one before it.
- **Part A.** CNN architecture and feature extraction — Lesson 1
  - **1.** Introduction to CNNs
  - **2.** Convolutional layers
  - **3.** Pooling layers and feature extraction
- **Part B.** CNN classification and transfer learning — Lesson 2
  - **4.** Fully connected layers in CNNs
  - **5.** Transfer learning and fine-tuning
- **Part C.** CNN evaluation and regularisation — Lesson 3
  - **6.** Evaluation metrics
  - **7.** Regularisation

**Consolidation**
- Concept map
- Glossary
- Self-check questions

## Module overview
This module opens up the architecture that changed computer vision: the Convolutional Neural Network. It
begins with why dense networks are blind to images and how sliding filters, weight sharing and pooling build
a spatial hierarchy that recognises an object wherever it appears.
It then follows the data from the last feature map through flattening, dense layers and Softmax to a verdict, shows
how a pre-trained network can be reused through transfer learning, and closes with how to evaluate a classifier
honestly and keep it from memorising. One idea runs through all seven topics: look locally, share weights, shrink
the map, decide globally — and then measure and constrain what you built.

### Learning objectives
By the end of this module, you will be able to:
1. Explain why fully connected networks struggle with images and how convolution, weight sharing and pooling achieve parameter efficiency and translation invariance.
2. Compute feature-map sizes from filter size, stride and padding, and work through max and average pooling by hand.
3. Describe how flattening, dense layers and Softmax turn a 3D feature map into class probabilities.
4. Choose between feature extraction and fine-tuning when reusing a pre-trained model, according to dataset size and task similarity.
5. Evaluate a classifier with the confusion matrix, precision, recall and F1, and apply dropout, batch normalisation and data augmentation against overfitting.

### How the module is organised

| Topic | What it covers | Lesson | Serves |
| --- | --- | --- | --- |
| 1 | Why dense nets fail on images; the magnifying glass; spatial hierarchy; invariance | 1 · Architecture and features | LO 1 |
| 2 | Filters as dot products; feature maps; stride, padding, the output-size formula | 1 · Architecture and features | LO 2 |
| 3 | Max and average pooling worked; four advantages; downsampling and receptive fields | 1 · Architecture and features | LO 1, 2 |
| 4 | Flattening 7 × 7 × 512; the dense funnel; Softmax | 2 · Classification and transfer | LO 3 |
| 5 | Pre-trained models; freezing; feature extraction vs fine- tuning; the cheat sheet | 2 · Classification and transfer | LO 4 |
| 6 | Confusion matrix; accuracy's trap; precision, recall, F1 | 3 · Evaluation and regularisation | LO 5 |
| 7 | Overfitting; dropout; batch normalisation; data augmentation | 3 · Evaluation and regularisation | LO 5 |

## Introduction to CNNs

### Part A: CNN Architecture and Feature Extraction — Lesson 1
*Topic 1 of 7 · Serves learning objective 1*

### Ten pixels to the left
To your brain a cat shifted ten pixels is still a cat. To a fully connected network those ten pixels rewrite reality. The
Convolutional Neural Network is the architecture that taught machines to see — the backbone of self-driving cars,
facial recognition and radiology AI alike.

### Why standard networks are blind
A computer sees a flat matrix of intensities. Feeding a 256 × 256 image to a dense network means flattening it
into 65,536 numbers in a line, destroying every spatial relation — a pixel and the one below it are thousands of
indices apart. Because every pixel connects to every neuron, a few hidden layers balloon into millions or billions of
parameters, and the model memorises training images instead of learning features. And a cat learned in the
centre is unrecognisable in the corner.

### The magnifying glass
Instead of staring at the whole image, a convolutional filter studies it section by section like a magnifying glass. A
compact learnable weight matrix — a 3 × 3 grid — slides across the image, each filter an independent pattern
recogniser tuned to vertical edges, colour gradients or circular textures. The same filter applies at every location,
so the parameter count stays tiny — weight sharing — and a restricted receptive field keeps lines, curves and
adjacent detail together.
> *WHYADENSENETWORKISBLIND — ANDHOWASLIDINGFI LT ERTEACHESITTOSEE*
> *FL AT TENING PA RAMETEREXP LO SIONTHE LO C AT IONPROBLEM*
256 × 256 pixels → 65,536 numbers                                     every pixel to every neuron —                                          a cat learned in the centre is
in one line; spatial relations destroyed                              millions of weights; memorises, overfits                               unrecognisable in the corner
> *THEMAGNIFYINGGLASS — ASMALLLEARNABLEFI LT ERSLIDESOVERTHEWHOLEIMAGE*
- each filter is an independent pattern recogniser — vertical edges, colour gradients, circular textures
- a restricted receptive field keeps lines, curves and adjacent detail together instead of scattering them
- weight sharing keeps the parameter count tiny: a pattern is sought everywhere with the same weights
- stacking filters builds a spatial hierarchy like the visual cortex — edges → textures and motifs → objects
R E S U LT      the network observes locally, retains context, and scales without blowing the parameter budget
the same 3 × 3 weights at every position — weight sharing
> *TRANSL AT IONIN VA RIANCE — THE “ IDON ’ TCAREWHEREITIS ” L AY ER*
> *CON VO LU TION MAX POOLING RECOGN IT ION*
extract local features                                                keep only the strongest signal                                         identify the object wherever it sits
*Figure 1.1 Three reasons dense networks fail on images, the sliding filter that fixes them, and the path to translation invariance.*

### A spatial hierarchy of vision
Stacking filters mimics the visual cortex: early neurons detect edges, contrasts and orientations; middle layers
assemble textures, shapes and motifs; the deepest combine motifs into faces, cars or animals.

### Translation invariance
The "I don't care where it is" layer is achieved through max pooling, which scans a local region and keeps only its
strongest signal. If the network finds a dog's nose or ears, that signal passes forward whether the dog rotates,
shifts or shrinks — the coordinate is stripped away and the meaning remains. Convolution extracts local features,
max pooling keeps the strongest, and recognition follows: vision robust to the variation of real life.

## Convolutional Layers
*Topic 2 of 7 · Serves Learning Objective 2*

### A whole image through a 3 × 3 grid
A multi-megapixel image can give up its structural DNA to a tiny grid of numbers. This topic is the operational
engine of computer vision: how the sliding window computes, how its step is controlled, how borders are handled
and how feature maps stack into depth.

### Filters and feature maps
A filter, or kernel, is a small window of learnable weights that moves across the pixel matrix. At each position it
computes an element-wise dot product — each weight times the pixel under it, summed to one number. A filter
always spans the full depth of its input: on an RGB image a 5 × 5 filter is a 5 × 5 × 3 block, so all three channels are
processed together. Its outputs across the image form an activation map, or feature map — high where the
feature was found, low where it was not. Sixteen filters on a handwritten "9" give sixteen maps: one highlights the
top curve, another the straight tail, another the empty loop. Six filters turn a 28 × 28 image into a 28 × 28 × 6
volume.
> *THEENGINE — FI LT ERS , STRIDE , PA DDING , ANDTHESIZEOFWH AT COMESOUT*
> *A FILTER IS A DOT PRODUCT                                                                                         FEATURE (ACTIVATION) M AP*
> *1    0     1           3     2    1                                                                             the filter’s outputs across the image — high where the*
feature is found, low where it is not
> *0    1     0    ⊙      1     4    2      →Σ=            13                                                      one filter isolates the top curve of a “9”, another its tail,*
> *1    0     1           2     1    3                                                                             a third the empty loop; 6 filters on 28 × 28 → 28 × 28 × 6*
weights × overlapping pixels, summed; a filter spans the full depth — 5×5 on RGB is 5×5×3
> *STRIDEAND PA DDINGCONTROLTHEOUTPUTSIZE*
STRIDE PA DDING OUTPUT SIZE
1: crawl one pixel — maximum detail,                                      edge pixels are visited once, centre
large, heavy output                                                       pixels many times — maps shrink                                              ⌊(N − F) / S⌋ + 1
2: jump two — roughly halves the map,                                     SAME: zeros around the border, output                                        N input · F filter · S stride
much less compute, a little accuracy lost                                 keeps input size · VALID: none, it shrinks                                   (32 − 5) / 1 + 1 = 28
ONEL AY ERWITHREALNUMBERS
> *INPUT                                                  FILTERS                                                 ACTIVATION MAPS                                             OUTPUT VOLUME*
32 × 32 × 3                                            6 of 5 × 5 × 3                                          six maps, 28 × 28                                           28 × 28 × 6
RGB image                                              stride 1, valid                                         then ReLU                                                   → next layer’s input
*Figure 2.1 The dot product, the activation map, the two size controls, and one layer traced with real numbers.*
Stride
Stride sets how the filter moves. At stride 1 it crawls one pixel at a time, preserving maximum structure but
leaving a large, computationally heavy map. At stride 2 it jumps two pixels, cutting spatial dimensions roughly in
half and compute drastically, at the cost of a little fine-grained accuracy. The output size is ⌊(N − F) / S⌋ + 1 for
input N, filter F and stride S.
Padding
Central pixels are overlapped many times but edge pixels are visited once, so every layer shrinks the image and
edge information is lost. Padding adds a border of neutral values, typically zeros. With same padding the output
keeps the input's dimensions; with valid padding no border is added and the image shrinks.

### From pixels to concepts
Every CNN layer runs the same cascade: take an input volume, pass a bank of filters with a stride and padding,
generate activation maps, apply ReLU to suppress negative noise, and produce an output volume that becomes
the next layer's input. A 32 × 32 × 3 image through six 5 × 5 × 3 filters yields six 28 × 28 maps stacked into a 28 ×
28 × 6 volume — and the cycle repeats to build ever more abstract concepts.

## Pooling Layers and Feature Extraction
*Topic 3 of 7 · Serves Learning Objectives 1 and 2*

### "I know a feature is here"
Convolution excels at finding edges, textures and lines but holds exact coordinates too tightly: shift a cat one pixel
and every activation moves, and a rigid classifier can fail. Pooling teaches the network to care whether a feature
exists rather than exactly where it sits.

### Four advantages
Translation invariance: minor shifts, rotations and distortions no longer confuse the model. Spatial compression:
smaller maps mean deeper layers process far fewer numbers. Larger receptive fields: as maps shrink, later filters
see a greater share of the original image. Less overfitting: redundant detail is discarded, so the model focuses on
core concepts rather than noise.
> *POOLING — KEEPTHESTRONGESTSIGNAL , ORTHE AV ERAGE , ANDLETTHEMAPSHRINK*
M AX POOLING · 2 × 2, stride 2                                                                                AVERAGE POOLING · 2 × 2, stride 2
“did the feature fire strongly                                                                                 “how activated is the
> *→                         anywhere in this neighbourhood?”                                                    →        4.25     4.25     whole region on average?”*
321034 default in AlexNet, VGG, ResNet 8524 keeps diffuse, holistic signals
> *12343126 4.25 3.5*
1, 1, 5, 6 → 6 · 2, 4, 7, 8 → 8 · 3 · 4 — a 4 × 4 grid becomes 2 × 2                                          Global Average Pooling at the very end collapses each map to one number per channel
WHYPOOL AT ALL
> *TRANSL AT IONIN VA RIANCES PAT IALCOMPRESSION LARGER RECEPTIVE FIELDS LESS OV ERF IT TING*
shifts, rotations, distortions                                smaller maps — far fewer                      later filters see a bigger share                         redundant detail discarded;
no longer confuse the model                                   numbers for deeper layers                     of the original image                                    core concepts kept
> *DOWNSAMPLING GROWS THE RECEPTIVE FIELD*
layer 1                                        layer 2                                    layer 3                                layer 4 · 64 × 64 patch
the block conv → activation → pool repeats; then flatten → dense layers → output
*Figure 3.1 Max and average pooling worked on 4 × 4 inputs, the four advantages, and how the receptive field grows with depth.*

### Max pooling
Max pooling asks whether a feature fired strongly anywhere in a neighbourhood — one high value is enough. With
a 2 × 2 filter at stride 2 on a 4 × 4 slice, the top-left quadrant 1, 1, 5, 6 passes 6; the top-right 2, 4, 7, 8 passes 8; the
lower quadrants pass 3 and 4. The grid compresses to 2 × 2, weak activations and noise are filtered out, and this
is the default in AlexNet, VGG and ResNet.

### Average pooling
Average pooling asks how activated an entire region is, summing the window and dividing by its cells. Quadrants
of 2, 2, 9, 4 and 7, 3, 6, 1 and 8, 5, 3, 1 each average 4.25, while 2, 4, 2, 6 averages 3.5. It preserves diffuse signals,
smooth textures and holistic context that max pooling wipes away. It is rare in middle layers; global average
pooling at the end collapses each map to one number per channel for classification, and it suits segmentation
and captioning.

### Downsampling builds global awareness
Repeated convolution followed by pooling shrinks the map while each unit's receptive field grows: early units see
a microscopic patch of edges and blobs, but by layer 4 a single unit can see a 64 × 64 patch of the original. The
full sequence is convolution, activation and pooling, repeated as needed, then flatten, dense layers and output.

## Fully Connected Layers in CNNs

### Part B: CNN Classification and Transfer Learning — Lesson 2
*Topic 4 of 7 · Serves learning objective 3*
How does the network make up its mind?
After all the filtering and pooling, how does a CNN turn thousands of scattered micro-features into a certain
verdict? Through the classification head — the stage that flattens 3D spatial intelligence into a 1D decision vector
and reasons over it as a whole.

### Before flattening
Convolution and pooling are specialised feature extractors that build intelligence locally — no neuron stares at the
whole image. Their output is still locked in a 3D format, height × width × depth. That structure is the strength of
extraction but a hard limit for classification: a spatial grid cannot map to category labels, and a holistic decision
must cross-reference every detected feature against all the others.

### The flattening layer
Flattening bridges 3D convolutional space and 1D decision space, and loses nothing — every activation stays
intact, only the arrangement changes. A final map of height 7, width 7 and depth 512 unrolls to 7 × 7 × 512 =
25,088 elements: a detailed digital fingerprint of the image.
> *FROMFE AT UREMAPTOVERDICT — FL AT TEN , DENSEL AY ERS , SOFTMAX*
> *3D FEATURE MAP                                        FLATTEN                                                DENSE LAYERS                                           SOFTMAX*
7 × 7 × 512                                           25,088 values                                          4096 → 1024 → 256                                      10 classes
height × width × depth                                one 1D vector, nothing lost                            ReLU between; the “brain”                              probabilities summing to 100%
> *WHY FL AT TEN                                                                                                   THE CL ASSIFICATION HEAD*
convolution and pooling leave data locked in a 3D grid                                                          every neuron connects to every neuron in the next layer —
(H × W × D); a grid cannot map to category labels                                                               no more local scanning; the whole vector at once
7 × 7 × 512 = 25,088 — a digital fingerprint of the image                                                       “whiskers” + “fur texture” + “pointy ears” → cat
flattening rearranges; it does not destroy a single activation                                                  each layer: output = activation(W · x + b)
THE FUNNEL
4,096 neurons
1,024 neurons
256 neurons
10 classes
broad, diverse features funnel into one razor-sharp answer
*Figure 4.1 The flow from feature map to probabilities, and the funnel of neurons that narrows to the answer.*

### The classification head
The vector feeds fully connected, or dense, layers. If the convolutional layers are the eyes, these are the brain:
every neuron links to every neuron in the next layer, so the entire feature vector arrives at once and disparate clues
combine — "whiskers detected" at top left, "fur texture" in the middle, "pointy ears" at top right — into "this is a cat".

### Inside the head
Each layer computes output = activation(W · x + b), with ReLU in the hidden layers to suppress negatives and
model complex class relationships. The layers narrow like a funnel — 4,096 neurons to 1,024 to 256 to the number
of classes, 10 for a digit recogniser — so broad features converge on a sharp answer. The final scores pass
through Softmax, which normalises them into a probability distribution summing to 100%.

## Transfer Learning and Fine-Tuning
*Topic 5 of 7 · Serves Learning Objective 4*

### Fifty scans, no supercomputer
A medical AI trained from scratch on fifty scans would be a disaster. A digital brain that has already studied
millions of images can be borrowed and adapted instead — the cheat code of modern AI.

### Why training from scratch is expensive
A modern vision model trained from zero needs millions of labelled images, weeks of GPU time and thousands of
dollars of energy. Someone who can read does not relearn the alphabet for a medical textbook; they focus on the
terminology. Pre-trained models trained on datasets such as ImageNet have already mastered edges, textures,
shapes and structure, and transfer learning applies that visual intelligence to a new task.

### Freeze the featuriser, swap the head
The network splits into two blocks. The featuriser base is frozen — its weights locked so its visual vocabulary
stays intact — and the old classification head is sliced off and replaced by a task-specific head. A model that
looked at a million generic images can detect a factory defect by keeping the frozen base and training only the
small new head: learning transfers from a source domain to your target domain.
> *BORROWATRAINEDBRAIN — FREEZETHEFE AT URISER , SWAPTHEHEAD*
THE PRE-TRAINED MODEL
conv             conv             conv           conv           conv           →                old head
sliced off
⇒                your new head
trained on your data
→       your classes
e.g. factory defects
FROZEN FEATURISER · edges, textures, shapes learned on ImageNet — weights locked
> *FEATURE EXTRACTION                                                                                                FINE-TUNING*
freeze every base layer; train only the new final layer                                                           unfreeze some or all deep layers
minutes of training, minimal compute, resists overfitting                                                         a very small learning rate — a gentle nudge that specialises
ideal when your dataset is very small                                                                             vision to your data without forgetting the foundations
THESTR AT EGYCHE AT SHEET
> *SMALL DATA · SIMILAR TASK                                                                                      LARGE DATA · SIMILAR TASK*
Feature extraction — freeze the base                                                                           Fine-tune — tweak the base
> *SMALL DATA · DIFFERENT TASK                                                                                    LARGE DATA · DIFFERENT TASK*
Tricky: freeze early layers, train the rest                                                                    Fine-tune deeply, or train from scratch
training from scratch needs millions of labelled images, weeks of GPU time and thousands of dollars — reuse instead
*Figure 5.1 A pre-trained model with its head swapped, the two strategies, and the cheat sheet that chooses between them.*

### Feature extraction versus fine-tuning
Feature extraction treats the base as an unchangeable blueprint: freeze every base layer and train only the new
final layer. A tiny fraction of parameters updates, so training takes minutes, needs little compute and resists
overfitting — ideal for very small datasets. Fine-tuning unfreezes some or all of the deep convolutional layers and
trains them with a very small learning rate, a gentle adjustment that specialises the network's vision to your data
without forgetting its foundations.

### The strategy cheat sheet
Two variables decide: dataset size and similarity to the original task. Small data and a similar task — a new animal
breed after ImageNet — call for feature extraction with the base frozen. Large data and a similar task allow fine-
tuning for maximum accuracy. Small data and a different task, such as ultrasound images, is tricky: freeze the
earliest layers that detect basic lines and retrain the rest. Large data and a different task permit deep fine-tuning
or even training from scratch.

## Evaluation Metrics

### Part C: CNN Evaluation and Regularisation — Lesson 3
*Topic 6 of 7 · Serves learning objective 5*
99% accurate and useless
A model claiming 99% accuracy can be completely useless — guessing "healthy" for every patient because it is
lazy. Raw accuracy is the biggest trap in machine learning; the metrics below keep a model honest.

### The confusion matrix
The confusion matrix maps every prediction against the ground truth in four quadrants. A true positive predicts
yes and reality is yes; a true negative predicts no correctly. A false positive, a Type I error, cries wolf — yes when
reality is no. A false negative, a Type II error, misses the signal — no when reality is yes.
> *THE99 % TRAP — THECONFUSIONM AT RIXANDTHEMETRICSTH AT KEEPAMODELHONEST*
> *CONFUSION MATRIX                                                                              ACCURACY*
a snapshot — a lie on imbalanced data
(TP + TN) / total
ACTUAL YES               ACTUAL NO
PRECISION
PRED                  TP                     FP                                                           purity of “yes” — when false alarms cost
TP / (TP + FP)
YES                  hit             Type I · cries wolf
RECALL
completeness — when a miss is disastrous
> *FN                    TN                          TP / (TP + FN)*
PRED
NO         Type II · misses it      correct rejection
F1 SCORE
harmonic mean — punishes imbalance
every prediction against the ground truth                                                     2 · P · R / (P + R)
WHEN EACH ONE RULES
> *THE TRAP                                                                          OPTIMISE PRECISION                                  OPTIMISE RECALL*
fraud in 1% of data: predict “no” always                                          spam filters, medical alerts, legal                 rare disease, fraud, nuclear safety —
→ 99% accuracy, zero fraud caught                                                 red flags — crying wolf is expensive                catch every case; tolerate false alarms
Precision 100% and recall 0%: a plain average says 50%, the harmonic mean says 0 — F1 keeps the model honest
*Figure 6.1 The four quadrants, the four formulas, and when precision or recall must rule.*

### Accuracy and its trap
Accuracy is TP + TN over all predictions — a quick snapshot that hides the failures that matter. If fraud is 1% of
the data, a model that says "no fraud" every time scores 99% and catches nothing. Accuracy is reliable only when
classes are balanced.

### Precision and recall
Precision asks: when the model flags yes, how often is it right? It is TP over TP + FP, the purity of positive
predictions, and it rules wherever a false alarm is costly — a client email marked as spam, an unnecessary
procedure from a medical alert, a false legal red flag. Recall asks: of all the real positives, how many were caught?
It is TP over TP + FN, the completeness of the model, and it rules where a miss is disastrous — a rare disease on a
scan, a genuine fraudulent transaction, a hazard at a nuclear plant, where a few false alarms are acceptable.

### The F1 score
Precision and recall trade off: raising one usually lowers the other. F1 balances them as 2 × precision × recall ÷
(precision + recall) — a harmonic mean, not a plain average. A plain average lets a high number mask a low one;
with 100% precision and 0% recall it would give a passing 50%, while F1 falls to 0. That severity is what makes F1
the standard for real-world performance.

## Regularisation
*Topic 7 of 7 · Serves Learning Objective 5*

### Stopping the network from cheating
Give a deep network enough capacity and it will memorise the training data word for word, including every useless
background artefact — and fail in production. Regularisation forces real learning.

### The overfitting trap
Millions of parameters let a model take a shortcut: memorising the quirks, lighting variations and background
artefacts of the training set. The signature is unmistakable — flawless training accuracy and a collapse on
unfamiliar data. Regularisation does not make the model less capable; it adds structural constraints that bias it
toward simpler, more transferable solutions.
> *STOPTHENETWORKCHE AT ING — DROPOU T, B AT CHNORMALIS AT ION , D ATA AUGMEN TAT ION*
T H E OV E R F IT T I N G T R A P                 millions of parameters memorise quirks, lighting and background artefacts — flawless training accuracy, collapse on real data
> *DROPOUT                                                                  BATCH NORM ALISATION                                                   DATA AUGMENTATION*
Bernoulli mask,                                                                                           GEOMETRIC: crop, rotate, scale
1 · mini-batch arrives
p = 0.5: half the                                                                                         → spatial invariance
hidden neurons                                          2 · mean and variance                             PIXEL-LEVEL: brightness, contrast,
silenced per pass                                                                                         colour jitter → photometric robustness
3 · normalise: mean 0, var 1
breaks co-adaptation — no neuron can lean on a                                                4 · scale γ and shift β                              LABEL INTEGRITY
neighbour that may vanish; redundant, robust features
fixes internal covariate shift — layers stop chasing a                    flip a road scene — fine
test time: all on, weights scaled by p — an ensemble
moving target; faster rates, faster convergence, a mild                   flip a “6” — it becomes a “9”
regulariser that can replace dropout
Regularisation does not make the model less capable — it biases it toward simpler, transferable solutions
*Figure 7.1 Three defences against memorisation: random deactivation, stabilised layer inputs, and more data for free.*
Dropout
Adjacent neurons develop a reliance on one another — co-adaptation — producing brittle paths where a feature is
recognised only when a specific pair fires together. Dropout breaks this with stochastic deactivation: each training
pass applies a Bernoulli mask, typically with p = 0.5, silencing half the hidden neurons. A neuron that cannot rely
on neighbours that may vanish becomes an independent, robust detector, and the network builds redundant,
distributed representations. At test time every neuron is active and the weights are scaled by p, which acts like
averaging an exponential ensemble of sub-networks.

### Batch normalisation
As weights update, the distribution of each layer's inputs shifts — internal covariate shift — so deeper layers
chase a moving target. Batch normalisation normalises each layer's inputs to zero mean and unit variance across
every mini-batch, then applies two learnable parameters, scale γ and shift β, so the layer keeps its expressive
range. It permits much faster learning rates without divergence, and the slight statistical noise of each batch
makes it a mild regulariser that often reduces or removes the need for dropout.

### Data augmentation
The best cure for overfitting is more data, but collecting it is slow and expensive. Data augmentation applies
random transformations to existing samples: geometric — cropping, rotation, scaling — teaches spatial
invariance; pixel-level — brightness, contrast, colour jitter — builds robustness to lighting. Augmentations must
preserve label integrity: flipping a road scene horizontally is fine, but flipping a handwritten 6 can turn it into a 9.

## Consolidation

### Concept map

*One-page concept map from the PDF — see the module deck for the full diagram.*
> *MODULE2ONONE PA GE — FROMPIXELSTOAPROBABILIT Y, ANDHOWTOTRUSTIT*
CONVOLUTION AL NEURAL NE T WORKS
look locally, share weights, shrink the map, decide globally
> *PA RT A · CNNARCHITECTUREANDFE AT UREEXTRACTION*
TOPIC 1 TOPIC 2 TOPIC 3
Introduction to CNNs                                              Convolutional layers                                                Pooling and feature extraction
dense nets flatten, explode, lose location                        filter = dot product over full depth                                max: strongest signal · average: diffuse context
sliding 3 × 3 filters + weight sharing                            stride and padding set ⌊(N − F)/S⌋ + 1                              invariance, compression, receptive fields, less overfitting
edges → motifs → objects; translation invariance                  32 × 32 × 3 → six 5 × 5 × 3 → 28 × 28 × 6                           conv → activation → pool, repeated
> *PA RT B · CLASSIFIC AT IONANDTRANSFERLEARNING*
> *TOPIC 4                                                                                             TOPIC 5*
Fully connected layers                                                                              Transfer learning and fine-tuning
flatten 7 × 7 × 512 = 25,088, nothing lost                                                          freeze the featuriser, swap the head
dense funnel 4096 → 1024 → 256 → classes                                                            feature extraction vs fine-tuning at a tiny rate
Softmax → probabilities summing to 100%                                                             cheat sheet: data size × task similarity
> *PA RT C · E VA LU AT IONANDREGULARIS AT ION*
> *TOPIC 6                                                                                             TOPIC 7*
Evaluation metrics                                                                                  Regularisation
TP, TN, FP (Type I), FN (Type II)                                                                   dropout p = 0.5 breaks co-adaptation
accuracy lies at 99%; precision vs recall by cost                                                   batch norm: normalise, then γ and β
F1 = harmonic mean — punishes imbalance                                                             augmentation multiplies data — keep labels intact
> *THREADSTH AT RUNTHROUGHTHEWHOLEMODULE*
LOCAL FIRST, GLOBAL LAST
Convolution and pooling see small patches and keep spatial context; only after flattening do dense layers weigh every
clue together to decide.
REUSE BEFORE YOU RETRAIN
A featuriser trained on ImageNet already knows edges, textures and shapes; the smart move is to freeze it and train a
head, fine-tuning only when data allows.
> *MEASURE WHAT MATTERS, THEN CONSTRAIN*
Accuracy hides failure; precision and recall name the cost of each error. Dropout, batch norm and augmentation keep
the model learning rather than memorising.

### Glossary

| Term | Definition | Topic |
| --- | --- | --- |
| Parameter explosion | Every pixel connecting to every neuron in a dense network — millions of weights that memorise rather than learn | 1 |
| Weight sharing | The same small filter applied at every image position, keeping parameters few and finding a pattern anywhere | 1 |
| Receptive field | The patch of the original image a unit can see; grows as maps are pooled deeper into the network | 1, 3 |
| Translation invariance | Recognising a feature regardless of where it appears, achieved through max pooling | 1, 3 |
| Filter (kernel) | A small window of learnable weights that computes a dot product at each position, spanning the input's full depth | 2 |
| Feature (activation) map | A filter's outputs across the image — high where its pattern was found | 2 |
| Stride | How many pixels the filter moves each step; output size = ⌊(N − F)/S⌋ + 1 | 2 |
| Padding (same / valid) | A zero border so the output keeps the input's size; or no border, so the map shrinks | 2 |
| Max / average pooling | Keep the strongest value in each window; or the mean of the window | 3 |
| Flattening | Unrolling a 3D feature map into a 1D vector with no loss — 7 × 7 × 512 becomes 25,088 | 4 |
| Softmax | Normalising raw class scores into probabilities that sum to 100% | 4 |
| Pre-trained model / | A network trained on a large dataset such as ImageNet whose featuriser                    convolutional base is reused | 5 |
| Feature extraction vs fine- | Freeze the base and train only the new head; or unfreeze deep layers and tuning                        train them at a very small rate | 5 |
| Confusion matrix | Predictions against ground truth in four quadrants: TP, TN, FP (Type I), FN (Type II) | 6 |
| Precision / recall | TP ÷ (TP + FP), purity of positives; TP ÷ (TP + FN), completeness of positives | 6 |
| F1 score | 2PR ÷ (P + R) — the harmonic mean of precision and recall, which punishes imbalance | 6 |
| Dropout | Randomly silencing neurons during training (typically p = 0.5) to break co- adaptation | 7 |
| Batch normalisation | Normalising each layer's mini-batch inputs to zero mean and unit variance, then scaling by γ and shifting by β | 7 |
| Data augmentation | Creating new training samples by geometric and pixel-level transformations that preserve the label | 7 |


### Self-check
Ungraded retrieval practice. Answer from memory first, then check; the topic reference tells you where to look.
**Q1.** Name the three problems a dense network has with a 256 × 256 image.
> Flattening to 65,536 numbers destroys spatial relations; parameter explosion; and the location problem — a cat learned in
> the centre is unknown in the corner. Topic 1
**Q2.** Why does a 5 × 5 filter on an RGB image hold 75 weights rather than 25?
> A filter spans the input's full depth: 5 × 5 × 3 processes all three colour channels together. Topic 2
**Q3.** A 32 × 32 input, 5 × 5 filter, stride 1, no padding. What is the output size, and what is the volume after six
> filters?
> ⌊(32 − 5)/1⌋ + 1 = 28; six maps stack into 28 × 28 × 6. Topic 2
**Q4.** Max-pool the quadrant 1, 1, 5, 6 and average-pool 2, 2, 9, 4.
> 6 and 4.25. Max keeps the peak; average spreads credit across the region. Topic 3
**Q5.** Does flattening a 7 × 7 × 512 map lose information? How long is the vector?
> No — only the arrangement changes. 7 × 7 × 512 = 25,088 elements. Topic 4
**Q6.** You have a small dataset of ultrasound images and an ImageNet model. Which strategy, and why?
> Small data, different task — the tricky quadrant: freeze the early layers that detect basic lines and retrain the rest. Topic 5
**Q7.** Fraud appears in 1% of transactions. Why is 99% accuracy meaningless, and which metric must be high?
> Predicting "no fraud" always scores 99% and catches nothing. Recall must be high — missing a real case is the costly error.
> Topic 6
**Q8.** Precision is 100% and recall 0%. What does a plain average say, and what does F1 say?
> Plain average 50%; F1, the harmonic mean, is 0 — it punishes the imbalance. Topic 6
**Q9.** What does dropout do at training and at test time, and why can batch normalisation reduce the need for it?
> Training: a Bernoulli mask (p = 0.5) silences half the neurons; test: all active, weights scaled by p. Batch norm's per-batch
> noise is itself a mild regulariser. Topic 7
