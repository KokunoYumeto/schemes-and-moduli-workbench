# Paper XVI: supplementary statement-only clauses

This supplements, without changing, the original A–G packet. It contains statements and definitions only. Do not open the target manuscript, source ledger, other worker's proof or external literature before reconstructing these clauses. If the original has already been sealed, keep it immutable and seal a separate original supplement. Known Paper XV statements remain permitted inputs.

## E1. Recovering the Bessel weights from arithmetic kernel atoms

Assume the equivalent conditions of Paper XV, Theorem B (RH, bounded arithmetic kernel, or positive definiteness). Its known conclusion gives the positive-frequency set Gamma_K, masses a_K(lambda)>0, and positive integers m_K(lambda)=(lambda^2+1/4)a_K(lambda), reconstructed by the Fourier averages of that theorem. The set stays a positive distance from zero and the full multiplicity inverse-square spectrum is summable with determinant G.

In the single fixed convolution model of packet E, enumerate the pairs (lambda,r), lambda in Gamma_K and 1<=r<=m_K(lambda), and assign one orthogonal projection to each pair. For each pair put

c_lambda = a_K(lambda)/m_K(lambda),
beta_lambda = c_lambda/(1-c_lambda/4)
            = a_K(lambda)/(m_K(lambda)-a_K(lambda)/4).

Claim: 0<c_lambda<4 and beta_lambda=lambda^(-2). These weights are positive and summable with full multiplicity. The positive convolution partial sums converge in trace norm with exact tail equal to the remaining sum of beta_lambda, their limit is unitarily the known B_K plus a zero summand, and its ordinary determinant is G. It has the almost-everywhere and product-L2 kernel of packet E. The embedding depends on the selected orthonormal Bessel vectors and is not asserted canonical. Using one atom mass as one projection weight does not in general reproduce this full-multiplicity construction. Positivity of the arithmetic kernel is an explicit RH-equivalent input, so this is not an independent proof of RH or an identification of a particular finite signed period expansion.

## E2. The actual convolution realization of prime weights

Index the fixed projections by n>=2 and put A(s)=sum_{n>=2} Lambda(n)n^(-s)P_n, Re(s)>1, with A_N truncated at n=N. Claim: A(s) is normal trace class, has exact trace-norm tail sum_{n>N}Lambda(n)n^(-Re(s)), trace -zeta'(s)/zeta(s), and ordinary determinant product_{n>=2}(1-w Lambda(n)n^(-s)). For real s>1 all these operators are positive. Each finite sum is the bounded extension of convolution with the corresponding finite sum of source kernels e_{u_n}. At s=2 the determinant cannot become G under any fixed nonzero rescaling of w or multiplication by a zero-free entire factor. The classical logarithmic-derivative series and the precise zero-count obstruction of Paper XV, Theorem D, may be used as known inputs; this clause asks for their compatibility with the common convolution realization, not their reproof.
