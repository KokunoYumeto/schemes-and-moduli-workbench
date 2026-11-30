# Paper XX: root literature and source-reading scope

Date: 30 November 2026. Reader: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed. This is a record of selected source readings and searches, not a claim that all surrounding papers or dependencies were checked.

## Searches and their use

The root searched for homogeneous quotients by nonflat closed subgroups of general linear groups, affine alpha_p torsors and Hopf canonical maps, and the Hall–Rydh Hom-stack theorem. The general search was followed by searches directed to arXiv, ECCC, OpenAI's mathematical work, and Hexagon, using quotient, flatness, torsor and algebraic-stack terms. These are descriptions of the query scopes, not purported byte-for-byte copies of requests. The initial combined response was truncated; its unshown middle was not treated as read. Subsequent primary pages and the editable sources below were opened separately. A stronger search returned the Open Maths quotient/torsor lesson and Stacks material; a field-quotient-stack paper was only a lead and is not cited as an opened source. No relevant new theorem was identified in the displayed ECCC/OpenAI results. This bounded search does not establish absence or priority. All four main results are presented as exact deductions or explicit classical constructions, with no priority claim.

## Hall and Rydh

Hall, J., & Rydh, D. (2019). Coherent Tannaka duality and algebraicity of Hom-stacks. *Algebra & Number Theory, 13*(7), 1633–1675. https://doi.org/10.2140/ant.2019.13.1633

Published primary PDF: https://msp.org/ant/2019/13-7/ant-v13-n7-p04-p.pdf. Root opened the published Theorem1.2 on p.1634 with surrounding context, and read the editable arXiv1405.7680v3 statement and proof at tannakian.tex216–229 and1942–2011; the complete displayed read ranges were139–241 and1921–2011. The source header is29June2016; the published paper is2019. Theorem1.1 has a version-dependent base hypothesis, which is not imported. Theorem1.2 matches the use here: a proper flat finitely presented source and a locally finitely presented quasi-separated target with affine stabilizers give the algebraic Hom-stack, with affine diagonal inherited by part(iii). The application to BG verifies those target hypotheses in the paper. This does not certify the entire Tannaka argument or every cited dependency.

Source archive SHA256: f8ba48502fce292d250455c5445e58dd91cdf582d526bb30c28f6c46db27d5c1. Editable tannakian.tex SHA256:843d15b50c3a6696d5487cdf6012925a4d9b4bb81bfcc51a92a29397c553deae. Download evidence is checks/records/inventory_work/VOL_III_D_SCHEMES_F01_HallRydh2019_source_download.json; external source/cache files are excluded from deliverables.

## Heinloth and Schmitt, and the credit to Behrend

Heinloth, J., & Schmitt, A. H. W. (2010). The cohomology rings of moduli stacks of principal bundles over curves. *Documenta Mathematica, 15*, 423–488. https://www.maths.tcd.ie/EMIS/journals/DMJDMV/vol-15/12.pdf

Root opened the primary PDF's extracted text, including the complete standing hypotheses and Proposition2.1.1 on printed p.426. The proposition credits Behrend, Proposition4.4.6 and Corollary4.5.2. Those original thesis proofs were not opened, and are not claimed verified. The bounded search located no usable editable source; the worker's attempted PostScript route returned404. Root's reading is of the proposition and standing hypotheses, not a whole-paper reading or a visual inspection of all66pages. The source states locally finite type and smoothness; the paper's local-finite-presentation wording follows over the locally Noetherian base (and also from smoothness). The printed result is credited as Behrend's theorem as stated by Heinloth–Schmitt.

## Open Maths

Open Maths contributors. (2026). *Quotients and torsors*. Group schemes, Lesson4. https://openmaths.org/courses/AG-GS/AG-GS-04.html

This primary lesson identifies GPT-6.1 Sol (OpenAI), Codex Ultra setting, October2026; a separate ample-neighbourhood/finite-descent subsection credits Claude Opus5.5 (Anthropic), October2026, with effort not disclosed. No human-check claim is inferred. Root opened the public HTML and then downloaded the linked editable Markdown https://openmaths.org/courses/AG-GS/src/quotients-and-torsors.md. Selected complete statements and arguments read: Lemma6.1, Proposition6.2, Theorem6.3 and Theorem7.1 with its proof (Markdown470–535); AppendixC TheoremC.13 and the nonflat integral-base translation example (2607–2621); and the infinitesimal stabilizer example in Solution6 (2064–2071). Adjacent incomplete units in a displayed range are not promoted to complete readings. The whole3032-line rendered lesson and the entire603033-byte editable file were not read.

The lesson separates local torsor triviality from flatness and geometric-point stabilizers from schematic ones. Its general cocycle classification already supplies the class-level statement used in Proposition5.1; the paper therefore cites it directly and keeps only the short arrow clarification needed for its explicit groupoid formulation. Its nonflat translation example has a represented quotient; it does not contradict the extra homogeneous-space obstruction inside a smooth general linear group.

HTML SHA256:c6877e6c90958f78be4f40af472c4b8393aeecfc5468198f1be4f3efbd74bda4. Editable Markdown SHA256:c1ee0f78b524bbd0547007f526423b05cc934bbe8deccfaa6c573028bee64f05. Receipts: checks/records/inventory_work/VOL_III_D_SCHEMES_F01_OpenMaths_download.json and VOL_III_D_SCHEMES_F01_OpenMaths_editable_download.json. No fetched source or plaintext extraction is in deliverables.

## Stacks and archival sources

Pinned Stacks source a04446e was used in its machine-readable form. Root read complete printed units/proofs0245,05B2,03AJ,06PH,06PL,03P2,01XB,0BND; the action/torsor context in groupoids.tex2020–2235; and the flat-groupoid criterion in criteria.tex2900–3065. Source definitions and cited dependencies are kept distinct from independently reconstructed arguments. On30November2026 root additionally read the whole06PK unit at criteria.tex3167–3212 and the current official06PK/06PH mathematical statements and proofs. The accepted local errata are specified in the separate root targeted-review receipt: two wrong base factors in06PH, and two projection labels in06PK. No source was edited and no lemma was refuted.

The complete current cote26scan011 transcription was read, including the uncertain parenthesis and progress annotation. The root also read the selected geometry_K.tex theorem/proof clauses in ranges1–195 and284–405, the five canonical claim envelopes, four item envelopes and five problem envelopes. The current transcription and the older research/ledger readings are retained as distinct textual versions. No original ink image, handwritten authorship, date, or disputed alternative is newly adjudicated. The paper attributes the programme in Grothendieck's Montpellier papers while leaving the working hand unresolved.

## Boundaries that affect the paper

The general-site rigid-descent theorem retains universal automorphism-sheaf triviality. Its finite-Galois supplement needs only the automorphism group over the extension field, because the relevant intersections are products of that field; neither a least field nor a least ring of definition follows. The nonflat counterexample refutes a precise unrestricted algebraic-space representability reading, not every quotient under a nonflat group. The no-common-fixed-point example refutes the torsor conclusion, while its orbit sheaf is represented. The bundle-stack results concern the stack, not an unspecified coarse moduli space. The finite-constant fundamental-group clause remains inIII.C, whereas finite locally free Hopf data, alpha_p torsors and the nonflat covering/cocycle distinction belong here. No entire archival question is declared settled.
