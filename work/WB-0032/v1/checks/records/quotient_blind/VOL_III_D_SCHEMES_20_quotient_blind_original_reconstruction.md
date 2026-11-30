# Paper XX — original statement-only reconstruction

## Status, provenance, and scope

**Worker:** `/root/quotient_blind`. **Model:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort is not exposed by the runtime. This is a mathematical reconstruction and audit, not a machine-checked formal proof and not a claim of novelty.

The original input was read at `2026-11-30T08:48:47.704731+00:00` (UTC timestamp taken immediately before the first byte read):

- `VOL_III_D_SCHEMES_20_statement_only_packet.md`.
- SHA-256: `ba2e6adf71aa96b7f8b47cbc0e11c4659bfecc5fdea7365fa9e46875d6ef2e3e`.

A parent-authorized, statement-only finite Galois supplement was read at `2026-11-30T08:55:27.645662+00:00`:

- `VOL_III_D_SCHEMES_20_galois_statement_supplement.md`.
- SHA-256: `9885c233cc9435066dea360ac3ecae9483df21a9fe816b585d7b9288f56e81ca`.

A final parent-authorized, statement-only arbitrary-site supplement was read at `2026-11-30T08:58:48.521441+00:00`:

- `VOL_III_D_SCHEMES_20_site_statement_supplement.md`.
- SHA-256: `537f732f3deab60d760228f2884514e689f4bf94d3b6f897b6270c27757da5c1`.

No source proof, target manuscript, other worker's reconstruction, or external page has been opened. The only records read are the three authorized statement inputs and this worker's own records. The parent stated that a target manuscript did not exist at the creation of each statement input. No mathematical assertion in this record depends on later comparison material. The exposure log and seal manifest accompanying this document record its closure before any later source exposure.

### Verdict

All four proposed main statements are valid with the exact background supplied in the packet. The finite Galois and arbitrary-site supplements are also valid. There is no correction to the proposed conclusions. The proofs below establish several qualifications that are essential to their interpretation:

1. For an arbitrary subgroup sheaf, the homogeneous projection is a torsor **as a sheaf**. Flatness is needed for the asserted algebraic-space quotient and the geometric fppf conclusion.
2. The reverse implication in A uses the **converse direction** of the classifying-stack criterion explicitly granted in the packet. It does not silently deduce flatness from the sheaf-theoretic word “torsor.”
3. In the general-cover form of B, rigidity concerns all pullbacks. Ordinary automorphisms over the covering scheme are insufficient. For a finite Galois cover, ordinary rigidity over the extension field is sufficient, because the relevant intersections are finite disjoint unions of that field.
4. The algebra and scheme arrows in C and D are opposite. For the right action, the displayed canonical map has the stated direction and formula.
5. Faithful flatness in C is a genuine condition. Rank zero on even one nonempty open-and-closed part of the base gives no torsor there.
6. The quotient in D is initially an additive-group quotient. Perfectness of the coefficient field is what gives the stated polynomial quotient its natural vector-space description.

## 1. Authorized imports and elementary conventions

The following are the only substantial results imported without proof. Their scope is exactly that declared in the input packet.

**N1. Free flat quotients.** A free action of a flat, locally finitely presented group algebraic space on an algebraic space has an algebraic-space fppf quotient; the quotient map is an fppf torsor. The packet attributes this fact to the Stacks Project, Tag 06PH.

**N2. Classifying-stack criterion.** For a group algebraic space \(K\to S\), the fppf classifying stack \(BK\) is algebraic if and only if \(K\to S\) is flat and locally of finite presentation. The packet attributes this exact equivalence to the Stacks Project, Tag 06PL.

**N3. Algebraicity of quotient stacks.** The quotient stack for an action of a flat, locally finitely presented group algebraic space on an algebraic space is algebraic.

**N4. Effective descent.** Affine schemes, finite locally free morphisms, algebraic spaces, and quasi-coherent algebras satisfy the standard effective fpqc descent statements. In particular these statements apply to fppf covers.

**N5. Additive torsors.** On an affine scheme, \(H^1_{\mathrm{fppf}}(\mathbf G_a)=0\). We use this in its degree-one torsor meaning: every fppf \(\mathbf G_a\)-torsor on an affine scheme admits a section and is trivial. The packet also grants that Frobenius on \(\mathbf G_a\) is an fppf epimorphism with kernel \(\alpha_p\); the proof below constructs its fibers explicitly and does not require that extra assertion as an import.

The tag attributions above are input metadata. The corresponding source pages have not been opened or independently checked in this reconstruction. In particular, the argument for A is a proof from the **stated** N2, not an independent proof or source verification of N2.

All algebras are commutative and unital; the zero algebra is allowed. A scheme action is a right action unless a different convention is written explicitly. Sheaves are fppf sheaves. A torsor under a group sheaf \(K\) is a sheaf \(P\) with a right \(K\)-action which is equivariantly isomorphic to \(K\) on an fppf cover of the base. When the group is not known to be flat, this definition alone does **not** say that a represented torsor is a flat morphism.

We use elementary properties of sheaves and the defining full-faithfulness/effectivity assertions of a stack in groupoids. We supply below the additional torsor constructions and the needed ring-algebra arguments. Checking an equality, or checking that a morphism of sheaves is an isomorphism, can be done after a covering: local inverses agree on overlaps by uniqueness and therefore glue.

### 1.1 Equivariant maps of torsors are isomorphisms

Let \(P\) and \(P'\) be right torsors under the same group sheaf \(K\) over \(T\), and let \(f:P\to P'\) be \(K\)-equivariant. Choose an fppf cover \(T_i\to T\) on which \(P\) has a section \(p_i\). The section \(f(p_i)\) of \(P'\) gives a trivialization of \(P'\) on the same cover. In the trivializations

\[
K_{T_i}\longrightarrow P_{T_i},\quad g\longmapsto p_i g,
\qquad
K_{T_i}\longrightarrow P'_{T_i},\quad g\longmapsto f(p_i)g,
\]

the morphism \(f\) is the identity, since \(f(p_i g)=f(p_i)g\). Thus it is locally an isomorphism and hence globally an isomorphism. This proof uses neither flatness nor representability of \(K\).

### 1.2 The torsor pair map

For a right torsor \(P\) under \(K\), the map

\[
P\times K\longrightarrow P\times_T P,
\qquad (p,g)\longmapsto(p,pg)
\tag{1.2.1}
\]

is an isomorphism of sheaves. On a cover with a section of \(P\), it becomes
\((h,g)\mapsto(h,hg)\), with inverse \((h,h')\mapsto(h,h^{-1}h')\). The local inverses glue. Conversely, if \(P\to T\) admits local sections on an fppf cover and (1.2.1) is an isomorphism, each chosen section gives a torsor trivialization. These assertions are about sheaves and remain true for nonflat group schemes.

## 2. Theorem A: homogeneous quotient and flatness

Let \(S\) be a scheme, \(n>0\), \(H=\operatorname{GL}_{n,S}\), and \(G\hookrightarrow H\) a closed subgroup scheme of finite presentation over \(S\). Let \(Q\) be the sheafification of the presheaf of right cosets \(T\mapsto H(T)/G(T)\).

### 2.1 Two sheaf facts that do not require flatness

By the definition of sheafification, every section of \(Q\) has representatives in \(H\) after an fppf covering. Thus \(\pi:H\to Q\) is an epimorphism of fppf sheaves. Equality of the images of \(h_1,h_2\in H(T)\) means that on a cover of \(T\) there are elements \(g_i\in G(T_i)\) with \(h_2=h_1g_i\). Each \(g_i\) is necessarily the restriction of \(h_1^{-1}h_2\in H(T)\). They agree on overlaps; as \(G\) is a sheaf and \(G\to H\) a monomorphism, they glue to one \(g\in G(T)\). Consequently

\[
H\times_S G\xrightarrow{\sim}H\times_Q H,
\qquad (h,g)\longmapsto(h,hg).
\tag{2.1.1}
\]

For a section \(q:T\to Q\), choose an fppf cover \(T_i\to T\) and a lift \(h_i\in H(T_i)\). The fiber \(H\times_Q T_i\) is identified with \(G_{T_i}\) by \(g\mapsto h_i g\). This is a right-equivariant identification. Hence \(H\to Q\) is a \(G\)-torsor in the sheaf sense, whether or not \(G\) is flat. No flatness conclusion has been drawn here.

The action of \(G\) on \(H\) is free: for every \(T\), cancellation in \(H(T)\) shows that \(hg=h\) implies \(g=e\). More generally, (2.1.1) identifies the action relation with the corresponding kernel-pair relation.

### 2.2 The forward implication

Suppose \(G\to S\) is flat. It is locally of finite presentation by the hypothesis of finite presentation. Apply N1 to its free right multiplication action on the scheme \(H\). It follows that \(Q\) is an algebraic space and that \(H\to Q\) is an fppf \(G\)-torsor. In particular, this morphism is faithfully flat and locally of finite presentation, with the conventional scheme/algebraic-space meaning of those terms.

### 2.3 The homogeneous-stack equivalence, including all action conventions

To prove the converse, we first construct an equivalence of fppf stacks

\[
BG\simeq[Q/H]
\tag{2.3.1}
\]

without assuming flatness of \(G\). The right action of \(H\) on \(Q\) in this formula is

\[
(aG)\cdot h=h^{-1}aG.
\tag{2.3.2}
\]

This is well defined on cosets and hence on their sheafification. It is a right action because
\((q\cdot h_1)\cdot h_2=(h_1h_2)^{-1}q=q\cdot(h_1h_2)\). Let \(q_0=eG\). Its stabilizer is exactly \(G\): the equality \(h^{-1}G=G\) is locally the condition \(h\in G\), and membership in the subgroup sheaf descends.

With this right-action convention, an object of \([Q/H](T)\) is a right \(H_T\)-torsor \(P\) together with a map \(f:P\to Q_T\) satisfying
\(f(ph)=f(p)\cdot h\). Morphisms are equivariant torsor morphisms commuting with the maps to \(Q_T\).

**Induction from \(G\) to \(H\).** Given a right \(G_T\)-torsor \(E\), form the fppf sheaf quotient

\[
P=E\times^{G_T}H_T
= (E\times_T H_T)/G_T,
\qquad (e,h)\cdot g=(eg,g^{-1}h).
\tag{2.3.3}
\]

There is a right \(H_T\)-action \([e,h]k=[e,hk]\). If \(e_0\) is a local section of \(E\), the formula
\([e_0g,h]\mapsto gh\) identifies \(P\) with \(H_T\) on that cover. The formula is unchanged by the relation in (2.3.3), and its inverse is \(h\mapsto[e_0,h]\). Thus \(P\) is an fppf \(H_T\)-torsor.

Define

\[
f_E:P\longrightarrow Q_T,
\qquad [e,h]\longmapsto h^{-1}G.
\tag{2.3.4}
\]

Replacing \((e,h)\) by \((eg,g^{-1}h)\) changes the right side to \(h^{-1}gG=h^{-1}G\), so (2.3.4) is well defined. Moreover,
\(f_E([e,h]k)=k^{-1}h^{-1}G=f_E([e,h])\cdot k\). An equivariant morphism \(E\to E'\) induces \([e,h]\mapsto[e',h]\), giving a functor \(BG(T)\to[Q/H](T)\).

**Reduction from \(H\) to \(G\).** Given \((P,f)\), take the sheaf-theoretic fiber

\[
E=P\times_{Q_T,q_0}T.
\tag{2.3.5}
\]

The stabilizer calculation gives a right \(G_T\)-action on \(E\). This sheaf has fppf-local sections. Indeed, first trivialize \(P\) and let \(p\) be a local section. Next use the sheaf epimorphism \(H\to Q\) to write \(f(p)=aG\) on a further fppf cover. Equation (2.3.2) gives

\[
f(pa)=f(p)\cdot a=a^{-1}aG=q_0,
\]

so \(pa\) is a section of \(E\). If \(e,e'\) are sections of \(E\) over the same test scheme, the torsor pair map for \(P\) gives a unique \(h\) with \(e'=eh\). Equivariance gives \(q_0=q_0\cdot h\), whence \(h\in G\). Therefore \(E\) is a \(G_T\)-torsor. Morphisms of \((P,f)\) restrict to morphisms of these fibers.

**The two functors are quasi-inverse.** Starting with \((P,f)\), the morphism

\[
E\times^{G_T}H_T\longrightarrow P,
\qquad [e,h]\longmapsto eh
\tag{2.3.6}
\]

is well defined, right-equivariant, and respects the maps to \(Q_T\), since \(f(eh)=q_0\cdot h=h^{-1}G\). It is an isomorphism: it is a morphism of \(H_T\)-torsors, so Section 1.1 applies. Starting with \(E\), the map

\[
E\longrightarrow f_E^{-1}(q_0),\qquad e\longmapsto[e,1]
\tag{2.3.7}
\]

is equivariant and locally an isomorphism. To see the local inverse explicitly, a local representative \([e,h]\) belongs to the fiber precisely when \(h\in G\), and then \([e,h]=[eh,1]\). This construction is independent of the representative by (2.3.3). The maps (2.3.6) and (2.3.7) are natural in torsor morphisms and commute with base change in \(T\). They therefore give the stack equivalence (2.3.1), rather than merely a bijection on isomorphism classes.

The equivalence is formulated for sheaf torsors. If one uses the convention that quotient-stack torsors are represented by algebraic spaces, there is no discrepancy: an \(H\)-torsor is locally the affine scheme \(H\), so N4 represents it by an affine scheme over its base. The same is true of a \(G\)-torsor here, since \(G\) is affine as a closed subgroup of the affine group \(H\). This representability argument does not assert flatness of \(G\).

### 2.4 The reverse implication

Suppose now that \(Q\) is an algebraic space. The group \(H=\operatorname{GL}_{n,S}\) is flat and locally of finite presentation over \(S\). Indeed, on an affine base \(\operatorname{Spec}R\), its coordinate algebra is

\[
R[x_{ij},\det(x)^{-1}]
\cong R[x_{ij},v]/(v\det(x)-1).
\]

The second expression proves finite presentation as an algebra. The first is a localization of a polynomial algebra. Polynomial extension is free as an \(R\)-module, and localization preserves exactness (a fraction is zero precisely after multiplication by a suitable denominator), so the algebra is flat over \(R\). These statements are local on \(S\).

N3 applied to the action (2.3.2) makes \([Q/H]\) an algebraic stack. The equivalence (2.3.1) makes \(BG\) an algebraic stack. The converse direction of N2 then forces \(G\to S\) to be flat and locally of finite presentation. In particular it is flat, as required. Once this has been established, Section 2.2 supplies the geometric fppf properties of \(H\to Q\).

This completes both directions without an invalid inference from an unqualified sheaf torsor to a flat morphism.

### 2.5 The dual-number counterexample

Set \(k=\mathbf F_2\), \(A=k[\epsilon]/(\epsilon^2)\), and

\[
D=A[x]/(\epsilon x,x^2).
\]

The primitive formula \(\Delta(x)=x\otimes1+1\otimes x\), the counit \(x\mapsto0\), and the antipode \(x\mapsto-x=x\) define a Hopf \(A\)-algebra. To check that the comultiplication respects the relations, one has

\[
\Delta(\epsilon x)=\epsilon x\otimes1+1\otimes\epsilon x=0,
\]

using the balancing relation in the tensor product, and

\[
\Delta(x^2)=x^2\otimes1+2x\otimes x+1\otimes x^2=0.
\]

The counit and antipode preserve the ideal. Coassociativity, the counit identities, and the antipode identities follow on the generator \(x\) from the displayed primitive formulas and on \(A\) from the algebra structure. Thus \(G=\operatorname{Spec}D\) is an affine \(A\)-group of finite presentation.

It is a closed subgroup of \(\operatorname{GL}_{2,A}\) under

\[
x\longmapsto
\begin{pmatrix}1&x\\0&1\end{pmatrix}.
\]

More explicitly, the corresponding coordinate map

\[
A[a,b,c,d,(ad-bc)^{-1}]\longrightarrow D,
\quad a,d\mapsto1,\ b\mapsto x,\ c\mapsto0
\]

is surjective. Its kernel is the ideal generated by
\(a-1,d-1,c,\epsilon b,b^2\), as is seen by taking the quotient. The image of the determinant is \(1\). Matrix multiplication adds the upper-right entries; their defining conditions are stable under addition because the characteristic is two. This also verifies compatibility with the group law directly.

The \(A\)-module \(D\) is not flat. Tensor the injection \((\epsilon)\hookrightarrow A\) with \(D\). Since \((\epsilon)\cong A/(\epsilon)\) as an \(A\)-module,

\[
(\epsilon)\otimes_A D\cong D/\epsilon D
\cong k[x]/(x^2).
\]

The element represented by \(\epsilon\otimes x\) corresponds to the nonzero class of \(x\). Its image in \(A\otimes_A D\cong D\) is \(\epsilon x=0\). Tensoring has therefore destroyed injectivity, which contradicts flatness. Equivalently, \(D\cong A\oplus kx\) as an \(A\)-module.

The reverse implication of A now proves that \(\operatorname{GL}_{2,A}/G\) is not an algebraic space. No claim is made that its sheaf quotient fails to exist; that sheaf exists and the homogeneous projection remains a torsor in the sheaf sense of Section 2.1.

## 3. Theorem B: rigid descent on an arbitrary site

We prove the final arbitrary-site statement, which includes the original fppf statement as a special case. Let \(\mathscr C\) be a site with the fiber products used in the argument, let \(U\to S\) be a covering morphism, and let \(F\) be a stack in groupoids on \(\mathscr C\). Let \(\xi\in F(U)\). Suppose that for every \(T\to U\), the object \(\xi_T\) has exactly the identity automorphism. Equivalently, the automorphism sheaf on the slice over \(U\) is the terminal group sheaf. Suppose also that the two pullbacks of \(\xi\) to \(U_2=U\times_S U\) are locally isomorphic.

Pullbacks in a category fibered in groupoids are understood with their canonical coherence isomorphisms. Choosing a cleavage permits the formulas below to be written in the familiar notation; all equalities are statements after these canonical identifications.

### 3.1 Local existence and rigidity give one global isomorphism

Let \(p_1,p_2:U_2\to U\). Because \(F\) is a stack, the assignment

\[
T\longmapsto
\operatorname{Isom}_{F(T)}((p_1^*\xi)_T,(p_2^*\xi)_T)
\]

is a sheaf on the slice over \(U_2\). It has at most one element on every test object: if \(a,b\) are two isomorphisms with this source and target, \(b^{-1}a\) is an automorphism of a pullback of \(\xi\), so it is the identity. By hypothesis this sheaf has a section on a covering family. These local sections agree on all overlaps by the same uniqueness and therefore glue to one global isomorphism

\[
\alpha:p_1^*\xi\xrightarrow{\sim}p_2^*\xi.
\tag{3.1.1}
\]

The isomorphism is unique. This step requires uniqueness on the slice site, not just the assertion \(\operatorname{Aut}_{F(U)}(\xi)=1\).

### 3.2 The cocycle condition is forced

On \(U_3=U\times_S U\times_S U\), let \(q_i\) be the three projections to \(U\), and let \(p_{ij}\) be the projections to \(U_2\). The two morphisms

\[
p_{13}^*\alpha,
\qquad
p_{23}^*\alpha\circ p_{12}^*\alpha
\]

are isomorphisms from \(q_1^*\xi\) to \(q_3^*\xi\). The source is a pullback of \(\xi\), so it has only the identity automorphism. The two isomorphisms are therefore equal. Likewise, pulling (3.1.1) back along the diagonal \(U\to U_2\) gives an automorphism of \(\xi\), so it is the identity. Thus \(\alpha\) is a descent datum, including its normalization. Every descent datum has an underlying isomorphism (3.1.1), so the datum is unique.

### 3.3 Effectivity and the marked descent groupoid

The stack condition gives an equivalence between \(F(S)\) and the category of descent data for the cover \(U\to S\). Hence there are \(\eta\in F(S)\) and an isomorphism

\[
[external-host-path]
\]

whose induced datum is \(\alpha\). With the direction in this formula, the induced datum is
\(p_2^*u\circ(p_1^*u)^{-1}\), using the canonical identification of the two pullbacks of \(\eta\).

Define the marked descent groupoid \(\mathcal D_\xi\) as follows. Its objects are pairs \((\eta,u)\), with \(\eta\in F(S)\) and \([external-host-path] A morphism
\((\eta,u)\to(\eta',u')\) is an isomorphism \([external-host-path]'\) such that

\[
u'\circ v_U=u.
\tag{3.3.1}
\]

Every pair induces the unique datum \(\alpha\). For two objects of \(\mathcal D_\xi\), the only possible pullback of a morphism satisfying (3.3.1) is

\[
v_U=(u')^{-1}u.
\]

This morphism is compatible with their descent data: substituting the two formulas for \(\alpha\) gives exactly the usual intertwining equation. Full faithfulness of stack descent therefore gives one and only one \(v\) over \(S\). Since effectivity has shown that \(\mathcal D_\xi\) is nonempty, it has exactly one morphism between every two objects. Choosing any object identifies it, up to equivalence, with the terminal groupoid. The assertion is an equivalence of groupoids, not literal equality of all descended objects.

### 3.4 Universal rigidity descends

Let \(T\to S\) be any object of the slice site and \(a\) an automorphism of \(\eta_T\). The base change \(T\times_S U\to T\) is a cover. Over it, \(\eta\) is identified through \(u\) with a pullback of \(\xi\), so \(a\) becomes the identity. The automorphism presheaf of \(\eta_T\) is a sheaf, hence separated; the equality with the identity descends. Thus \(a=\mathrm{id}\) for every \(T\to S\), proving that the automorphism sheaf of \(\eta\) is trivial.

This proof uses no representability of \(F\), its objects, or its Isom sheaves. It uses no subcanonicality assumption on \(\mathscr C\). It uses only the stack axioms, the slice sheaves of isomorphisms, the pullback stability of covers, and the indicated fiber products. It consequently proves the arbitrary-site supplement in its stated scope.

## 4. The finite Galois assertion and its bounded strengthening

Let \(L/k\) be a finite Galois extension, \(\Gamma=\operatorname{Gal}(L/k)\), and \(F\) an fppf stack. Put \(U=\operatorname{Spec}L\), \(S=\operatorname{Spec}k\), and let \(\xi\in F(U)\). Assume only

\[
\operatorname{Aut}_{F(U)}(\xi)=\{1\},
\qquad \sigma^*\xi\cong\xi\quad(\sigma\in\Gamma).
\tag{4.0.1}
\]

Here \(\sigma^*\) is pullback along the automorphism of \(\operatorname{Spec}L\) whose ring map is \(\sigma:L\to L\). We show that (4.0.1), without universal rigidity, gives the supplemented conclusion.

### 4.1 The Čech intersections and projection conventions

The ring homomorphism

\[
\Theta:L\otimes_k L\longrightarrow\prod_{\sigma\in\Gamma}L,
\qquad x\otimes y\longmapsto (x\,\sigma(y))_\sigma
\tag{4.1.1}
\]

is an isomorphism. For completeness, its elementary linear-algebra justification is as follows. A finite Galois extension has \([L:k]\) distinct \(k\)-automorphisms. To count them, write \(L\) as a tower obtained by adjoining finitely many generators. An embedding of one intermediate field extends across the next adjunction by sending its generator to any root of the transformed minimal polynomial. That polynomial is separable, and all its roots lie in \(L\): it divides the generator's separable minimal polynomial over \(k\), which splits in \(L\) by normality. Thus the number of extensions at each step equals the degree of that step. Multiplying over the tower gives \([L:k]\) embeddings of \(L\) into \(L\); each is surjective because it is an injective endomorphism of a finite-dimensional \(k\)-vector space.

Distinct field homomorphisms \(\sigma_i:L\to L\) are linearly independent over \(L\). Indeed, if a nontrivial relation \(\sum_{i=1}^r c_i\sigma_i(y)=0\) for every \(y\) has the least possible positive number of nonzero coefficients, choose \(a\) with \(\sigma_1(a)\ne\sigma_r(a)\). Subtract \(\sigma_r(a)\) times the relation at \(y\) from the relation at \(ay\). One obtains a nonzero relation with fewer terms, a contradiction. A one-term relation is impossible by evaluating at \(1\). Relative to a \(k\)-basis of \(L\), the matrix \((\sigma(b_j))_{\sigma,j}\) therefore has independent rows and is invertible. Both sides of (4.1.1) have dimension \([L:k]\) over the first copy of \(L\), so this proves that \(\Theta\) is an isomorphism of vector spaces and hence of algebras.

Thus

\[
U\times_S U\cong\coprod_{\sigma\in\Gamma}\operatorname{Spec}L.
\tag{4.1.2}
\]

On the \(\sigma\)-component, \(p_1\) is induced by the identity of \(L\), while \(p_2\) is induced by \(\sigma\). Consequently the two pullbacks of \(\xi\) restrict to \(\xi\) and \(\sigma^*\xi\). Similarly,

\[
L\otimes_k L\otimes_k L\xrightarrow{\sim}
\prod_{(\sigma,\tau)\in\Gamma^2}L,
\quad x\otimes y\otimes z\longmapsto(x\,\sigma(y)\,\tau(z))_{\sigma,\tau}.
\tag{4.1.3}
\]

It follows either by applying (4.1.1) twice or by the same basis argument. On each of these components the three pullbacks of \(\xi\) are \(\xi,\sigma^*\xi,\tau^*\xi\).

An fppf stack evaluated on a finite disjoint union is the product of its values on the components. Indeed, the component inclusions form a cover, their pairwise overlaps are empty, and the empty covering of the empty scheme forces the value there to be the terminal groupoid. The stack descent axiom gives the product assertion. Thus isomorphisms and their equalities on (4.1.2) and (4.1.3) can be checked component by component.

### 4.2 Unique datum without universal rigidity

For each \(\sigma\), (4.0.1) supplies an isomorphism \(\xi\to\sigma^*\xi\), by inverting the given isomorphism if necessary. It is unique, because the ratio of two such isomorphisms is an automorphism of \(\xi\) in \(F(U)\). These unique maps assemble over (4.1.2) to one and only one isomorphism \(p_1^*\xi\to p_2^*\xi\).

On the component \((\sigma,\tau)\) of (4.1.3), the two sides of the Čech cocycle equation are isomorphisms from \(\xi\) to \(\tau^*\xi\). They coincide because \(\operatorname{Aut}_{F(U)}(\xi)=1\). The identity-component condition follows in the same way. This proves the cocycle condition without testing automorphisms on arbitrary \(L\)-schemes. The reason is specific: every component on which the cocycle is tested is again \(\operatorname{Spec}L\).

The morphism \(U\to S\) is an fppf cover: \(L\) is a nonzero finite-dimensional vector space over \(k\), hence finite free and faithfully flat, and is a finite-presentation \(k\)-algebra. Therefore stack effectivity gives a descent \(\eta\in F(S)\). The proof of Section 3.3 applies to the unique datum just constructed and shows that the marked descent groupoid is equivalent to the terminal groupoid.

If \(v\) is an automorphism of \(\eta\) over \(k\), its pullback to \(L\) is, through the marking, an automorphism of \(\xi\); it is the identity. Sheaf separation along \(\operatorname{Spec}L\to\operatorname{Spec}k\) gives \(v=\mathrm{id}\). This proves exactly the supplement: the descended object has no nonidentity automorphism **over \(k\)**. No universal automorphism-sheaf conclusion follows from (4.0.1) alone.

The original packet's Galois consequence follows by the stronger universal-rigidity assumption and additionally has the universal conclusion from Section 3.4. The statement is about this particular cover. Nothing in the proof asserts that an intersection of other fields of definition is a field of definition, or that a least field of definition exists.

## 5. Elementary algebra needed for C and D

### 5.1 Finite locally free algebras are of finite presentation

Let \(C\) be an \(R\)-algebra finite locally free as an \(R\)-module. On a principal open over which it is free with basis \(e_1,\ldots,e_r\), write

\[
e_i e_j=\sum_k m_{ij}^k e_k,
\qquad 1_C=\sum_k u_k e_k.
\]

The map from the polynomial algebra sending \(X_i\) to \(e_i\) induces

\[
R[X_1,\ldots,X_r]/
\left(X_iX_j-\sum_km_{ij}^kX_k,\;1-\sum_ku_kX_k\right)
\xrightarrow{\sim}C
\tag{5.1.1}
\]

on that open. To check injectivity, the relations reduce every monomial of degree at least two to a linear combination of the \(X_i\), and the last relation removes the constant term. If such a linear combination maps to zero, all its coefficients vanish because the \(e_i\) form a basis. This proves (5.1.1), including finite presentation locally on the base. In rank zero the last relation is \(1=0\), so the formula still gives the zero algebra.

For a global algebra version, a finite locally free module is finitely presented. One can verify this without a freeness assumption on all of \(\operatorname{Spec}R\): choose a finite principal-open cover on which the module is finite free; lift finitely many local generators after clearing denominators to obtain finitely many global generators. The cokernel of the resulting map from a finite free module is zero because it vanishes on the cover. Its kernel is locally a direct summand of a finite free module and is therefore locally finitely generated; clearing denominators on the same finite cover gives finitely many global kernel generators. Vanishing on a finite principal-open cover detects zero modules: if an element is killed by a power of every covering element, sufficiently high powers of those elements still generate the unit ideal, so the element is zero. This justifies both clearing-and-gluing steps.

If \(C\) has a finite module presentation with generators \(e_i\) and linear relations \(\ell_j\), the global version of (5.1.1) includes the finitely many relations \(\ell_j(X)=0\). Monomial reduction again gives a surjection from the presented module \(C\) to the quotient algebra, inverse to its evaluation map to \(C\). Thus \(C\) is globally a finitely presented \(R\)-algebra as well.

### 5.2 Flatness, faithful flatness, and rank

A finite locally free module is flat: localizing an exact sequence at a point and tensoring with a free module preserves exactness; exactness of modules is detected by localization. The latter detection follows directly: if a module contains a nonzero element \(m\), take a maximal ideal containing its proper annihilator. Then \(m\) remains nonzero at that maximal ideal.

For such a module \(C\), faithful flatness is equivalent to positive rank at every point. If its rank is zero at \(\mathfrak p\), then
\(\kappa(\mathfrak p)\otimes_R C=0\) although \(\kappa(\mathfrak p)\ne0\), contradicting faithfulness. Conversely, if \(C_{\mathfrak p}\) is free of positive rank for every \(\mathfrak p\) and \(M\otimes_R C=0\), then \(M_{\mathfrak p}^{\oplus r(\mathfrak p)}=0\) for every \(\mathfrak p\), hence \(M=0\). A flat tensor functor that detects zero modules is faithful: if a map \(u\) becomes zero, flatness identifies the tensor of its image with the image of its tensor, so its image is zero by detection. This proves the asserted criterion for faithful flatness.

For a finite locally free algebra of positive rank everywhere, \(\operatorname{Spec}C\to\operatorname{Spec}R\) is surjective: every fiber \(C\otimes_R\kappa(\mathfrak p)\) is a nonzero algebra over a field and therefore has a prime ideal (one may choose a maximal ideal). Together with Section 5.1 and flatness, this proves that the morphism is fppf. These observations justify the use of \(\operatorname{Spec}C\) itself as a cover below.

If \(B\) is a Hopf \(R\)-algebra, its unit and counit satisfy \(\varepsilon\circ\eta=\mathrm{id}_R\). Thus \(R\) is an \(R\)-module direct summand of \(B\). If \(B\) is finite locally free, it is consequently faithfully flat, and its rank is at least one at every point of a nonempty base. Equivalently, after tensoring with a residue field, the counit still splits the unit of the fiber algebra.

### 5.3 The faithfully flat equalizer

If \(C\) is faithfully flat over \(R\), then

\[
0\longrightarrow R\xrightarrow{\eta}C
\xrightarrow{\delta}C\otimes_R C,
\qquad
\delta(c)=1\otimes c-c\otimes1,
\tag{5.3.1}
\]

is exact. Here is a complete verification. Tensor (5.3.1) with \(C\) on the left. The first map becomes
\(C\to C\otimes_R C\), \(x\mapsto x\otimes1\), which is injective because multiplication is a left inverse. The next map takes

\[
\sum_i x_i\otimes y_i
\longmapsto
\sum_i x_i\otimes1\otimes y_i-
\sum_i x_i\otimes y_i\otimes1.
\]

If its value is zero, multiply the first two factors of that equality. One obtains

\[
\sum_i x_i\otimes y_i
=\left(\sum_i x_i y_i\right)\otimes1.
\]

Thus the kernel is exactly the image of the preceding map. The tensored complex is exact. Flatness preserves kernels and images, so the homology modules of the original complex tensor to zero. Faithfulness forces those modules to be zero. This proves (5.3.1), including injectivity of \(R\to C\). In particular,

\[
\{c\in C:1\otimes c=c\otimes1\}=\eta(R).
\tag{5.3.2}
\]

The same argument shows that a morphism of modules whose kernel and cokernel vanish after a faithfully flat extension is an isomorphism. We will also use the elementary preservation of faithful flatness by arbitrary base change: for an \(R'\)-module \(M\),

\[
M\otimes_{R'}(C\otimes_R R')\cong M\otimes_R C.
\]

This identity gives both flatness and detection of zero modules over \(R'\).

## 6. Theorem C: the Hopf-algebra equivalence

Let \(B\) be a commutative Hopf \(R\)-algebra finite locally free over \(R\), and write \(G=\operatorname{Spec}B\). By a coaction on an \(R\)-algebra \(C\) we mean a **unital \(R\)-algebra homomorphism**

\[
\rho:C\longrightarrow C\otimes_R B
\]

satisfying

\[
(\rho\otimes\mathrm{id}_B)\rho
=(\mathrm{id}_C\otimes\Delta)\rho,
\qquad
(\mathrm{id}_C\otimes\varepsilon)\rho=\mathrm{id}_C.
\tag{6.0.1}
\]

This is the usual comodule-algebra meaning of “coaction” in the proposed statement. It is the condition that makes \(\rho\) a scheme action after taking spectra. The maps and isomorphisms of algebras below are maps and isomorphisms in the category of commutative unital algebras.

### 6.1 From a torsor to its coordinate algebra

Let \(P\) be an fppf \(G\)-torsor over \(\operatorname{Spec}R\). On a trivializing cover, it is represented by \(G\), which is affine and finite locally free. The equivariant transition isomorphisms obey the descent cocycle because they come from the sheaf \(P\). N4 therefore represents \(P\) by an affine scheme \(\operatorname{Spec}C\), and descends the finite locally free property to \(C\) over \(R\).

The ranks are locally those of \(B\) after the trivializing cover. The latter are positive by Section 5.2. Every base point is hit by that cover, and rank is unchanged by extending the residue field; hence \(C\) has positive rank at every base point. Section 5.2 proves that \(C\) is faithfully flat.

The action \(P\times_R G\to P\) yields the algebra map \(\rho\). Its associativity and identity properties give (6.0.1): the order of the factors is \(C,B,B\), and the right-action associativity law pulls back to \((\rho\otimes\mathrm{id})\rho=(\mathrm{id}\otimes\Delta)\rho\).

The torsor pair isomorphism (1.2.1) is

\[
\theta:P\times_R G\xrightarrow{\sim}P\times_R P,
\quad (p,g)\longmapsto(p,pg).
\]

Taking coordinate algebras reverses its direction. The pullback is

\[
\beta:C\otimes_R C\xrightarrow{\sim}C\otimes_R B,
\quad c\otimes d\longmapsto(c\otimes1)\rho(d).
\tag{6.1.1}
\]

The first factor is evaluated at \(p\), and the second at \(pg\); this explains both the factor order and the formula. No antipode or inversion belongs in (6.1.1) with the specified right action and pair map.

### 6.2 From a comodule algebra to a torsor

Conversely, suppose \(C\) is finite locally free and faithfully flat over \(R\), that \(\rho\) is a coaction as in (6.0.1), and that (6.1.1) is an isomorphism. Let \(P=\operatorname{Spec}C\). Equations (6.0.1) define a right \(G\)-action on \(P\). Section 5.2 makes \(P\to\operatorname{Spec}R\) an fppf cover.

The inverse affine-scheme equivalence identifies (6.1.1) with the isomorphism

\[
\theta:P\times_R G\xrightarrow{\sim}P\times_R P,
\quad(p,g)\longmapsto(p,pg).
\tag{6.2.1}
\]

Regard both sides over \(P\) through their first factor. The base change of \(P\) to the cover \(P\) has the diagonal section \(p\mapsto(p,p)\), and (6.2.1) is the corresponding trivialization. It is right-equivariant: multiplication by \(h\) in the group coordinate sends \((p,g)\) to \((p,gh)\), and its image is \((p,(pg)h)\), which is the action on the second \(P\)-factor. Hence \(P\) is an fppf \(G\)-torsor.

These constructions recover each other, because affine schemes and their coordinate algebras are contravariantly equivalent, and the action is exactly the coaction used in constructing them.

### 6.3 Morphisms and the groupoid statement

Let \(\mathcal A_B\) have the displayed comodule algebras as objects and coaction-preserving \(R\)-algebra homomorphisms as morphisms. For
\(f:C\to C'\), preservation means

\[
\rho_{C'}\circ f=(f\otimes\mathrm{id}_B)\circ\rho_C.
\tag{6.3.1}
\]

Taking spectra gives a \(G\)-equivariant map

\[
\operatorname{Spec}C'\longrightarrow\operatorname{Spec}C.
\]

Conversely, every equivariant map of the affine torsors gives exactly one homomorphism satisfying (6.3.1). This proves full faithfulness, with the direction reversed. Section 1.1 makes every such scheme map an isomorphism; consequently every morphism of \(\mathcal A_B\) is an isomorphism as well. Thus \(\mathcal A_B\) is a groupoid and the construction is an equivalence

\[
\mathcal A_B^{\mathrm{op}}\simeq
\operatorname{Tors}_{\mathrm{fppf}}(\operatorname{Spec}R,G).
\tag{6.3.2}
\]

The opposite-groupoid notation prevents an ambiguity that would be hidden by passing only to isomorphism classes.

### 6.4 Equality of ranks

At a prime \(\mathfrak p\), let

\[
c=\dim_{\kappa(\mathfrak p)}(C\otimes_R\kappa(\mathfrak p)),
\qquad
b=\dim_{\kappa(\mathfrak p)}(B\otimes_R\kappa(\mathfrak p)).
\]

Tensor (6.1.1) with the residue field. Both sides are finite-dimensional vector spaces, of dimensions \(c^2\) and \(cb\). Hence \(c^2=cb\). Faithful flatness gives \(c>0\), so \(c=b\). This proves equality at every point. The rank functions may vary between connected components; the assertion does not require one constant integer over the whole base.

### 6.5 Invariants

Define

\[
C^G=\{c\in [external-host-path]
\]

Because \(\rho\) is unital, (6.1.1) gives

\[
\beta(1\otimes c)=\rho(c),
\qquad
\beta(c\otimes1)=c\otimes1.
\]

Its injectivity therefore identifies \(C^G\) with the equalizer of
\(c\mapsto1\otimes c\) and \(c\mapsto c\otimes1\). Section 5.3 says that this equalizer is the image of the injective structure map \(R\to C\). Thus the notation \(C^G=R\) is justified as an actual identification through that map, not merely a noncanonical abstract isomorphism.

### 6.6 Base change and arbitrary bases

For any ring homomorphism \(R\to R'\), put

\[
B'=B\otimes_R R',\qquad C'=C\otimes_R R'.
\]

The Hopf maps and coaction tensor to the corresponding maps over \(R'\). Finite local freeness is preserved by base change, as is faithful flatness by Section 5.3. Under the canonical reassociation of tensor factors, \(\beta_{C'}\) is \(\beta_C\otimes_R R'\), so it remains an isomorphism. The affine-scheme construction is exactly pullback of the torsor. The same calculation applies to morphisms and composition, giving compatibility of the equivalence with arbitrary, including nonflat, base change. It also gives \((C')^{G'}=R'\); no unjustified general principle that invariants commute with arbitrary base change is being assumed.

For an arbitrary scheme \(S\) and a finite locally free group scheme \(G\to S\), write \(\mathcal B\) for its quasi-coherent finite locally free Hopf algebra. The global version of the algebra category consists of quasi-coherent commutative \(\mathcal O_S\)-algebras \(\mathcal C\), finite locally free and faithfully flat, with a coaction

\[
\mathcal C\longrightarrow\mathcal C\otimes_{\mathcal O_S}\mathcal B
\]

and an isomorphism

\[
\mathcal C\otimes_{\mathcal O_S}\mathcal C
\xrightarrow{\sim}
\mathcal C\otimes_{\mathcal O_S}\mathcal B
\]

given locally by (6.1.1). On each affine open the preceding proof applies. The relative spectrum \(\operatorname{Spec}_S\mathcal C\) and its action glue, as do their equivariant morphisms. Conversely a torsor is locally affine and finite locally free on a trivializing fppf cover, and N4 descends these properties to an affine morphism \(P\to S\); its quasi-coherent algebra is \(p_*\mathcal O_P\). N4 glues the algebras and their compatible coactions, while the algebra equations can be checked on the cover. These constructions are inverse on overlaps by their formulas, so they give the same equivalence over \(S\). This proves the proposed gluing assertion, including compatibility with further fpqc descent.

### 6.7 Why faithful flatness is indispensable

Over a nonzero ring \(R\), the zero algebra \(C=0\) is finite locally free of rank zero. There is a unique unital algebra map \(0\to0\otimes_R B=0\), and all coaction equations hold. Both sides of \(\beta\) are zero, so \(\beta\) is an isomorphism. Nevertheless \(\operatorname{Spec}C\) is empty and cannot have local sections over any nonempty point of \(\operatorname{Spec}R\); it is not a torsor there. Equivalently, tensoring any nonzero module with \(C\) gives zero, so faithful flatness fails.

The issue is not confined to the entirely zero algebra. For example, take \(R=k\times k\), the trivial group \(G=\operatorname{Spec}R\), so \(B=R\), and \(C=k\) through projection onto the first factor. Then \(C\) is a nonzero finite locally free \(R\)-algebra with ranks \(1\) and \(0\) on the two components. Its only coaction is the trivial one and \(\beta:C\otimes_R C\to C\) is multiplication, an isomorphism. It still misses the second component of the base. Thus adding merely \(C\ne0\) would not repair omission of faithful flatness.

No step in this proof applies the finite locally free descent statement to a torsor under a nonflat group: the local model in Section 6.1 is finite locally free precisely because \(B\) has that hypothesis.

## 7. Theorem D: the full affine \(\alpha_p\)-torsor groupoid

Let \(p\) be prime, let \(R\) be an \(\mathbf F_p\)-algebra, and let

\[
B=R[t]/(t^p),\qquad
\Delta(t)=t\otimes1+1\otimes t,\quad
\varepsilon(t)=0,\quad \iota(t)=-t.
\]

The primitive formula respects \(t^p=0\), because in characteristic \(p\),
\((x+y)^p=x^p+y^p\) for commuting elements. This identity follows from the binomial expansion: every intermediate binomial coefficient \(\binom pi\), \(0<i<p\), is divisible by \(p\). Thus \(B\) is a commutative Hopf algebra, free with basis \(1,t,\ldots,t^{p-1}\), and its group scheme is \(\alpha_p\).

### 7.1 Each displayed equation gives a torsor

For \(a\in R\), let

\[
C_a=R[z]/(z^p-a),\qquad T_a=\operatorname{Spec}C_a.
\]

Division by the monic polynomial \(z^p-a\) gives a unique representative of degree less than \(p\): existence follows by subtracting the leading monomial repeatedly, and uniqueness follows because a nonzero multiple of a monic polynomial cannot have smaller degree than that polynomial. This remains valid over an arbitrary, possibly nonreduced ring. Hence \(C_a\) is free of rank \(p\), with basis \(1,z,\ldots,z^{p-1}\), and is faithfully flat over \(R\).

The formula

\[
\rho_a(z)=z\otimes1+1\otimes t
\tag{7.1.1}
\]

defines an \(R\)-algebra homomorphism because
\((z\otimes1+1\otimes t)^p=z^p\otimes1+1\otimes t^p=a\otimes1\).
It is counital and coassociative: on the generator, the two iterated coactions both give
\(z\otimes1\otimes1+1\otimes t\otimes1+1\otimes1\otimes t\), and the counit removes the second term of (7.1.1).

Its canonical map is the algebra homomorphism

\[
\begin{aligned}
R[x,y]/(x^p-a,y^p-a)&\longrightarrow
R[z,t]/(z^p-a,t^p),\\
x&\longmapsto z,\\
y&\longmapsto z+t.
\end{aligned}
\tag{7.1.2}
\]

An inverse sends \(z\mapsto x\) and \(t\mapsto y-x\). It is well defined because \((y-x)^p=y^p-x^p=0\). The composites are the identity on the generators of both algebras. Therefore (7.1.2) is an isomorphism. Theorem C makes \(T_a\) an fppf \(\alpha_p\)-torsor, with the right translation action specified by (7.1.1).

This calculation also directly verifies the granted Frobenius epimorphism on affine tests: adjoining a root of \(z^p-a\) is a finite free, faithfully flat cover. No separability or reducedness assumption was used.

### 7.2 Every affine-base torsor has this form

Let \(T\) be any fppf \(\alpha_p\)-torsor over \(\operatorname{Spec}R\). By Theorem C it is represented by \(\operatorname{Spec}C\), with \(C\) finite locally free and faithfully flat, and \(C^{\alpha_p}=R\).

Extend the structure group along \(\alpha_p\hookrightarrow\mathbf G_a\) by forming the fppf sheaf quotient

\[
E=T\times^{\alpha_p}\mathbf G_a,
\qquad
(x,v)\cdot u=(x\cdot u,v-u).
\tag{7.2.1}
\]

The sheaf \(E\) has a right \(\mathbf G_a\)-action \([x,v]+w=[x,v+w]\). On an fppf cover with a section \(x_0\) of \(T\), the formula

\[
[x_0\cdot u,v]\longmapsto u+v
\tag{7.2.2}
\]

identifies \(E\) with \(\mathbf G_a\). It is unchanged by the relation in (7.2.1), and its inverse is \(w\mapsto[x_0,w]\). Hence \(E\) is a \(\mathbf G_a\)-torsor. This is a construction of the torsor as a sheaf; no unproved representability assertion about the contracted product is required.

N5 supplies a global trivialization \(\psi:E\xrightarrow{\sim}\mathbf G_a\) that is equivariant for right addition. Define

\[
j:T\longrightarrow E,\qquad x\longmapsto[x,0],
\quad\text{and}\quad z=\psi\circ j:T\longrightarrow\mathbf G_a.
\]

The formula
\([x\cdot u,0]=[x,u]=[x,0]+u\) gives

\[
z(x\cdot u)=z(x)+u.
\]

Since \(T=\operatorname{Spec}C\), the map \(z\) is an element of \(C\), and the last equation says

\[
\rho(z)=z\otimes1+1\otimes t.
\tag{7.2.3}
\]

Taking \(p\)-th powers gives \(\rho(z^p)=z^p\otimes1\). The invariant calculation in C consequently gives a unique \(a\in R\) with \(z^p=a\) inside \(C\). Thus the map \(R[Z]\to C\), \(Z\mapsto z\), factors through \(C_a\), giving a morphism

\[
T\longrightarrow T_a.
\]

Equation (7.2.3) makes it equivariant. Both sheaves are \(\alpha_p\)-torsors, so Section 1.1 makes the morphism an isomorphism. This proves essential surjectivity for all \(R\), including rings with nilpotents. It does not require a choice of a basis of \(C\) adapted to the action or an unproved normal-form assertion about arbitrary coactions.

### 7.3 Every morphism is exactly one translation

Let \(f:T_a\to T_{a'}\) be an equivariant morphism. Its coordinate pullback has the direction

\[
f^*:C_{a'}\longrightarrow C_a.
\]

Write \(z'\) for the generator of \(C_{a'}\) and put \(w=f^*(z')\in C_a\). Equivariance and the two coaction formulas imply

\[
\rho_a(w)=w\otimes1+1\otimes t.
\]

Subtract (7.1.1). It follows that \(w-z\) is invariant, so Theorem C gives a unique \(b\in R\) with

\[
w=z+b.
\tag{7.3.1}
\]

The defining relation on \(z'\) gives

\[
a'=w^p=(z+b)^p=a+b^p
\]

inside \(C_a\). The structure map \(R\to C_a\) is injective by Section 5.3 (or directly by the displayed free basis), so this is the equality \(a'=a+b^p\) in \(R\).

Conversely, if \(b\in R\) satisfies \(a'=a+b^p\), the formula

\[
f_b^*:C_{a'}\longrightarrow C_a,
\qquad z'\longmapsto z+b
\tag{7.3.2}
\]

respects the polynomial relation and the coaction, so defines an equivariant morphism \(f_b:T_a\to T_{a'}\). Its inverse is \(f_{-b}:T_{a'}\to T_a\): the equality \((-b)^p=-b^p\), including characteristic two, verifies the parameter relation, and the composites subtract and add the same element.

If \(f_b:T_a\to T_{a'}\) and \(f_c:T_{a'}\to T_{a''}\), then on coordinate algebras

\[
(f_c\circ f_b)^*(z'')
=f_b^*(z'+c)=z+b+c.
\]

Thus the composite corresponds to \(b+c\). The identity corresponds to \(0\), and inverses to negation. These are exactly the morphisms and operations in the groupoid proposed in D. Equations (7.3.1)–(7.3.2) prove bijections on every Hom set; Section 7.2 proves essential surjectivity. The assignment is therefore an equivalence of groupoids, with the claimed map direction, not merely a classification of objects up to isomorphism.

### 7.4 Isomorphism classes and automorphism groups

The Frobenius image

\[
F(R)=\{b^p:b\in R\}
\]

is an additive subgroup: \(b^p+c^p=(b+c)^p\), \(-b^p=(-b)^p\), and \(0=0^p\). Two parameters define isomorphic torsors exactly when their difference belongs to this subgroup. Hence

\[
\pi_0\operatorname{Tors}(R,\alpha_p)\cong R/F(R)
\]

as an additive-group quotient. It is automatically an \(\mathbf F_p\)-vector space, but there is no asserted natural \(R\)-module structure on it in general. The automorphisms of each individual \(T_a\) are exactly

\[
\{b\in R:b^p=0\}
\]

with addition as their group operation. This statement retains information discarded by the quotient of isomorphism classes.

The formulas are natural under every homomorphism \(R\to R'\): parameters and translation elements map to their images, and tensoring \(C_a\) gives \(C_{a'}\) for the image of \(a\). Thus, on affine tests, the automorphism sheaf of any \(\alpha_p\)-torsor is the sheaf \(\alpha_p\), even if its automorphism group over one reduced ring is zero.

### 7.5 The perfect-field polynomial case

Let \(R=k[u]\) with \(k\) perfect of characteristic \(p\). For a polynomial \(b=\sum_i c_i u^i\),

\[
b^p=\sum_i c_i^p u^{pi}.
\]

Therefore \(F(k[u])\subseteq k[u^p]\). Conversely, given a polynomial \(\sum_i d_i u^{pi}\), perfectness supplies \(c_i\in k\) with \(c_i^p=d_i\) for every coefficient in its finite support. The polynomial is then \((\sum_i c_i u^i)^p\). Thus

\[
F(k[u])=k[u^p]
=\bigoplus_{j\ge0} k\,u^{pj}.
\]

This is a \(k\)-vector subspace. The monomial basis of \(k[u]\) decomposes it as

\[
k[u]=
\left(\bigoplus_{j\ge0}k\,u^{pj}\right)
\oplus
\left(\bigoplus_{\substack{m\ge1\\p\nmid m}}k\,u^m\right).
\]

Consequently the classes of \(u^m\), with \(m>0\) and \(p\nmid m\), are a \(k\)-basis of the quotient. The constant monomial is omitted because exponent zero is divisible by \(p\) and every constant has a \(p\)-th root in \(k\). Perfectness is used precisely to obtain all coefficients in the first summand and the \(k\)-vector-space structure of the image.

## 8. Boundary tests and logically necessary distinctions

### 8.1 Ordinary rigidity does not replace universal rigidity for a general cover

Here is an explicit counterexample to that weakening of B, derived from the preceding proofs. Let \(k\) be a perfect field of characteristic \(p\), set \(S=\operatorname{Spec}k\), let \(U=\operatorname{Spec}k[u]\), and take \(F=B\alpha_p\). The morphism \(U\to S\) is fppf: its algebra is a nonzero vector space over \(k\), hence faithfully flat, and is a finitely presented \(k\)-algebra. Let \(\xi=T_u\).

Because \(k[u]\) is reduced, the automorphism group of \(\xi\) over \(U\) is zero: an element \(b\in k[u]\) with \(b^p=0\) must be zero. On \(U\times_S U=\operatorname{Spec}k[u_1,u_2]\), the two pullbacks are \(T_{u_1}\) and \(T_{u_2}\). They become isomorphic after the finite free, faithfully flat extension

\[
k[u_1,u_2]\longrightarrow
k[u_1,u_2,b]/(b^p-(u_2-u_1)),
\]

by the translation \(z'\mapsto z+b\). Thus all the hypotheses of the weakened statement, using only \(\operatorname{Aut}_{F(U)}(\xi)=1\), hold.

Nevertheless \(\xi\) does not descend to \(S\). Theorem D gives \(H^1(k,\alpha_p)=k/k^p=0\), so every \(\alpha_p\)-torsor over \(k\) is trivial. Its pullback to \(k[u]\) is trivial. But \(u\notin F(k[u])\) by Section 7.5, so \(T_u\) is not trivial. This contradiction rules out a descent. The missing hypothesis is exactly the triviality of the full automorphism sheaf; after adjoining a nonzero element \(\delta\) with \(\delta^p=0\), translation by \(\delta\) is a nonidentity automorphism.

This does not contradict the finite Galois supplement: \(\operatorname{Spec}k[u]\to\operatorname{Spec}k\) is not a finite Galois field cover, and its intersections are not disjoint unions of the original covering field.

### 8.2 The Galois supplement cannot conclude universal rigidity

Take \(k=\mathbf F_p\), \(L=\mathbf F_{p^2}\), \(F=B\alpha_p\), and let \(\xi\) be the trivial \(\alpha_p\)-torsor over \(L\). It is defined over \(k\), hence \(\sigma^*\xi\cong\xi\) for every Galois automorphism. Since \(L\) is a field, \(\alpha_p(L)=0\), so \(\operatorname{Aut}_{F(L)}(\xi)=1\). Its descent is the trivial torsor over \(k\), whose automorphism group over \(k\) is likewise trivial.

Its automorphism sheaf is nonetheless \(\alpha_p\). Over \(k[\delta]/(\delta^p)\), the nonzero class \(\delta\) defines a nonidentity translation automorphism. Thus the supplement's restriction to automorphisms over \(k\), rather than all \(k\)-schemes, is necessary.

### 8.3 The empty base and the zero ring

If \(S\) is empty, the only \(S\)-scheme is empty. The groups \(H,G\), and the quotient \(Q\) in A are empty as schemes over \(S\), and the asserted flatness and local-presentation properties hold vacuously. The torsor assertion is the unique torsor in the sheaf category over the empty base. There is no nonempty-base counterexample hidden here.

If \(R=0\), any unital \(R\)-algebra is necessarily zero. Hence \(B=C=0\) in C. The category of modules over the zero ring has only its zero object, so tensoring with zero is the identity functor on that category and is faithful and exact. In this precise sense \(0\) is faithfully flat over \(0\). The corresponding map of empty schemes is surjective and is the unique torsor over the empty base; pointwise rank assertions are vacuous. In D, there is one parameter \(a=0\), one translation \(b=0\), and the displayed groupoid is terminal, again agreeing with the unique torsor. This is why the packet correctly restricts the zero-algebra warning to a **nonempty** base.

The stack proof of B also handles empty covers whenever they exist in the chosen topology: the stack condition for an empty covering forces the relevant groupoid to be terminal. No separate nonemptiness hypothesis is used in the abstract descent argument.

### 8.4 “Coaction on an algebra” must retain its algebra meaning

Under its standard meaning, used in Section 6, theorem C is correct. If one weakens “coaction” to mean only a coassociative counital \(R\)-linear map and reads “isomorphism” for \(\beta\) as only a module isomorphism, the claim is false. Here is a concrete test showing why the category must be explicit.

Let \(R=\mathbf Q\), let \(B=\mathbf Q^{\mathbf Z/2}\) be the Hopf algebra of functions on the two-element group, and let \(C=\mathbf Q\times\mathbf Q\). Define the linear involution

\[
s(x,y)=\left(\frac{x+y}{2},\frac{3x-y}{2}\right).
\]

One checks \(s^2=\mathrm{id}\) and \(s(1,1)=(1,1)\). A linear representation of the two-element group gives the coassociative counital linear coaction
\(\rho(c)=(c,s(c))\) under \(C\otimes B\cong C\times C\). But it is not an algebra coaction: for \(e_1=(1,0)\),

\[
s(e_1)=(1/2,3/2),\qquad
s(e_1)^2=(1/4,9/4)\ne s(e_1^2).
\]

Its linear canonical map is nevertheless invertible. For the input basis
\(e_1\otimes e_1,e_1\otimes e_2,e_2\otimes e_1,e_2\otimes e_2\), and the output order given first by the two \(e_1\)-coordinates in \(C\times C\), then by the two \(e_2\)-coordinates, it has diagonal blocks

\[
\begin{pmatrix}1&0\\1/2&1/2\end{pmatrix},
\qquad
\begin{pmatrix}0&1\\3/2&-1/2\end{pmatrix}.
\]

Their product determinant is \(-3/4\ne0\). All finite-free and faithful-flat module conditions hold, yet there is no scheme action arising from this nonmultiplicative \(\rho\). The precise repair of this weakened reading is to require \(\rho\) to be a unital algebra homomorphism, as in Section 6. Equivalently, if \(\beta\) is explicitly required to be an algebra isomorphism, its restriction along \(d\mapsto1\otimes d\) already forces that algebra condition. This is a terminological boundary, not a counterexample to the normal comodule-algebra reading of the proposed theorem.

## 9. Dependency ledger and conclusion of the blind audit

The argument imports no target proof or additional literature. Its substantial dependencies are:

| Assertion | Authorized imported facts actually used | Additional material proved here |
|---|---|---|
| A, flatness implies algebraic quotient | N1 | Freeness of right multiplication |
| A, algebraic quotient implies flatness | N2, N3; N4 only to reconcile represented-torsor conventions | The complete induction/reduction equivalence \(BG\simeq[Q/H]\); flatness and finite presentation of \(\operatorname{GL}_n\) |
| A, dual-number counterexample | The already proved A | Hopf ideal, closed embedding, explicit failure of flatness |
| B, fppf and arbitrary-site forms | Only the defining stack and sheaf axioms | Unique glued isomorphism, automatic cocycle, contractibility of marked descents, descent of universal rigidity |
| Finite Galois supplement | Only the stack axioms beyond elementary field algebra | Tensor-product decomposition, componentwise uniqueness, effective descent, and exact limitation on automorphisms |
| C | N4 | Finite-presentation algebra lemma; faithful-flat equalizer; both constructions; all morphisms; rank and invariants; base-change formulas |
| D | N5, together with the already proved C | Explicit torsors and canonical-map inverse; contracted product; complete Hom-set calculation; polynomial quotient basis |

The finite-Galois and arbitrary-site supplements strengthen different parts of B and are compatible: the first weakens the rigidity hypothesis for one particular fppf cover, while the second enlarges the ambient category of sites while preserving the universal-rigidity hypothesis. Neither permits replacing universal rigidity by ordinary rigidity for a general cover.

No main statement has been refuted under its standard category conventions and the exact background supplied. The only wording clarification needed for a fully explicit theorem C is the standard algebra-homomorphism meaning of its coaction and canonical-map isomorphism. The counterexamples in Sections 6.7 and 8 show exactly where weakened variants would fail. This is the complete original reconstruction to be sealed before any source or target exposure.





## Original-record closure

Reconstruction closed for sealing at `2026-11-30T09:11:06.078601+00:00` UTC. The three authorized statement inputs and this worker's own records are the complete exposure set. No source proof, target manuscript, other worker output, or external source has been opened. Any future comparison must be a separate record; this original is not to be amended.
