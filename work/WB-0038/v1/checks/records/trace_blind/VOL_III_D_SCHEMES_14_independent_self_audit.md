# Paper XIV — separate post-preservation self-audit

**Model:** GPT-6 Astra (OpenAI). **Mode:** ChatGPT Pro. **Effort:** not exposed.  
**Audit date:** 30 November 2026 UTC.  
**Original:** VOL_III_D_SCHEMES_14_original_reconstruction.md.  
**Original SHA-256:** 92284e06b96a01eded4c9a431ac02279ed94c27fcff90487c4f3eda62c7757f2.  
**Original seal:** 2026-11-30T00:02:26.234755Z; mode 0444; 32,311 bytes; 617 lines.

## 1. Disposition and exact independence claim

I rechecked every argument and every stated boundary case after preserving the complete original. **No substantive mathematical correction is required.** The original remains unchanged. This audit expands delicate points, records finite exact checks, and discloses all later source exposure.

The original was reconstructed solely from the statement-only packet and the acknowledged statement-only addendum, using explicitly named standard facts. No Paper XIV external mathematical source or another worker's proof was opened before preservation.

This audit is source-assisted after preservation and must not be described as a second wholly blind proof. It consulted excerpts of Fack–Kosaki's paper for the standard semifinite framework and generalized singular values, an unhelpful Harvard course page, and Garrett's Jensen-formula note. Search results also exposed incidental statements and fragments from other sources; all twenty returned snippets are listed in the machine-readable exposure log. Standard-fact proofs were visible in the opened material. No target manuscript, sourcegeometry_H, priorresearchproofs, H/P14 audit, research_cache, or other worker's proof was opened.

During the audit the parent reported having read the sealed original and reported that source-aware reviewers found no gap. This was a received status verdict, not a supplied proof or argument. Its receipt is disclosed rather than omitted from the independence account. It did not require a change to any reconstruction or audit step.

The final mathematical disposition is:

- The spectral-log determinant is defined and multiplicative on every element of 1+J, including noninvertibles, for arbitrary faithful normal semifinite traces.
- The auxiliary normalized limits, logarithmic upper semicontinuity, and finite-trace all-elements specialization are valid.
- The three requested negative boundary conclusions have explicit witnesses, with the scalar-agreement scope of the total-extension contradiction stated precisely.
- The analytic product statement holds with the finite-order origin zero, finite or empty other zero sets, and the exact leading coefficient.
- Complex coefficient domination is stated in absolute value, with fixed dilation and finite exceptions allowed.
- The direct Hilbert proof treats nonnormal and nonseparable cases.
- The conditional proof uses the supplied foundations without importing the conclusion being deduced.

## 2. Spectral logarithms and the extended-value convention

### 2.1 A nonzero kernel

When C has a kernel, the expression \((-\log C)_+\) must be understood through increasing bounded spectral truncations. It need not be a densely defined self-adjoint operator on that kernel. The trace is the monotone limit of the traces of those nonnegative truncations. This is the packet's extended Borel/spectral interpretation, made explicit here.

The original's argument needs only this interpretation. Its positive logarithmic part has finite trace because \(\log^+x\leq(x-1)_+\). The negative trace can equal +∞, and then ell(C)=−∞. No difference of two infinite terms is formed. A nonzero kernel therefore gives determinant zero under a faithful trace, as it should.

This is a clarification of notation at zero, not a repair to the theorem or proof.

### 2.2 Membership in the trace ideal

For A=1+K, the identity
\[
A^*A-1=K^*+K+K^*K
\]
belongs to J by the ideal inequality. The identity
\[
|A|-1=(A^*A-1)(|A|+1)^{-1}
\]
then proves that |A|−1∈J. It does not invoke an unjustified global trace-norm Lipschitz theorem for absolute value.

The trace-ideal setup applies to arbitrary faithful normal semifinite traces. Fack and Kosaki (1986, §1 and Theorem 4.2) provide a primary reference for the general semifinite integration and norm-inequality framework; the audit found no extra separability or factor assumption in the cited setup. Their paper is used as a standard-fact check, not as a replacement for the original determinant proof.

### 2.3 Why normalization is indispensable

For τ(1)=∞, one cannot write the trace of
\(\log(C+\delta)-\log(1+\delta)1\) as the difference of two separately traced infinite terms. The original instead defines the single trace-class operator
\[
\log\frac{C+\delta}{1+\delta}
\]
through a trace-norm convergent difference-of-resolvents integral.

The integrable bound is
\[
\frac{\|C-1\|_1}{(\delta+s)(1+\delta+s)}.
\]
It controls both endpoints of the integral. For two positive perturbations C,D the resolvent identity yields the bound
\[
\|\log C_\delta-\log D_\delta\|_1
\leq\frac{\|C-D\|_1}{\delta}.
\]
No operator-norm bound on the varying C,D appears. This is the crucial uniformity required by the proposed topology.

The regularized positive and negative spectral parts increase separately as δ decreases. The positive trace stays finite; the negative trace is allowed to diverge. This validates the limit ellδ(C)→ell(C) even at −∞.

## 3. Upper semicontinuity, order, and the D₀ limit

### 3.1 The trace-norm versus operator-norm issue

The audit checked explicitly that the original never replaces trace-norm convergence by operator-norm convergence in the general semifinite setting. For example, in a diffuse finite algebra, \(C_n=1+n^2 1_{[0,n^{-3}]}\) satisfies \(\|C_n-1\|_1=1/n\), while ||C_n|| tends to infinity. Thus an argument requiring a common operator-norm bound would be invalid.

The original avoids that trap with two uniform scalar/resolvent facts:
\[
\ell(C)\leq\ell_\delta(C)+\delta\|C-1\|_1,\qquad
|\ell_\delta(C)-\ell_\delta(D)|\leq\delta^{-1}\|C-D\|_1.
\]
For C_j→C in trace norm, the norms ||C_j−1||₁ are bounded. Taking limsup first and then δ↓0 proves the claimed upper semicontinuity. If ell(C)=−∞, those upper bounds tend to −∞. The conclusion is therefore valid in the full extended-real sense.

The additional diffuse example above is an audit illustration of a forbidden inference, not an external input or a new assumption.

### 3.2 Monotonicity and concavity

Positive inverse order proves the logarithmic order inequality after normalized regularization. Because the regularized logarithms lie in J, their trace comparison is legitimate even when τ(1)=∞. The limit cannot create an ∞−∞ ambiguity because ell never has value +∞ on the domain.

For concavity, the variational formula for \(\langle X^{-1}v,v\rangle\) is a supremum of functions affine in X. It gives operator convexity of inverse, and the logarithmic resolvent integral gives operator concavity of log. No countable basis or finite-dimensional approximation is needed.

The original regularizes both C and D with the same δ. Their convex combination is exactly the normalized regularization of their convex combination. This permits tracing the operator inequality and taking the limit. The proof uses finite right-hand values when obtaining a meaningful lower bound; it does not subtract −∞ from −∞.

### 3.3 All cases of the proposed auxiliary limit

For
\[
E_\varepsilon=\frac{C+\varepsilon D_0}{1+\varepsilon},
\]
the trace-norm distance to C is \(\varepsilon\|D_0-C\|_1/(1+\varepsilon)\).

If ell(C)=−∞, upper semicontinuity alone implies ell(Eε)→−∞. If ell(C) is finite and ell(D₀)>−∞, concavity gives the finite lower bound
\[
\ell(E_\varepsilon)\geq
\frac{\ell(C)+\varepsilon\ell(D_0)}{1+\varepsilon},
\]
which tends to ell(C); upper semicontinuity supplies the matching upper limit. Thus all requested cases are covered, including infinite τ(1). The proof does not claim that D₀ is boundedly invertible merely because its logarithmic trace is finite.

## 4. Adjoint invariance and the invertible product law

### 4.1 The resolvent commutator

For H=A*A, H'=AA*, and R=(H+s)⁻¹, R'=(H'+s)⁻¹, the identity is
\[
[A^*,AR]=-s(R-R').
\]
Its sign was checked both algebraically and by exact nonnormal, rank-deficient matrix computations. Since A*−1∈J, the commutator equals [K*,AR] and has trace zero. The resolvent difference is in J, so this proves \(\tau(R-R')=0\).

The normalized log difference is a trace-norm integrable family of those differences. Hence its trace is zero and ell(H)=ell(H') on removing regularization. This proves adjoint invariance without an unproved assertion that the polar partial isometry extends to a suitable unitary. It also avoids requiring kernel and cokernel equivalence in a nonfactor.

The condition A−1∈J is used exactly where the commutator becomes trace class. The argument does not silently extend this conclusion to arbitrary elements of an infinite-trace algebra outside the specified domain.

### 4.2 Differentiation and its factor of two

For an invertible C¹ path in the sum norm, H(t)=A(t)*A(t) has a uniform positive lower bound on each compact interval. The difference-quotient resolvent identity and the bound \((m+s)^{-2}\|H'\|_1\) justify differentiating in L¹.

Cyclicity gives
\[
\frac d{dt}\tau(\log H)=\tau(H^{-1}H').
\]
The two terms after expansion of H' are conjugates:
\[
\tau(H^{-1}A^*A')=\tau(A^{-1}A'),\qquad
\tau(H^{-1}A'^*A)=\overline{\tau(A^{-1}A')}.
\]
Thus differentiation of the one-half logarithmic trace gives exactly
\(\operatorname{Re}\tau(A^{-1}A')\). No factor of two is missing.

### 4.3 Existence of the needed paths

For invertible A=UP, the original shows P−1, P⁻¹−1 and U−1 belong to J. The bounded functions log P and Arg U lie in J by explicit scalar bounds. The path \(e^{it\operatorname{Arg}U}e^{t\log P}\) is differentiable in the sum norm. Its argument is one fixed bounded Borel function of U; no analytic logarithm across a moving spectral branch is assumed.

This supplies the path directly rather than presuming a connectedness theorem for an abstract invertible group. Applying the derivative to A(t)B and using trace cyclicity proves the invertible product law. All similarities act on a trace-class term, which is where cyclicity is valid.

## 5. The all-elements step: no hidden invertibility or finite-trace assumption

The decisive approximation is \(H_\eta=H\vee\eta1\). For a fixed η₀<1 the projection \(e=1_{[0,\eta_0]}(H)\) has finite trace because
\[
(1-\eta_0)e\leq|H-1|.
\]
For η≤η₀,
\[
0\leq H_\eta-H\leq\eta e,\qquad
\|H_\eta-H\|_1\leq\eta\tau(e)\to0.
\]
This proves the approximation belongs to 1+J and converges there. It does not add a constant over an infinite-trace identity.

For any fixed B∈D, congruence preserves order and gives trace-norm convergence:
\[
B^*H_\eta B\downarrow B^*HB,\qquad
\|B^*(H_\eta-H)B\|_1\leq\|B\|^2\|H_\eta-H\|_1.
\]
Order gives ell(B*HB)≤ell(B*HηB), and upper semicontinuity gives the reverse limiting inequality. Therefore the logarithmic traces converge, including −∞.

The proof's two stages are essential and correctly ordered:

1. B is invertible. The floors are invertible too, so invertible multiplicativity gives the congruence identity; passing to the limit establishes the product law when one factor is invertible. Adjoint invariance supplies the other orientation.
2. B is arbitrary. Hη^(1/2) is still invertible, so the one-invertible-factor result applies. Passing to the same floor limit proves the full congruence identity and hence multiplicativity of arbitrary A,B.

If ell(B*B)=−∞, each floored congruence trace is −∞, and order already forces the limiting trace to be −∞. If that value is finite, the ordinary extended-real limit works. There is no occurrence of +∞ on this domain and therefore no undefined 0·∞ product.

For finite τ(1), J=M, so every A,B lies in 1+J. This verifies the all-elements finite-trace statement without assuming a factor. The proof uses local finite-trace spectral projections attached to H, not an exhaustion of M by a countable family. Thus neither σ-finiteness nor separability is concealed.

The normalized regularization limit and the spectral-floor limit are distinct valid tools. The proof does not substitute one for the other without checking its domain.

## 6. Boundary examples

The diffuse example has ell(C_n)=−1 and ||C_n−1||₁→0 while ell(1)=0. Every C_n is invertible and uniformly bounded above. Thus failure of ordinary continuity is not an artifact of unbounded operator norms or of a singular approximant. The variant ell(C_n)=−n verifies the possible downward divergence.

For A=diag(2,1,…) and B=diag(1/2,1,…), finite-rank removal gives μ_t(B)=1 for every finite t; μ_t(A) has its sole value 2 on an interval of length one. Endpoint conventions have measure zero and do not affect the integral. Thus the proposed functional takes values 2,1,1 on A,B,AB and fails multiplicativity even for invertibles in 1+J.

This does not conflict with general singular-value trace identities. Fack and Kosaki (1986, Corollary 2.8 and Remark 3.3) distinguish increasing functions vanishing at zero from broader Borel functions under a τ-compactness hypothesis. The logarithmic negative part and the non-τ-compact identity tail cannot simply be inserted into such formulas. The counterexample itself was already established before that post-seal source check.

For the total extended-valued proposal, the scalar contradiction is exact: preserving spectral-log values forces Δ(2I)=∞, Δ(I/2)=0, Δ(0)=0 and Δ(I)=1. The inverse pair requires 0·∞=1; multiplication by zero requires 0·∞=0. Any single-valued convention fails. The original correctly limits this conclusion to extensions preserving the defined scalar spectral-log values. An algebraic extension constrained only on 1+J would pose a different question. Restricting to the proven finite-valued domain 1+J is a valid precise repair.

## 7. The analytic theorem and complex coefficient domination

### 7.1 The quotient argument

The canonical product P has local uniform absolute convergence because reciprocal zeros are absolutely summable. The finite-prefix/small-tail estimate proves log M_P(r)=o(r), independently of any factorization theorem.

Dividing f by its exact leading term cz^m gives an entire minimal-type g with g(0)=1. The quotient h=g/P is entire, zero-free and normalized at zero. Choosing its entire logarithm L with L(0)=0 is legitimate on the simply connected plane.

The proof does not try to obtain a pointwise lower bound on P. Instead Jensen gives nonnegative circle mean log|P|. Hence
\[
m(r,1/P)\leq m(r,P),
\]
and therefore m(r,h)=o(r). The real part of L has mean zero, so its mean absolute value is 2m(r,h). Its kth Fourier coefficient is \(c_kr^k/2\), yielding
\[
|c_k|\leq4m(r,h)/r^k.
\]
Every nonconstant coefficient vanishes as r tends to infinity. In particular the linear coefficient vanishes; an unnoticed exponential factor cannot remain.

The relevant Jensen identity and harmonic-log fact were checked after preservation against Garrett (2019, Theorem 3.1 and §2). The quotient/Fourier deduction was already in the original and was not copied from that note.

Radii avoiding zeros exist arbitrarily far out because an entire nonzero function has finitely many zeros on each compact disk. Finite zero sets and an empty product are covered by the same argument. The leading constant is exactly f^(m)(0)/m!, so the addendum's origin zero is fully treated.

### 7.2 Complex phases and coefficient bounds

The original explicitly assumes
\[
|a_n|\leq C R^n|b_n|\quad(n\geq N)
\]
for one fixed C,R,N, where G has the stated absolutely convergent genus-zero form with no nonconstant exponential factor. This is unambiguous for complex coefficients.

The bound \(|b_{q+k}|\leq|c_G|e_k(|w_j|^{-1})\) follows by finite product expansion and uniform coefficient limits. Summing gives a nonnegative radial majorant. Fixed dilation and finitely many exceptional coefficients contribute only a rescaling and a polynomial, both harmless for minimal type. Cancellation among complex b_n is allowed; no positivity of those coefficients is silently presumed.

The same majorant would even prove entire convergence of a power series satisfying this bound. The original only states the needed entire-function version. No claim is made for an undefined ordering of complex coefficients or for a product multiplied by an uncontrolled exponential.

## 8. Hilbert-space reconstruction: absence of circularity

### 8.1 Arbitrary Hilbert spaces and nonnormality

The countable singular-value expansion gives a separable reducing subspace containing both left and right singular systems. T and T* map into it and vanish on its orthogonal complement. Trace, trace norm, exterior traces and nonzero spectral algebraic multiplicities are unchanged. Thus a nonseparable ambient space contributes only a zero summand.

This is distinct from assuming a complete eigenvector basis. A nonnormal operator need not have one, and the proof never uses one. Its finite-dimensional generalized eigenspaces enter only through compact Riesz projections.

### 8.2 Exterior coefficients and factorials

The exterior singular-value expansion gives the norm bound with elementary symmetric sums of **singular values**, not eigenvalues. Replacing these by eigenvalue symmetric sums at this stage would be circular; the original does not do so.

For rank-one inputs, the mixed determinant is divided by n! because the coefficient of t₁⋯t_n in a symmetric n-linear diagonal expansion is n! times the polarized value. The Gram determinant bound then gives exactly \((1/n!)\prod\|T_i\|_1\). Complex rank-one examples for n=2 and n=3 were checked exactly, including finite-difference polarization and the Gram bound.

Independence of a nuclear decomposition follows from finite-rank polarization and the continuous multilinear extension. On the diagonal, singular-value partial sums identify the extension with Tr(∧^nT). Mixed-rank vanishing follows from a linear dependence among too many range vectors in the exterior product.

The telescoping continuity bound has n terms; dividing n by n! gives 1/(n−1)!, as written. This yields locally uniform determinant convergence.

### 8.3 Complex multiplicativity and zero correspondence

In finite rank, a finite-dimensional space containing the ranges is invariant and captures every exterior trace. The finite-dimensional determinant product passes to arbitrary trace class using the quantitative continuity bound. The estimate ||V||≤||V||₁ is used here in the ordinary Hilbert-space trace ideal, where it is valid; it is not imported into the general semifinite argument.

For a Riesz projection P, neither orthogonality nor a similarity argument is required. P commutes with T, TP and T(I−P) are trace class, and their product is zero. Complex determinant multiplicativity factors F_T into the finite-dimensional generalized-eigenspace factor and a factor nonzero at the selected reciprocal eigenvalue. This proves the exact algebraic zero multiplicity.

Invertibility implies nonvanishing through the trace-class inverse perturbation and determinant multiplication. Compact spectral theory supplies the converse list of nonzero spectral obstructions. No trace-eigenvalue identity is used in this zero analysis.

### 8.4 Eigenvalue summability and the final product

For any finite group of nonzero eigenvalues, the sum of generalized eigenspaces is finite dimensional and invariant. Orthogonal compression to that space has trace norm at most ||T||₁. Schur triangularization and a diagonal phase unitary give the sum of absolute eigenvalues as the trace of a norm-preserving unitary multiple. This proves the bound by ||T||₁ using finite-dimensional traces only.

The independent singular-value majorant makes F_T minimal type. Its zero set and the absolute reciprocal sum now satisfy the analytic theorem. Product factorization follows, and absolute local convergence permits differentiation at zero. Only at this final step is Tr T identified with the sum of its eigenvalues. The proof covers no nonzero eigenvalues as well, producing F_T=1 and Tr T=0 for a trace-class quasinilpotent operator.

## 9. The separate conditional reconstruction

The conditional section does not reuse the direct proof's final identity or its singular-value coefficient majorant. From the stipulated n-linear estimate and mixed-rank vanishing, writing T=R+E with rank R=r gives
\[
|a_n(T)|\leq\sum_{k=0}^{\min(n,r)}
\frac{\|R\|_1^k\|E\|_1^{n-k}}{k!(n-k)!}.
\]
Summation yields exactly
\[
\left(\sum_{k=0}^r\frac{(s\|R\|_1)^k}{k!}\right)e^{s\|E\|_1}.
\]
The coefficient algebra was checked for ranks 0 through 3 to truncation degree 6. The general identity is proved by reindexing nonnegative series in the original.

For each desired ε, choose the remainder norm below ε/2 and absorb the fixed polynomial into a constant times e^(εs/2). The approximating rank may depend on ε; this is allowed by the definition of minimal exponential type. The result is stronger than one fixed exponential-type estimate.

The eigenvalue absolute-sum bound needs only the finite-dimensional invariant-space argument and standard trace-class compression inequality. The stipulated zero correspondence and the independently proved analytic theorem then finish the product and trace identities. The list of additional facts in the original is adequate and does not conceal Lidskii's theorem.

The logical implication is valid regardless of historical priority. It supplies no evidence that an earlier source contained all steps. That distinction remains explicit.

## 10. Exact computation record and its limits

The source is VOL_III_D_SCHEMES_14_exact_checks.py and the complete output is VOL_III_D_SCHEMES_14_exact_checks_results.json. The single run completed at **2026-11-30T00:08:08.367350Z**, using SymPy 1.14.0.

There are **44 checks: 41 mathematical checks and 3 integrity checks**, all passed.

| Mathematical family | Count |
|---|---:|
| Resolvent intertwining, commutator sign, and zero trace difference for three nonnormal matrices, including singular cases | 9 |
| Complex rank-one mixed coefficients, finite-difference polarization, and Gram bounds for n=2,3 | 6 |
| Mixed-rank vanishing and nonzero boundary coefficients for ranks 1,2 | 4 |
| Conditional majorant factorial identity for ranks 0,1,2,3 | 4 |
| Nonnormal Jordan product, trace coefficient, algebraic zero multiplicity, and nilpotent cases | 5 |
| Normalized-log identities and the scalar ratio used in upper semicontinuity | 4 |
| Diffuse continuity counterexample formulas and limits | 4 |
| Harmonic mean and the two Fourier half-factors | 3 |
| Finite origin-zero order and exact leading coefficient | 2 |

The integrity checks are original hash before the run, read-only mode, and original hash afterward. The sum of mathematical counts is 41, separate from those three integrity checks.

These are exact algebraic or symbolic calculations. They check signs, coefficients, factorials and explicit examples; they are not claimed to prove infinite-dimensional trace limits, upper semicontinuity, or growth estimates. Those statements rest on the audited proofs. No additional mathematical tests were run after all checks passed.

Supporting artifact SHA-256 values before audit sealing:

- Script: 26ca6145905144e0566be7c07e06fc0a4d02e8dfb39905ce068be216f83b4a0c.
- Results: 7edd8b0ea3a8e155752a9ca835a7f9d87db2c84d484c22cd8f71c9cc473257af.
- Exposure log: 400f57aaae9d9940b09cba5f1be90f2f82e2ff0572e15c32669a5a320a275cd4.

## 11. Complete later exposure

The full machine-readable record is VOL_III_D_SCHEMES_14_post_seal_source_exposure.json. It contains each exact query, requested domain filter, returned source identifier, URL, opened page and returned line interval, including incidental and unused results.

All web operations occurred between the recorded clock readings **2026-11-30 00:03:06 UTC** and **00:04:18 UTC**, after the original was sealed and reported. Exact per-call times were not captured, so none are invented.

There were six operations:

1. One three-query system1 search, returning twelve snippets.
2. One batched open of the Fack–Kosaki PDF and Harvard course page.
3. One batched find, with four patterns on those two opened sources.
4. One system2 query for a MIT Jensen source, returning no results.
5. One two-query system1 search, returning eight snippets.
6. One open of Garrett's three-page Jensen note.

The twenty snippet sources were:

| Search group | Returned sources |
|---|---|
| First batch, twelve snippets | Fack–Kosaki PDF; MSP author index; Mendeley catalogue; MaRDI record; Openmaths measurable-operator notes; Dodds–Dodds–Sukochev–Zanin arXiv abstract; LQP2 determinant/QFT paper excerpt; QFT.org trace-ideal page; Evans-function/Fredholm-determinant article record; Lurie's Harvard course page; Elkies's 2016/2017 course page; Elkies's 2010 course page |
| Second successful batch, eight snippets | Garrett's Jensen PDF; a hosted Stein–Shakarchi complex-analysis text; Dongryul Kim's Harvard course notes; Halburd's UCL complex-analysis notes; a Tao complex-analysis course-post listing; van Neerven's functional-analysis text excerpt; a Mathematics Stack Exchange determinant-history answer; a Paperzz copy of a numerical Fredholm-determinant article |

Several search results fell outside the requested domain preferences. They count as exposure but were not relied upon as mathematical authorities. The log retains their exact URLs and references.

Only three unique source documents were opened:

- **Fack and Kosaki:** the initial PDF excerpt covered returned lines 0–198. Find results for “4.2.” and “2.5.” exposed further disjoint standard-fact/proof excerpts, with all intervals preserved in the log.
- **Elkies course page:** the initial excerpt covered lines 0–78. Finds for “Jensen” and “logarithm” exposed short additional contexts. This page did not supply the intended Jensen-formula check and is not cited as support.
- **Garrett:** the full returned three-page note, lines 0–364, including its standard harmonic-function and Jensen proofs.

No screenshot, linked-document click, later web operation, external code/documentation inspection, or target-paper inspection occurred. The full van Neerven trace proof and the full LQP2 determinant paper were not opened; only their search excerpts were visible. The exposure log separately records the parent's later report of reviewer verdicts, without any proof being supplied.

The post-seal primary references substantively used were Fack–Kosaki and Garrett. They check standard supporting facts. Neither replaces or predates the sealed original's independently reconstructed all-elements proof, quotient argument, direct trace proof, or conditional derivation.

## 12. References in APA form

Fack, T., & Kosaki, H. (1986). Generalized s-numbers of τ-measurable operators. *Pacific Journal of Mathematics, 123*(2), 269–300. https://doi.org/10.2140/pjm.1986.123.269

Garrett, P. (2019, September 16). *Jensen's formula* [Lecture notes]. University of Minnesota. https://www-users.cse.umn.edu/~garrett/m/mfms/notes_2019-20/05g_Jensen_formula.pdf

## 13. Final preservation disposition

The original is mathematically intact and requires no repair. It has not been overwritten or edited after its seal. This audit's expansions concern rigor of interpretation, dependence, and verification, not replacements of original claims.

The audit, its complete exposure log, and its exact calculation inputs and results will be hashed and marked read-only together. A final original-hash comparison during that sealing is an integrity operation, separate from the single 44-check mathematical run.
