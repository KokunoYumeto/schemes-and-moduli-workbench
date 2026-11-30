# Paper 05 — prepared version

**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.

Read [the paper](paper/VOL_III_D_SCHEMES_05_sga2_depth.pdf) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).

| Printed statement | Topic | Paper | Proof locator | Check records |
|---|---|---|---|---|
| Theorem A | A finite counterexample | [p. 2](paper/VOL_III_D_SCHEMES_05_sga2_depth.pdf#page=2) | `paper/VOL_III_D_SCHEMES_05_sga2_depth.tex:345-373` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-finite-local-hurewicz-counterexample` |
| Theorem B | The exact finite-cone criterion | [p. 2](paper/VOL_III_D_SCHEMES_05_sga2_depth.pdf#page=2) | `paper/VOL_III_D_SCHEMES_05_sga2_depth.tex:387-433` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-finite-conical-depth-criterion` |
| Lemma 3.1 | The cone and its link | [p. 3](paper/VOL_III_D_SCHEMES_05_sga2_depth.pdf#page=3) | `paper/VOL_III_D_SCHEMES_05_sga2_depth.tex:256-288` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-cone-local-invariants` |
| Lemma 4.1 | The six-vertex complex | [p. 4](paper/VOL_III_D_SCHEMES_05_sga2_depth.pdf#page=4) | `paper/VOL_III_D_SCHEMES_05_sga2_depth.tex:306-343` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-six-vertex-torsion-complex` |
| Theorem 6.1 | Eyral | [p. 6](paper/VOL_III_D_SCHEMES_05_sga2_depth.pdf#page=6) | `paper/VOL_III_D_SCHEMES_05_sga2_depth.tex:453-464` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-known-eyral-local-global` |
| Proposition 7.1 | A polynomial form of Hartshorne's example | [p. 7](paper/VOL_III_D_SCHEMES_05_sga2_depth.pdf#page=7) | `paper/VOL_III_D_SCHEMES_05_sga2_depth.tex:501-550` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-polynomial-hartshorne-obstruction` |
| Proposition 8.1 | Factorial local rings and the dimension bound | [p. 8](paper/VOL_III_D_SCHEMES_05_sga2_depth.pdf#page=8) | `paper/VOL_III_D_SCHEMES_05_sga2_depth.tex:575-588` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-known-factorial-parafactorial-boundary` |
| Theorem 8.2 | Grothendieck; Samuel's conjecture | [p. 8](paper/VOL_III_D_SCHEMES_05_sga2_depth.pdf#page=8) | `paper/VOL_III_D_SCHEMES_05_sga2_depth.tex:594-603` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-known-complete-intersection-parafactoriality` |

## Provenance and portability

Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.

OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.

Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.

MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository's actual check_workbench.py before any push. This preparation performs neither action.
