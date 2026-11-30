# Paper 11 — prepared version

**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.

Read [the paper](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).

| Printed statement | Topic | Paper | Proof locator | Check records |
|---|---|---|---|---|
| Theorem A | The graded flatness classification | [p. 2](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=2) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:286-342` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-graded-flatness-classification` |
| Theorem B | Sections and the Hilbert-series test | [p. 2](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=2) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:369-416` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-graded-section-hilbert` |
| Theorem C | Deligne's formal-projectivity criterion | [p. 2](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=2) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:618-723` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-target-adic-formal-projectivity` |
| Example 3.1 | A good decomposition with a nonflat quotient | [p. 5](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=5) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:353-362` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-graded-dual-number-nonflat` |
| Corollary 4.1 | The degree-one form of the kernel criterion | [p. 6](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=6) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:425-434` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-graded-degree-one-kernel` |
| Example 4.2 | Surjectivity without the kernel equality | [p. 6](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=6) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:443-449` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-graded-kernel-missing-augmentation` |
| Example 4.3 | A change of algebra section destroys bijectivity | [p. 6](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=6) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:460-470` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-graded-section-dependence` |
| Example 4.4 | Splitting gives no Hilbert upper bound | [p. 6](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=6) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:480-485` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-graded-splitting-no-hilbert-bound` |
| Example 4.5 | Equal Hilbert series give no surjectivity | [p. 6](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=6) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:495-502` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-graded-hilbert-equality-no-surjectivity` |
| Corollary 4.6 | The polynomial-extension conclusion | [p. 6](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=6) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:520-538` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-graded-polynomial-extension` |
| Proposition 4.7 | Normalizing lifts of indecomposables | [p. 7](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=7) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:552-577` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-graded-indecomposable-normalization` |
| Lemma 5.1 | Testing all vector-space targets | [p. 8](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=8) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:608-616` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-prozero-vector-space-test` |
| Lemma 5.2 | Cofinal free quotients over a nilpotent local base | [p. 9](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=9) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:739-784` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-cofinal-free-artinian-base` |
| Corollary 5.3 | Strict formal projectivity in the local criterion | [p. 10](paper/VOL_III_D_SCHEMES_11_flatness_projectivity.pdf#page=10) | `paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex:799-820` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-target-adic-strict-projectivity` |

## Provenance and portability

Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.

OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.

Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.

MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository's actual check_workbench.py before any push. This preparation performs neither action.
