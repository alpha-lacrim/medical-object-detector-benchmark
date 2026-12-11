# Final submission audit and author-declaration follow-up

## December 2026 revision for the supervisor

The [27-page article](../output/pdf/rsna_vindr_article.pdf) and [three-page Persian response](../output/pdf/supervisor_response_fa.pdf) address the ten review points. The related-work comparison is on page 3, the worked rematching example on page 9, the paired annotation ranges on page 14 and the floor/cap experiment on page 16. The appendix begins on page 20.

The [support experiment](FROC_SUPPORT_SENSITIVITY_V1.md) crossed two floors and two caps on identical images for ten checkpoints. A second implementation checked all 200 whole-score upper endpoints. At 0.25 FP/image, even giving all 750 allowable false positives to the 168 inspected images left the expanded VinDr bounds below the original internal means. Exact FROC with expanded support on the full cohort remains unmeasured. The [method audit](SUPERVISOR_METHOD_CHECKS.md) records assumptions, proofs and known-answer tests for ties, shared deletions and reassignment.

Verification covered 605 manuscript claim bindings, all 132 publication inventory entries, the 38-file external freeze, all 14 PDF build inputs and the 15 pinned repository link targets. Rendered pages of both documents were reviewed; Table 8 and the Persian response give the same comparison and distinguish observed estimates from bounds. The build and page-inspection receipts identify the final article. The PDF SHA-256 values are `1fc113281d5f14592a5dccb91908c7dc554ff34f6aa16f8ce1b344b3a955227f` (article) and `3688c297500745e328c42d8fae1c88b6ef5f9b872c1ab29a72f40bbd23f902f3` (response).

## 2026-11-26 supervisor review of the 24 November revision

Figure 1 opens Results on page 10 with the recall each detector could recover
by changing its cutoff. Section 4.10 explains how the strict VinDr target
scores a prediction matching only a consolidation annotation. The reported
other-finding fractions average the five Faster R-CNN runs and the four
YOLO11s runs with strict false positives.

Table 10 adds a comparison in which the five runs of a detector share the
deleted references and the two detectors may choose different subsets. At
0.25 FP/image, the 4,465 possible pairs on VinDr gave a Faster R-CNN recall
lead of 3.44 to 6.88 percentage points under this rule. Sharing the pair
between detectors narrowed the range to 3.66 to 5.81 points. Its width fell
by 37.5% using unrounded endpoints. The range concerns the observed images
and runs. Four of the five external sampling intervals in Table 7 include zero.

Verification covered the following evidence.

- Independently reconstructed all three ranges from the saved subset-by-run
  arrays across both cohorts, five budgets and two deletion counts. All
  endpoints agreed with the public aggregates within 1e-12 recall units.
- Checked 583 numerical bindings and 52 semantic guards. Verified the
  130-artifact publication inventory, the 38-file external protocol freeze,
  the bibliography and all 14 inputs to the PDF build.
- The full local test suite, including scientific-data checks, passed 585 tests.
  One test applies only to metadata-only installations and was skipped.
- Reviewed the 24-page PDF rendered at 100 dpi. Both panels of Figure 2 fit on
  page 11. Table 10 and Figure 7 fit on page 19. Automated PDF checks passed.

PDF SHA-256: `4a82eca871a6fe2c4e1b60fcabc990018ec4edf29d9fd75bd91662287e13ce16`.

---

## 2026-11-19 supervisor-review edition

This entry supersedes the PDF descriptions in the dated records below.
The canonical manuscript was edited on 18-19 November for a direct, natural
scholarly voice. The abstract, introduction, discussion and conclusion now
follow the research question from external failure to cutoff limits and shared
annotation sensitivity. Technical definitions are explained at their first use;
unnecessary process language and repeated caveats were reduced.

Independent editorial review checked the complete manuscript. Its corrections
distinguish a maximum one-to-one matching deficit from individually absent
candidates, restrict the nonredundancy claim to exact shared-deletion ranges,
and avoid implying an evaluated speed-accuracy utility trade-off. The front
matter says "Research manuscript for supervisor review." All author declarations,
including unresolved ethics/consent applicability, are unchanged.

Validation:

- All 579 numerical binding records (sources, values, tolerances and locators)
  are identical to the preceding version. Verification passes; the numerical
  trace has refreshed manuscript line numbers.
- All 51 scientific semantic guards are unchanged. Only the review-status
  guard was updated to match the supervisor-review label (52 guards total).
- The 24 manuscript/artifact/freeze/bibliography regression tests pass.
- All 130 publication artifacts and the 38-file external freeze verify.
  The bibliography has 52 unique entries and 31 keys cited in the canonical paper.
- The final PDF has 24 pages and zero automated errors. Every page was visually
  inspected at 100 dpi, including equations, tables, figures, declarations and
  references. No clipping, empty table headers or broken glyphs were found.
- The evidence links now pin the merged scientific revision `30ec499`, which
  includes the completed shared-annotation supplement. No analyses, predictions,
  clinical labels, figures or frozen scientific outcomes were changed.

Final PDF SHA-256:
`a0b5ec40b7c2b7a62ead04722fbc3b9acc95385a544090b65e79336abf4afdf0`.

The [paper](../output/pdf/rsna_vindr_article.pdf) is ready for another supervisor
review of the research direction and contribution. This editorial preparation
does not establish a clinical cause, equivalent label standards, publication
priority or readiness for a particular journal.

---

## 2026-11-07 threshold-repairability revision and current PDF

The [v2 verification record](THRESHOLD_REPAIRABILITY_VERIFICATION_V2.md) supersedes
the PDF status in the historical entries below. The paper now focuses on the
limits of global cutoff repair, with completed internal/external comparison,
joint component uncertainty and controlled saved-output perturbations.
Methods 3.11, Results 4.12, Table 9, Figure 5 and S13 contain the new evidence.

The current 22-page PDF was rebuilt and every page visually inspected at
120 dpi. Automated QA reports zero errors; all 12 build inputs/output hashes,
38 internal links and 12 pinned supporting paths passed checks. All 60 added
numerical values and all 36 Table 9 entries were verified in extracted text.
Its supporting evidence revision is the pushed, CI-passing `c29f863`.

PDF SHA-256:
`f0044daf1f99572d28e57105c4644a08a5201ff230e05cfafe1e72b134acde82`.

All 538 numerical claims, 47 semantic guards, 121 publication artifacts and 38
frozen-file checks pass. The analysis and public reports replay exactly;
534 portable plus seven scientific tests pass. This strengthens
the empirical research contribution but does not establish clinical causes,
ontology equivalence or publication novelty. No radiologist access is available;
author/journal/release decisions remain separate from this completed task.

---

## 2026-11-06 supervisor-review preparation and current PDF

The current [review record](SUPERVISOR_REVIEW_VERIFICATION_2026-11-06.md)
supersedes the pending-PDF status in the dated entries below. The canonical
Markdown includes the controlled diagnostic and this review's scope/conditioning
clarifications. Its 19-page PDF was rebuilt using the existing workflow and
all pages were individually inspected at 120 dpi. Automated PDF QA reports
zero errors; all 11 build inputs/output hashes, 34 internal links and 11 pinned
supporting repository paths were checked. Ten Section 4.11 values and all 27
Table 8 values are present in the extracted PDF.

Current PDF SHA-256:
`06d3d38b36f2eaa9a04920ab28e39ad5a4ba7136d2dcfb3224172cd830a22215`.

Fresh verification passed the original freeze, both artifact inventories,
saved inference, full original/post-hoc/diagnostic bootstrap replays, 478 claims,
42 guards, bibliography, Ruff and portable/scientific tests (510/517 passed).
See the linked record for exact commands, skips and scope. Original scientific
results and provenance records remain unchanged. The support pin identifies
committed evidence; it is not a selected final submission release.

The [briefing](SUPERVISOR_BRIEFING_2026-11-06.md),
[critical review](SUPERVISOR_SCIENTIFIC_REVIEW_2026-11-06.md),
[future expert protocol](CLINICAL_ANNOTATION_ADJUDICATION_V1.md) and
[44-item checklist](REPORTING_CHECKLIST.md) are ready for author/supervisor review.
Clinical expert approval, ethics/data-use determinations, journal and release
selection remain unresolved. No expert study or new inference was executed;
no commit or push was made. Passing code checks is not clinical validation.

---

**2026-11-05 controlled-diagnostic update:** Current Markdown additionally
contains Methods 3.10, Results 4.11 and bounded discussion/limitations, with
Supplement S12. The [new verification record](EXTERNAL_FAILURE_ISOLATION_VERIFICATION_V1.md)
reports exact CPU replay, 478 numerical bindings, 42 semantic guards and 112
publication artifacts. Earlier scientific entries and claims are unchanged.
The PDF and build/QA receipts below remain the reviewed 2026-10-29 snapshot;
they do not represent this latest Markdown extension. A fresh build and visual
review remain necessary before submitting that PDF.

**2026-10-29 post-hoc update:** The canonical Markdown now adds executed
external error, annotation-overlap, prevalence-weight and cross-domain-change
analyses. Current verification and publication status are recorded in the
[post-hoc verification record](POSTHOC_EXTERNAL_GENERALIZATION_VERIFICATION.md).
There are 468 numerical bindings, 40 semantic guards and 106 publication
artifacts; all prior scientific records remain unchanged. The subsequent
PDF follow-up below includes the new analyses. The numerical trace follows
current Markdown.

## 2026-10-29 post-hoc PDF refresh and visual review

At the user's request, rebuilt the canonical PDF from the unchanged manuscript
and bibliography. The new Methods Section 3.9 is on page 7; Results Section
4.10 and Table 8 are on page 14. The PDF has 19 pages. All pages were rendered
with Poppler at 120 dpi and visually inspected for table/figure readability,
captions, margins, page transitions, citations and declarations. A reference
initially split across pages 18–19; the header now keeps each reference entry
together. Those final pages were inspected again, and pages 1–17 are pixel
identical to the initially reviewed rendering. No clipping, overlap, missing
glyphs or unreadable numbers were found.

The builder now takes its TeX pass count from configuration (`latex_passes: 3`).
A fresh work directory verifies the three-pass build, resolving the first
attempt's cross-reference rerun warning. The final log has no overflow,
undefined-reference, missing-character or rerun warnings. The automated PDF
check reports zero errors, 34 internal links and 39 distinct URI targets.
Repository support links point to published analysis revision
`d174611408cdc4673e8344b95e4ed0685844306e`; this is not a chosen submission release.

- Manuscript SHA-256: `4f74655627ed83c894d7275e0f7d667dc0dbeb2415490be34037f4829429363f`.
- PDF SHA-256: `c09f01b8ab1e0c04c452765b8af71eecfa884a85e8728341d84dfd37b821794e`.
- [Build receipt](../report/paper_build_manifest.json) and
  [QA receipt](../report/paper_pdf_qa.json) were checked against exact current bytes.
- All 27 numerical values in Table 8 are present in the extracted PDF on page
  14. Both distinct repository support files exist at the pinned Git revision.
- All 468 numerical claims/40 guards and 106 publication artifacts/820 inputs
  still verify. The original 38-file freeze and 72-artifact inventory remain
  unchanged. No scientific source, value, claim locator or numerical trace changed.
- The existing CPU analysis was reverified; its full 2,000-draw replay already
  passed in the preceding session. Unchanged evidence did not warrant repeating
  outcome computation. No new inference, training or data download occurred.

Build, QA and rendering commands are in README. Local logs and previews are
under `tmp/pdfs/posthoc-generalization-20261029/`. The previous PDF/receipts
remain in Git history. The PDF refresh resolves the formatting deliverable;
author review, ethics/journal decisions and submission-release selection remain.

**2026-09-27 Batch 53 update:** The canonical Markdown now includes a verified
[secondary YOLO numerical-path sensitivity](YOLO_NUMERICAL_PATH_SENSITIVITY_V1.md).
Historical primary/external evidence remains unchanged. The declaration-wording
follow-up below refreshes the PDF and numerical trace to include this sensitivity.
That snapshot's verification had 427 numerical bindings/36 semantic guards and 88
publication artifacts; the experiment retains its own protocol, provenance and
complete metric replay. Final author review is still required before submission.

## 2026-09-27 declaration wording and PDF refresh

At the author's request, two Section 8 drafting instructions were replaced with
plain statements of the pending ethics-review and submission-version decisions.
No approval, exemption, consent waiver, public submission identifier or DOI was
invented. The author's subsequent edit makes patient and public involvement
the final declaration and shortens the submission-version statement for the
requested repository publication. Scientific claims, results and their source
bindings are unchanged.

The canonical PDF was rebuilt with the documented Pandoc/pdfLaTeX command and
the numerical trace now contains all 427 verified bindings. All 16 pages were
rendered with Poppler and visually inspected, with a separate inspection of
the revised declarations on page 15. The Batch 53 sensitivity appears on page
13. Tables, figures, references and page boundaries remain legible, with no
clipping, overlap or missing glyphs. The automated QA receipt records 29 internal
links, 33 URI targets and zero errors; the final TeX log has no overflow,
undefined-reference or missing-character warnings.

- Manuscript SHA-256: `07ff736eb9c25a6b0178a67e7bafc8a6ceff75797ef45bbe30789a69a960c27c`.
- PDF SHA-256: `fce7ac64779ef068b218ff0fcc66bd2bb6c9594566bfe08efbfb6a5551497f31`.
- The [historical build receipt](https://github.com/alpha-lacrim/medical-object-detector-benchmark/blob/d174611408cdc4673e8344b95e4ed0685844306e/report/paper_build_manifest.json)
  and [historical QA receipt](https://github.com/alpha-lacrim/medical-object-detector-benchmark/blob/d174611408cdc4673e8344b95e4ed0685844306e/report/paper_pdf_qa.json)
  preserve that rendered snapshot's checks.
- Claim verification: 427 numerical claims and all 36 semantic guards pass.
  Scientific artifact verification: 88 artifacts, 646 present input bindings,
  212 result references, zero unavailable inputs.
- Repository support links are pinned to local commit
  `490c55794e2bfc163746089ffb44e7f195ef534b`, which contains the supporting files.
  The author explicitly authorized publishing the pending manuscript/PDF,
  author details and study artifacts to the configured GitHub main branch.
  This supporting revision is not a submission-release selection.

The two decisions remain tracked in [the author action record](AUTHOR_DECLARATIONS_TODO.md)
and reporting checklist. No new inference or training occurred. The prior
PDF/receipts are retained in Git history; the archived
Batch 52 scientific review files remain unchanged. Checks and render previews
for the wording edit are under local `tmp/pdfs/declaration-wording-20260927/`.
The final refresh is recorded under `tmp/pdfs/declarations-final-20260927/`:
all 15 other pages are pixel-identical to the preceding visual review, and the
changed declaration page was inspected separately.

## Historical author-review record: 2026-09-25

Updated 2026-09-25. **READY FOR CONTINUED AUTHOR REVIEW; NOT READY FOR JOURNAL
SUBMISSION.** Author-supplied facts are now incorporated. Institutional/journal
ethics and consent applicability, the exact submission release, journal selection
and final review by both authors remain open.

## Scientific audit and preserved evidence

The complete [2026-09-24 adversarial audit](FINAL_SUBMISSION_AUDIT_2026-09-24.md)
is preserved byte-for-byte. It contains the 51-value adversarial trace,
21-analysis scope table, exact-HEAD Ubuntu/Windows CI evidence, clean-checkout
boundary checks, authorized full-data replay, uncertainty/FROC/threshold/AMP/
repair/timing audits, source review and the original PDF inspection.
Its numerical values, scientific conclusions and verification results remain
applicable to the unchanged scientific evidence. Its author-action status,
source/PDF hashes and pagination describe the prior snapshot, superseded here.
The [September 1 audit](FINAL_SUBMISSION_AUDIT_2026-09-01.md) and
[prior manuscript audit](FINAL_MANUSCRIPT_AUDIT.md) remain historical records.

Exact prior source, PDF, trace, formatting filter and build/QA receipts are in
[the review archive](../report/provenance/batch52/). Its
[archive manifest](../report/provenance/batch52/archive_manifest.json) binds all
six files. Narrow Git attributes preserve their original bytes. The archive
is historical, not a second canonical manuscript or a new scientific freeze.

No method, cohort, checkpoint, threshold, result, confidence interval, scientific
configuration or scientific dependency changed in this follow-up. All five runs,
external absolute collapse and failed frozen-threshold transport remain visible.
The external YOLO upper-budget missing-support bound still permits reversal;
Faster R-CNN cap saturation remains an additional support limit. The precision
path caveat and distinction between training-procedure and fixed-checkpoint
uncertainty are unchanged.

### Repository and author state at 2026-09-25

Branch is `main`; HEAD remains
`ac6975df799a20c55d97204ddcdcbd0dab6675f9`. The index remains empty. The earlier
Batch 52 changes and these author edits are local and unstaged; no commit,
push, checkpoint release or journal submission was performed. The pre-existing
README wget link and unrelated files were preserved. CODEX/HANDOFF remain local.

`gh repo view Alpha-lacrim/medical-object-detector-benchmark --json
url,visibility,defaultBranchRef` verified the configured repository is public
with default branch `main` on 2026-09-25. A restricted-network attempt failed;
the authorized read-only retry succeeded. This is visibility verification,
not publication of the current working tree or selection of a submission revision.

| Declaration | Current record |
|---|---|
| Authors | Pouyan Delivandani, then Mohammad Amin Hajialirezaei; no additional authors currently |
| Affiliations | Computer Engineering, IKIU, Qazvin, Iran; Computer Engineering, K. N. Toosi University of Technology, Tehran, Iran, respectively |
| Correspondence | Pouyan; both user-supplied email addresses appear on the title page |
| Contributions | Pouyan: methodology, software, data curation, investigation, analysis, visualization, original draft, review/editing. Mohammad Amin: analysis, visualization, review/editing. No equal-contribution designation |
| Funding/support | No external funding, project-specific scholarship, institutional research support or sponsored computing/equipment; authors used their own resources |
| Competing interests | Pouyan confirmed neither author has financial or nonfinancial competing interests related to the work |
| Ethics/consent | No separate institutional approval, exemption or written determination was sought or obtained. No participants recruited and no new consent obtained. Source VinDr approval/waiver is attributed to its original study |
| Patient/public involvement | None in research question, design/conduct, interpretation or dissemination, as confirmed by Pouyan |
| Availability | Public repository, software license and source-provider routes stated. All ten trained checkpoints remain unpublished at initial submission by author decision; no promised later release or availability-on-request claim |

The [author fact/action record](AUTHOR_DECLARATIONS_TODO.md) distinguishes user
confirmations, externally documented facts and outstanding decisions. Original
VinDr ethics/consent facts were checked against the
[official release Methods](https://physionet.org/content/vindr-cxr/1.0.0/).
NIH de-identification/public release was checked against the
[official NIH announcement](https://irp.nih.gov/news-and-events/in-the-news/nih-clinical-center-provides-one-of-the-largest-publicly-available-chest-x).
Neither source establishes a determination for the authors' secondary analysis.
The existing VinDr release bibliography key supports the added ethics citations;
no new bibliography entry was needed. CLAIM item 44 is now Yes on supplied funding
facts. Item 43 remains incomplete pending the exact public submission revision.
The crosswalk remains a reporting aid, not certification.

## Remaining author/submission actions

- Establish applicable institutional and target-journal ethics/consent requirements.
  The stated absence of a determination is factual; it is not an exemption or waiver.
- Choose the target journal and satisfy its format, authorship declarations,
  competing-interest scope and official reporting-checklist requirements.
- Select and verify the exact public commit/release/archive for submission.
  No DOI is claimed. Keep raw/restricted data and unpublished checkpoint binaries
  outside that release, as declared.
- Complete final review by both authors. Future revisions/review have not been
  presented as already performed. Existing upstream-metadata, subgroup-reporting
  and cohort-flow gaps remain disclosed and are not repaired by declarations.

At that review, two explicit AUTHOR ACTION REQUIRED blocks remained in the manuscript:
ethics/consent applicability and the submission release identifier. The scientific
review status in the subtitle remains appropriate. This is not submission clearance.

### Verification and reproducibility at 2026-09-25

The [complete trace](SUBMISSION_NUMERICAL_TRACE.csv) was regenerated for current
manuscript line numbers. All 417 bindings preserve the prior manuscript values,
source locators/calculations, unrounded values, rounding and tolerances; only line
locations changed. The [preserved audit's 51-value selection](FINAL_SUBMISSION_AUDIT_2026-09-24.md#numerical-traceability)
and scope table still describe the same science.

Executed after the author edits (CPU means `.venv/Scripts/python.exe`):

| Command/check | Result |
|---|---|
| `CPU scripts/verify_paper_claims.py` | 417 numerical bindings and all 33 semantic guards PASS |
| `CPU -m scripts.export_paper_trace --manifest report/paper_claim_sources.yaml --output docs/SUBMISSION_NUMERICAL_TRACE.csv` | 417 current trace rows exported |
| `CPU scripts/verify_scientific_artifacts.py --manifest results/publication_artifact_manifest.json` | 83 artifacts, all 580 local input bindings, 201 result references PASS |
| `CPU -m scripts.verify_frozen_external --mode freeze` | Original 38 frozen bindings PASS |
| `CPU scripts/check_bibliography.py --bibliography report/references.bib --manuscripts report/paper_draft.md report/report.md report/Manuscript_FasterRCNN_vs_YOLO11s_LungOpacity.md` | 40 unique entries, 19/19/27 citation keys PASS |
| `python -m scripts.build_paper_pdf --config configs/paper_build.yaml` in the separate document environment | Canonical 16-page PDF regenerated |
| `python -m scripts.check_paper_pdf --pdf output/pdf/rsna_vindr_article.pdf --output report/paper_pdf_qa.json --text tmp/pdfs/batch52_article/author-declarations.txt` | 16 nonempty pages; 29 resolved internal links, 32 URI targets including both mailto addresses; zero errors |
| Source-body/trace preservation, archive hashes, local publication links, PDF input/output hashes and whitespace | PASS; final receipt under `tmp/author-actions/` |

The final local support check resolved 298 publication links and eight immutable
PDF support targets; rehashed all ten checkpoints (962,924,817 bytes) and their
configs; confirmed all binaries remain Git-ignored with no public download URL;
and resolved 44 README config paths and 28 modules/packages. All six archived
review files retain their hashes under Git's configured byte-preservation rules.

The original public-checkout 438-test and authorized 445-test runs, full ten-run
external metric/source replay and both 2,000-draw bootstrap replays were executed
on 2026-09-24 as documented in the preserved audit. They were not rerun for this
non-scientific author/formatting update. No new Python or scientific implementation
was introduced; the presentation-only Lua change renders author details, keeps
Table 2 together and starts the bibliography on a fresh page. Scientific artifact
hash verification and current claim checks above were rerun.

### PDF inspection at 2026-09-25

Every one of the 16 final pages was rendered with Poppler and visually inspected.
The title/author/affiliation/email block is on page 1; all seven tables and five
figure images are legible; declarations are on pages 14-15; all 19 references
fit together on page 16. Figure 2 (page 9) and Table 7 (page 12) retain their exact
support/reversal/cap caveats. Table 2 is kept whole on page 7 after the added
front matter; whitespace on page 6 avoids a one-row table continuation.
The separate bibliography page leaves whitespace after the declarations.
No clipped content, missing glyph, overlap, unresolved citation or unintended
placeholder remains. The two outstanding author-action blocks stay visible.
The final TeX log has no overflow, undefined-reference, missing-character or
warning messages. No scientific content was edited in the rendered PDF.

- Current manuscript SHA-256: `fc38d6e3a819acdcb05647a2a18e2b0abc5615b9f39f637dbb2cb2c83b959910`.
- Current PDF SHA-256: `4c783e10d4a64c9c29dd8e375b0c48db5f092c93689eb7508664858c815bd6b3`.
- [Build receipt](../report/paper_build_manifest.json) binds all 11 inputs and output.
- [PDF QA receipt](../report/paper_pdf_qa.json) records automated checks.
- [Build/review commands](../README.md#final-submission-audit-and-article-pdf-batch-52)
  retain the separate document-tool environment and unchanged scientific lock.

The next decisions belong to the authors: ethics applicability, journal and
submission revision. No unresolved scientific defect was introduced or hidden by
this author-action follow-up.
