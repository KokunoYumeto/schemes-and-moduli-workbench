# Paper XV: complete expert reading and targeted final confirmation

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed. This is a source-aware review by the same model, not a blind reconstruction, human review, or formal verification. No blind-worker proof or audit was opened. No manuscript or central table was edited by this reviewer.

## Versions, times, and actual coverage

The full expert pass began at the authoritative clock reading **2026-11-30 01:15:43 UTC**. The entire initial TeX was read in untruncated chunks **1–220, 221–440, 441–660, 661–880, 881–1100, 1101–1320, 1321–1394**, followed by all **150 bibliography lines**. This full reading was complete by **01:19:47 UTC**. Subsequent exact source comparisons and the separate newcomer pass are not retroactively counted as part of that first reading.

Initial TeX SHA256: `3c558e801db51a30a9e26a9de8997743f4ff8b99cbdf8fd17c45275596429e6b`.

Initial bibliography SHA256: `7d890a0fcb5986d89f20670c7778bce1602663c143b850462d2042274fcd1480`.

The reviewer then read **every changed hunk**, with surrounding statements/proofs, in the expanded 1428-line source. That targeted expert confirmation includes all added mathematical paragraphs, the accepted quantifier changes, and the final bibliography changes. It was complete by **01:28:46 UTC**.

Final confirmed TeX SHA256: `bd145bbe828fdf9faccca90e5213b43711088e4c4d96e8a5926c89638bd2aaa8`.

Final confirmed bibliography SHA256: `88fc34eae07b3c69165be4d2ac1d54a02df6ae6933fde7e53315cfbf74059847`.

The first whole pass and later targeted confirmation are distinct events. Together they cover every line of the final source, but this record does not claim a second whole expert pass over the expanded source.

## Outcome

**PASS after the recorded precision corrections.** No unresolved mathematical defect was found in the four main theorems or the twelve additional numbered units. The source attributions examined below agree with their stated scopes. In particular, no operator identification is inferred solely from the externally certified Lean theorem or from the positivity of scalar arithmetic weights.

## Main-theorem checks

### Theorem A: the two xi determinants

The zero count gives absolute summability of the reciprocal squared xi zeros, including repeated zeros. Squaring is unramified at each nonzero zero, so the multiplicity used for the determinant is correct. The normalized entire function has order at most one half; the known genus-zero theorem therefore applies with no exponential factor.

The inverse of `I+B/4` exists because zero entries would correspond to xi zeros at 0 or 1, and its diagonal entries tend to 1. The change of variable and quotient of determinants give exactly `2 xi(s)`, since the denominator evaluates at the nonzero xi value at 0. Differentiation gives the positive factor `2s-1` in the resolvent formula under the convention `det(I-vC)`.

Positivity and the `4I` upper bound were checked separately. For the xi function, nonreal zeros and reality of the reciprocal quadratic value force the critical line; for a general paired family, the upper bound is needed to exclude off-center real zeros. The theorem does not conflate injectivity with a positive lower operator bound: zero is a spectral limit point and no uniform positive lower bound exists.

The sine-kernel series is uniformly absolutely convergent, and the inner-product convention is consistent with the displayed integral operator. The nilpotent direct-sum example preserves all power traces and the determinant while destroying self-adjointness. No simplicity hypothesis is hidden in these arguments.

### Theorem B: arithmetic kernel, cyclic representation, and multiplicity

The signs and constants in the prime ramp were checked against the corrected Ramaré formula. The finite-prime ramp is continuous at an integer because the newly included summand vanishes there. Reciprocal-square summability yields absolute locally uniform convergence of the zero sum, including its value at `X=1`.

The one-sided Landau argument is valid for either sign. The Mellin transform has the stated double- and simple-pole cancellations at 1. Its nonreal zero poles are nonremovable; there are no real singularities beyond the claimed exponent. A compactly supported correction gives a nonnegative measurable function, satisfying the exact hypotheses of Pituk's quoted Pringsheim–Landau statement. A hypothetical zero to the right forces a finite convergence abscissa at which that continuation is holomorphic, which is the required contradiction.

Fourier averaging recovers atomic masses with the stated normalization. The uniqueness argument is valid without assuming that a second measure is atomic: the recovered atoms already exhaust its total mass. The cyclic Hilbert space has one dimension per distinct signed atom. Its ordinary inverse-square determinant therefore has reduced multiplicities; the signed model squares that reduced determinant. The full integer-multiplicity construction is a separate direct sum, and its eigenvalue counts give the original determinant. The weighted cyclic trace `D_K` correctly restores the arithmetic atomic masses without changing the ordinary dimension of an atom.

The lower bound on positive ordinates gives the bounded inverse in `B_K=C_K(I-C_K/4)^(-1)`. The unconditional nondecay argument is sound: decay would first imply boundedness and hence RH, after which a nonzero recovered Fourier coefficient contradicts decay. It does not assume RH in its premise.

### Theorem C: rational weights and central ramification

The paired product is reflection invariant because the root numbers multiply to 1. Its descent through `v=s(1-s)` is entire at the branch value and of order at most one half. Jensen's estimate with an exponent strictly between one half and one gives the needed reciprocal-zero summability without borrowing a zero-count asymptotic for the auxiliary functions.

At a noncentral zero the quadratic map is unramified; at `s=1/2`, it doubles local vanishing orders. Hence the central spectral multiplicity is `M S_(1/2)/2`. The displayed resolvent block has residue `2r/M` at the center and agrees with the required residue. The central odd-residue example is valid: integral residue in the s-plane alone is insufficient for an ordinary determinant in v.

Necessity of divisor integrality follows from logarithmic-derivative residues, including the doubled central residue. Additional determinant zeros are excluded because the quadratic map is surjective. Sufficiency is proved by the explicit diagonal product, whose Mth power is the previously normalized product. No unaccounted zero-free exponential factor remains. The least multiplier is a finite least common multiple because the finitely many rational weights provide a common denominator even though the divisor is infinite.

The positivity equivalence includes `F_0` as well as every `F_i` and dual. This is now explicit, including when I is empty. The optional denominator parameter is now explicitly an integer `d>=1`. The comparison of the first two resolvent coefficients correctly shows why division of the trace by M cannot be implemented by scaling a nonzero positive operator by M.

### Theorem D: the two determinant obstructions

In the linear variable, xi zeros force eigenvalues proportional to reciprocal shifted zeros. Dyadic shell lower bounds from the zero count contradict absolute eigenvalue summability. A fixed shift, nonnormal operators, and repeated zeros are all covered.

For the positive prime-weighted family, orthogonality makes the trace norm and determinant product exact. The bound `Lambda(n)<=log n` suffices. Its zero count is `O(sqrt(R log R))`, whereas the xi square-variable zero count has leading order `sqrt(R) log R/(4 pi)`. Fixed nonzero rescaling and a zero-free factor cannot remove that discrepancy. No prime number theorem is needed.

## Additional numbered units

| Unit | Specific check | Outcome |
|---|---|---|
| Proposition 3.1, Li trace polynomials | Paired roots give reciprocal q values and `q+q^(-1)=2-c`; the polynomial has zero constant term. Strict positivity follows from its positive derivative at zero and infinitely many small positive eigenvalues. | Pass; the Voros formula is credited as known. |
| Example 3.2, positive power traces | `diag(1,-1/2)` has all positive power traces and a negative spectral value; determinant zeros are 1 and -2. | Pass, including the later negative-log series. |
| Proposition 4.1, normalized explicit formula | Exact constants, evenness, realness, unconditional normal generator and bounded cosine; value at zero. | Pass, including added domain and bounds paragraphs. |
| Proposition 4.2, one-sided criterion | Mellin exchanges, Laurent cancellation, finite abscissa and exact nonnegative Laplace theorem. | Pass. |
| Proposition 4.3, cyclic/signed realizations | Atom weights versus ordinary eigenvalue multiplicity; constant-vector cyclic lines; even restriction applies to the inverse square, not the signed generator. | Pass. |
| Proposition 4.4, two-indicator Weil form | Mellin factors, conjugate-linear-first convention, denominator `rho(1-rho)`, amplitude and signs, Hilbert–Schmidt identity. | Pass, including added equivalent inequalities and endpoint values. |
| Corollary 5.1, inverse-closed family | Reindexing the dual half-sum; scalar factors drop from orders and logarithmic derivatives. | Pass. |
| Proposition 5.2, weighted scalar transform | Completion corrections, conjugation of ramps, division by `s(s-1)`, nonzero residue and positivity only at real poles. | Pass. |
| Proposition 6.1, positive approximation | Trace norm implies operator norm; positive cone is closed; mixed coefficient differentiation gives the stated constant without an unnecessary extra exponential factor. | Pass, using the identified known coefficient input. |
| Proposition 7.1, order | Both product-growth bounds, polynomial-exponential genus, and nonintegral/negative exponent exclusions. | Pass; scan 114's prior argument is explicitly credited. |
| Proposition 7.2, exterior norms | Singular-value products and the distinction between trace, Hilbert–Schmidt, and operator norms. | Pass; uncertain ink is not asserted to contain a particular subscript. |
| Proposition 7.3, supporting-function domain | Equality and attainment on U; the reciprocal-function example gives nonattainment of the infinite external supremum. | Pass. |

## Exact primitive-character normalization

The parity representative is now specified as `kappa in {0,1}`. For the theta series printed in the paper, Poisson summation gives

`theta_chi(t) = epsilon_chi t^(-kappa-1/2) theta_barchi(1/t)`.

Substitution in the integral from 0 to 1 gives precisely the second exponent `(1-s+kappa)/2`, with no missing conductor factor. The Mellin integral of the positive and negative integer terms has the factor 1/2 printed in both summands. Exponential theta decay gives the claimed `exp(O(r log(r+2)))` bound and hence order at most one. The dual root numbers are reciprocal. Completion values at 0 and 1 and the open-strip zero assertion are stated for primitive nonprincipal characters, which is the necessary scope.

The exact original Lean names `allChi`, `critAll`, `mellin_Gchi_of_ne_one`, `mellin_Gchi_modOne`, `Level.Nt`, `Level.wt`, `Level.Gm`, and `UpperTheory.Comparison_2.level_family` were checked against the pinned original source. The Unicode subscript in the actual namespace is recorded in the source cache. General `CharFamily` has not been incorrectly assigned the stronger inverse-closure or primitivity requirements. The residue argument supplies a nonzero scalar residue and only a restricted real positivity assertion; it does not manufacture a positive operator or an identity of unrelated historical determinants.

## Primary-source and cross-paper comparisons made during this review

- Ramaré corrigendum, complete corrected Lemma 2.1 and its proof on pp.1–2, from the cached original PDF extraction. The signs and the identity of the corrected original Lemma 2.2 agree.
- Voros original TeX, lines 1–210, including the entire introductory product and equations (1)–(9). The normalization is twice this paper's xi; the source's paired-zero and power-sum formulas match the cited application.
- Pituk original manuscript, complete Lemma 2.5 and preceding/following context at extracted lines 225–253. It requires nonnegative measurability and finite convergence abscissa, exactly as used.
- Suzuki screw-function original TeX, lines 90–150, 166–214, 252–284, 394–433. This includes the relevant function and increment-kernel definitions and complete statements of Theorems 1.1, 1.2, 1.6, 1.7. Suzuki Weil-space TeX, lines 190–254, includes the relevant model-space setup and complete Theorem 1.1. These were comparison-statement readings, not new full-proof audits.
- Titchmarsh cached second-edition extraction, lines 1145–1305 and 7440–7488, for the cited page/section locations and zero-count statement. Some interleaved OCR formulas are poor; no independent page-image check of this book is claimed in this review. The root's separate visual reading and the unambiguous Voros TeX supply the recorded full source gate.
- DLMF primary page §25.15, especially equations 25.15.5–25.15.6 and the stated zero/nonvanishing properties. The attempted alternate Kedlaya functional-equation URL was inaccessible; no reading of that failed page is claimed. Root's already recorded Kedlaya source opening is retained as the separate source event.
- Alpöge's original four-page announcement was reopened specifically at printed p.3, footnote 4; it supports the paper's bounded description of provisional chronological paraphrase. The current review does not convert that caveat into a criticism of the certified formal theorem.
- The complete supplied transcriptions of cote 1 scans 078, 081, 110 and 114 were read anew. No new original-image reading of those four scans is claimed. The final paper accurately calls its input the transcription of record and preserves uncertainty and absence of revision chronology.
- Paper XIV's actual source labels and generated references confirm Theorems A/C and Proposition 3.1 at the cited scopes. This was a cross-reference check, not a new complete reading of Paper XIV.

## Targeted additions and accepted corrections

Every changed source paragraph was read in full. The toy negative-log expansion has positive coefficients on `|w|<1` while retaining the negative determinant zero at -2. Its limitation concerning cohomological cancellation is correctly bounded. The new b bounds use positive decreasing summands; the RH square-root constant is `2 lambda_1` and is sharp at X=1. The maximal diagonal adjoint has the conjugate diagonal on the same weighted domain, so closedness and normality follow. Both Weil inequalities divide by a strictly positive real factor, and the endpoint vectors are `2q_0` and zero, giving `8 lambda_1` and zero.

All six reported precision/presentation matters are resolved: integer d; explicit inclusion of F0 in the family conclusion; restriction of positive recovered multiplicities to Gamma_K; parity kappa in {0,1}; the Simon correction's exact location in Paper XIV; and preservation of proper names in six bibliography title fields. No statement or proof was silently widened to a theorem about arbitrary Hecke or automorphic L-functions.

## Limits of the review

This review supplies mathematical reading and source comparisons. It is not an external independent-model replication, formal proof check, own Lean rerun, or verification of a complete massive external development. The source-aware exposure predates this task and is preserved in the sealed TRACE audit. Final page-image inspection belongs to root; the reviewer did not claim root's image-viewing events. The final mathematical and reference gate passes at the hashes above, subject only to any later changes being separately reviewed.
