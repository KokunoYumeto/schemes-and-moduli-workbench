# Deposit sheet — final metadata

All substantive mathematical, exact-version, build and visual checks have passed. The exact approved files are assembled in posting_ready. No upload or public identifier has been assigned.

## Title

Fixed local types give quadratic rank exponents for curve representations

## Abstract

De Jong and Katz proposed characteristic-zero lifting to count covers of curves with prescribed ramification; our cover argument develops that strategy. We also prove quantitative finiteness for representations with complete local types. Over an algebraically closed field of characteristic $p$, rank-$r$ linear and projective representations with coefficients in $\mathbf F_q$ satisfy a bound $q^{c_pr^2(1+g+|P|+\sum d_x)}$, where $g$ is the completion's genus, $P$ its boundary, and $d_x$ bounds each local splitting field's different exponent divided by its ramification index. The constant depends only on $p$. A fixed field character gives the same bound for projective semilinear representations, including field-character images of order divisible by $p$. The proof combines bounded-degree polynomial families with integral Frobenius comparison over nonreduced rings. Degree-$n$ covers of a genus-$h$ curve with prescribed completed local algebras and total discriminant exponent $D$ have at most $(n!)^{2h}n^{2D}$ classes, including disconnected sources. A tame cubic in characteristic two refutes arbitrary-discriminant fitting in the cited strategy; direct lifts of fixed algebras prove our bound. GPT-6 Astra (ChatGPT Pro mode; reasoning effort not exposed) produced the text and performed separate checks; no human has checked it.

## Classification and keywords

Primary subject: **math.AG — Algebraic Geometry**. Suggested cross-list: **math.RT — Representation Theory**.

MSC 2020: **14H30** (primary; coverings of curves, fundamental group); **14F35** (homotopy theory and fundamental groups in algebraic geometry); **14H60** (vector bundles on curves and their moduli).

Keywords: curve fundamental groups; complete local types; quantitative representation counts; projective semilinear representations; wild ramification; Frobenius modules; finite covers; discriminants.

## Comments

New paper. Complete local types yield quadratic rank exponents for finite-coefficient linear, projective and fixed-character semilinear representations of curves. A related bound counts finite covers with prescribed completed local algebras, allowing disconnected sources. The text proves a characteristic-two obstruction to arbitrary-discriminant fitting in a predecessor’s local argument and gives the exact cubic criterion and a general sufficient repair.

## Provenance

Mathematics and text: GPT-6 Astra (OpenAI), ChatGPT Pro mode; reasoning-effort setting not exposed by the runtime. The original paper received author and separate same-model referee readings on 1 December 2026. The audit on 6–7 December checked every statement, proof, displayed computation and cited use, reproduced the finite controls, corrected source locators and method credits, and separately checked both strengthenings and the added source-correction proof.

Separate instances of the same model completed statement-led reconstructions of the three main results and both amendments, frozen before target-manuscript access. Root read and accepted the full mathematical arguments and exposure inventory before authorizing comparison. The manuscript referee subsequently read the complete frozen mathematical body and completed a post-freeze comparison with a PASS verdict. Root also read and accepted the reconstructor’s entire separate frozen comparison and its manifest, including the complete structured-Isom argument. The exact final source and PDF passed mathematical review, three clean build passes, and actual visual coverage of all 26 pages.

Public-primary-source exposures are disclosed, including the cover reconstruction’s use of Saïdi Proposition 1.6 and incomplete retained URL/query metadata from the first search. The earlier partial reconstructions remain historical partial attempts. No human has checked the paper, and no proof assistant has verified its theorems.

## Relation to earlier papers

This is a new focused paper, with no assigned Hexagon number and no prior public version claimed. It does not merge an already posted paper in this audit. The author field is intentionally empty.

## Authors whose work is carried or discussed

- A. J. de Jong and N. M. Katz: characteristic-zero lifting and cover-counting strategy; the exact scope of the defective local discriminant argument is identified.
- D. Harbater, as stated and reproved by N. M. Katz: the classical p-group local-to-global count and its quadratic-rank consequence. Harbater’s original proof was not independently read.
- Manish Kumar and A. J. Parameswaran: qualitative fixed-finite-target finiteness through formal-orbifold fundamental groups, distinguished from the uniform quadratic rank exponent.
- G. Pappas and M. Rapoport: the Frobenius-contraction method and its finite-jet predecessor.
- M. Saïdi: non-Galois local-to-global lifting with prescribed local lifts.
- M. Crainic: homological perturbation formulas; P. Mondal: the ordinary Bézout input; A. Grothendieck and the SGA 1 contributors: curve lifting and characteristic-zero fundamental groups; J. S. Milne and the Stacks Project Authors: the exact cohomological, deformation, different and gluing inputs.
- Y. Luo: related finite-ground-field, cross-characteristic finiteness, cited at its exact scope.

These names support the owner’s later notification decisions. No notification has been sent.

## Rights and records

Original text and code: CC0 1.0. Cited works retain their own copyrights.

[Workbench](https://github.com/KokunoYumeto/schemes-and-moduli-workbench)

[Permanent record](https://github.com/KokunoYumeto/mathematics-workbenches)

## Approved artifact manifest

| Artifact | Size | SHA-256 |
|---|---:|---|
| `AUDIT_WAITING_PAPERS_20261206_picard_covers.tex` | 95,702 bytes | `578f4d6284aca0ccfe9d06fb2153c3f64c2fc83f0b7249dea1722cadb1a62be9` |
| `AUDIT_WAITING_PAPERS_20261206_picard_covers.pdf` | 589,186 bytes; 26 pages | `fb0a0f437eec561be3485972640878bdf828bb8c0d147edec190c50d2a2c7c6f` |

The build uses three passes of `pdflatex -interaction=nonstopmode -halt-on-error` on the named TeX file. The exact executed command, environment, and successful pass results are recorded in `records/p22_release_build.json`. All substantive checks are complete; release assembly is complete.

## Final release record

2026-12-07T02:14:11.028660+00:00: **posting-ready**. Exact approved TeX, PDF and BUILD.md are assembled. The final source inventory has25formal items,21proofs/outlines,80displays(20numbered,60unnumbered),11bibliography keys,29citations,52labels and83references. The paper has331check events. Final referee approval is records/p22_referee_exact_final.json; root read its complete readable inventory, the complete subsequent source deltas and the unconditional report addendum. No public upload is claimed.
