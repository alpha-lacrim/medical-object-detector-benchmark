# Shared-annotation FROC: proof and implementation checks

The audit asks how much the difference in recall between two detectors could change if both were scored against the same hypothetical revision of a reference set. The following examples use invented boxes with known answers. The [full derivations](FROC_ANNOTATION_METHOD_V1.md) and [original cohort results](FROC_ANNOTATION_RESULTS_V1.md) are available separately.

## Conditions and proof checks

Each run keeps its images, boxes, scores, classes, geometry, NMS, collection floor and detection cap. Within an image the matcher visits retained predictions in descending score order, preserving input order for ties. It takes the unused same-class reference with highest IoU at or above the specified minimum. Equal IoUs are resolved in reference order, and edits preserve the relative order of surviving references. The study uses one target class and IoU at least 0.50. There are no crowd or ignore regions. A cutoff admits an entire score group across all images, even though the matcher processes its members in a fixed order. The empty prefix is allowed.

For an allowance of $b$ false positives per image on $n$ images, the integer budget is $B=\lfloor bn\rfloor$. At score-group endpoint $j$, let $T(j)$ and $F(j)$ be the cumulative TP and FP counts. Let $C(B)$ be the largest feasible TP count. An edit deletes $d$ existing references and inserts $a$ new ones. A class change or relocation counts as two edits. Insertions may occur on an image that originally had no target. Recall after editing requires $N'=N+a-d>0$. Baseline recall likewise requires an original reference count $N>0$.

| Result | Reason it holds | Implementation check |
|---|---|---|
| Single-edit lemma | After inserting a reference, the unused-reference sets differ by one extra reference. If a candidate switches to it, its previous choice becomes the extra reference. Only a previously unmatched candidate can consume that extra reference and make the two sets identical. Reversing the argument gives deletion. This bounds changes in matched status even when several assignments change. | The canonical matcher chooses one reference per prediction and one prediction per reference. Subsets preserve the order of surviving reference rows. The synthetic checks verify matched *indices* as well as cumulative counts. |
| Proposition 1, transport across FP budgets | A prefix with baseline $F\le B-d$ remains feasible after the edits and loses at most $d$ TPs. A prefix feasible after editing originally had $F\le B+a$ and can gain at most $\min(a,F)$ TPs. Both baseline counts are nondecreasing, so the last prefix feasible at $B+a$ gives the upper bound, clipped at $N'$. The lower bound is zero for $B<d$. | The evaluator searches integer cumulative counts at complete score groups. Existing exhaustive tests check containment under allowed TP-bit flips. In the leading-FP example, adding one reference changes the zero-budget TP ceiling from zero to three. |
| Run means, detector difference, external-only gap | For fixed nonnegative run weights summing to one, termwise bounds hold after averaging within each detector for one common edit allocation. Subtract the opposing endpoints, then take extrema over the allocations. For an external-only change, fixed internal recall minus the external upper endpoint bounds the domain gap from below. | The runner uses each run's own attainable threshold at the budget. It keeps the edit allocation common across runs and detectors before optimizing. These bounds relax the locations of edits and can be conservative. |
| Exact deletion endpoints | For a specific subset of $q$ references, at most $q$ TP indicators are lost. At each score prefix subtract the number of losses so far from TPs and add it to FPs. FP counts remain nondecreasing. A binary search therefore recovers the budget endpoint after full rematching. | Subsets spanning separate images combine independent local traces. Two deletions in the same image are rematched jointly. Losses at identical scores count with multiplicity. For each shared subset the runner averages the run endpoints, subtracts the detector means, and only then takes the extrema. |
| Proposition 2, information beyond marginal FROC | Two detectors can have identical unedited curves while matching different reference identities at the same score. Swapping the order of two reference hits changes their shared-deletion contrast. | The original two-box comparison and the three-box example below have known paired outcomes. Comparing a detector with its identical copy gives zero under every common subset. |

The exact census reports the smallest and largest values attained over **exactly** one or two deletions of existing boxes, with images retained. Intermediate real numbers between these endpoints need not occur. Sampling intervals answer a separate question about variation across observations and training runs. Neither calculation assigns probabilities to the hypothetical edits.

## A tied score can move the budget endpoint

In one image let three references be A, B and C. Two detections have score 0.9. The first, X, overlaps A and B equally (IoU two-thirds) and takes A because A comes first. The second matches B. A third detection, at 0.7, matches only C. All three are initially true positives. Removing A makes X take B and turns the *second* detection into a false positive. With zero FPs allowed, the entire 0.9 group is infeasible. With one allowed, the 0.7 detection can enter too, yielding two hits for the two surviving references.

| Removed | Remaining references | TP count at $B=0$ | TP count at $B=1$ | TP count at $B=2$ |
|---|---:|---:|---:|---:|
| None | 3 | 3 | 3 | 3 |
| A or B alone | 2 | 0 | 2 | 2 |
| C alone | 2 | 2 | 2 | 2 |
| A and B | 1 | 0 | 0 | 1 |
| A and C, or B and C | 1 | 0 | 1 | 1 |

To check ties across images, a second fixture gives two images one hit each at 0.9 and 0.7. Removing each image's high-score reference turns both 0.9 detections into FPs. At budgets zero, one and two, the manually counted TP endpoints are respectively zero, zero and two.

## The same two curves can conceal different failures

Use three disjoint references and perfect predictions. Detector P encounters A, B, C in descending score order, while Q encounters B, A, C. Both unedited curves have TP counts 0, 1, 2, 3 and no FPs. At zero FP budget removing A gives P zero hits and Q one of the two remaining hits. Removing B reverses the result, and removing C gives both detectors two hits. The paired differences (P minus Q) are thus (-0.5,+0.5,0). For the three pairs (A,B), (A,C), (B,C), the corresponding differences are (0,-1,+1). With one FP allowed the two detectors tie under every one of these six subsets. These are exact hypothetical changes on one image; no model has been retrained or repaired.

## Reproduce the checks

Run from the repository root with its Python dependencies installed.

```bash
python -m pytest -q tests/test_shared_annotation_worked_examples.py tests/test_froc_annotation.py
python -m pytest --run-scientific -q tests/test_froc_annotation_artifacts.py
```

The first command uses synthetic data. The second requires the study's saved local scientific inputs. The [new examples](../tests/test_shared_annotation_worked_examples.py) use literal expected TP counts. The [existing tests](../tests/test_froc_annotation.py) also enumerate small serial-preference systems, compare compressed deletion traces with full rematching, check insertions and undefined zero-reference samples, and exercise both same-image nonadditivity and variation in detection caps. The [implementation](../src/stats/froc_annotation.py) and [aggregation runner](../src/stats/run_froc_annotation.py) distinguish integer TP endpoints, recall denominators and shared-subset extrema.
