# Independent reconstruction of the all-degree coherent Hasse-integrality theorem

**Reviewer:** GPT-6 Astra Pro, `/root/blind_block`; same-model auxiliary review, numerical effort unexposed. No human, different-model, or proof-assistant validation is claimed.

**New-input packet:** `return/research/block/BLIND_ALL_DEGREE_HASSE_STATEMENT.md`, SHA-256 `06025f40fef025b5418498cfd892ce1a05b3dfb4f46c2a42bcb046d40c3345a3`. Read and hash-verified at 2026-11-27 09:12:37 UTC.

## 1. Verdict and dependency boundary

**The stated theorem is valid.** This report reconstructs a full proof using the permitted cubic theorem and standard basic facts, and proves the additional restriction, tangency, and component arguments needed for higher degrees.

The key restriction has three reduced factors: the two component Hasse polynomials and one irreducible tangency factor. Their bidegrees prove the induction step whenever the two component degrees differ. The remaining degree-two case is settled by the four Frobenius summands and the transitive action of ordinary two-torsion translations; it does not require an unproved component-joining assertion.

The tangency claim in characteristic two is treated explicitly. A smooth ordinary cubic curve has a Cartier-stable, eight-dimensional subcanonical linear series. Its tangent lines can be reconstructed from Frobenius, and an elementary Clifford-type argument excludes a common point of all tangent lines. These facts prove the existence of a hyperplane section with exactly one double zero and all other zeros simple. A direct rank-two finite-algebra calculation then proves that the tangency factor has multiplicity one.

No current author proof, higher-degree manuscript, root proof note, or newer candidate-proof file was read. Prior cubic-related exposures are disclosed separately in `exposure.md`. The only previously established research theorem used as an input is the cubic assertion expressly permitted by the packet.

## 2. Notation, degree, and nonvanishing

Put

\[
M=\mathcal O_A(3\Theta),\qquad L_d=M^d,\qquad
n_d=h^0(A,L_d)=9d^2,\qquad P_d=\mathbf P(H^0(A,L_d)).
\]

The usual ample-line-bundle cohomology on an abelian surface gives

\[
H^i(A,L_d)=H^i(A,L_d^{-1})=0\quad(i=1),
\qquad h^2(A,L_d^{-1})=n_d.
\]

Also \(\omega_A\simeq\mathcal O_A\), \(h^1(A,\mathcal O_A)=2\), and \(h^2(A,\mathcal O_A)=1\). We use that \(M\) is very ample and therefore so is each \(L_d\). The basic cohomology and intersection formulas are recalled in Mumford (1966, §1, basic facts II–IV, p. 289); very ampleness of the third power is the standard Lefschetz theorem (see the precise basic statement in Genestier and Ngô, §2.2, Theorem 2.2.3).

Apply cohomology to the universal-divisor sequence on \(A\times P_d\). The result includes

\[
0\longrightarrow H^1(A,\mathcal O_A)\otimes\mathcal O_{P_d}
\longrightarrow E_d\longrightarrow\mathcal K_d\longrightarrow0,
\]

where

\[
0\longrightarrow\mathcal K_d\longrightarrow
H^2(A,L_d^{-1})\otimes\mathcal O_{P_d}(-1)
\longrightarrow H^2(A,\mathcal O_A)\otimes\mathcal O_{P_d}
\longrightarrow0.
\]

The last map is the universal nonzero evaluation functional, so it is surjective. Thus \(\mathcal K_d\simeq\Omega^1_{P_d}\), and

\[
\operatorname{rank}E_d=n_d+1,
\qquad\det E_d\simeq\mathcal O_{P_d}(-n_d).
\tag{2.1}
\]

The cohomology calculation holds for every effective member, including singular and nonreduced ones: the same sequence gives \(h^0(\mathcal O_C)=1\) and \(h^1(\mathcal O_C)=n_d+1\). Cohomology and base change therefore give the stated vector bundle, not merely a bundle on the smooth locus. Its Frobenius determinant is a homogeneous polynomial \(H_d\) of degree \(n_d\), possibly zero at this stage.

It is nonzero. Choose \(d\) smooth ordinary members of \(|M|\), successively generally enough that their intersections are transverse and there are no triple points. The allowed cubic input supplies the nonempty open set of smooth ordinary choices. Very ampleness supplies the required transverse intersections. Their connected nodal union belongs to \(|M^d|\).

For two proper-intersecting connected divisors \(C_1,C_2\), with reduced finite intersection \(Z\), the exact sequence

\[
0\to\mathcal O_{C_1\cup C_2}\to
\mathcal O_{C_1}\oplus\mathcal O_{C_2}\to\mathcal O_Z\to0
\tag{2.2}
\]

gives a Frobenius-compatible extension of \(H^1(\mathcal O_{C_1})\oplus H^1(\mathcal O_{C_2})\) by \(H^0(\mathcal O_Z)/k\). Frobenius is bijective on the last space because \(Z\) is reduced over the algebraically closed field. Induction on the components shows that the nodal union is Frobenius-bijective. Consequently \(H_d\ne0\) for all \(d\).

## 3. The required simple-tangency lemma for cubic curves

Fix a smooth ordinary \(C\in|M|\), which exists by the permitted cubic input. Adjunction gives

\[
g(C)=10,\qquad K_C\simeq M|_C,\qquad\deg K_C=18.
\]

Let

\[
W=\operatorname{im}\bigl(H^0(A,M)\longrightarrow H^0(C,K_C)\bigr).
\]

The kernel is the one-dimensional space defining \(C\), so \(\dim W=8\). Since \(M\) embeds \(A\), the restricted series \(W\) embeds \(C\) as a nondegenerate smooth curve in \(\mathbf P(W^*)=\mathbf P^7\).

We will prove that a general tangent hyperplane to this embedded curve has contact order exactly two at one point and meets it simply everywhere else. None of those conclusions is assumed from a characteristic-zero duality theorem.

### 3.1 Cartier stability and a fixed basis

Under Serre duality, \(W\) is the annihilator of

\[
\operatorname{im}\bigl(H^1(A,\mathcal O_A)\to H^1(C,\mathcal O_C)\bigr).
\]

Indeed this is the dual description of the connecting map in
\(0\to\mathcal O_A\to M\to K_C\to0\), using a trivialization of \(\omega_A\). The ambient image is Frobenius-stable. The Cartier/Frobenius adjunction

\[
\langle\omega,Fv\rangle=\langle\mathcal C\omega,v\rangle^2
\tag{3.1}
\]

therefore makes \(W\) Cartier-stable. Because \(C\) is ordinary, Cartier is bijective on \(H^0(C,K_C)\), and hence on \(W\). The local Cartier formula and the precise semilinear adjunction are those of Achter and Howe (2020, §§2.2 and 2.4).

An invertible square-root-semilinear map over an algebraically closed field has a basis of fixed vectors. One elementary justification is to apply the following argument to its square-semilinear inverse. For an invertible matrix \(A\), the equations \(x^{[2]}=Ax\) define a finite étale scheme of length \(2^r\): the leading equations are the pure squares and the Jacobian is \(A\). Thus there is a nonzero fixed vector. Pass to its quotient, argue by induction, and lift quotient fixed vectors by solving equations \(b^2-b=c\). This constructs a fixed basis.

Choose accordingly \(\omega_1,\ldots,\omega_8\in W\) with \(\mathcal C\omega_i=\omega_i\). For a separating rational parameter \(t\), write

\[
\omega_i=f_i\,dt,\qquad f=(f_1,\ldots,f_8).
\]

In characteristic two, the local Cartier formula is
\(\mathcal C(f_i\,dt)=(\partial f_i/\partial t)^{1/2}dt\). Hence

\[
D_1f=f^{[2]}.
\tag{3.2}
\]

The embedded point is \([f]\), and its projective tangent line is

\[
\ell=\langle f,f^{[2]}\rangle.
\tag{3.3}
\]

### 3.2 The tangent-line map is generically geometrically injective

Generically \(f,f^{[2]},f^{[4]}\) are independent. Otherwise \(\ell^{[2]}=\ell\) on a dense open set. Such lines are the finitely many \(\mathbf F_2\)-rational points of the relevant Grassmannian. The tangent line would therefore be constant, placing the entire embedded curve in one line, contrary to nondegeneracy in \(\mathbf P^7\).

At a point where the three vectors are independent,

\[
\ell\cap\ell^{[2]}=[f^{[2]}].
\tag{3.4}
\]

Thus the tangent line determines the embedded point, since Frobenius is injective on geometric points. The tangent-line map from \(C\) to the Grassmannian is consequently generically geometrically injective. It is a nonconstant morphism of a proper curve, so distinct pairs of points with equal tangent lines form only a finite set outside the diagonal.

### 3.3 Generic contact order is two

Use the Hasse derivatives \(D_j\) for the separating parameter. Their identities give

\[
D_3f=D_2D_1f=D_2(f^{[2]})=(D_1f)^{[2]}=f^{[4]}.
\tag{3.5}
\]

If \(D_2f\) lay in the span of \(f,f^{[2]}\) at the generic point, write it as \(af+bf^{[2]}\). Applying \(D_1\), and using \(D_1D_2=D_3\), would place \(f^{[4]}\) in the same span, a contradiction. Therefore the second osculating plane is genuinely larger than the tangent line. A general hyperplane containing a generic tangent line has contact exactly two.

These derivative identities use Hasse derivatives, rather than ordinary second derivatives, which would vanish identically in characteristic two.

### 3.4 The tangent lines have no common point

Suppose every tangent line contains a fixed point \(z\in\mathbf P(W^*)\). The seven-dimensional hyperplane

\[
W_0=\{\omega\in W:\omega(z)=0\}
\]

then defines a projection of the curve with zero differential. Ratios of its sections have zero derivative, and hence are squares in \(k(C)\).

Let \(D\) be the fixed divisor of \(W_0\), and choose a nonzero \(\omega_0\in W_0\). Since every ratio \(\omega/\omega_0\) is a square, all local orders of members of \(W_0\) have the same parity. Consequently

\[
\operatorname{div}(\omega_0)-D=2E
\]

for an effective divisor \(E\), with \(\deg E\le9\). Taking square roots of the ratios embeds \(W_0\) semilinearly into \(H^0(C,\mathcal O_C(E))\). Thus, for \(Q=\mathcal O_C(E)\),

\[
h^0(Q)\ge7,\qquad \deg Q\le9.
\]

Riemann–Roch gives \(h^0(K_CQ^{-1})\ge7\). But multiplication of nonzero sections has no zero divisors, so its image has dimension at least

\[
h^0(Q)+h^0(K_CQ^{-1})-1\ge13.
\]

It lies in \(H^0(K_C)\), which has dimension ten, a contradiction. The dimension bound used here follows immediately from the projective dimension theorem: the projectivized kernel of a multiplication map with no zero decomposable tensor misses the Segre variety, forcing image dimension at least the sum of the two source dimensions minus one. Thus no additional Clifford theorem is being assumed.

### 3.5 A general tangent hyperplane has no second tangency

For a one-parameter family of pairwise intersecting projective lines, either all lines lie in a fixed plane or all pass through a fixed point. To check this, take two meeting lines and their plane; a line meeting both either lies in that plane or passes through their intersection. One line outside the plane then forces all the other lines through that intersection. Applied to the tangent lines, the plane alternative contradicts nondegeneracy, and the common-point alternative was excluded above. Thus two general tangent lines are skew.

The following incidence count now proves uniqueness of tangency. In \(\mathbf P^7\), hyperplanes containing two skew lines form a projective space of dimension three; pairs of points have dimension two. Their total incidence has dimension at most five. Distinct intersecting tangent-line pairs have parameter dimension at most one, and hyperplanes through their plane have dimension four, again giving at most five. Coincident tangent-line pairs are finite by §3.2, and their hyperplanes have dimension five. The tangent-hyperplane incidence itself has dimension six. Thus its general member has no second tangency.

Likewise hyperplanes with contact greater than two have incidence dimension at most five, by §3.3; finitely many exceptional points cause no increase. It follows that a general tangent hyperplane cuts on \(C\) exactly one double point and otherwise simple points.

**Conclusion of §3:** there exist sections of \(M|_C\), coming from \(H^0(A,M)\), with exactly one double zero and all remaining zeros simple. The same property holds for a general member of the tangent-hyperplane family.

## 4. The intersection determinant and the irreducible tangency divisor

Fix \(b\ge1\), and set

\[
B_b=P_1\times P_b,
\qquad\mu_b:B_b\longrightarrow P_{b+1},\quad(s,t)\longmapsto st.
\]

Let \(B_b^\circ\) be the open subset of pairs whose divisors have no common component. The intersection \(Z\) there is finite flat of degree

\[
M\cdot M^b=18b.
\]

The complement of \(B_b^\circ\) has codimension at least two. Indeed, for any fixed first divisor, its support has finitely many irreducible components. Sections of the very ample \(M^b\) vanishing on one such component form a linear subspace of codimension at least two, since the restriction to that curve has at least two independent sections. The common-component locus is closed by upper semicontinuity of intersection-fiber dimension; the fiber dimension bound gives the asserted global codimension.

### 4.1 Irreducibility of the tangency locus

Consider the incidence of triples \((p,s,t)\in A\times B_b\) such that

\[
s(p)=t(p)=0,\qquad ds_p\wedge dt_p=0.
\tag{4.1}
\]

Very ampleness makes each first-jet evaluation surjective. Over a fixed \(p\), after imposing the two values zero, the last equation is the determinant of an arbitrary two-by-two matrix of first derivatives. Its zero variety is irreducible, including the cases where one derivative vanishes. The remaining section coordinates are free. Thus this incidence is irreducible, of dimension \(\dim B_b-1\).

It has a point over \(B_b^\circ\): use the cubic curve and tangent section of §3, and, when \(b>1\), multiply the second section by \(b-1\) general cubic sections. Their zeros on the fixed cubic curve can be chosen simple and mutually disjoint, and disjoint from the first section's zeros. The incidence over \(B_b^\circ\) has finite fibers over \(B_b^\circ\), so its image is an irreducible divisor there. Its closure is an irreducible divisor \(T_b\subset B_b\).

This is exactly the locus of nonreduced finite intersection: the Jacobian criterion for a zero-dimensional complete intersection in the smooth surface is precisely (4.1). The divisor \(T_b\) dominates each factor of \(B_b\). For a general smooth member in either factor, there are sections in the other very ample system tangent at a point and not containing the curve; its embedded image is not a line. In particular, \(T_b\) is not a vertical or horizontal divisor.

### 4.2 The finite-algebra Frobenius determinant vanishes simply

Write \(q:Z\to B_b^\circ\). Frobenius gives

\[
F_{B_b}^*(q_*\mathcal O_Z)\longrightarrow q_*\mathcal O_Z.
\]

Its determinant \(\Delta_b\) is nonzero: transverse intersections give invertible Frobenius. Its zero support is precisely \(T_b\cap B_b^\circ\), because a finite algebra over an algebraically closed field has bijective Frobenius exactly when it is reduced.

We now check its multiplicity, rather than substituting an ordinary discriminant formula. Choose a pair provided by §3 and the product construction in §4.1. Its intersection has one length-two point and all remaining points reduced. At the length-two point of the fixed smooth cubic curve, choose a local parameter \(z\). Vary the tangent cubic section in a direction vanishing to order exactly one at that point. Such a direction exists because the restricted cubic series embeds the curve. The other cubic factors are units there.

After completing the one-parameter base, the rank-two local intersection algebra has a basis \(1,z\) and a relation

\[
z^2+a(u)z+c(u)=0,
\qquad a(u)=\gamma u+O(u^2),\quad\gamma\ne0.
\tag{4.2}
\]

One can see the coefficient directly: the varying local equation is
\(z(zv(z)+u w(z))\), with \(v(0)w(0)\ne0\); the second root has first-order displacement a nonzero multiple of \(u\). In the basis \(1,z\), the linearized Frobenius has matrix

\[
\begin{pmatrix}1&c(u)\\0&a(u)\end{pmatrix},
\]

whose determinant has order one. All the other local factors are étale and contribute units. Hence \(\Delta_b\) has order one on this test curve. Since its support is the one irreducible divisor \(T_b\), its divisor is exactly \(T_b\), with multiplicity one.

This calculation is why one must use the Frobenius determinant of the intersection algebra in characteristic two: the ordinary quadratic discriminant would be its square.

## 5. The full restriction formula, including singular component members

Over \(B_b^\circ\), the universal version of (2.2) gives an exact sequence of vector bundles with Frobenius

\[
0\longrightarrow (q_*\mathcal O_Z)/\mathcal O
\longrightarrow\mu_b^*E_{b+1}
\longrightarrow \operatorname{pr}_1^*E_1\oplus\operatorname{pr}_2^*E_b
\longrightarrow0.
\tag{5.1}
\]

Here the constant subbundle is generated by \(1\), on which Frobenius is the identity. It is a genuine subbundle even though \(18b\) is even; no division by the intersection length or use of a nonzero trace of \(1\) is involved. Consequently the Frobenius determinant on \((q_*\mathcal O_Z)/\mathcal O\) is the same as that on \(q_*\mathcal O_Z\).

Taking determinants in (5.1) proves the equality of Cartier divisors

\[
\mu_b^*D_{b+1}
=\operatorname{pr}_1^*D_1+\operatorname{pr}_2^*D_b+T_b
\quad\text{on }B_b^\circ.
\tag{5.2}
\]

All component cohomology here is the literal coherent cohomology in the packet. Neither smoothness nor ordinarity of the component members is needed for (5.1). Their constant \(h^0=1\) and constant \(h^1\) were proved in §2.

The complement has codimension at least two, and \(B_b\) is smooth. Thus (5.2) extends to an equality of divisors on all of \(B_b\). Let \(R_b\) be an irreducible bihomogeneous equation of \(T_b\). Such an equation exists because \(B_b\) is a product of projective spaces and \(T_b\) is an effective prime divisor. We obtain, up to a nonzero scalar,

\[
H_{b+1}(st)=H_1(s)H_b(t)R_b(s,t).
\tag{5.3}
\]

The multiplication map has \(\mu_b^*\mathcal O(1)=\mathcal O(1,1)\). Therefore the bidegree of the tangency factor is forced to be

\[
\deg R_b=
\bigl(n_{b+1}-9,\ n_{b+1}-n_b\bigr)
=\bigl(9b(b+2),\ 9(2b+1)\bigr).
\tag{5.4}
\]

The two component factors are vertical and horizontal, while \(T_b\) dominates both factors. Hence they have no common prime factor with \(R_b\). In particular, once \(H_b\) is known irreducible and reduced, the pullback (5.3) is a product of exactly three distinct irreducible factors, each with exponent one.

## 6. The exceptional induction step: degree two

For \(b=1\), (5.3) has three distinct factors of bidegrees

\[
(9,0),\quad(0,9),\quad(27,27).
\tag{6.1}
\]

Any homogeneous factor \(G\) of \(H_2\), of degree \(r\), pulls back to a nonzero polynomial of bidegree \((r,r)\), and it divides (5.3). Unique factorization therefore gives

\[
G(st)=c\,H_1(s)^\epsilon H_1(t)^\eta R_1(s,t)^\delta,
\qquad\epsilon,\eta,\delta\in\{0,1\}.
\]

Equality of the two bidegrees forces \(\epsilon=\eta\). The only proper positive degrees allowed are nine and twenty-seven. Thus, if \(H_2\) were reducible, it would have exactly two irreducible factors, of degrees nine and twenty-seven, each occurring once.

We exclude this possibility intrinsically.

### 6.1 A Cartier determinant for \(|6\Theta|\)

Let \(F:A\to A^{(2)}\) be relative Frobenius and put

\[
N=M^{(2)}\quad\text{on }A^{(2)}.
\]

Then \(F^*N=M^2=L_2\) and \(L_2^{(2)}=N^2\). Normalize the Cartier trace
\(\tau:F_*\mathcal O_A\to\mathcal O_{A^{(2)}}\) by \(\tau(1)=1\), which is possible because \(A\) is ordinary. Projection formula and multiplication give a bilinear map

\[
\beta:H^0(A,L_2)\times H^0(A,L_2)
\longrightarrow H^0(A^{(2)},N^2),\qquad
\beta(s,t)=\tau(st).
\tag{6.2}
\]

All spaces on the two sides relevant to a contraction have dimension thirty-six. Let \(B_s(t)=\beta(s,t)\).

The homogeneous polynomial \(\det B_s\) is a nonzero scalar multiple of the full coherent Hasse polynomial \(H_2(s)\). Here is the cohomological justification. In §2 the rank-thirty-five Euler kernel is the quotient of \(E_2\) by the constant rank-two ambient bundle. Its Frobenius is induced on
\(H^2(A,L_2^{-1})\otimes\mathcal O(-1)\) by Frobenius followed by multiplication by \(s\). Serre duality identifies the transpose of that map with the Cartier contraction (6.2). The quotient line \(H^2(A,\mathcal O_A)\) has nonzero Frobenius. The ambient \(H^1(A,\mathcal O_A)\) also has nonzero determinant. Hence the full, Euler-kernel, and contraction determinants differ only by nonzero constants. This argument applies over the full projective space and includes its singular members.

### 6.2 Four blocks and a connected scaling torus

For an ordinary abelian surface,

\[
F_*\mathcal O_A\simeq\bigoplus_{\chi\in K}\chi,
\qquad K=\ker(F^*:\operatorname{Pic}^0(A^{(2)})\to\operatorname{Pic}^0(A))(k),
\quad |K|=4.
\tag{6.3}
\]

These are the four two-torsion line bundles. This basic splitting is stated precisely in Sannai and Tanaka (2016, Lemma 4.5), with the duality interpretation of trace in their Remark 4.2. The relative-Frobenius version follows by the base-field twist. Equivalently, ordinary Frobenius is a torsor under \(\mu_2^2\), and (6.3) is its character grading. Multiplication respects the grading.

Thus

\[
V=H^0(A,L_2)=\bigoplus_{\chi\in K}V_\chi,
\qquad V_\chi=H^0(A^{(2)},N\otimes\chi),
\qquad\dim V_\chi=9.
\tag{6.4}
\]

The trace kills every nontrivial character summand: a nontrivial algebraically trivial line bundle has no nonzero morphism to \(\mathcal O\). Since every character has order two,

\[
\beta(V_\chi,V_\psi)=0\quad\text{if }\chi\ne\psi.
\tag{6.5}
\]

For fixed \(s=\sum s_\chi\), the nine columns of \(B_s\) belonging to \(V_\chi\) therefore depend only on \(s_\chi\). Scaling the four input summands independently gives

\[
H_2\bigl((\lambda_\chi s_\chi)_\chi\bigr)
=\left(\prod_{\chi\in K}\lambda_\chi^9\right)H_2(s).
\tag{6.6}
\]

The connected torus \((\mathbf G_m)^4\) consequently preserves each irreducible factor of \(H_2\): it cannot nontrivially permute the finite set of components. Every factor is therefore multihomogeneous for the four summands, with a nonnegative integer degree vector \((r_\chi)_{\chi\in K}\).

### 6.3 Ordinary two-torsion translations force degree divisibility by four

For \(a\in A[2](k)\), translation preserves \(L_2\), since
\(\phi_{L_2}(a)=6\phi_\Theta(a)=0\). It gives a projective linear transformation of \(P_2\) preserving its full Hasse divisor.

These translations permute the four summands (6.4) transitively. Indeed Frobenius commutes with translation, and

\[
t_{F(a)}^*(N\otimes\chi)
\simeq N\otimes\chi\otimes\phi_N(F(a)).
\tag{6.7}
\]

Here \(F\) is bijective on geometric two-torsion points, and
\(\phi_N=3\phi_{\Theta^{(2)}}\) induces an isomorphism from their group to the four two-torsion line bundles \(K\). Hence the shifts \(\chi\mapsto\chi\phi_N(F(a))\) act regularly on \(K\). The pairwise nonisomorphic line summands make this permutation intrinsic; the choices of theta lifts contribute only scalar linear maps within the summands.

If a degree-nine factor existed, it would be unique by (6.1), and thus fixed by all these translations. Its multidegree vector would be fixed by their transitive permutation action. All four \(r_\chi\) would be equal, forcing its total degree to be divisible by four. This contradicts degree nine.

Therefore \(H_2\) is irreducible. It has multiplicity one because its pullback in (5.3) is reduced. This settles the equal-degree case without any unproved boundary component identification.

## 7. Induction for every higher degree

Assume \(b\ge2\) and \(H_b\) is irreducible and reduced. The allowed cubic theorem and §6 start the induction. Put \(N=n_{b+1}\).

Suppose a homogeneous polynomial \(G\), of degree \(r>0\), divides \(H_{b+1}\). Its pullback is nonzero, because the pullback of the full polynomial is nonzero. By (5.3), it is a product of a subset of the three distinct irreducible factors:

\[
G(st)=c\,H_1(s)^\epsilon H_b(t)^\eta R_b(s,t)^\delta,
\qquad\epsilon,\eta,\delta\in\{0,1\}.
\]

Its equal bidegrees give

\[
r=9\epsilon+(N-9)\delta
=n_b\eta+(N-n_b)\delta,
\]

or

\[
9(\epsilon-\delta)=n_b(\eta-\delta).
\tag{7.1}
\]

Since \(n_b=9b^2>9\), and each difference is zero, one, or minus one with the same sign determined by \(\delta\), equality is possible only when both differences are zero. If \(\delta=0\), all exponents vanish and \(r=0\), excluded. If \(\delta=1\), all three exponents are one and \(r=N\). There is therefore no proper nonconstant factor.

Moreover, a repeated global factor would give a repeated factor in its nonzero pullback, contradicting the reduced factorization (5.3). Thus \(H_{b+1}\) is irreducible with multiplicity one. Induction proves this for all \(d\ge1\).

By §2 its degree is \(9d^2>0\). A nonzero positive-degree homogeneous polynomial on \(P_d\) has a nonempty zero scheme. The proof works over the algebraically closed field in the packet, and the same argument applies after any algebraically closed scalar extension. Hence \(D_d\) is nonempty and geometrically integral, of degree \(9d^2\), as claimed.

## 8. Scope checks and points that cannot be omitted

1. **The full coherent divisor is used throughout.** The vector-bundle and determinant calculations apply across singular members; the Mayer–Vietoris restriction is not limited to smooth curves or to a different convention for singular-curve ordinarity.
2. **The intersection contribution is essential.** On the product boundary it contributes the additional irreducible factor of bidegree \((9b(b+2),9(2b+1))\). Omitting it gives the wrong degree.
3. **Characteristic-two multiplicity is proved.** The determinant of Frobenius on the rank-two intersection algebra has a simple zero. Its square is the usual quadratic discriminant; replacing one with the other would spoil the argument.
4. **Simple tangency is not obtained from a general characteristic-zero Bertini assertion.** Section 3 proves it for the relevant restricted cubic series by Cartier, Hasse derivatives, and an elementary dimension bound. Products then supply it for every needed higher-degree boundary.
5. **The equal-degree step needs an extra argument.** Bidegrees alone leave degrees nine and twenty-seven at \(d=2\). The four-block torus and ordinary two-torsion translations exclude precisely that remaining possibility.
6. **There is no product or generic-polarization restriction.** The ordinary cubic input, very ampleness, the ambient cohomology, and the ordinary Frobenius splitting all hold for an arbitrary ordinary ppav surface, including the product case.
7. **No higher-degree irreducibility input is hidden.** All new restriction formulas, boundary irreducibility and multiplicity claims, and the induction are proved in this report. The permitted cubic input is the only research theorem taken from the existing project.

## References

Achter, J. D., & Howe, E. W. (2020). *Hasse–Witt and Cartier–Manin matrices: A warning and a request* (arXiv:1710.10726v5). https://arxiv.org/pdf/1710.10726 . Sections 2.2 and 2.4 provide the local Cartier formula and the precise semilinear Serre-duality relation. The 2020 revision was opened directly.

Genestier, A., & Ngô, B. C. (n.d.). *Lectures on Shimura varieties* [Author-hosted lecture notes]. https://www.math.uchicago.edu/~ngo/Shimura.pdf . Section 2.2, Theorems 2.2.1–2.2.3, states Riemann–Roch, ample vanishing, and very ampleness of the third power over an arbitrary field. Only these basic statements are used.

Mumford, D. (1966). On the equations defining abelian varieties. I. *Inventiones Mathematicae, 1*, 287–354. https://pazuki.perso.math.cnrs.fr/index_fichiers/Mumford66.pdf . Section 1, basic facts II–IV, p. 289, was checked directly, including a page image to resolve the OCR inequalities. These preliminary facts precede the later restrictions on separable polarization type and characteristic.

Sannai, A., & Tanaka, H. (2016). *A characterization of ordinary abelian varieties by the Frobenius push-forward of the structure sheaf* (arXiv:1411.5294v5). https://arxiv.org/pdf/1411.5294 . Lemma 4.5 states the ordinary Frobenius splitting into all torsion line bundles; Remark 4.2 identifies the Cartier trace with the dual of Frobenius. Both were opened directly.

Project input: the exact cubic theorem stated in `BLIND_ALL_DEGREE_HASSE_STATEMENT.md`; no higher-degree project proof was read or invoked.
