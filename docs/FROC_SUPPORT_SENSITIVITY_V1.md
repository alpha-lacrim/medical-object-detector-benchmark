# Candidate floor and detection cap on VinDr-CXR

We re-evaluated the archived external diagnostic predictions from the same five
checkpoints per detector. The diagnostic sample contains all 84 target-positive
images (95 boxes) and 84 previously selected negatives. Holding the sample and
the image conversion fixed, the baseline and widest settings used separate
inference passes. Filtering the widest output at its original precision, with
stable truncation, yields the two single-change arms. The replay verifies the
receipt and prediction hashes, agreement with the original full-cohort predictions
on all 168 selected images, and exact nesting of all four saved candidate sets.

The analysis applies the study's one-to-one matcher at IoU 0.50 and includes
all detections sharing a score at each cutoff. The following numbers give
equal-run mean recall on the diagnostic sample in percent. All 168 images
enter its FP/image denominator.

| Detector and support | 0.125 FP/image | 0.25 | 0.5 | 1 | 2 |
|---|---:|---:|---:|---:|---:|
| Faster R-CNN, all four arms | 3.37 | 5.89 | 8.84 | 10.32 | 14.32 |
| YOLO11s, floor 0.00001, cap 100 or 300 | 1.26 | 1.89 | 4.63 | 6.74 | 9.05 |
| YOLO11s, floor 0.000001, cap 100 or 300 | 1.26 | 1.89 | 4.63 | 6.74 | 9.26 |

### What the sample establishes for the complete external cohort

At any fixed cutoff each omitted image has zero reference boxes. Adding those
images can only add false positives, and the total possible number of matches
stays fixed. Give the 168 observed images the full allowance
`floor(3,000 × budget)` and ignore every false positive on the remaining
2,832 images. Any cutoff feasible on all 3,000 images is feasible under this
optimistic rule, with identical TP count and recall denominator. Scores seen
only on omitted images cannot add a TP. Maximizing over the observed
whole-score prefixes therefore upper-bounds full-cohort recall for each run
and, after averaging, the mean run-level ceiling. The comparison assumes the
same per-image detector predictions, preprocessing, NMS and strict reference
task. It requires no model of false-positive scores on the omitted negatives.

With floor 0.000001 and cap 300 the complete-cohort upper bounds at 0.25 FP/image
were 22.74% for Faster R-CNN and 12.84% for YOLO11s. Both fall below the original
RSNA estimates, 36.64% and 26.64% respectively. The same comparison holds
at each of the five budgets for these cohorts and checkpoints. The actual
widened full-cohort recall could be lower. The data do not establish its exact
value, the full-cohort ranking under widening, or performance at other support
settings. These are finite-cohort bounds; no population confidence interval
or clinical repair is inferred.

### Reproduction

From the repository root in the scientific environment (replace the dataset
directory with the local directory containing `processed/`):

```powershell
.\.venv\Scripts\python.exe -m scripts.evaluate_froc_support --config configs/froc_support_sensitivity_v1.yaml --data-root D:/vindr-rsna-dataset
.\.venv\Scripts\python.exe -m pytest -q tests/test_froc_support_sensitivity.py tests/test_external_failure.py
```

The [per-run endpoints](../results/froc_support_sensitivity_v1/per_run.csv)
contain matched counts, observed recall, floor-limit flags and complete-cohort
upper bounds. The [summary](../results/froc_support_sensitivity_v1/summary.csv)
averages each quantity over the same five runs. No new operating threshold is
exported. The [original diagnostic protocol](EXTERNAL_FAILURE_ISOLATION_V1.md)
documents how the comparable arms and their image set were produced.
