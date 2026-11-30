## Paper XV: xi determinants, arithmetic kernels, and divisor multiplicities

| Common notation | Source notation or role | Exact convention |
|---|---|---|
| xi(s), Xi(t) | Completed Riemann function and critical-line variable | xi=s(s−1)pi^(−s/2)Gamma(s/2)zeta(s)/2; Xi(t)=xi(1/2+it); xi(0)=xi(1)=1/2 |
| G(w), w=t², v=s(1−s) | Two determinant variables | G(w)=Xi(sqrt(w))/Xi(0), single-valued by evenness; v=1/4−(s−1/2)² |
| det(I−wT) | Paper XV Fredholm sign | Minus convention; equals Paper XIV's F_T(−w), where F_T(z)=det(I+zT) |
| rho=beta+i tau, gamma=(rho−1/2)/i | Zero coordinates | gamma may be complex before RH; reflection rho↔1−rho corresponds to gamma↔−gamma |
| N_rho, m_gamma | Multiplicities | N_rho=ord_rho xi; under RH m_gamma is the positive ordinate multiplicity, indexed by distinct gamma>0 |
| B, C | Xi and quadratic-variable operators | One entry per signed pair, with full zero multiplicity; B=diag(gamma^(−2)), C=B(I+B/4)^(−1) |
| A | Unconditional maximal normal generator | A=diag(gamma), domain sum|gamma_j|²|v_j|²<infinity; not called self-adjoint before RH |
| lambda_n, P_n, T_n | Li coefficients and Chebyshev polynomial | lambda_n is a Li coefficient, not an eigenvalue enumeration; P_n(x)=2−2T_n(1−x/2), P_n(0)=0 |
| Lambda(n), gamma_E | Arithmetic normalization | von Mangoldt function and Euler constant; distinct from multiplicity or Li symbols |
| G_zeta(X), b(X), k(t) | Prime ramp and cosine kernel | Exact definitions (4)–(6); k(t)=exp(−|t|/2)(G_zeta(exp|t|)−b(exp|t|)) |
| mu_K, a_K(lambda), Gamma_K | Recovered Fourier data | Signed atomic measure; symmetric Cesaro coefficient; Gamma_K contains positive-frequency nonzero atoms only |
| m_K(lambda), H_K | Full integer multiplicity | m_K=(lambda²+1/4)a_K on Gamma_K; H_K is the direct sum of C^(m_K(lambda)) |
| A_K, B_K, C_K | Positive-frequency full model | Under RH, A_K is maximal multiplication by lambda>0; B_K=A_K^(−2), C_K=(A_K²+1/4)^(−1) |
| A_cyc, D_K, G_red | Cyclic model and weighted trace | One dimension per distinct signed atom; D_K multiplies by a_K; positive-frequency inverse-square determinant is G_red, not generally G |
| A-tilde and reflection-even restriction | Enlarged signed model | Both signs carry the recovered integer dimension; full inverse-square determinant G², one-sign/even inverse-square determinant G |
| q_t, M f, W | Specified two-indicator Weil form | q_t=exp(−t/2)1_(0,exp(t)]; Mellin integral uses x^s dx/x; W is conjugate-linear in its first entry with the exact zero pairing |
| eta, a=X^(eta−1/2), F_± | Real amplitude and HS identity | eta real, X>=1; F_±=I±a exp(itA); complex amplitudes require Re(a) and |a|² |
| F_0, F_i, F_i^vee | Paired completed family | F_0=2xi; all additional functions entire of order<=1, nonzero at0,1, open-strip zeros, reciprocal reflection equations |
| alpha_i, L(s), S_rho | Rationally weighted family | Positive rational weights; half-sum over each function and dual; S is the logarithmic-derivative residue divisor |
| M, b_i, P_M, C_M | Denominator clearing | b_i=M alpha_i/2 integral gives normalized reflection-invariant product; use the least divisor denominator only when stated |
| Central order and eigenvalue4 | Quadratic ramification | Noncentral multiplicity MS_rho; central multiplicity MS_(1/2)/2; an unscaled determinant requires half the central residue integral |
| q, kappa, chi-bar | Primitive Dirichlet completion | Nonprincipal primitive conductor q, kappa in{0,1}, chi(−1)=(−1)^kappa; dual is conjugate/inverse character |
| A_I(s), b_I, Phi_I(s) | Scalar completion correction | A_I is the gamma/polynomial logarithmic-derivative correction, not the operator A; b_I is the linear-ramp constant |
| A(s), P_n in Theorem D | Prime-weighted family | A(s)=sum Lambda(n)n^(−s)P_n with orthogonal rank-one projections; distinct from the unbounded generator A and Chebyshev T_n |
| P_alpha, omega | Archival entire-function examples | Product zeros n^alpha with alpha>1 gives order1/alpha; exp(z^omega) is entire in this form only for nonnegative integral omega |
| exterior^n u and norm subscripts1,2 | Cote1 scan078 | Trace norm uses elementary symmetric singular-value products; squared Hilbert–Schmidt norm uses u*u |
| U, L_a, sup_a L_a | Cote1 scan081 | Supporting affine functions attain the supremum for x in U; external extension is separate |

The same letter can denote an explicitly scoped object in a different section; in particular the normal generator A, the holomorphic prime-weighted family A(s), and the scalar correction A_I(s) are not identified. Frequency lambda, Li coefficient lambda_n, and von Mangoldt Lambda(n) are likewise distinct.
