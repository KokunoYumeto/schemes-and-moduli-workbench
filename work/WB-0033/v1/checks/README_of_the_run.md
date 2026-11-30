# Paper 10 — prepared version

**Prepared and unfiled.** No permanent work number, statement tag, commit, filing page or public deposit is assigned. This mutable preparation is not a deposited version.

Read [the paper](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf) and its [build instructions](paper/BUILD.md). The full statements, locators and existing identifiers are in [STATEMENTS.tsv](STATEMENTS.tsv); the checks retain their actual types and limitations in [CHECK_EVENTS.tsv](CHECK_EVENTS.tsv).

| Printed statement | Topic | Paper | Proof locator | Check records |
|---|---|---|---|---|
| Theorem A | Quillen's conormal criterion and its local Ext form | [p. 1](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=1) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:356-370` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:koszul-noetherian-characterization` |
| Theorem B | Ext vanishing for arbitrary module coefficients | [p. 2](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=2) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:333-354` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:koszul-ext-module-criterion` |
| Theorem C | A local failure of reverse transitivity | [p. 2](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=2) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:424-493` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:koszul-local-transitivity-counterexample` |
| Theorem D | The boundary of filtered Koszul lifting | [p. 3](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=3) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:588-628 ; paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:630-655` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:koszul-filtered-lifting-boundary` |
| Proposition 3.1 | Koszul and quasi-regularity: known | [p. 4](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=4) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:327-333` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-known-koszul-quasi` |
| Proposition 3.2 | Generators, descent and composition: known | [p. 5](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=5) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:391-402` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-known-koszul-permanence` |
| Proposition 3.3 | The valid converse transitivity: known | [p. 5](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=5) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:409-414` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-known-converse-transitivity` |
| Example 4.1 | Locality cannot be omitted for ordinary sequences | [p. 6](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=6) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:509-516` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-global-regular-nonpermutation` |
| Proposition 4.2 | Finite homology of the prefixes | [p. 7](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=7) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:527-547` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-finite-prefix-koszul` |
| Example 5.1 | A separated polynomial module | [p. 7](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=7) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:568-582` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:example-separated-koszul-polynomial` |
| Proposition 6.1 | The literal degree-zero reading | [p. 8](paper/VOL_III_D_SCHEMES_10_regular_immersions.pdf#page=8) | `paper/VOL_III_D_SCHEMES_10_regular_immersions.tex:675-679` | [events](CHECK_EVENTS.tsv), `E:VOL_III_D_SCHEMES:proposition-archival-degree-zero` |

## Provenance and portability

Only original deliverables are included. External papers, scans, extracted text, attachments and research caches are excluded; SOURCES.tsv contains citations and the recorded use. Empty source-hash cells mean no hash was supplied by that bibliography, not an invented verification.

OWN_FILES.tsv records both originating and packaged hashes. Text copies remove host-specific paths and email addresses and redirect available deliverable links. Existing sealed-record hashes still identify the originating bytes; a portability copy is not represented as the immutable original. Historical computational receipts are not claims that the copied programs were rerun during packaging.

Programs retain their original instructions and expected results. Follow the paper BUILD.md and inspect program docstrings; preservation scripts that require exact original proof hashes must use the originating deliverables when a portable_copy flag is true. System-wide TeX paths in the build helper are platform defaults, not private host paths.

MANIFEST.sha256 covers every file in this prepared version except itself. No manifest hash is inserted into the paper, so the identity is non-self-referential. Filing must assign permanent identifiers and use the repository's actual check_workbench.py before any push. This preparation performs neither action.
