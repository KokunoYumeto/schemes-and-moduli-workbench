# Paper 09 — prepared version

**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.

Read [the paper](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).

| Printed statement | Topic | Paper | Proof locator | Check records |
|---|---|---|---|---|
| Theorem A | Deligne's pro-Tor comparison | [p. 1](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=1) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:316-357` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-deligne-pro-tor-comparison` |
| Theorem B | Lifting every equation over an Artinian base | [p. 2](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=2) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:529-554` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-algebraic-field-universal-artinian-lifting` |
| Proposition 3.1 | The known minimal Cohen factorization | [p. 3](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=3) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:255-274` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-minimal-cohen-graded-fibres` |
| Lemma 3.2 | The known finite-complex comparison | [p. 4](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=4) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:285-293` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-known-finite-complex-pro-homology` |
| Lemma 3.3 | Faithfully flat descent for a level comparison | [p. 4](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=4) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:301-314` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-faithfully-flat-descent-pro-comparison` |
| Corollary 3.4 | Direct positive pro-Tor vanishing | [p. 5](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=5) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:367-412` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-direct-positive-pro-tor` |
| Example 3.5 | The comparison need not be a level isomorphism | [p. 5](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=5) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:414-430` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-pro-tor-not-level-isomorphism` |
| Lemma 4.1 | Finite regular sequences in any set of variables | [p. 6](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=6) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:451-483` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-artinian-lifting-finite-polynomial-sequence` |
| Lemma 4.2 | A triangular algebraic presentation | [p. 6](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=6) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:496-527` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-transfinite-triangular-field-presentation` |
| Example 4.3 | A lift involving a later variable | [p. 7](paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.pdf#page=7) | `paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex:556-570` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-nontriangular-artinian-field-lift` |

## Provenance and portability

Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.

OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.

Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.

MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository's actual check_workbench.py before any push. This preparation performs neither action.
