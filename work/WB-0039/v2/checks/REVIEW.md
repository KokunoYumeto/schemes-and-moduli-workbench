# Review of hexagon:2611.01498v1

Reviewed on 2 December 2026 by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

## Decision

The posted text already credits Suzuki in the body and does not claim that a general positivity reformulation of RH is new. Its first sentence and several later statements nevertheless leave zeta positivity conditional after the theorem announced on 20 November 2026. Version 2 corrects that dated scope. It states the positive trace-class spectra, positive arithmetic Fourier measure, positive Li trace polynomials and the Dirichlet-family consequences unconditionally, with Alpöge's theorem as a known input. The arbitrary completed-family theorem retains its own zero-location condition. The paper does not assert simplicity, general Hecke GRH, general Artin GRH or automorphic GRH.

The seven diff hunks and all three recorded CHANGES reasons were reviewed. Those editorial changes and the known-source credits are accepted. The complete mathematical body, including both approximation obstructions and the archival boundary examples, was read. The new review is not based on the earlier final's short inventory alone.

## Source standing: verified publication versus supplied assertion

The November theorem is not accepted solely because the prompt says it is true. The primary author announcement and the independent MIT, Rubinstein and Lean community verification reports were opened. The exact declarations in the readable source were also read. `riemannHypothesis` is Mathlib's zeta statement. `LFunction_ne_zero_of_half_lt_re` ranges over every positive modulus and every Dirichlet character, excluding the principal pole at one. `LFunction_eq_zero_re` says that a zero in the open critical strip has real part one half. These include imprimitive characters. The primary reports state that the five declarations were matched against the challenge and checked by independent kernels with only the three standard foundational axioms. This review records verification of those statements and reports, not a local rerun of the enormous formal proof.

The supplied readable source is consistent with the publicly reported endpoints. The more restricted primitive-character use in this paper is therefore within the known theorem's scope. Neither the source statements nor the reports warrant extending the conclusion to a general completed entire function or to arbitrary automorphic, Hecke or Artin functions.

Suzuki (2023, Theorems 1.2, 1.6 and 1.7) gives the screw-function, boundedness and sign criteria identified by the posted text. Suzuki (2025, Theorem 1.1) supplies the Weil-form Hilbert-space comparison. Their kernels and normalizations are different from the stationary \((\gamma^2+1/4)^{-1}\) kernel here. The credit already present in the introduction and comparison table stays. Ramaré's corrected Lemma 2.1, pp. 1–2 of the corrigendum, supplies the explicit-formula signs; the paper correctly distinguishes it from the erroneous original Lemma 2.2. Voros (2006, equations (1)–(4) and (7)–(9)) supplies the paired product and Li-coefficient formulas. These known facts are not presented as discoveries of this review.

## Complete proof of the corrected unconditional assertions

The new known input puts every nontrivial zeta zero at \(1/2+i\gamma\), with real \(\gamma\). There is no zero at \(\gamma=0\), a separate classical fact: the alternating eta series at \(1/2\) is positive, while \(1-2^{1/2}<0\), so \(\zeta(1/2)=\eta(1/2)/(1-2^{1/2})<0\). Enumerate positive ordinates with multiplicities. The classical estimate \(N(T)=O(T\log T)\), applied on dyadic intervals, gives

\[
\sum_{\gamma>0}m_\gamma\gamma^{-2}<\infty.
\]

Consequently \(B=\operatorname{diag}(\gamma_j^{-2})\) is a positive, injective trace-class operator. Infinitely many eigenvalues tend to zero, so zero lies in its spectrum and it is not bounded below by a positive constant. The same holds for \(C=B(I+B/4)^{-1}\), whose eigenvalues are

\[
c_j=(\gamma_j^2+1/4)^{-1}\in(0,4).
\]

For every nonzero vector, the quadratic forms of both \(C\) and \(4I-C\) are strictly positive. This assertion does not mean that \(C\) has a positive uniform lower bound. The classical normalized genus-zero product gives exactly the two determinants already proved in the posted paper; changing the zero-location premise changes the positivity conclusion, not either normalization or the multiplicity convention.

The corrected explicit formula writes the arithmetic function as the Fourier transform of

\[
\mu_K=\sum_{\gamma>0}\frac{m_\gamma}{\gamma^2+1/4}
                   (\delta_\gamma+\delta_{-\gamma}).
\]

This sum is over distinct positive ordinates; each signed pair occurs once. The total mass is finite by reciprocal-square summability. Thus the Fourier series is absolutely and uniformly convergent. For any finite family of coefficients and times,

\[
\sum_{i,j}\overline c_i c_j k(t_j-t_i)
=\int\left|\sum_j c_j e^{i\gamma t_j}\right|^2d\mu_K(\gamma)\geq0.
\]

It follows that \(k\) is bounded and positive definite, unconditionally. Averaging at a frequency \(\lambda\) gives

\[
\frac1{2T}\int_{-T}^{T}k(t)e^{-i\lambda t}\,dt
=\int\frac{\sin(T(\gamma-\lambda))}{T(\gamma-\lambda)},d\mu_K(\gamma),
\]

with the integrand interpreted as one at \(\gamma=\lambda\). Its absolute value is at most one and it tends pointwise to the indicator of \(\{\lambda\}\). Dominated convergence therefore recovers exactly the atomic mass. Multiplication by \(\lambda^2+1/4\) recovers the positive integer multiplicity at a positive atom. Placing that number of coordinates at the atom gives the full-multiplicity operator with the required Fredholm determinant. A cyclic representation alone places one coordinate at each distinct signed atom and cannot determine multiplicity without this additional arithmetic mass calculation.

For the Li assertion, the known paired-zero formula gives \(\lambda_n=\operatorname{Tr}P_n(C)\), with \(P_n(x)=2-2T_n(1-x/2)\). Since \(P_n(0)=0\), this is a trace-class polynomial, not a difference of two undefined infinite traces. For \(0<c<4\), \(1-c/2\in(-1,1)\) and \(|T_n|\leq1\), so \(P_n(c)\geq0\). Moreover \(P_n'(0)=n^2>0\), and the infinitely many positive eigenvalues approaching zero give strictly positive terms. Thus \(\lambda_n>0\) without an RH hypothesis.

For a finite primitive Dirichlet family, the verified theorem puts every zero used by the paired product on the critical line. Its reciprocal \(\rho(1-\rho)\) is therefore positive and at most four after inversion; the central case, where it is four, is already handled by the central multiplicity halving in Theorem C. No such input is available for an arbitrary collection of completed functions, so the general statement remains exactly conditional on their zero locations.

These implications were sent as statements to a separate instance before their proofs were shown. That instance independently reconstructed the positive spectra and Fourier-mass argument and identified the separate \(\zeta(1/2)\ne0\) input and signed-indexing convention; both are explicit in the successor. The full targeted report is RC07 in `research/stage2/root_checks/TARGETED_CORRECTIONS.md`.

## Other checks and limits

The weighted-divisor criterion keeps both integer orders and the even central order. The noncentral local map has degree one at each point of a reflected pair; at the central point the quotient parameter is quadratic, hence the factor of two. A weighted resolvent trace divided by \(M\) is not an ordinary determinant with fractional multiplicities. The prime-weighted example has a different zero count, and positive approximation still requires both trace-norm convergence and identification of all determinant coefficients. Those construction questions remain meaningful after the zero theorem.

The fresh finite control uses an atom of mass \(8/5\), frequency one and multiplicity two. Splitting first gives two weights one and determinant \((1-w)^2\). Transforming the unsplit mass gives \(1-8w/3\), a different divisor. This is a deliberately algebraic control, not a claim that one is an actual zeta-zero ordinate. No numerical experiment on finitely many zeros is offered as verification of the known theorem.

next version in next_version/: version 2 states zeta and Dirichlet positivity unconditionally with dated exact scope, preserves Suzuki and the classical source credits, and makes the multiplicity and nonzero-central-value conventions explicit.
