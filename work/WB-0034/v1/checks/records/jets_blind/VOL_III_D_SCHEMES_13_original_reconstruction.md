# Paper XIII — original blind reconstruction

**Reconstructor:** GPT-6 Astra (OpenAI), ChatGPT Pro mode. The runtime does not expose the effort setting.  
**Record type:** Completed original reconstruction, to be sealed before external proof lookup or a separate self-audit.  
**Date:** 29 November 2026.

## 0. Input, scope, and exposure declaration

The sole mathematical input initially read was `VOL_III_D_SCHEMES_13_statement_only_packet.md`, at 22:50:07 UTC. It supplied definitions, proposed Statements A–C, and six boundary tests, without a target proof. A clearly marked incomplete checkpoint was saved and subsequently renamed by the parent to `VOL_III_D_SCHEMES_13_partial_reconstruction_2253.md`; its content was not changed by that rename.

Two additional **statement-only** questions were received before preservation: whether C remains true with affine finite-type values, and whether the conclusion can be stated locally on an arbitrary base and globally on a quasi-compact base. The first was acknowledged at 22:57:36 UTC; the second was received subsequently. Both are answered below. No supplied proof or proof hint accompanied those requests.

Before this original is sealed, I have not opened any target manuscript, source/returns file, source-auditor record, other worker's proof, or external mathematical source. The arguments below are reconstructed from the supplied statements and ordinary mathematical knowledge. Named standard facts are identified; the nonstandard reconstruction steps are proved. This file is to remain unchanged after its preservation hash is computed. Any later checking and source exposure belong in a separate audit.

### Result obtained

Statements A and B hold with the specified augmented frame convention. Statement C holds, and its affine finite-presentation hypothesis can be weakened to **affine finite type**. Over an arbitrary base the order exists Zariski locally; quasi-compactness supplies a single bound. No quasi-separatedness, reducedness, or noetherian hypothesis is used.

The unaugmented dual-number example works scheme-theoretically. Its displayed affine formulas are left actions for the **geometric** automorphism group; if that group is instead assigned algebra-automorphism composition, one must take the opposite group or invert the affine transformations. This is a convention correction, not a failure of the counterexample.

## 1. Conventions and standard facts used

All schemes and morphisms are over the specified base unless another base is displayed. Pullback identifications are coherent, rather than artificially strict. In a fibred category, equalities below mean equalities after these specified identifications.

For an étale T-morphism f:X→Y, write the comparison in the direction

\[
 c_f:F_{X/T}\xrightarrow{\sim}f^*F_{Y/T}.
\]

Thus, for f:X→Y and h:Y→Z,

\[
 c_{h\circ f}=f^*c_h\circ c_f.
\]

For pointed maps the same notation denotes the induced comparison in the fibre over the parameter scheme. Base-change comparison maps will be suppressed only after their role has been specified.

For algebra automorphisms, multiplication is composition: gh=g∘h. If φ_g is the geometric coordinate map whose pullback is g, then

\[
 \phi_{gh}=\phi_h\circ\phi_g
\]

at the relevant truncated or formal level. This reversal controls the action convention throughout.

The following standard facts are used in their indicated generality.

1. A smooth morphism of pure relative dimension d admits, Zariski locally on its source, an étale morphism to affine d-space over its base. A smooth morphism of relative dimension zero is étale.
2. Étale morphisms are formally étale: a map across a nilpotent closed immersion has a unique lift when its reduction and base map have been specified. This applies without noetherian, reducedness, or separatedness assumptions.
3. A polynomial map between affine d-spaces over a ring is étale on the locus where its Jacobian determinant is invertible. This follows from the usual square presentation with invertible Jacobian.
4. Affine schemes and morphisms satisfy effective Zariski descent. Affineness and local finite presentation are local on the target. An affine morphism is quasi-compact and quasi-separated, so an affine locally finitely presented morphism is finitely presented.
5. Relative Spec constructs affine schemes from quasi-coherent algebras; arbitrary filtered colimits of those algebras produce inverse limits of affine schemes over a fixed base.
6. An invertible sheaf E has total space Tot(E)=Spec(Sym E^∨), and the normal bundle of its zero section is E. This follows directly by computing the augmentation ideal modulo its square.

For B the effective descent assumption in its statement replaces item 4 for the selected target category. No fpqc descent assumption on that category is introduced.

## 2. The finite and infinite coordinate groups

### 2.1 Finite order

Let A be a ring, let I=(t_1,…,t_d), and put R_n=A[t_1,…,t_d]/I^(n+1). An augmented A-algebra endomorphism of R_n is determined by d elements of I/I^(n+1), namely the images of the t_i. For d,n≥1, write each image as a linear term plus terms of degrees 2,…,n.

Such an endomorphism is an automorphism if and only if its induced map on I/I² is invertible. Necessity is immediate. For sufficiency, solve for an inverse successively by homogeneous degree. The degree-one coefficients are solved using the inverse linear matrix. If an inverse is correct through degree r−1, its degree-r error is corrected by adding suitable homogeneous terms of degree r; the unknown coefficients occur through an invertible linear substitution. This procedure terminates at degree n. Alternatively, after removing the invertible linear part, an endomorphism equal to the identity modulo I² is invertible by the same degree filtration. This argument works over an arbitrary ring, including rings with nilpotents.

Consequently G_n is represented by the affine finitely presented S-scheme whose coordinates are these coefficients, with the determinant of the linear part inverted. Its underlying scheme is

\[
 \mathrm{GL}_{d,S}\times_S\mathbb A_S^{d(\binom{d+n}{d}-1-d)}.
\]

This is a scheme identification, not a claim that the group multiplication is a direct-product law. Composition is given by substitution, followed by truncation; inversion is regular after the determinant is inverted, by the degree recursion. These give the group-scheme structure. One may choose matrices using columns of coefficients to obtain the ordinary matrix-composition convention on the degree-one module; no matrix convention is needed in the coordinate-free arguments below.

For m≥n≥1, restriction G_m→G_n forgets exactly the coefficients of degrees n+1,…,m. As a scheme map, it is the projection from an affine-space product, hence faithfully flat and finitely presented. Its fibre dimension is

\[
 d\left(\binom{d+m}{d}-\binom{d+n}{d}\right).
\]

For d=0 or n=0, the algebra is O_S and the group is trivial. For m>0 and d>0, the fibre of G_m→G_0=S is G_m itself, with its GL_d factor; it is not an affine space in general. That morphism is nevertheless faithfully flat: its factors are flat, and the identity section proves surjectivity.

### 2.2 Infinite order

Let

\[
 G_\infty=\varprojlim_{n\geq 1}G_n.
\]

It is affine over S. Over an affine base Spec A its coordinate ring consists of the linear coefficient variables with the determinant inverted, and polynomial variables for all coefficients of all higher monomials. Thus, for n≥1,

\[
 \mathcal O(G_\infty)=\mathcal O(G_n)[\text{coefficients of degree }>n].
\]

This expression means an ordinary polynomial algebra with infinitely many variables, each of whose elements uses only finitely many of them.

For every S-scheme T, its T-points are exactly continuous augmented O_T-algebra automorphisms of O_T[[t_1,…,t_d]]. An augmented homomorphism is specified by the images of the variables in the augmentation ideal. It is invertible exactly when the linear coefficient matrix is invertible; the finite-order inverse constructions are compatible and give a formal inverse. Conversely, a continuous augmented isomorphism gives compatible automorphisms at all finite orders. This establishes the claimed representing functor, including all nonreduced tests.

The projection q_n:G_∞→G_n is faithfully flat and affine. For n≥1 it is an infinite polynomial projection. More specifically, it has a section **as a scheme map**: assign zero to all coefficients above degree n. The corresponding polynomial substitution has invertible linear part and hence is a formal automorphism. This section is generally not a group homomorphism. For n=0 use the identity section. The existence of these scheme sections also shows directly that equality of maps can be detected after pullback along q_n, and that the coefficient-ring inclusions remain injective after arbitrary tensor products.

## 3. Principal parts without separatedness

### 3.1 Defining the infinitesimal neighborhoods

For a morphism of schemes X→T, cover X by affine opens U whose images lie in affine opens V⊂T. Each diagonal U→U×_V U is closed. The union of the corresponding open subsets U×_T U of X×_T X is an open neighborhood D of the diagonal. The diagonal is closed in D, because closed immersion is local on the target and this holds on every U×_T U in that cover.

Form the closed subscheme cut out by the (n+1)st power of its ideal in D. If D is replaced by another such open neighborhood, both constructions agree on their intersection. Each resulting thickening has underlying topological space the diagonal. Consequently restriction to the intersection loses no part of that thickening, and the constructions identify uniquely. This is the nth infinitesimal neighborhood used here.

Let its algebra over X through the first projection be P^n_(X/T). Its augmentation is restriction to the diagonal. The first projection has a section given by the diagonal.

### 3.2 Étale coordinates

Let q:U→A^d_T be étale. Over U, the difference coordinates

\[
 t_i\longmapsto q_i(z)-q_i(x)
\]

identify the augmented principal-parts algebra with

\[
 \mathcal O_U[t_1,\ldots,t_d]/(t)^{n+1}.
\]

Here x is the first, parameter, point and z the second, variable, point of U×_T U. To justify the identification, apply formal étaleness of q to each nilpotent neighborhood: the map of thickenings induced by q in the second factor is the unique lift of its identification on the diagonal. Equivalently, an infinitesimal point of affine space above q(x) has a unique lift above the specified point x in U. The affine-space neighborhood itself has precisely the displayed difference-coordinate algebra.

This proves that P^n is finite locally free of rank binomial(d+n,d) when X/T is smooth of pure relative dimension d. It also proves formation of P^n commutes with arbitrary base change and with étale pullback, since the displayed coordinates do so and the formal-étale identifications are unique. This argument avoids any need for a general claim that arbitrary powers of an arbitrary diagonal ideal commute with arbitrary base change: the smooth coordinate description proves the needed fact here.

For a section x:T→X, the pullback x*P^n_(X/T) is the augmented algebra of the nth neighborhood of x in X. This follows either by the same local difference coordinates or by pulling back each of the just constructed thickenings. Nonclosed sections are handled in their open diagonal neighborhoods in precisely the same way.

### 3.3 Frames and their comparison direction

Define

\[
 P_n(X/T)=F_n(X/T)
   =\operatorname{Isom}_{\mathrm{aug}}(R_{d,n}\otimes\mathcal O_X,P^n_{X/T}).
\]

The notation P_n is used in this proof when it helps distinguish the frame torsor from the unknown natural bundle F. A coordinate chart q supplies a section p_q of P_n. Thus P_n is represented by a Zariski locally trivial right G_n-torsor, with

\[
 p\cdot g=p\circ g.
\]

It is affine and finitely presented over X, locally being G_n×X. The local identifications also prove its arbitrary-base-change compatibility.

For an étale f:X→Y, pullback on principal parts is an augmented isomorphism

\[
 \alpha_f:f^*P^n_{Y/T}\xrightarrow{\sim}P^n_{X/T}.
\]

To compare frames in the same direction as the natural-bundle comparison c_f, one sends

\[
 p\longmapsto\alpha_f^{-1}\circ p.
\]

The inverse in this formula is essential. These maps are right equivariant, compose correctly, and commute with arbitrary base change.

## 4. Constructing a natural bundle from an action

Let ξ be an affine finitely presented S-scheme with an algebraic left G_n-action a. On a coordinate open U choose a frame p_q and take the trivial associated object ξ_U. If p_r=p_q g on an overlap, glue using the change of trivialization

\[
 v_r=a(g)^{-1}v_q.
\]

Equivalently, the common object is the contracted product

\[
 P_n(X/T)\times^{G_n}\xi_T,
 \qquad (p g,v)\sim(p,a(g)v).
\]

This notation is justified by the explicit Zariski gluing just described; no existence theorem for an arbitrary quotient is being assumed. The cocycle identity for the frame transitions and the action law give the descent cocycle. Affine schemes glue effectively, and the resulting scheme is affine and finitely presented over X because those properties can be checked in these target opens. The same construction applies to affine finite-type ξ.

Étale and base-change comparisons are induced by the frame comparisons of §3 and by pullback of ξ. The uniqueness of glued maps gives the identity, composition, and interchange laws.

This bundle is pointed n-local. Indeed, for sections x:T→X and y:T→Y and pointed étale maps f,g as in the statement, equality of their nth infinitesimal maps means equality of the induced isomorphisms

\[
 y^*P^n_{Y/T}\longrightarrow x^*P^n_{X/T}.
\]

The resulting frame comparisons are therefore equal, and so are the associated comparisons. This is equality of maps over T. The same argument applies after every change of T and therefore includes all nilpotent parameter schemes.

An equivariant map ξ→η gives the associated map in every chart and hence a natural transformation.

## 5. Recovering the universal algebraic action from naturality

Let F be an n-local natural bundle, with its specified comparisons. Set

\[
 \xi=0^*F_{\mathbb A^d_S/S}.
\]

The value is affine and finitely presented over S because these properties survive base change. For any T/S the base-change data identify the value at the zero section of A^d_T/T with ξ_T.

Assume first that d,n≥1. Over the parameter scheme G_n, the universal algebra automorphism has unique polynomial representatives of degree at most n for the images of the variables. Let φ be the corresponding map A^d_(G_n)→A^d_(G_n). Its Jacobian at zero is invertible. On the principal open W on which the Jacobian determinant is invertible, it is étale, and W contains the entire zero section. These choices are universal and commute with arbitrary base change.

Naturality for φ|W, evaluated at zero, supplies an automorphism

\[
 C\in\operatorname{Aut}_{G_n}(\xi_{G_n}).
\]

This is already algebraic: it is a morphism of schemes over the full coefficient parameter scheme G_n, not an assignment made only to rational or geometric points. Define

\[
 a=C^{-1}.
\]

We next verify the action laws. Work over B=G_n×_S G_n with universal elements g,h. The polynomial maps φ_(gh) and φ_h∘φ_g have the same nth pointed infinitesimal map, because their pullbacks both induce g∘h on the truncated algebra. Restrict to an open neighborhood of zero on which all maps used are étale and the composition is defined. Pointed n-locality, over this full base B, and the composition law for comparisons give

\[
 C(gh)=C(h)\circ C(g).
\]

Taking inverses gives

\[
 a(gh)=a(g)\circ a(h).
\]

At the identity, the polynomial representative is the identity map, so C(1)=1 and a(1)=1. This proves that a is the required algebraic left action. The group law holds universally over G_n×G_n, hence after every base change, including nonreduced tests.

The direction can be checked directly: geometric composition is opposite algebra composition, so the covariant comparison C is an anti-action of the algebra group. Inverting C gives the left action. When d=0 or n=0 the group is trivial and there is a unique such action; these cases are treated fully in §8.

## 6. Recovering the bundle as an associated object

This is the step where pointed locality must produce full scheme maps, rather than information only at points.

### 6.1 Centering a chart at the universal point

Choose an étale chart q:U→A^d_T. Put B=U. Regard E=U×_T U as a smooth B-scheme through its first projection, and let δ:B→E be its diagonal section. Define

\[
 Q:E\longrightarrow\mathbb A^d_B,
 \qquad Q(x,z)=q(z)-q(x).
\]

The map Q is étale and sends δ to the zero section. By base-change comparison, the value on E/B is the pullback of F_(U/T) from the second factor. Pulling it back along δ therefore gives F_(U/T) itself as an object over B=U. The value at zero on A^d_B/B is ξ_B. Naturality for Q consequently defines an isomorphism over the **whole scheme U**,

\[
 \theta_q:F_{U/T}\xrightarrow{\sim}\xi_U.
\]

All these identifications are supplied by the given naturality and interchange data. They are compatible with restriction and arbitrary base change.

### 6.2 Chart transitions

On an overlap with another étale chart r, let p_q,p_r be the corresponding frames. There is a unique g:U→G_n with p_r=p_q g. Here and below one may replace U by the overlap without changing notation.

Over B=U, let φ_g be the polynomial representative used in §5. The two maps from a common neighborhood of δ in U×_T U to A^d_U,

\[
 R(x,z)=r(z)-r(x),\qquad \phi_g(Q(x,z)),
\]

have the same nth infinitesimal map along δ: this assertion is exactly p_r=p_q g. Both are étale near δ. The pointed-locality hypothesis therefore gives

\[
 \theta_r=C(g)\circ\theta_q=a(g)^{-1}\circ\theta_q.
\]

This is equality of morphisms of U-schemes. It is not deduced from equality on geometric fibres. All coefficients of g, including nilpotents in O_U, are retained.

It follows that the local maps

\[
 \Psi_q:[p_q,v]\longmapsto\theta_q^{-1}(v)
\]

agree on overlaps. Indeed,

\[
 \theta_r^{-1}(v)=\theta_q^{-1}(a(g)v),
\]

which is precisely the relation (p_q g,v)~(p_q,a(g)v). They glue to a canonical isomorphism

\[
 \Psi_{X/T}:P_n(X/T)\times^{G_n}\xi_T
     \xrightarrow{\sim}F_{X/T}.
\]

### 6.3 Compatibility with all naturality maps

For an étale f:X→Y, choose a chart r on an open of Y and use q=r∘f on its inverse image in X. On the centered diagrams over X, the comparison for q is the composite of the comparison for f with the pulled-back comparison for r. This follows from the given composition and interchange laws, after the same diagonal pullbacks as in §6.1. In these two chart trivializations the natural comparison for F is therefore the identity on ξ pulled to X. The associated-bundle comparison is also the identity in those trivializations, because the coordinate frame for q is the pullback coordinate frame for r. Thus Ψ commutes with c_f. Restricting these charts covers X, so this proves compatibility globally.

The same centered diagrams, pulled to any T'→T, prove compatibility with arbitrary base change. No restriction on T', on its nilpotents, or on quasi-compactness is used.

## 7. Morphisms and the two inverse equivalences

Let η:F→F' be a natural transformation and define u:ξ→ξ' by evaluating η on A^d_S at zero. Compatibility with the universal pointed polynomial map over G_n gives

\[
 C'(g)\circ u=u\circ C(g).
\]

Equivalently, a'(g)∘u=u∘a(g). Thus u is equivariant. Compatibility with the centered chart Q gives

\[
 \theta'_q\circ\eta_{U/T}=u_U\circ\theta_q.
\]

Hence η is uniquely the associated transformation defined by u. Conversely, every equivariant u produces that transformation. This proves full faithfulness as well as the compatibility of the reconstructed identifications with morphisms.

Starting with (ξ,a), the standard coordinate frame at zero identifies the fibre of the associated bundle on A^d_S with ξ. For a polynomial pointed map φ_g, the frame comparison of §3 sends the standard frame p_0 to p_0 g^(-1). Therefore the comparison on ξ is a(g^(-1))=a(g)^(-1). The reconstruction in §5 takes its inverse and recovers exactly the original left action a. This verifies the convention-sensitive half of the inverse equivalence.

Starting with F, §6 provides a natural isomorphism from the associated reconstruction to F, and §7 shows these isomorphisms are natural in F. This proves Statement A.

## 8. The boundary orders and arbitrary bases

For n=0, P^0_(X/T)=O_X, the frame torsor is X, and G_0 is trivial. In §6 the two centered charts always have the same zeroth infinitesimal map, because each sends the section to zero. Pointed zero-locality gives θ_r=θ_q directly, without using a polynomial representative for a nontrivial group. The resulting global isomorphism is

\[
 F_{X/T}\cong X\times_S\xi.
\]

Conversely such a pullback bundle is zero-local. This proves the stated n=0 assertion, including the full naturality data.

For d=0, every smooth X/T under consideration is étale. Apply naturality to its structural morphism X→T, viewed as a T-morphism to T/T. Then

\[
 F_{X/T}\cong (X\to T)^*F_{T/T}
            \cong (X\to S)^*F_{S/S},
\]

where the second isomorphism is the prescribed base change from S/S. This proves every such bundle has order zero. It also identifies the inverse value ξ correctly, because A^0_S=S and its zero section is the identity.

All arguments are Zariski local where a choice of chart is made. They impose no global separatedness on X/T or on S. The use of a parameter scheme U, G_n, or G_n×G_n retains complete scheme structure and never replaces a scheme by its geometric points.

## 9. Statement B: the general fibred category

Let Φ be a category fibred in categories over Sch/S with effective Zariski descent for objects and morphisms. Interpret its pullbacks coherently.

Given ξ∈Φ(S) and a universal automorphism a of ξ_(G_n) satisfying the identity and multiplication conditions, use the frame sections p_q and transition maps a(g)^(-1) to form a Zariski descent datum with local objects ξ_U. Effective object descent supplies an object of Φ(X). Effective descent for morphisms supplies the comparisons, proves their uniqueness, and verifies their composition and interchange laws. This is the precise meaning of the associated construction in this generality; no categorical quotient and no fpqc descent are assumed.

Given an n-local assignment in Φ, evaluate at zero to obtain ξ. The universal polynomial map over G_n gives C and hence a=C^(-1), now as an automorphism in Φ(G_n). The multiplication proof is the same equality in Φ(G_n×G_n). Centering a chart over B=U gives θ_q in Φ(U), and pointed locality gives the same equation θ_r=a(g)^(-1)θ_q in that fibre. Those isomorphisms identify the assignment with the descended associated object. Finally, the argument for arbitrary morphisms in §7 applies inside the categories Φ(S) and Φ(U): an arbitrary morphism need not be invertible, and the intertwining identities still hold.

Consequently the same two constructions are inverse equivalences. Nothing in this proof requires ξ to be affine, finitely presented, or a scheme. The only descent invoked for the chosen Φ is the one explicitly assumed. The proofs for d=0 and n=0 remain valid verbatim.

## 10. Statement C and its finite-type strengthening

### 10.1 Formal locality produces an algebraic action

Let D_T denote the standard pointed formal d-disk over T. Set ξ to be the formal-disk functor's value on D_S. Base-change compatibility identifies its value on D_T with ξ_T for every T/S.

The standard centered coordinates on the diagonal completion of A^d_S/S identify its value with ξ pulled to A^d_S. Restriction to the zero section therefore identifies this ξ with 0*F_(A^d_S/S), the inverse object in A. Compatibility of the extension with the original naturality also identifies their comparisons for pointed étale polynomial maps.

Over G_∞ there is a universal continuous augmented automorphism of the standard disk. Applying the functor gives an actual automorphism C_∞ of ξ_(G_∞). As above, the geometric/algebra composition reversal makes C_∞ an anti-action of the algebra group, so a_∞=C_∞^(-1) is an algebraic left G_∞-action. This is not an additional regularity assumption: the value of the functor on the universal automorphism is a morphism of schemes over G_∞, and its required compatibility under every base change identifies all other parameterized automorphisms with its pullbacks. The group law follows on G_∞×G_∞.

For a formal disk D over B, a coordinate isomorphism p from the standard formal algebra to its algebra gives an isomorphism between the value on D and ξ_B. Replacing p by p g changes that isomorphism by C_∞(g)=a_∞(g)^(-1). Thus, on any base where formal coordinates exist, its value and arrow comparisons are the associated ones for a_∞.

The proof below only needs the standard formal disk and the completions of smooth schemes along sections. Those completions have coordinates Zariski locally on the parameter base by centered étale charts. Therefore any broader conventional choice of topology for the phrase “formal disks locally isomorphic to the standard disk” does not strengthen a hypothesis used in this proof. For the counterexample constructions below, ordinary Zariski locally trivial formal disks suffice; affine descent also gives the same constructions for the usual étale or fpqc forms.

### 10.2 A finite-type factorization lemma over an affine base

**Lemma.** Let A be any ring, let ξ=Spec B with B a finitely generated A-algebra, and let G_∞ act algebraically on ξ. Then this action factors through G_n for some finite n. For d=0 it factors through G_0; otherwise one can choose n≥1. No finite-presentation or noetherian assumption on B is needed.

**Proof.** For d>0 write H_n=O(G_n) and H_∞=colim H_n. The action is an A-algebra homomorphism

\[
 \rho_\infty:B\longrightarrow H_\infty\otimes_A B.
\]

Choose finite algebra generators b_1,…,b_r of B. Each ρ_∞(b_i) involves only finitely many group-coordinate variables. Choose one n≥1 large enough for all those variables. Thus each generator image has a unique lift c_i in H_n⊗_A B.

Let A[z_1,…,z_r]→B be the surjection defining these generators, with kernel J, possibly not finitely generated. Sending z_i to c_i defines a homomorphism into H_n⊗_A B. For every relation j∈J, its image becomes zero in H_∞⊗_A B. But

\[
 H_n\otimes_A B\longrightarrow H_\infty\otimes_A B
\]

is injective: H_∞ is a polynomial extension of H_n, or equivalently the map has the retraction setting all higher group coefficients to zero. Thus the image of every j is already zero at stage n. The map descends to an A-algebra homomorphism ρ_n:B→H_n⊗_A B, and hence to a morphism a_n:G_n×ξ→ξ factoring a_∞.

The identity law follows by pulling back along the identity section. For the multiplication law, compare the two required maps G_n×G_n×ξ→ξ. Pulling them back along q_n×q_n×id gives the action law for a_∞, because q_n is a group homomorphism. This pullback detects equality: q_n is faithfully flat, and even has a scheme section, so composing with the product of its sections suffices. Thus a_n is a group action. Its pullback is the original action. ∎

The lemma explains exactly why finite presentation is sufficient and why, in this particular affine setting, it can be weakened to finite type. Finite generation supplies a finite list of images. Injectivity of the coefficient-stage inclusions handles **all** relations, even an infinite set. Merely invoking a finite-presentation limit theorem would not establish this stronger variant.

### 10.3 Arbitrary S: local order

Assume ξ is affine and of finite type over S. Cover S by affine opens U_i. The lemma gives an integer n_i and a G_(n_i)-action on ξ_(U_i) inducing a_∞ there. For any larger n the action also factors through G_n by pullback along G_n→G_(n_i).

On an overlap, two factorizations through the same stage agree, because they agree after pullback to G_∞ and q_n has a scheme section (or is faithfully flat). No quasi-compactness assumption on that overlap is involved.

It follows already that the formally local natural bundle has a finite order after restriction to each U_i. This is the precise local conclusion for arbitrary S.

### 10.4 Quasi-compact S: a common order without quasi-separatedness

If S is quasi-compact, choose a finite affine open cover U_1,…,U_r and put n=max n_i. Promote all local actions to G_n-actions. They agree on every overlap by the preceding argument and hence glue as morphisms of schemes to a global action

\[
 a_n:G_n\times_S\xi\longrightarrow\xi.
\]

The action identities hold locally and therefore globally. No intersection U_i∩U_j needs to be quasi-compact. This is why quasi-separatedness is not concealed in the proof. There is also no noetherian or reducedness assumption anywhere in the ring argument.

### 10.5 From the factored action to pointed finite order

Let x:T→X and y:T→Y be sections of smooth T-schemes, and let f,g be pointed étale maps as in the locality definition. Pulling the diagonal formal disk of X/T back from X to x gives the formal completion D_x of X along x; its finite algebras are x*P^r_(X/T), so this assertion follows from §3 at every finite order. Formal-disk base-change compatibility identifies its value with x*F_(X/T). The analogous statement holds for y. Compatibility with the original naturality identifies the pointed comparisons for f,g with the functor's comparisons for the induced formal disk isomorphisms D_x→D_y.

Choose formal coordinates on D_x and D_y locally on T. If f and g have equal nth infinitesimal maps, their coordinate representations have the same image in G_n; equivalently, their ratio belongs to ker(G_∞→G_n). Since the action a_∞ factors through G_n, that ratio acts trivially on ξ. Thus the two formal comparison maps are equal, and hence so are the original maps between x*F_X and y*F_Y. Equality is established locally on T as a scheme equality and glues globally. The entire argument applies after every base change.

This proves n-locality. It also identifies the whole bundle with P_n(X/T)×^(G_n)ξ_T: use a centered chart on the diagonal formal disk over X and the same transition equations as in §6. With affine finitely presented values this is exactly Statement A. With affine finite-type values the same construction is valid by §4, or by applying B to the category of affine finite-type schemes, which has effective Zariski descent.

Thus C holds as stated and in the stronger affine finite-type form, locally on arbitrary S and with one global order on quasi-compact S.

### 10.6 Finite locally free module values

Suppose the values are finite locally free modules and the formal comparisons are linear. Over an affine open on which the standard-disk value M is free of finite rank, its G_∞-action is described by finitely many matrix entries in H_∞. They all lie in some H_n. The action equations descend by the same injectivity or scheme-section argument. The resulting action remains linear, since it was constructed by those matrix entries; its inverse is supplied by the group law.

An arbitrary base has a cover by such affine trivializing opens. A quasi-compact base has a finite subcover, so the maximum of their orders works. Agreement on overlaps again follows after pullback to G_∞, without requiring quasi-compact overlaps. The formal-completion argument of §10.5 then proves the module-valued order assertion. Equivalently one can use the affine vector bundle associated to M, apply the finite-type lemma, and check the linearity equations after the same detecting pullback.

Formal locality is essential to this proof's starting point: it produces an action of **all** formal changes of coordinates through their universal parameter scheme. Bare étale naturality is not asserted here to provide that action or its finite-order consequence.

## 11. The unaugmented dual-number counterexample

Work over k=F_2, and let A be an arbitrary k-algebra. Every A-algebra map A[v]/v²→A[v]/v² sends

\[
 v\longmapsto a v+b.
\]

The relation v²=0 is preserved precisely when b²=0, since 2=0. The map is invertible precisely when a is a unit: as an A-linear map its matrix on the basis 1,v has determinant a, and the inverse affine formula has the same permitted shape. Thus the unaugmented automorphism scheme is

\[
 \operatorname{Spec} k[a,a^{-1},b]/(b^2).
\]

Use **geometric composition** of the transformations v↦av+b. Its group law is

\[
 (a,b)(c,e)=(ac,ae+b).
\]

The marked-point preserving subgroup is b=0, namely G_m. The subgroup a=1 is α_2, whose T-valued translations are all b∈Γ(T,O_T) with b²=0.

There are two left actions of this geometric group H on A^1:

\[
 (a,b)\cdot v=av+b,\qquad (a,b)\star v=av.
\]

Their restrictions to G_m coincide. They cannot be H-equivariantly isomorphic. In the second action α_2 acts identically. If an H-equivariant isomorphism u from the first line to the second existed, equivariance and cancellation of u would force every α_2 translation to act identically in the first action. But on the universal nonreduced test Spec k[b]/b² the map of coordinate algebras is v↦v+b, which differs from the identity because b is nonzero. This proves inequality of action morphisms, even though all geometric points of α_2 have b=0.

For a right G_m-torsor P, extending the structure group gives P_H=P×^(G_m)H. For every left H-object V there is a canonical identification

\[
 P_H\times^H V\cong P\times^{G_m}(V|_{G_m}),
\]

obtained by [p,h,v]↦[p,hv]. Hence the two nonisomorphic H-objects above give identical associated objects from P_H. More specifically, the identity between their restricted G_m-objects is a morphism after this construction but is not induced by an H-equivariant morphism. Thus the proposed classification using all H-actions fails full faithfulness. Its defect is not visible from geometric points of H.

**Algebra-composition variant.** If H is instead defined as the group of algebra automorphisms with multiplication g∘h, its coefficient law is

\[
 (a,b)\cdot_{\rm alg}(c,e)=(ac,e+cb),
\]

which is the opposite law. For that convention the displayed affine transformations are right actions. The corresponding left actions are

\[
 v\longmapsto a^{-1}(v-b),\qquad v\longmapsto a^{-1}v.
\]

They have the same restriction to the augmented subgroup and the same α_2 obstruction. Taking the opposite group, or using these inverse formulas, is the smallest precise convention correction. The packet's explicit description by geometric transformations supports the first convention.

## 12. Why effective descent in B is necessary

Over Q, let Φ(T) be the full category of T-schemes isomorphic to A^1_T. Pullback preserves this condition, so it defines the stated fibred category. Take d=n=1, ξ=A^1_Q, and the weight-one left G_1=G_m-action a·v=av.

The order-one coordinate frame is a coframe: p sends the generator t to an element of Ω^1_(X/Q) forming a basis. The associated line is identified with Tot(Ω^1_X) by

\[
 [p,v]\longmapsto v\,p(t).
\]

This is compatible with the contracted-product relation because p a sends t to a p(t).

For X=P^1_Q, use coordinates t and s=1/t. On the overlap,

\[
 ds=-t^{-2}dt.
\]

Thus Ω^1_X is the line O(−2), and it is nontrivial. One can verify nontriviality directly without a Picard-group calculation: a global basis would restrict to a unit multiple of dt on A^1_t and a unit multiple of ds on A^1_s. The only units of Q[t] and Q[s] are nonzero constants, which cannot satisfy the transition equation with −t^(−2).

Its total space is not isomorphic to A^1_X even if an isomorphism is not required to preserve zero. Under any X-isomorphism, the zero section would map to some section of A^1_X. The normal bundle of the zero section of Tot(Ω^1_X) is Ω^1_X. The ideal of any section v=f in A^1_X is locally generated by v−f, giving normal bundle O_X. An isomorphism preserves normal bundles, contradicting the nontriviality just proved.

The local affine-line objects and their transition isomorphisms therefore form a valid Zariski descent datum in Φ, but the resulting scheme does not belong to Φ(X). Effective object descent fails. The associated construction cannot be defined in that fibred category for this equivariant object, so B genuinely needs an effectiveness hypothesis.

## 13. The infinite frame bundle without a finiteness hypothesis

Let d=1 over Q. Define

\[
 P_\infty(X/T)=\varprojlim_rP_r(X/T).
\]

Every P_r is affine over X, so the inverse limit is represented by the relative Spec of the filtered colimit of their coordinate algebras. On a single étale coordinate chart, all frame trivializations are compatible and the limit is

\[
 U\times G_\infty
 =\operatorname{Spec}_U\mathcal O_U[a_1,a_1^{-1},a_2,a_3,\ldots].
\]

This proves representability and affineness. It is not of finite type in general: over Q, any finite list of polynomials in this ring uses only finitely many of the independent a_i, and therefore cannot generate the remaining variables. In particular it is not finitely presented.

The compatible finite-order comparison maps induce its étale and arbitrary-base-change naturality. Its formal-disk extension is the formal-coordinate frame torsor

\[
 \operatorname{Isom}_{\mathrm{aug,cont}}
   (\mathcal O_T[[t]],\mathcal O_D).
\]

Local coordinates identify it with G_∞×T. The same coordinate transition gluing makes it an affine scheme, and the construction commutes with base change. Applied to the diagonal formal disk it gives exactly P_∞(X/T).

It has no finite pointed order. Fix n≥1 and take A=Q[ε]/ε², T=Spec A, X=Y=A^1_T, with both sections zero. Let f be the identity and let

\[
 g(t)=t+\varepsilon t^{n+1}.
\]

This is an actual pointed polynomial automorphism, with inverse

\[
 g^{-1}(t)=t-\varepsilon t^{n+1}.
\]

Both are étale, and f and g have equal nth infinitesimal maps. The inverse formula is exact because every remaining substitution correction has a factor ε². Yet on the infinite frame scheme at zero, the comparison for g sends the identity frame to the distinct frame g^(-1). In coordinate functions, if a frame is p(t)=Σ_(j≥1)a_jt^j, the comparison is g^(-1)∘p, and its coefficient of t^(n+1) is

\[
 a_{n+1}-\varepsilon a_1,
\]

whereas the identity comparison leaves it a_(n+1). Since a_1 is invertible and ε is nonzero in A, these are different ring maps. This is a complete scheme-theoretic witness.

For n=0 use g(t)=(1+ε)t, whose inverse is (1−ε)t. The zeroth pointed map is unchanged, while the linear coefficient of the frame comparison changes from a_1 to (1−ε)a_1. Thus zero-locality fails too.

All these witnesses become identity changes after passage to geometric points of the parameter scheme T. They exhibit precisely why a proof based solely on geometric points would miss part of the required locality condition. Over Q itself one may also use t↦t+t^(n+1) on an étale neighborhood of zero for n≥1, but that additional reduced witness is not needed.

## 14. Why a global boundedness hypothesis cannot be omitted

Let

\[
 S=\coprod_{m\geq1}S_m,
 \qquad S_m=\operatorname{Spec}\mathbb Q,
\]

and fix d=1. Every S-scheme T, and every X/T, decomposes into the open-and-closed inverse images T_m and X_m. Define the value on X/T to be the X-scheme whose restriction to X_m is the order-m frame torsor P_m(X_m/T_m). Define all comparisons componentwise. The corresponding formal-disk extension on component m is the order-m frame object of that disk, equivalently the truncation of its formal-coordinate torsor. These definitions are compatible with every base change because a morphism over S preserves the component label.

Every value is affine over X: this is local on X and holds on each X_m. It is locally finitely presented on X for the same reason. Since an affine morphism is quasi-compact and quasi-separated, the morphism is in fact **finitely presented**, not merely locally finitely presented. There is no requirement that one choose a uniform number of coefficient generators over all the disjoint base components.

For an explicit equivalent verification, every affine open W⊂X is quasi-compact. Its intersections with the open-and-closed components cover it, so only finitely many are nonempty. On these finitely many pieces, the orders m are bounded, and the resulting affine morphism over W is finitely presented. This argument concerns affines in the target and does not assert that X or S is quasi-compact.

There is nevertheless no common finite order. Given n≥1, choose m>n and work over the mth component with T=Spec Q[ε]/ε². The two maps id and t↦t+εt^(n+1) used in §13 have the same nth jet, while their action on the order-m frame distinguishes the coefficient of degree n+1. For n=0 the same linear nilpotent perturbation as above works on any component. Therefore the global assignment fails n-locality for every finite n.

This counterexample satisfies the finite-presentation hypothesis of C and fails its quasi-compactness hypothesis. It also applies to the stronger affine finite-type variant. A linear version is obtained by taking the underlying finite locally free module R_(1,m) on component m with its natural formal coordinate action, or the corresponding principal-parts module on X_m; its rank m+1 is locally finite, and the same kernel elements act nontrivially when m>n.

## 15. Exact scope and final checks of the reconstructed claims

1. **A:** the action is obtained from the naturality data over G_n, and its laws are obtained over G_n×G_n. The associated comparison is obtained over X using its universal point. No inference from geometric points occurs.
2. **Composition:** c_f is covariant in geometric maps; G_n uses algebra composition; the left action is C^(-1). The induced frame map is α_f^(-1)∘p. These two inversions are consistent and recover the given action.
3. **B:** the proof uses only coordinate torsors that are Zariski locally trivial and exactly the effective descent stipulated for Φ. Its fibres may be ordinary categories rather than groupoids.
4. **C:** formal locality supplies the universal algebraic G_∞-action. Affine finite type suffices to factor it. A quasi-compact base provides a finite maximum; non-quasi-compact intersections create no difficulty.
5. **Zero cases:** d=0 gives order zero for every natural bundle. For d>0 and n=0, pointed zero-locality forces a pullback from S. The higher-to-zero group fibre retains its GL_d factor.
6. **Nonseparatedness:** every infinitesimal construction is made in a closed-diagonal open neighborhood and then identified by its support; étale coordinates prove all required finite-flat and arbitrary-base-change properties.
7. **Boundary examples:** the unaugmented α_2 obstruction and the infinite-frame obstruction are verified over nonreduced tests; the P^1 line example fails effective descent; the disjoint-base example is genuinely affine and finitely presented over every X.

No replacement of A, B, or C is required beyond making the stated composition conventions explicit. The only strengthening is the proved affine finite-type variant of C, with its local and global formulations. The smooth-manifold analogue is not used.

**End of original reconstruction.** Any modifications, corrections, independent verification, calculations, or later source exposure must be recorded in a separate audit, leaving this original unchanged after sealing.
