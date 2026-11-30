# Paper 01 — prepared version

**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.

Read [the paper](paper/VOL_III_D_SCHEMES_01_restoration.pdf) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).

| Printed statement | Topic | Paper | Proof locator | Check records |
|---|---|---|---|---|
| Theorem A | The deleted EGA lifting assertion | [p. 2](paper/VOL_III_D_SCHEMES_01_restoration.pdf#page=2) | `paper/VOL_III_D_SCHEMES_01_restoration.tex:348-366` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-proartinian-lifting` |
| Lemma 3.1 | Artinian affine compactness | [p. 3](paper/VOL_III_D_SCHEMES_01_restoration.pdf#page=3) | `paper/VOL_III_D_SCHEMES_01_restoration.tex:195-207` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-artinian-affine-compactness` |
| Lemma 3.2 | Closed quotients | [p. 3](paper/VOL_III_D_SCHEMES_01_restoration.pdf#page=3) | `paper/VOL_III_D_SCHEMES_01_restoration.tex:219-238` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-closed-proartinian-quotient` |
| Proposition 4.1 | Square-zero pro-Artinian lifting | [p. 4](paper/VOL_III_D_SCHEMES_01_restoration.pdf#page=4) | `paper/VOL_III_D_SCHEMES_01_restoration.tex:249-298` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-square-zero-proartinian` |
| Lemma 5.1 | The closed-power tower | [p. 5](paper/VOL_III_D_SCHEMES_01_restoration.pdf#page=5) | `paper/VOL_III_D_SCHEMES_01_restoration.tex:315-346` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-closed-power-tower` |
| Example 6.1 | A nonlinear set of lifts | [p. 5](paper/VOL_III_D_SCHEMES_01_restoration.pdf#page=5) | `paper/VOL_III_D_SCHEMES_01_restoration.tex:380-386` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-nonlinear-lift-set` |
| Example 6.2 | Deligne's polynomial compactness counterexample | [p. 6](paper/VOL_III_D_SCHEMES_01_restoration.pdf#page=6) | `paper/VOL_III_D_SCHEMES_01_restoration.tex:397-401` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-deligne-polynomial-compactness` |
| Proposition 6.3 | The scope of the correction | [p. 6](paper/VOL_III_D_SCHEMES_01_restoration.pdf#page=6) | `paper/VOL_III_D_SCHEMES_01_restoration.tex:410-421` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-ega-proof-restored` |

## Provenance and portability

Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.

OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.

Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.

MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository's actual check_workbench.py before any push. This preparation performs neither action.
