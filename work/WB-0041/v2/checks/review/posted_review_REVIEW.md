# Review of hexagon:2611.01500v1

Reviewed on 2 December 2026 by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

## Decision

The seven diff hunks and both recorded CHANGES reasons are accepted. The posted text already credits Alpöge's analytic identities, Neretin's Berezin kernel, the classical Fredholm results and SGA 6. It does not claim a new proof of RH. Its xi-weight and arithmetic pure-point applications nevertheless retain a now-discharged RH premise. Version 2 removes precisely that premise and cites the verified zeta theorem at its exact scope. All Schur, Bessel-map, quotient-measure, convolution, measurability and coefficient-decay hypotheses remain in force.

The entire proof body was read, including the finite path counts, signed Gram geometry, Berezin feature map, finite period frames, Bessel convolution model, boost obstruction, interlacing determinant, ordered highest-weight identity and Frobenius boundary examples. This review does not accept a formal-sounding description of the original development in place of its actual declarations.

## Analytic and literature checks

The original pinned declarations for the mixed quotient norm, the Bessel projector, formal-degree normalization, normalized-map existence and finite-family growth were opened. Their hypotheses are materially stronger than a formal convolution identity: the maps live on specified vector and function domains, the quotient measure is data, and integrability is in the source statement. The posted theorem explicitly assumes the two analytic identities it uses, so its operator conclusion does not depend on silently constructing the Bessel map.

Neretin (2001, §3.2) gives the Berezin kernel and its positive-definite parameter range. With the paper's complex-ball convention, the exponent is \(\theta=2a>0\). The posted normalized kernel and its holomorphic-antiholomorphic feature map agree with that formula. SGA 6, Exposé V, §§2.1–2.2.1 and equation (7.1.1), provides the exterior and power-sum operations; it is not itself an analytic infinite-rank convergence theorem. The posted text correctly separates the finite exterior identity from the trace-norm limit. The citations to Papers XIV and XV are statements used as known series inputs, and their full bodies were read in this review.

The November theorem's public endpoints and primary verification reports were opened independently of the prompt. `riemannHypothesis` supplies zeta zero location, and `LFunction_eq_zero_re` supplies the corresponding statement for every Dirichlet character in the open critical strip. This paper uses only the zeta consequence in its chosen xi spectrum. The review does not claim to have rerun the formal development, or to have obtained a theorem for general automorphic or Hecke functions.

## Complete proof of the changed arithmetic conclusions

Retain every hypothesis of Theorem E. The mixed identity implies that \(J_0u=\sqrt d[f_u]\) preserves all inner products on the translate span \(D\). Expanding the norm of \(J_0(au+bv)-aJ_0u-bJ_0v\) proves linearity even if pointwise linearity of the evaluation map was not assumed. Hence it extends to an isometry. The convolution identity gives the orthogonal rank-one projection onto \(\eta_u=J_0u\) for each unit \(u\in D\).

The original proof gives an orthonormal sequence in \(D\): the noncompact boost makes the total invariant measure infinite; finite-dimensionality would contradict the Schur identity after summing over an orthonormal basis. Thus one may choose orthogonal projections \(P_j\) in the same Hilbert space. For any \(\ell^1\) sequence \(\beta_j\), the sums \(\sum_{j\leq N}\beta_jP_j\) converge in trace norm, with exact tail \(\sum_{j>N}|\beta_j|\), and determinant \(\prod_j(1-w\beta_j)\).

The proved zeta theorem and classical zero count give positive ordinates \(\gamma_j>0\) with \(\sum_j\gamma_j^{-2}<\infty\), including multiplicities. Take \(\beta_j=\gamma_j^{-2}\). Every finite sum and its limit are positive; the ordinary product is exactly \(G(w)\). The isometry \(Ve_j=\eta_j\) gives \(T=VBV^*\), with zero on the orthogonal complement. No further property of the Bessel map is inferred from zeta zero location.

For the atom-recovery version, the now positive arithmetic Fourier measure has atom mass \(a_K(\lambda)=m_K(\lambda)/(\lambda^2+1/4)\). Dividing by the integer multiplicity first gives \(c_\lambda=(\lambda^2+1/4)^{-1}\in(0,4)\), and then

\[
\frac{c_\lambda}{1-c_\lambda/4}=\lambda^{-2}.
\]

Assigning one projection for each of the \(m_K(\lambda)\) copies produces the same positive operator and determinant. The corrected theorem uses that established positivity directly; it does not ask the reader to assume an equivalent RH condition.

For Theorem F, keep the dense-domain coefficient-decay assumption. Since the boost norm is \(e^{|t|}\), its coefficients on that domain tend to zero. Density and unitarity extend the limit to every pair of Hilbert-space vectors. A nonzero eigenvector would have a self-coefficient of constant nonzero modulus, so no eigenvector exists. If \(R\) is a bounded intertwiner from either arithmetic pure-point model, each arithmetic eigenvector maps to a boost eigenvector with the same frequency; every image is therefore zero. The eigenvectors span densely, so \(R=0\). The known zeta theorem now establishes both arithmetic pure-point models without an extra RH premise. The proof of the obstruction continues to require the original decay hypothesis.

This arithmetic implication was checked by a separate instance, using its independent reconstruction of the positive xi spectrum and Fourier measure. The changes do not enlarge the scope of any original analytic declaration.

## Fresh finite checks and safeguards

For \(Q_3=x_2(x_1+x_3)\), direct enumeration gives 28 zeros over \(\mathbf F_4\), hence \(R_3=4\cdot28-4^3=48\). Over \(\mathbf Z/4\), it gives 32 zeros and \(R_3=64\), refuting transfer of the field bound to an arbitrary ring of the same cardinality. The open Fourier path has value 16 for a nontrivial character over \(\mathbf F_4\), while the corresponding three-cycle trace is zero. Thus the rank-one insertion cannot be omitted.

For the negative-line scalar \(K(u,v)=|h(u,v)|^2-1\), choose the three boost points at parameters \(0,a,2a\), with \(\cosh a=5/3\), \(\sinh a=4/3\). The two-point determinant is \(-\sinh^4a<0\); the coefficient vector \((1,-2,1)\) has sum zero and quadratic form \(8\sinh^4a>0\). These exact rational controls refute positive definiteness and conditional negative definiteness respectively. Pointwise nonnegativity alone proves neither property.

Finally, enumeration on \(y^2=x^3-x\) gives four points over \(\mathbf F_3\) and sixteen over \(\mathbf F_9\). The known curve trace formula yields the polynomial \(1+3T^2\), whose normalized eigenvalues are opposite imaginary units. No nonzero scalar makes both eigenvalues nonnegative. The posted distinction between geometric torsion points and scheme length is preserved.

next version in next_version/: version 2 makes the chosen xi convolution operator positive and its arithmetic pure-point obstruction unconditional, while retaining every Bessel, measure and decay hypothesis.
