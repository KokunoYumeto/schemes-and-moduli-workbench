# Paper XVI — Separate post-preservation self-audit

## 0. Verdict, correction, and preserved original

**Model:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed.  
**Date:** 30 November 2026, UTC.

The reconstruction covers A–G and the pre-seal E1–E2 supplement. The audit confirms their mathematical conclusions with one necessary clarification of the boost hypothesis. The original has not been edited.

The explicit coordinate boost requires

\[
 H=\operatorname{diag}(1,-1)\oplus H_{\rm rest};
 \tag{0.1}
\]

its plane must be H-orthogonal to the entire coordinate complement. Merely specifying the restriction of H to two mutually orthogonal coordinate directions is insufficient. This point was supplied by the parent **after preservation**, then independently checked here by an exact counterexample. It is a genuine hypothesis clarification for F, and a repair to the noncompactness argument used in E. It is not being represented as a pre-seal discovery.

The original had already identified the other necessary numerical qualification: A's q=3 imaginary eigenvalue and cubic trace use the canonical additive character. The conjugate character gives their conjugated values.

The immutable original is VOL_III_D_SCHEMES_16_original_reconstruction.md:

- SHA-256: 80e5d15a230f93990e4a0600fed957a39214bee6b02cab0dbd92a1460ffff535.
- Sealed UTC: 2026-11-30T02:37:49.708707Z.
- Mode 0444; 51,712 bytes; 6,967 words; 894 lines.
- Seal JSON SHA-256: 9de1053f6755679b4ce91aeb1b93cdf99deffa433caeb8e9729cf30de7be8cf2.
- Pre-seal exposure record SHA-256: 09906acdf395b3b8c379c8cf001dd7d8de552c78a1f3462458ece11c5361a1a3.

All statements in the initial packet and its statement-only supplement were reconstructed before that seal. No target manuscript or source proof was read before preservation, and none was opened during this audit.

## 1. The precise boost counterexample and two repairs

Take r=0,k=2 and

\[
 H=\begin{pmatrix}1&0&1/2\\0&-1&0\\1/2&0&1\end{pmatrix}.
\]

Its eigenvalues are \(3/2,1/2,-1\), so its signature is (2,1). Its first two coordinate directions have restricted matrix diag(1,-1), and are orthogonal to one another. The plane is not orthogonal to the third coordinate.

At \(t=\log2\), the proposed coordinate boost is

\[
 g=\begin{pmatrix}5/4&3/4&0\\3/4&5/4&0\\0&0&1\end{pmatrix}.
\]

Exact multiplication gives

\[
 g^*Hg-H=
 \begin{pmatrix}0&0&1/8\\0&0&3/8\\1/8&3/8&0\end{pmatrix}\ne0.
 \tag{1.1}
\]

Thus this g is not in U(H); without (0.1), the expression sigma(g) in F need not even be defined. Under (0.1), the same boost preserves H, and its Euclidean norm is exactly \(e^{|t|}\). All the decay, trace, compact-commutant and intertwiner arguments in the original then work as written.

E's infinite-dimensionality conclusion does not require this coordinate strengthening. For any nondegenerate indefinite H, Sylvester congruence supplies \(H=S^*JS\), with J diagonal of the prescribed signs. If \(b_t\) is a standard J-boost, then \(S^{-1}b_tS\) belongs to U(H), and

\[
 \|S^{-1}b_tS\|_{\rm op}
 \geq \frac{e^{|t|}}{\|S\|_{\rm op}\|S^{-1}\|_{\rm op}}.
\]

Therefore U(H) is noncompact under the original signature hypothesis alone. This replaces the insufficiently specified boost used in original Section 12; the rest of E's proof is unchanged. Alternatively, F could be formulated with these conjugated boosts and a constant in its exponential estimate. The parent's chosen repair is the exact direct sum (0.1).

The exact-check program verifies both the counterexample and an explicit congruence repair using

\[
 S=\begin{pmatrix}1&0&1/2\\0&1&0\\0&0&\sqrt3/2\end{pmatrix},
 \qquad S^*\operatorname{diag}(1,-1,1)S=H.
\]

## 2. Audit of A: path endpoints, norms, and sharpness

The open-path identity has the correct endpoints. Each endpoint combines one component of a with one square root from A, and each internal vertex combines two adjacent square roots. This produces exactly one factor t at every vertex. At k=1 it gives M. In contrast a trace closes the final edge, including the loop term at k=1 and the doubled edge at k=2.

The generating function is a rank-one derivative of the two-variable determinant. The minus sign comes from differentiating \(-uP\); the remaining resolvent expands in powers \(A^{k-1}\). It is not an assertion that open-path sums are ordinary cycle traces.

For the field estimate, \(K_hK_h^*=qI\) is valid for every nonzero h and every nontrivial additive character, including nonprime fields. The important sharpened step is to combine endpoint weights into the vector t before estimating. That gives \(\|t\|_2^2\) and exactly k-2 factors of \(\|t\|_\infty\). The t=0,k=2 convention is explicitly accounted for.

For odd k with constant weights, eliminating alternate vertices yields \(S_k(h)=q^{(k+1)/2}\) for every h nonzero. The contributions have the same sign, so the constant is attained after summing them. The composite-ring replacement follows from the exact squared singular value \(q\gcd(h,q)\), not from incorrectly applying the field Fourier norm. The q=4,k=3 count is \(N_3=32,R_3=64\), exceeding the prime-form bound 48.

The positive-weight k=1 counterexample has all quantities defined and gives 3/2 against 5/4. The canonical q=3 spectrum and both trace signs are checked exactly. The second additive character conjugates the imaginary eigenvalue and cubic trace; none of the nonpositivity conclusions changes.

The no-positive-scalar conclusion uses the nonzero opposite eigenvalues and does not presume that an arbitrary scalar multiple is Hermitian. Nor is it a claim that no alternative infinite model could exist.

## 3. Audit of B: signs, charts, and kernel failures

The determinant identity is valid without inverting C. Its constant term is \((-1)^q|\det Z|^2\), its two single-diagonal coefficients vanish by the rectangular off-diagonal kernel, and its mixed coefficient is \((-1)^rTT'|\det C|^2\). This proves the stated sign and includes r=0.

For nonsingular M, the negative index is at most q by ambient signature. Splitting off negative z leaves an r-dimensional isotropic subspace in its orthogonal complement, forcing at least r further negative directions. Thus the signature is exactly (q,q). The singular case follows from the determinant identity, and k=0 follows also from the ambient dimension being too small.

On the invertible-C chart, the two corrected vectors really lie in \(U^\perp\), retain norms -T and -T', and have pairing s. With the conjugate-linear-first convention, the coefficient in p is s/T, not its conjugate. The expansion gives
\(h(p,p)=|s|^2/T-T'\), and the Schur complement supplies the claimed norm formula. The positive space has dimension k because a negative vector is removed from signature (k,1).

The exterior-form assertions are distinct from positivity on the entire ambient exterior power. For k>=2, elementary wedges with q and q-1 negative directions give opposite signs after the prescribed sign change. A nonzero isotropic wedge line cannot have a positive metric. No positive ambient metric is inferred from one positive determinant line.

The raw-kernel counterexamples are admissible negative unit vectors. Their two-point matrix has value -6 on (1,-1); the three-point zero-sum test gives +72, contradicting conditional negative semidefiniteness. The same restrictions defeat the scale-invariant kernel. Pointwise limits cannot repair these failures because every fixed finite positive-semidefinite Gram cone is closed.

The group function has value zero at the identity but a positive boost value. This alone rules out positive type and every positive trace-class coefficient realization. These are exact direct-scalar failures.

## 4. Audit of C: feature continuity and the measure determinant

The projective quotient is well-defined because every negative line has a ball representative and \(|\langle x,y\rangle|<1\). Its invariance and diagonal normalization do not require choosing a measurable projective section.

The multi-index feature expansion uses positive coefficients \((a)_{|\alpha|}/\alpha!\) for every real a>0. Taking the tensor product with its conjugate produces the absolute-square kernel. The displayed feature vector has unit norm, and continuity follows in Hilbert norm from its inner-product formula. The Hilbert space is explicitly separable.

For finite positive nu, the rank-one map has trace norm one and is continuous in trace norm. The simple-feature construction approximates it by finite positive sums in the same Hilbert space, preserving the total mass. No arbitrary movement between finite spaces is used.

The determinant formula is not obtained by a formal infinite exterior expansion alone. For each simple feature function the formula is finite. Repeated cell labels have zero Gram determinant and distinct labels account for the factor n!. The Gram/Hadamard bound gives the common exponential majorant. Dominated convergence passes each integral coefficient to the limit, uniform convergence passes the series, and trace-norm determinant continuity identifies the limiting left side. Zero mass, zero weights, repeated points and rank deficiency are all retained.

This positive construction supplies its own determinant, with no premise identifying it as G. The audit makes no historical-priority claim about this known ball-kernel type; source credit remains a separate task.

## 5. Audit of D: common-space convergence and the exact missing identity

The finite period identity is a direct rank-one frame identity on the declared vector domains. The square root of \(t_jd_j\) is real and nonnegative. Its finite determinant equals the Gram determinant by Sylvester's identity, and each principal Gram minor is a squared wedge norm.

The countable criterion is exact: positive partial sums have trace equal to their scalar norm-square sum. Bounded traces give absolute \(S_1\) summability; trace-norm convergence gives bounded traces; and the positive tail has trace norm equal to its trace. Thus the displayed necessary-and-sufficient condition and exact tail contain no missing Bessel estimate.

A fixed finite dimension remains a fixed degree under local uniform convergence, by Cauchy derivatives. The constant term remains one, so the identically zero polynomial is not an exception. A fixed finite cutoff bound cannot tend to infinity. Changing parameters provides no compatible embeddings by itself.

The continuous compactly supported spikes really have unit L2 norm and values growing like the square root of their scale. Their summably weighted point values can still diverge. This is explicitly a logical counterexample to an inference from an integrated norm identity, not an assertion about the source's particular coefficient functions.

For signed periods the necessary comparison is coefficient-level, with the degree sign \((-w)^m\) and constant normalization fixed. Positivity of d_I alone does not provide that comparison, even if the two kappa factors coincide. The audit does not impose termwise equality as a necessary condition when aggregate coefficient equality might suffice; it identifies the latter exact identity and treats the former only as a stronger sufficient possibility.

## 6. Audit of E: analytic inputs, infinite dimension, and the actual kernel

The norm identity forces the map into L2 classes to be linear, even though point evaluation l was not presumed linear or bounded. This is a consequence of expanding the norm of a linearity defect with the supplied mixed inner products. Irreducibility makes the algebraic orbit span dense. Completion then gives the closed isometric image.

The projection formula is a separate analytic input. Its normalization is correct: eta equals square-root(d) times f, so eta eta* gives the factor d in the source formula. The formula descends through zero-norm classes and has a unique bounded extension from the dense function-domain classes. Schur orthogonality is not being used to manufacture either of these source identities.

With E's noncompactness proof repaired as in Section 1, the infinite-dimensionality argument is valid. A nonzero finite left-invariant Borel measure on a noncompact second-countable group is impossible by countable translates of an open neighborhood and infinitely many disjoint translates. No extra Haar regularity is needed. In finite representation dimension N, Schur orthogonality would give total measure N/d, the required contradiction.

A countable orthonormal system in D is legitimate; indeed cyclicity and strong continuity on this second-countable group make the representation separable, and Gram-Schmidt can provide a complete basis inside D. Every projection then uses the same analytic model. Orthogonality gives exact trace norms, tails, traces, determinant products and positivity tests. Finite linear combinations remain actual integrable source convolutions. No unproved pointwise infinite group-convolution formula is asserted.

The pointwise kernel argument is substantive. The control function

\[
 F_\beta(x)=\sum_j|\beta_j|\|\eta_j(x)\|^2
\]

is in L1. Weighted Cauchy-Schwarz proves absolute matrix-norm convergence outside a product null set and gives an integrable squared bound. For any L2 input f, the sum of the integrals of the absolute vector norms is finite at almost every x. This justifies termwise integration and gives the actual diagonal action, not only an abstract equality of operators.

The two measures are not confused: the source group convolution uses mu_G, while the feature integral kernel and norm identities use nu. Arbitrary point evaluations need not be bounded. The kernel is asserted almost everywhere and in product L2, not continuously or at every chosen point.

## 7. Audit of E1–E2 and F after the block repair

E1 divides each positive atom mass by its recovered positive integer multiplicity before applying the nonlinear transform. This gives \(c_\lambda=(\lambda^2+1/4)^{-1}\), then \(\beta_\lambda=\lambda^{-2}\). The positive frequency gap gives a uniform bound below the singular value four. Full-multiplicity summability gives the exact positive trace tail and determinant G. The isometry is a selected spectral embedding, not a canonical construction.

The atom diagnostic in the original is explicitly algebraic and does not assert an actual xi zero at lambda=1. It correctly shows why aggregating a repeated atom into one projection, even before a scalar transform, changes multiplicity and generally changes the weight. The RH-equivalent positivity premise has not been removed.

E2 uses the exact same projections and finite source convolutions. Absolute prime-weight summability in Re(s)>1 gives the exact tail and determinant, while the stated classical logarithmic-derivative series gives the trace. The zero-counting obstruction is invariant under this isometric transport. No source-specific convolution changes the prime product's divisor.

Under the full block assumption, F's boost norm is exactly \(e^{|t|}\). Dense-domain decay extends to every Hilbert vector by unitary norm bounds. Finite-rank approximation then makes every trace-class coefficient a uniform limit of functions vanishing at infinity. The same applies to the symmetric cosine trace.

An eigenvector would have a nondecaying coefficient. A finite-dimensional invariant space would have all unitary matrix entries tending to zero. A compact commuting operator would carry a weakly vanishing orbit to a norm-vanishing orbit of constant norm. Each contradiction is valid, including for nonnormal compact operators.

A bounded pure-point intertwiner vanishes on each eigenbasis vector and hence everywhere. The arithmetic-kernel non-decay and conditional pure-point models are exactly the permitted Paper XV inputs.

Right translation is the orbit identity for canonical functions \(f_u(x)=l(\sigma(x)u)\), u in D, followed by its bounded extension on the closed isometric image. It is not composition of arbitrary nu-equivalent representatives on all ambient L2. In particular it does not assume right quasi-invariance of nu or extend l pointwise to all of \(H_\sigma\).

## 8. Audit of G and the separately prompted elliptic calculation

For G1, suffix thresholds are nondecreasing. Distinct nonzero rows force exactly thresholds 0 through k-1, giving an upper-triangular matrix with determinant one. All other cases have a zero or repeated row. The strict interlacing criterion uses the stated exclusion of cross equalities; only the first k lambda entries enter.

For G2, the largest moved column in a nonidentity permutation is mapped to a smaller row. Every later factor is diagonal and acts by a scalar on v; the rightmost moved factor then annihilates v. No operator needs to be commuted. Thus no Lie commutator hypothesis is needed. The product order and centrality of the formal variable are essential. The usual unital-module convention is understood; the algebra unit acts as identity. The finite examples deliberately violate the usual Lie relations while retaining the value formula.

The finite exterior identity in G3 follows from principal minors even for nonnormal matrices. Its analytic continuation to growing trace-class approximants uses the prior determinant continuity bound.

The original G4 proof establishes smoothness globally, counts the four rational points, and then uses the explicitly granted elliptic Frobenius theorem. The opposite normalized eigenvalues exclude every nonzero positive scalar multiple on any complex realization.

After preservation the parent proposed additional F9 and torsion observations. They were not part of the original reconstruction and are kept separate here. In
\(\mathbb F_9=\mathbb F_3[i]\), \(i^2=-1\), writing x=a+bi gives

\[
 x^3-x=bi,\qquad (1-i)^2=i,\qquad(1+i)^2=-i.
\]

For b=0 there are three x values and one y each; for each of b=1,2 there are three x values and two y each. Thus there are 15 affine points and one point at infinity: \(\#E(\mathbb F_9)=16\). Exact enumeration independently confirms this.

Using the same known genus-one degree-two zeta theorem, the counts N1=4,N2=16 give
\(\alpha+\beta=0\) and \(\alpha^2+\beta^2=-6\), hence \(\alpha\beta=3\) and numerator \(1+3T^2\).

For every extension degree m, its point count is

\[
 N_m=3^m+1-(\alpha^m+\beta^m).
\]

The trace term is zero for odd m and \(2(-3)^{m/2}\) for even m. Thus \(N_m\equiv1\pmod3\) for every m>=1, not merely for the finitely many tested values. Every geometric torsion point is defined over a finite extension. A nonzero geometric point killed by 3 would have order 3 and force 3 to divide some N_m, a contradiction. Therefore \(E[3](\overline{\mathbb F}_3)=\{O\}\).

The further scheme-length statement uses the separate standard theorem that multiplication by 3 on an elliptic curve is finite flat of degree \(3^2=9\). Given that theorem, its kernel scheme has length nine despite having only one geometric point, and so it is nonreduced. The parent supplied Stacks tags 03V8 and 03RP(5) for these standard inputs. This worker did not open those tags or claim independent source verification of their text. The finite-field calculations and the all-degree group-theoretic implication above were independently checked after preservation.

## 9. Exact computations, failed harness attempt, and integrity

The completed exact-check run finished at **2026-11-30T02:52:50.920212Z**, with Python 3.12.14 and SymPy 1.14.0. It contains **101 checks: 98 mathematical checks and 3 preservation checks**, all passing.

The program and result file preserve every check's name, exact inputs and evidence. Covered cases include F3 and F4 Fourier identities, weighted paths, the composite q=4 count, sharp odd paths, rank-one determinant derivatives, exact Gram-signature congruences, singular-C and k=0 cases, raw-kernel failures, normalized finite kernels, atomic/frame determinants with repeated points and zero weights, spike norms, finite product-L2 kernels, arithmetic multiplicity splitting, the boost counterexample and repairs, threshold determinants, noncommutative ordered polynomials, finite exterior coefficients, and F3/F9 arithmetic.

The 98 small threshold matrices are one aggregate check; they are not 98 additional independent runs. The twelve finite extension-count congruences are likewise one finite aggregate check, with the all-degree proof supplied in Section 8. Infinite-dimensional convergence, representation-theoretic existence, and RH are not established by these computations.

There was one earlier aborted execution. SymPy supplied its own BooleanTrue to the threshold-matrix constructor, and direct conversion with int caused a TypeError. No mathematical assertion failed. Earlier assertions had run, but no completed result file was produced and the partial sequence is not counted as a completed run. The constructor was changed to convert through bool, and the one complete successful run followed. VOL_III_D_SCHEMES_16_check_harness_event.json records the error, exact source-line change and aborted-script digest.

The three preservation checks are the original hash before, its read-only mode, and its hash after. The final seal manifest also verifies the original seal JSON and pre-seal exposure record byte-identically.

## 10. Exposure and final disposition

No new Paper XVI web search or external document lookup was performed. No target manuscript, TRACE body, research cache, other worker proof, or source-auditor record was opened. The original and its own prior mathematical background remain the basis of the reconstruction.

The separate post-seal exposure JSON records three parent inputs: the necessary full-complement block clarification; the proposed F9/torsion calculations and named standard-source tags; and the parent's later full-reading verdict and completion request. The first two are substantive post-seal statement/source-aware exposure. They are not hidden in the claim of original independence.

The original remains unchanged. The later audit supplies the full-block hypothesis needed for the explicit boost and a general-H noncompactness repair for E. The canonical-character qualification was already in the original. All other requested statements, including both pre-seal supplements, survive the audit under the exact domains and convergence conditions stated.

This record does not claim to audit the archival source proofs, resolve historical labels, verify all source credits, or prove the existence of the analytic identities that E explicitly grants. It also does not infer a xi determinant from positivity alone. Those boundaries are part of the mathematical conclusion.

**End of the separate post-preservation self-audit.**
