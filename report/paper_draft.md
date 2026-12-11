---
title: "Threshold Repairability and Shared-Annotation FROC Certificates for External Lung-Opacity Detection"
author:
  - "Pouyan Delivandani^1^"
  - "Mohammad Amin Hajialirezaei^2^"
author-details: |
  ^1^ Department of Computer Engineering, Imam Khomeini International University, Qazvin, Iran.

  ^2^ Department of Computer Engineering, K. N. Toosi University of Technology, Tehran, Iran.

  Corresponding author: Pouyan Delivandani, <Pouyan.Delivandani@edu.ikiu.ac.ir>.

  Mohammad Amin Hajialirezaei: <mohammadamin.hajialirezaei@email.kntu.ac.ir>.
bibliography: references.bib
link-citations: true
reference-section-title: References
draft-status: "Research manuscript for supervisor review"
---

## Abstract

**Background:** A detector can miss an opacity because its score is too low or because none of its saved boxes covers the finding. An external comparison also depends on which findings the reference standard includes. We asked how much sensitivity a single score cutoff could recover in each run, and how the difference between detectors would change if both were scored against the same hypothetical omissions.

**Methods:** This retrospective study used 5,000 RSNA radiographs in patient-disjoint training, validation and test partitions (3,500/750/750). All five runs per detector were retained. A protocol frozen before external inference applied
the same checkpoints without adaptation to 3,000 VinDr-CXR images, including
84 images with 95 strict-target boxes. For each run we compared its best observed recall at a fixed false-positive allowance with the maximum one-to-one matching of its saved boxes. We then deleted every possible single reference and every pair in turn, rematched detections and reapplied the budget. A separate bootstrap resampled patients (RSNA) or images (VinDr) and trained runs. The external protocol preceded inference. The repairability and deletion questions arose after the external loss was observed.

**Results:** With an allowance of one false positive per four images on average,
the best recall attainable by varying each run's cutoff fell from 36.6% on RSNA
to 8.6% on VinDr for Faster R-CNN and from 26.6% to 3.4% for YOLO11s.
Lowering the collection floor tenfold and tripling the detection cap still left full-cohort upper bounds of 22.7% and 12.8%, respectively, at the same allowance.
Even with scores ignored, one-to-one matching left 43.2% of the VinDr reference
boxes unmatched for Faster R-CNN and 81.9% for YOLO11s, averaged across runs.
At the frozen cutoffs, recall fell from 35.1% to 1.9% for Faster R-CNN and from
19.5% to 0.4% for YOLO11s. Faster R-CNN retained higher external AP, although
most external FROC intervals for the difference between detectors included zero.
At the one-per-four budget, removing the same two VinDr reference boxes for both
detectors left Faster R-CNN ahead by 3.66 to 5.81 recall percentage points across
all possible pairs. Allowing each detector its own pair widened that range to
3.44 to 6.88 points.

**Conclusions:** Neither pipeline recovered its internal recall by changing the cutoff at the stated budget. Separate FROC curves conceal whether the two detectors depend on the same reference objects. Applying each omission to both exposes that dependence while leaving its clinical plausibility open.

## 1. Introduction

A low external recall poses a practical question before a detector is retrained. Would lowering its confidence cutoff recover opacities at an acceptable number of false positives, or do the saved predictions already lack the boxes needed to localize them? A free-response receiver operating characteristic (FROC) curve answers the cutoff question for one reference set. It cannot tell a reader whether two detectors' curves depend on the same lesions.

We encountered both questions when we applied two RSNA-trained detectors to VinDr-CXR. The RSNA challenge marked opacities suspicious for pneumonia, whereas VinDr used a separate local lung-opacity category. An evaluator can specify exactly which label counts in each dataset. The observations still leave open whether the same radiographs would be labeled alike. For this reason we ask what happens to the *between-detector* recall difference when the same reference box is omitted from every evaluation. Holding the predictions fixed lets us distinguish a change of references from an improvement to the detector. We formulated these two analyses after observing the external decline.

We compare Faster R-CNN and YOLO11s using common data, preprocessing and
evaluation, with stochastic augmentation disabled and five training runs per
detector. The internal partitions are patient-disjoint. The external protocol
was locally frozen before full inference, not publicly preregistered; the
internal analysis was retrospective. Optimization and numerical-precision
differences remain, so the comparison concerns these implementations rather
than architecture alone. We do not claim the first discovery of
detector score-scale mismatch. Instead, we examine what that mismatch can and
cannot explain about the observed external failure.

We first ask how much recall a cutoff could recover and how many reference
objects any one-to-one assignment of the saved boxes could cover. The cutoff ceiling is
the best recall available within the false-positive allowance; the geometric
ceiling asks how many reference objects could be matched if candidate scores
and assignment order were ignored. Together, these ceilings distinguish limits
imposed by score ordering and assignment from limits of the available boxes.
Joint resampling across images or
patients and training runs measures the uncertainty of these comparisons.

We then examine hypothetical annotation changes that are shared across all
detectors and runs. We derive conservative FROC bounds for reference insertions
and deletions, and compute exact ranges for shared single and pair deletions.
A counterexample proves that these paired ranges cannot be recovered from
the individual FROC curves alone. This provides a specific methodological
contribution beyond comparing detector accuracy. The analysis measures how
annotations could affect the conclusion; it does not identify which annotations
are wrong. Supporting calibration, stress-test, explanation and implementation
analyses are provided in the [supplement](../docs/SUPPLEMENTARY.md).

## 2. Related Work

### 2.1 Detector scores and operating-point assessment

Küppers et al. introduced multivariate detection-confidence calibration,
including dependence on predicted location and box scale
[@kuppers2020calibration]. Kuzucu et al. subsequently showed how shared score
thresholds and inconsistent detection populations can distort joint accuracy
and calibration comparisons; AP alone does not select an operating threshold
[@kuzucu2024calibration]. This motivates separate reporting of AP/PR,
validation-selected thresholds, and FROC here. We evaluate existing prediction
sets and fit no calibration model. Supplementary D-ECE is a descriptive,
detection-level statistic of the emitted-detection population, dependent on
support and binning; it is not clinical-risk calibration.

### 2.2 RSNA methodology and direct detector comparisons

The RSNA resource augments NIH chest radiographs with expert opacity boxes and
categorical labels, including an adjudication process [@shih2019rsna]. Its
official dataset description identifies the radiologist annotation workflow
and conversion to DICOM with limited demographic and projection tags
[@rsna2022datasetdescription]. The challenge evaluated a custom image-aggregated
score across IoU thresholds 0.40--0.75 [@rsna2018challenge]. Our internal COCO
AP protocol uses different matching/aggregation and IoU ranges; its values are
not challenge leaderboard scores.

Direct RSNA comparisons already exist. Wu et al. compare an anchor-free
detector with SSD, Faster R-CNN, RetinaNet, and FCOS, alongside augmentation
and focal-loss ablations [@wu2024pneumonia]. More recently, Chinnam et al.
compare YOLOv8l, Faster R-CNN with FPN, and Deformable DETR on RSNA, reporting
accuracy and speed and selecting a confidence cutoff using validation
[@chinnam2026modern]. Their reported input resolutions differ by detector;
their split, model scales, and evaluation choices also differ from ours.
Neither paper's numerical results are directly interchangeable with this
benchmark. Our focus is how much of the external performance loss is recoverable by a
cutoff change, and how reference uncertainty affects that assessment.

### 2.3 Implementation and reporting context

Faster R-CNN combines region proposals with a second-stage classifier and box
regressor [@ren2015fasterrcnn]; FPN supplies multiscale features
[@lin2017fpn]. The YOLO11s implementation is identified by its pinned
Ultralytics release and model configuration
[@ultralytics2026release; @ultralytics2026yolo11config]. These specify the
compared implementations without implying a causal effect of detector family.

CLAIM 2024 recommends explicit data partitions, reference standards,
uncertainty, reproducibility, and reporting of unavailable information
[@tejani2024claim]. We use its distinction between internal and external
testing; `validation` below denotes the model-optimization partition used for
checkpoint and threshold selection. The accompanying reporting crosswalk
records remaining gaps and is not a certification of compliance.

### 2.4 External testing under a different annotation ontology

VinDr-CXR provides radiologist-annotated local findings and separate global
labels [@nguyen2022vindr]. Its local lung-opacity category is not an identical
reference standard to RSNA's pneumonia-like opacity target. External testing
therefore assesses cross-dataset and cross-annotation-ontology transportability.
Holding checkpoints and operating rules fixed allows ranking transport to be
examined separately from the transport of absolute performance and emissions.
It does not isolate which dataset or implementation difference causes a shift.

Zech et al. demonstrated variable cross-hospital chest-radiograph performance
and dataset-associated signals in pneumonia classification
[@zech2018generalization]; that evidence motivates external testing without
providing a localization benchmark interchangeable with ours. Reinke et al.
describe how prevalence, reference definitions and aggregation affect image
analysis metrics [@reinke2024pitfalls]. Positive-frequency standardization here
is a sensitivity calculation, not a fitted label-shift correction: label-shift
methods rely on assumptions about stable conditional distributions that are
not established across these datasets [@lipton2018labelshift]. Training-run
resampling reflects benchmark variability [@bouthillier2021variance], while
FROC describes lesion localization against false-positive burden
[@chakraborty2010freeresponse]. These methods provide the basis for our evaluation. The shared-reference
sensitivity question is addressed separately below.

### 2.5 What a shared reference set adds to detector evaluation

Ordinary FROC gives lesion recall at a specified false-positive allowance for the supplied references. Its two marginal curves do not record which lesions the detectors have in common. If inclusion of a lesion is disputed, both detectors and all their training runs must be evaluated against the same decision about that lesion. The table shows how this question differs from earlier detector and reference-standard studies.

| Study or method | What changes in the evaluation? | What is measured? |
|---|---|---|
| TIDE [@bolya2020tide] | An oracle corrects one detection-error category at a time. | The change in AP attributable to correcting that category. |
| LRP and optimal LRP [@oksuz2018lrp; @oksuz2021lrp] | The confidence threshold varies against fixed references. | A combined localization, false-positive and false-negative error, and the threshold that minimizes it. |
| Noise-Aware Evaluation [@murrugarra2025noise] | A model of annotation-corner discrepancies changes the overlap credited to a predicted box. | Noise-aware IoU and the resulting range of AP. |
| Reader variability in pulmonary embolism [@zhou2019reference] | Radiologists reread discordant CT findings and establish a consensus reference. | How lesion-level detection performance changes across observed reference readings. |
| Decision Reliability Profiles [@alzhrani2026drp] | Selected cases are removed from both models' additive test losses. | The fewest case deletions that erase or reverse the observed advantage. |
| Shared-Annotation FROC (this study) | One or two reference boxes are omitted from every run of both detectors. Images and predictions remain. | The exact range of the between-detector recall difference after rematching and enforcing the FP/image allowance in each run. |

Our contribution is this paired, object-level sensitivity calculation for the specified FROC rule. Removing a reference may change a surviving match and move a score cutoff outside the false-positive allowance. Proposition 2 shows why two complete marginal curves cannot determine the resulting range. The finite deletion scenarios do not assign a probability of error to any clinical annotation.

Serial allocation with fixed preferences has established monotonicity properties [@ehlers2009allocation]. Earlier work also examined annotation-dependent rankings [@lampert2016annotation] and sensitivity to removing observations [@broderick2023amip]. Our nonredundancy result concerns the specified FROC rule; it does not establish priority over every prior sensitivity method. We make no empirical claim of superiority over TIDE or LRP. No such benchmark comparison was performed.

## 3. Materials and Methods

### 3.1 Dataset, target, and patient-disjoint split

We used the Stage 2 training set from the 2018 RSNA Pneumonia Detection
Challenge. The complete source contains 26,684 labeled radiographs and 9,555
positive boxes. The single foreground category was `Lung Opacity`; `Normal`
and `No Lung Opacity / Not Normal` remained zero-box negative studies.

Compute constraints motivated a deterministic 5,000-study subset, without a
formal sample-size or power calculation. Selection used seed 17, SHA-256
ordering, and the three label strata while keeping each NIH patient group
together and tracking source stratum proportions. The other 21,684 studies
were excluded for compute scope. The Kaggle `patientId` identifies an
examination, so the official RSNA mapping supplied NIH patient keys. Selected
studies came from 2,136 patient groups; train/validation/internal-test patient-key
intersections were empty.

For cohort description, split manifests were matched to original DICOM files.
Header-only extraction retained aggregate age, sex, and projection counts.
All 5,000 age elements had VR `AS` but bare numeric values without required
D/W/M/Y units. Values from 0 to 120 were interpreted as nominal years; one
out-of-range value was excluded. Quartiles used linear percentiles. Sex and
projection were counted as encoded, with percentages based on all studies in
each partition.

Table 1. RSNA cohort and limited DICOM-header characteristics by partition.

| Characteristic | Training | Validation | Internal testing | Total |
|---|---:|---:|---:|---:|
| Studies | 3,500 | 750 | 750 | 5,000 |
| Patient groups | 1,492 | 321 | 323 | 2,136 |
| Opacity-positive, n (%) | 798 (22.8%) | 169 (22.5%) | 169 (22.5%) | 1,136 (22.7%) |
| Reference boxes | 1,267 | 277 | 268 | 1,812 |
| Age, median [IQR], nominal y | 50 [36--60] | 49 [34--59] | 47 [35--61] | 49 [36--60] |
| Age summary, n | 3,499 | 750 | 750 | 4,999 |
| Age unavailable, n (%) | 1 (0.03%) | 0 (0.0%) | 0 (0.0%) | 1 (0.02%) |
| Female, n (%) | 1,614 (46.1%) | 399 (53.2%) | 349 (46.5%) | 2,362 (47.2%) |
| Male, n (%) | 1,886 (53.9%) | 351 (46.8%) | 401 (53.5%) | 2,638 (52.8%) |
| AP, n (%) | 1,690 (48.3%) | 348 (46.4%) | 325 (43.3%) | 2,363 (47.3%) |
| PA, n (%) | 1,810 (51.7%) | 402 (53.6%) | 425 (56.7%) | 2,637 (52.7%) |
| Sex / projection missing, n | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

No other sex or projection category was observed. These header fields are
study-level descriptors, not independently verified clinical demographics.

#### Canonical preprocessing

The annotation audit found no malformed, non-positive-area, off-image, or
exact duplicate positive boxes. One conversion path checked DICOM pixel arrays
for finite content, inverted `MONOCHROME1` where needed, and applied per-image
min-max scaling to 8-bit grayscale PNG. COCO annotations were canonical; the
YOLO labels were derived from the same records. Both pipelines used 640-pixel
inputs and their disclosed native resizing paths. Source hashes and split
records are indexed in [Supplementary Section S1](../docs/SUPPLEMENTARY.md#s1-cohort-split-and-provenance-records).

### 3.2 Detector pipelines and controlled training factors

The models were Torchvision `fasterrcnn_resnet50_fpn_v2` and Ultralytics
YOLO11s (`8.4.110`), both initialized from COCO weights and adapted to the
single foreground class. Both used SGD, at most 30 epochs, validation
mAP@0.5:0.95 checkpoint selection and early stopping after at least eight
epochs, and seeds 17, 42, 137, 271, and 314. Stochastic augmentation was
disabled, including the Ultralytics-only mosaic, mixup, cutmix, copy-paste,
color, flip, geometric, erasing, and multi-scale transforms.

Faster R-CNN used physical batch 2 with two-step accumulation, float16 AMP,
frozen pretrained BatchNorm statistics, learning rate 0.005, and a
validation-plateau scheduler. YOLO11s used batch 4, bfloat16 forward/backward
with float32 assignment/loss, native BatchNorm updates, and one-epoch warmup
to a constant learning rate of 0.001. These exceptions followed numerical
stability diagnostics before accepted benchmark training. Thus the training
budget framework and data controls were common, but optimization, precision,
losses, and assignment were not identical. Full configurations are indexed in
the [implementation record](../docs/SUPPLEMENTARY.md#s8-decisions-limitations-and-reproduction).

Equal nominal batch size per optimizer update did not make the training procedures identical. Gradient accumulation combined gradients across two Faster R-CNN minibatches, while YOLO updated its BatchNorm statistics during a single four-image minibatch. Each architecture was observed with one accepted training recipe, so the effects of normalization, optimizer schedule and training precision cannot be estimated separately. Our same-checkpoint precision check changes the inference path on the same images; it addresses one measurable implementation difference.

### 3.3 Five retained runs and common evaluation

All five accepted training attempts per detector were retained, including a
YOLO11s run with no detections at the shared cutoff. None was replaced because
of internal-test behavior. Seed labels identify reproducible runs; they are
not matched stochastic blocks across frameworks. Checkpoints were selected
using validation mAP before internal testing.

Both adapters emitted source-image `xyxy` boxes, canonical categories, and
scores to one evaluator. COCO AP used the official pycocotools protocol
[@lin2014coco] at IoU 0.50 and averaged over 0.50:0.95, with a retained score
floor of 0.001 and at most 100 detections per image. Single-point precision,
recall, and F1 were global micro metrics within each run at match IoU 0.50;
run summaries used equal-run means and sample SDs. The matcher processed
predictions in stable descending-score order, choosing the highest-IoU
unmatched same-class reference without reuse. Native NMS used IoU 0.50.
Zero detections contributed zero precision, recall, and F1 by the declared
convention. Mean matched-box IoU and Dice were undefined without a true
positive and excluded misses; they used five Faster R-CNN and four YOLO11s
runs and remain secondary localization diagnostics.

### 3.4 Operating-point protocols and exact-score FROC

The shared cutoff of 0.25 was a protocol-sensitivity endpoint, not a
deployment choice. Five-run exploratory test sweeps used 99 thresholds from
0.01 to 0.99. Official PR curves came from the COCO interpolated precision
tensor at 101 recall positions, independently of this threshold grid. Test
curve optima were descriptive and did not select operating thresholds.

Historical detector-specific thresholds maximized arithmetic mean validation
F1 across seeds 17, 42, and 137 on the same 99-point grid; exact ties favored
the higher threshold. They were frozen and applied unchanged to all five test
runs. A separate post-hoc sensitivity applied the identical rule to validation
predictions from all five frozen checkpoints per detector, then applied its
thresholds unchanged to the same five test runs. Test labels were not used in
either selection. The five-run sensitivity was not prospectively frozen and
did not replace the historical three-run rule.

FROC evaluated every unique retained score in descending order, plus an empty
upper sentinel and the lower candidate endpoint. Separate inference-only
prediction collection used the same ten frozen checkpoints, 750 images,
annotations, preprocessing, matcher, NMS, and detection cap, with a candidate
floor of 0.00001. No retraining or threshold optimization on test outcomes was
performed. At each prespecified budget (0.125, 0.25, 0.5, 1, and 2 FP/image),
each run contributed its highest observed sensitivity without exceeding that
budget. Tied scores entered together; a tied-score group was not partially
admitted to fill a budget. No interpolation or extrapolation was used. Means and sample SDs
summarized five runs per detector. The frontier remains conditional on the
candidate floor; an endpoint below a budget is reported as floor-limited.

### 3.5 Frozen VinDr external testing

We included the complete official VinDr-CXR v1.0.0 test release obtained through
credentialed PhysioNet access [@nguyen2021vindrrelease; @pollard2026physionet].
The source describes consensus test annotations from three initial radiologists
and two reviewers [@nguyen2022vindr]. The strict target concept was `Lung opacity`,
mapped only to the exact released local label `Lung Opacity`. Consolidation,
Infiltration, Atelectasis, ILD, global Pneumonia, and other findings were not
merged. Images without strict-target boxes remained negatives for this task,
including images with other abnormalities; those findings were not ignore regions.

RSNA asked readers to mark opacities they would suspect of pneumonia in a patient with cough and fever. Readers used frontal radiographs without clinical histories and were instructed to exclude findings such as obvious masses and linear atelectasis. The challenge release retained medium- and high-confidence boxes. A study could therefore be abnormal and still have no target box [@shih2019rsna]. VinDr-CXR gives separate local boxes for lung opacity, consolidation and infiltration. Pneumonia is an image-level diagnostic impression. Three readers independently annotated each test image, then two senior radiologists reviewed their readings and agreed on the released reference [@nguyen2022vindr; @nguyen2021vindrrelease].

We paired the two opacity labels because each provides a radiologist-drawn box for a visible pulmonary opacity. Restricting VinDr to its local `Lung Opacity` class made the overlap rule reproducible and avoided assigning a region from an image-level diagnosis. The target is narrower than pooling all findings that can appear opaque. For example, a detection matching only a `Consolidation` box counts as a false positive under the frozen rule. The mapping establishes a common localization task without establishing that the same films would receive the same boxes from both groups of readers.

The protocol fixed cohort inclusion, ontology, preprocessing, checkpoints,
endpoints, candidate floor, cap, and both transported threshold policies before
full external inference. For this original frozen evaluation, no VinDr annotations were used for training,
fine-tuning, model or checkpoint selection, threshold selection, calibration
fitting, or outcome-guided ontology, preprocessing, NMS, or endpoint changes.
No VinDr-optimized threshold was created. All ten RSNA-trained checkpoints were
applied without adaptation. AP used the common 0.001 evaluation floor; exact-score
FROC used the frozen 0.00001 collection floor, IoU-0.50 matching/NMS, and cap of
100 detections per image. Native candidate filters use strict `score > floor`;
the common evaluator uses `>=` on the retained candidates. FROC score coordinates
were not exported as operating rules.

Source checksums, complete decoding, PNG round trips, source-to-COCO equality,
common-loader compatibility, and inverse-coordinate checks preceded inference.
External conversion used the same min-max/inversion policy and frozen native
resizing, with no test-time augmentation. External inference verified float16
AMP for Faster R-CNN and bfloat16 AMP for YOLO11s. Historical internal YOLO
accuracy inference used FP32. Thus internal/external score and performance
changes cannot be attributed solely to dataset differences.

A secondary sensitivity subsequently applied the external YOLO numerical path
to the same internal images and all retained checkpoints, preserving historical
FP32 results. It used explicit bfloat16 autocast and the external disabled-TF32
policy, unchanged native preprocessing/postprocessing, candidate support,
evaluator and frozen thresholds. Historical effective TF32 flags were not
recorded, so this assesses the numerical path rather than activation dtype alone.
Candidate agreement used same-image, same-class greedy descending-IoU matching;
unmatched candidates were retained in the emission comparison. Full settings,
paired differences and matching details are in
[Supplementary Section S10](../docs/SUPPLEMENTARY.md#s10-yolo-numerical-inference-path-sensitivity).

A narrow Faster R-CNN numerical correction canonicalized a documented one-ULP
float32 inverse-coordinate overshoot at the upper image boundary. Negative
lower bounds and materially out-of-range coordinates still fail. The correction
preceded any completed external result and changed no frozen scientific setting;
it was not post-hoc external tuning. Raw-coordinate replay and the original
failed attempt are documented in
[Supplementary Section S9](../docs/SUPPLEMENTARY.md#s9-frozen-external-testing-and-transportability).

No defensible VinDr patient linkage was available in the released annotations
or inspected headers. The external resampling unit was therefore the released
image, not a verified independent patient. Repeated patients could make these
intervals too narrow.

### 3.6 Estimands and uncertainty

Two kinds of variation matter here. A bootstrap interval asks how an estimate varies across sampled observations and trained runs under the stated resampling scheme. A deletion range asks how far that estimate can move on these very images and runs when specified reference boxes are omitted. Each possible deletion enters the census once. Its endpoints are extrema and carry no assigned probabilities. Five fitted models per detector supply only five examples of training variability, however many bootstrap draws we take.

Primary pointwise 95% bootstrap intervals combined patient sampling and
stochastic training variability [@efron1993bootstrap]. In 2,000 two-stage
draws, NIH patient groups were sampled with replacement, all examinations of
each selected patient moved together, and runs were resampled independently
within detector. AP and other nonlinear metrics were reconstructed from each
resampled prediction set. Precision, recall, F1, and AP used five runs per
detector; conditional IoU/Dice used five/four defined runs. The effect estimate
was the unstandardized Faster-R-CNN-minus-YOLO11s difference.

Secondary two-sided permutation tests held checkpoints fixed and used 5,000
patient-group detector-label swaps, a plus-one correction
[@phipson2010permutation], and Holm adjustment across seven clean endpoints
[@holm1979simple]. Conditional localization used four complete same-label
pairs for this secondary test only. These p-values do not test the same
training-procedure estimand as the bootstrap intervals. No seed-aware p-value
was introduced. Those historical intervals do not incorporate threshold-selection
uncertainty and do not cover validation-selected or FROC endpoints.

The external analysis used the same inferential principles, with 2,000 draws
separately per dataset. Within each draw, observations were shared across
both detectors and all runs; trained runs were sampled independently within
detector. RSNA resampled its 323 known patient groups, while VinDr resampled
3,000 released images. Cohort-level AP, exact-score FROC, and historical-threshold
precision, recall, F1, and FP/image were reconstructed before averaging runs.
The primary estimand concerns the disclosed training procedure conditional on
its fixed training data and recipe; training patients were not resampled or
retrained. Secondary seed-17 checkpoint-conditional intervals resampled only
observations. Same-number detector seeds were not paired stochastic replicates.

Aligned internal intervals for these endpoints were computed separately and
preserve the historical analysis above. Percentile intervals are marginal 95%
intervals, not simultaneous or familywise guarantees. They condition on the
selected thresholds and retained floor/cap support; neither threshold-selection
uncertainty nor missing candidate support is resolved. Undefined draws are
reported without retrying or imputing. The post-hoc five-run threshold policy
and score/emission summaries remain descriptive. Cohorts and predictions were
never pooled, and no cross-dataset interaction test was performed in that
original analysis. The later post-hoc change intervals are specified in
Section 3.7. Labels such
as unchanged, strengthened, weakened, and reversed describe observed ordering
or raw gaps, not significance decisions. Full estimands and all intervals are in
[Supplementary Section S9](../docs/SUPPLEMENTARY.md#s9-frozen-external-testing-and-transportability).

### 3.7 Post-hoc external failure and change analyses

After observing external outcomes, a versioned exploratory protocol reused
all frozen predictions and historical thresholds. Strict reference boxes were
classified in order as matched, unmatched despite an above-threshold compatible
candidate, compatible only below threshold, partially localized, or without a
relevant retained candidate. Compatibility required IoU at least 0.50; partial
localization required best retained IoU from 0.25 to below 0.50. Candidate
availability ignores assignment competition and cannot establish recall.
Strict false positives were classified in order by overlap with an already
claimed strict target, another local finding at IoU at least 0.50, partial local
overlap, or no substantial local overlap. Nonexclusive class flags additionally
describe Consolidation, Infiltration, Atelectasis and ILD. Global labels were
excluded. No broader merged target was scored without expert instance review;
overlap never changes a strict false positive into a true positive.

For prevalence sensitivity, internal positive and negative images received
weights q/p and (1-q)/(1-p), respectively, where p is internal positive-image
frequency and q is the observed external frequency. Every event and reference
box inherits its image weight. Weighted precision uses weighted counts;
custom weighted AP integrates the interpolated precision envelope on the
canonical recall grid. Unit-weight observed AP agrees with canonical COCO AP,
but fractional event masses and bootstrap multiplicities define a custom
metric, not official COCO AP or replicated-image COCO tie handling. Recall
is invariant to this weighting. The calculation preserves internal conditional
case mix and cannot recreate external acquisition or annotation changes.

We used 2,000 joint bootstrap draws for external-minus-internal AP, FROC at
0.25 FP/image, historical-threshold recall, and differences in those changes.
Patient clusters were sampled internally and released images externally;
cohort draws were independent, and each draw was shared across all models
within a cohort. Run multiplicities were independent between detector families
but identical across domains for each trained checkpoint. The same draws
produced prevalence-sensitivity intervals, re-estimating p while holding q
fixed. Undefined draws were recorded without replacement. Intervals are
marginal and conditional on fixed thresholds, training data and retained
support. Full definitions, tests and source hashes are in
[Supplementary Section S11](../docs/SUPPLEMENTARY.md#s11-post-hoc-external-generalization-analysis).

### 3.8 Subsequent controlled implementation diagnostic

A separate exploratory protocol, designed after the preceding results were
known, compared fixed DICOM-header windowing and a factorial change in the
collection floor and detection cap. It used every strict-positive external
image and an equally sized, fixed random sample of strict negatives, with all
retained checkpoints. Historical and nested baseline predictions had to replay
exactly. Maximum one-to-one geometric coverage used bipartite matching and
was an annotation-informed upper bound, distinct from canonical threshold
recall. Paired bootstrap draws shared images and checkpoints across arms,
resampling positive and negative images separately. Marginal intervals were
conditional on this diagnostic cohort; negative-control FP/image did not
estimate full-cohort FP/image. A separate full-cohort control changed only the
AP evaluation floor on the original saved predictions. The protocol, complete
arm results and verification are in [Supplementary Section S12](../docs/SUPPLEMENTARY.md#s12-controlled-external-failure-diagnostic).

### 3.9 Fixed-output threshold repairability

The exploratory repairability protocol was specified before its new
computations, with the earlier external results already known. It reused
every saved run on both complete test cohorts. Original candidate membership,
strict target mapping, matching IoU and cap were retained. Baseline FROC,
historical counts and external maximum coverage had to replay exactly;
the internal lower-floor bundles also reproduced the original historical counts.

For a fixed run, let $R_b$ be maximum greedy-matched recall over exact score
cutoffs satisfying FP/image at most $b$, $R_{all}$ recall with all retained
candidates admitted, and $G$ the maximum-cardinality, same-class bipartite
matching count divided by the reference-box count at the same IoU. Then

$$1 = R_b + (R_{all}-R_b) + (G-R_{all}) + (1-G).$$

The terms are the cutoff ceiling, current-order FP-budget barrier, assignment
gap and unavailable retained geometry. In practical terms, the components
quantify recall available within the false-positive budget, additional recall
blocked by that budget, the loss from greedy assignment, and the reference
fraction that no one-to-one assignment of the retained boxes can cover.
They account for a fixed-output recall
shortfall, not causal shares of cross-domain loss. A strictly increasing global
score map preserves prefixes and ties, so cannot raise $R_b$ when membership,
matching and postprocessing stay fixed. Feature-dependent reranking, changed
ties, NMS, boxes, ontology, floor or cap fall outside this statement. No
calibration model was fitted and no maximizing external cutoff was exported.
Per-run ceilings are optimistic test-set envelopes; their mean is not the
performance of one common cutoff. $G$ is annotation-informed, not a deployed
operating point. Historical recall and the signed difference from $R_b$ are
reported with budget feasibility; infeasible policies are never discarded.

Joint uncertainty used 2,000 draws. Each draw sampled internal patient clusters
and external images independently, shared observation weights across runs and
detectors within each cohort, and reused checkpoint multiplicities across
domains while sampling the two detector families independently. Nonlinear
budget endpoints were recomputed before run averaging. Component and contrast
intervals are marginal; finite and undefined draw counts are retained. These
new joint intervals do not replace earlier bootstrap analyses.

Controlled copies of every run received global score powers, partial score
permutations, or removal of candidates individually compatible or incompatible
with any reference. Powers had to preserve entire FP/recall curves; permutations
preserved the score multiset and geometric ceiling. Complete compatible removal
had to eliminate coverage, while incompatible removal had to preserve geometry
and never worsen the frontier. Imposed replicates were averaged within runs;
they were not extra patient or training samples. Candidates were not refiltered
at the old numerical floor after score transformation. All original budgets,
intervention strengths and replicates are retained in
[Supplementary Section S13](../docs/SUPPLEMENTARY.md#s13-fixed-output-threshold-repairability).

### 3.10 Shared-annotation FROC certificates

This subsequent exploratory protocol kept the image universe, candidate geometry,
scores, native NMS, floor, cap, classes and IoU cutoff fixed. The canonical greedy
matcher visits candidates in stable score order and takes the best available
compatible reference; surviving reference tie order is unchanged. Crowd/ignore
rules are outside scope. An edit inserts or deletes one reference box, including
on an originally negative image. Relocation or class change costs two edits.
No original labels were changed or corrections exported.

Let $T(j),F(j)$ be cumulative TP and FP counts at whole-score prefixes, including
reject-all, and $N$ the reference count. Write $B=\lfloor b n_{images}\rfloor$,
$C(B)=\max_{F(j)\leq B}T(j)$ and $j_x=\max\{j:F(j)\leq x\}$.
For $a$ insertions and $d$ deletions, let $N'=N+a-d>0$, and let $R'(B)$
denote recall after editing at the same FP budget. Here, a score prefix contains
all detections at or above a given score; detections with equal scores enter
together. A certificate is a bound that holds for every edit allowed by the
specified budget and matching assumptions.

**Proposition 1 (FP-budget transport).** Under this matching contract,

$$
\frac{\max\{0,C(B-d)-d\}}{N'}\ \leq\ R'(B)\ \leq\
\frac{\min\{N',T(j_{B+a})+\min(a,F(j_{B+a}))\}}{N'}.
$$

The lower bound is zero when $B<d$. One inserted reference changes at most one
unmatched candidate to matched: during serial matching the available sets differ
by one extra reference, which may pass along an assignment chain until one new
match consumes it. Deletion reverses this argument. Thus at every prefix,
$T-d\leq T'\leq T+a$ and $F-a\leq F'\leq F+d$. A prefix feasible at $B-d$
remains feasible after editing; a newly feasible prefix must have original
$F\leq B+a$. At most $\min(a,F)$ false positives can become matches, proving
the bounds. They are conservative, not necessarily attainable extrema.
A single leading FP can otherwise block a long sequence of TPs at zero budget;
adding its reference unlocks that prefix. A vertical recall adjustment alone
therefore cannot certify FROC.

We averaged bounds across runs at each common $(a,d)$, then optimized over
$a+d\leq k$. Paired detector bounds use the same allocation before differencing.
For external-only edits, unchanged internal recall minus the external upper
bound gives a conditional domain-gap lower bound. Its positivity excludes
explanations using only the allowed edits; it does not estimate actual label
errors. The full edit grid, insertion-only and deletion-only results, and proofs
are in [Supplement S14: method and proofs](../docs/FROC_ANNOTATION_METHOD_V1.md).

For exact deletion sensitivity we enumerated every shared reference subset of
size one or two. Only affected images were rematched; pairs within one image
were rematched jointly because singleton effects need not add. Each scenario
has at most two lost TP score-group indices. Subtracting their cumulative losses
from $T$ and adding them to $F$ reconstructs its curve exactly; binary search
finds the budget endpoint. The same subset is used for every run and detector
before averaging and taking extrema. With $U$ score groups, $J$ budgets and
$R$ runs, endpoint reconstruction after local matching costs
$O(R\binom{N}{q}Jq\log U)$ for $q$ deletions. We restrict exact enumeration to
small $q$; no efficient arbitrary-budget optimizer is claimed.

We compared three ways of choosing deletions post hoc. Let $[L_m,U_m]$ be the
range of detector $m$'s mean recall when all its runs lose the same subset.
If Faster R-CNN ($F$) and YOLO11s ($Y$) may lose different subsets, their
difference ranges from $L_F-U_Y$ to $U_F-L_Y$. Each endpoint is attainable
because the detectors choose separately. Sharing one subset between detectors
restricts these choices further. Giving each run its own subset relaxes both
constraints.

**Proposition 2 (nonredundancy).** Complete marginal FROC curves do not determine
the paired shared-deletion range. Consider two disjoint references. Detector A
scores their exact copies in one order and B in reverse order, with identical
distinct scores. Both curves have TP counts $(0,1,2)$ and no FPs. At zero FP
budget, deleting the first reference leaves A with zero feasible TPs and B with
one; deleting the other reverses the result. The paired recall range is
$[-1,1]$. Comparing A with an identical copy of A has the same marginal curves
but paired difference zero under every common deletion. This construction also
preserves geometric matching ranks, proving the information distinction.

For a numerical example, take one image with references A, B and C. At score 0.9 the first candidate can match A or B and prefers A; the next can match only B. A score-0.7 candidate matches only C. With no false positives allowed, recall is initially 3/3. Remove A: the first candidate takes B, the next is a false positive, and the tied 0.9 group must enter together. No nonempty prefix is feasible, so recall is 0/2. Remove C instead and the 0.9 group still yields 2/2. Both omissions leave two reference objects. Their different effects come from rematching and the false-positive constraint.

Joint patient/image/run resampling recomputed the nonlinear universal endpoints
and coupled domain contrasts. Edit units in a draw are sampled observation
copies, not an original subject edited across all copies. Intervals are marginal
percentile intervals for bound endpoints, not simultaneous guarantees. The exact
deletion census is conditional on the observed cohort/runs and has no claimed
sampling CI. Independently rematched synthetic examples, exhaustive preference
cases, ties, caps and a full saved-data replay checked the implementation.
The [worked examples and proof audit](../docs/SUPERVISOR_METHOD_CHECKS.md) give the expected endpoints after each one- and two-box deletion.

## 4. Results

All detector summaries weight the five retained runs equally. AP is on the
0--1 scale, not a percentage. A denotes Faster R-CNN and B denotes YOLO11s.
No checkpoint predictions are pooled into an ensemble.

Figure 1 shows why a different cutoff recovered so little recall on VinDr.
Even the best one-to-one assignment of the boxes YOLO11s had saved left most
external reference boxes unmatched. Faster R-CNN retained more compatible
boxes, but reaching many of them would also have admitted too many false
positives. Table 5 gives the estimates and their uncertainty for both cohorts.

![Figure 1. How much recall could a cutoff change recover? At 0.25 FP/image, panel A shows recall at the best cutoff within budget and the shares limited by the false-positive budget, matching order and saved box geometry. Panel B compares cutoff and geometric ceilings, with marginal intervals from joint resampling. Both panels use the original predictions and reference boxes. The matching-order gap was zero in every baseline run.](../results/threshold_repairability_v2/repairability.png)

The following results first establish the observed loss, then examine cutoff repair and shared reference omissions. Numerical-path and retention experiments test specific explanations after those findings. Detailed internal benchmarking, timing, calibration and explanation protocols are in the supplementary material.

### 4.1 External cohort and ranking performance

All 3,000 official test images passed the adapter and all ten checkpoint runs
completed. The strict target occurred in 84 images (2.8%), with 95 boxes;
2,916 images had no strict-target box. These counts describe target support,
not pneumonia prevalence or independent patient counts. They contrast with
169 positive internal-test images and 268 boxes, and limit the precision of
external estimates.

Both AP endpoints retained the direction of the equal-run internal ordering,
but absolute AP collapsed for both pipelines (Table 2). External AP@0.50
contrasts and AP@0.50:0.95 contrasts had positive marginal training-procedure
intervals. This supports a relative difference under the declared estimand,
not successful absolute generalization. No particular dataset or numerical
implementation factor is identified as the cause.

Table 2. Equal-run AP means +/- sample SD (n=5 per detector); external contrasts
are A minus B with marginal 95% training-procedure intervals.

| Endpoint | RSNA A | RSNA B | VinDr A | VinDr B | External difference [95% CI] |
|---|---:|---:|---:|---:|---:|
| AP@0.50 | 0.304224 +/- 0.018896 | 0.162612 +/- 0.016174 | 0.002505 +/- 0.001380 | 0.000501 +/- 0.000272 | 0.002004 [0.000331, 0.006689] |
| AP@0.50:0.95 | 0.099502 +/- 0.006681 | 0.054168 +/- 0.006030 | 0.000618 +/- 0.000170 | 0.000119 +/- 0.000077 | 0.000499 [0.000075, 0.001719] |

### 4.2 Failure of frozen operating-point transport

Historical RSNA validation thresholds of 0.69/0.05 transported poorly (Table 3).
External precision, recall, and F1 were near zero for both pipelines. The
lower external FP/image values accompanied sharply reduced emission and recall;
they do not establish improvement. All four primary operating-metric contrast
intervals included zero: neither a positive mean gap nor preserved AP ordering
establishes the same external ordering at the frozen operating points.

Table 3. Historical n=3 validation-selection policy applied unchanged to all
five runs in each cohort. Values are equal-run means; full sample SDs and run
counts are in Supplementary Section S9. External contrasts have marginal 95%
training-procedure intervals. Emission rows are descriptive without intervals.

| Historical-policy endpoint | RSNA A | RSNA B | VinDr A | VinDr B | External difference [95% CI] |
|---|---:|---:|---:|---:|---:|
| Precision | 0.362419 | 0.252403 | 0.010830 | 0.004271 | 0.006559 [-0.008360, 0.025664] |
| Recall | 0.350746 | 0.194776 | 0.018947 | 0.004211 | 0.014737 [-0.004880, 0.045485] |
| F1 | 0.351144 | 0.219206 | 0.013580 | 0.004214 | 0.009366 [-0.006376, 0.031685] |
| FP/image | 0.232000 | 0.151733 | 0.047667 | 0.027067 | 0.020600 [-0.001735, 0.045672] |
| Detections/image | 0.357333 | 0.221333 | 0.048267 | 0.027200 | Descriptive |
| Images with detections (%) | 25.573333 | 14.213333 | 4.260000 | 2.140000 | Descriptive |

The separately transported post-hoc n=5 RSNA policy used 0.70/0.01. External
precision/recall/F1 was 0.011367/0.018947/0.014046 for Faster R-CNN and
0.004499/0.010526/0.006277 for YOLO11s. FP/image was 0.044200 versus 0.060067,
reversing the historical-policy ordering within the external cohort, as it did
internally. These descriptive sensitivities do not select a replacement policy.
Neither policy restores external recall. The proportion of images with detections
also changed ordering across datasets under the secondary policy; ordering is
endpoint- and policy-specific.

YOLO11s seed 271 emitted no external detection at 0.05 and remained in the
five-run zero-valued precision/recall/F1 summaries. At the secondary cutoff of
0.01 it emitted 54 detections, all false positives against the strict target.
Its AP still contributed. The zero-emission run retained the same weight as the other runs.

At the common AP support, mean detections/image changed from 16.326133/1.080800
internally to 11.502800/0.217200 externally. The equal-run percentage of images
with no such detections rose from 7.466667%/62.373333% to 8.333333%/87.073333%.
Per-run score distributions and counts are reported together in the supplement;
these emitted-population summaries are not probability calibration and exclude
missed targets. Historical FP32 versus external bfloat16 YOLO inference was
examined separately in the secondary sensitivity below; score shifts still
cannot be assigned to a single dataset or pipeline factor.

![Figure 2. Transport of the frozen historical thresholds, with all retained runs and marginal training-procedure intervals; the separately labeled n=5 validation policy is descriptive post-hoc sensitivity. No VinDr threshold was selected.](../results/vindr_external_v1/statistics/frozen_threshold_transport.png)

### 4.3 External FROC and uncertainty boundaries

Observed external FROC means retained the internal direction at every specified
budget (Figure A2; Table 4), with smaller raw gaps. Four of the five external
contrast intervals included zero; only the interval at 0.25 FP/image was wholly
positive. These marginal intervals do not establish a simultaneous ordering
across budgets.

Table 4. External observed exact-score sensitivities (equal-run means, n=5)
and A-minus-B marginal 95% training-procedure intervals. Asterisks identify
YOLO11s aggregates containing a floor-limited lower-bound contribution at 1
and 2 FP/image; the missing-support bound permits reversal there. Faster R-CNN
cap saturation is an additional support limit. No interpolation or extrapolation
was used, and intervals do not recover unobserved candidate support.

| FP/image budget | VinDr A sensitivity | VinDr B sensitivity | External difference [95% CI] |
|---|---:|---:|---:|
| 0.125 | 0.056842 | 0.018947 | 0.037895 [-0.002128, 0.092453] |
| 0.25 | 0.086316 | 0.033684 | 0.052632 [0.005345, 0.113471] |
| 0.5 | 0.094737 | 0.061053 | 0.033684 [-0.014829, 0.092312] |
| 1 | 0.117895 | 0.077895* | 0.040000 [-0.020939, 0.108700] |
| 2 | 0.164211 | 0.098947* | 0.065263 [-0.005663, 0.149396] |

YOLO11s seed 137 ended at 0.793333 FP/image and was floor-limited at budgets
1 and 2. Replacing that run's observed sensitivity with the mathematical
maximum of 1.0 gives conservative aggregate upper bounds of 0.258947 and
0.280000, respectively, above Faster R-CNN's observed 0.117895 and 0.164211.
Thus, unlike the internal bound, the external missing-support bound does not
rule out an ordering reversal beyond retained candidates. These are support
bounds, not confidence bounds; bootstrapping cannot restore unobserved support.
The floor for these original results remained frozen. The separate post-hoc
retention diagnostic in Section 4.8 did not replace this analysis.

Faster R-CNN reached the collection cap on 3,000/2,635/3,000/3,000/209 images
for seeds 17/42/137/271/314; no YOLO11s image reached it. This substantial cap
saturation is another limitation on the observed frontier, not corrected by
the YOLO floor bound. The cap for this analysis remained frozen. No unrestricted or full-frontier
external FROC superiority is established.

Checkpoint conditioning also changed the comparison. For the seed-17 pair,
external AP contrast intervals included zero, and observed FROC sensitivity
favored YOLO11s at the three largest budgets. Those secondary results are
available in the complete interval table and cannot replace the primary
training-procedure interpretation. One checkpoint does not represent an entire
training procedure.

### 4.4 Limits of threshold repair on retained outputs

Table 5 gives the estimates plotted in Figure 1. The best external cutoff at the
stated budget recovered far less recall than its internal counterpart for both
detectors.

Table 5. Recall accounting at 0.25 FP/image: equal-run means [marginal 95% CI],
rounded to three decimals. Components use original retained candidates and the
strict reference ontology. The assignment gap was zero in every baseline run;
the three displayed components therefore sum to one before rounding. Separate
interval endpoints do not sum to one.

| Cohort / detector | Cutoff ceiling | FP-budget barrier | Unavailable geometry |
|---|---:|---:|---:|
| RSNA / Faster R-CNN | 0.366 [0.299, 0.439] | 0.607 [0.530, 0.679] | 0.027 [0.012, 0.044] |
| RSNA / YOLO11s | 0.266 [0.206, 0.335] | 0.519 [0.380, 0.628] | 0.214 [0.124, 0.335] |
| VinDr / Faster R-CNN | 0.086 [0.036, 0.150] | 0.482 [0.395, 0.574] | 0.432 [0.335, 0.521] |
| VinDr / YOLO11s | 0.034 [0.009, 0.070] | 0.147 [0.083, 0.221] | 0.819 [0.736, 0.890] |

Maximum geometric coverage decreased from 0.973134 internally to 0.568421
externally for Faster R-CNN, and from 0.785821 to 0.181053 for YOLO11s.
The corresponding paired changes were -0.404713 [-0.494324, -0.305426] and
-0.604768 [-0.693854, -0.502586]. The larger YOLO11s geometric loss does not
establish an architecture-level robustness law. The difference in cutoff-ceiling
changes remained uncertain: -0.047368 [-0.109369, 0.024273]. The FP-budget
barrier was smaller externally in absolute recall units because less compatible
geometry remained available; this is not evidence of improved ranking.

All 580 imposed interventions passed their prespecified integrity checks.
The 40 score-power controls preserved every exact frontier, although recall at
an unchanged numeric cutoff could change. Complete score permutation reduced
external cutoff-ceiling means to 0.002105 for Faster R-CNN and 0.013333 for
YOLO11s while leaving geometric coverage unchanged. Removing all individually
incompatible candidates raised those means to 0.568421 and 0.181053; even this
annotation-informed positive control could not exceed retained geometry.
Complete compatible-candidate removal eliminated coverage. All intermediate,
null and adverse outcomes are available in
[S13](../docs/SUPPLEMENTARY.md#s13-fixed-output-threshold-repairability); these software interventions
validate diagnostic behavior, not the clinical causes of the real shift.

### 4.5 Shared-annotation sensitivity

At 0.25 FP/image, the conservative internal-minus-external gap lower bound for
Faster R-CNN with 20 allowed external reference edits was 0.119461
[0.025995, 0.203687]; for YOLO11s with 10 edits it was 0.140704
[0.070139, 0.211927]. These marginal intervals describe sampling/run variation
of a conditional bound. At 30 edits for Faster R-CNN and 20 for YOLO11s the
intervals crossed zero. All tested budgets and edit counts, including adverse
and unresolved results, are retained in S14. Losing a conservative certificate
does not demonstrate an attainable explanation of the collapse.

![Figure 3. Conditional internal-minus-external recall lower bounds at 0.25 FP/image. Only external references may change; candidates and internal annotations remain fixed. Shading connects marginal bootstrap interval endpoints at the displayed sampling grid, not a simultaneous band. A positive lower bound rules out only the declared reference-edit explanation.](../results/froc_annotation_v1/domain_gap_certificates.png)

Table 6 separates the effect of sharing annotations between detectors from
that of sharing them across runs. On VinDr, deleting the same two boxes for
both detectors made the range of the recall difference 37.5% narrower than
allowing each detector its own pair, with all five runs of each detector
still sharing a pair. Against the wider comparison that allowed every run
its own subset, the range was 50% narrower for both one and two deletions.
Both reductions use unrounded endpoints.

Table 6. Faster R-CNN minus YOLO11s recall in percentage points at 0.25 FP/image.
The subset count gives the number of ways to choose one set of $q$ boxes.
From left to right, a choice applies to all runs of both detectors, to the
runs of each detector separately, or to a single run. Images and predictions
stay fixed.

| Cohort / q | Subsets | Shared by all | Within detector | Per run |
|---|---:|---:|---:|---:|
| Internal / 1 | 268 | [9.51, 10.41] | [9.51, 10.56] | [9.51, 10.56] |
| Internal / 2 | 35,778 | [9.17, 10.68] | [9.17, 10.98] | [9.17, 10.98] |
| External / 1 | 95 | [4.47, 5.53] | [4.26, 6.17] | [4.26, 6.38] |
| External / 2 | 4,465 | [3.66, 5.81] | [3.44, 6.88] | [3.23, 7.53] |

Faster R-CNN kept its observed lead under every shared single or pair deletion
in both cohorts at every tested budget. Table 4 addresses a different source
of uncertainty. When we resampled external images and training runs using the
original annotations, four of the five marginal confidence intervals for the
detector difference included zero. The deletion ranges describe how the
comparison changes on these particular images and runs.

![Figure 4. External deletion ranges at 0.25 FP/image under the two outer comparisons in Table 6. The shorter bars use the same deleted boxes for both detectors and every run. The longer bars let each run choose its own boxes. The dashed line gives the original mean recall difference.](../results/froc_annotation_v1/shared_deletion_ranges.png)

### 4.6 Secondary YOLO numerical-path sensitivity

Under the harmonised internal path, mean AP@0.50 was 0.158412 and mean
AP@0.50:0.95 was 0.053137, compared with historical FP32 means of 0.162612
and 0.054168. Mean recall was 0.191791 at the historical cutoff and 0.285821
under the post-hoc policy. Equal-run FROC sensitivity changes ranged from
-0.005970 to +0.002239. Observed internal detector orderings at these endpoints
were unchanged. Seed 271 retained nonzero AP@0.50 of 0.151761 and a maximum
score of 0.040771, remaining below the historical cutoff.

These aggregate performance changes were modest, although post-NMS candidate
composition changed and predictions were not numerically equivalent. Detailed
score distributions, emissions and box/score agreement are in Supplementary
Section S10. Harmonisation left severe external performance and operating-point
transport failure intact; it reduces the numerical-path concern without
identifying the causes of the remaining cross-dataset differences. Historical
primary values and their uncertainty analyses remain unchanged.

### 4.7 Post-hoc failure decomposition and domain-change sensitivity

The equal-run fractions of strict reference boxes with compatible candidates
only below the historical threshold were 0.549474 for Faster R-CNN and
0.176842 for YOLO11s. Fractions without any retained candidate at IoU at least
0.25 were 0.181053 and 0.602105, respectively. These describe saved output;
they cannot distinguish absent proposals from floor, NMS or cap removal.

A prediction matching only a VinDr box labeled `Consolidation`, for example,
counted as a false positive because `Lung Opacity` was the sole target. At the
historical cutoffs, overlap with another labeled finding accounted for 53.7% of
strict false positives for Faster R-CNN and 37.8% for YOLO11s, averaged across
runs with false positives. This average included 5 Faster R-CNN runs and 4
YOLO11s runs. The YOLO11s run with no detections contributed zero to the count
summaries. The overlap identifies where the label rule matters. The clinical
interpretation of those predictions remains open.

After positive-frequency standardization, mean custom weighted AP was
0.108684 for Faster R-CNN and 0.055072 for YOLO11s; mean weighted precision
was 0.086639 and 0.062173, respectively. Recall was unchanged by construction.
The reweighted values remained well above the external values. This restricted
case-mix calculation neither attributes a fraction of failure to prevalence
nor proves stable conditional distributions.

Table 7. Post-hoc external-minus-internal changes and marginal 95% intervals.
A is Faster R-CNN; B is YOLO11s. The final column is the difference in changes,
not a subtraction of independently estimated confidence limits. All endpoints
had 2,000 valid draws and no undefined draws. FROC remains restricted to
retained support. Larger absolute losses from a higher internal baseline do
not establish poorer intrinsic architectural robustness.

| Endpoint | A change [95% CI] | B change [95% CI] | A-minus-B change [95% CI] |
|---|---:|---:|---:|
| AP50 change | -0.301719 [-0.366983, -0.232342] | -0.162111 [-0.224218, -0.103034] | -0.139607 [-0.179174, -0.101154] |
| FROC at 0.25 FP/image change | -0.280102 [-0.367012, -0.188567] | -0.232734 [-0.305797, -0.159547] | -0.047368 [-0.105416, 0.023884] |
| Historical recall change | -0.331799 [-0.411787, -0.240161] | -0.190566 [-0.292613, -0.081589] | -0.141233 [-0.250947, -0.051971] |

Both detectors had negative change intervals at all three endpoints. The
difference-in-changes interval included zero for FROC, while AP and historical
recall showed larger absolute decreases for Faster R-CNN. Per-run categories,
SDs, overlap classes, support diagnostics and prevalence intervals appear in
Supplementary Section S11. This analysis reused the original thresholds and
retained candidates; the separate retention controls are reported below.

### 4.8 Controlled retention and display diagnostic

We repeated the exact-score FROC comparison on the same 168 VinDr images for every checkpoint. The sample contained all 84 target-positive images and 84 selected negatives. We crossed two collection floors (0.00001 and 0.000001) with two post-NMS caps (100 and 300 boxes per image). Baseline and expanded predictions came from the archived collections. Filtering or truncating the expanded collection supplied the two intermediate settings. We kept whole score ties in each FROC sweep and applied the same five FP/image budgets to each arm.

Table 8. Mean recall (%) across the five runs of each detector in the paired 168-image comparison. Each row gives the candidate floor and the per-image cap. The two budgets shown include the main operating budget and the only budget at which a mean changed.

| Collection setting | Faster R-CNN at 0.25 | YOLO11s at 0.25 | Faster R-CNN at 2 | YOLO11s at 2 |
|---|---:|---:|---:|---:|
| 0.00001, 100 | 5.895 | 1.895 | 14.316 | 9.053 |
| 0.000001, 100 | 5.895 | 1.895 | 14.316 | 9.263 |
| 0.00001, 300 | 5.895 | 1.895 | 14.316 | 9.053 |
| 0.000001, 300 | 5.895 | 1.895 | 14.316 | 9.263 |

Mean recalls also agreed across all four settings at 0.125, 0.5 and 1 FP/image. The additional low-score boxes made a small difference for YOLO11s at the most permissive budget. The FP allowance in this comparison uses 168 images as its denominator. The 3,000-image baseline and the paired subset have different proportions of positives, so their recall estimates at a nominally identical budget answer different questions.

The paired sample also bounds the best recall the expanded collection could yield on all 3,000 images. At any common score cutoff, the sample contains every possible true positive because the omitted images have no strict-target boxes. Adding those images can only add false positives. Giving the inspected images the entire allowance of 750 false positives therefore gives an upper bound at 0.25 FP/image on the full cohort. We applied this allowance separately to each run before averaging. With floor 0.000001 and cap 300, the resulting bounds were 22.74% for Faster R-CNN and 12.84% for YOLO11s, below their original RSNA cutoff ceilings of 36.64% and 26.64%. This comparison rules out recovery to those internal means by the tested expansion and cutoff adjustment. The exact expanded full-cohort FROC curve would also require predictions on the omitted negatives.

Across all five budgets, the expanded-support upper bound stayed below the corresponding observed internal mean for each detector. Only one run gained a match in the paired comparison: YOLO11s seed 137 at 2 FP/image. The [support analysis](../docs/FROC_SUPPORT_SENSITIVITY_V1.md) gives the per-budget bounds and the exact replay procedure.

Lowering the collection floor increased YOLO11s' maximum one-to-one coverage
at canonical match IoU from 0.181053 to 0.324211 (change 0.143158;
marginal interval [0.082605, 0.210538]). For Faster R-CNN, the combined
floor/cap change increased coverage by 0.025263 [0.006186, 0.052002].
None of the retention arms changed historical-threshold recall. Header
windowing changed retained geometry, but historical-recall change intervals
included zero for both detectors. On the full external cohort, lowering only
the AP evaluation floor left mean AP50 at 0.002698 for Faster R-CNN and
0.000888 for YOLO11s. All arm results, including unchanged and adverse outcomes,
are retained in Supplementary Section S12. These measurements establish
sensitivity to the tested controls, without validating a new operating rule
or explaining the total cross-dataset loss.

## 5. Discussion

The external loss was not explained by an unsuitable confidence cutoff alone.
Even the best cutoff chosen retrospectively within the fixed false-positive
budget left recall far below internal performance. Even the best one-to-one
assignment left many reference opacities unmatched. Lowering a cutoff can
admit an existing box. It cannot create a missing box or make one candidate
count for two reference objects.

The two detectors reached this limit in different ways. Faster R-CNN retained
more compatible geometry externally, but false positives earlier in the score
order restricted how much of it could be used within the budget. YOLO11s had
much less compatible geometry to begin with. A strictly increasing rescaling
of scores preserves their order and therefore cannot raise the cutoff ceiling.
Reranking candidates or removing false positives could change that ceiling;
recovering objects outside the geometric limit would require different boxes,
candidate retention or a different reference task. We did not evaluate a
successful repair, and changing the reference task would need its own clinical
justification.

The apparent gap could also depend on which opacities were included among
the reference boxes. With internal annotations and all predictions fixed,
the conditional domain-gap bounds remained positive at the edit budgets
reported in Section 4.5.
They do not establish that those edit budgets are clinically plausible,
that the annotations are correct, or that acquisition shift caused the
remaining loss. The exact deletion analysis shows what happens when both
detectors are judged against the same references. Even when each detector's
five runs shared one set of boxes, allowing the two detectors to use different
sets widened the range of their observed recall difference.

This dependence is the methodological contribution. The counterexample in
Section 3.10 shows that complete individual FROC curves do not determine the
paired shared-deletion range. The method therefore supplies information absent
from those summaries. Its ingredients include established matching properties
and exhaustive enumeration; the contribution is their use for a shared-reference
comparison under a false-positive constraint. The conservative bounds may be
loose, and exact enumeration becomes expensive beyond small deletion sets.
Neither the theorem nor the observed tightening establishes that this is the
first annotation-sensitivity method.

Faster R-CNN's higher external AP should also be read alongside the absolute
performance of both pipelines. **Preserved ordering is not preserved performance** here refers to
the observed equal-run AP direction. It does not mean that every external
endpoint resolves the same detector difference or that either detector
generalized successfully. At the transported RSNA thresholds, both emitted
few detections and missed most reference objects. Lower FP/image in that
setting is not evidence of a useful operating point.

The low-score YOLO11s run makes the distinction between ranking and score
scale especially clear: its internal AP was within the other runs' range,
but it emitted nothing at conventional cutoffs. Keeping it in the comparison
exposes a property of the training recipe that exclusion would conceal.
Resampling training runs as well as patients or images captures this source
of variability. Intervals conditional on a single checkpoint answer a narrower
question. Confidence-scale mismatch is already established
[@kuzucu2024calibration]; here it helps explain why a shared numerical cutoff
and validation-selected cutoffs produced different internal comparisons.

The implementation checks narrowed some explanations without identifying a
cause of the external collapse. Applying the external YOLO numerical path to
internal images produced modest aggregate changes and preserved the major
comparisons. The tested change did not reproduce the scale of the cross-dataset
loss. Lowering the collection floor recovered some compatible boxes, but did
not recover historical-threshold recall. The tested header-window mapping
also did not establish improved threshold recall. These results concern the
specific interventions tested, not every possible preprocessing or numerical
choice.

The sources differ in who was imaged and how the images were obtained. The NIH collection used for RSNA included adults and children and both frontal projections. In our internal test split, 43.3% of studies were anteroposterior (Table 1). VinDr was collected on multiple scanners at two Vietnamese hospitals and selected adult posteroanterior radiographs [@shih2019rsna; @nguyen2022vindr]. Case selection, projection, acquisition and reader instructions changed together. Because no films were read under both annotation protocols, the share of the recall loss due to any one of these differences remains unidentified.

Label definitions and population differences remain harder to separate.
Some strict false positives overlapped other annotated findings, making target
mismatch a plausible contributor, but overlap does not establish clinical
correctness. Reweighting the internal positive-image frequency reduced precision
and custom AP without reproducing the external values. Neither calculation
assigns a causal share of the loss to prevalence or annotation. The study uses
different sites, populations and reference definitions, so these factors remain
confounded. Merging labels after seeing the outcome would not resolve that
problem.

The comparison therefore applies to the two fitted pipelines on these images. Determining the effect of the training recipe itself would require varying it within each detector under matched data and evaluation.

## 6. Limitations

**Data and reference standards.** The hardware-scoped 5,000-study RSNA subset
is not a deployment-prevalence sample, and only two disclosed detector pipelines
were evaluated. Coarse expert boxes and the nonspecific opacity target do not
establish pneumonia diagnosis. Technical annotation checks are not an independent
radiologist rereading. RSNA source accrual dates and broader clinical/acquisition
variables are unavailable locally; header age requires the nominal-year
assumption. Min-max conversion and resizing do not reproduce vendor display
processing. VinDr has a non-identical ontology, only 84 strict-target-positive
images and 95 boxes, and no defensible patient grouping. Image-level external
intervals may be too narrow if repeat patients exist. The numerical-path
sensitivity narrows one implementation concern; dataset, site, population,
annotation and preprocessing differences remain inseparable in this design.

**Training and selection.** Five runs per detector are a coarse empirical
sample of training variability, conditional on one fixed training dataset.
Disabled augmentation may disadvantage YOLO11s relative to its usual recipe.
Optimization, normalization, and precision asymmetries limit architecture-only
interpretation. Historical thresholds used three validation runs; five-run
selection remains post-hoc sensitivity and does not rewrite that provenance.
Equal-weight F1 does not encode measured clinical harms, and the YOLO five-run
choice reaches the selection grid's lower boundary. Internal hypotheses and
analyses were retrospective; the external freeze was a local prespecification.

**Evaluation and uncertainty.** AP and FROC depend on retained support and
postprocessing. The internal floor-bound no-reversal result does not transport
to VinDr's upper budgets. External YOLO candidate-floor limits and substantial
Faster R-CNN detection-cap saturation preclude a full-frontier conclusion.
Marginal intervals offer no familywise coverage, omit threshold-selection
uncertainty, and cannot recover missing support. The later cross-domain change
intervals are exploratory marginal contrasts, with no multiplicity-adjusted
interaction test. Conditional IoU/Dice exclude misses and use unequal numbers
of defined runs. Historical internal YOLO accuracy inference used FP32 while
external inference used verified bfloat16 AMP. The secondary internal sensitivity
found modest aggregate changes but non-identical candidate composition; it is
not an equivalence test, and historical TF32 flags were not recorded. It does
not identify a dataset-only cause for the remaining shifts. No calibration map was fitted.
Detection-level D-ECE remains descriptive, emitted-population dependent,
binning/support dependent, and not patient-level clinical-risk calibration.

**Post-hoc diagnostic scope.** Error categories and best-IoU summaries depend
on post-NMS retained output and cannot diagnose pre-NMS proposal failure.
Other-finding overlap lacks expert adjudication and does not validate a merged
target. Population weighting holds internal conditional case mix and observed
external positive frequency fixed; its custom AP is not an official COCO
metric. These analyses were specified after the original external results,
and neither threshold-selection uncertainty nor missing candidate support is
recovered by the joint bootstrap. The controlled diagnostic used a fixed
negative-control sample; its FP/image cannot characterize the complete external
population. Geometric coverage uses annotation-informed assignment and is not
an achievable operating point. The specific header window is not validated as
clinical vendor display processing, and zero-containing change intervals do
not establish equivalence. The separate full-cohort broader-support inference
proposal remains unexecuted.

**Repairability scope.** The new ceilings are conditional on original candidate
membership and source reference boxes. They do not characterize unseen proposals
or calibration methods that change ranking or ties. The selected FP/image budget
is an analytical setting, not a clinically validated tolerance. Five observed
runs cannot represent all training variability, and the joint marginal intervals
provide neither multiplicity-adjusted findings nor missing-support recovery.
The controlled output changes were specified after the original outcomes and
are software interventions, not simulations of real clinical domain-shift
mechanisms. No TIDE/LRP performance comparison or independent radiologist
adjudication was performed. A third independently evaluated cohort would be
needed to assess how broadly these repairability patterns generalize.

**Secondary analyses and compute.** Corruption, acquisition stress, and Grad-CAM
analyses use one primary checkpoint per detector and limited samples. Synthetic
stored-array changes do not validate scanner/dose models; Grad-CAM and its
controls do not establish causal or clinically appropriate reasoning. The
runtime comparison uses one checkpoint per detector, different AMP dtypes,
100 images, and one hardware/software state. Technical repetitions do not
estimate retraining or hardware uncertainty, and disk I/O and workflow costs
are excluded. Incomplete profiler GFLOPs remain supplementary.

**Clinical and reporting scope.** No prospective evaluation, reader study,
validated clinical deployment, diagnostic utility, patient benefit, or complete
fairness analysis was established. Demographic representation is not subgroup
performance evidence. Portable CI verifies public evidence without licensed
images; full scientific replay requires authorized data and matching checkpoints.
Restricted VinDr image-linked derivatives remain private, and the ten checkpoint
binaries have no public release URL. Retraining is not promised to be bitwise
identical, including the recorded CUDA ROI Align backward limitation.
Institutional ethics/consent applicability, the final submission release
identifier, source-reporting gaps, and a participant-flow diagram remain
unresolved in the reporting crosswalk.

## 7. Conclusion

At one false positive per four images, even the best retrospective cutoff recovered only 8.6% of VinDr reference boxes for Faster R-CNN and 3.4% for YOLO11s. Faster R-CNN retained compatible boxes for many more findings than its cutoff could admit. YOLO11s had fewer compatible boxes to draw on. A useful model repair would have to change which boxes survive or where true detections rank, then demonstrate the gain on independent images.

The shared-deletion calculation answers a separate question about evaluation. With the same two VinDr boxes omitted for both models, the observed recall advantage ranged from 3.66 to 5.81 percentage points at this budget. Ordinary FROC curves do not identify which reference objects drive that range. The result is conditional on these images, annotations, trained pipelines and matching rule. The clinical source of the external loss remains unresolved.

## 8. Declarations

**Funding and support.** This research received no external funding or
institutional research support. The work was conducted using the authors' own
resources, without project-specific scholarships or sponsored computing or
equipment support.

**Competing interests.** The authors declare no financial or nonfinancial
competing interests related to this work.

**Ethics and data use.** This study was a secondary analysis of previously
collected, de-identified RSNA/NIH and VinDr-CXR datasets. The authors did not
recruit participants. No separate institutional ethics approval, exemption or
written determination was sought or obtained from Imam Khomeini International
University or K. N. Toosi University of Technology for this analysis. The
official VinDr-CXR documentation reports approval of the original study by the
institutional review boards of Hanoi Medical University Hospital and Hospital
108 [@nguyen2021vindrrelease]. These source-study approvals are distinct from a
determination for the present secondary analysis.

**Consent.** The authors did not obtain new participant consent. The VinDr-CXR
dataset documentation reports a consent waiver for the original retrospective
study because clinical care and workflow were unaffected and identifying
information had been removed [@nguyen2021vindrrelease]. No separate consent
determination was obtained for the present analysis.

**Ethics review status.** The authors have not yet confirmed whether their
institutions or the target journal require a separate ethics review or consent
determination for this secondary use of RSNA/NIH and VinDr-CXR data.

**Author contributions (CRediT).** Pouyan Delivandani: Methodology, Software,
Data curation, Investigation, Formal analysis, Visualization, Writing - original
draft, Writing - review & editing. Mohammad Amin Hajialirezaei: Formal analysis,
Visualization, Writing - review & editing.

**Data, code, and model availability.** Code, configurations, reproduction
instructions and public aggregate results are available in the
[project repository](https://github.com/Alpha-lacrim/medical-object-detector-benchmark).
Repository-authored software is licensed under AGPL-3.0-only; source datasets
and third-party components retain their respective terms. RSNA/NIH source data
are accessed through the [RSNA challenge](https://www.kaggle.com/c/rsna-pneumonia-detection-challenge/data)
under its provider terms. VinDr-CXR is accessed through its
[credentialed PhysioNet release](https://physionet.org/content/vindr-cxr/1.0.0/)
and data-use agreement. Raw source data and restricted VinDr image-linked
derivatives are not redistributed by this repository. The authors have chosen
to keep all ten trained model checkpoints unpublished at initial submission;
no public checkpoint download is provided. Reproduction using the exact trained
checkpoints requires access to those unpublished files. The public repository
supports portable code and aggregate-artifact verification without them.

For aggregate verification, the repository supplies the numerical claim manifest and its source locators, the version lock and the exact FROC, repairability and annotation-change configurations. The scientific environment uses Python 3.11, PyTorch 2.6.0, Torchvision 0.21.0, Ultralytics 8.4.110 and pycocotools 2.0.11. The README distinguishes rebuilding the public tables from recomputing matches on the restricted prediction bundles and from regenerating those predictions with the original weights.

**Submission version.** A public commit or archive identifier for the version
submitted to the journal has not yet been selected.

**Patient and public involvement.** Patients and members of the public were
not involved in developing the research question, designing or conducting the
study, interpreting the results, or planning dissemination. This study used
previously collected datasets.

## Supplementary material. Internal benchmark and supporting measurements

### A1 Standardized implementation timing

The primary timer starts from the same decoded uint8 RGB source image in host
memory. It includes resize/letterbox, tensor conversion, host-to-device transfer,
model forward, native postprocessing/NMS, source-coordinate restoration, and
CPU extraction of boxes, scores, and labels. It excludes disk I/O and decoding.
CUDA synchronization brackets every timed interval. The protocol uses the
same 100 test images ranked by SHA256 of seed 17 and filename, batch 1, and
the frozen seed-17 checkpoint per detector. Three full repetitions alternate
detector order, each preceded by 10 warm-up images per detector. Model setup,
fusion, reference inference, and result checking are outside the timer.

The reporting machine was an ASUS ROG Strix G16 with i7-13650HX, 16 GB RAM,
and RTX 4060 Laptop GPU (8 GB). The environment was Windows, Python 3.11.15,
Torch 2.6.0+cu124, Torchvision 0.21.0+cu124, Ultralytics 8.4.110, CUDA 12.4,
cuDNN 90100, and driver 610.47. Explicit inference AMP used verified float16
convolutions for Faster R-CNN and bfloat16 for YOLO11s. Both models were
resident; one CPU thread, disabled TF32/cuDNN benchmarking, and deterministic
algorithms were used. The common floor was 0.001, NMS IoU 0.50, and cap 100.

Timed outputs were checked against ordinary file inference using the same
explicit AMP and postprocessing. Agreement is not claimed against the
historical FP32 YOLO evaluation bundles, which remain unchanged. FPS divides
timed calls by total elapsed time; median and IQR describe image latency.
Timing repetitions are technical repeats, not independent biological or
training replicates. Full timing conditions and raw checks are in the
[compute record](../docs/COMPUTE_TIMING.md). Historical asymmetric timing,
Pareto panels, training profiles, and incomplete profiler-registered operation
counts remain supplementary and are not pooled with this timing protocol.

### A2 Secondary analyses

Detection-level D-ECE [@kuppers2020calibration] used post-NMS predictions at
the 0.001 floor and the same IoU-0.50 matcher. Within the one-class stratum,
confidence, relative center coordinates, width, and height each used five
equal-width bins. Cells with fewer than eight detections contributed zero;
all emitted detections remained in the weighting denominator. Thus D-ECE is
descriptive and support/binning dependent, conditional on the emitted-detection
population, and excludes missed targets. The existing bin/support/floor
sensitivity and confidence-only marginal reliability plots are in
[Supplementary Section S4](../docs/SUPPLEMENTARY.md#s4-calibration-and-exploratory-raw-score-utility).
No calibration map was fitted; this is not clinical-risk calibration.

Common corruptions, stored-array acquisition/display stress, and Grad-CAM use
one checkpoint per detector and a fixed 300-image sample; explanation controls
use a nested 50-image sample. Their methods and results are in
[Supplementary Sections S5--S6](../docs/SUPPLEMENTARY.md#s5-complete-digital-corruption-and-acquisition-shift-grids).
They describe synthetic sensitivity and score-associated maps, not external
transportability or causal explanations. Validation-only F-beta and
hypothetical linear-loss analyses remain in
[Supplementary Section S3](../docs/SUPPLEMENTARY.md#s3-operating-point-and-threshold-evidence);
their thresholds were not applied to test data. Conventional decision-curve
analysis and clinical net benefit were not evaluated.

### A3 Clean internal-testing performance

Across the selected cohort,
median nominal age was 49 years (IQR 36--60; n=4,999), 2,362 studies (47.2%)
were encoded female and 2,638 (52.8%) male, and 2,363 (47.3%) were AP versus
2,637 (52.7%) PA. Sex and projection had no missing or other values. Age had no
missing tags, but all age values lacked encoded units and the single
out-of-range value was excluded. These are descriptive cohort characteristics;
no demographic subgroup comparison or fairness inference was performed.

The unified evaluator processed 750 internal-testing images and 268 reference boxes for
each of 10 frozen checkpoints. Both AP endpoints favored Faster R-CNN. At the
shared score threshold of 0.25, Faster R-CNN had higher recall and F1, whereas
YOLO11s had higher precision and slightly higher conditional localization
among successfully matched detections. YOLO11s conditional IoU and Dice used
only four defined seeds.

Table A1. Internal-test endpoints at the shared cutoff and on ranked predictions.

| Endpoint | Faster R-CNN, mean +/- SD | YOLO11s, mean +/- SD |
|---|---:|---:|
| Precision at 0.25 | 0.1959 +/- 0.0552 (n=5) | **0.2983 +/- 0.1691 (n=5)** |
| Recall at 0.25 | **0.5799 +/- 0.0911 (n=5)** | 0.0955 +/- 0.0607 (n=5) |
| F1 at 0.25 | **0.2845 +/- 0.0528 (n=5)** | 0.1427 +/- 0.0868 (n=5) |
| Conditional matched-box IoU | 0.6749 +/- 0.0065 (n=5) | **0.6985 +/- 0.0157 (n=4)** |
| Conditional matched-box Dice | 0.8010 +/- 0.0049 (n=5) | **0.8181 +/- 0.0111 (n=4)** |
| mAP@0.5 | **0.3042 +/- 0.0189 (n=5)** | 0.1626 +/- 0.0162 (n=5) |
| mAP@0.5:0.95 | **0.0995 +/- 0.0067 (n=5)** | 0.0542 +/- 0.0060 (n=5) |

YOLO11s seed 271 illustrates the distinction between ranking and score scale.
Its training losses decreased and validation mAP converged normally, while
internal-testing AP@0.5 and AP@0.5:0.95 were 0.15872 and 0.05558, within the
other YOLO seed range. Yet its maximum internal-testing confidence was 0.0412735.
It therefore emitted no detection at 0.25 and contributed observed zeros to
precision, recall, and F1; matched-box IoU and Dice were mathematically
undefined. Its low scores changed fixed-threshold behavior without a
corresponding AP collapse. The run remained in every analysis where its
endpoint was defined.

### A4 Shared thresholds and validation-selected operating points

On the five-run official AP@0.5 curve, Faster R-CNN had higher mean
interpolated precision at 97 of 101 recall positions, with four ties. COCO AP
ranking does not depend on the selected single operating threshold, but
remains conditional on the retained prediction floor and common
evaluation/post-processing protocol. The higher YOLO11s precision at 0.25
therefore did not imply a precision advantage at matched recall (Figure A1).

![Figure A1a. Official five-run PR curves. Lines and bands show equal-run mean and sample SD, including the low-score YOLO11s run.](../results/figures/precision_recall_curves_n5_sensitivity.png)

![Figure A1b. Exploratory five-run F1 versus raw threshold. Test-set maxima are descriptive and were not used for threshold selection.](../results/figures/f1_vs_threshold_n5_sensitivity.png)

Historical validation selection used n=3 and chose 0.69 for Faster R-CNN and
0.05 for YOLO11s. Applying those thresholds unchanged to five test runs gave
precision/recall/F1 0.3624 +/- 0.0581, 0.3507 +/- 0.0463, and
0.3511 +/- 0.0184 for Faster R-CNN, versus 0.2524 +/- 0.1418,
0.1948 +/- 0.1110, and 0.2192 +/- 0.1233 for YOLO11s. Seed 271 also emitted
no detection at 0.05 and contributed the declared zeros.

The post-hoc validation sensitivity selected 0.70 for Faster R-CNN and 0.01
for YOLO11s from all five validation runs. Applied unchanged to the test set,
precision/recall/F1 was 0.3686 +/- 0.0632, 0.3388 +/- 0.0567, and
0.3458 +/- 0.0222 for Faster R-CNN, versus 0.2631 +/- 0.0360,
0.2925 +/- 0.0886, and 0.2657 +/- 0.0367 for YOLO11s. Faster R-CNN's mean
precision, recall, and F1 advantages remained but weakened. Mean FP/image was
0.2205 versus 0.3104, reversing the historical-threshold ordering. This is
post-hoc validation sensitivity, not a prospectively frozen operating point.

### A5 Internal exact-score false-positive regimes

Five-run FROC sensitivity was higher for Faster R-CNN at each prespecified
budget: 0.2776 versus 0.1799 at 0.125 FP/image, 0.3664 versus 0.2664 at 0.25,
0.4858 versus 0.3821 at 0.5, 0.6000 versus 0.5075 at 1, and 0.6978 versus
0.6090 at 2 (Figure A2). These are descriptive equal-run means; aligned inferential
intervals are separately available with the transportability analysis.

The 0.00001 candidate floor permits all runs to reach 1 FP/image. YOLO11s
seed 137 nevertheless ends at 1.9907 FP/image, so the aggregate at 2 FP/image
remains a lower-bound observation. Assigning that run the mathematical
maximum sensitivity of 1.0 gives a YOLO11s aggregate upper bound of 0.6963,
below Faster R-CNN's observed 0.6978. The internal ordering therefore cannot reverse
under this bound for these frozen runs; this is not a population-level
uncertainty statement or evidence of a terminal plateau.

![Figure A2. Internal and external observed exact-score FROC, with all five runs and their candidate-floor endpoints. Curves have finite retained support at floor 0.00001 and cap 100. External YOLO11s seed 137 is floor-limited at 1 and 2 FP/image, where the missing-support bound permits reversal. Faster R-CNN cap saturation further limits support; no unrestricted frontier ordering is established.](../results/vindr_external_v1/statistics/internal_external_froc.png)

### A6 Training-procedure uncertainty and conditional tests

The table reports the primary training-procedure differences and separately the
secondary checkpoint-conditional p-values. Differences are Faster R-CNN minus
YOLO11s; the corresponding absolute endpoint estimates are reported in Section
A3. Every row contains 750 images from 323 patient clusters. `Runs A/B`
gives the eligible Faster R-CNN/YOLO11s trained-run counts.

Table A2. Historical internal uncertainty, with distinct inferential targets.

| Endpoint | Runs A/B | Conditioning | Difference (95% training-procedure CI) | Seed 271 | Holm p, conditional on observed checkpoints |
|---|---:|---|---:|---|---:|
| Precision at 0.25 | 5/5 | Unconditional | -0.1024 (-0.2423, 0.0553) | Both runs; YOLO contributes zero | **0.0020** |
| Recall at 0.25 | 5/5 | Unconditional | 0.4843 (0.3830, 0.5830) | Both runs; YOLO contributes zero | **0.0014** |
| F1 at 0.25 | 5/5 | Unconditional | 0.1419 (0.0559, 0.2290) | Both runs; YOLO contributes zero | **0.0014** |
| Conditional IoU | 5/4 | Conditional on a matched detection | -0.0236 (-0.0585, 0.0089) | Faster defined; YOLO undefined | 0.1064 |
| Conditional Dice | 5/4 | Conditional on a matched detection | -0.0171 (-0.0420, 0.0066) | Faster defined; YOLO undefined | 0.1064 |
| mAP@0.5 | 5/5 | Unconditional | 0.1416 (0.1013, 0.1845) | Both ranked bundles contribute | **0.0208** |
| mAP@0.5:0.95 | 5/5 | Unconditional | 0.0453 (0.0313, 0.0599) | Both ranked bundles contribute | **0.0342** |

In Table A2, "Unconditional" means that an endpoint does not condition on a
matched detection. All intervals still condition on the fixed training data,
recipe, threshold policy and retained candidate support.

Under the primary estimand, the recall, F1, and both AP intervals remained
wholly above zero. Fixed-threshold precision did not: its interval crossed
zero, so it did not support a training-procedure difference. The
small checkpoint-conditional precision p-value instead says that the observed
checkpoints favored YOLO11s at the common numerical cutoff across patient
clusters. The CI and p-value address different sources of uncertainty: the bootstrap
also includes variation between independently trained runs.
Conditional localization excluded missed annotations and remained
inconclusive.

### A7 Standardized inference timing

The matched v1 protocol measured Faster R-CNN at 20.91 FPS and YOLO11s at
57.56 FPS. Pooled median image latencies were 47.20 and 17.29 ms, respectively
(Figure A3). The table pools three complete 100-image repetitions per frozen
checkpoint; dispersion is image-latency IQR, not training-run SD.

Table A3. Measured implementation timing and model size on the reporting laptop.

| Matched v1 metric | Faster R-CNN | YOLO11s |
|---|---:|---:|
| Total timed elapsed, 300 calls (s) | 14.3466 | 5.2124 |
| FPS (300 / total elapsed) | 20.91 | 57.56 |
| Median image latency (ms) | 47.20 | 17.29 |
| Q1--Q3 image latency (ms) | 46.78--48.00 | 16.68--17.88 |
| IQR image latency (ms) | 1.22 | 1.19 |
| Total parameters | 43,256,153 | 9,428,179 |
| Training-trainable parameters | 43,030,809 | 9,428,163 |

All 600 timed-image checks agreed exactly with ordinary inference in counts,
category labels, boxes, and scores. These are technical repetitions of one checkpoint per detector, not a new
training-replicate analysis. The [compute record](../docs/COMPUTE_TIMING.md) provides the full protocol,
individual repetitions and source measurements.

The matched throughput ratio was 2.75 in favor of YOLO11s, which had 78% fewer
parameters. This compares measured implementations on one machine, not
architecture families or clinical workflow speed.

![Figure A3. Matched decoded-host inference timing on the reporting laptop. Three repetitions per primary checkpoint are technical measurements; latency dispersion is not training-run uncertainty.](../results/figures/inference_timing_v1.png)
