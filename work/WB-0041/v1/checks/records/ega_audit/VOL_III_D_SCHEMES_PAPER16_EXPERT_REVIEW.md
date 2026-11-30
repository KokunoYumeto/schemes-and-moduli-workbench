# Paper XVI — complete expert review

## Identity, versions, and exposure

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The runtime does not expose an effort setting. This is a same-model, source-aware manuscript review, not a blind reconstruction, independent-model verification, human verification, or Lean compilation.

The complete expert reading began at **2026-11-30 02:59:23 UTC** and was complete by the authoritative clock observation **2026-11-30 03:05:18 UTC**. The reviewer read every line of the frozen 1,715-line TeX source and every line of the 118-line bibliography. Actual source-reading chunks were 1–210, 211–420, 421–630, 631–840, 841–1050, 1051–1260, 1261–1470, 1471–1590, and 1591–1715. An intervening truncated 1471–1715 output was not counted; its full content was reopened in the final two chunks.

| Input | SHA256 | Scope |
|---|---|---|
| Initial TeX | `15443853ae6ef2b1396d05d949859ee450cc3236181c19a78fcecd443b5731e3` | Whole source, 1–1715 |
| Bibliography | `e482afd4bcb40333a471261ed258c3082d526349f91cb2b0479c7ae529f8fbd5` | Whole file, 1–118 |
| Corrected TeX | `deb36167807f8d0e7443b0b4587813fdaebdf109d9cea32083d20dd286ea49a3` | Targeted complete diff from the initial source, inspected by 03:05:18 UTC |

The frozen inputs are in `work/paper16_ega_review_20261130T025923/`. The final corrected PDF was not used for this expert pass. It is reserved for a separate whole newcomer reading. No blind-worker original reconstruction, subsequent audit, or related proof record was opened. Prior source exposure is the separately sealed PAPER16 source audit, together with earlier completed papers and their source-aware reviews. No additional literature search was performed for this reading.

## Outcome

All six main statements A–F and all five ancillary numbered propositions pass this mathematical and source-scope review after the one proof-wording correction below. This means that the stated assertions and the proofs printed here were checked within their explicit hypotheses; it does not certify the full imported Lean development or assert the unresolved arithmetic determinant identification.

### Required correction and its confirmation

At initial lines 631–633, the proof said that differentiating the logarithm at zero gives the positive resolvent insertion. The derivative itself is negative. The theorem's displayed formula already had the correct minus sign, so this was a proof-sentence sign error and did not change the assertion. The corrected source reads: “Taking the negative logarithmic derivative at $u=0$ gives $a^*R_z a$”. The full source diff contains only this two-line replacement. It was actually inspected and passes at corrected TeX hash `deb36167807f8d0e7443b0b4587813fdaebdf109d9cea32083d20dd286ea49a3`.

## Full mathematical scope reviewed

### A. Weighted paths and Fourier matrices

The path moment and the closed-cycle trace are kept distinct. The rank-one determinant insertion recovers the open-path quantity with the necessary negative logarithmic derivative. The proof uses the convergent resolvent expansion only near the origin. The finite-field character orthogonality, operator norm, weighted estimate, and odd-length sharpness example hold with the stated nontrivial character and nonzero field parameter. The composite-ring calculation retains the gcd factor instead of importing a field orthogonality assertion. The zero-, one-, and higher-length conventions used in the examples were compared with the stated ranges. The q=3 spectral example explicitly fixes the canonical character, which is necessary for the displayed imaginary sign. The q=4 extension-field and composite-ring counts are distinguished.

### B. Signed Gram forms

The block determinant identity is valid even when the upper Gram block is singular, because it is derived as a polynomial determinant expansion. Balanced inertia is explicitly credited as part of the original source theorem rather than presented as a new extension. The negative-space injection argument gives the claimed signature under the nonsingularity assumption. The orthogonal residual vector, determinant quotient, and signs of the two-plane Gram norms are consistent. The exterior-power signature obstruction covers the indicated dimensions and the k=0 and k=1 boundaries. The two-point and three-point failures are valid restrictions of the proposed kernel, while the separate positive-trace coefficient argument uses a genuinely positive trace-class operator.

### C. Berezin kernel and finite-measure operators

The normalized kernel and parameter conversion to Neretin's notation are explicitly credited. The holomorphic feature coefficients have the correct factorial normalization, and tensoring with their conjugates gives the real positive kernel used here. Trace-norm continuity of the unit rank-one features and finite positive Radon measure give a Bochner trace-class integral. Compact approximation and finite-rank compression justify the determinant coefficients. The exterior-integral factor is 1/n!, Gram determinants are bounded by one, and dominated convergence applies. Atomic measures, repeated points, and the zero-measure boundary are covered without imposing a nonexistent density hypothesis.

### D. Period frames and limiting hypotheses

The rank-one period formula is applied on the explicitly common vector domain. Its exterior Gram expression and finite determinant expansion are correct, including zero vectors and zero weights. For positive partial sums, the displayed sum of weighted squared norms is exactly the trace bound and gives the necessary and sufficient trace-norm convergence condition. Fixed finite target dimension gives a polynomial degree obstruction; this does not preclude increasing-rank limits. Compatibility and a common Hilbert space are separate hypotheses rather than consequences of individual finite normalizations. The weighted-spike example has bounded integral norm and divergent evaluation at a chosen point. It is correctly stated as a logical diagnostic, not as a counterexample to a separately specified Bessel model. Signed source coefficients require the entire coefficient identity, not positivity of individual formal degrees.

### E. Common Bessel convolution model

The proof retains the full mixed norm, integral, smoothness/domain, and representation hypotheses. It does not infer them from Schur orthogonality alone. The common coefficient classes are well defined; their linearity follows from the mixed norm, and the convolution projections extend from the stated dense domain. The group and nonzero invariant measure argument proves infinite Hilbert dimension in the stated setting. The selected block is explicitly an H-orthogonal direct sum, which is needed for the subsequent boost. The Hilbert–Schmidt kernels are orthogonal in the product L2 space; absolute pointwise summation and Hilbert–Schmidt convergence justify the identification. Trace-class diagonal series use an actual l1 condition. The recovered zero weights are split into the required repeated atoms before applying the nonlinear eigenvalue conversion. The multiplicity-two numerical diagnostic distinguishes both incorrect unsplit alternatives. The prime-weighted construction remains a counterexample to inferring a determinant from a single logarithmic-derivative trace.

### F. Natural boost obstruction

The Euclidean norm of the boost is computed only under the full orthogonal-block hypothesis. Decay on the dense smooth domain, with constants depending on the pair of vectors, extends to coefficient vanishing for all Hilbert vectors; no uniform decay rate is falsely inferred. Finite-rank approximation then gives the C0 trace-coefficient conclusion. The no-eigenvector, no-finite-dimensional-invariant-subspace, compact-commutant, and bounded-intertwiner consequences follow from the printed decay argument. The right action is transferred only to the canonical coefficient image; no assertion is made about arbitrary ambient L2 null classes. The explicit nonorthogonal-block example correctly diagnoses the weaker hypothesis that would fail.

### Five ancillary propositions

1. **Interlacing indicator determinant.** The threshold-matrix argument gives the zero-or-one determinant with the stated cross-equality exclusion; k=0 is explicitly included.
2. **Ordered highest-weight determinant.** The determinant is an ordered noncommutative expression with central scalar parameter. The induction uses the stated annihilation and diagonal eigenvector conditions; it does not secretly require unprinted general linear commutator relations. The exact original declaration is credited with the narrower hypothesis comparison. The zero-size convention is consistent.
3. **Finite exterior formula and its limit.** The finite determinant identity is attributed to its classical lambda-ring/exterior-power source. The positive trace-norm limit is self-adjoint and positive by norm convergence; the analytic determinant conclusion is a separate previously proved input. Fixed-size polynomiality is not extrapolated to an unbounded-rank limit.
4. **Elliptic Frobenius obstruction.** The characteristic-three cubic is smooth on its affine chart and at infinity, and the cited plane-curve formula gives geometric connectedness and genus one. The explicit F3 and F9 counts are 4 and 16. They determine the Frobenius polynomial 1+3T2 and normalized spectrum i,−i. No nonzero scalar can turn both opposite eigenvalues into nonnegative real numbers. The extension-field point counts are all 1 modulo 3, so geometric 3-torsion is trivial; the known multiplication-kernel theorem gives scheme length nine. The [4] fixed scheme is precisely that kernel. Geometric cardinality and intersection multiplicity are not conflated.
5. **Multiplication boundary conventions.** On the positive-dimensional elliptic example, [0] is not finite. The dimension-zero abelian variety supplies the stated counterexample to an unqualified converse about etaleness of n-torsion. The corrected positive-dimensional/nonzero-integer conditions agree with the cited known statements. Negative multiplication follows by inversion.

## Exposition, credit, and limitations

The opening makes the volume placement, six main conclusions, and the remaining arithmetic identification explicit. The overview distinguishes finite algebra from analytic convergence. The final section states the exact outstanding determinant-coefficient identity and does not elevate a period model, source timeline, or verification report to that result. The historical source-identification paragraph preserves the unresolved correspondence of informal symbols with exact matrices and declarations.

All 118 bibliography lines were read. Their proper-name protection, original pinned commit, source-version qualification, publication information, and bounded verification notes were compared with the body and the pre-existing source audit. No own Lean run is claimed. Known results from Simon, Neretin, SGA6, and the Stacks Project are credited as inputs; their whole general proofs are not represented as new work. External certification reports are explicitly distinguished from the checks of this paper. The closing gives accurate same-model and no-human-verification disclosure and preserves blank authorship/CC0 intent.

This record is a completed expert reading. A subsequent newcomer reading, later targeted changes, root page inspection, publication gating, and central integration require separate records and are not asserted here.
