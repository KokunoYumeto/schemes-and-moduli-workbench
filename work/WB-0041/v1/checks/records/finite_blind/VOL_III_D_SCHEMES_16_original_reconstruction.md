# Paper XVI — Independent statement-only original reconstruction

## 0. Record, exposure, and scope

**Model:** GPT-6 Astra (OpenAI), ChatGPT Pro mode. The runtime does not expose the effort setting.  
**Date:** 30 November 2026, UTC.

The initial new mathematical source for this reconstruction is VOL_III_D_SCHEMES_16_statement_only_packet.md, read at 2026-11-30T01:52:40.043920Z. Its verified SHA-256 is f2fcf00ecadf6ca30b17199ce80f8ca21125704e04d5926eb51b957ccfb6da13 and its size is 17,427 bytes. The packet was not modified. A later statement-only supplement was read before preservation, at 2026-11-30T02:33:55.055120Z; its SHA-256 is 273f6e97c62402ea6dbb2f6c56bb704bfdc4eaf7ab02dd7bf3cb662bb19d5786 and its size is 2941 bytes. Its E1–E2 clauses are reconstructed in the clearly marked original supplement below.

Prior Papers XIII–XV mathematics remains prior knowledge. In particular, the ordinary trace-class determinant theorem, its quantitative trace-norm continuity, and Paper XV's zero-based determinant and arithmetic-kernel non-decay results are retained. Their earlier source exposure is not erased: Paper XIV had its separately logged post-seal standard-fact lookups; Paper XV's post-seal audit made seven web calls returning nine search entries, opened Simon's Caltech bibliography and primary 1977 PDF, and encountered an automatically returned secondary transcription of determinant theorem/proof material. The exact earlier logs remain with those papers. No global mathematical blindness is claimed.

Before this original is preserved, no Paper XVI external lookup, TRACE source, research cache, target manuscript, other worker's proof, or source-auditor record has been opened. There has been no delegated proof reconstruction. The present proofs use the packet, the declared prior mathematics, and explicitly stated standard foundations.

A checkpoint consistency hold was received and respected before any deliverable was written, then released. Later the parent reported a live-agent inventory omission; no interruption was observed in this worker's reasoning, and no unperformed check is inferred from that operational report. The parent also accepted the canonical-character qualification identified in Section 3 below. These messages supplied no target proof.

This record reconstructs all substantive clauses A–G. It contains detailed general proofs and hand calculations, not a claim that finite computation establishes the infinite-dimensional assertions. Automated exact checks and any external audit belong to later, separate records. This complete original will be hashed and made mode 0444 before such exposure.

## 1. Conventions and declared foundations

All Hilbert inner products are conjugate-linear in the first variable. Thus \(aa^*x=\langle a,x\rangle a\), and a coefficient expansion in an orthonormal family uses \(\langle a_j,x\rangle\). Hermitian forms are \(h(u,v)=u^*Hv\). Exterior Hilbert norms are normalized so that orthonormal elementary wedges have norm one and their squared norms are Gram determinants.

Measures on the open ball and finite-dimensional matrix group are understood on their Borel sigma-algebras, or completions thereof. In particular, open sets in the group are measurable. No local finiteness or right invariance is silently imposed on the two measures in E. This usual measure convention is needed to interpret support and the group-measure argument precisely.

Known ordinary trace-class facts used below have the scope already reconstructed in the earlier papers: finite-rank operators are dense in \(S_1\); \(|\operatorname{Tr}T|\leq\|T\|_1\); products with bounded operators remain trace class; a positive trace-class operator has trace norm equal to trace; ordinary determinants are unitary invariant and obey the exact diagonal product and eigenvalue multiplicity theorem. On \(|w|\leq R\),

\[
 |\det(I-wS)-\det(I-wT)|
 \leq R\|S-T\|_1
       \exp\!\bigl(R\max(\|S\|_1,\|T\|_1)\bigr). \tag{1.1}
\]

These facts hold on arbitrary Hilbert spaces by restriction to the countable reducing support of the nonzero singular values.

Other basic foundations used are finite-dimensional spectral and Hermitian linear algebra, the completeness and elementary integral properties of Hilbert and trace-class spaces, Tonelli/Fubini and dominated convergence, and the usual finite-dimensional determinant identities. Where a nontrivial consequence is needed it is proved below. For G4 the smooth-plane-cubic genus formula and the classical elliptic Frobenius trace/characteristic-polynomial theorem are named explicitly.

Parameters such as q and M are local to each clause. A zero exponent of a nonnegative number in A's k=2 bound means one, including \(0^0\) in that specified expression. Empty determinants and empty products are one.

# A. Weighted finite paths and the Fourier bound

## 2. Open paths, closed cycles, and the rank-one determinant relation

An additive character of a finite field takes values on the unit circle. With \(a_x=\sqrt{t(x)}\),

\[
 A_{xy}=\sqrt{t(x)}\,\psi(hxy)\sqrt{t(y)}.
\]

Expanding \(a^*A^{k-1}a\), the two square-root factors at each vertex combine into \(t(x_i)\). The product of characters is the character of the sum of the path edges. Therefore, for every k>=1,

\[
 a^*A^{k-1}a=S_k(h).
\]

For k=1 this says \(a^*a=M\), matching the empty quadratic sum. The rank-one trace identity gives

\[
 S_k(h)=\operatorname{Tr}(A^{k-1}aa^*).
 \tag{2.1}
\]

In contrast, the matrix multiplication defining \(\operatorname{Tr}A^k\) closes the last index back to the first. Thus

\[
 \operatorname{Tr}A^k=
 \sum_{x_1,\ldots,x_k}\prod_i t(x_i)\,
 \psi\!\left(h\left(\sum_{i<k}x_ix_{i+1}+x_kx_1\right)\right).
 \tag{2.2}
\]

This includes the loop \(x_1^2\) when k=1 and two occurrences of \(x_1x_2\) when k=2. It is not the open-path expression.

Near (z,u)=(0,0), the matrix \(I-zA-uP\) is invertible and its determinant has a holomorphic logarithm normalized at that point. Differentiation of a finite determinant, or the rank-one determinant lemma, gives

\[
 -\left.\partial_u\log\det(I-zA-uP)\right|_{u=0}
 =\operatorname{Tr}[(I-zA)^{-1}P].
\]

For \(|z|\|A\|<1\), the norm-convergent geometric series and (2.1) yield

\[
 \operatorname{Tr}[(I-zA)^{-1}P]
   =\sum_{k\geq1}S_k(h)z^{k-1}.
 \tag{2.3}
\]

If A=0 the same formula is immediate without a radius restriction. This determinant derivative encodes the open paths through P; it is not a logarithmic derivative of \(\det(I-zA)\) alone.

## 3. Sharp field bound, ring correction, and exact counterexamples

For a nontrivial additive character,

\[
 \sum_{x\in\mathbb F_q}\psi(cx)
 =\begin{cases}q&c=0,\\0&c\ne0.\end{cases}
\]

For c nonzero, this follows because multiplication by c permutes the field and translating the nontrivial character sum multiplies it by a value different from one. Consequently

\[
 K_hK_h^*=qI,\qquad \|K_h\|_{\rm op}=\sqrt q
 \quad(h\ne0).
 \tag{3.1}
\]

Character orthogonality in the parameter h gives

\[
 qN_k=\sum_{h\in\mathbb F_q}S_k(h)
      =M^k+\sum_{h\ne0}S_k(h).
\]

Set \(R_k=\sum_{h\ne0}S_k(h)\). For k>=2, let t also denote the real column vector of weights. The endpoint square roots can be combined before estimating:

\[
 S_k(h)=t^*K_hD K_hD\cdots D K_ht,
 \tag{3.2}
\]

with k-1 copies of \(K_h\) and k-2 copies of D. Therefore

\[
 |S_k(h)|\leq
 q^{(k-1)/2}\|t\|_2^2\|t\|_\infty^{k-2},
\]

and summing the q-1 nonzero parameters proves the stated field bound. This sharper endpoint estimate uses \(\|t\|_2^2\), rather than replacing the endpoints by the weaker mass bound.

For t identically one and k=2m+1, m>=1, sum first over \(x_1\). It forces \(x_2=0\) and contributes q. Repeating along the path forces every even coordinate to zero, leaving m+1 free odd coordinates in total. Thus

\[
 S_{2m+1}(h)=q^{m+1}\quad(h\ne0).
\]

All these contributions have the same positive sign, so

\[
 R_{2m+1}=(q-1)q^{m+1},
\]

which equals the displayed bound because \(\|t\|_2^2=q\) and \(\|t\|_\infty=1\). Hence its numerical constant is attained in every stated odd case.

For \(\mathbb Z/q\mathbb Z\), q arbitrary, put \(g_h=\gcd(h,q)\). Directly,

\[
 (K_hK_h^*)_{xx'}
 =q\,{\bf1}_{\{h(x-x')=0\bmod q\}}.
\]

The subgroup annihilated by h has \(g_h\) elements. On each of its cosets this matrix is q times the all-ones matrix of size \(g_h\). Thus

\[
 \|K_h\|_{\rm op}=\sqrt{qg_h}.
\]

The same endpoint estimate (3.2), and ordinary finite cyclic-character orthogonality in h, give

\[
 |R_k|\leq
 q^{(k-1)/2}\|t\|_2^2\|t\|_\infty^{k-2}
 \sum_{h=1}^{q-1}g_h^{(k-1)/2}.
 \tag{3.3}
\]

At q=4, t identically one, k=3, one has
\(S_3(h)=q^2g_h\). Thus \(S_3(1),S_3(2),S_3(3)\) are 16,32,16,
\(R_3=64\), and \(N_3=32\). The prime-form bound would be 48, so it fails.

The k=1 extension fails even with every weight positive and its right side defined. Over \(\mathbb F_2\), take \(t(0)=1,t(1)=1/2\). Since \(Q_1=0\),

\[
 R_1=(q-1)M=3/2,
\]

whereas the putative field right side is

\[
 (q-1)\|t\|_2^2/\|t\|_\infty=5/4.
\]

For k=2, by contrast, the zero exponent is defined as one; t=0 then gives zero on both sides, as required.

The numerical q=3 example needs a character convention. Take the canonical choice
\(\psi(x)=e^{2\pi ix/3}\), h=1, and \(\omega=e^{2\pi i/3}\). The vector \((0,1,-1)\) is an eigenvector of K with eigenvalue \(i\sqrt3\). On the invariant span of \((1,0,0)\) and \((0,1,1)\), the matrix is

\[
 \begin{pmatrix}1&2\\1&-1\end{pmatrix},
\]

whose eigenvalues are \(\sqrt3,-\sqrt3\). Hence

\[
 S_3=9,\qquad
 \operatorname{Tr}K^2=3,\qquad
 \operatorname{Tr}K^3=-3i\sqrt3.
\]

For the other nontrivial additive character these values are conjugated: the third eigenvalue is \(-i\sqrt3\) and the last trace is \(+3i\sqrt3\); the first two displayed numbers are unchanged. Thus the unqualified signed numerical claim for an arbitrary nontrivial character requires this explicit canonical-character qualification.

K is not selfadjoint. No nonzero complex scalar multiple can be positive, since its spectrum contains the nonzero opposite pair \(\sqrt3,-\sqrt3\). These computations invalidate these particular finite identifications, not every possible alternative model.

# B. Signed Gram determinants and their positive subspaces

## 4. The determinant identity, including singular C

Put q=r+1 and order the columns as \([E,z,F,y]\). The Gram matrix has block form

\[
 M=\begin{pmatrix}D_T&Z\\Z^*&D_{T'}\end{pmatrix},
 \quad
 D_T=\operatorname{diag}(0_r,-T),\quad
 D_{T'}=\operatorname{diag}(0_r,-T').
\]

Its determinant is affine in each of the two displayed nonzero diagonal entries. When both are set to zero, the determinant is \((-1)^q|\det Z|^2\). The coefficient of either entry alone vanishes: the remaining off-diagonal rectangular block has sides of sizes q and q-1 and therefore has a nonzero kernel. The mixed coefficient is the determinant of

\[
 \begin{pmatrix}0&C\\C^*&0\end{pmatrix},
\]

namely \((-1)^r|\det C|^2\). Since the two selected diagonal entries are -T and -T', their product is TT'. Thus, with no invertibility assumption on C,

\[
 (-1)^{r+1}\det M
 =|\det Z|^2-TT'|\det C|^2=S.
 \tag{4.1}
\]

The same calculation for r=0 is simply
\(-\det\bigl(\begin{smallmatrix}-T&d\\\overline d&-T'\end{smallmatrix}\bigr)
=|d|^2-TT'\), with empty determinant one.

Suppose M is nonsingular. Then X has independent columns and the restricted form on \(\operatorname{im}X\) is nondegenerate, of dimension 2q. Let its signature be (p,n). Its negative index is at most the ambient negative index q. The negative vector z splits off one negative direction, while the r-dimensional totally isotropic space \(\operatorname{im}E\) lies in its orthogonal complement. In a nondegenerate space of signature (p,n-1), an isotropic space has dimension at most n-1: projection to the negative coordinate space is injective on it. Hence \(n\geq r+1=q\). Therefore n=q and p=q.

It follows that the sign of \(\det M\) is \((-1)^q\), and

\[
 S=\prod_{j=1}^{2q}|\lambda_j(M)|>0.
\]

If M is singular, (4.1) gives S=0. This proves nonnegativity in all cases. In particular it does not use a density argument that might fail on a singular chart.

## 5. The positive chart and its dimensions

Assume C is invertible. The space \(U=\operatorname{im}E+\operatorname{im}F\) has dimension 2r: a relation Eu+Fv=0 gives Cv=0 after pairing with E, then u=v=0. Its Gram matrix is
\(\bigl(\begin{smallmatrix}0&C\\C^*&0\end{smallmatrix}\bigr)\), of signature (r,r). Consequently \(U^\perp\) has signature (k,1).

The stated vectors satisfy

\[
 E^*Hx=F^*Hx=0,\qquad
 E^*Hy_0=F^*Hy_0=0,
\]

by substituting \(F^*HE=C^*\), \(F^*Hz=c^*\), and \(E^*Hy=b\). The isotropy and orthogonality assumptions also give

\[
 h(x,x)=-T,\quad h(y_0,y_0)=-T',\quad
 h(x,y_0)=d-cC^{-1}b=s.
 \tag{5.1}
\]

For example, the cross term has four contributions
\(d-cC^{-1}b-cC^{-1}b+cC^{-1}b=s\).

Removing the negative vector x from the space of signature (k,1) gives

\[
 V_+=U^\perp\cap x^\perp
\]

positive definite of dimension k. Because the second argument is linear,

\[
 h(x,y_0+(s/T)x)=s-(s/T)T=0,
\]

so p lies in \(V_+\). Expanding its norm using (5.1),

\[
 h(p,p)=|s|^2/T-T'.
\]

The Schur complement gives \(\det Z=(\det C)s\). Hence

\[
 S=|\det C|^2T\,h(p,p)
  =\|\sqrt T(\det C)p\|_{V_+}^2.
 \tag{5.2}
\]

For r=0 all the E,F terms are absent, U=0, and exactly the same proof applies. If C is singular the defining expression reduces to \(S=|\det Z|^2\); no inverse formula is asserted on that chart. If k=0, the ambient dimension is 2q-1, so M is always singular and S=0. On the invertible-C chart this also follows from \(V_+=0\).

## 6. Exterior forms and the raw-kernel counterexamples

For a nonsingular \(\operatorname{im}X\), its signature is (q,q). Its top exterior line has form \(h^{[2q]}\) of sign \((-1)^q\); multiplying by that sign gives a positive metric, with squared norm S on the displayed wedge.

On the full ambient exterior space, choose a signed orthonormal basis with q+k-1 positive and q negative directions. An elementary 2q-wedge containing j negative directions has signed norm sign \((-1)^{q+j}\). If k=1, only the top wedge exists, j=q, and it is a positive line. If k=0 the exterior space is zero. If k>=2, there are wedges with j=q and with j=q-1, using respectively q and q+1 positive directions; their signed norms have opposite signs. Thus the ambient signed form is indefinite.

If X has independent columns but M is degenerate, its nonzero wedge has squared signed norm zero; the form on that one-dimensional line is degenerate, not a positive metric. If X is dependent its wedge is zero and there is no nonzero determinant line to which to attach such a metric.

For the scalar kernel counterexamples use H=diag(1,1,-1) and

\[
 z_- =(-\sqrt3,0,2),\quad z_0=(0,0,1),\quad
 z_+=(\sqrt3,0,2).
\]

All have h-norm -1. The two-point kernel matrix at \(z_0,z_+\) is

\[
 \begin{pmatrix}0&3\\3&0\end{pmatrix}.
\]

Its quadratic value on (1,-1) is -6, so K is not positive semidefinite. On the ordered triple \(z_-,z_0,z_+\) the matrix is

\[
 \begin{pmatrix}0&3&48\\3&0&3\\48&3&0\end{pmatrix}.
\]

The coefficients (1,-2,1) sum to zero but give quadratic value 72>0, disproving conditional negative semidefiniteness. Squared Hilbert distances give a nonpositive value for real zero-sum coefficients, since that value is \(-2\|\sum_i c_iv_i\|^2\); therefore this kernel is not such a distance. The scale-invariant kernel restricts to these very same matrices, so it has both failures too.

Positive semidefinite finite matrices are closed under entrywise limits, as is immediate by testing each fixed quadratic form. Thus neither raw scalar kernel can be a pointwise limit of positive semidefinite kernels.

For the group function, let \(g_t\) be the boost on the first and last coordinate plane. Then \(F(e)=0\) but \(F(g_t)=\sinh^2t>0\) for t nonzero. A positive-type function must satisfy \(|F(g)|\leq F(e)\), by its two-point Gram matrix. Hence F is not of positive type and is not a pointwise limit of positive-type functions. If \(F(g)=\operatorname{Tr}(A\pi(g))\) with A positive trace class and pi unitary, its finite quadratic sums are nonnegative, or simply \(F(e)=\operatorname{Tr}A=0\) forces A=0. Both arguments contradict the displayed nonzero value. These are assertions about the direct scalar, not about every transform of it.

# C. A positive normalized transform and its measure determinant

## 7. Negative lines, the explicit feature map, and positivity

A negative vector for diag(I_k,-1) has the unique projective ball representative \((x,1)\), \(\|x\|<1\), because its last coordinate is nonzero. Rescaling either representative multiplies numerator and denominator of the stated ratio by the same positive factor. Also
\(|\langle x,y\rangle|<1\), so its denominator never vanishes. Therefore the projective formula is well-defined and continuous. The group preserving h preserves the ratio, giving \(U(k,1)\)-invariance. Its diagonal is one.

Here is a completely explicit separable feature space. For a multi-index alpha in \(\mathbb N^k\), let

\[
 c_\alpha=\sqrt{\frac{(a)_{|\alpha|}}{\alpha!}},
 \qquad (a)_m=a(a+1)\cdots(a+m-1),\quad(a)_0=1.
\]

The binomial and multinomial series, absolutely convergent on the ball, give

\[
 \sum_\alpha c_\alpha^2\overline{x}^{\,\alpha}y^\alpha
   =(1-\langle x,y\rangle)^{-a}.
 \tag{7.1}
\]

The power denotes the branch equal to one at zero, which is unambiguous on the unit disk. All the coefficients are positive because a>0.

In \(\mathcal H_a=\ell^2(\mathbb N^k\times\mathbb N^k)\), define

\[
 (v_x)_{\alpha,\beta}
  =(1-\|x\|^2)^a c_\alpha c_\beta x^\alpha\overline{x}^{\,\beta}.
 \tag{7.2}
\]

Equation (7.1) shows \(\|v_x\|=1\) and

\[
 \langle v_x,v_y\rangle
 =\frac{(1-\|x\|^2)^a(1-\|y\|^2)^a}
        {|1-\langle x,y\rangle|^{2a}}
 =F_a(x,y).
 \tag{7.3}
\]

Thus every finite Gram sum is nonnegative. The map is norm-continuous: its vectors have unit norm and
\(\|v_x-v_y\|^2=2-2F_a(x,y)\), which tends to zero as y tends to x. The feature space is separable because its index set is countable.

This proves positivity for all a>0 and all stated k. It does not contradict the raw-kernel failures: it is a different, reciprocal-power normalized function.

## 8. Bochner integration, positive finite approximations, and the entire series

Let m be the finite mass of nu. The rank-one function \(x\mapsto v_xv_x^*\) is continuous in trace norm, since for unit u,v,

\[
 \|uu^*-vv^*\|_1\leq2\|u-v\|.
\]

Its trace norm is identically one, so it is Bochner integrable and defines \(T_{a,\nu}\in S_1(\mathcal H_a)\). Positivity follows by integrating
\(|\langle v_x,f\rangle|^2\), and continuity of the trace gives

\[
 \operatorname{Tr}T_{a,\nu}=m.
 \tag{8.1}
\]

For an explicit finite positive approximation, exhaust the ball by compact closed balls \(K_N\) contained in it. On each \(K_N\), finitely many feature vectors approximate every \(v_x\) within 1/N, by continuity and compactness. Use their measurable nearest-cover partition, and use \(v_0\) outside \(K_N\), to obtain a finitely valued unit-vector function \(v^{(N)}_x\). For every fixed x it converges to \(v_x\). Its rank-one integral is a finite positive sum

\[
 T_N=\sum_j b_{N,j}v_{x_{N,j}}v_{x_{N,j}}^*,
 \qquad b_{N,j}\geq0,\quad\sum_jb_{N,j}=m.
\]

Dominated convergence and the preceding norm bound show
\(\|T_N-T_{a,\nu}\|_1\to0\), in the same feature Hilbert space. This also constructs the integral directly by simple functions.

For a finite-valued feature function, the finite Gram determinant identity gives

\[
 \det(I-wT_N)
 =\sum_{n\geq0}\frac{(-w)^n}{n!}
   \int\det[\langle v^{(N)}_{x_i},v^{(N)}_{x_j}\rangle]\,d\nu^n.
 \tag{8.2}
\]

To see the factor n!, expand the integral over the finitely many value-cells. Repeated cell labels give a zero Gram determinant; each distinct n-element subset occurs in n! orders. The remaining sum is exactly the sum of principal Gram minors in the finite determinant.

Every integrand is between zero and one: it is a Gram determinant of unit vectors, so positivity and the Gram/Hadamard bound apply. For each fixed n its integral converges to the integral formed from \(v_x\), by dominated convergence. Moreover the absolute nth term is at most \(|w|^nm^n/n!\), uniformly in N. This permits passage through the series, locally uniformly in w. Equation (1.1) identifies the limit of the left side with the ordinary determinant of \(T_{a,\nu}\). Therefore

\[
 \det(I-wT_{a,\nu})
 =\sum_{n=0}^\infty\frac{(-w)^n}{n!}
    \int\det[F_a(x_i,x_j)]\,d\nu^n.
 \tag{8.3}
\]

The exponential majorant proves the claimed entire, locally uniformly absolutely convergent expansion.

For an atomic measure \(\nu=\sum_{j=1}^Nb_j\delta_{x_j}\), define
\([external-host-path] C^N\to\mathcal H_a\) by \(Ue_j=\sqrt{b_j}v_{x_j}\). Then T=UU*, and

\[
 U^*U=[\sqrt{b_ib_j}F_a(x_i,x_j)].
\]

The finite-rank Sylvester identity gives exactly the determinant in the packet. Zero weights give zero columns, repeated points give dependent columns, and no invertibility of the Gram matrix is required. If m=0, T=0 and the n=0 term is one while all other terms vanish.

This construction uses neither xi zeros nor RH. Positivity and finite approximation alone do not identify its determinant with a desired xi function.

# D. Positive period frames and limits

## 9. Finite Gram identities and the exact common-space condition

Apply the given rank-one identity at \(x=v=v_j\). With
\(a_j=\sqrt{t_jd_j}\,l_j(v_j)\),

\[
 A_I=\sum_{j\in I}a_ja_j^*,\qquad
 \operatorname{Tr}A_I=\sum_{j\in I}\|a_j\|^2.
\]

Each term is positive, so A_I is positive. Let \([external-host-path] C^I\to W\) send e_j to a_j. Then A_I=UU* and
\(U^*U=[\langle a_i,a_j\rangle]\). The finite-rank Sylvester identity and the principal-minor expansion give

\[
 \det_W(I-wA_I)
 =\det_{\mathbb C^I}(I-wU^*U)
 =\sum_{J\subset I}(-w)^{|J|}
        \det[\langle a_i,a_j\rangle]_{i,j\in J}.
\]

Each minor equals the squared exterior norm in the packet. The empty subset contributes one; zero vectors, repeated vectors, and dependent sets cause no exception.

For countably many a_j in one Hilbert space, the summability condition
\(\sum_j\|a_j\|^2<\infty\) makes the series of rank-one operators absolutely convergent in \(S_1\). Its limit A is positive, and

\[
 \operatorname{Tr}A=\sum_j\|a_j\|^2,\qquad
 \|A-A_N\|_1=\operatorname{Tr}(A-A_N)
            =\sum_{j>N}\|a_j\|^2.
 \tag{9.1}
\]

Conversely, trace-norm convergence of A_N makes their traces bounded. Since these are increasing partial sums of nonnegative numbers, this is equivalent to the summability condition. A uniform bound on their traces gives that condition directly. Equation (1.1) proves local uniform determinant convergence. For the period data the series is exactly
\(\sum_j t_jd_j\|l_j(v_j)\|^2\), with no omitted factor.

Compatible isometric embeddings may be used to place the vectors in a common space, but their specification is a premise, not a consequence of varying indices or parameters.

## 10. Finite dimension, bounded cutoffs, point values, and signed coefficients

If W has fixed finite dimension d, every determinant has degree at most d. Any locally uniform limit of such polynomials on the complex plane still has all derivatives of order greater than d equal to zero, by Cauchy's formula, and so is a polynomial of degree at most d. Its constant term is one. It therefore cannot equal a nonzero entire function with infinitely many zeros.

The cutoff inequality means both
\(100(q_0+1)\leq ga\) and \(100(q_0+1)\leq h\). With these real parameters fixed and finite it gives
\(q_0\leq\min(ga,h)/100-1\). Thus q_0 cannot tend to infinity. For fixed n and finite q_0, there are only finitely many integer coordinate shifts with the stated l1 bound. Changing parameters may change this finite situation, but supplies no common-space embeddings or trace-norm limit by itself.

Here is a continuous compactly supported unit-L2 sequence with unbounded point value. On the real line with Lebesgue measure set

\[
 \phi(x)=\sqrt{3/2}\,(1-|x|)_+,\qquad
 \phi_n(x)=\sqrt n\,\phi(nx).
\]

Since \(\int(1-|x|)_+^2dx=2/3\), every \(\phi_n\) has norm one, while
\(\phi_n(0)=\sqrt{3n/2}\to\infty\). Even summable weights need not control arbitrary chosen point values: taking n=2^j and weights \(2^{-j}\) makes every weighted squared value at zero equal 3/2, so their sum diverges. This is a logical L2 counterexample; it does not claim these functions are the particular source Bessel coefficients.

Positive d_I do not remove signs or phases from
\(\epsilon_I\kappa_{1,I}\overline{\kappa_{0,I}}d_I\). Already one term with
\(\epsilon_I=-1,\kappa_{0,I}=\kappa_{1,I}=1,d_I=1\) is negative. Even coincident kappa factors do not fix that sign.

Precisely, if a proposed period polynomial is written
\(\sum_m(-w)^m c_m^{\rm per}\), equality with a positive frame determinant would require, for every degree and the specified finite truncation,

\[
 c_m^{\rm per}
 =\sum_{\substack{J\subset I\\|J|=m}}
       \det[\langle a_i,a_j\rangle]_{i,j\in J}.
 \tag{10.1}
\]

The indexing, degree signs, normalization including the constant term, and coefficients must be identified. A termwise identity with squared wedge norms is a stronger sufficient assertion; it is not forced by positivity of d_I. If a limit is intended, the common-space summability and convergence conditions must additionally be proved. No such source identity is manufactured here.

# E. The common convolution realization from the granted analytic identities

## 11. Dense cyclic domain, isometry, and the projection extension

Let D be the algebraic span of the orbit of w_0. It is invariant under every sigma(g) and its inverse. Its closure is a nonzero closed invariant subspace; irreducibility gives \(\overline D=H_\sigma\).

The mixed norm identity gives

\[
 \langle \eta_v,\eta_u\rangle_{L^2}
       =\langle v,u\rangle,\qquad
 \eta_u=\sqrt d[f_u].
 \tag{11.1}
\]

Although l need not be linear pointwise, (11.1) forces linearity of the map into L2 classes. For p=alpha u+beta v, expand
\(\|\eta_p-\alpha\eta_u-\beta\eta_v\|^2\) using (11.1). The expansion is exactly
\(\|p-\alpha u-\beta v\|^2=0\). Also \(\eta_0=0\). Thus this is a linear isometry on D, with values in B because every f_u belongs to the specified function space. It extends uniquely by completeness to an isometric embedding
\(\mathcal J:H_\sigma\to\mathcal B\). Its image is closed.

For a unit u in D, the given source convolution formula on \(\mathcal D\) becomes, on classes,

\[
 [\operatorname{rconv}(e_u)W]
   =\langle\eta_u,[W]\rangle\,\eta_u.
 \tag{11.2}
\]

Indeed the two factors of sqrt(d) give the factor d in that formula. If [W]=0, the right side is zero, so the source operation descends to the quotient. It is bounded by \(\|[W]\|\), and the classes of \(\mathcal D\) are dense in B. Its unique bounded extension is therefore
\(P_u=\eta_u\eta_u^*\), an orthogonal rank-one projection. It has norm and trace one and determinant \(1-w\).

This proof uses the mixed norm identity to obtain the isometry and the separately assumed integrable convolution identity to obtain (11.2). Neither is deduced from Schur orthogonality alone. In particular, L2 orthogonality of coefficients is not being substituted for the stated pointwise convolution integrability.

## 12. Infinite dimension and one fixed orthonormal system

The group is noncompact. On the specified positive-negative coordinate plane, the real boost matrix preserves diag(1,-1) and has Euclidean norm \(e^{|t|}\); extending it by the identity gives an unbounded family in G. As a closed finite-dimensional matrix group, G is locally compact and second countable.

A nonzero left-invariant Borel measure on this noncompact group cannot have finite total mass. If it did, choose a relatively compact nonempty open neighborhood O. Countably many translates cover G by second countability, so \(\mu_G(O)>0\). There are infinitely many disjoint translates of O: inductively choose each new translate outside the finite union of the compact sets formed from the previous translates and \(\overline O\,\overline O^{-1}\). Equal positive measures of these disjoint translates contradict finite total mass. This argument uses no ungranted Haar normalization or local finiteness of the original measure.

If \(H_\sigma\) had finite dimension N, fix a unit u and an orthonormal basis \(v_1,\ldots,v_N\). The granted Schur identity gives
\(\int|\langle v_i,\sigma(g)u\rangle|^2d\mu_G=1/d\). Summing over i gives

\[
 \mu_G(G)=N/d<\infty,
\]

because the pointwise sum is \(\|\sigma(g)u\|^2=1\). This is impossible. Thus \(H_\sigma\) is infinite-dimensional.

Inductively Gram-Schmidt can now choose infinitely many orthonormal vectors in the dense linear space D. In fact one may choose a complete countable basis there: a countable dense subset of the second-countable group has dense orbit image by strong continuity, its linear span is dense, and Gram-Schmidt on that sequence stays in D. Either version suffices for the packet. Fix such a sequence \(u_j\). The vectors \(\eta_j=\mathcal Ju_j\) are orthonormal in the single space B with the same l, sigma, d, side space, and measures.

## 13. Exact trace-class weights and actual finite convolutions

For \(\beta\in\ell^1\), orthogonality gives

\[
 T_\beta=\sum_j\beta_j\eta_j\eta_j^*\in S_1,\qquad
 \|T_\beta-T_N\|_1=\sum_{j>N}|\beta_j|.
 \tag{13.1}
\]

It is diagonal on the closed span of the eta_j and zero on its orthogonal complement. Hence it is normal,

\[
 \operatorname{Tr}T_\beta=\sum_j\beta_j,\qquad
 \det(I-wT_\beta)=\prod_j(1-w\beta_j),
 \tag{13.2}
\]

and it is positive exactly when every beta_j is real and nonnegative. Necessity follows already by testing its quadratic form on eta_j. The product is normally convergent by absolute summability.

Each finite \(T_N\) is the bounded extension of the actual convolution with
\(\sum_{j\leq N}\beta_je_{u_j}\): finite linearity of the granted integrable convolutions gives that identity on \(\mathcal D\), and bounded extensions are unique on the dense class space. There is no assertion here that an unproved infinite convolution is pointwise integrable.

The unweighted finite sums have trace N and cannot converge in trace norm. The weights \(2^{-j}\), j>=1, give trace one and exact tail \(2^{-N}\). These examples use the same fixed model.

## 14. The measurable kernel: pointwise convergence and integral action

Use the stated measurable representatives
\(\eta_j(x)=\sqrt d\,f_{u_j}(x)\). Define the nonnegative measurable function

\[
 F_\beta(x)=\sum_j|\beta_j|\|\eta_j(x)\|^2.
\]

Tonelli gives \(\int F_\beta\,d\nu=\sum_j|\beta_j|<\infty\), so it is finite almost everywhere. For almost every pair (x,y), weighted Cauchy-Schwarz gives

\[
 \sum_j|\beta_j|\|\eta_j(x)\|\|\eta_j(y)\|
 \leq F_\beta(x)^{1/2}F_\beta(y)^{1/2}. \tag{14.1}
\]

An outer-product matrix has Hilbert-Schmidt norm equal to the product of the two vector norms. Therefore the stated kernel series converges absolutely in matrix norm almost everywhere. Define it arbitrarily, for example as zero, on the exceptional null set. Sigma-finiteness ensures the relevant product-null-set and Tonelli statements are valid.

The squared right side of (14.1) is integrable on the product, with integral \((\sum|\beta_j|)^2\), proving membership in the stated L2 Hilbert-Schmidt space. The same argument for tails proves L2 convergence of the kernel sums. In fact their elementary kernels are orthonormal in that L2 space: Fubini gives

\[
 \langle \eta_i(x)\eta_i(y)^*,\eta_j(x)\eta_j(y)^*\rangle_{L^2({\rm HS})}
 =\langle\eta_i,\eta_j\rangle\langle\eta_j,\eta_i\rangle
 =\delta_{ij}.
\]

Thus the stronger exact norm identity \(\|K_\beta\|_{L^2({\rm HS})}^2=\sum_j|\beta_j|^2\) also holds, although it is not needed for the claimed conclusion.

Let f be any vector in the ambient \(L^2(\nu;W_p)\). For almost every x,

\[
 \sum_j|\beta_j|\|\eta_j(x)\|
       \int\|\eta_j(y)\|\|f(y)\|\,d\nu(y)
 \leq \|f\|_2
        \Bigl(\sum_j|\beta_j|\Bigr)^{1/2}F_\beta(x)^{1/2}<\infty.
\]

This justifies interchanging the integral and the absolutely convergent series at such x and proves actual integral action:

\[
 \int K_\beta(x,y)f(y)\,d\nu(y)
 =\sum_j\beta_j\eta_j(x)\langle\eta_j,f\rangle.
 \tag{14.2}
\]

The series also converges in L2, by orthonormality and Bessel's inequality, and represents the diagonal bounded operator. Its restriction to B is exactly \(T_\beta\). The usual L2-kernel Cauchy-Schwarz estimate also proves the integral is well-defined almost everywhere. No claim of pointwise convergence at every prescribed point, or continuity of the source coefficient representatives, is made.

## 15. Xi and prime weights: what the model does and does not identify

Let \([external-host-path] B\) send e_j to eta_j. It is an isometry. For the given Paper XV weights \(\beta_j=\gamma_j^{-2}\),

\[
 T_\beta=VBV^*,
\]

which is B on its isometric image and zero on the orthogonal complement. It has exactly the same determinant and is positive if and only if B is positive, hence if and only if RH. It is nonzero because the xi zero multiset is nonempty. If the sequence was chosen as the complete basis from Section 12, its image is precisely \(\mathcal B_\sigma\); otherwise the same direct-sum assertion holds on its smaller closed span.

This is a valid realization and actual finite-convolution approximation of the already zero-defined operator. The weights explicitly depend on xi zeros, so it does not supply an independent arithmetic proof of their positivity or an independent determinant identification.

The absolutely summable prime weights \(\Lambda(n)n^{-s}\), Re(s)>1, can be assigned to the same projections after reindexing n>=2. Their trace, determinant, positivity for real s>1, and exact tails are unchanged by this isometric transport. The Paper XV zero-counting obstruction therefore remains in force.

# F. The natural boost is mixing and excludes the arithmetic flow

## 16. Coefficient decay, trace decay, and compact commutants

The boost matrices satisfy \(g_{t+s}=g_tg_s\), preserve H, and have Euclidean operator norm \(e^{|t|}\). Strong continuity of sigma makes \(V_t=\sigma(g_t)\) a strongly continuous unitary group.

The assumed bound gives, for u,v in D,

\[
 |\langle v,V_tu\rangle|\leq C_{u,v}e^{-a|t|}\longrightarrow0.
\]

For arbitrary u,v in \(H_\sigma\), approximate both by vectors u_0,v_0 in D. Uniformly in t,

\[
 |\langle v,V_tu\rangle-\langle v_0,V_tu_0\rangle|
 \leq\|v-v_0\|\|u\|+\|v_0\|\|u-u_0\|.
\]

Taking the dense-domain limit proves coefficient decay on the whole Hilbert space, in both time directions. Every coefficient is continuous by strong continuity.

For a finite-rank operator, its trace coefficient is a finite sum of matrix coefficients. Approximate any T in \(S_1\) by finite-rank operators and use
\(|\operatorname{Tr}((T-T_0)V_t)|\leq\|T-T_0\|_1\), uniformly in t. Thus

\[
 t\longmapsto\operatorname{Tr}(TV_t)
\]

is continuous and tends to zero as \(|t|\to\infty\), without a positivity assumption on T.

An eigenvector would have a coefficient of constant nonzero modulus, so none exists. On a nonzero finite-dimensional invariant subspace, every matrix entry of the restricted unitary matrices would tend to zero; their operator norms would then tend to zero, contradicting unitarity. Hence no such subspace exists.

If a compact K commutes with every V_t, then for any fixed u and any sequence \(t_n\to\infty\), \(V_{t_n}u\) tends weakly to zero. Compactness implies \(KV_{t_n}u\to0\) in norm. But this vector equals \(V_{t_n}Ku\), whose norm is constantly \(\|Ku\|\). Hence Ku=0 for every u and K=0. This handles nonnormal compact operators as well.

The stronger numerical exponent in the original source is not needed for these consequences; the packet's a>0 is enough. No decay claim about all unitary representations of G is made.

## 17. Pure-point intertwiners and the arithmetic obstruction

Let \(U_t\) be a unitary group with a complete orthonormal eigenbasis and let L be a bounded intertwiner into V_t. Each eigenbasis vector is mapped either to zero or to a boost eigenvector with the same character. The latter is impossible. Boundedness and completeness of the basis imply L=0.

Paper XV's arithmetic kernel does not tend to zero, unconditionally. It therefore cannot be a matrix coefficient or a trace coefficient of this boost. A symmetric cosine trace coefficient is an average of the coefficients at t and -t, equivalently \(\operatorname{Tr}[T(V_t+V_{-t})/2]\), and also tends to zero. It cannot equal that kernel either.

Under RH the arithmetic cyclic and full-multiplicity groups have complete eigenbases. The preceding intertwiner argument excludes every nonzero bounded intertwiner from either group into the boost model. No assertion about unbounded intertwiners or unrelated group actions is implied.

On the dense canonical coefficient classes,

\[
 f_u(xg)=l(\sigma(x)\sigma(g)u)=f_{\sigma(g)u}(x)
 \quad(u\in D).
 \tag{17.1}
\]

The isometry makes the canonical parameter u unique. Thus right translation on these classes is well-defined and norm preserving, with inverse corresponding to \(g^{-1}\). It extends uniquely to the closed image \(\mathcal B_\sigma=\mathcal JH_\sigma\), where its action is exactly

\[
 \mathcal J\sigma(g)\mathcal J^{-1}.
 \tag{17.2}
\]

This is the precise closed-submodel assertion. It does not claim that composing an arbitrary nu-almost-everywhere representative with right translation is defined on all ambient L2, since right quasi-invariance of nu was not assumed. For parameters outside D, (17.2) supplies the bounded extension; no pointwise extension of l outside its domain is invented.

All the boost conclusions transfer through this isometry. In particular, any nonzero compact xi-realizing operator on this submodel fails to commute with the natural boost. Its valid determinant and finite convolution approximations in E are unaffected by that noncommutation.

# G. Additional finite statements

## 18. Threshold determinants

For each row i of the k-by-k matrix, define \(m_i\) to be the number of the first k lambda entries exceeding u_i. The no-cross-equality hypothesis makes the row exactly a suffix of ones beginning at column \(m_i\). The decreasing u sequence gives

\[
 0\leq m_0\leq\cdots\leq m_{k-1}\leq k.
\]

If an \(m_i=k\), that row is zero. If two thresholds coincide, two rows coincide. Otherwise the k thresholds are distinct elements of \(\{0,\ldots,k-1\}\), so necessarily \(m_i=i\). In that case the matrix is upper triangular with all diagonal entries one and determinant one. These exhaust the possibilities.

The condition \(m_i=i\) is exactly \(\lambda_i<u_i\) for all i together with \(u_{i+1}<\lambda_i\) for i<k-1. Strictness uses the excluded cross equalities. The extra lambda entries beyond the first k play no role in this matrix. The case k=1 is included.

## 19. The ordered algebra-valued determinant

Because u is central, the displayed finite sum is a polynomial of degree at most n with coefficients in the algebra. To obtain a term \(u^n\), every factor must contribute its u delta term, forcing the identity permutation. Its coefficient is the algebra unit. The algebra is nonzero, so this polynomial is monic of exact degree n. The n=0 empty convention, if used, gives the constant polynomial one.

For the value on v, consider a nonidentity permutation sigma and let m be its largest moved column. Every later column j>m is fixed. Its diagonal factor acts on v as the scalar \(u-j+\nu_j\), so the product of all those rightmost factors leaves a scalar multiple of v. Since the higher columns are fixed, injectivity of sigma forces \(\sigma(m)<m\). The factor in column m is then \(E_{\sigma(m),m}\), which annihilates v by hypothesis. Thus every nonidentity term vanishes without commuting any operators.

The identity term successively applies diagonal eigenoperators to v and gives

\[
 q\det_E(u)v=\prod_{j=0}^{n-1}(u-j+\nu_j)v.
\]

Substituting the central variable \(u=Y+(n-1)/2\) proves the stated formula. **No Lie commutator relation is needed for this value alone.** The increasing-column product order is essential to the rightmost-factor argument. Nothing here asserts that the polynomial is central in the algebra.

A fixed scalar polynomial has finitely many zeros unless it is identically zero. A finite determinant with polynomial scalar entries is such a polynomial; if identically zero it still cannot equal G, because G(0)=1. Otherwise it cannot equal G because the given xi construction has infinitely many zeros. This is a fixed finite-degree obstruction, not a prohibition on a separately controlled infinite limit.

## 20. Exterior coefficients and the analytic limit requirement

In a basis of a finite-dimensional space, the trace of \(\Lambda^jA\) is the sum of all principal j-by-j minors of A. Expanding \(\det(I-wA)\) by these minors gives

\[
 \det(I-wA)=\sum_{j=0}^{\dim E}(-w)^j\operatorname{Tr}(\Lambda^jA).
\]

This proof does not assume A is diagonalizable or normal. The j=0 term is one. For a sequence converging in trace norm, passage to the ordinary determinant is justified by (1.1), uniformly on every bounded w disk. A formal finite exterior identity alone does not establish that analytic continuation or convergence when dimensions grow.

## 21. The elliptic example and its Frobenius obstruction

The projective equation is

\[
 Y^2Z=X^3-XZ^2.
\]

In characteristic three the derivative with respect to X of
\(Y^2Z-X^3+XZ^2\) is \(Z^2\). A singular point would therefore have Z=0, then X=0 from the equation; at \([0:1:0]\) the derivative with respect to Z is \(Y^2\ne0\). Thus the projective cubic is smooth. A smooth plane cubic has genus one, by the standard plane-curve genus formula, and the displayed rational point at infinity makes it an elliptic curve.

For each x in \(\mathbb F_3\), \(x^3-x=0\). The only solution of \(y^2=0\) is y=0. Thus there are three affine rational points and the one point at infinity, for a total of four.

Use explicitly the classical elliptic-curve theorem: for an elliptic curve over \(\mathbb F_q\), the Frobenius endomorphism has characteristic polynomial
\(X^2-tX+q\), where \(t=q+1-\#E(\mathbb F_q)\), and the degree-one zeta factor is \(1-tT+qT^2\). This is the known input authorized by the packet, not a claim proved by the point count alone.

Here t=0 and q=3, so the factor is \(1+3T^2\) and the Frobenius eigenvalues are \(\pm i\sqrt3\). The normalized eigenvalues are i,-i. We use the Frobenius convention giving this zeta factor, equivalently the degree-q elliptic Frobenius endomorphism; no inverse-Frobenius convention is silently substituted.

In any complex realization with these eigenvalues, a nonzero scalar multiple still has a nonzero opposite pair of eigenvalues. They cannot both be nonnegative real numbers. Hence no such scalar multiple is positive, regardless of a choice of positive Hilbert inner product. The spectral obstruction already suffices; no unsupported positivity interpretation of finite-field Frobenius is made.

## 22. Reconstruction disposition and exact boundaries

All substantive packet clauses are proved under their stated mathematical hypotheses and the explicit standard conventions above. The one numerical qualification is in A's q=3 example: its displayed imaginary eigenvalue and cubic trace use the canonical additive character; the conjugated character gives the conjugated alternative. This qualification was identified and reported before preservation, and the original packet itself was left unchanged.

The convolution conclusions use the mixed norm and integrable projector identities as hypotheses. Their representation-theoretic existence has not been invented or attributed to Schur orthogonality alone. The kernel proof establishes almost-everywhere absolute convergence and actual integral action, while avoiding unsupported point-evaluation bounds. Right translation is asserted on the canonical dense coefficient subspace and its unique bounded extension to the closed isometric image, with no ungranted ambient quasi-invariance.

The signed Gram scalar has a precise positive chart and determinant-line geometry, but its direct kernel and group function fail positive type. The normalized negative-line transform has an explicit positive feature map and valid finite-measure determinant, without a xi identification. Positive period limits require the exact common-space summability and coefficient identities stated above. The natural boost's mixing excludes the arithmetic pure-point flow and compact commutation, without invalidating the separately constructed weighted determinant models.

No RH, prime number theorem, simplicity of xi zeros, source-specific character theorem, or historical label correspondence has been assumed beyond the packet's explicit prior results. No target/source proof or external lookup preceded this record.

**End of the initial A–G portion. The following statement-only supplement was received after this portion was written but before the first immutable preservation.**


# Original statement-only supplement: E1–E2

## 23. E1: splitting the arithmetic atoms before applying the scalar transform

This section reconstructs VOL_III_D_SCHEMES_16_statement_only_supplement.md, whose complete statement-only contents were read at the time and digest recorded in Section 0. No source or target proof was supplied or opened. It is part of the first preserved original, not a post-seal revision.

Assume precisely the equivalent RH/boundedness/positive-definiteness conditions specified in Paper XV. The permitted conclusion supplies a countable positive-frequency set Gamma_K, positive masses \(a_K(\lambda)\), integer multiplicities

\[
 m_K(\lambda)=(\lambda^2+1/4)a_K(\lambda)\in\mathbb Z_{>0},
\]

a positive lower bound for the frequencies, and the summable full-multiplicity inverse-square spectrum with determinant G.

The set of pairs \((\lambda,r)\), \(1\leq r\leq m_K(\lambda)\), is countable; in the xi setting it is infinite. Choose a bijection with the fixed orthonormal system in the convolution model, and write its projections as \(P_{\lambda,r}\). This changes neither the model's measures, side space, l, sigma, nor d.

The scalar calculation is exact:

\[
 c_\lambda=\frac{a_K(\lambda)}{m_K(\lambda)}
           =\frac1{\lambda^2+1/4},\qquad
 0<c_\lambda<4,
\]

and

\[
 \beta_\lambda
 =\frac{c_\lambda}{1-c_\lambda/4}
 =\frac{a_K(\lambda)}{m_K(\lambda)-a_K(\lambda)/4}
 =\frac1{\lambda^2}. \tag{23.1}
\]

In particular the denominator in the mass version is strictly positive. If every frequency is at least delta>0, then
\(c_\lambda\leq(\delta^2+1/4)^{-1}<4\), so the separation from the singular value four is uniform.

The known full-multiplicity summability gives

\[
 \sum_{\lambda\in\Gamma_K}
       \sum_{r=1}^{m_K(\lambda)}\beta_\lambda
 =\sum_\lambda m_K(\lambda)\lambda^{-2}<\infty.
\]

Therefore E's theorem applies directly. Every finite partial sum is positive and is the bounded extension of the corresponding finite source convolution. The positive trace-class limit has exact trace-norm tail equal to the sum of the omitted \(\lambda^{-2}\) weights, with each omitted multiplicity copy counted. It has the almost-everywhere absolutely convergent kernel and product-L2 kernel proved in Section 14.

For clarity the scalar transform also has a valid operator form. Set
\(\widetilde C=\sum_{\lambda,r}c_\lambda P_{\lambda,r}\). It is positive trace class, since \(c_\lambda\leq\beta_\lambda\), and \(\|\widetilde C\|<4\). Thus its inverse \( (I-\widetilde C/4)^{-1}\) is bounded on the common space, including the complementary zero summand, and

\[
 T_\beta=\widetilde C(I-\widetilde C/4)^{-1}.
\]

The isometry that sends the known frequency-multiplicity basis of \(B_K\) to the selected Bessel vectors gives

\[
 T_\beta=VB_KV^*,\qquad
 \det(I-wT_\beta)
   =\prod_{\lambda\in\Gamma_K}(1-w/\lambda^2)^{m_K(\lambda)}
   =G(w).
 \tag{23.2}
\]

The operator is \(B_K\) plus zero on the orthogonal complement of the isometric image. This identification is unitary on the image, but the embedding depends on the chosen orthonormal Bessel vectors and enumeration; no canonical embedding is asserted.

Using one atom mass on one projection is not this operation. The mass already aggregates m copies of the completed eigenvalue, and the transform \(c\mapsto c/(1-c/4)\) is nonlinear. Even after transforming a raw mass, one projection still has multiplicity one. As a purely algebraic multiplicity diagnostic, not a statement about actual xi zero locations, take lambda=1 and m=2. Then a=8/5, the split c=4/5, and the correct two inverse-square weights are 1,1, giving \((1-w)^2\). A single raw-mass weight gives \(1-(8/5)w\); transforming that raw mass on one projection gives \(1-(8/3)w\). Neither is the correct determinant.

The Fourier averages reconstruct these masses only under the explicit RH-equivalent input supplied by Paper XV. The present transport into a fixed convolution model is not an independent proof of RH, nor does it prove the unprovided coefficient identity (10.1) for a particular finite signed period expansion.

## 24. E2: the actual prime-weight convolution family

Reindex the same fixed projections by n>=2, with underlying unit vectors \(u_n\in D\). For s with sigma=Re(s)>1, define
\(\beta_n(s)=\Lambda(n)n^{-s}\), using the real logarithm of the positive integer n. Then

\[
 \sum_{n\geq2}|\beta_n(s)|
 =\sum_{n\geq2}\Lambda(n)n^{-\sigma}
 \leq\sum_{n\geq2}(\log n)n^{-\sigma}<\infty.
\]

Equations (13.1)–(13.2) give, in this same fixed common model,

\[
 \|A(s)-A_N(s)\|_1
   =\sum_{n>N}\Lambda(n)n^{-\sigma},
\]

\[
 \operatorname{Tr}A(s)
   =\sum_{n\geq2}\Lambda(n)n^{-s}
   =-\frac{\zeta'(s)}{\zeta(s)},
\]

and

\[
 \det(I-wA(s))
   =\prod_{n\geq2}(1-w\Lambda(n)n^{-s}). \tag{24.1}
\]

The last trace equality uses exactly the granted classical logarithmic-derivative series in its absolute-convergence half-plane. Normality follows from the fixed orthogonal diagonalization. For real s>1 every weight is nonnegative and hence all finite sums and the limit are positive.

For each finite N, the actual source convolution kernel is

\[
 \sum_{2\leq n\leq N}\Lambda(n)n^{-s}e_{u_n}.
\]

The assumed convolution identity and finite linearity show that its action on the original function domain has bounded extension exactly \(A_N(s)\). The common-space construction therefore realizes the prime family as genuine finite convolutions, rather than merely asserting a formal diagonal analogy.

At s=2, the permitted Paper XV obstruction applies to the exact product in (24.1). In explicit terms its zero count is
\(O(\sqrt{R\log R})\), while that of G is asymptotic to
\((4\pi)^{-1}\sqrt R\log R\). A fixed nonzero rescaling changes R only by a constant factor, and multiplication by a zero-free entire function changes no zero multiplicity. Isometric transport plus a zero summand also changes no determinant. Consequently this convolution determinant cannot become G by either permitted modification.

Thus E1 and E2 occupy different logical positions. E1 transports an already reconstructed full xi spectrum after an RH-equivalent premise. E2 gives independent prime weights in the same analytic model, but its determinant has the proved incompatible divisor. Neither supplies the missing positive-Gram identification for a particular signed finite period formula.

**End of the complete original, including the pre-preservation statement-only supplement. No Paper XVI external proof or source exposure preceded its preservation.**
