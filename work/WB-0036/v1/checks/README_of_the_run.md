# Paper 07 — prepared version

**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.

Read [the paper](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).

| Printed statement | Topic | Paper | Proof locator | Check records |
|---|---|---|---|---|
| Theorem A | Noetherian adic Cohen lifting | [p. 2](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=2) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:550-630` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-noetherian-adic-cohen-lifting` |
| Theorem B | Preservation of topological projectivity | [p. 2](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=2) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:430-479 ; paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:481-544` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-topological-projectivity-preservation` |
| Lemma 3.1 | Flatness of a complete adic algebra | [p. 4](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=4) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:251-266` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-complete-adic-smooth-flat` |
| Lemma 3.2 | The cotangent complex on each adic quotient | [p. 4](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=4) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:280-340` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-adic-cotangent-quotient` |
| Lemma 4.1 | Vanishing with complete finite coefficients | [p. 5](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=5) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:354-378` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-complete-coefficients-ext-vanishing` |
| Proposition 5.1 | Known tensor and product criteria | [p. 5](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=5) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:397-404` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-known-tensor-product-criteria` |
| Corollary 5.2 | Countable projective towers | [p. 5](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=5) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:418-428` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-countable-projective-tower-flat` |
| Lemma 7.1 | A nilpotent flat-target comparison | [p. 8](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=8) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:646-652` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-nilpotent-flat-target-isomorphism` |
| Proposition 7.2 | Complete adic comparison | [p. 8](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=8) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:675-714` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-complete-adic-flat-target-comparison` |
| Example 7.3 | The source--target error in Theorem~4.6 | [p. 9](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=9) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:730-741` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-archive-cohen-comparison-source-target` |
| Example 7.4 | Flatness is not topological projectivity | [p. 9](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=9) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:756-766` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-flat-smooth-not-topologically-projective` |
| Example 7.5 | A non-Noetherian completed tensor product | [p. 10](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=10) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:791-809` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-cohen-base-change-nonnoetherian` |
| Corollary 7.6 | The Noetherian condition for completed base change | [p. 10](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=10) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:828-845` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-cohen-base-change-noetherian-fibre` |
| Corollary 7.7 | Projective quotients over an Artinian local base | [p. 11](paper/VOL_III_D_SCHEMES_07_adic_cohen.pdf#page=11) | `paper/VOL_III_D_SCHEMES_07_adic_cohen.tex:874-892` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-artinian-base-regular-sequence-projective-quotients` |

## Provenance and portability

Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.

OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.

Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.

MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository's actual check_workbench.py before any push. This preparation performs neither action.
