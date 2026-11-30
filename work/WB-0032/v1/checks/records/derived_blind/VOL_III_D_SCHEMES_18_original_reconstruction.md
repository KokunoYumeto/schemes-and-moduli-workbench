# Paper XVIII — original statement-only reconstruction

## 0. Exposure, model, scope, and conventions

This is the original reconstruction by the independent statement-only worker. Its initial mathematical input was exclusively `checks/records/derived_blind/VOL_III_D_SCHEMES_18_statement_packet.md`. The worker's fresh fork did not contain the root worker's source-proof readings. Before sealing this document I did not open anything under `source/`, a target manuscript, source-selection notes, source-audit records, another worker's reconstruction, an old certificate, or a solution to this problem. I did not search the web. No external primary theorem or external proof was opened. The only other files read or executed were files authored by this worker in `work/paper18_blind/`.

The worker used the inherited OpenAI GPT-6 Astra runtime in the ChatGPT Pro context. The runtime did not expose a reasoning-effort setting. This is independence of proof exposure and execution, not a different-model replication. The statement packet itself is a substantial shared mathematical input.

The reconstruction below addresses A–F. All the proposed assertions are established with the qualifications explicitly present in the packet. In particular, no preservation of arbitrary flat modules by second-total source transitions is inserted; no first-total outer-exactness assertion is substituted for path exactness; and no levelwise contraction is promoted to a contraction in a total-module category. General background used without opening an external source comprises the elementary adjunction calculus, existence of injective resolutions in Grothendieck abelian categories, the usual localization definition of a derived category, and elementary simplicial chain homotopies. The needed adaptedness, sign, comma-category, and homology arguments are supplied below.

All modules are left modules over unital rings, including noncommutative rings. Flat means that tensoring with the module preserves exactness of right modules. A free module on an internal object is the internal free module, not an assumed external direct sum. All complexes are cohomological unless a chain degree is explicitly used. A homological degree r is cohomological degree −r. The double-complex differential is

\[
 d_{\mathrm{tot}}=\partial+(-1)^r d_{\mathrm{int}}
 \quad\text{on bar degree }r,
\]

and the Hom differential is the one specified in the packet. The bounded-above condition is used whenever a double complex is totalized: for a fixed total degree, only finitely many pairs of internal and nonnegative bar degrees occur. No assertion about an unbounded totalization follows from these arguments.

## 1. Preliminary algebra used in A–C

### 1.1 Essential inverse image and module left adjoints

Let a be essential on sheaves of sets and suppose R→a⁻¹S is a ring map. The functor a* from S-modules to R-modules is inverse image followed by restriction and is exact. If a!⁽ˢᵉᵗ⁾ denotes the left adjoint on sets, then for every internal object T,

\[
 \operatorname{Hom}_R(R[T],a^*N)
 \simeq \operatorname{Hom}(T,a^{-1}UN)
 \simeq \operatorname{Hom}(a_!^{\mathrm{set}}T,UN)
 \simeq \operatorname{Hom}_S(S[a_!^{\mathrm{set}}T],N).
\]

Consequently a!R[T]=S[a!⁽ˢᵉᵗ⁾T]. Every module has its canonical reflexive free presentation, obtained from the free-module/underlying-object adjunction. Taking the corresponding coequalizer of the displayed representing free modules constructs a! on every module and proves its adjunction. Thus a! preserves coproducts and takes internal free modules to internal free modules. This construction neither says nor requires that it take every flat module to a flat module.

Internal free modules are flat. This follows internally from the usual finite-relation characterization of flatness, or from exactness of the dependent direct sum in the slice topos defining the free module. Coproducts of flat modules are flat. Kernels of epimorphisms between flat modules are flat. Hence, in an acyclic bounded-above complex of flat modules, all cycle modules are flat: start above the largest nonzero degree and descend through

\[
0\longrightarrow Z^m\longrightarrow C^m\longrightarrow Z^{m+1}\longrightarrow0.
\]

A right-exact functor which preserves every short exact sequence of flat modules therefore sends every acyclic bounded-above flat complex to an acyclic complex.

### 1.2 Enough induced objects and resolutions of complexes

For either total category let F⊣R be level induction and evaluation. At every level, the identity-arrow summand of FP supplies a map onto any prescribed module whenever P at that level maps onto it. Taking free modules on underlying objects gives an epimorphism from an induced free family onto every total module.

The total module categories used here are Grothendieck abelian categories: colimits are formed at the levels, the transition functors preserve the colimits needed to form the structure maps, filtered-colimit exactness is checked by exact conservative evaluation, and applying induction to sets of level generators gives a set of generators. Thus the injective resolutions used below are available.

The familiar descending resolution construction does not require those generators to be projective. For a bounded-above complex E, after choosing P in degrees above m, choose an epimorphism from a permitted induced object onto

\[
 E^m\times_{E^{m+1}} Z^{m+1}(P),
\]

where the two maps are d_E and the already constructed map to E. Use its two projections as P^m→E^m and d_P^m. Starting at the uppermost degree, this constructs a complex map P→E, and the same fiber-product epimorphisms say precisely that its cone is acyclic. This provides a bounded-above resolution with the permitted terms.

If an additive class is closed under finite sums, supplies such resolutions, and its acyclic bounded-above complexes remain acyclic after a functor H, then H on complexes of that class descends to an everywhere-defined total left derived functor on D⁻. Indeed, cones of quasi-isomorphisms within the class are again in the class. Replacing the middle complex of any roof by a class resolution gives the usual equivalence between the localized class of complexes and D⁻. This also proves independence from arbitrary choices of differentials and resolutions.

### 1.3 The two splitting observations

Write T=FR and let the augmented standard bar have B_r(E)=T^{r+1}E and faces d_a=T^aεT^{r−a}. After applying R this augmented bar has the extra degeneracy furnished by the unit of F⊣R. It is therefore contractible after R. Since R is exact and conservative, its augmentation is a resolution in the total category.

If E=FP, there is additionally a splitting already in the total category: the coaction ρ=Fη_P:E→TE. The extra degeneracy on B_r is T^{r+1}ρ, and with the stated face order a contracting homotopy is

\[
 h_r=(-1)^{r+1}T^{r+1}\rho\quad(r\geq0),\qquad h_{-1}=\rho.
\]

These identities remain true after any additive functor. If the terms of a complex are individually of the form FP, the chosen coactions need not commute with its differential. We use only the resulting exact augmented rows and the bounded-above double-complex argument, never a nonexistent differential-compatible splitting.

## 2. A — second-total adjoints without transition preservation of flatness

### 2.1 Ordinary adjoints and their transports

For a source arrow g:i→i′, the exact functor g* has the module left adjoint constructed in §1.1. The coherence isomorphism of right adjoints

\[
g^*u_{i'}^*\simeq u_i^*v(g)^*
\]

has the fully conjugate left-adjoint isomorphism

\[
u_{i'!}g_!\simeq v(g)_!u_{i!}.
\]

Associativity and unit coherence hold because taking conjugates is compatible with pasting; equivalently, both pasted left-adjoint maps transpose to the same pasted coherence of right adjoints.

For j∈J define the I/j diagram D_j(E) at (i,f) by f!u_i!E_i. Its map on g:(i,f)→(i′,f′), with f′v(g)=f, is

\[
 f_!u_{i!}E_i
 \simeq f'_!v(g)_!u_{i!}E_i
 \simeq f'_!u_{i'!}g_!E_i
 \longrightarrow f'_!u_{i'!}E_{i'}.
\]

Then

\[
(u_!E)_j=\mathop{\mathrm{colim}}_{I/j}D_j(E).
\]

For h:j→j′ its total structure map is induced by h! preserving colimits and the functor (i,f)↦(i,hf). Giving a morphism from this total module to K is, by these colimit adjunctions, exactly giving compatible E_i→u_i*K_{v(i)}. This proves u!⊣u* including the structure maps, not just the level formula.

The same argument with a discrete family of levels gives

\[
(FP)_j=\bigoplus_{g:i\to j}g_!P_i.
\]

If each P_i is a sum of internal free modules, all levels of FP are again sums of internal free modules. All levels of u!FP are likewise sums of free modules, since

\[
(u_!FP)_j\simeq\bigoplus_{i,\ f:v(i)\to j}f_!u_{i!}P_i.
\]

### 2.2 The expansion that removes the false transition-flatness requirement

Repeatedly using the coherent mates gives, for any E,

\[
 (u_!B_r(E))_j\simeq
 \bigoplus_{i_0\xrightarrow{g_1}\cdots\xrightarrow{g_r}i_r,
                 \ f:v(i_r)\to j}
 (f v(g_r)\cdots v(g_1))_!u_{i_0!}E_{i_0}.
 \tag{A.1}
\]

The crucial point is the single composite on the right. Hypothesis H applies to that composite directly. We never first apply g! to a flat exact sequence and then assume that it remains flat or exact.

Let P be an acyclic bounded-above complex whose terms belong to the class C of induced free families. Its level complexes are acyclic and flat. By §1.1 their cycles are flat, so H and (A.1) imply that u!B_r(P) is acyclic for every r. Exactness of coproducts and bounded-above totalization give

\[
\operatorname{Tot}u_!B_\bullet(P)\simeq0.
\]

On the other hand, for each internal degree m the augmentation u!B•(P^m)→u!P^m is split by §1.3. Taking the other filtration gives a quasi-isomorphism

\[
\operatorname{Tot}u_!B_\bullet(P)\longrightarrow u_!P.
\]

Thus u!P is acyclic. Section 1.2 now proves every claim in A.2: every bounded-above E has a C resolution, u! of any such resolution computes Lu!E, and no condition on the chosen differential beyond being a differential is imposed.

### 2.3 The bar formula for levelwise-flat inputs

For a bounded-above levelwise-flat complex E choose a C resolution P→E. Its cone is bounded above and levelwise flat. Formula (A.1) and H therefore imply

\[
\operatorname{Tot}u_!B_\bullet(P)
 \xrightarrow{\sim}\operatorname{Tot}u_!B_\bullet(E).
\]

The augmentation for P identifies the left side with u!P=Lu!E. This proves the asserted bar formula. It would be incorrect to justify this by declaring the objects B_r(E) flat: the forbidden transition-flatness assumption would reappear at exactly that point.

If H holds for every short exact sequence, the same argument applies to the cone of P→E without a flatness restriction on E. This proves the stronger version with its stronger hypothesis.

When v=id_I the comma category I/i has the terminal object (i,id). Consequently u! is levelwise u_i! as an ordinary functor. A C resolution P→E has free, hence flat, levels P_i. Hypothesis H with f=id ensures that u_i! is derived by flat resolutions, using §1.1. Therefore, for arbitrary E∈D⁻,

\[
(Lu_!E)_i\simeq Lu_{i!}(E_i).
\]

The input E itself need not have flat terms.

### 2.4 Actual derived-Hom objects

The ordinary complex adjunction, the adapted resolutions above, and exactness of u* give the derived adjunction Lu!⊣u*. One can see its unit explicitly on P→E as the roof

\[
E\xleftarrow{\sim}P\longrightarrow u^*u_!P,
\]

and its counit by resolving u*K and composing u!P→u!u*K→K. The ordinary triangle identities descend to the localized categories; refinement by the resolutions of §1.2 makes these constructions independent of choices.

Initially this is the adjunction between the two D⁻ categories. It also computes the Hom groups with the possibly unbounded-above K in the assertion. Choose N with E∈D^{≤N}; the construction gives Lu!E∈D^{≤N}. By the standard truncation triangle and t-structure orthogonality, maps from either of these objects to K[n] depend only on τ_{≤N}(K[n]). Exactness of u* makes it commute with this truncation. The truncated target is in D⁻, where the adjunction has already been established. This proves the Hom-group adjunction for every shift of K without silently placing K∈D⁻.

Here is also a chain-level construction of the stronger assertion about RHom. Choose P→E as above, a bounded-below injective resolution K→I in B, and a bounded-below injective resolution u*I→J in A. There is a chain map

\[
\operatorname{Hom}^{\bullet}_B(u_!P,I)
 \xrightarrow{\cong}
\operatorname{Hom}^{\bullet}_A(P,u^*I)
 \longrightarrow
\operatorname{Hom}^{\bullet}_A(P,J).
 \tag{A.2}
\]

The first map is the degreewise ordinary adjunction and commutes with the full Hom differential, including its sign. The two outside complexes represent respectively RHom_B(Lu!E,K) and RHom_A(E,u*K). On H^n the map (A.2) is the derived adjunction for K[n], hence an isomorphism for every integer n. Thus (A.2) is a quasi-isomorphism of actual complexes of abelian groups. Its construction is canonical in D(Ab), since replacements and the unit/counit construction agree there. In particular,

\[
\mathrm{RHom}_B(Lu_!E,K)\simeq
\mathrm{RHom}_A(E,u^*K)
\quad\text{in }D(\mathbf{Ab}).
\]

No assertion that u* preserves injective objects was used. Such an assertion would generally be false here. The bounded-above/bounded-below assumptions also make the relevant Hom totalizations harmless.

### 2.5 Category colimits and the face-order sign

A string in (A.1) corresponds to the I/j chain

\[
(i_0,fv(g_r)\cdots v(g_1))\longrightarrow\cdots
 \longrightarrow(i_r,f).
\]

The coefficient is at its source. In this indexing the comonad face d_a is the usual category-bar face d_{r−a}. Thus

\[
\partial_{\mathrm{com},r}=(-1)^r\partial_{\mathrm{cat},r}.
\]

Multiplication in bar degree r by

\[
\lambda_r=(-1)^{r(r+1)/2}
\tag{A.3}
\]

is the chain isomorphism from the comonad convention to the usual source-indexed category bar. Indeed λ_r=(−1)^rλ_{r−1}. It also commutes with the internal part (−1)^r d_int. The degree-zero augmentation has no extra sign.

For diagrams in a Grothendieck module category, the ordinary category bar computes L colim on bounded-above complexes. A direct proof uses induction from the discrete objects of the indexing category: induction is exact, colimit of an induced family is its coproduct, and the same split-bar adaptedness argument applies to arbitrary differentials. Therefore

\[
(Lu_!E)_j\simeq L\mathop{\mathrm{colim}}_{I/j}D_j(E)
\]

for bounded-above levelwise-flat E, with (A.3) understood. Nothing in this finite-diagonal argument establishes an unbounded statement.

### 2.6 Ancillary examples and their actual total adjoints

**The C₂ example.** For BC₂→Set, inverse image gives the trivial action and the module left adjoint is coinvariants. The sign lattice has coinvariants Z/2, although its underlying Z-module is flat. In

\[
0\longrightarrow\mathbf Z_{\mathrm{sign}}
 \xrightarrow{1\mapsto1-s}\mathbf Z[C_2]
 \xrightarrow{\mathrm{augmentation}}\mathbf Z_{\mathrm{triv}}
 \longrightarrow0,
\]

all three terms are flat, but the first map becomes Z/2→Z, namely zero. Thus preservation of flat objects and exactness on flat short exact sequences both fail.

Index these two topoi by a→b. For the same fibred target with Q in place of Z, u_a! and u_b! are levelwise rationalization. The only nontrivial composite required by H is rationalization followed by C₂-coinvariants, which is exact because averaging by (1+s)/2 splits invariants and coinvariants over Q. Here v=id, so the actual total u! is levelwise Q⊗_Z−, and is exact. For the punctual Q target, u_a! is rationalized coinvariants and u_b! is rationalization, again exact. The source index has terminal b, so the actual total adjoint is

\[
u_!E=\mathbf Q\otimes_{\mathbf Z}E_b.
\]

It is not an extra direct sum of contributions from a and b. Both variants satisfy L and H while the original source transition fails the proposed condition F.

**The constant-Z diagram example.** In C₀ the object t is terminal; in C₁ the object 1 is terminal. Hence both structural module left adjoints are evaluation at those objects and are exact. The left Kan extension along q, evaluated at 0, takes coinvariants for the Z-action at a. The diagrams supported at a give

\[
0\to\mathbf Ze_1\to\mathbf Z e_1\oplus\mathbf Z e_2\to\mathbf Ze_2\to0,
\qquad z(e_1)=e_1,\quad z(e_2)=e_1+e_2.
\]

All values are flat. In coinvariants e₁ becomes zero in the middle module, so the left map is no longer injective. Nevertheless the two-level second-total adjoint to the punctual target is evaluation at object 1 of the last level. It is nonzero and exact. This is a constant-ring example, not a rationalization example.

**The circle.** The locally connected structural morphism Sh(S¹)→Set is essential. For a local system associated with a Z-module and its monodromy, its module left adjoint is coinvariants: maps to a constant module are exactly monodromy-invariant module maps. The same unipotent rank-two extension therefore gives a short exact sequence of flat local systems whose left-adjoint image is not exact. This uses only that particular rank-two local system. It does not assert global freeness of the sheaf module or a uniform nilpotence property for arbitrary local systems.

## 3. B — the first-total obstruction and its repairs

### 3.1 Orientation and the outer formula

Here the transition ring map is g⁻¹A_i′→A_i, and g* is extension of scalars after inverse image. A structure map is g*E_i′→E_i. The exactness and conservativity of evaluation do not imply exactness of g* or of level induction. Direct adjunction gives

\[
(E_!P)_j=\bigoplus_{g:j\to i}g^*P_i,
\qquad
(u_!E_!P)_j=
\bigoplus_{i,\ f:j\to v(i)}f^*u_{i!}P_i.
\]

In particular the direction of f is the reverse of the second-total formula.

### 3.2 The explicit category and its projectives

Write a first-total module as (V,W,Z;α,β) in the notation of the packet. Put

\[
P=(A,k,k;1,1),\quad
Q_W=(0,k,0),\quad Q_Z=(0,0,k),\quad Q=Q_W\oplus Q_Z.
\]

These are projective: Hom(P,−) is the underlying additive group of the A-module V, and Hom(Q_W,−), Hom(Q_Z,−) are the corresponding underlying k-vector spaces. The adjunction with N↦(N,N,N;1,1) gives

\[
u_!(V,W,Z)=\operatorname{coker}\bigl(k\otimes_A V
 \xrightarrow{(\alpha,-\beta)} W\oplus Z\bigr).
\]

Identify u!P with k by [w,z]↦w+z, and u!Q with k² in its W,Z order.

There is an exact projective resolution, in cohomological degrees −2,−1,0,

\[
0\longrightarrow Q\xrightarrow{d_2}P\oplus Q
 \xrightarrow{d_1}P\longrightarrow M\longrightarrow0.
 \tag{B.1}
\]

The last map is q:A→k on V and zero on W,Z. For d₁ the V map is multiplication by t; on either branch the P summand maps by zero and the relevant Q summand maps by the identity. The map d₂ inserts the two branches of Q into the two branches of the P summand of P⊕Q, and is zero into its Q summand. These are morphisms of the tuple category because k⊗_A(t:A→A)=0. Their composite is zero. The kernel of P→M has V=tA, both branch spaces k, and both structure maps zero. The stated d₁ maps onto it, and its kernel is exactly the copy of Q specified by d₂. This checks exactness, not merely the ranks after applying u!.

Applying u! gives the complex

\[
k^2\xrightarrow{(a,b)\mapsto(a+b,0,0)}
k\oplus k^2\xrightarrow{(c,w,z)\mapsto w+z}k.
\tag{B.2}
\]

It has H⁻²=k represented by (1,−1), H⁻¹=k represented by (0,−1,1), and no other cohomology. More specifically, define the chain map

\[
\pi:(B.2)\longrightarrow k[2]\oplus k[1]
\]

by π⁻²(a,b)=a, π⁻¹(c,w,z)=z, and π⁰=0. Its inverse on cohomology is represented by the two cycles just written, so π is a quasi-isomorphism. These formulas work in characteristic two as well; the signs then coincide in the field.

There is even an explicit deformation retraction onto these cycles. Let i send the degree −2 generator to (1,−1) and the degree −1 generator to (0,−1,1). Then πi=id. The degree −1 homotopy h on (B.2) is h⁰(q)=(0,q,0), h⁻¹(c,w,z)=(0,c), and zero in the remaining degrees. Direct substitution gives dh+hd=id−iπ. Thus the selected splitting is a chain-homotopy splitting, not just a choice of bases for cohomology.

### 3.3 The standard bar and the actual comparison

The normalized standard induced bar of M has just

\[
B_1=Q_Z\xrightarrow{\iota}B_0=(k,0,k;0,1)
\longrightarrow M,
\]

where ι is the identity on Z. For the comonad convention d₀−d₁ the nonidentity-arrow summand has d₀=ι and d₁=0, so this sign is positive. Applying u! gives k in degree −1 and zero in degree zero.

A chain comparison from (B.1) to this bar is explicit. In degree zero use

\[
P\longrightarrow(k,0,k;0,1),\qquad(q,0,1)
\]

on V,W,Z. In degree −1 use P⊕Q→Q_Z which is the identity on the Q_Z summand and zero on all other summands; in degree −2 use zero. The degree −1 chain identity holds because both composites are the identity on the Q_Z branch and zero elsewhere; the degree −2 identity holds because d₂ lands in the branches of P. These maps commute with augmentation to M.

After u!, the comparison (B.2)→k[1] is z on degree −1 and zero in the other degrees. With the quasi-isomorphism π above it is exactly

\[
k[2]\oplus k[1]\longrightarrow k[1],\qquad (x,y)\longmapsto y.
\]

The coefficient of the surviving k[1] is +1 because its chosen representative is (0,−1,1). This proves the requested chain comparison and its sign.

The defective first-total mate is also visible. At level b the left adjoint u_b! is evaluation at W; at level a it is the identity. Thus

\[
u_{a!}g^*(V,W,\alpha)=k\otimes_A V
 \longrightarrow u_{b!}(V,W,\alpha)=W
\]

is α. On (k,0,0) it is k→0 and is not invertible. The outer functors are nonetheless exact on all modules: u_a!=id and u_b!=evaluation at W. Hence the counterexample has the precise stronger outer exactness specified in the packet.

### 3.4 The path-exactness repair

The r-th bar term after applying u! expands in first-total order into summands

\[
f^*u_{i_0!}g_1^*\cdots g_r^*E_{i_r},
\quad i_0\to\cdots\to i_r,\quad f:j\to v(i_0).
\tag{B.3}
\]

Suppose every displayed composite, including r=0, is exact on all modules. For any acyclic bounded-above complex E, (B.3) is acyclic in each bar degree. For a complex whose terms are induced families, §1.3 gives exact augmented rows after u!, regardless of its differential. The double-complex argument therefore shows that the class of all induced families is u!-adapted. It has enough epimorphisms and supplies bounded-above resolutions. Since every term of the ordinary standard bar belongs to this class, that bar computes Lu! for every bounded-above input. This proves the sufficient repair with its quantifiers intact.

Finally suppose all source and target topoi are punctual, but allow arbitrary I and J. Write the ring of target level j as B_j. Extension-of-scalars associativity gives

\[
f^*u_{i_0!}g_1^*\cdots g_r^*(-)
 \simeq B_j\otimes_{A_{i_r}}(-).
\]

This is exactly the outer functor associated with i_r and the target arrow

\[
j\xrightarrow f v(i_0)\longrightarrow\cdots\longrightarrow v(i_r).
\]

Exactness of all outer functors therefore implies the full path condition. The proof does not collapse J to a point and does not require commutative rings.

## 4. C — one-sided pseudo-categories and the nerve obstruction

### 4.1 What the first axiom actually supplies

The right base-change isomorphism on sheaves of sets is also an isomorphism on modules with the cartesian identified rings: direct image and ordinary inverse image have the stated underlying sheaf maps. Taking the conjugate between the *whole adjunctions* gives

\[
e_{n,n+1!}\,d_{n+1}^*\xrightarrow{\sim}s^*v_{n!}.
\tag{C.1}
\]

This is the precise use of the first axiom. It is not an assertion that arbitrary partial mates preserve isomorphisms.

Put \(\mathcal T=t_!s^*\) on modules of X₀. Iterating (C.1) gives canonical isomorphisms

\[
\mathcal T^rL\simeq v_{r!}v_0^*L\quad(r\geq1).
\tag{C.2}
\]

Indeed, to pass from r to r+1 substitute (C.1) into
\(t_!s^*v_{r!}v_0^*L\); the resulting composite is
\(t_!e_{r,r+1!}d_{r+1}^*v_0^*L=v_{r+1!}v_0^*L\).
The units and counits used in this calculation are the canonical ones, so the identifications respect pasting. In particular, internal vertex deletions correspond to the corresponding compositions in iterated \(\mathcal T\), and repetitions correspond to the unit maps. This can also be checked by transposing each composite: the resulting maps of inverse images are the identical simplicial operator, with the same unit or counit.

The degeneracy X₀→X₁ gives a unit e:id→\(\mathcal T\). More explicitly, apply t! to the map s₀!L→s*L adjoint to the identity s₀*s*L=L. Under (C.2) for r=2 the counit for the long edge e₀₂ gives

\[
\mu:\mathcal T^2L\simeq v_{2!}v_0^*L
 \longrightarrow t_!s^*L=\mathcal TL.
\]

The two products \(\mathcal T^3\to\mathcal T\) are the same long-edge counit on X₃, by the simplicial face identities and (C.2). The unit laws are the degeneracy identities. Thus \(\mathcal T\) is a monad, using only the first axiom in the required dimensions.

An action b:s*M→t*M transposes to [external-host-path] TM\to M\). Under (C.2) its algebra associativity condition is exactly

\[
e_{12}^*b\,e_{01}^*b=e_{02}^*b,
\]

and its unit condition is exactly s₀*b=id. Hence equivariant modules are the algebras of this monad, with no second pseudo-category axiom used. The free algebra on L is M=\(\mathcal TL\) with algebra structure μ_L. Its action b is characterized by

\[
e_{12}^*b\,e_{01}^*\eta=e_{02}^*\eta,
\tag{C.3}
\]

where η:s*L→t*M is the ordinary adjunction unit. The characterization is unique because (C.1) for n=1 identifies
\(e_{12!}e_{01}^*s^*L\) with s*M; the map e₀₁*η is its universal adjunction map. This also proves the characterization directly rather than just identifying the dimensions of the relevant objects.

For an equivariant (N,a_N), a map L→N gives the equivariant map
\(\mathcal TL\xrightarrow{\mathcal T\phi}\mathcal TN\xrightarrow{a_N}N\).
Its inverse is restriction along the monad unit L→\(\mathcal TL\). This proves the induction/forgetful adjunction in C.1.

### 4.2 The maps ψ and all their left-mate compatibilities

Let A_n=d₀,n!r_{n+1}*L as in the packet. Its map
\(\psi_n:A_n\to r_n^*M\) is the transpose under d₀,n!⊣d₀,n* of

\[
e_{01}^*\eta:r_{n+1}^*L\longrightarrow
d_{0,n}^*r_n^*M.
\tag{C.4}
\]

In particular A₀=M and ψ₀=id. A second useful special case is

\[
\psi_1:e_{12!}v_0^*L\xrightarrow{\sim}s^*t_!s^*L,
\tag{C.5}
\]

which is already (C.1) for n=1. Thus the first axiom forces ψ₁ to be invertible, even though it need not force ψ_n to be invertible for n≥2.

For β:[m]→[i], the square of d₀ with β and \(\widehat\beta\) gives the left mate
\(b'_\beta:A_i\to X(\beta)^*A_m\).
Explicitly, pull back along X(\(\widehat\beta\)) the unit
\(r_{m+1}^*L\to d_{0,m}^*d_{0,m!}r_{m+1}^*L\), and transpose along d₀,i. This specifies the map, including its direction.

Transpose the proposed compatibility along d₀,i. Its left side becomes the map e₀,β(0)+1*η. Its right side becomes

\[
e_{1,\beta(0)+1}^*b\,e_{01}^*\eta.
\]

These agree by pulling (C.3) back along the order-preserving map selecting vertices 0,1,β(0)+1. When β(0)=0 the last two vertices repeat; the equality is then the unit law. This proves, for every β including all degeneracies,

\[
X(\beta)^*\psi_m\,b'_\beta
=e_{0,\beta(0)}^*b\,\psi_i.
\tag{C.6}
\]

For the second-total adjoint q′ has the identity index functor. Therefore q′ᵒ!πᵒ*L has levels A_n. Equation (C.6) is exactly the statement that ψ gives a morphism to the second nerve. It does not say that this morphism is invertible.

### 4.3 The first-total colimit without the second axiom

Write an arrow α→β in J_n=(Δ/[n])ᵒᵖ as an order map γ:[m]→[i] with β=αγ. Then inf(α)=α(0)≤β(0)=inf(β), and G's map is X(α)*b′_γ. Equation (C.6) proves naturality of

\[
\theta_\alpha=X(\alpha)^*\psi_i:
G_{n,L}(\alpha)\longrightarrow F_{n,L}(\alpha(0)).
\]

The coequalizer presentation of the standard induced resolution, followed by the first-total outer formula, identifies (q′!π*L)_n with colim G. Here one uses that π*L is cartesian, so each iterated source inverse image of its coefficient is canonically r*L. This is why the diagram really is G, with the left-mate transports above; one cannot replace those transports by invertible base-change maps.

There is an elementary direct proof that colim G=F(n). Every object α has an arrow to its first vertex α(0), and its G-map is θ_α, since ψ₀=id. Consequently any cocone c:G→N must have

\[
c_\alpha=h_{\alpha(0)}\theta_\alpha,
\]

where h_j:F(j)→N is its map at the vertex j. For each j≤k, consider the edge α:[1]→[n] selecting j,k. Its maps to its two vertices are θ_α and F(j→k)θ_α. By (C.5), θ_α is an isomorphism. The cocone relation on this edge is therefore precisely

\[
h_j=h_kF(j\to k).
\]

Conversely a family satisfying these relations gives a cocone on all of G by the displayed formula and naturality of θ. Thus cocones on G and cocones on F are canonically the same. Since n is terminal in [n], their common colimit is F(n)=v_n*M. The canonical augmentation on G_α is

\[
G_\alpha\xrightarrow{\theta_\alpha}F(\alpha(0))
\xrightarrow{F(\alpha(0)\to n)}F(n).
\tag{C.7}
\]

The same conclusion for colim(F∘inf) is immediate by the same vertex argument, or by the suffix section j↦([n−j]→[n]) of inf and its natural transformation to the identity. This proves q′!π*L≅ner(M), with the actual coefficient diagram retained. It does not prove G≅F∘inf.

### 4.4 Derived first-total induction and arbitrary differentials

All source and target transition inverse images here are exact and preserve flat modules. If every d₀,i! is exact on flat short exact sequences, every path composite in the analogue of (B.3) is exact on such sequences: the inner inverse images preserve both exactness and flatness, d₀,i! preserves the specified short exact sequence, and the outer inverse image is exact. Induced free families give enough resolutions and are levelwise flat. For an acyclic bounded-above complex of such induced families, its level cycles are flat, and the path expansion sends each bar degree to an acyclic complex. The augmented rows on an induced term split after q′! by §1.3. Hence the same double-complex proof proves adaptedness for *arbitrary differentials* between induced terms. It establishes Lq′! on D⁻.

For flat L, π*L is levelwise flat. Its first-total standard bar therefore computes Lq′!π*L. The cartesian identities for π*L turn its level-n expansion into the source-indexed category bar

\[
C_r(J_n,G_{n,L})=
\bigoplus_{\alpha_0\to\cdots\to\alpha_r}G_{n,L}(\alpha_0).
\]

Here d₀ applies the coefficient map and deletes α₀; the other faces delete the indicated object, composing neighboring arrows when necessary. In the first-total indexing the comonad face order agrees with this source-indexed order, so no analogue of the sign (A.3) is required. Its augmentation is exactly (C.7), by the ordinary colimit identification.

### 4.5 Restricted base change and an explicit levelwise contraction

The canonical second-total comparison has level maps ψ_n. Since evaluation is conservative, it is an isomorphism if and only if every ψ_n is an isomorphism. This is exactly BC_L. The uniform assertion is therefore exactly BC_L for every module L. Full second base change gives the isomorphism

\[
d_{0,n!}e_{01}^*Q\xrightarrow{\sim}r_n^*t_!Q
\]

for arbitrary Q on X₁, whose specialization Q=s*L is ψ_n. Full two-sidedness thus implies the restricted condition, with a strictly larger class of test coefficients.

For completeness, an explicit contraction of the augmented bar with coefficients D=F∘inf is as follows. Let S:J_n→J_n append the final vertex n to a simplex:

\[
S(\alpha:[i]\to[n])=(\alpha(0),\ldots,\alpha(i),n).
\]

On an arrow represented by γ, extend γ by sending the new last vertex to the new last vertex. There are natural transformations p:S→id (delete the appended vertex) and q:S→c_n (select that vertex). We have DS=D, Dp=id, and Dq is F(α(0)→n).

For a natural transformation τ:U→V, the standard prism operator is explicitly the sum

\[
H_\tau[\alpha_0\to\cdots\to\alpha_r]
=\sum_{k=0}^r(-1)^k
[U\alpha_0\to\cdots\to U\alpha_k
\to V\alpha_k\to\cdots\to V\alpha_r],
\tag{C.8}
\]

with the source coefficient transported by the specified coefficient map. Cancellation of the two copies of every interior face gives
\(\partial H_\tau+H_\tau\partial=C(V)-C(U)\).
Let P be the chain map to the bar of the one-object category with coefficient F(n), using F(α(0)→n), and let J include that one-object bar at the vertex n. Thus

\[
\partial(H_p-H_q)+(H_p-H_q)\partial=\mathrm{id}-JP.
\]

The augmented one-object bar has a contraction k given in degree r≥−1 by appending its only object and multiplying by (−1)^{r+1}; at r=−1 this is the inclusion of its coefficient in degree zero. Directly, its differential alternates between id and 0, and ∂k+k∂=id. Therefore

\[
h=H_p-H_q+JkP
\tag{C.9}
\]

contracts the *unnormalized augmented* bar C•(J_n,F∘inf)→F(n). This is a formula on the actual bar, not merely a statement after normalization or passage to homology.

Under BC_L, θ is a degreewise isomorphism of coefficient diagrams, so θ⁻¹hθ gives the requested contraction for G. Together with §4.4, for flat L it proves the derived first-total identity under that section's exactness hypotheses. The construction is levelwise; S and its prism operators depend on n. No global contraction in the category of total modules is asserted.

### 4.6 The exact cone criterion without restricted base change

Let f=C(θ):C(J_n,G)→C(J_n,F∘inf). Its homological cone has

\[
T_r=C_r(J_n,F\circ\inf)\oplus C_{r-1}(J_n,G),
\quad
\partial_T(y,x)=(\partial y+f x,-\partial x),
\]

so the requested minus sign is retained. By (C.9), the target bar is chain-homotopy equivalent to F(n) via its augmentation. The cone of f is consequently homotopy equivalent to the cone of the first-total augmentation C(J_n,G)→F(n). A map of complexes is a chain-homotopy equivalence exactly when its cone is contractible; this follows directly by writing a contraction in block form, or by the elementary cone triangle in the homotopy category. Therefore the levelwise augmentation is a chain-homotopy equivalence exactly when every T_{n,L} is contractible.

A map of complexes is a quasi-isomorphism exactly when its cone is acyclic. Under §4.4's hypotheses the source bar is the derived image, so the derived comparison is an isomorphism exactly when every T_{n,L} is acyclic. The latter condition is weaker than contractibility in a general module category. Neither implication produces a total-category homotopy from unrelated levelwise choices.

## 5. D — an obstruction in every prescribed degree

### 5.1 All-degree topos and exactness checks

The quotient K=Δ[d+1]/sk_{d−1}Δ[d+1] is a pointed simplicial set: restriction preserves nondecreasing maps, and a restriction whose image has at most d values is sent to the basepoint. The identity and composition laws follow because once an image has at most d values, every further restriction does too. Applying a pointed map to the star category with arrows a→* gives a functor, including when an arrow is collapsed to an identity. Hence the C_n form simplicial categories in every degree.

For any pointed-set map φ between such star categories, left Kan extension of a module E has the completely explicit formula

\[
(\operatorname{Lan}_\varphi E)(b)=
\begin{cases}
\displaystyle\bigoplus_{[external-host-path] *,\\
E(*),&b=*.
\end{cases}
\tag{D.1}
\]

For a nonbasepoint b the relevant comma category is the discrete fiber. For *=b it is the whole source star category and has terminal object *. The structure arrow to * is the sum of the original E(a)→E(*) maps. Formula (D.1) proves exactness and preservation of flat modules pointwise. Precomposition has both Kan adjoints, so all transitions are essential and goodness holds.

Since d≥2, C₀ and C₁ each have only *. Thus X₀=X₁=Set and s=t=id. For the first pseudo-category square, the right Kan extension of a constant diagram along d_{n+1}:C_{n+1}→C_n is constant: at c∈C_n its comma category (c↓d_{n+1}) contains the terminal object (*,c→*). It is nonempty and connected, so the limit of the constant set S is S. This is exactly the canonical first right base-change map, and proves the first axiom for every n.

Every vertex inverse image is the constant-diagram functor. Its module left adjoint is evaluation at the terminal *, which is exact. A right adjoint to an exact functor preserves injectives, so all vertex inverse images preserve injectives. This establishes the stated condition I in all degrees.

These transitions cannot all be localization morphisms. Already the vertex morphism Set^{C_d}→Set has a non-Boolean source: the subterminal diagram supported only at * has no complement when a nonbasepoint leaf exists. Every slice Set/S is Boolean. Thus this vertex transition is not a localization. Failure of two-sidedness will also follow directly from ψ_d below.

### 5.2 The coefficients and ψ

All vertex pullbacks of L are constant diagrams. Applying (D.1) to d₀ gives

\[
A_n(*)=L,\qquad
A_n(\varphi)=\bigoplus_{a=0}^{\varphi(0)}L
\quad(\varphi\neq *).
\tag{D.2}
\]

Indeed the preimages of φ are exactly its extensions (a,φ(0),…,φ(n)), with 0≤a≤φ(0). The map ψ is the fold, as is the diagram's structure arrow to *. A simplicial restriction which stays nonbasepoint preserves the extension label a; a restriction becoming * folds all labels. These statements follow directly from the units describing the left mates: prepend a and then apply the operator which fixes that prepended vertex.

Induction and both nerves of L are constant, since s=t=id and the only action is the identity. At x=(1,2,…,d+1) in degree d, (D.2) is L²→L. Taking L=Z gives the specified noninvertible fold, so full two-sidedness fails.

### 5.3 The all-degree homology argument

Evaluate the first-total category bar at an object of C_d. At * its coefficient diagram is constant L. At a nonbasepoint degree-d simplex y, a map α:[i]→[d] gives yα nonbasepoint if and only if α is surjective. The nonbasepoint y are the d+2 strictly increasing d-simplices obtained by omitting one vertex of [d+1]. Except for x, all have y(0)=0, so their coefficient diagrams are again constant L. For x the coefficient is

\[
G_x(\alpha)=
\begin{cases}L\oplus L,&\alpha\text{ surjective},\\L,&\alpha\text{ not surjective},\end{cases}
\]

with label-preserving maps between surjections and a fold when the target is nonsurjective. There is a natural splitting

\[
G_x\simeq\underline L\oplus H,
\]

where the first summand is label 0 and H is generated by label 1 minus label 0. Thus H(α)=L on surjections and 0 otherwise. Nonsurjective objects form a cosieve J_∂ in J_d: an image cannot grow under restriction. Consequently

\[
C_\bullet(J_d,H)=C_\bullet(NJ_d,NJ_\partial;L).
\tag{D.3}
\]

This is an identity of chain complexes: a surviving relative chain has surjective first object, and if its next object is nonsurjective the first face vanishes, exactly as in the coefficient bar.

Here is an all-degree reduction of the pair in (D.3), rather than a finite check. The support functor sends α to its nonempty image subset of [d]. Its section sends a subset to its increasing nondegenerate simplex. The canonical factorization of α through its image gives a natural transformation from section∘support to the identity in the opposite simplex category. Both functors and the transformation preserve the nonsurjective subcategory. Hence this is a homotopy equivalence of pairs with the opposite face posets

\[
(\mathcal P_{\neq\varnothing}([d]),\mathcal P_{\neq\varnothing,\neq[d]}([d]))^{\mathrm{op}}.
\]

The full face-poset nerve is a cone on the proper-face-poset nerve, and the latter is the barycentric subdivision of ∂Δ[d], a (d−1)-sphere. Thus the pair has integral homology Z in degree d and zero in every other degree. The argument is valid for every d≥2. Since the complexes are free abelian and this homology is free, tensoring gives the same assertion with coefficients in any field k, and indeed with any abelian coefficient group in this particular relative calculation.

The constant summand contributes L in degree zero because J_d has initial object id_[d] and its nerve is contractible. The map from the coefficient at x to the coefficient at * is the fold; it is zero on H. We conclude, over Z or a field k, that the derived first-total image at level d has H⁰ the constant coefficient module, H⁻ᵈ supported only at x with that coefficient and zero arrow to *, and no other cohomology. The augmented complex therefore has nonzero homology and cannot be contractible. The already proved preservation of injectives by vertices does not remove this obstruction.

### 5.4 The d=2 finite model and independent exact certificate

The set of coefficient labels at x is the simplicial set made from two copies of Δ[2] by identifying their entire boundaries. Its simplex category, after deleting degeneracies using the same image factorization as above, is the face poset with vertices v₀,v₁,v₂, edges e₀₁,e₀₂,e₁₂, and two distinct maximal triangles τ₊,τ₋. In the opposite poset there are 8 vertices, 18 strict chains of length one, and 12 strict chains of length two. There are no longer strict chains: their dimensions strictly descend from triangle to edge to vertex.

Use the usual alternating deletion differential on these descending chains. For either triangle define

\[
z(\tau)=\sum_{\sigma\in S_3}\operatorname{sgn}(\sigma)
[\tau>e_{\sigma(0)\sigma(1)}>v_{\sigma(0)}],
\]

where an edge is written in increasing order in its name. Then

\[
z=z(\tau_+)-z(\tau_-)
\tag{D.4}
\]

is a cycle: faces retaining τ cancel in pairs within each triangle, and the common boundary terms cancel between triangles. Its coefficients include ±1, so it is primitive. The all-degree relative argument proves that it generates H₂=Z; connectedness gives H₀=Z and H₁=0.

An additional exact calculation was authored and run by this worker, not obtained from an old certificate. The accompanying Python program constructs the two integer boundary matrices, checks their product is zero, constructs (D.4), checks its boundary and coefficient gcd, and computes their Smith forms over Z. Its output is:

- chain counts: 8, 18, 12, 0;
- seven nonzero Smith invariants of ∂₁, all equal to 1;
- eleven nonzero Smith invariants of ∂₂, all equal to 1;
- primitive kernel generator (D.4), with zero boundary;
- H₀=Z, H₁=0, H₂=Z, and no higher homology.

The matrix serialization SHA256 is `d9213f423c52b941666b4f659047b918e4268ce16da92dfb7317e1af6fef1315`.
The Smith data show in particular that no integral torsion is hidden by a rational rank computation: im∂₂ is saturated in C₁, and ker∂₁/im∂₂ has rank zero. This certificate is an independent finite check of §5.4 only. It does not replace §5.3 or any all-degree axiom verification.

## 6. E — uniform restricted base change is strictly weaker

### 6.1 The attachments and the all-degree simplicial preorder

Use the nerve convention s₁a=(a,1), s₀a=(1,a). The boundary of x is the constant basepoint boundary. The faces (x,x,*,*) of y satisfy every simplicial boundary identity because every face of x is *. For z, the faces are (x,s₁a,s₁a,s₁a). The faces of s₁a are (1,a,a). For the boundary identities involving d₀x one obtains 1=1; the remaining identities are a=a. Thus these data are actual simplicial cell attachments, not inconsistent lists of faces.

The faces of (a,1,1) in the monoid nerve are

\[
(1,1),\ (a,1),\ (a,1),\ (a,1),
\]

exactly the images of the faces of z. The proposed images of x and y are likewise compatible with their faces. Consequently ℓ exists as a simplicial map. Multiplication in M is monotone for a<1, so all face and degeneracy maps of B preserve its coordinatewise order. The generators k≤ℓ(k) are stable under every simplicial restriction, and the other generators are explicitly indexed by every α. Their further restrictions are therefore again generators. This proves that the C_n form simplicial preorders in all degrees. Each is small, and precomposition between their diagram topoi has both Kan adjoints, giving goodness.

It is useful to record a complete description of the nonbase generators. Write x_σ for a degeneracy of x indexed by a surjection σ:[n]↠[2], and y_τ,z_τ for degeneracies of y,z indexed by τ:[n]↠[3]. These, together with B_n, are all objects. Put

\[
b_\sigma=(a,1)\sigma\in B_n,
\qquad c_\tau=(a,1,1)\tau\in B_n.
\]

Beyond the base order and arrows to the all-1 object *, the order is generated by

\[
b_\sigma\le x_\sigma,\qquad
z_\tau\le c_\tau,\qquad
z_\tau\le x_{s_0\tau},\qquad
z_\tau\le y_\tau.
\tag{E.1}
\]

The assertion that the listed simplex types are exhaustive follows directly from the attachments: the new n-simplices contributed by an attached m-cell are exactly the surjections [n]↠[m], since every nonsurjective map lies in its boundary. The boundary inclusion is a monomorphism, so attaching a cell does not identify previously existing simplices. Thus the cell type and its surjective index word are unique.

To verify completeness of this list, an operator into [3] is either surjective, has three-element image, or factors through an edge. A surjection gives the original z relations. The face omitting 0 gives the identity relation on x; the face omitting 1 gives (s₁a)σ≤x_σ, namely b_σ≤x_σ; the other two faces give only base relations. Operators factoring through edges give a≤1 or an identity. Degenerating these cases gives (E.1) in every degree. No classification restricted to a finite range is being assumed.

The map ℓ is monotone: this is immediate on the base order and on k≤ℓ(k), and the additional relations have ℓ(zα)≤ℓ((s₀x)α), ℓ(zα)≤ℓ(yα), because (a,1,1)≤(1,1,1) and order is simplicial. Thus

\[
k\le b\text{ for }b\in B_n
\quad\Longleftrightarrow\quad
\ell(k)\le b.
\tag{E.2}
\]

In other words ℓ:C_n→B_n is left adjoint to the inclusion. In particular the base subpreorder acquires no new order relations. Every object maps to ℓ(k)≤*, so * is terminal. There are no new nondegenerate vertices or edges; the restricted additional relations on edges are just a≤1 or identities. Hence C₀ is a point and C₁ is exactly [a→1].

### 6.2 The first pseudo-category axiom in every degree

Both s and t are the structural morphism Set^{[a→1]}→Set. For a set-valued diagram Q on C₁, s_*Q=Q(a), since a is initial. At c∈C_n the right side of the first base-change map is the limit of

\[
Q(e_{n,n+1}k)
\quad\text{over }(c\downarrow d_{n+1}).
\]

The reflection k→ℓ(k) stays in this comma category and its coefficient map is an identity: restriction to an edge lands in K₁=B₁, where ℓ is the identity. Thus the limit equals the limit over its base subcategory. By (E.2), that base subcategory consists of b∈M^{n+1} whose first n coordinates are ≥ℓ(c). It has initial object

\[
(\ell(c),a).
\]

Its last edge is a. The limit is consequently Q(a). The canonical map from v_n*s_*Q is exactly this identification, so the first axiom holds for every n and every set-valued Q. This uses the reflection and its coefficient identities, not an unjustified assertion that a terminal object computes a limit of a nonconstant diagram.

### 6.3 All the restricted maps ψ_n(L) are isomorphisms

Here M=t!s*L=L because the colimit of the constant diagram on a→1 is L. Both nerves are constant. At c∈C_n, A_n is the colimit of the constant coefficient L over the left comma category

\[
\mathcal D_c=(d_0:C_{n+1}\to C_n\downarrow c).
\]

We prove that this category is nonempty and connected for every c, in every degree. Its constant-coefficient colimit is then L for *every* abelian group L, with the canonical fold identification; that identification is ψ_n(L).

**Base object c=b∈B_n.** By (E.2), reflection k→ℓ(k) stays in \(\mathcal D_b\). Its base subcategory consists of vectors whose suffix is ≤b and has terminal object (1,b). Thus every object connects to a connected nonempty base subcategory.

**Object c=z_τ.** There are no nonidentity arrows into z_τ in (E.1). The only simplex with first face z_τ is its initial degeneracy s₀z_τ: in the unique surjective index word, dropping the first entry must leave τ and therefore that first entry must be another 0. No other nondegenerate cell has a face z. Hence \(\mathcal D_{z_\tau}\) is a singleton.

**Object c=y_τ.** Its only objects below it are y_τ and z_τ. Their unique first-face lifts are s₀y_τ and s₀z_τ, with an arrow s₀z_τ→s₀y_τ. Thus the comma category is nonempty and connected.

**Object c=x_σ.** From (E.1), the objects below x_σ are x_σ, base objects b≤b_σ, and z_τ which either satisfy c_τ≤b_σ or x_{s₀τ}=x_σ. There are no other possibilities: x and y only map onward to *, while z can enter x only directly or through the base order.

If d₀k is a base object ≤b_σ, reflection connects k to the base part of the comma category; that base part has terminal object (1,b_σ). If d₀k=z_τ and c_τ≤b_σ, the same reflection works. If d₀k=z_τ with x_{s₀τ}=x_σ, the arrow k→x_{s₀ω}, where k=z_ω, connects it to an object whose first face is exactly x_σ.

There are precisely three objects with first face exactly x_σ:

\[
X=s_0x_\sigma,\qquad
Y=y_{\widehat\sigma},\qquad
Z=z_{\widehat\sigma},
\quad
\widehat\sigma=(0,\sigma(0)+1,\ldots,\sigma(n)+1).
\]

The relations give Z→X and Z→Y. The base generator b_X→X has d₀b_X=b_σ, so X connects to the nonempty base part. Therefore every object in \(\mathcal D_{x_\sigma}\) connects to the same component. This completes the all-degree connectivity proof.

It follows that ψ_n(L) is invertible for every n and every L. Connectivity of these particular constant-coefficient comma diagrams is the conclusion used here; it is not a claim that arbitrary left Kan extension is exact.

### 6.4 The full second-square comparison and its actual comma category

Take n=2 and the flat diagram Q with Q(a)=0, Q(1)=Z. At the nondegenerate x, the comma category (d₀:C₃→C₂↓x) has exactly seven objects:

\[
(u,a,v)\quad(u,v\in\{a,1\}),\qquad
X=s_0x,\quad Y=y,\quad Z=z.
\]

The four base objects form a square with terminal (1,a,1); all map to X because (1,a,1)=b_X≤X. There are also the arrows Z→X and Z→Y. There are no further arrows that connect Y to the base part: the base image ℓ(Z)=(a,1,1) is not an object of this comma category, because its suffix (1,1) is not ≤x. In particular it would be incorrect to use ℓ to collapse this *left* comma category as was done for the first axiom's right comma category.

The coefficient e₀₁*Q is Q(u) on (u,a,v), is Z on X, is Z on Y, and is 0 on Z. The base-square-plus-X subcategory has terminal X and hence coefficient colimit Z. The two arrows from Z carry zero, so they impose no relation between the Z at X and the Z at Y. Therefore

\[
(d_{0!}e_{01}^*Q)(x)=\mathbf Z\oplus\mathbf Z.
\]

Since t!Q=colim_{a→1}Q=Q(1)=Z, the target v₀*t!Q at x is Z. On both surviving summands the canonical base-change map is the identity to Z, so the map is the fold

\[
\mathbf Z^2\longrightarrow\mathbf Z,\qquad(r,s)\longmapsto r+s.
\]

Q is pointwise flat. This explicitly disproves full two-sidedness while §6.3 proves uniform restricted base change. For constant coefficients the object Z carries L and *does* identify the two contributions; this explains why the restricted condition survives. No exactness claim for every transition left adjoint is added to this example.

## 7. F — localization transitions force Segal and two-sidedness

### 7.1 The correctly typed whole-adjunction conjugate

Use the square

\[
\begin{array}{ccc}
A&\xrightarrow{g}&C\\
\scriptstyle p\downarrow&&\downarrow\scriptstyle q\\
B&\xrightarrow{h}&D.
\end{array}
\]

The canonical right base-change map has type

\[
\beta:h^*q_*\longrightarrow p_*g^*
\quad\text{from }\mathcal T/C\text{ to }\mathcal T/B.
\]

The whole functors on its two sides are right adjoints:

\[
q^*h_!\dashv h^*q_*,\qquad
g_!p^*\dashv p_*g^*.
\]

Its conjugate between the left adjoints is consequently

\[
\beta^\ell:g_!p^*\longrightarrow q^*h_!
\quad\text{from }\mathcal T/B\text{ to }\mathcal T/C.
\tag{F.1}
\]

At an object X→B, (F.1) is the actual map

\[
A\times_B X\longrightarrow C\times_D X,
\qquad(a,x)\longmapsto(g(a),x),
\tag{F.2}
\]

over C. One can obtain (F.2) directly by transposing the usual unit–commutativity–counit formula for β. It is also the base change of (p,g):A→B×_D C along X→B.

Conjugation between the whole left/right adjunctions is a contravariant bijection on natural transformations which preserves invertibility. If β is invertible, so is (F.1), and evaluating it at the terminal object B→B gives precisely (p,g), up to the symmetry of the fiber product. Conversely, if (p,g) is invertible, every map (F.2) is its pullback and is invertible; hence (F.1), and therefore β, is invertible. This proves the equivalence internally in an arbitrary topos.

The use of the *whole* adjunctions matters. A partial mate of an identity transformation may be a noninvertible unit id→GF of an adjunction F⊣G. Thus the result cannot be justified by a general statement that all mates of isomorphisms are isomorphisms.

### 7.2 Applying the criterion to simplicial localizations

For any map of objects of a topos, pullback between the slice topoi has left adjoint given by composition. Hence every localization transition is essential and goodness is automatic.

Apply §7.1 with

\[
A=N_{n+1},\ B=N_n,\ C=N_1,\ D=N_0,
\quad p=d_{n+1},\ g=e_{n,n+1},\ h=v_n,\ q=s.
\]

The first pseudo-category axiom is exactly invertibility of

\[
N_{n+1}\xrightarrow{(d_{n+1},e_{n,n+1})}
N_n\times_{N_0}N_1
\quad(n\geq1).
\tag{F.3}
\]

Starting with N₁ and using (F.3) inductively identifies N_n with the iterated fiber product of its n adjacent edges. The identification is the adjacent-edge map itself, since each induction step keeps the preceding edges and appends the final one. Conversely, if every adjacent-edge map is invertible, compare (F.3) with the same iterated fiber product: the simplicial identities make the diagram commute and both other identifications are invertible. Thus (F.3) and the adjacent-edge Segal condition are equivalent.

Under these equivalent conditions, the map

\[
N_{n+1}\xrightarrow{(e_{01},d_0)}
N_1\times_{N_0}N_n
\tag{F.4}
\]

is likewise invertible: both its domain and codomain identify, by their actual adjacent-edge maps, with the same product of n+1 composable edges. This uses only associativity of fiber products and the simplicial identities.

Finally apply §7.1 to p=e₀₁, g=d₀, h=t, q=v₀. The right base-change map is now

\[
t^*v_{0*}\longrightarrow e_{01*}d_0^*,
\]

and (F.4) is its object-level pullback comparison. It is invertible, so the second pseudo-category axiom follows. There is no appeal to points, enough points, Boolean logic, or a set-valued replacement of the ambient topos.

## 8. Failed routes, corrections, and scope ledger

This section records the nontrivial discarded approaches rather than retrospectively presenting every step as automatic.

1. In A it was tempting to declare the terms of the comonad bar of a flat input flat. That would require precisely the transition-flatness condition that the statement excludes. The correct proof uses the expansion (A.1), where H applies directly to the fully composed outer functor, and compares with an induced free resolution.
2. Also in A, an arbitrary differential between induced terms need not arise from a differential of inducing families. The coactions therefore cannot be assembled into a contracting homotopy commuting with that differential. The proof uses exact augmented rows and finite-diagonal totalization instead.
3. The ordinary derived Hom-group adjunction alone was not accepted as a proof of the D(Ab) statement. Formula (A.2) supplies the actual map of complexes. In particular, u*I was not presumed injective.
4. In B, cohomology dimensions alone would not determine the comparison or its coefficient. The tuple-level comparison and the explicit quasi-isomorphism π show that the surviving coefficient is +1.
5. In C, an initial attempt to make every ψ_n invertible would have smuggled in restricted base change. The colimit proof instead uses only ψ₀=id and ψ₁ invertible, with every coefficient object mapping to its first vertex. The edge relations then impose exactly the action relation.
6. A normalized-bar contraction would not by itself have supplied the requested contraction of the actual bar. Equations (C.8)–(C.9) give a contraction on the unnormalized augmented complex, including its augmentation degree.
7. In E, the reflection to the base nerve correctly computes the right-comma limit for the first axiom, but does not preserve the left comma over x. The explicit seven-object calculation shows where it fails and why the coefficient Q detects two summands.
8. The finite exact calculation in D was kept separate from the all-degree argument. It verifies a chosen finite model and its integral torsion information; all-degree simplicial identities, flatness statements, and the degree-d obstruction were proved symbolically.

No unresolved assertion remains in this original reconstruction at sealing. Its proofs use bounded-above totalizations where stated; exactness on flat short exact sequences is never replaced by exactness on all modules; first- and second-total ring orientations remain distinct; and all homotopy statements in C are explicitly levelwise. Later source-aware auditing, if requested, must be recorded in a different artifact and must never modify this original.

## 9. Reproducibility and seal boundary

The independently authored exact program and its output accompany the original as `VOL_III_D_SCHEMES_18_d2_certificate.py` and `VOL_III_D_SCHEMES_18_d2_certificate_output.json`. Running the program with Python and SymPy reproduces the integer matrices, their Smith invariants, and the primitive oriented cycle. These files, this document, an exposure record, and the detached SHA256 seal are created exclusively and made read-only at the boundary. The detached seal records the exact final digest; no self-referential digest is inserted into this document.

After this boundary, any opening of target/source proofs requires advance notification to the root and a separate source-aware self-audit. This original remains unchanged.


