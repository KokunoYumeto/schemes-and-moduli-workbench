# Paper VIII: two separate complete manuscript readings

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed. Source exposure is explicit: this reviewer had read the submitted root_A4 proofs and root's norm-descent sketch before reviewing the manuscript. These readings are after-exposure quality reviews, not blind reconstruction. The separate independent worker's proof record was not inspected.

## Expert pass — completed 2026-11-29 19:39:13 UTC

Source read completely from title through the final bibliography command: paper/VOL_III_D_SCHEMES_08_nonopen_loci.tex, SHA256 06bd699422982b816fccc5c516e90aa89b93647061d1485cb1d92dcfb1d053a4. The complete bibliography database and compiled bibliography were also read. All main text, theorem statements, proofs, source-credit paragraphs, scope qualifications, and disclosure were included. Closing disclosure is expected to receive a later targeted update.

### Mathematical verdict

All seven printed units pass: the two main theorems, algebraic scalar-descent lemma, known cusp-construction proposition, explicit lifting/Frobenius-obstruction lemma, generalization-stability proposition, and finite-presentation-repair proposition.

The norm argument handles a finite coefficient extension without separability: the scalar-extended quotient by each P_i remains a domain, and its localization over the quotient's fraction field is a finite-dimensional field. Determinant reduction and the adjugate identity therefore invert the required denominator. The construction's integral and faithfully flat descent steps have the right directions. Maximal ideals are exhaustively identified, and the topology assertion follows from finite variable support.

The square-zero lifting obstruction genuinely excludes k-algebra lifts, even when the restriction to the coefficient field L varies. In the fixed target L[epsilon]/(epsilon³), any lift of x and y has the displayed epsilon-adic form; the images cannot satisfy y²=x³. The argument works in characteristics two and three. The Frobenius relation argument correctly uses flatness to identify the kernel after tensor product and obtains a unit coefficient that cannot lie in the image.

The field generic fibre is computed over the Frobenius image A=F(R), so no source/target identification or finite-degree assumption is lost. The maximal-adic formal-smoothness and discrete-formal-smoothness conventions are kept distinct. Generalization stability is weaker than openness and is correctly separated.

The finite-presentation proposition needs no Noetherian assumption on A or B. Its fibres are finite type over residue fields, so their local rings are Noetherian and Tag07EL applies. Tags00RC,038X,00TF supply the claimed positive results. No known general theorem is re-proved or claimed as new.

### Requested precision edits

1. In the known-construction proof, replace “polynomials in one variable having nonzero constant term” by “elements of the one-variable cusp algebras K[z_i²,z_i³] having nonzero constant term.” The current phrase, taken literally, might include 1+z_i, which is not in D_K. The intended construction and argument are valid.
2. In the local dimension sentence, name the base as L_i[z_i²]_(z_i²), over which the cusp is finite integral. This identifies the ring needed for the dimension conclusion.

Both requests were sent to root. No substantive theorem or proof correction is required by this pass.

### Credit and archival verdict

Hochster's construction and the known negative phenomenon are fully credited. Datta–Murayama is used at its actual algebraically closed scope, with scalar descent explicitly proved. The current Murayama public answer is credited for its application of Kunz to the question, without treating its cited original local construction as personally opened. The archival good-rings qualification is retained without assigning it an unsupported modern definition. Original scans020/021 and printed pages19/20 match the bibliographic locator.

## Newcomer pass — completed 2026-11-29 19:40:50 UTC

This was a separate sequential reading after the expert pass. The entire compiled PDF was read in extracted page order, all six pages from title and abstract through the complete bibliography. PDF SHA256: 8ce174fcf9b63ccc9633d20bb9dd3261b23b0ece0da15d46338637d00c489d3f. Corresponding TeX SHA256: 06bd699422982b816fccc5c516e90aa89b93647061d1485cb1d92dcfb1d053a4. The PDF text was extracted for this reading to work/paper08_newcomer_reading.txt; this pass is a complete textual reading, not a claim of visual page inspection.

### Expository verdict

The two different maps answering the two different archival questions are clearly distinguished. Formal smoothness has both topology conventions defined before the statements. The prime-field examples, arbitrary-field construction input, and algebraic coefficient-descent lemma have separately stated scopes. The explanation of the lifting obstruction explicitly permits the coefficient field map to vary, preventing an incorrect L-linear-only interpretation. The generic-fibre calculation clearly identifies the source as the Frobenius image. Known credit is visible before the proofs and repeated at the exact dependency. The good-rings qualification is neither omitted nor silently identified with excellence.

The narrative and proof sequence are readable for a reader with graduate commutative algebra: the common ring, two main conclusions, known input, local obstructions, and positive finite-presentation boundary appear in a useful order. No additional mathematical or attribution issue was found.

### Recommended clarity additions

1. Define generalization in this context by the prime inclusion q′⊂q immediately before Proposition5.1.
2. Explain at Proposition5.2 that its local fibre ring is B_q/pB_q, and that the fibre is finite type over κ(p), so these local rings are Noetherian even though A and B need not be. This makes the use of the Noetherian local criterion07EL transparent.
3. Optional: replace “The singularities are isolated in separate variables before the localization” with “Each variable supplies a separate cusp factor before the localization.” The latter avoids suggesting a claim about isolated points of the infinite-variable spectrum.
4. Optional bibliography polish: preserve the capital S in the Stacks title and remove the repeated October in the Murayama entry.

All recommendations were sent to root. The two expert precision edits remain pending targeted confirmation, as does the final verification-disclosure update. No second complete reading is being inferred from a targeted check: the six-page pass above was itself complete.


## Final targeted confirmation — 2026-11-29 19:43:07 UTC

Exact final candidate TeX SHA256: **78a73b5f1be9b8b323f9974d18adcb6c37175247799b022bfc7d6121e941c854**.

The revised abstract, first paragraph, proof overview, scalar-descent/construction passage, localization and finite-presentation discussion, complete closing disclosure, and bibliography database were reopened. Every requested precision or clarity change is present: denominators are explicitly elements of the one-variable cusp algebras; the finite integral polynomial base is named; generalization is defined by prime inclusion; the local fibre ring and its Noetherianity are explained without imposing a new global Noetherian hypothesis; the proof overview no longer suggests isolated points of the infinite-variable spectrum; bibliography capitalization and repeated-month wording are corrected. The introductory volume placement is present.

The additional field-extension clarification is correct and useful. For an arbitrary extension L/K, C⊗_K L need not itself be local. Its localization at the extended cusp ideal is L[z²,z³]_(z²,z³), which has dimension one and embedding dimension two. The revised text explicitly tests that localization, thereby matching the exact persistent-local-failure hypothesis of Datta–Murayama's Theorem3. The resulting assertion that the extended algebra is not regular is also valid.

The final abstract and method paragraph accurately describe the separate statement-only reconstruction, two complete manuscript readings, and targeted revision checks as same-model checks without formal verification; no human verification is claimed. This reviewer confirms the wording and this review's own scope. The independent worker's proof record remains unseen by this reviewer; root has reported reading its complete628lines and the post-preservation exposure note, with the source-free reconstruction preserved before later source exposure. This record does not pretend that the present reviewer independently audited that separate record.

**Final reviewer verdict:** mathematical and expository review PASS for the exact source hash above. No unresolved review request remains. The complete expert and newcomer readings apply to the earlier recorded version; the changes to the final version were checked directly and are scoped here rather than represented as another complete reading. PDF build and final visual page inspection belong to root's separate publication gate.
