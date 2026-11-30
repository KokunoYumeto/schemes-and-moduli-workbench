# Paper IX: independent reconstruction of the pro-Tor comparison and universal field lifts

## 0. Identity and preservation status

- Date: 29 November 2026 (2026-11-29).
- Model: GPT-6 Astra (OpenAI).
- Mode: ChatGPT Pro mode.
- Effort setting: not exposed by the runtime.
- Worker: /root/power_series_blind.
- Type: same-model statement-only independent mathematical reconstruction.
- Human review: none.
- Formal verification: none.
- Target proof supplied: none.
- Target-material exposure: none. The worker has not opened the target source proofs, source/returns, deliverable papers, or another agent's work for these statements.
- New mathematical literature exposure during this reconstruction: none.
- Delegation: all four available slots were occupied; no subordinate mathematical findings were received.

**Final preservation status:** Main A and Main B are independently reproved in full below, with the exact canonical pro-map and the universal arbitrary-lift statement checked. No mathematical literature was opened during this reconstruction, and no gap remains identified in the argument.

This record describes independence from the target proofs, not from the model's training or general mathematical background. Earlier unrelated tasks involved Artin–Rees and other standard algebra; no such earlier target proof was supplied for the present statements.

## 1. Exact supplied main statements

### Main A

> Let A→B be a local map of Noetherian local rings, a⊂A any ideal, N finite A-module, M finite B-module. For every p≥0 the canonical pro-B-module map {Tor^A_p(N,M)/a^r Tor^A_p(N,M)}_r → {Tor^A_p(N/a^r N,M)}_r is an isomorphism. Hence the inverse limit on the right is the a-adic completion of Tor^A_p(N,M).

### Main B

> Every algebraic field extension K/k (arbitrary cardinality/inseparability) admits a polynomial presentation K≅k[T_α:α<λ]/(P_α:α<λ) such that for every Artinian local ring (A,m) with identified residue k and EVERY family of polynomials P̃_α in the full A[T_β:β<λ] reducing to P_α, the quotient A[T_β]/(P̃_α all α) is flat, indeed free, over A. Lifts may involve any variables and need not preserve triangularity.

All rings are commutative with identity. Indices \(r\) for inverse systems are positive integers; changing finitely many initial indices has no effect on the assertions.

## 2. Standard background and the pro-category conventions

The proof uses the usual elementary properties of Tor, finite free resolutions over Noetherian rings, Koszul complexes, filtered colimits of modules, and first-quadrant spectral sequences of double complexes. The relevant spectral sequences and their edge maps are specified below. No continuity of Tor with inverse limits is assumed.

For a strict inverse system \(\{X_r\}\), write \(t^X_{s,r}:X_s\to X_r\) for its transition map when \(s\geq r\). It is **pro-zero** if
\[
\text{for every }r\text{ there exists }s\geq r
\text{ with }t^X_{s,r}=0.
\tag{2.1}
\]
This is precisely the condition that its object in the pro-category be zero.

### 2.1. The kernel/cokernel test, with an inverse construction

A level map \(f_r:X_r\to Y_r\) is an isomorphism in the pro-category if and only if the levelwise kernel and cokernel systems are pro-zero. We recall the useful direction explicitly.

Fix a target index \(r\). Choose \(u\geq r\) for which
\[
\ker f_u\longrightarrow\ker f_r
\]
is zero. Choose \(v\geq u\) for which
\[
\operatorname{coker}f_v\longrightarrow\operatorname{coker}f_u
\]
is zero. For \(y\in Y_v\), its image in \(Y_u\) lies in \(\operatorname{im}f_u\). Choose \(x\in X_u\) mapping to that image, and define
\[
g_r(y)=t^X_{u,r}(x).
\]
This is independent of the choice of \(x\), since differences lie in \(\ker f_u\), whose image in \(X_r\) is zero. It is a module homomorphism, and
\[
f_rg_r=t^Y_{v,r},\qquad
g_rf_v=t^X_{v,r}.
\tag{2.2}
\]

These maps define a compatible pro-morphism. To check compatibility of two such representatives, pass to a common source level. Their difference vanishes on the image of the corresponding \(f\), by the second identity in (2.2), so factors through its cokernel. Passing to a later level that kills the cokernel transition makes the difference zero. Thus the compatibility required in the pro-category holds. Equations (2.2) show that this pro-morphism is the inverse.

Conversely, a pro-inverse makes the kernel and cokernel transitions eventually zero, or one can use that kernels and cokernels of strict level maps are represented by the corresponding levelwise systems.

### 2.2. Finite homological arguments with pro-zero systems

Subobjects and quotients of pro-zero systems are pro-zero. A levelwise exact extension of two pro-zero systems is pro-zero: first choose a transition that kills the kernel system, and then a later transition that kills the quotient system; the composite on the middle system is zero.

Consequently finite filtrations, finite kernel/cokernel calculations, and finite spectral-sequence arguments can be made in the pro-category. More explicitly, in a natural first-quadrant spectral sequence with finitely many terms relevant to a fixed total degree, if all off-edge \(E^2\)-systems are pro-zero, then the edge map is a pro-isomorphism. At each page, taking kernels and quotients preserves the required pro-zero conclusions; a finite filtration of the abutment then has only the surviving edge term. In the applications below one spectral direction is bounded, so stabilization and the relevant filtrations are finite for each fixed total degree.

This argument concerns the pro-objects themselves. It does not replace a pro-isomorphism by the weaker assertion that two inverse limits happen to agree.

## 3. Artin–Rees and positive Koszul homology

### 3.1. The Artin–Rees consequence

Let \(C\) be Noetherian, let \(J\subset C\) be an ideal, and let \(U\subset V\) be finite \(C\)-modules. There is a constant \(c\) such that
\[
J^mV\cap U\subset J^{m-c}U\qquad(m\geq c).
\tag{3.1}
\]

For completeness, the Rees algebra \(\bigoplus_{m\geq0}J^mt^m\) is a finite-type Noetherian \(C\)-algebra. The graded module
\[
\bigoplus_{m\geq0}(J^mV\cap U)t^m
\]
is a submodule of the finite Rees module \(\bigoplus J^mVt^m\). Choose homogeneous generators in degrees at most \(c\). Their expressions in degree \(m\) yield (3.1).

### 3.2. Koszul power systems

Let \(x_1,\ldots,x_d\in C\), set \(J=(x_1,\ldots,x_d)\), and let \(V\) be a finite \(C\)-module. Put
\[
J_r=(x_1^r,\ldots,x_d^r),\qquad
K_r(V)=K_C(x_1^r,\ldots,x_d^r)\otimes_CV.
\]
We use homological grading, with degree zero equal to \(V\).

For \(s\geq r\), the transition map \(K_s(V)\to K_r(V)\) is the identity in degree zero and sends the degree-one generator \(e_i\) to \(x_i^{s-r}e_i\). In degree \(j\), its component on a wedge indexed by \(i_1,\ldots,i_j\) is multiplication by
\[
x_{i_1}^{s-r}\cdots x_{i_j}^{s-r}.
\tag{3.2}
\]
This is a chain map, because it intertwines multiplication by \(x_i^s\) and \(x_i^r\).

We claim that
\[
\{H_j(K_r(V))\}_r
\quad\text{is pro-zero for every }j>0.
\tag{3.3}
\]

Fix \(r\) and \(j>0\). In the finite \(C\)-module \(K_r(V)_j\), let \(Z_j\) denote the cycle submodule. Apply (3.1) to
\[
Z_j\subset K_r(V)_j
\]
with the ideal \(J\), obtaining \(c\).

By (3.2), the image in degree \(j\) of the transition from level \(s\) is contained in
\[
J^{j(s-r)}K_r(V)_j
\subset J^{s-r}K_r(V)_j.
\]
A source cycle maps to a target cycle. For \(s-r\geq c\), its image therefore lies in
\[
J^{s-r}K_r(V)_j\cap Z_j
\subset J^{s-r-c}Z_j.
\tag{3.4}
\]

Every element of \(J_r\) kills the homology of \(K_r(V)\). Indeed, multiplication by \(x_i^r\) is chain homotopic to zero by exterior multiplication with \(e_i\), with the usual Koszul signs. Also the pigeonhole principle gives
\[
J^{d(r-1)+1}\subset J_r.
\tag{3.5}
\]
Choose \(s\) so large that \(s-r-c\geq d(r-1)+1\). Then (3.4) maps to zero in \(H_j(K_r(V))\), by (3.5). This proves (3.3).

The constant may depend on \(r\), \(j\), and \(V\), which is exactly what the definition of pro-zero allows. No uniform bound in all homological degrees is asserted or required.

## 4. A derived-tensor observation for the first comparison

We use the following standard hyper-Tor construction, spelling out why it preserves the pro-zero information needed here.

Let \(E_r^\bullet\) be a natural inverse system of homologically nonnegative complexes whose homology is bounded above by one fixed integer, and suppose every system \(\{H_b(E_r^\bullet)\}_r\) is pro-zero. For any fixed \(A\)-module \(M\),
\[
\{H_p(E_r^\bullet\otimes_A^{\mathbf L}M)\}_r
\quad\text{is pro-zero for each }p\geq0.
\tag{4.1}
\]

Take a free resolution of \(M\) in nonnegative homological degrees. The associated first-quadrant double-complex spectral sequence has
\[
E^2_{a,b}(r)=
\operatorname{Tor}^A_a(H_b(E_r^\bullet),M)
\Longrightarrow
H_{a+b}(E_r^\bullet\otimes_A^{\mathbf L}M).
\tag{4.2}
\]
If a transition on \(H_b(E_r^\bullet)\) is zero, its induced transition under the functor \(\operatorname{Tor}^A_a(-,M)\) is zero. Thus every \(E^2_{a,b}\)-system is pro-zero. The homology bound and the first-quadrant condition make the spectral-sequence calculation finite in each total degree. Section 2.2 proves (4.1).

When \(M\) is a \(B\)-module and the \(A\)-action factors through \(B\), all the homology groups and comparison maps carry their natural \(B\)-module structures. The construction is functorial in \(M\), so the comparisons are \(B\)-linear. A free resolution used to construct (4.2) need not itself be a finite or \(B\)-linear resolution.

## 5. Proof of Main A

Write \(\mathfrak a=(x_1,\ldots,x_d)\). If \(\mathfrak a=0\), the asserted map is the identity system. If \(\mathfrak a=A\), both systems are zero for \(r\geq1\). We may therefore take a finite generating list with \(d\geq1\), and write
\[
I_r=(x_1^r,\ldots,x_d^r).
\]

Choose a free resolution \(F_\bullet\to N\) over \(A\), in nonnegative homological degrees, with each \(F_j\) finite free. It exists because \(A\) is Noetherian and \(N\) is finite: the successive syzygies are finite.

Put
\[
C_\bullet=F_\bullet\otimes_AM,\qquad
T_p=H_p(C_\bullet)=\operatorname{Tor}^A_p(N,M).
\]
Each \(C_j\) is a finite \(B\)-module. Since \(B\) is Noetherian, its homology modules \(T_p\) are finite over \(B\). Multiplication by \(\mathfrak a\) on these modules is the same as multiplication by its extended ideal in \(B\).

The proof first uses the cofinal ideals \(I_r\), and then returns to \(\mathfrak a^r\).

### 5.1. The Koszul complex resolves the quotient in the pro-sense

Let
\[
U_r=K_A(x_1^r,\ldots,x_d^r)\otimes_AN.
\]
There is a natural augmentation
\[
U_r\longrightarrow N/I_rN
\tag{5.1}
\]
which induces an isomorphism on degree-zero homology. Its other homology systems are pro-zero by Section 3.2, applied over \(A\) to the finite module \(N\).

Let \(E_r\) be the mapping cone of (5.1). Then
\[
H_0(E_r)=H_1(E_r)=0,\qquad
H_b(E_r)\simeq H_{b-1}(U_r)\quad(b\geq2).
\]
It has homology only in a bounded finite range, and all its homology systems are pro-zero.

Section 4 now shows that after derived tensoring with \(M\), the homology systems of the cone remain pro-zero. The long exact homology sequence and Section 2.1 imply that (5.1) induces pro-isomorphisms
\[
\beta_{p,r}:
\left\{
H_p\!\left(
K_A(x_1^r,\ldots,x_d^r)\otimes_AC_\bullet
\right)
\right\}_r
\xrightarrow{\ \sim\ }
\left\{
\operatorname{Tor}^A_p(N/I_rN,M)
\right\}_r.
\tag{5.2}
\]

Here the complex on the left represents \(U_r\otimes_A^{\mathbf L}M\): the bounded free Koszul complex can be tensored with the termwise finite free resolution \(F_\bullet\to N\), and then with \(M\). Equivalently, balance the derived tensor product using free resolutions of both \(N\) and \(M\). These identifications and the maps (5.2) are natural in \(r\).

No finite-generation assumption on \(M\) over \(A\) has been made.

### 5.2. The second edge map

The degree-zero inclusion into the Koszul complex gives a chain map
\[
C_\bullet\longrightarrow
K_A(x_1^r,\ldots,x_d^r)\otimes_AC_\bullet.
\]
Multiplication by each \(x_i^r\) is null homotopic on the target. Therefore it induces a canonical factorization
\[
\alpha_{p,r}:
T_p/I_rT_p\longrightarrow
H_p\!\left(
K_A(x_1^r,\ldots,x_d^r)\otimes_AC_\bullet
\right).
\tag{5.3}
\]

Filter the total complex by Koszul degree. The first-quadrant spectral sequence is
\[
E^2_{u,v}(r)
=
H_u\!\left(K_B(x_1^r,\ldots,x_d^r;T_v)\right)
\Longrightarrow
H_{u+v}\!\left(
K_A(x_1^r,\ldots,x_d^r)\otimes_AC_\bullet
\right).
\tag{5.4}
\]
The images of the \(x_i\) in \(B\) are used on the right side of the first expression. This equality follows by first taking the homology of \(C_\bullet\), since the Koszul terms are finite free.

Each \(T_v\) is finite over the Noetherian ring \(B\). Section 3.2, now applied over \(B\), shows that every \(E^2_{u,v}\)-system with \(u>0\) is pro-zero. The surviving edge is
\[
E^2_{0,p}(r)=T_p/I_rT_p.
\]
The Koszul direction is bounded by \(d\), so the relevant spectral sequence and filtration are finite in each total degree. Section 2.2 proves that (5.3) is a pro-isomorphism.

The edge map is precisely (5.3): the filtration-zero subcomplex is \(C_\bullet\); the first Koszul boundaries impose the relations \(I_rT_p\), and the induced map to the abutment is the displayed inclusion-induced map.

### 5.3. Identification with the requested canonical map

The composite
\[
T_p/I_rT_p
\xrightarrow{\alpha_{p,r}}
H_p(K_r\otimes C_\bullet)
\xrightarrow{\beta_{p,r}}
\operatorname{Tor}^A_p(N/I_rN,M)
\tag{5.5}
\]
is the canonical map induced by \(N\to N/I_rN\). Indeed, before derived tensoring, the composite
\[
N\longrightarrow K_r\otimes_AN
\longrightarrow N/I_rN
\]
is that quotient map; all the identifications used above are functorial.

The factorization by \(I_rT_p\) is also intrinsic: the ideal \(I_r\) annihilates \(\operatorname{Tor}^A_p(N/I_rN,M)\), since the scalar action can be computed on its first argument. Thus (5.5) is not merely some pro-isomorphism between the same objects. It is the specified canonical comparison, and it is an isomorphism in the pro-category by (5.2)–(5.3).

### 5.4. Replace \(I_r\) by \(\mathfrak a^r\)

The elementary inclusions
\[
\mathfrak a^{d(r-1)+1}\subset I_r\subset\mathfrak a^r
\tag{5.6}
\]
show that the two decreasing families of ideals are cofinal. For example,
\[
\mathfrak a^{dr}\subset I_r\subset\mathfrak a^r.
\]
The quotient maps give pro-isomorphisms between
\[
\{T_p/\mathfrak a^rT_p\}_r
\quad\text{and}\quad
\{T_p/I_rT_p\}_r,
\]
and, by applying the covariant functor \(\operatorname{Tor}^A_p(-,M)\) to the corresponding quotient maps of \(N\), between
\[
\{\operatorname{Tor}^A_p(N/\mathfrak a^rN,M)\}_r
\quad\text{and}\quad
\{\operatorname{Tor}^A_p(N/I_rN,M)\}_r.
\]
The cofinality maps compose to transition maps, which proves the pro-isomorphism assertion directly. Naturality makes the canonical comparison commute with these maps.

It follows from (5.5) that
\[
\boxed{
\left\{
\operatorname{Tor}^A_p(N,M)/
\mathfrak a^r\operatorname{Tor}^A_p(N,M)
\right\}_r
\xrightarrow{\ \sim\ }
\left\{
\operatorname{Tor}^A_p(N/\mathfrak a^rN,M)
\right\}_r
}
\tag{5.7}
\]
is the required canonical pro-\(B\)-module isomorphism, for every \(p\geq0\).

For \(p=0\), the comparison is already a levelwise isomorphism by the right exactness of tensor product. The proof above treats it consistently with the higher degrees.

### 5.5. The inverse limit

A pro-isomorphism induces an isomorphism of inverse limits. One can check this without any assertion about exactness of inverse limit: for every \(B\)-module \(V\),
\[
\operatorname{Hom}_B(V,\varprojlim X_r)
=
\varprojlim_r\operatorname{Hom}_B(V,X_r)
=
\operatorname{Hom}_{\operatorname{Pro}(B\text{-Mod})}
(\operatorname{const}V,\{X_r\}).
\]
A pro-isomorphism gives an isomorphism of these functors, hence of their representing inverse-limit modules.

Applying this to (5.7),
\[
\boxed{
\varprojlim_r\operatorname{Tor}^A_p(N/\mathfrak a^rN,M)
\simeq
\varprojlim_r T_p/\mathfrak a^rT_p
=\widehat{T_p}^{\,\mathfrak a}.
}
\tag{5.8}
\]
This proves Main A.

The argument used the stated Noetherian and finiteness hypotheses at their exact points: finite free terms over \(A\), Artin–Rees over \(A\), finite Tor modules over \(B\), and Artin–Rees over \(B\). It did not need to assume that \(M\) is finite over \(A\), that \(A\to B\) is flat, or that completion commutes with Tor.

## 6. Constructing the field presentation in Main B

Let \(K/k\) be an arbitrary algebraic extension. Choose a well-ordered family
\[
\{\theta_\alpha:\alpha<\lambda\}
\]
which generates \(K\) as a field over \(k\). Such a family exists by well-ordering a generating subset of the set \(K\). The ordinal \(\lambda\) may have arbitrary cardinality. If \(K=k\), the empty family is permitted.

For \(\alpha\leq\lambda\), put
\[
K_\alpha=k(\theta_\beta:\beta<\alpha).
\]
At a limit ordinal this field is the union of its earlier stages, because a field expression uses only finitely many generators.

### 6.1. Earlier coefficients have polynomial representatives

For every \(\alpha\),
\[
K_\alpha=k[\theta_\beta:\beta<\alpha].
\tag{6.1}
\]
Indeed, the algebra on the right consists of elements algebraic over \(k\). If \(0\ne a\) belongs to it, a monic polynomial of least degree for \(a\) over \(k\) has nonzero constant coefficient:
\[
a^e+c_{e-1}a^{e-1}+\cdots+c_1a+c_0=0,\qquad c_0\ne0.
\]
It follows that
\[
a^{-1}=-c_0^{-1}
\left(a^{e-1}+c_{e-1}a^{e-2}+\cdots+c_1\right)
\]
belongs to the same algebra. Thus it is already a field, proving (6.1).

In particular, every coefficient in \(K_\alpha\) can be represented by a polynomial in finitely many variables indexed by \(\beta<\alpha\). No infinite polynomial or rational denominator is needed.

### 6.2. The triangular relations

Let
\[
f_\alpha(X)=X^{d_\alpha}+
\sum_{j=0}^{d_\alpha-1}c_{\alpha j}X^j
\in K_\alpha[X]
\]
be the monic minimal polynomial of \(\theta_\alpha\) over \(K_\alpha\). Its degree \(d_\alpha\) is a positive integer. This exists for inseparable extensions as well as separable ones.

Using (6.1), choose polynomial representatives
\[
C_{\alpha j}\in k[T_\beta:\beta<\alpha]
\]
for the coefficients \(c_{\alpha j}\), and define
\[
P_\alpha=
T_\alpha^{d_\alpha}+
\sum_{j=0}^{d_\alpha-1}C_{\alpha j}T_\alpha^j.
\tag{6.2}
\]
Thus \(P_\alpha\) involves only variables indexed at most \(\alpha\), is monic in \(T_\alpha\), and uses only finitely many variables altogether.

For each \(\alpha\), evaluation induces
\[
k[T_\beta:\beta<\alpha]/
(P_\beta:\beta<\alpha)
\xrightarrow{\sim} K_\alpha.
\tag{6.3}
\]
This is proved by transfinite induction. The initial stage is \(k\). At a successor stage, (6.3) identifies the next quotient with
\[
K_\alpha[T_\alpha]/(f_\alpha)\simeq K_{\alpha+1}.
\]
The map from the previous stage is injective, since this is a field extension. At a limit stage, both sides are the corresponding directed unions: each polynomial and each algebraic expression has finite support and therefore occurs at an earlier stage.

Taking \(\alpha=\lambda\) gives the required presentation
\[
\boxed{
K\simeq S/(P_\alpha:\alpha<\lambda),
\qquad S=k[T_\alpha:\alpha<\lambda].
}
\tag{6.4}
\]

### 6.3. A fixed basis of bounded monomials

Let \(\mathcal E\) be the set of monomials
\[
T^e=\prod_{\alpha<\lambda}T_\alpha^{e_\alpha},
\qquad
0\leq e_\alpha<d_\alpha,\quad
e_\alpha=0\text{ for all but finitely many }\alpha.
\tag{6.5}
\]
Their images form a \(k\)-basis of \(K\).

At a successor stage, the powers \(1,\theta_\alpha,\ldots,\theta_\alpha^{d_\alpha-1}\) form a basis over \(K_\alpha\), and multiplying them by the basis at the previous stage gives exactly the enlarged collection (6.5). At a limit stage, the union of the earlier bases is a basis: any finite linear relation or finite expression occurs at some earlier stage. This proves the assertion by transfinite induction.

No separability, primitive-element theorem, or finite-generation assumption on the whole extension is used.

## 7. Exactness of the relation Koszul complex

### 7.1. Every finite relation subfamily is regular

Let
\[
F=\{\alpha_1<\cdots<\alpha_s\}
\]
be a finite subset of the indices. Then
\[
P_{\alpha_1},\ldots,P_{\alpha_s}
\]
is a regular sequence in the full polynomial ring \(S\).

To see this at step \(j\), the relations already imposed involve only variables of index less than \(\alpha_j\). Thus, after quotienting by them, the ring is still a polynomial ring in \(T_{\alpha_j}\) and all later variables over a coefficient ring formed from the earlier variables. The polynomial \(P_{\alpha_j}\) is monic in \(T_{\alpha_j}\), with coefficients in that earlier coefficient ring.

A monic polynomial is a nonzerodivisor over any coefficient ring: if a nonzero polynomial is multiplied by it, the highest nonzero coefficient of the second polynomial remains the highest coefficient of the product. This argument is valid even if the coefficient ring has zero divisors. Moreover the successive quotients are nonzero, since evaluation into \(K\) annihilates every chosen relation and preserves \(1\).

This proves regularity of the finite ordered sequence.

### 7.2. Finite and infinite Koszul complexes

For a finite regular sequence, its Koszul complex has zero homology in positive degrees and degree-zero homology equal to the quotient by the sequence. One can prove this by induction: adjoining one further generator expresses the new Koszul complex as the mapping cone of multiplication by that generator on the old complex. The old complex has only degree-zero homology, and nonzerodivisibility makes the kernel of multiplication on that quotient zero.

Define the infinite Koszul complex
\[
\mathcal K_\bullet=K_S(P_\alpha:\alpha<\lambda)
\]
as the direct limit of the finite Koszul complexes over finite index subsets \(F\). In degree \(j\), it is the free \(S\)-module on the increasing \(j\)-tuples of distinct indices. Every element has finite support. The usual Koszul differential is consequently a finite sum on every element and is well defined.

The finite complexes form a filtered system under the natural exterior-basis inclusions. Filtered colimits of modules are exact. Section 7.1 therefore gives
\[
H_j(\mathcal K_\bullet)=0\quad(j>0),\qquad
H_0(\mathcal K_\bullet)=S/(P_\alpha:\alpha<\lambda)=K.
\tag{7.1}
\]
This argument is valid for every cardinality of the index set. It does not assume that the full polynomial ring is Noetherian.

## 8. Arbitrary polynomial lifts over an Artinian local ring

Let \((A,\mathfrak m)\) be any Artinian local ring with a specified identification \(A/\mathfrak m\simeq k\). We use the standard fact that its maximal ideal is nilpotent; choose \(q\geq1\) with
\[
\mathfrak m^q=0.
\tag{8.1}
\]
No coefficient-field embedding \(k\hookrightarrow A\) is assumed.

Let
\[
Q_\alpha\in R=A[T_\beta:\beta<\lambda]
\]
be an arbitrary family reducing to the prescribed \(P_\alpha\) modulo \(\mathfrak m\). These are the polynomials denoted \(\widetilde P_\alpha\) in the statement. They may involve variables with indices greater than \(\alpha\), extra powers, and coefficients in \(\mathfrak m\); no triangularity or monicity of the lifts is required.

Set
\[
L=(Q_\alpha:\alpha<\lambda)\subset R,\qquad
B=R/L.
\tag{8.2}
\]

### 8.1. The filtered lifted Koszul complex

Form the infinite Koszul complex
\[
\mathcal C_\bullet=K_R(Q_\alpha:\alpha<\lambda).
\]
Its degree \(j\) term is free over \(R\), on the increasing \(j\)-tuples of indices, and it is filtered by
\[
F^s\mathcal C_j=\mathfrak m^s\mathcal C_j
\quad(0\leq s\leq q).
\]
This is a finite filtration, since \(F^q\mathcal C_j=0\).

For every \(s\), there is a natural identification of associated-graded complexes
\[
\operatorname{gr}^s_{\mathfrak m}\mathcal C_\bullet
\simeq
(\mathfrak m^s/\mathfrak m^{s+1})
\otimes_k\mathcal K_\bullet.
\tag{8.3}
\]
Indeed, polynomial monomials and exterior basis vectors give free \(A\)-bases of the relevant modules. On the associated graded, multiplication by \(Q_\alpha\) is multiplication by its residue \(P_\alpha\); changing a coefficient of a chosen lift by an element of \(\mathfrak m\) contributes only to the next filtration level and disappears.

This explanation of (8.3) does not require lifting the coefficients of \(k\) to a subfield of \(A\). Both \(\mathfrak m^s/\mathfrak m^{s+1}\) and \(R/\mathfrak mR=S\) have their canonical \(k\)-module structures, and the monomial bases give the stated tensor identification.

Tensoring over the field \(k\) is exact. By (7.1),
\[
H_j(\operatorname{gr}^s_{\mathfrak m}\mathcal C_\bullet)=0
\quad(j>0),
\tag{8.4}
\]
and
\[
H_0(\operatorname{gr}^s_{\mathfrak m}\mathcal C_\bullet)
\simeq
(\mathfrak m^s/\mathfrak m^{s+1})\otimes_kK.
\tag{8.5}
\]

### 8.2. Strictness of the relation ideal

The conclusion needed for the quotient is the exact intersection identity
\[
L\cap\mathfrak m^sR=\mathfrak m^sL
\qquad(s\geq0).
\tag{8.6}
\]
We prove it directly from (8.4), rather than assuming that passing to associated graded commutes with this quotient.

The inclusion from right to left is immediate. For the other inclusion, let
\[
y\in L\cap\mathfrak m^sR.
\]
Since \(L=\operatorname{im}(d_1:\mathcal C_1\to\mathcal C_0=R)\), choose \(v\in\mathcal C_1\) with \(d_1v=y\). Such a \(v\) has finite support, because elements of an ideal generated by a family are finite sums.

We improve \(v\) successively to lie in \(\mathfrak m^s\mathcal C_1\) without changing its differential. Suppose it has already been placed in \(\mathfrak m^j\mathcal C_1\), with \(j<s\). Since \(d_1v=y\in\mathfrak m^sR\subset\mathfrak m^{j+1}R\), its class in \(\operatorname{gr}^j\mathcal C_1\) is a cycle. By (8.4) in degree one, it is the boundary of some class in \(\operatorname{gr}^j\mathcal C_2\). Lift that class to
\[
w\in\mathfrak m^j\mathcal C_2.
\]
Then
\[
v-d_2w\in\mathfrak m^{j+1}\mathcal C_1,
\qquad
d_1(v-d_2w)=y.
\]
Repeat this finite procedure for \(j=0,\ldots,s-1\). It yields \(v'\in\mathfrak m^s\mathcal C_1\) with \(d_1v'=y\). Thus \(y\in\mathfrak m^sL\), proving (8.6). If \(s\geq q\), both sides are already zero.

Every correction uses a single element of a direct-sum Koszul term and therefore still has finite support. There is no transfinite summation or infinite convergence assertion in this argument.

### 8.3. The associated graded of the quotient

By (8.6),
\[
\begin{aligned}
\operatorname{gr}^s_{\mathfrak m}B
&=
\mathfrak m^sB/\mathfrak m^{s+1}B\\
&\simeq
\mathfrak m^sR/
\bigl(\mathfrak m^{s+1}R+(L\cap\mathfrak m^sR)\bigr)\\
&=
\operatorname{coker}
\left(
\operatorname{gr}^s d_1:
\operatorname{gr}^s\mathcal C_1
\longrightarrow
\operatorname{gr}^s\mathcal C_0
\right).
\end{aligned}
\]
Using (8.5), this is
\[
\boxed{
\operatorname{gr}^s_{\mathfrak m}B
\simeq
(\mathfrak m^s/\mathfrak m^{s+1})\otimes_kK.
}
\tag{8.7}
\]
The isomorphism is induced by multiplication of coefficient classes with the images of polynomials in the variables.

## 9. An explicit free \(A\)-basis for every lifted quotient

Use the bounded monomial set \(\mathcal E\) from (6.5), and let
\[
F=A^{(\mathcal E)}
\]
be the free \(A\)-module on that set. Map its basis vector indexed by \(T^e\) to the class of the same monomial in \(B\):
\[
\psi:F\longrightarrow B.
\tag{9.1}
\]

For each \(s\), the induced associated-graded map identifies with
\[
(\mathfrak m^s/\mathfrak m^{s+1})
\otimes_k k^{(\mathcal E)}
\longrightarrow
(\mathfrak m^s/\mathfrak m^{s+1})\otimes_kK.
\tag{9.2}
\]
It is an isomorphism because the images of \(\mathcal E\) are a \(k\)-basis of \(K\). Equation (8.7) identifies the target correctly, including all effects of the lifted relations.

The filtrations of both \(F\) and \(B\) have length at most \(q\). Isomorphism on every associated-graded piece therefore makes \(\psi\) an isomorphism. Explicitly:

- For surjectivity, lift an element of \(B/\mathfrak mB\), then correct its difference in \(\mathfrak mB/\mathfrak m^2B\), and continue. After \(q\) steps the difference is zero.
- For injectivity, an element in the kernel has zero class in degree zero, hence belongs to \(\mathfrak mF\). Isomorphism on degree one then places it in \(\mathfrak m^2F\), and so on, until it belongs to \(\mathfrak m^qF=0\).

These arguments require no finite rank for \(F\), no finite generation of \(B\), and no form of Nakayama's lemma for an unspecified infinite module. The uniform nilpotence (8.1) makes the procedure finite.

We have proved the stronger explicit conclusion
\[
\boxed{
A[T_\alpha:\alpha<\lambda]/(Q_\alpha:\alpha<\lambda)
\simeq A^{(\mathcal E)}
\quad\text{as an }A\text{-module},
}
\tag{9.3}
\]
where the basis is represented by the same bounded monomials (6.5) for **every** family of lifts \(Q_\alpha\) in the full polynomial ring.

In particular the quotient is free, hence flat, over \(A\). This proves Main B with all its quantifiers.

## 10. Scope checks and rejected shortcuts

### 10.1. Main A

The proof does not infer a pro-isomorphism merely from equality of inverse limits. It first proves the actual canonical map is a pro-isomorphism, using pro-zero kernels and cokernels and the two explicitly identified edge maps.

It also does not assume that \(\operatorname{Tor}_p^A(N,M)\) is finite over \(A\). The required finiteness is over \(B\), obtained from a termwise finite free resolution of \(N\) and the finite \(B\)-module \(M\). This is exactly what permits the second Artin–Rees argument.

Replacing the ideals \(I_r=(x_1^r,\ldots,x_d^r)\) by \(\mathfrak a^r\) is justified by the explicit cofinality inclusions (5.6), and the comparison is tracked through the quotient maps. Thus the conclusion applies to the stated powers, not merely to some unspecified equivalent topology.

No Mittag–Leffler hypothesis or exactness-of-inverse-limit claim is used in deriving (5.8). The implication follows from the established pro-isomorphism.

The cases \(p=0\), \(\mathfrak a=0\), \(\mathfrak a=A\), and zero modules are included.

### 10.2. Main B

A proof based only on successively adjoining roots of the lifted triangular polynomials would not address the statement, because the allowed lifts need not remain triangular. That shortcut is not used.

The triangular structure is used only over the residue field: it supplies the presentation, the bounded monomial basis, and regularity of every finite relation subfamily. After lifting, arbitrary new variable dependencies are handled by the Koszul complex and the finite \(\mathfrak m\)-adic filtration.

The argument does not choose a coefficient field in \(A\). It therefore applies, for example, in mixed characteristic as well as equal characteristic, whenever the specified residue field is \(k\).

Every polynomial, every element of a Koszul direct sum, every relation expression, and every linear relation between basis monomials has finite support. Arbitrary cardinality enters through a well-ordered set and filtered unions, not through infinite sums.

The minimal polynomials need not have nonzero derivative. No separability assumption, finite-degree assumption on \(K/k\), or primitive-element theorem is used.

## 11. Actual check events and exposure record

### 11.1. Main A: mathematical checks performed

The worker checked:

1. The canonical level map factors by \(\mathfrak a^rT_p\), because the ideal annihilates the target Tor module.
2. The kernel/cokernel characterization produces an actual pro-inverse.
3. The Koszul transitions have the explicit degreewise multipliers (3.2).
4. Artin–Rees is applied to the cycle submodule in one fixed target Koszul complex, which gives exactly the eventual-zero transition needed.
5. The first cone has bounded homology and is pro-acyclic; derived tensoring is handled by the specified hyper-Tor spectral sequence.
6. The second spectral sequence uses finite \(B\)-modules \(T_v\), so its positive Koszul rows are pro-zero over \(B\).
7. The composite of its edge map and the first comparison is the requested functorial Tor map.
8. Cofinality respects that canonical comparison.
9. The inverse-limit conclusion uses pro-category functoriality, not an unproved interchange of limits and Tor.

**Outcome:** Main A is independently reproved as stated.

### 11.2. Main B: mathematical checks performed

The worker checked:

1. Algebraicity makes every earlier generated subalgebra a field, so all minimal-polynomial coefficients have finite polynomial representatives.
2. Transfinite successor and limit stages give the exact presentation and the stated basis.
3. Every finite relation subfamily is regular in the full polynomial ring.
4. The infinite Koszul complex is a filtered colimit of the finite complexes, with finite-support elements in every degree.
5. Arbitrary lifted relations have the stated associated-graded Koszul complex.
6. Degree-one graded exactness proves the strict intersection identity (8.6); quotient associated graded is not assumed exact without that step.
7. The free-module map (9.1) is an isomorphism by a finite nilpotent-filtration argument for arbitrary ranks.
8. No coefficient-field embedding, triangularity of lifts, separability, or cardinality restriction enters the lifted proof.

**Outcome:** Main B is independently reproved as stated. The quotient is free on the same bounded monomials for every permitted family of lifts.

### 11.3. Exposure chronology

1. The parent supplied the two statements reproduced in Section 1. No target proof or proof hint was supplied.
2. The worker confirmed the target-material exclusion and checked available agent statuses. All slots were occupied; no subordinate mathematical work was obtained.
3. The worker reconstructed the Koszul/Artin–Rees route for Main A and the transfinite-presentation/filtered-Koszul route for Main B directly.
4. The Main A argument was saved incrementally before the Main B text was appended.
5. No mathematical website, paper, target source, return ledger, deliverable paper, or other agent's audit was opened during this reconstruction.
6. Known general background used transparently consists of the homological and commutative-algebra facts identified in Section 2, the nilpotence of the maximal ideal of an Artinian local ring, well-ordering of a set, and exactness of filtered colimits of modules. The construction-specific claims are proved here.
7. The record and check-event files were preserved before any new literature verification. Any later source-assisted amendment must be separately identified and must preserve this original record.

Earlier unrelated work in this same worker context included standard Artin–Rees arguments and general algebra references. This reconstruction does not claim that the worker had never encountered those general facts. It claims that no proof of these target statements was supplied or opened for the reconstruction.

### 11.4. Check limitations

The check is a same-model mathematical reconstruction. It is not human review, independent-model verification, or formal certification. No proof assistant was used. Hashes and delimiter checks concern artifact integrity and formatting, not formal validity of the mathematics.

No central table, manuscript, or target-proof file was edited.

**End of complete independent reconstruction.**


