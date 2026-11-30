# Paper 06 — prepared version

**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.

Read [the paper](paper/VOL_III_D_SCHEMES_06_power_series.pdf) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).

| Printed statement | Topic | Paper | Proof locator | Check records |
|---|---|---|---|---|
| Theorem A | The characteristic-zero obstruction | [p. 1](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=1) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:437-473` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-characteristic-zero-power-series-obstruction` |
| Theorem B | The relative form of Tanimoto's criterion | [p. 2](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=2) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:578-635` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-positive-characteristic-power-series-criterion` |
| Lemma 3.1 | Algebra retracts | [p. 4](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=4) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:257-261` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-formal-smoothness-retract` |
| Lemma 3.2 | Separation of projective modules | [p. 4](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=4) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:269-274` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-projective-module-principal-separation` |
| Proposition 4.1 | Grothendieck's coefficient-map obstruction | [p. 4](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=4) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:292-329` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-coefficient-map-nonsplitting` |
| Corollary 4.2 | The relative lifting assertion in the notes | [p. 5](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=5) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:339-352` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-relative-formal-smoothness-obstruction` |
| Example 4.3 | A direct sum and its completion | [p. 5](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=5) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:359-368` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-direct-sum-completion-vector` |
| Proposition 4.4 | Nonprojectivity from coefficient differentials | [p. 5](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=5) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:373-405` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-infinite-coefficient-differentials` |
| Lemma 5.1 | The formal exponential | [p. 6](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=6) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:418-435` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-formal-exponential-transcendence` |
| Lemma 6.1 | The coefficient-compositum obstruction | [p. 7](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=7) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:499-532` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-frobenius-coefficient-obstruction` |
| Lemma 7.1 | Adjusting the coefficient field of a lift | [p. 7](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=7) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:559-572` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-coefficient-field-lift-adjustment` |
| Corollary 8.1 | The finite-relative-basis boundary | [p. 8](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=8) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:653-669` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-imperfect-base-relative-basis-counterexample` |
| Example 8.2 | Free differentials without formal smoothness | [p. 9](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=9) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:677-688` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-inseparable-free-differentials` |
| Proposition 8.3 | The zero-variable boundary | [p. 9](paper/VOL_III_D_SCHEMES_06_power_series.pdf#page=9) | `paper/VOL_III_D_SCHEMES_06_power_series.tex:696-700` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-zero-variable-boundary` |

## Provenance and portability

Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.

OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.

Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.

MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository's actual check_workbench.py before any push. This preparation performs neither action.
