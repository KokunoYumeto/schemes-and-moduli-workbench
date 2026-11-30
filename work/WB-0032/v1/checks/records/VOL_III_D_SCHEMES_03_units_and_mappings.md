# Paper III: thirteen units and exact source mappings

Date: 29 November 2026. Reviewer and unit writer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; worker sa23_audit.

Final paper source SHA-256: a312c96ae4b9ce6ad8f37a6ddd6a9de6cf91427ba8c5ea8607ccdd06122f8174.

## What was done and checked

All thirteen labeled statements and all their proofs were extracted from the finalized Paper III. Each resulting unit was read in full, after the two complete paper readings. Standing conductor hypotheses, the mixed integer-valued-polynomial notation, finite congruence functions, the normalized valuation and the direct-sum convention were made explicit. The conversion does not broaden a statement beyond the paper.

The three paper corollaries are represented by proposition environments and proposition-prefixed unit labels, because the supplied Stacks conventions do not define a corollary unit type. Their rendered draft IDs remain the paper's original corollary IDs. No permanent tags are minted.

Known Stacks results are referenced by their full labels and listed by their actual tags in the records. The relevant primary statements and proofs were read at 00PD, 032Y and 0593. The finite patching comparisons 07RU, 0D2I and 0D2J were read separately; none identifies the whole arbitrary-index free-complement lemma.

Bhargava's Newton-basis input is cited at Theorem 14 and Corollary 3, page 118, with the construction of Theorem 11, pages 116–117. The unit's proof is the exact specialization, not a wholesale reproof of the known basis theorem. Elliott's tensor, biring and plethory criteria likewise remain known inputs.

The generated assembly is a working verification harness outside the deliverables. Its build checks unit syntax and resolved citations/cross-references. The root worker separately built and visually inspected every page of the actual paper. Neither build is a mathematical certificate.

## Exact source map

| Paper label | Original source | Relationship and preserved distinction |
|---|---|---|
| theorem-integer-valued-free | Hexagon thm:main | Same hypotheses, ring properties and countably infinite freeness. |
| corollary-finite-local-normalization | Explicit normalization formulation in this run | No identical earlier Hexagon label; proof covers both residue-field cases. |
| corollary-analytically-irreducible | Hexagon cor:ai | Same analytic-domain conclusion and stated refutations/witness memberships. |
| corollary-integer-valued-biring | Hexagon cor:biring | Stronger normalization scope and an additional known plethory conclusion; no same link. |
| lemma-conductor-ring | Hexagon lem:ring | All old conclusions plus an explicit pullback identity; recorded as strengthening. |
| lemma-newton-basis | Hexagon lem:newton | Same well-defined normalized-basis construction; its known source is Bhargava. |
| lemma-polynomial-indicators | Hexagon lem:indicators | Same quotient isomorphisms and ideal inclusion. |
| proposition-residue-indicator-alternative | Current statement-only reconstruction's method | Separate explicit residue-system argument; no invented previous ID. |
| lemma-congruence-function-basis | Hexagon lem:free-functions | Adds a specified common indicator basis to freeness/base change; no same link. |
| lemma-infinite-free-patching | Hexagon lem:patch | Same arbitrary-index stable-isomorphism statement after notation change. |
| example-elliott-residue-extension | Hexagon ex:f4 and the residue clause of the combined Polish witness proposition | Whole Hexagon example printed; proper Polish clause matched, with no whole-combined-proposition merge. |
| example-elliott-cusp | Hexagon ex:cusp, plus the square-power clause of the combined Polish witness proposition | Both e=4 and e=2 printed and proved; neither single example equals the combined old proposition. |
| proposition-two-branches-free | Current infinite-field pullback construction | Separate counterexample to a broad branch-count classification; interpolation input is known. |

The eight numbered Hexagon results produce five exact same links and three strengthening links. The ninth Hexagon ledger identity, s20, is board shorthand. It omits the finite-residue hypothesis and is retained as a qualified summary, without a same link. All nine identities keep separate inventory rows and their historical check records.

## The two combined Polish identities

The full indexed statement E:POLISH_TOPOLOGY_PERIODS:prop:elliott-explicit-witnesses was opened in the supplied ledger. Its first clause has the cusp square-power pair; its second clause has the residue-extension pair. Expanding the square-power formula gives the exact displayed indexed numerator and denominator. Both clauses are established by the current two examples. Their source identity is preserved once, with two printed labels and no whole-statement merge into either one.

The full indexed theorem E:POLISH_TOPOLOGY_PERIODS:thm:int-analytic-free was also opened. It combines analytic-domain freeness/rank, tensor isomorphisms, compatible plethory, flatness and the infinite-residue polynomial case. Those conclusions occur across the current normalization, analytic and operations results and their proofs. It is not the same statement as the old Hexagon analytic corollary. The inherited broad same link is not copied into current staging.

The separately located original Polish proof files are not in this attachment. Their historical checks remain historical; this worker does not claim to have read those absent files. The exact source statements were compared, and the current paper supplies the relevant complete arguments or exact known-source applications.

## Corrected Elliott conjecture locator

The existing identity E:elliott-1109.3921:conj-2.10-2.15-2.17 is kept. Its historical locator is wrong: the conjectures occur in Elliott's t-closure paper, arXiv:1105.0142v1, pages 11–12. Staging corrects the locator and the conjecture kind while preserving the original identifier and historical location as provenance. The current analytic corollary refutes precisely those three conjectures.

The existing MathOverflow announcement identity, Ma theorem identity, Jiang et al. theorem identity and Elliott2010 source identity were reused after exact source inspection. They were not replaced with duplicate author-title identities.

## Stacks and dependency decisions

The conductor and normalization freeness conclusions have no whole-statement match among the attached units inspected. Stacks 0593 supplies projective-over-local freeness, 032Y(4) supplies finite normalization for reduced completion, and 00PD supplies the DVR criterion. Each is a known proper dependency, not a duplicate of the compound integer-valued theorem.

The arbitrary-index patching statement is not 0D2J. That tag allows finite projective input modules and proves a categorical equivalence. The current statement assumes free inputs, allows every index set and provides the specified inverse-gluing free complement. Its finite-index projectivity clause is a special case of 0D2J, while the whole two statements have different scopes and conclusions.

The normalized Newton lemma is a special case of Bhargava's outside theorem. All other current whole-result homes are none, with algebra or more-algebra as their proposed extension chapter. None is a comparison result, not a priority assertion.

## Check provenance

Per-label unit checks record this worker's complete source and conversion readings. The full-paper expert/newcomer events are recorded with their actual scopes. The separate main-theorem statement-only re-proof retains the ega_audit worker's identity and method. The root's final ten-page review remains a presentation event.

The root's expanded computation records three symbolic identities, 6,144 finite evaluations and two non-integrality witnesses. The earlier two-identity run is separately preserved with its original program and JSON. Those computation events are not attributed to this reviewer, and finite evaluation is not substituted for the universal power-series proofs.

The source catalogue records access limits explicitly. In particular, Elliott2007 is not marked opened, and no whole proof of its propositions is attributed to this run. Elliott's own opened restatement supports the tensor use. The exact plethory theorem is opened; its original omitted routine calculation is not described as independently verified.
