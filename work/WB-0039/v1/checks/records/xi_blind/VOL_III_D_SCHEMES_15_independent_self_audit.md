# Paper XV — Separate independent self-audit of A–G

## 0. Verdict and exact correction register

**Model:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime.  
**Date:** 30 November 2026, UTC.

The seven statement groups survive this audit under the hypotheses and quantifiers made explicit in the two preserved originals. No substantive counterexample to their intended mathematical conclusions was found. The audit records one local notation correction and one reference correction for A–E. F–G had already made two necessary scope clarifications before it was sealed.

| Item | Finding | Required treatment |
|---|---|---|
| A–E, sine expansion | With the volume's convention that the first inner-product argument is conjugate-linear, the coefficient is \(\langle\phi_j,f\rangle\), not \(\langle f,\phi_j\rangle\). | Correct the notation in later use. The displayed integral kernel and its complex-linear integral action are correct. Do not alter the original record. |
| A–E, genus-zero reference | The reference to the earlier Paper XIV analytic lemma must not be read as an application of a narrower final numbered lemma that requires a coefficient majorant. | Use the stronger normalized theorem of Simon (1977, Theorem 4.1, pp. 257–258), or the independent direct proof already included in F–G Section 2. |
| F, two-point form | The displayed formula involving \(X^{2\eta-1}\) and \(X^{\eta-1}\) requires real \(\eta\). | This was stated and corrected in the F–G original before preservation. For a complex coefficient use \(|a|^2\) and \(\Re a\). |
| G, denominator rule | The lcm of denominators is the least positive **integer** multiplier. | This was stated and corrected in the F–G original before preservation. It is not a statement about arbitrary positive real multipliers. |

The actual failure of the uncorrected inner-product expression is easy to isolate. For \(f=i\phi_1\), the integral operator gives \(i b_1\phi_1\). Under a conjugate-linear first argument, \(\langle f,\phi_1\rangle=-i\), so the incorrectly ordered coefficient would give \(-i b_1\phi_1\). Reversing the inner-product arguments repairs exactly that displayed identity; all bounds and the integral proof are unchanged.

The audit found no missing exponential factor in G, no incorrect central multiplicity, no hidden RH premise in the kernel or Landau arguments, and no use of PNT in the prime-family obstruction. Both original files remain unchanged.

## 1. Preserved records and audit scope

The A–E original is VOL_III_D_SCHEMES_15_original_reconstruction.md:

- Sealed UTC: 2026-11-30T00:37:28.523903Z.
- SHA-256: 1ac13c17e9c14f8f5f8d0fd9ebb2e386ad8ec9941232809a75a5a2ef33266c86.
- Mode 0444; 22,622 bytes; 447 lines.

The separate F–G original is VOL_III_D_SCHEMES_15_FG_original_reconstruction.md:

- Sealed UTC: 2026-11-30T00:56:15.534605Z.
- SHA-256: 510916abd70aa24090d2666a65a8d27c1ab9b2e4cb95aa3488a95c2508476727.
- Mode 0444; 37,521 bytes; 766 lines.

These were each reported to the parent immediately after sealing, before external Paper XV proof/source lookup. The F–G statement-only addition was not read until after A–E was sealed. The original packet and addendum have, respectively, SHA-256 a0276cb11697e12e93d664b44c7f361152872d9ee21bebaf1b7b750a2ec06898 and 9aa75b6eb8a1289700fb9b5d5f4936f56010f1d3d2c5cecef4d3b5732e52d0c4.

This audit re-read the A–E packet and the complete A–E original, revisited every F–G argument, and tested exact finite algebra. It is a separate record; neither original was edited to conceal a correction. No target Paper XV manuscript, TRACE_DET source body, research cache, other worker's proof, or source-auditor record was opened. The parent has described later non-main manuscript clauses, but those are outside the packet/addendum scope audited here.

Prior Paper XIV determinant theory and its separate post-preservation source exposure remain declared prior knowledge. The task was independent reconstruction from the Paper XV statements, not an assertion that the worker had never seen standard operator theory, complex analysis, or zeta-function mathematics.

## 2. The analytic factorization issue

The key analytic question was whether knowing the zeros and their reciprocal summability determines the entire functions in A and G without a residual exponential factor.

For A, evenness makes \(G(w)\) entire and normalized by \(G(0)=1\). The order-one bound on xi gives

\[
 \log M_G(R)=O_\delta(R^{(1+\delta)/2})
 \quad(0<\delta<1).
\]

Thus G has order at most one half and in particular minimal exponential type. The dyadic zero-count estimate gives absolute summability of the reciprocal zeros of G. These are exactly the hypotheses of the stronger normalized theorem, not a statement about a coefficient majorant.

For G, the same issue arises after reflection descent. An entire order-at-most-one function \(P(s)=P(1-s)\) has an entire descent \(Q(v)\), \(v=s(1-s)\), with order at most one half. A square-root choice is only used to estimate growth; evenness of the Taylor series proves global single-valuedness. Since \(Q(0)=1\), Jensen gives a zero-count bound \(O(R^p)\) for some \(p<1\), and hence reciprocal-zero summability. The normalized genus-zero theorem applies.

The F–G original proves the stronger theorem directly. I audited that proof rather than simply assuming its reference was correct:

1. Absolute reciprocal-zero summability makes the product P normally convergent and gives \(\log M_P(r)=o(r)\) by dominated convergence after division by r.
2. The zero-free quotient \(h=f/P\), normalized by \(h(0)=1\), has an entire logarithm L with L(0)=0.
3. Jensen gives \(m(r,1/P)\leq m(r,P)\), because the circle mean of \(\log|P|\) is nonnegative.
4. Thus \(m(r,h)=o(r)\). The harmonic function \(\Re L\) has mean zero, so its circle mean absolute value is \(2m(r,h)=o(r)\).
5. For \(L(z)=\sum_{n\geq1}c_nz^n\), the positive nth Fourier coefficient of \(\Re L(re^{i\theta})\) is \(c_nr^n/2\). Its absolute value is bounded by \(o(r)\), forcing every \(c_n=0\), including \(n=1\).

The argument handles exceptional radii through limiting or radii avoiding product zeros; circle logarithmic singularities are integrable. It also handles finite or empty zero sets. Thus the underlying mathematical step is valid independently of the correction to the cross-paper reference.

After both originals were sealed, the primary Simon PDF was read around Theorem 4.1, and its scope was verified: normalization at zero, minimal exponential type, and absolute reciprocal-zero summability give the exact product (Simon, 1977, pp. 257–258). The automatic search results and primary PDF also exposed surrounding proof text; that later exposure is recorded in Section 12 and the separate JSON log. It did not precede either original.

## 3. Audit of A: zero coordinates, kernel, and positivity

The coordinate change is

\[
 \gamma=-i(\rho-\tfrac12)
       =\Im\rho+i(\tfrac12-\Re\rho).
\]

The granted nonreality of rho ensures \(\Re\gamma\ne0\). Selecting the representative with positive real part therefore selects exactly one from every pair \(\{\gamma,-\gamma\}\), including multiplicity. The count of selected representatives up to real part T is N(T). The bounded imaginary part \(|\Im\gamma|<1/2\) is used only for estimates; it does not assume RH.

The reciprocal-square summability proof is valid on the full strip. In a dyadic block the contribution is at most \(2^{-2k}N(2^{k+1})=O(k2^{-k})\). There are only finitely many small zeros, since xi is entire on the compact rectangle including the strip boundary. The nonzero central value excludes gamma=0.

The map \(\gamma\mapsto\gamma^2\) is unramified at these zeros. A zero of multiplicity m at each of the two signs produces a zero of multiplicity m in G, not 2m. No other selected pair maps to the same square. This is the crucial multiplicity count for the determinant.

The sine-kernel proof is a genuine operator proof. The uniform majorant \(2\sum|b_j|\) makes the series continuous on the closed square. Since \(L^2(0,1)\subset L^1(0,1)\), absolute integrability allows termwise integration for every f in L^2. With the corrected convention,

\[
 \int_0^1K(x,y)f(y)\,dy
   =\sum_j b_j\langle\phi_j,f\rangle\phi_j(x).
\]

The bounded coefficient estimate makes this output series uniformly convergent in x as well. Re-enumeration changes the continuous kernel in general, but a unitary permutation preserves the operator's determinant and multiplicity data.

Diagonal positivity is equivalent to \(\gamma^{-2}>0\), hence to real nonzero gamma, hence to RH. The equivalence has not been used to assert that positivity is known. Under RH, each power trace is absolutely convergent and strictly positive.

For an arbitrary trace-class T with the same determinant, the nonzero eigenvalue multiset is the same with algebraic multiplicity. Compact polynomial spectral mapping and the declared trace theorem apply to \(T^n\). Nonnormality does not invalidate that conclusion. The nilpotent direct-sum example preserves determinant and every power trace while destroying selfadjointness, even when eigenvalues are repeated. It works on a countable Hilbert space and therefore already refutes a general positivity inference.

The arbitrary-Hilbert-space scope of the trace facts is legitimate. The nonzero singular values of a trace-class operator have countable support. The closed span of the associated left and right singular vectors is separable and reducing, and the operator is zero on its orthogonal complement. Thus using the separable trace theorem on that support does not insert an unmentioned separability hypothesis into A.

## 4. Audit of B: affine shifts do not repair reciprocal mass

The determinant equation at t=a forces \(\Xi(a)=c\ne0\), so the shift point cannot be a zero. For every nonzero eigenvalue lambda, the associated zero is \(a-1/\lambda\). Conversely the determinant zero theorem accounts for every zero and its algebraic multiplicity. Consequently the reciprocal distances from a would be absolutely summable.

For the selected zeros with positive real part at most R, the strip gives

\[
 |\gamma-a|\leq R+|a|+\tfrac12.
\]

There are exactly N(R) such zeros with multiplicity, so their reciprocal mass is at least \(N(R)/(R+|a|+1/2)\), which diverges like a positive multiple of log R. This argument covers every finite complex shift and does not depend on an enumeration, simplicity, or RH. A finite scalar change in the affine variable could be absorbed into T and would not remove the obstruction.

The proof only concerns the ordinary trace-class determinant. It does not exclude regularized determinants or silently use a result about them.

## 5. Audit of C: completion, resolvent, and Li signs

The value -4 is excluded from the spectrum of B because it would give a zero of xi at 0 or 1. Compactness and \(b_j\to0\) then make \(I+B/4\) boundedly invertible. Thus C is trace class without requiring RH or selfadjointness.

The three scalar identities tested in the exact script are

\[
 \gamma^2+\tfrac14=\rho(1-\rho),\quad
 C=B(I+B/4)^{-1},\quad
 B=C(I-C/4)^{-1}.
\]

In the zeta construction the last inverse is bounded even before RH: algebraically \(I-C/4=(I+B/4)^{-1}\). This must not be imported unchanged into the enlarged family G when a central zero is present; G correctly allows eigenvalue 4 and does not claim that inverse.

The variable is \(w=s(1-s)-1/4\). Evaluating the normalized determinant at s=0 fixes its value to one, and xi(0)=1/2 gives exactly \(2\xi(s)\). The logarithmic derivative has a minus sign in v and \(v'(s)=1-2s\), giving the displayed factor \(2s-1\). At the center no division by that factor occurs.

The Li calculation was checked both for one zero and for one reflection pair. A single logarithm contributes \(1-(\rho/(\rho-1))^n\). The complementary zero swaps that ratio with its reciprocal, so the pair gives \(2-q^n-q^{-n}\). Since \(q+q^{-1}=2-c\), this is precisely \(P_n(c)\). Pairing before summation is important: the absolute convergence is supplied by \(P_n(0)=0\) and trace-class summability of c, rather than an unjustified rearrangement of an unpaired reciprocal-zero sum.

Local logarithms near s=1 are legitimate because xi(1) is nonzero. Their constant changes disappear after the nth derivative of \(s^{n-1}\) times that constant. The locally uniform logarithm sum and Cauchy estimates justify every fixed derivative.

The operator \(\,2I-2T_n(I-C/2)\,\) is a single polynomial with zero constant term. No trace of an infinite-dimensional identity is taken separately. Under RH the spectrum of C lies in (0,4); \(P_n\) is nonnegative on [0,4], and \(P_n'(0)=n^2>0\). Infinitely many small positive c values make the trace strictly positive even if some individual terms vanish.

## 6. Audit of D and E: approximation and identification remain separate

Trace-norm convergence on one common Hilbert space implies operator-norm convergence, so the positive cone is closed and T is positive. The stated determinant estimate follows from the declared multilinear determinant coefficient bound by telescoping n slots and summing

\[
 \frac{\|S-T\|_1 M^{n-1}|w|^n}{(n-1)!},
 \qquad M=\max(\|S\|_1,\|T\|_1).
\]

This produces exactly \(|w|\|S-T\|_1e^{|w|M}\), with no extra unexplained constant. It yields locally uniform convergence to the determinant of T. It supplies no identification with G; that remains a separate premise.

For E, \(\Lambda(n)\leq\log n\) supplies absolute trace-norm convergence in Re(s)>1. Orthogonality makes the tail trace norm exactly the sum of absolute diagonal weights, including all zero weights. The trace is identified with \(-\zeta'/\zeta\) only by the explicitly granted series in its domain of absolute convergence. The determinant is the diagonal product. A nonseparable orthogonal complement merely carries the zero operator and changes nothing.

The zero count for G was rechecked without RH:

\[
 N(\sqrt{R-1/4})\leq Z_G(R)\leq N(\sqrt R),
 \qquad
 Z_G(R)\sim \frac1{4\pi}\sqrt R\log R.
\]

Both bounds count multiplicity. The stated N(T) error permits the stronger displayed expansion in the original, because the two height arguments differ by \(O(R^{-1/2})\).

For the prime family at s=2, any zero index satisfies \(n^2\leq R\Lambda(n)\leq R\log n\). If n>=R>=2, then \(n^2\geq Rn>R\log n\), a contradiction. Hence \(n<R\) and \(n\leq\sqrt{R\log R}\). Counting all integers, rather than only prime powers, gives the needed upper bound. Coincident factors are counted by their indices, exactly matching zero multiplicities.

A fixed nonzero rescaling changes R by a fixed factor. A zero-free entire multiplier changes no divisor. The two zero-count growth rates remain incompatible. Thus the positive approximation example has limiting determinant \(D_2\), and cannot furnish the missing identification with G through the permitted changes. Neither PNT nor RH was used.

## 7. Audit of F: the three equivalences and spectral recovery

The corrected smoothed formula is an explicit input, not a result derived from an uninspected archive. Its absolute local convergence and the separately proved global coefficient summability justify the kernel expansion. Reflection gives its signed-t version; conjugation gives reality. At X=1 the jump terms vanish, and the convergent harmonic identity yields \(k(0)=2+\gamma_E-\log(4\pi)\). The reflection-pair count gives \(k(0)=2\lambda_1\). The real part of every reciprocal \(\rho(1-\rho)\) is positive, so this constant is positive without RH.

Under RH the cosine expansion is uniformly absolutely convergent on the whole real line. Its spectral measure is therefore explicitly finite and positive. No invocation of an unspecified positivity theorem is needed. Positive definiteness implies boundedness by the two-point Gram determinant.

For boundedness implies RH, the important audit point is the analytic domain. The Laplace transform initially agrees with the pole series for Re(z)>1/2. The series is normally meromorphic on every compact set avoiding its discrete poles, since its tail denominators tend to infinity and the coefficients are absolutely summable. A distinct rho contributes a genuine nonzero residue at rho-1/2. If k is bounded, its actual transform is holomorphic on Re(z)>0. Meromorphic uniqueness rules out every pole there, and reflection then forces RH. No cancellation between conjugate or reflection partners occurs: they are at different pole locations.

The actual Fourier-mean limit follows from bounded sinc functions and dominated convergence against the finite measure. It exists for every real frequency, including frequencies absent from the support. Fourier uniqueness of finite measures supplies uniqueness; the short Gaussian-convolution proof in the original is sufficient. The integer multiplicities are then read from the explicit weights. The cosine counterexample demonstrates that integrality is not a generic positive-definiteness theorem.

The arithmetic mean formula was checked as an exact finite-cutoff equality, not just as an asymptotic change of variable. Evenness changes the two-sided average into \(T^{-1}\int_0^T\), and \(X=e^t\) contributes both \(X^{-1/2}\) from k and \(X^{-1}\) from dt. There is no missing factor of two.

## 8. Audit of F: cyclic space, full multiplicity, Weil form, and Landau

The cyclic Gram completion maps isometrically to the exponentials in \(L^2(\mu_K)\). Orthogonality to all exponentials defines a finite complex measure with zero Fourier transform, so their span is dense. The finite total mass is needed here to apply Cauchy-Schwarz. Multiplication by \(e^{ixt}\) is strongly continuous, and its generator has the maximal multiplication domain. Its atom dimensions are one, independent of atom weights.

Consequently the cyclic positive-frequency inverse square has one factor per distinct ordinate; the signed version has that reduced product squared. The full-multiplicity space is a separate orthogonal direct sum with recovered integer dimensions. The spectral gap from zero follows from discreteness and Xi(0) nonzero. It makes \(I-C_K/4\) boundedly invertible and validates the inverse-square formula. Trace class follows from the already proved reciprocal-square summability, and the trace/cosine and determinant identities follow by absolutely convergent diagonal summation.

Uniqueness is deliberately limited to the specified diagonal frequency fibers with specified dimensions. It is not a uniqueness assertion for arbitrary determinant realizations, which A's nilpotent example already refutes. The non-decay proof is unconditional: decay would imply boundedness and hence RH, while a nonzero atom would then contradict all Fourier means being zero.

The Mellin convention was checked directly on \(q_t\). The conjugated first argument gives a denominator \(1-\rho\), not \(1-\overline\rho\), after conjugation, and its exponent is \((1/2-\rho)u\). Multiplying by the second transform produces \(e^{(\rho-1/2)(v-u)}/[\rho(1-\rho)]\). Finite spans are controlled by the same absolute reciprocal denominator sum. This defines the stated particular form and avoids an unsupported historical identification.

For real eta the two cross terms give \(2a k(t)\); the diagonal terms give \(k(0)(1+a^2)\). At X=1 the vectors are zero and \(2q_0\), respectively, and the formula gives zero and \(4k(0)=8\lambda_1\). For complex a, the corrected expression has \(|a|^2\) and \(\Re a\).

The Landau argument was attacked at each continuation boundary:

- The tail-corrected function h is nonnegative and locally integrable; its possible jump at the cutoff is harmless.
- Its exponential bound gives a Laplace abscissa at most one, but the proof does not assume that the abscissa is finite before needing it.
- A hypothesized zero with real part beta>theta forces the abscissa to be at least beta; otherwise the actual transform would be holomorphic at a genuine pole. This also excludes abscissa minus infinity in that case.
- The compact-prefix correction is entire. The added exponential has its sole possible pole at theta. The b terms have poles at zero and negative even integers.
- The zero terms have genuine nonzero residues and no real pole, by the explicitly granted nonreality of xi zeros.
- In particular the apparent z=1 singularities in the arithmetic expression cancel. This is certified by the granted corrected explicit formula and its normally convergent transformed series, not silently assumed from a prime-number theorem.
- Therefore the continued transform is holomorphic near the finite real abscissa, which is greater than theta, contradicting the stated and proved Landau lemma.

The proof of that lemma itself is valid: choose a Taylor center just to the right of the alleged nonsingular abscissa, use the nonnegative moment derivatives, and apply monotone convergence to reach a real point to its left. This proves exactly the required Laplace statement. Both one-sided signs work independently.

## 9. Audit of G: symmetric descent and central ramification

The paired normalization \(H_i=F_iF_i^\vee/[F_i(0)F_i^\vee(0)]\) is symmetric and equals one at both endpoints. This uses both functional equations and their reciprocal constants. A finite product with positive integral exponents is entire and order at most one; no zero cancellation is possible because the weights are positive.

Its zero order is \(M S_\rho\). Reflection preserves that number. At the center, the two functions in each pair have the same order d_i, so

\[
 S_{1/2}=\sum_i\alpha_i d_i,\qquad
 M S_{1/2}/2=\sum_i b_i d_i\in\mathbb Z_{\geq0}.
\]

The central integrality is therefore automatic for the chosen M even if \(S_{1/2}\) is not an even integer.

At a noncentral zero the map \(s\mapsto v\) is unramified, so its v-divisor multiplicity is \(M S_\rho\) for the unordered pair, without doubling. At the center \(v-1/4=-(s-1/2)^2\), so the v-divisor multiplicity is half the s-divisor multiplicity. This accounts for eigenvalue 4.

The order-reduction proof in Section 2 of this audit supplies the exact product Q_M, with no residual exponential. Its reciprocal-zero sum proves trace class of the diagonal C_M. This does not rely on an unsupported inference that every entire function with the same divisor has the same determinant.

At the central point put z=s-1/2. A central eigenvalue contributes \(1/z^2\) to the resolvent trace; m copies contribute \(m/z^2\). The prefactor is \(2z/M\), giving residue \(2m/M=S_{1/2}\). Thus the displayed meromorphic identity remains correct at a central zero without dividing by a vanishing factor. If there is no central zero, the trace is regular there and the prefactor correctly makes L vanish.

## 10. Audit of G: positivity, sufficiency, denominators, and scaling

For rho=beta+i tau,

\[
 \rho(1-\rho)=\beta(1-\beta)+\tau^2+i\tau(1-2\beta).
\]

A reciprocal in (0,4] forces this number real and at least 1/4. If tau is nonzero, beta=1/2. If tau=0, the strip gives \(\beta(1-\beta)\leq1/4\), with equality only at the center. This proves the converse positivity-with-upper-bound implication. Positive weights ensure that every family zero is visible in the operator divisor.

Positivity alone permits a real off-center zero, whose reciprocal is greater than 4. The explicit r=1/3 paired linear factors give eigenvalue 9/2. The original correctly avoids using that example to assume the independent zeta summand is positive: global positivity would still require RH for that summand.

The sufficiency of the ordinary determinant criterion is particularly important. One must not take a formal Mth root of P_M and declare it an ordinary determinant. Instead, when each noncentral S_rho and the central half-order are integral, construct a diagonal T with exactly those reduced multiplicities. Its absolute eigenvalue sum is \(1/M\) of that for C_M, so it is trace class. Its product D satisfies \(D^M=Q_M\) exactly, including at the central zero. Differentiation gives the required L. This establishes existence without a branch choice or an unproved cancellation of an entire term.

Necessity follows from zero orders of any entire ordinary determinant, regardless of normality. At noncentral points the residue is an integral order. At the center the pullback doubles the order. A zero in v cannot be hidden by the prefactor \(2s-1\): it still gives a simple logarithmic-derivative pole of twice its order. The equivalent identity \((D\circ v)^M=P_M\), normalized at s=0, is also valid by equality of logarithmic derivatives near zero and the identity theorem.

The central example \(H_i=1-4v\), alpha_i=1, has \(S_{1/2}=1\) and central half-order 1/2. It rules out an ordinary D, although that S itself is an integer. With M=2 the single central eigenvalue 4 is valid. The r=1/3 example separately exhibits the noncentral denominator 1/2. These are permitted analytic families with endpoint nonvanishing, not hypothetical violations of the hypotheses.

The denominator lcm is finite because all relevant rationals have denominators dividing a fixed integer clearing the finite list alpha_i/2. At the center the equal-order identity above is essential to that assertion. The least integer at the divisor level can be smaller than the integer clearing each individual product exponent. The original makes this distinction and gives a counterexample to reading “least positive” as unrestricted real.

Inverse-closedness is made analytic: an involution on the indices must identify \(F_i^\vee\) with a scalar multiple of the dual-index function, and weights must be invariant. Reindexing then removes the factor one half. Merely putting an involution on an unrelated index set would not suffice.

Finally the two resolvent series have coefficients \(\operatorname{Tr}C^{n+1}/M\) and \(\operatorname{Tr}C^{n+1}/M^{n+1}\), respectively. Their linear coefficients differ because \(\operatorname{Tr}C^2>0\) for positive nonzero C. The substitution v=s(1-s) is locally invertible near s=0 and the factor 2s-1 is nonzero there, so neither operation can hide the difference. Reduction of multiplicities and scaling of eigenvalues are different operations.

## 11. Exact calculation record and its limits

The separate program VOL_III_D_SCHEMES_15_exact_checks.py was run with Python 3.12.14 and SymPy 1.14.0. Its successful run completed at 2026-11-30T01:00:28.126051Z.

There are **66 checks: 60 mathematical/sign/coefficient checks and 6 preservation checks**. All passed. This is one successful exact-check run, not 66 independent proof audits and not several independent runs.

The exact mathematical checks cover:

- Quadratic zero coordinates, completion factors, inverse completion, logarithmic-derivative sign, and both endpoints.
- Nilpotent determinant, traces of its powers, nonselfadjointness, and its direct sum with a repeated-eigenvalue model.
- Paired Li derivatives for n=1 through 6, single-zero signs for n=1 through 4, slopes at zero, and the first three Chebyshev polynomials.
- A rational model with positive frequencies 2,2,3, including completed normalization, Li traces, recovered multiplicities, reduced cyclic product, and signed cyclic square.
- The generic positive-definite cosine example with nonintegral recovered number 5/8.
- Weil conjugation and the difference variable, complex and real coefficients, endpoint signs, and the arithmetic-mean Jacobian.
- The finite harmonic identity at X=1 and the exact transformed prime summand.
- Noncentral and central normalized factors, ramification, resolvent poles and residues, critical and off-center eigenvalues.
- Rational exponent clearing, exact denominator lcm/minimality in a finite rational model, central odd-residue obstruction, inverse-closed simplification, finite-family sufficiency, and the failed scaling of C.

The preservation checks are: both original digests before, both read-only modes, and both digests after. The final manifest independently records the preserved files and supporting artifact hashes.

An initial program attempt stopped at parsing because of an unmatched closing parenthesis. That unsealed program text was corrected, and then the checks ran successfully. No mathematical check failed; no partially passing computation was misreported as a successful run. The result JSON preserves the input descriptions and exact evidence for every check.

These finite checks do not prove normal convergence, spectral completeness, Landau's theorem, trace-class summability, or RH. Those are addressed by the analytic arguments audited above. No numerical zeta-zero calculation was used as evidence for RH.

## 12. Complete exposure statement

The separate machine-readable log is VOL_III_D_SCHEMES_15_post_seal_source_exposure.json. Seven per-call metadata files preserve request contents, returned source identifiers, displayed-line ranges, text digests, raw-return digests, and exact lookup start times. Long source extracts are retained only as transient working records outside the deliverables, rather than redistributed as the audit's prose.

All Paper XV web activity occurred **after both original seals**, from 01:01:00 UTC through 01:02:43 UTC on 30 November 2026. It comprised seven web tool calls: two searches returning nine result entries, and six retrieval commands. The latter include open/find operations on the author bibliography, a failed publisher fetch, open/find operations on the primary PDF, and one screenshot request.

The two successfully opened documents were Barry Simon's Caltech bibliography and the author-hosted 1977 PDF. The publisher page returned 403. The screenshot request returned only an ImageDisplayed text marker, with no image content block or viewable raster supplied to this worker; no separate visual-page verification is claimed.

The initial search returned six entries: the author bibliography, publisher metadata/abstract, a Scribd transcription, an OpenAIRE bibliographic record, a Read the Docs bibliography entry, and an AMS endmatter bibliography. The second search returned three bibliography entries, including the www alias and a Caltech bibliography PDF. These are nine returned results, not nine unique substantive papers.

The automatically exposed Scribd transcription included Simon theorem/proof material through Section 4. It was not opened separately and was not used as the final supporting authority. The primary PDF later returned lines 0–317 and 345–352, 354–669, including Theorem 4.1 and its proof as well as surrounding determinant material. This is substantive post-seal standard-proof exposure, not merely a bibliographic lookup, and it is expressly disclosed. No such material was inserted into either original.

The parent also supplied, after sealing, the two convention/reference corrections, the direct primary Simon URL, and status descriptions of manuscript additions and source-audit findings. The exposure log records those messages in chronological relation to the web calls. Receipt timestamps for messages were not independently exposed, so no invented exact times are supplied.

After the complete audit text was written but before sealing, the parent reported a full 766-line reading of F–G with no substantive defect found and a clean 19-page draft build. This status-only verdict arrived after the mathematical audit conclusions were written; it is logged separately. A checkpoint hold and its release were both received before further deliverable mutations.

No target Paper XV manuscript, TRACE_DET source, cache, other worker's proof, or source-auditor record was read during this audit. No claim about the later non-main manuscript clauses or all 58 source bodies is included. If such an inspection occurs later, it must be recorded as a separate dated exposure and review, not silently merged into this sealed audit.

## 13. Reference and provenance

Simon, B. (1977). Notes on infinite determinants of Hilbert space operators. *Advances in Mathematics, 24*(3), 244–273. https://doi.org/10.1016/0001-8708(77)90057-3

The primary author-hosted copy consulted after preservation is https://math.caltech.edu/SimonPapers/74.pdf. The specific factorization reference is Theorem 4.1 on pp. 257–258. Its normalization and growth hypotheses are distinct from a coefficient-majorant hypothesis. The same paper's neighboring determinant results are consistent with the declared ordinary determinant background, while the arbitrary-Hilbert-space extension used here is supplied by the separable reducing-support argument, not attributed to an unstated broader scope in the source.

The classical xi and corrected smoothed-formula inputs are those explicitly granted in the hashed statement packet and addendum. This audit does not represent their historical bibliography or the 58-body source audit as having been independently reconstructed here. The parent is separately auditing those sources. No recent RH claim or character-theoretic result was used.

## 14. Final audit disposition

The original A–E and F–G reconstructions remain immutable. The sine inner-product ordering must be corrected when presenting the kernel action under the volume's convention, and the genus-zero step must use the stronger theorem or its direct proof. The real-eta and integer-multiplier restrictions were already explicit in the F–G original.

With these precise readings, the reconstruction proves the requested A–G statements and their boundaries from the declared inputs. It does not prove RH, identify the prime-weighted determinant with xi, turn cyclic weights into Hilbert-space multiplicities without the separate construction, or replace the central half-order condition by an ordinary integer-order condition. The exact checks and post-seal exposure records support this disposition and do not replace the proofs.

**End of the separate self-audit. No target-manuscript reading preceded this audit's preservation.**
