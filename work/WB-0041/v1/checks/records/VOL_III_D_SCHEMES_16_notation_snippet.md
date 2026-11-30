## Paper XVI: period operators, positive kernels and trace limits

All complex inner products are conjugate-linear in the first entry. Rank-one operators are aa*:v↦〈a,v〉a. Trace-class norm and determinant conventions remain those of Papers XIV–XV: ||T||1=Tr|T| and det(I-wT), with algebraic eigenvalue multiplicity. A zero orthogonal summand does not alter the determinant.

| Source notation or object | Volume notation and exact normalization |
|---|---|
| Finite Fourier path and its weighted matrix | K_h(x,y)=psi(hxy), D=diag(t), a_x=sqrt(t(x)), A=D^(1/2)K_hD^(1/2), P=aa*. S_k=Tr(A^(k-1)P), not the uninserted power trace. |
| Field/cyclic-ring remainder | qN_k=M^k+R_k, k>=2. Counting-measure norms; on Z/qZ each Fourier norm is sqrt(q gcd(h,q)). The signed q=3 imaginary eigenvalue uses the canonical character exp(2pi ix/3). |
| Original gGram/gNonneg scalar | H has signature(r+k,r+1), q=r+1; C=E*HF, b=E*Hy, c=z*HF, d=z*Hy, Z=[[C,b],[c,d]]. S=|det Z|²-TT'|det C|²=(-1)^q det(X*HX). |
| Positive projection chart | U=imE+imF, x=z-E(C*)^-1c*, y0=y-FC^-1b, s=d-cC^-1b, p=y0+(s/T)x. V+=U-perp∩x-perp has dimensionk, and S=|det C|²T h(p,p). No inverse chart is asserted when detC=0. |
| Berezin normalized kernel | F_a=(TT'/|h|²)^a=M_theta with theta=2a in Neretin. Ball coordinates use[(x,1)], ||x||<1. Unit features v_x=phi_a(x)⊗conj(phi_a(x)); finite measure operator T_(a,nu)=∫v_xv_x* dnu. |
| Original IsBeL and finite periods | be_j(x,v)eta=〈l_j(v),eta〉l_j(x), with separate domains and v_j in their intersection. a_j=sqrt(t_j d_j)l_j(v_j); sum||a_j||² is the exact positive trace-norm continuation condition. |
| Quotient Bessel data | d is the positive formal degree, f_u(x)=l(sigma(x)u), eta_u=sqrt(d)[f_u]. l is not assumed globally bounded or pointwise linear. The mixed identity forces linearity of classes. |
| Original projector kernel | e_u(g)=d conjugate〈u,sigma(g)u〉 for unit u. Its integrable right convolution extends to P_u=eta_u eta_u*. Every finite weighted sum remains a finite convolution in the one fixed model. |
| Countable spectral weighting | beta∈ell1, T_beta=Σbeta_j P_(u_j), exact trace-norm tail Σ_(j>N)|beta_j|. Kernel K_beta(x,y)=Σbeta_j eta_j(x)eta_j(y)* exists a.e. and in product L²(HS). |
| Recovered arithmetic atoms | Positive lambda, a_K(lambda), integer m_K(lambda)=(lambda²+1/4)a_K(lambda). Split c=a_K/m_K before beta=c/(1-c/4)=lambda^-2, repeating each frequency m_K times. This retains the RH-equivalent input of PaperXV. |
| Prime convolution | Lambda(p^m)=log p, zero otherwise; A(s)=Σ_(n>=2)Lambda(n)n^-s P_n, Re(s)>1. The trace is -zeta'/zeta; the determinant differs from G at s=2. |
| Natural boost | H=diag(1,-1)⊕Hrest in a full orthogonal coordinate decomposition; g_t acts by[[cosh t,sinh t],[sinh t,cosh t]] on that plane, identity off it, ||g_t||op=exp|t|. V_t=sigma(g_t). |
| Ordered highest-weight determinant | Factors increase in columnj. qdet_E(u)=Σ_sigma sgn(sigma)∏_j[(u-j)delta_(sigma(j),j)+E_(sigma(j),j)]. The centered variable is u=Y+(n-1)/2. No commutator relation is needed for the stated value on a highest-weight vector. |
| Elliptic Frobenius and torsion | E/F3:y²z=x³-xz²; P1(T)=1+3T² uses the Stacks q-power scheme-Frobenius convention. E[n]=ker[n] as a group scheme; geometric points and scheme length are different. |

G(w)=Xi(sqrt(w))/Xi(0), B, B_K and the arithmetic kernel k retain the exact definitions and equation numbers of PaperXV. The group G in the Bessel section is local notation U(H), distinguished there by its argument; the scalar entire function is always written G(w). The letterq in the signed-Gram subsection is the local integerr+1, not a finite-field size. Source IDs are crosswalk data, not paper labels or new Stacks tags.
