# Paper XVI: statement-only reconstruction packet

Prepared after Paper XV's publication gate. This packet contains definitions, hypotheses and claims, not their source proofs. Reconstruct and attack the claims before opening any target manuscript, source ledger, other worker's proof, research cache or external literature. Preserve the first complete reconstruction as an immutable original with a timestamp, SHA256 and read-only mode; perform any later source-aware self-audit in a different file. Record prior mathematical exposure honestly. The model is GPT-6 Astra (OpenAI), ChatGPT Pro mode; the runtime does not expose its effort setting. No human or different-model check is claimed.

All Hilbert spaces are complex, with inner products conjugate-linear in the first variable. Write (aa^*x=\langle a,x\rangle a), (S_1) for the trace-class ideal, and use the ordinary Fredholm determinant (\det(I-wT)). Classical finite-dimensional linear algebra and the already proved ordinary determinant theorem for (S_1) may be used as known inputs. The claims below may be regrouped into the paper's lettered main theorems; all their substantive clauses require reconstruction or a precise counterexample/repair.

## A. Weighted finite paths, exact determinant relation, and sharp counting bound

Let (q) be a prime power, (\psi\colon\mathbb F_q\to\mathbb C^\times) a nontrivial additive character, (h\ne0), (t\colon\mathbb F_q\to[0,\infty)), (D=\operatorname{diag}(t)), (a_x=\sqrt{t(x)}), (K_h(x,y)=\psi(hxy)), (A=D^{1/2}K_hD^{1/2}), and (P=aa^*). Counting measure defines all vector norms. For (k\ge1), let

\[
Q_k(x)=\sum_{i=1}^{k-1}x_ix_{i+1},\qquad
S_k(h)=\sum_{x\in\mathbb F_q^k}\Bigl(\prod_{i=1}^kt(x_i)\Bigr)\psi(hQ_k(x)),
\quad N_k=\sum_{Q_k(x)=0}\prod_i t(x_i),\quad M=\sum_x t(x).
\]

Then (S_k(h)=a^*A^{k-1}a=\operatorname{Tr}(A^{k-1}P)). In contrast,
\[
\operatorname{Tr} A^k=\sum_{x_1,\ldots,x_k}\prod_i t(x_i)\,
\psi\!\left(h\left(\sum_{i<k}x_ix_{i+1}+x_kx_1\right)\right).
\]
For (z) sufficiently small,
\[
\sum_{k\ge1}S_k(h)z^{k-1}
=-\left.\partial_u\log\det(I-zA-uP)\right|_{u=0}.
\]
For (k\ge2), (qN_k=M^k+R_k), with
\[
|R_k|\le(q-1)q^{(k-1)/2}\|t\|_2^2\|t\|_\infty^{k-2}.
\]
The numerical constant is attained when (t\equiv1) and (k\ge3) is odd. At (k=2), interpret the zero exponent as1, including (t=0).

On (\mathbb Z/q\mathbb Z) for an arbitrary integer (q\ge2), with (\psi_h(x)=e^{2\pi i hx/q}), the same definitions give instead the valid bound
\[
|R_k|\le q^{(k-1)/2}\|t\|_2^2\|t\|_\infty^{k-2}
\sum_{h=1}^{q-1}\gcd(h,q)^{(k-1)/2},\qquad k\ge2.
\]
The prime-form bound fails for (q=4,t\equiv1,k=3). The stated formula is not a valid general (k=1) bound, even over a prime field; give a positive-weight counterexample where its right side is defined.

For (q=3,h=1,t\equiv1), (K) has eigenvalues (\sqrt3,-\sqrt3,i\sqrt3), (S_3=9), (\operatorname{Tr}K^2=3), (\operatorname{Tr}K^3=-3i\sqrt3). Thus (K) is not self-adjoint and no nonzero complex scalar multiple is positive. These are failures of these exact finite identifications, not impossibility claims for every alternative model.

## B. Signed Gram determinants and their precise positive geometry

Let (r,k\) be nonnegative integers, (q=r+1), and let (h(u,v)=u^*Hv) be a nondegenerate Hermitian form of signature ((r+k,r+1)) on (\mathbb C^{2r+k+1}). Let (E,F\) be matrices with (r) linearly independent columns, and let (z,y) satisfy
\[
E^*HE=F^*HF=0,\quad E^*Hz=0,\quad F^*Hy=0,\quad
h(z,z)=-T<0,\quad h(y,y)=-T'<0.
\]
Put
\[
C=E^*HF,\quad b=E^*Hy,\quad c=z^*HF,\quad d=z^*Hy,
\quad Z=\begin{pmatrix}C&b\\c&d\end{pmatrix},
\quad S=|\det Z|^2-TT'|\det C|^2.
\]
The (0\)-by-(0) matrix is invertible and has determinant1. For (X=[E,z,F,y]) and (M=X^*HX),
\[
S=(-1)^{r+1}\det M\ge0.
\]
If (M) is nonsingular, it has signature ((q,q)), and (S=\prod_j|\lambda_j(M)|>0). If (M) is singular, (S=0).

On the chart (\det C\ne0), set
\[
U=\operatorname{im}E+\operatorname{im}F,\quad
x=z-E(C^*)^{-1}c^*,\quad y_0=y-FC^{-1}b,
\quad s=d-cC^{-1}b,
\quad V_+=U^\perp\cap x^\perp,\quad p=y_0+(s/T)x.
\]
Then (V_+) is positive definite of dimension (k), (p\in V_+), and
\[
S=|\det C|^2T\,h(p,p)=\|\sqrt T(\det C)p\|_{V_+}^2.
\]
If (\det C=0), the definition gives (S=|\det Z|^2\). The (r=0) assertion is included. When (k=0), (S=0) for every admissible configuration.

On a nonsingular determinant line (\Lambda^{2q}(\operatorname{im}X)), the signed form ((-1)^q h^{[2q]}) is positive definite, where the exterior form is defined by determinants of pairings. On the full ambient (\Lambda^{2q}\mathbb C^{2r+k+1}), this signed form is indefinite for (k\ge2), is a positive line for (k=1), and is on the zero vector space for (k=0). A degenerate (M) does not give a positive metric on its nonzero wedge line.

The nonnegative scalar is not itself a positive-definite kernel. Specifically, take (r=0,k=2,H=\operatorname{diag}(1,1,-1)), restrict to vectors with (h(z,z)=-1), and set (K(z,z')=|h(z,z')|^2-1). This (K), and the corresponding scale-invariant kernel
\[
\frac{|h(z,z')|^2-T(z)T(z')}{T(z)T(z')}
\]
on arbitrary negative vectors, fail to be positive semidefinite and cannot be pointwise limits of positive semidefinite kernels. They also fail conditional negative semidefiniteness, and so are not squared Hilbert distances. Give explicit admissible two- and three-point counterexamples.

On (U(2,1)), with (z_0=(0,0,1)^T), the function (F(g)=|h(z_0,gz_0)|^2-1) fails positive type and cannot be (\operatorname{Tr}(A\pi(g))) for a unitary representation and a positive trace-class (A), nor a pointwise limit of functions of positive type. These claims concern the direct scalar only.

## C. The normalized negative-line transform and its finite-measure determinant

Let (k\ge1), let (h) have matrix (\operatorname{diag}(I_k,-1)), and let (T(z)=-h(z,z)>0). For (a>0), put
\[
F_a([z],[z'])=\left(\frac{T(z)T(z')}{|h(z,z')|^2}\right)^a.
\]
This is well-defined on negative projective lines, continuous, (U(k,1))-invariant, positive definite, and has diagonal1. In ball coordinates (x,y\in\mathbb B^k), it is
\[
F_a(x,y)=\frac{(1-\|x\|^2)^a(1-\|y\|^2)^a}{|1-\langle x,y\rangle|^{2a}}.
\]
There is an explicit continuous map (x\mapsto v_x) into the unit sphere of a separable Hilbert space such that (F_a(x,y)=\langle v_x,v_y\rangle). This positivity is a known type of ball kernel; reconstruction is required here, but the paper will credit the opened earlier source rather than claim priority.

For every finite positive Radon measure (\nu) on this open ball, the Bochner integral
\[
T_{a,\nu}=\int v_xv_x^*\,d\nu(x)
\]
is positive trace class, has trace (\nu(\mathbb B^k)), and is a trace-norm limit of finite positive rank-one sums in this same space. It satisfies the entire, locally uniformly absolutely convergent formula
\[
\det(I-wT_{a,\nu})=
\sum_{n=0}^\infty\frac{(-w)^n}{n!}
\int_{(\mathbb B^k)^n}\det[F_a(x_i,x_j)]_{i,j=1}^n\,d\nu^n.
\]
For (\nu=\sum_{j=1}^N b_j\delta_{x_j}), (b_j\ge0), this is exactly
\[
\det[\delta_{ij}-w\sqrt{b_ib_j}F_a(x_i,x_j)]_{i,j=1}^N.
\]
Zero total measure, zero weights, repeated points and rank deficiency are included. No RH or zero data enters this construction. Do not infer a desired xi determinant from positivity alone.

## D. Positive period frames and exact continuation conditions

Let (W) be a Hilbert space. For each index (j), suppose a map (l_j), a positive number (d_j), and an operator-valued expression (\operatorname{be}_j(x,v)) obey
\[
\operatorname{be}_j(x,v)\eta=\langle l_j(v),\eta\rangle l_j(x)
\]
on two specified vector domains. Choose (v_j) in their intersection and (t_j\ge0), and set (a_j=\sqrt{t_jd_j}\,l_j(v_j)). For finite (I),
\[
A_I=\sum_{j\in I}t_jd_j\operatorname{be}_j(v_j,v_j)=\sum_{j\in I}a_ja_j^*\ge0,
\quad \operatorname{Tr}A_I=\sum_{j\in I}\|a_j\|^2,
\]
and
\[
\det_W(I-wA_I)=\det_{\mathbb C^I}(I-w[\langle a_i,a_j\rangle])
=\sum_{J\subset I}(-w)^{|J|}\left\|\bigwedge_{j\in J}a_j\right\|^2.
\]

For a countable family in one common Hilbert space, possibly after specified compatible isometric embeddings, (A_N=\sum_{j\le N}a_ja_j^*) converges in trace norm if and only if (\sup_N\operatorname{Tr}A_N<\infty), equivalently (\sum_j\|a_j\|^2<\infty). The limit (A\ge0) has
\[
\operatorname{Tr}A=\sum_j\|a_j\|^2,\qquad \|A-A_N\|_1=\sum_{j>N}\|a_j\|^2.
\]
Its determinants converge locally uniformly. For the displayed period data the exact summability condition is (\sum_jt_jd_j\|l_j(v_j)\|^2<\infty).

If (W) is fixed of finite dimension (d), every such determinant and every locally uniform limit of them has degree at most (d); it cannot equal an entire function with infinitely many zeros. Likewise, a construction with integer-coordinate shifts (\nu\in\mathbb Z^n), (\sum_i|\nu_i|\le q_0), and fixed finite real parameters satisfying (100(q_0+1)\le ga,h), cannot send (q_0\to\infty) with those parameters fixed. Varying the parameters supplies no common-space compatibility by itself.

An integrated identity (d_j\int\|l_j(\sigma_j(g)v)\|^2d\nu(g)=\|v\|^2) alone gives no bound on arbitrary point values or their weighted sum. Give a continuous compactly supported unit-(L^2)-norm sequence with unbounded value at a fixed point; this is a logical counterexample, not an assertion that those functions are particular Bessel coefficients. Finally, positive (d_I) do not turn a signed period expansion with coefficients (\epsilon_I\kappa_{1,I}\overline{\kappa_{0,I}}d_I), (\epsilon_I\in\{1,-1}), into a sum of positive Gram minors, even when the two kappa factors coincide. State the exact further identity that would be needed, without claiming it exists.

## E. A common convolution model from explicit analytic inputs

This theorem uses known analytic identities as explicit hypotheses; do not invent a proof of the representation-theoretic existence of those inputs. Let (G=U(H)) for a Hermitian matrix of signature ((r+k,r+1)), (k\ge1), which on two orthogonal coordinate directions has matrix (\operatorname{diag}(1,-1)). Let (\sigma) be a strongly continuous irreducible unitary representation on a complete Hilbert space (H_\sigma), (w_0) a unit vector, and (D=\operatorname{span}\{\sigma(g)w_0:g\in G\}). Assume a nonzero left-invariant sigma-finite measure (\mu_G) supported on (G), (d>0), and Schur orthogonality, including integrability, in the convention
\[
\int_G\langle v,\sigma(g)u\rangle\overline{\langle v',\sigma(g)u'\rangle}\,d\mu_G(g)
=d^{-1}\langle u',u\rangle\langle v,v'\rangle.
\]
Let (W_p) be a finite-dimensional Hilbert space, (\nu) a sigma-finite measure supported on (G), and (l:D\to W_p) a map, not presumed bounded or linear as a point-evaluation map. Suppose the coefficient functions (f_u(x)=l(\sigma(x)u)) have measurable representatives in (L^2(\nu;W_p)) and belong to a specified vector space of functions (\mathcal D). Let (\mathcal B) be the closure of its classes in that (L^2) space. The known mixed norm identity is
\[
d\int\langle f_v(x),f_u(x)\rangle d\nu(x)=\langle v,u\rangle.
\]
For every unit (u\in D), assume the source's integrable convolution identity on (\mathcal D):
\[
(\operatorname{rconv}(e_u)W)(y)=
\int_G e_u(g)W(yg)d\mu_G(g)
=d\left(\int\langle f_u(x),W(x)\rangle d\nu(x)\right)f_u(y),
\quad e_u(g)=d\overline{\langle u,\sigma(g)u\rangle},
\]
for (y\in G). In the paper, the exact original analytic hypotheses supplying these two displayed identities will be compared separately; this packet does not treat them as conclusions proved from Schur orthogonality alone.

Then (u\mapsto\eta_u=\sqrt d[f_u]\) extends to an isometric embedding (\mathcal J:H_\sigma\to\mathcal B). The source convolution extends uniquely to the positive orthogonal rank-one projection (P_u=\eta_u\eta_u^*), with norm and trace1 and determinant (1-w).

The space (H_\sigma) is infinite-dimensional, and there is an infinite orthonormal sequence (u_j\in D). Its images (\eta_j) are orthonormal in the single fixed (\mathcal B), with the same measures, side space, (l,\sigma,d). For every complex (\ell^1) sequence (\beta_j), the sums
\[
T_N=\sum_{j\le N}\beta_jP_{u_j},\quad T_\beta=\sum_{j\ge1}\beta_jP_{u_j}
\]
have exact trace norm tail (\sum_{j>N}|\beta_j|), trace (\sum_j\beta_j), and determinant (\prod_j(1-w\beta_j)). They are normal, and (T_\beta\ge0) exactly when every \(\beta_j\ge0\) is real. Each finite (T_N) is the bounded extension of the actual finite convolution with (\sum_{j\le N}\beta_je_{u_j}). The unweighted sums have trace (N); weights (2^{-j}) give trace1 and tail (2^{-N}).

Using the stated representatives, the kernel
\[
K_\beta(x,y)=\sum_j\beta_j\eta_j(x)\eta_j(y)^*
\]
converges absolutely in matrix norm for almost every pair, belongs to (L^2(\nu\times\nu;\mathrm{HS}(W_p))), and represents (T_\beta) on (\mathcal B). Establish the pointwise and integral-operator assertions, not only the abstract diagonal operator.

As a known input from Paper XV, let (B=\operatorname{diag}(\gamma_j^{-2})\in S_1(\ell^2)) with determinant (G(w)=\Xi(\sqrt w)/\Xi(0)), one ordinate per signed pair with full zero multiplicity, and (B\ge0\iff\mathrm{RH}). Taking \(\beta_j=\gamma_j^{-2}\) yields (T_\beta=VBV^*=B\oplus0), under the natural isometry, with the same determinant and positivity equivalence. Its weights depend on the xi zeros; this does not construct an independent arithmetic identification. The prime weights (\Lambda(n)n^{-s}), \(\Re s>1\), can equally be assigned to these fixed projections and retain the prime-weighted obstruction of Paper XV.

## F. The natural boost action is mixing and cannot be the arithmetic pure-point flow

Retain (G,\sigma,D) above and assume, for some (a>0),
\[
|\langle v,\sigma(g)u\rangle|\le C_{u,v}\|g\|_{\mathrm{op}}^{-a}
\qquad(u,v\in D,\ g\in G),
\]
where the operator norm is on the finite-dimensional Euclidean coordinate space. The original source imposes the stronger (a\ge2(2r+k+1)^5); no claim about all representations is made. Let (g_t) be the identity off the positive-negative coordinate plane and the matrix \(\left(\begin{smallmatrix}\cosh t&\sinh t\\\sinh t&\cosh t\end{smallmatrix}\right)\) on it, and (V_t=\sigma(g_t)).

Then (V_t) is strongly continuous unitary and all matrix coefficients tend to0 as \(|t|\to\infty\). Every trace coefficient \(\operatorname{Tr}(TV_t)\), (T\in S_1), is continuous and tends to0. There are no nonzero boost eigenvectors, nonzero finite-dimensional invariant subspaces, or nonzero compact operators commuting with every (V_t).

Any bounded intertwiner from a unitary group having a complete orthonormal eigenbasis into (V_t) is zero. Thus, using Paper XV's proved arithmetic kernel nondecay and RH-conditional pure-point models as known inputs, its kernel cannot be a matrix coefficient, trace coefficient, or symmetric cosine trace coefficient of this boost; under RH the cyclic and full-multiplicity arithmetic groups admit no nonzero bounded intertwiner into it.

On the closed isometric image \(\mathcal B_\sigma=\mathcal JH_\sigma\), right translation of the canonical coefficient representatives is well-defined and has action \(\mathcal J\sigma(g)\mathcal J^{-1}\). Transfer the conclusions to that submodel only. No right-translation assertion on all ambient (L^2(\nu;W_p)) is given. In particular, any nonzero compact xi-realizing operator on this submodel cannot commute with the natural boost, although its determinant and finite convolution approximations remain valid.

## G. Additional finite statements

1. For strictly decreasing real (u_0>\cdots>u_{k-1}), \(\lambda_0>\cdots>\lambda_{n-1}\), (n\ge k\ge1), with no cross equality among the first (k) entries, the matrix \(C_{ij}=1_{\{u_i>\lambda_j\}}\), (0\le i,j<k), has determinant0 or1. It is1 exactly when \(\lambda_i<u_i\) for all (i<k\) and \(u_{i+1}<\lambda_i\) for all (i<k-1\).

2. In a nonzero unital complex algebra with a central variable (u),
\[
q\det_E(u)=\sum_{\sigma\in S_n}\operatorname{sgn}(\sigma)
\prod_{j=0}^{n-1}\bigl((u-j)\delta_{\sigma(j),j}+E_{\sigma(j),j}\bigr),
\]
with the product in increasing (j) order, is a monic degree-(n) polynomial. In a left module, if (E_{aa}v=\nu_av) and (E_{ab}v=0) for (a<b), then
\[
q\det_E\left(Y+\frac{n-1}{2}\right)v
=\prod_{j=0}^{n-1}\left(Y+\nu_j+\frac{n-1}{2}-j\right)v.
\]
Check whether any Lie commutator assumption is needed for this value alone. This does not assert centrality of the ordered determinant in the algebra. A fixed scalar polynomial or polynomial-entry finite determinant cannot equal (G), which has infinitely many zeros.

3. For an ordinary finite endomorphism (A), \(\det(I-wA)=\sum_j(-w)^j\operatorname{Tr}(\Lambda^jA)\); under trace-class convergence use the already proved analytic determinant continuity, not a formal exterior identity alone.

4. The smooth projective curve over \(\mathbb F_3\) defined by \(y^2=x^3-x\) is elliptic, has four rational points, and its degree-one zeta factor is (1+3T^2). The normalized Frobenius eigenvalues are \(i,-i\); no nonzero complex scalar multiple of Frobenius is positive on a complex realization. The classical elliptic-curve trace/characteristic-polynomial theorem may be used as a known input, explicitly stated, rather than reproved here.

Keep any uncertainty or repair at its exact clause. Finite computations may supplement but never replace the written general proof. Later source matching, known-result credit, and the unresolved historical label correspondences are separate tasks and must not be invented by the reconstruction.
