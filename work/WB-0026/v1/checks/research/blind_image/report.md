# Statement-first reconstruction of the all-degree image synthesis

**Reviewer:** GPT-6 Astra Pro, `/root/blind_block`; same-model auxiliary reconstruction, numerical effort unexposed. No human, different-model, or proof-assistant verification is claimed.

**Packet:** `return/research/blind_image/STATEMENT_PACKET.md`, SHA-256 `ad333a35244b31c081e9faef334fc9ed05d04f5556cf65ea1de2e31ce5142d5e`, read and verified at **2026-11-27 09:45:50 UTC**.

## 1. Verdict and exact dependency scope

**The complete geometric and arithmetic target follows from the allowed inputs.** The required additional bridges are proved below: nonemptiness and restriction to the full ordinary open; generic stable corank one; inertia generation and nontriviality; absence of invariant vectors; absolute irreducibility of the commutator space; and identification of the full arithmetic inverse image.

The natural subgroup theorem and the invariant-covector theorem are used as statements supplied in the packet. Their broader proofs are not independently reconstructed here. The same is true of the full stabilizer criterion. The allowed Hasse-only comparison contains a checked simple-contact construction, which is explicitly identified and used to construct a stable-corank-one point; stability is not inferred merely from a reduced determinant.

The general bilinear Cartier product is symmetric in its two arguments. **No symmetry of the contraction matrix `M(s)` is assumed.** In fact the main proof below works directly with the regular Frobenius map on the Euler bundle and does not require a symmetric-matrix identity.

The current author image proof, current main manuscript, root image reviews, and other image-synthesis outlines were not opened before freezing this report. Prior cubic and Hasse-proof exposure is recorded in `exposure.md`.

## 2. The relevant open set and its geometric image

Work first over an algebraic closure \(\bar k\). Write

\[
n=9d^2,\qquad r=n-1,\qquad P=\mathbf P^{n-1},
\qquad D=D_d,\qquad X=P\setminus D.
\]

Input 1 says that \(D\) is a nonempty reduced integral divisor and that \(X\) is nonempty. The smooth-divisor locus is a nonempty open of \(P\) by very ampleness and Bertini. Its intersection with \(X\) is therefore nonempty. This is the smooth ordinary locus \(U_d\).

Thus \(U_d\) is geometrically integral. Over the original perfect field, this proves nonemptiness as a scheme; it does not assert the existence of a rational point over every ground field.

By input 2, the regular Frobenius map

\[
\Phi:F_P^*\mathcal E\longrightarrow\mathcal E,
\qquad \mathcal E=\Omega_P^1,
\]

is invertible on \(X\). Its Frobenius-fixed points form a finite étale \(\mathbf F_2\)-local system \(\mathbb V_X\) of rank \(r\). Locally, if the matrix of \(\Phi\) is \(A\), its fixed equations are \(A z^{[2]}=z\). When \(A\) is invertible, these equations are finite of degree \(2^r\), and their Jacobian is the identity, so they are étale. On \(U_d\), this system is the relative quotient \(V\) in the target.

The inclusion \(U_d\hookrightarrow X\) induces a surjection of geometric fundamental groups. To see this, any connected finite étale cover of the normal integral scheme \(X\) is normal and connected, hence integral. Its restriction to the nonempty open \(U_d\) remains a nonempty integral open. The connected-cover criterion for surjectivity applies. Consequently the monodromy image of \(\mathbb V_X\) equals the target geometric image on \(U_d\). Denote it by \(G\).

For \(d=1\), input 3 already gives \(G=\mathrm{GL}_8(\mathbf F_2)\), which handles the geometric assertion in that case. Until the arithmetic discussion, assume \(d\ge2\). Input 3 gives a natural subgroup \(\mathrm{GL}_8(\mathbf F_2)\subseteq G\); in particular \(G\ne1\).

## 3. Generic stable corank one is justified geometrically

### 3.1 An allowed, previously checked construction

The Hasse-only comparison, §3, checks the following explicit construction in both polarization cases. If \(C\) is a smooth ordinary cubic, there is an ordinary nodal divisor \(C'\in|3\Theta|\) such that \(Z=C\cap C'\) is finite, has exactly one point of length two, and is reduced at every other point.

For an indecomposable polarization, \(C'\) is the union of three ordinary theta translates. Two pass through one general point of \(C\), with distinct tangent directions and each transverse to \(C\); the third misses that point. The fixed-sum parameter choices exclude every other pair intersection on \(C\), all unwanted tangencies, and triple points. For a product polarization, \(C'\) is a three-by-three ordinary fibre grid. Its vertical and horizontal coordinates have the prescribed sums, and only one grid point lies on \(C\); all fibres meet \(C\) transversely. The full simultaneous-exclusion checks were completed in the permitted Hasse-only comparison before this task.

This construction is used here as a result of that expressly permitted prior work. The conclusion about stable corank, including its passage to the generic Hasse point, is supplied next rather than being taken as an extra statement in the packet.

### 3.2 Frobenius on the union

Let \(Y=C\cup C'\). The exact union sequence gives

\[
0\longrightarrow H^0(\mathcal O_Z)/\bar k
\longrightarrow H^1(\mathcal O_Y)
\longrightarrow H^1(\mathcal O_C)\oplus H^1(\mathcal O_{C'})
\longrightarrow0.
\tag{3.1}
\]

It is Frobenius-compatible. Both terms on the right have bijective Frobenius. The finite intersection algebra is a product of copies of \(\bar k\) and one copy of \(\bar k[\epsilon]/(\epsilon^2)\). Its Frobenius is bijective on the constant directions and kills exactly the line \(\bar k\epsilon\). Dividing by the diagonal constants removes one bijective direction. Thus the left term in (3.1) has a one-dimensional kernel disjoint from its Frobenius image.

The same is true of the middle term. A kernel vector must map to zero in the bijective quotient, so it belongs to the left term. If such a vector had a Frobenius preimage in the middle term, its preimage would also belong to the left term, again because the quotient is bijective. The kernel-image intersection is therefore zero. This proves stable corank one on \(H^1(\mathcal O_Y)\).

For \(d>2\), add \(d-2\) smooth ordinary cubics, successively transverse to all existing branches and avoiding every existing singular point. The curves already present are reduced, so only finitely many singular points must be avoided, and very ampleness gives the required nonempty open choices. Each new finite intersection is reduced. The corresponding union exact sequence adds a Frobenius-bijective kernel and a Frobenius-bijective new normalization term; stable corank one is preserved.

For clarity, an extension by a bijective Frobenius subspace cannot change this conclusion. If \(0\to B\to H\to Q\to0\) has bijective Frobenius on \(B\), then every vector of \(\ker F_Q\) lifts to a vector in \(\ker F_H\) by subtracting a preimage from \(B\). This identifies the two kernels. If \(\ker F_Q\cap\operatorname{im}F_Q=0\), then a vector of \(\ker F_H\cap\operatorname{im}F_H\) projects to zero and hence lies in \(B\), where its being a kernel vector makes it zero. The version with a bijective quotient was proved directly above.

We have constructed a point of \(D_d\) with stable corank one on the full coherent cohomology for every \(d\ge2\). Removing the bijective ambient rank-two subspace in input 2 also preserves stable corank one. Indeed, for the extension just considered, the kernel identification works in both directions. If \(q\in\ker F_Q\cap\operatorname{im}F_Q\), lift it to \(x=F_H(h)\). Then \(F_H(x)\in B\); choose \(b\in B\) with \(F_B(b)=F_H(x)\). Now \(x-b\) lies in \(\ker F_H\), and it also lies in \(\operatorname{im}F_H\), since \(b\in B=\operatorname{im}F_B\). Thus \(x-b=0\), so \(q=0\). Hence the Euler bundle Frobenius has stable corank one at this point.

### 3.3 Passage to the geometric generic point

For a regular Frobenius matrix \(A\) on the rank-\(r\) Euler bundle, stable corank one is expressed, on the determinant divisor, by

\[
\operatorname{rank}A=r-1,
\qquad \operatorname{rank}(A A^{[2]})=r-1.
\tag{3.2}
\]

Over an algebraically closed residue field, this is exactly that the kernel is one-dimensional and disjoint from the image. The rank conditions define an open subset of \(D_d\). The constructed point makes it nonempty, and input 1 makes \(D_d\) integral. Thus its geometric generic point has stable corank one. This argument uses the explicit point and irreducibility; reducedness by itself would not suffice.

## 4. The local inertia and its integral fixed hyperplane

We give the local calculation because it is also needed to extend global invariant vectors. Let \(R\) be the strict henselization of the discrete valuation ring of \(P\) at the generic point of \(D\). Let \(K\) be its fraction field and \(\kappa\) its separably closed residue field. The residue field need not be perfect.

The special Frobenius-fixed scheme is étale, since the Jacobian of \(A z^{[2]}-z\) is the identity. By geometric stable corank one, it has \(2^{r-1}\) geometric points, and their span has dimension \(r-1\): over an algebraic closure the semilinear module is a bijective rank-\(r-1\) summand and a Frobenius-zero line, and the fixed vectors form a basis of the bijective summand. These points are already over \(\kappa\), because the special fixed scheme is finite étale and \(\kappa\) is separably closed. The total fixed-point scheme over \(R\) is étale by the same Jacobian calculation, although it need not be finite over \(R\). Its residue-field points lift by the henselian étale retraction property (Stacks, Tag 04GG). Thus henselian lifting gives \(r-1\) fixed vectors

\[
e_1,\ldots,e_{r-1}\in\mathcal E(R),\qquad \Phi(e_i)=e_i,
\]

whose reductions are independent. They span a direct summand; extend them to an \(R\)-basis with \(e_0\). In this basis

\[
\Phi(e_0)=a e_0+\sum_{i=1}^{r-1}b_i e_i,
\qquad \Phi(e_i)=e_i.
\tag{4.1}
\]

Here \(a\) has valuation one: the determinant divisor of \(\Phi\) is reduced and is locally \(D\). This is the regular Euler matrix, not an assertion that the original Cartier contraction matrix is symmetric.

A fixed vector with coordinates \((z,y_1,\ldots,y_{r-1})\) satisfies

\[
a z^2=z,\qquad y_i^2+y_i=b_i z^2.
\tag{4.2}
\]

Thus either \(z=0\), in which case every \(y_i\in\mathbf F_2\), or \(z=1/a\), in which case

\[
y_i^2+y_i=b_i/a^2.
\tag{4.3}
\]

Choose one solution of (4.3) over a separable closure of \(K\), and call the corresponding fixed vector \(v_0\). The generic fixed-vector space has the \(\mathbf F_2\)-basis \(v_0,e_1,\ldots,e_{r-1}\). Its inertia image \(J\) fixes all the \(e_i\), while

\[
g(v_0)=v_0+\sum_i c_i(g)e_i,
\qquad c_i(g)\in\mathbf F_2.
\tag{4.4}
\]

Consequently \(J\) is an elementary abelian common-axis shear group, and each nonidentity element is a transvection. If \(J\ne1\), its common fixed space is exactly

\[
V^J=\operatorname{span}_{\mathbf F_2}(e_1,\ldots,e_{r-1}),
\tag{4.5}
\]

and all these fixed vectors are integral over \(R\). This establishes the additional regularity statement needed below. No assertion that a separably closed residue field is perfect is used.

The common-axis conclusion is also supplied by input 5. The present proof does not require its numerical contraction-rank lower bound: the natural subgroup and purity will force \(J\ne1\).

## 5. Purity gives a nonempty single orbit of inertia generators

Take the connected finite Galois cover of \(X\) corresponding to the kernel of the representation with image \(G\), and normalize \(P\) in its function field. Normalization is finite because \(P\) is excellent. Let \(N\) be the normal subgroup of \(G\) generated by inertia above the generic point of \(D\).

The quotient cover by \(N\), normalized over \(P\), is unramified at every codimension-one point. Away from \(D\) this follows from the original étale cover of \(X\); at \(D\) it follows from killing the inertia image over the strict henselian trait. The source is normal, the target \(P\) is regular, and the map is finite and generically étale. Purity of the branch locus therefore makes the quotient cover étale over all of \(P\). Projective space over an algebraically closed field has no nontrivial connected finite étale cover. Hence \(G/N=1\).

These are exactly the hypotheses of the standard purity result (Stacks, Lemma 58.21.4, Tag 0BMB), and projective-space simple connectedness is SGA 1, Exposé XI, Proposition 1.1. Thus no possible branching confined to higher codimension has been omitted.

Since \(D\) is geometrically integral, all prolongations of its one generic valuation in this Galois cover have inertia groups conjugate **inside \(G\)**. Therefore \(G\) is generated by the \(G\)-conjugates of the one shear group \(J\) in §4.

Moreover \(J\ne1\). Otherwise purity would give \(G=1\), contradicting the supplied natural \(\mathrm{GL}_8\) subgroup. Thus the family of inertia generators is nonempty and consists of nontrivial shear groups, and \(G\) is generated by transvections.

## 6. There are no geometric invariant vectors

Let \(v\in V^G\). It defines a global flat section of \(\mathbb V_X\), hence a regular section of \(\mathcal E|_X\), and thus a rational section of \(\mathcal E\) on \(P\).

At the generic point of \(D\), this vector is fixed by \(J\). Since \(J\ne1\), equation (4.5) expresses it as an \(\mathbf F_2\)-linear combination of the integral vectors \(e_1,\ldots,e_{r-1}\). It is therefore regular over the strict henselian trait. Regularity descends to the original discrete valuation ring: its valuation is unchanged by strict henselization, or equivalently membership in the vector-bundle lattice descends by faithful flatness.

At every other codimension-one point of \(P\), the vector is already regular because that point belongs to \(X\). Normality and local freeness now extend the rational section over all of \(P\). But

\[
H^0(P,\Omega_P^1)=0,
\]

as follows directly from the Euler sequence and \(H^0(P,\mathcal O_P(-1))=0\). Hence \(v=0\), proving

\[
V^G=0.
\tag{6.1}
\]

The nontriviality of inertia is essential here. The scalar equation \(a z^2=z\) has the polar fixed solution \(z=1/a\). Thus regularity cannot be inferred from the fixed-vector equation alone. It follows because a nontrivial common-axis inertia group fixes only the integral hyperplane.

This argument concerns vectors in \(V\), not covectors in \(V^\vee\). In even degree the invariant covector space is three-dimensional by input 4; this is fully compatible with (6.1).

## 7. The commutator space is nonzero and absolutely irreducible

Define

\[
W_0=[G,V]=\operatorname{span}_{\mathbf F_2}\{(g-1)v:g\in G,\ v\in V\}.
\]

For any representation, annihilating these differences is equivalent to being an invariant covector. Therefore

\[
W_0=\operatorname{ann}((V^\vee)^G)=W
\tag{7.1}
\]

with the notation in the target. It is nonzero because \(G\ne1\) acts faithfully.

We can apply input 6 with \(\widetilde G=G\). There is a single geometric conjugacy orbit, so no arithmetic coprimality condition is needed. For completeness, the relevant special case has a short direct proof, valid after every coefficient extension.

Write a shear group as

\[
J=\{1+u\otimes\varphi:u\in U_J\},
\qquad U_J\subseteq\ker\varphi,
\]

where \(\varphi\in V^\vee\) is nonzero and \(U_J\) is its nonzero centre subspace. Then \([J,V]=U_J\). Since the conjugates of \(J\) generate \(G\), their centre subspaces span \(W\).

Let \(K_0/\mathbf F_2\) be any field extension, and let \(Z\subseteq W\otimes K_0\) be a nonzero \(G\)-stable subspace. Fixed-vector equations commute with field extension, so \((V\otimes K_0)^G=0\). For a nonzero \(z\in Z\), some conjugate \(J'\) must move \(z\). Its axis functional \(\varphi'\) therefore has \(\varphi'(z)\ne0\). For every \(u\in U_{J'}\),

\[
(1+u\otimes\varphi'-1)z=\varphi'(z)u\in Z.
\]

Dividing by the nonzero scalar gives \(U_{J'}\otimes K_0\subseteq Z\). Conjugating by \(G\) gives every other centre subspace, so \(Z=W\otimes K_0\). This proves that \(W\) is absolutely irreducible over \(\mathbf F_2\).

The natural eight-dimensional subspace supplied in input 3 lies in \(W\), since its natural general linear group has commutator space equal to that subspace. In particular the nonzero-dimensional hypothesis in the full stabilizer criterion has the required scope.

## 8. Full geometric image and parity

All hypotheses of input 7 now hold:

- \(G\) is generated by transvections, by §§4–5.
- \(V^G=0\), by §6.
- \(G\) contains the supplied natural \(\mathrm{GL}_8\) subgroup fixing a complementary subspace pointwise.
- \(W=[G,V]\) is irreducible, in fact absolutely irreducible, by §7.

Therefore \(G\) is the full pointwise stabilizer of \(I=(V^\vee)^G\). In any vector-space splitting \(V=W\oplus Q\),

\[
G=\left\{
\begin{pmatrix}A&B\\0&1_Q\end{pmatrix}:
A\in\mathrm{GL}(W),\ B\in\operatorname{Hom}_{\mathbf F_2}(Q,W)
\right\}
=\operatorname{Hom}_{\mathbf F_2}(Q,W)\rtimes\mathrm{GL}(W).
\tag{8.1}
\]

Here the identification of \(I\) is precisely the allowed statement in input 4; it is not newly proved in this report. If \(d\) is odd, \(I=0\), so \(W=V\) and

\[
G_{\mathrm{geom}}=\mathrm{GL}_{9d^2-1}(\mathbf F_2).
\tag{8.2}
\]

If \(d\) is even, \(\dim I=3\), giving

\[
\dim Q=3,\qquad\dim W=(9d^2-1)-3=9d^2-4.
\tag{8.3}
\]

This proves the geometric target for \(d\ge2\). For \(d=1\), the already supplied \(\mathrm{GL}_8\) result gives the same conclusion, with the natural module absolutely irreducible and no invariant vectors or covectors.

## 9. The arithmetic image over the perfect ground field

Return to the perfect field \(k\), and write \(\Gamma\) for arithmetic monodromy on the relative quotient \(V\). Because \(U_d\) is geometrically connected, the fundamental-group exact sequence is

\[
1\longrightarrow\pi_1(U_{d,\bar k})
\longrightarrow\pi_1(U_d)
\longrightarrow\operatorname{Gal}(\bar k/k)
\longrightarrow1.
\tag{9.1}
\]

Only the surjectivity on the right and normality of the geometric image are needed. This does not require a \(k\)-rational point of \(U_d\). The exact sequence is the standard one for a geometrically connected scheme over a field (SGA 1, Exposé IX, Theorem 6.1).

In particular \(G\triangleleft\Gamma\), so \(\Gamma\) preserves \(I\), \(W\), and \(Q\). Although the ambient cohomology is constant after geometric base change, it can have a nontrivial arithmetic Galois action. The entire argument here concerns its canonical relative quotient, as in the target; it makes no claim about a full pointwise stabilizer on unquotiented curve cohomology.

### 9.1 Odd degree

For odd \(d\), the geometric image is already all of \(\mathrm{GL}(V)\). Since

\[
G\subseteq\Gamma\subseteq\mathrm{GL}(V),
\]

the arithmetic image is also \(\mathrm{GL}_{9d^2-1}(\mathbf F_2)\).

### 9.2 Even degree: the quotient action is exactly the supplied Galois image

By input 4 there is a Galois-equivariant identification

\[
I\simeq\mathbf F_2^{S_A}/\mathbf F_2\mathbf 1
\xrightarrow{\sim}\mathbf F_2^{S_A\setminus\{0\}},
\qquad[(a_s)]\longmapsto(a_s+a_0)_{s\ne0}.
\tag{9.2}
\]

The identity point is Galois-fixed. Thus the image on \(I\) is the permutation representation of the **actual** subgroup \(H\le S_3\) from the target. Evaluation identifies \(Q\simeq I^\vee\). A permutation representation is canonically self-dual through the usual coordinate dot product, also over \(\mathbf F_2\). Hence the image on \(Q\) is the same embedded subgroup \(H\le\mathrm{GL}_3(\mathbf F_2)\).

Surjectivity in (9.1) ensures that every element of this Galois image occurs in arithmetic monodromy. No assumption that \(H=S_3\) has been introduced.

### 9.3 Containing the full kernel forces the full inverse image

Let \(P_W\subseteq\mathrm{GL}(V)\) be the stabilizer of \(W\), and let

\[
\pi:P_W\longrightarrow\mathrm{GL}(Q)
\]

be its quotient action. By (8.1),

\[
\ker\pi=G.
\]

We have \(G\subseteq\Gamma\subseteq\pi^{-1}(H)\) and \(\pi(\Gamma)=H\). For any \(p\in\pi^{-1}(H)\), choose \(\gamma\in\Gamma\) with \(\pi(\gamma)=\pi(p)\). Then \(p\gamma^{-1}\in\ker\pi=G\subseteq\Gamma\), so \(p\in\Gamma\). Therefore

\[
\Gamma=\pi^{-1}(H).
\tag{9.3}
\]

In a vector-space splitting \(V=W\oplus Q\), this is exactly

\[
G_{\mathrm{arith}}
=\left\{
\begin{pmatrix}A&B\\0&h\end{pmatrix}:
A\in\mathrm{GL}(W),\ h\in H,\ B\in\operatorname{Hom}_{\mathbf F_2}(Q,W)
\right\}
=\operatorname{Hom}_{\mathbf F_2}(Q,W)
\rtimes\bigl(\mathrm{GL}(W)\times H\bigr).
\tag{9.4}
\]

This is an equality of actual finite matrix groups, not merely of semisimplifications or abstract quotients. No splitting of the field's fundamental-group sequence is required; the full-kernel argument supplies every matrix in the inverse image.

## 10. Checks against plausible but insufficient arguments

1. **Reduced determinant alone is not used to infer stable corank.** An explicit reducible curve supplies a stable-corank-one point, and the rank conditions plus integral Hasse divisor give generic stability.
2. **Fixed vectors and invariant covectors are distinct issues.** The former vanish by inertia and regular extension. The latter are the separately supplied parity-dependent theorem, and have dimension three in even degree.
3. **The fixed-vector equation alone does not exclude poles.** The local equation `a z^2=z` exhibits the polar solution `1/a`. Nontrivial inertia excludes that solution from the invariant subspace.
4. **No hidden arithmetic orbit condition enters absolute irreducibility.** The Hasse divisor is geometrically integral, so inertia is a single conjugacy orbit inside the geometric group itself. The one-orbit argument uses `Gtilde=G`.
5. **The natural block alone is not being treated as irreducibility.** It first forces nontriviality; purity and the fixed-vector proof then supply the hypotheses for the centre-space argument. Only afterward is the full stabilizer criterion applied.
6. **No symmetric contraction matrix is assumed.** The symmetric bilinear product and its normalized square identity are the allowed facts; the proof uses the Euler Frobenius matrix and its actual transpose convention.
7. **The contraction-rank estimate is not needed to manufacture a nonempty family.** Purity and the supplied natural subgroup prove nontrivial inertia directly.
8. **The arithmetic result keeps the actual Galois subgroup.** It remains valid when `H` is trivial or a proper subgroup of `S_3`.

All target assertions, including product polarizations and all positive degrees, are covered with these hypotheses. No counterexample or unresolved synthesis gap remains in this reconstruction.

## References and permitted prior work

Grothendieck, A., et al. (1971/2004). *Revêtements étales et groupe fondamental (SGA 1)*. Lecture Notes in Mathematics, 224; revised electronic edition, arXiv:math/0206203v2. https://arxiv.org/pdf/math/0206203 . Exposé XI, Proposition 1.1, gives simple connectedness of projective space over an algebraically closed field; Exposé IX, Theorem 6.1, supplies the geometric/arithmetic fundamental-group exact sequence. Both statements were opened directly during this review.

The Stacks Project Authors. (2026). *Purity of branch locus*, Lemma 58.21.4, Tag 0BMB. https://stacks.math.columbia.edu/tag/0BMB . The normal-source, regular-target, finite, codimension-one-unramified hypotheses were checked explicitly in §5.

The Stacks Project Authors. (2026). *Henselian local rings*, Lemmas 10.153.3 and 10.153.7, Tags 04GG and 04GK. https://stacks.math.columbia.edu/tag/04GG ; https://stacks.math.columbia.edu/tag/04GK . These give the étale lifting/retraction property and the finite-étale residue equivalence used in §4.

Permitted project inputs are exactly those scoped in §1 and the packet. The previously checked simple-contact construction is in `return/research/blind_all_degree/comparison.md`, §3; its SHA-256 is recorded in the exposure log and freeze manifest. The higher-degree Hasse theorem is used as input 1 rather than re-proved here.
