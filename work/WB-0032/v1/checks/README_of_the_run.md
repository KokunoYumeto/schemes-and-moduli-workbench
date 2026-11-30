# Paper 20 — prepared version

**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.

Read [the paper](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).

| Printed statement | Topic | Paper | Proof locator | Check records |
|---|---|---|---|---|
| Theorem A | The homogeneous quotient and flatness | [p. 2](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=2) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:353-369` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-homogeneous-flatness` |
| Theorem B | Rigid descent | [p. 2](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=2) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:461-496 ; paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:498-520` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-rigid-descent` |
| Theorem C | The finite locally free torsor groupoid | [p. 2](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=2) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:581-639` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-hopf-torsors` |
| Theorem D | All affine $\alpha_p$-torsors and their arrows | [p. 3](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=3) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:657-717` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:theorem-alpha-p-groupoid` |
| Lemma 3.1 | Extension and reduction of structure group | [p. 5](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=5) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:318-351` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:lemma-homogeneous-classifying` |
| Example 3.2 | A finite nonflat subgroup | [p. 5](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=5) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:383-407` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-nonflat-finite-subgroup` |
| Corollary 3.3 | The free general-linear action | [p. 6](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=6) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:432-434` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:corollary-free-general-linear` |
| Example 3.4 | No common fixed point does not mean free | [p. 6](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=6) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:444-454` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-fixed-point-free-not-free` |
| Example 4.1 | Geometric points do not detect universal rigidity | [p. 7](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=7) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:529-537` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-infinitesimal-automorphisms` |
| Proposition 5.1 | The cocycle classification, with arrows | [p. 8](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=8) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:561-579` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-torsor-cocycles` |
| Proposition 7.1 | Bundle stacks on proper families | [p. 10](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=10) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:747-764` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-proper-bundle-stack` |
| Proposition 7.2 | The known smooth curve case | [p. 10](paper/VOL_III_D_SCHEMES_20_quotients_torsors.pdf#page=10) | `paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex:776-783` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-curve-bundle-stack` |

## Provenance and portability

Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.

OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.

Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.

MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository's actual check_workbench.py before any push. This preparation performs neither action.
