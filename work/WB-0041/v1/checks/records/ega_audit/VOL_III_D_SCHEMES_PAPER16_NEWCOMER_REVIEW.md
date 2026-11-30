# Paper XVI — separate complete newcomer reading

## Identity and actual scope

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; the runtime does not expose an effort setting. This is a second, source-aware reading in newcomer/exposition mode after the completed expert review. It is not another blind reconstruction or a check by a different model or a human.

The complete PDF-text reading began at **2026-11-30 03:07:16 UTC** and was complete by **2026-11-30 03:08:51 UTC**, both observed through the authoritative clock tool. Every page of the 22-page rebuilt PDF was read in the separate untruncated chunks 1–3, 4–6, 7–9, 10–12, 13–15, 16–18, 19–20, and 21–22. This includes the title, abstract, every theorem and proof, discussion of remaining results, methodology, and all printed bibliography entries. The PDF was extracted using `pdftotext -layout`; the original rendered images were not opened by this reviewer. Therefore this event establishes a complete textual newcomer reading, not a page-image or layout inspection.

| Target | SHA256 |
|---|---|
| Rebuilt PDF, 22 pages | `c46f0bbcee04a11461271fefb27f7a601c99430346cd4314bb02525352ef0f37` |
| Corresponding corrected TeX, 1,716 lines | `deb36167807f8d0e7443b0b4587813fdaebdf109d9cea32083d20dd286ea49a3` |
| Corresponding complete bibliography | `e482afd4bcb40333a471261ed258c3082d526349f91cb2b0479c7ae529f8fbd5` |

The exact PDF and companion sources were frozen in `work/paper16_ega_review_20261130T025923/newcomer/` before reading. Its full extracted text and individually numbered page texts remain there as reading evidence. The initial expert pass was preserved first in `VOL_III_D_SCHEMES_PAPER16_EXPERT_REVIEW.md`; the present record does not substitute for it.

No blind-worker proof or audit file was opened. No additional literature research, Lean execution, rerun of the finite-certificate program, or central-file edit was performed during this pass.

## Outcome

**PASS.** A reader can distinguish the finite identities, analytic hypotheses, positive constructions, explicit failures, known source theorems, and the remaining arithmetic identification. No new mathematical defect was found. The logarithmic-derivative correction from the expert pass is correctly present in the PDF proof on page 8.

One minor statement-clarity suggestion was sent to the parent: in Proposition 8.2 explicitly name a left module M, a vector v in M, and complex scalar weights nu_0,…,nu_(n−1), and, if desired, identify the displayed formula as an equality in M[Y]. The present context already determines the intended scalar-eigenvector interpretation; this is not a failure of the proof or a missing mathematical restriction. Any adopted wording will need a separate targeted check.

## Complete exposition review

### Pages 1–6: conventions and six main statements

The opening gives the paper's place in the volume, its dependence on Papers XIV and XV, and the intended determinant question. Positivity, trace norm, inner-product convention, positive-definite kernels, and conditional negative semidefiniteness are defined before their use. The evenness explanation for G removes a possible square-root ambiguity.

Theorem A visibly distinguishes the open path from a closed cycle, states the range k≥2 for the bound, and separately treats the cyclic ring. The q=3 example now fixes the character needed for its imaginary sign. The setup of Theorem B introduces all block matrices, signs, dimensions and empty-matrix conventions before the statement. Its norm, exterior-form and kernel conclusions are not conflated.

Theorem C states positivity on negative projective lines, the feature space, finite-measure construction, trace and determinant, and the atomic boundaries. Neretin's known kernel is credited immediately after the statement. Theorem D clearly requires common vector domains and a common Hilbert space before any limiting conclusion; finite dimension, finite cutoff and integrated norm do not silently supply those hypotheses.

The analytic assumptions preceding E are prominently displayed. A reader need not infer mixed normalization or convolution integrability from Schur orthogonality. The point-evaluation map is not assumed globally bounded. The orthogonal coordinate block is explicit. The theorem distinguishes arbitrary summable weights, weights supplied by the xi zeros, recovered frequency atoms with their multiplicities, and a separate prime sequence. Theorem F says exactly which action and decay are used, and limits its right-translation conclusion to the coefficient image.

### Pages 7–9: credit, overview and finite paths

The credit table and literature paragraph distinguish existing identities from the qualifications proved in this paper. External verification reports are attributed as reports and are not substituted for a formal verification of the present argument. The overview explains why determinant sign, kernel positivity, convergence and arithmetic identification are different questions.

The path proof connects the endpoint weights to the rank-one insertion before presenting the bound. The corrected negative logarithmic derivative is explicit. The field, cyclic-ring and k=1 examples have their own assumptions and numerical comparisons. The canonical-character example explains the positivity obstruction through opposite eigenvalues.

### Pages 10–12: signed forms, feature operators and period frames

The signed-Gram proof guides the reader from the determinant expansion to the balanced inertia, then to the positive orthogonal complement. The null and full-exterior-space qualifications are explicit. The two- and three-point counterexamples give exact quadratic forms, so the failure of kernel positivity does not depend on informal analogy.

The Berezin proof records the feature coordinates needed to identify the operator space while crediting the known positivity input. The branch, continuity, Bochner integral, finite approximation, Gram-minor factor and atomic specialization are explained. The frame proof distinguishes the determinant identity, trace-norm limit and fixed-dimension obstruction. The weighted spike is explicitly a logical counterexample about what integrated normalization implies, rather than a claim about a specified Bessel representation. The complete signed coefficient condition is stated instead of assigning positivity to each signed term.

### Pages 13–16: source hypotheses, common convolution and the boost

The source comparison spells out Std, Side, quotient measure, IsEll, formal degree and the two vector domains. The linked declaration locators distinguish existence results from consequences under granted identities. Neither pointwise boundedness nor existence for arbitrary representations is asserted.

The common-model proof explains why the mixed identity forces linearity of L2 classes, why the convolution becomes a rank-one projection, and why there are infinitely many orthogonal vectors. The kernel convergence proof separately treats almost-everywhere absolute summation, L2 convergence and equality with the operator limit. The recovered-atom numerical test makes the otherwise easy multiplicity mistake explicit. The prime model's wrong zero count is properly referred to the previously established result.

The boost proof carefully extends dense-domain decay only to vanishing, then to trace coefficients. It states why finite-dimensional invariant subspaces and compact commutants contradict that conclusion. The text explicitly avoids a right-translation operation on arbitrary ambient equivalence classes. The final matrix example explains the need for the full orthogonal-block hypothesis.

### Pages 17–19: all five ancillary propositions

The interlacing statement includes the empty case and the equality boundary. The ordered highest-weight proposition specifies factor order and the absence of a centrality assertion; its intended scalar-weight typing can be made more explicit as noted above. The finite exterior proposition separates finite polynomiality from analytic continuation. The Frobenius example computes both finite-field counts and explains why complex positivity does not follow from the finite-field absolute-value theorem. Geometric point count and scheme-theoretic length are explicitly separated. The final multiplication proposition states both the nonzero-integer and positive-dimensional boundary issues and supplies direct examples.

### Pages 19–22: remaining problem, disclosure and references

The closing mathematical section gives concrete missing data: common-space embeddings, weighted norm summability, and all coefficient identities. It does not infer the desired determinant from a single trace or from the external scalar endpoint. A realization obtained after inserting the zeros is explicitly distinguished from arithmetic recovery of the weights. The source timeline is left as an exact correspondence question, without unsupported identification of informal determinant names.

The methodology distinguishes statement-only reconstructions, subsequent source-aware reviews, external Lean checks and the absence of human verification. The public-domain statement and repository pointers are present. All printed reference entries were read. The pinned original source, descriptive titles, exact known-result locators, bounded verification scopes and attribution are consistent with the body. The bibliography extends to page 22; its visual layout is for the parent's separate page inspection.

## Boundaries of this review

This record does not claim full re-verification of the original Lean corpus or its import closure, execution of any external compilation, mathematical priority, final page inspection, publication gating, or central integration. It records the actual separate whole newcomer reading at the hashes above. Any later change is to be identified by a targeted event rather than retrospectively folded into this complete pass.
