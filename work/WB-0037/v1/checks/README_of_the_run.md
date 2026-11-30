# Paper 02 — prepared version

**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.

Read [the paper](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).

| Printed statement | Topic | Paper | Proof locator | Check records |
|---|---|---|---|---|
| Theorem A | The positive-degree condition in EGA | [p. 2](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=2) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:217-247` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-positive-degree-correction` |
| Example 3.1 | Arbitrary subquotients need not be separated | [p. 4](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=4) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:258-269` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-nonseparated-subquotients` |
| Proposition 3.2 | Deligne's filtered implication | [p. 4](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=4) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:283-290` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-deligne-filtered-criterion` |
| Proposition 3.3 | The different infinitesimal-testing remark | [p. 4](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=4) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:302-309` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-ega-finite-conormal-test` |
| Proposition 4.1 | The sign of the universal differential | [p. 5](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=5) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:333-355` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-differential-sign` |
| Proposition 4.2 | Localization of differentials | [p. 5](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=5) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:368-381` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-differentials-fraction-fields` |
| Proposition 4.3 | The final immersion hypotheses | [p. 6](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=6) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:393-406` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-immersion-neighborhoods` |
| Example 4.4 | A finitely presented map with an infinite kernel | [p. 6](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=6) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:417-429` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-finite-presentation-infinite-kernel` |
| Proposition 5.1 | The completion inclusion | [p. 6](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=6) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:450-490` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-completion-fraction-inclusion` |
| Proposition 6.1 | Locally regular sections | [p. 7](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=7) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:510-538` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-locally-regular-sheaf` |
| Example 6.2 | Kleiman's stalk obstruction over an infinite field | [p. 7](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=7) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:550-572` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-kleiman-stalk-obstruction` |
| Proposition 7.1 | Meromorphic units and admissible pullbacks | [p. 8](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=8) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:614-642` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-meromorphic-units-pullbacks` |
| Proposition 7.2 | The coefficient of the canonical Cartier section | [p. 9](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=9) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:655-676` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-canonical-cartier-coefficient` |
| Proposition 7.3 | Codimension parts of cycles | [p. 9](paper/VOL_III_D_SCHEMES_02_ega_corrections.pdf#page=9) | `paper/VOL_III_D_SCHEMES_02_ega_corrections.tex:688-706` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-cycle-codimension-notation` |

## Provenance and portability

Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.

OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.

Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.

MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository's actual check_workbench.py before any push. This preparation performs neither action.
