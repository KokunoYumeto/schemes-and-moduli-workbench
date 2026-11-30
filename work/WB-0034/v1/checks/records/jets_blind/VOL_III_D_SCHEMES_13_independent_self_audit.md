# Paper XIII — separate post-preservation self-audit

**Auditor:** the same GPT-6 Astra reconstruction worker; ChatGPT Pro mode, effort setting not exposed.  
**Audit date:** 29 November 2026.  
**Original:** `VOL_III_D_SCHEMES_13_original_reconstruction.md`.  
**Original SHA-256:** `bd7ab14ed0d976752e0236dc952007da2e87eb5c6fb6617319b5cbf41a28f941`.  
**Original seal:** 2026-11-29T23:09:13.539669Z, mode 0444, 44,068 bytes.

## 1. Audit status, independence, and scope

I revisited every main argument and every supplied boundary test after sealing the complete original. I found **no substantive mathematical error requiring repair**. The original remains unchanged and read-only. This audit supplies expanded verification of several compressed steps, identifies convention-sensitive points, and records exact computation inputs, outputs, and all subsequent source exposure.

The original was reconstructed without consulting any target proof or external mathematical source. This audit is **source-assisted after preservation**: four primary-source Stacks Project pages were opened to verify standard facts about diagonals, étale coordinates, infinitesimal lifting, and finite presentation. Their proofs were visible in the returned excerpts. Accordingly, the audit is not represented as a second wholly blind proof. No external classification theorem, formal finite-order theorem, target manuscript, source/returns record, source-auditor record, or another worker's proof was opened.

The two statement-only additions received before sealing—affine finite-type values and the local/global scope—are part of the original reconstruction's declared input. The post-seal parent messages supplied no target proof; they asked for preservation details, precise check counts, and proper labeling of the optional module-valued consequence.

The conclusions remain:

- A holds with the inverse action dictated by algebra versus geometric composition.
- B holds with effective Zariski descent for objects and morphisms; no stronger descent topology is used.
- C holds and strengthens to affine finite-type values. Order exists locally on arbitrary S and has one global bound when S is quasi-compact.
- No quasi-separatedness, noetherian, or reducedness hypothesis is concealed.
- All four counterexample mechanisms requested in the packet work, with the unaugmented action convention made explicit.
- The module-valued non-quasi-compact example is an **additional independently reconstructed optional consequence**. It is not asserted to occur in, or to have been supplied by, the target source.

## 2. Definitions and quantifiers rechecked

### 2.1 Parameter bases and scheme equality

The locality condition is used over arbitrary parameter schemes, not only over fields. There are two decisive choices of parameter:

1. G_n and G_n×_S G_n, to construct the action and prove its multiplication law as equalities of morphisms;
2. U itself, for a coordinate open U⊂X, to compare maps over the whole base U by centering at its diagonal section.

Neither use can be replaced by checking geometric points. In particular, a coefficient that is nilpotent on U remains present in the transition g:U→G_n and in the pointed comparison. The original's chart argument establishes equality of U-scheme maps, which is exactly what is needed to glue the bundle isomorphism.

All changes of parameter base in these constructions are permitted by the problem: G_n→S, G_n×G_n→S, U→T, and arbitrary later T'→T are S-morphisms. The source schemes used after centering are smooth of the same pure relative dimension d. Restricting to a neighborhood of a section is allowed by the locality definition.

### 2.2 Chosen comparison direction

The original consistently chooses c_f:F_X→f*F_Y. Reversing all specified comparison isomorphisms at the outset would give an equivalent presentation, but mixing the two directions would be an error. With the chosen direction:

\[
 c_{h\circ f}=f^*c_h\circ c_f,
 \qquad \phi_{gh}=\phi_h\circ\phi_g,
 \qquad C(gh)=C(h)C(g),
 \qquad a(g)=C(g)^{-1}.
\]

Thus a(gh)=a(g)a(h). The audit verified these as equations of families, not only equations at individual group elements.

### 2.3 Zero and empty cases

For d=0, the structural map X→T itself is an allowed étale comparison between dimension-zero objects. It forces F_X to be pulled from F_(S/S); no separate locality assumption is required. For n=0 and d>0, all centered charts have the same zeroth pointed infinitesimal map, so their trivializations agree. This forces a pullback from S, with its complete comparison data.

If S is empty, all scheme-valued assertions are vacuous and n=0 can be chosen. This is an innocuous edge convention when the finite-cover proof writes a maximum of finitely many local orders. It does not change any substantive statement. Empty source opens similarly create no difficulty; in B the usual effective-descent convention includes the empty covering of the empty scheme.

## 3. Coordinate groups and frame representability

An augmented endomorphism of A[t_1,…,t_d]/(t)^(n+1) is determined by the images of the variables in the augmentation ideal. Invertibility of its linear part is sufficient over any ring: degree-by-degree inversion uses only the inverse of that matrix. No division by factorials, residue-field argument, or characteristic-zero hypothesis enters this construction. If one constructs left and right inverses separately by the recursion, they coincide by composition, making the two-sided assertion explicit.

The number of monomials of degrees 1 through n is binomial(d+n,d)−1. Removing the d linear monomials and taking d variable images gives the original higher-coefficient dimension. The truncation map merely forgets independent variables as a scheme map. The group law need not split, and the original correctly avoids claiming otherwise.

At infinite order, H_∞=H_n[higher coefficients] for n≥1. Setting those coefficients to zero is an algebra retraction and gives a section s_n:G_n→G_∞ of the projection q_n:G_∞→G_n as a map of schemes. It does not give a group section: composing two polynomial substitutions can create terms above degree n. The audit checked that no argument uses it as a group homomorphism.

The full formal group represents all continuous augmented automorphisms on every parameter scheme because compatible finite truncations give exactly a power series substitution with invertible linear part. Over a nonreduced base the coefficients are arbitrary sections of the structure sheaf, and are not determined by geometric fibres. The representation and the faithfulness of the coefficient inclusion retain them.

## 4. Nonseparated principal parts: expanded verification

### 4.1 Diagonal neighborhoods

The original constructs D as the union of U×_T U for affine source opens mapping to affine base opens. On each such target open the diagonal is closed, and the local descriptions agree; hence the diagonal is closed in D. This agrees with the general immersion statement for diagonals of scheme morphisms, with no separation hypothesis (The Stacks Project Authors, n.d.-d, Lemma 26.21.2).

The nth thickening in D is supported on the diagonal. If D' is another choice, D∩D' contains its complete underlying topological space; an open restriction containing that space is the whole thickening. The identifications on intersections are unique and compatible. Thus the construction is independent of the chosen closed-diagonal neighborhood.

### 4.2 A direct infinitesimal proof of the coordinate algebra

The original's formal-étale argument can be expanded as follows, independently of a general theorem about principal parts. Fix an étale q:U→A^d_T. Over U, put

\[
 E=U\times_T U,\qquad D_0=U\times_T\mathbb A^d_T,
\]

and let E→D_0 be id×q. It is étale. The diagonal U→E maps to the graph of q in D_0. Let J_n be the nth thickening of that graph. Its algebra over U is explicitly O_U[t]/(t)^(n+1), using differences of coordinates.

Formal étaleness gives a unique lift J_n→E extending the diagonal and lying over D_0. Since its reduction lies on the diagonal, the diagonal ideal in E pulls into the nilpotent graph ideal in J_n. Its (n+1)st power therefore pulls to zero. The lift factors through the nth diagonal thickening E_n. In the other direction E_n→D_0 factors through J_n, because graph-difference coordinates vanish on the diagonal.

The two maps E_n⇄J_n are inverse. Their composite on E_n, regarded as a map into E over D_0, agrees with the identity on the reduction; formal-étale uniqueness gives equality. The composite on J_n is already forced to be the identity by its map to the ambient graph thickening. Every lift lands in any chosen open neighborhood of the diagonal because its underlying topological image lies there.

The formal-étale uniqueness statement is valid for nonaffine tests as well as affine tests, by unique gluing, and iterates from square-zero to arbitrary nilpotent thickenings (The Stacks Project Authors, n.d.-a, Lemma 37.8.2). This verifies the step over arbitrary parameter schemes.

### 4.3 Base change and pointed neighborhoods

The displayed coordinate algebra directly commutes with arbitrary base change. In particular, no false general assertion about tensor products preserving arbitrary powers of arbitrary ideals is needed. Pulling the algebra to a section x gives the nth neighborhood of x, again by centered coordinates. This justifies both the fixed-order locality check and the comparison between the formal diagonal disk and the completion along a section in C.

Smoothness supplies the required coordinate charts on Zariski opens of X, not a hypothetical étale cover by affine spaces. The distinction was checked against the precise coordinate lemma (The Stacks Project Authors, n.d.-b, Lemma 29.37.21). With pure relative dimension d, the number of coordinate directions is the stipulated d.

The frame scheme is locally G_n×U and therefore is affine and finitely presented over X. Its right action is p∘g. An étale f induces an algebra isomorphism α_f:f*P_Y→P_X, so a frame on X is carried to α_f^(-1)∘p on Y. This is the correct comparison direction and does not require separatedness of f.

## 5. Fixed-order reconstruction rechecked in full

### 5.1 The universal polynomial representative

For n≥1 the universal truncated substitution has degree-at-most-n polynomial representatives with zero constant term. The Jacobian determinant at zero is invertible by definition of G_n. Restriction to its invertibility open produces an étale map containing the entire zero section, including over nonreduced points. That open is defined universally and pulls back correctly along every T→G_n.

Evaluating naturality at this zero section gives C as an actual isomorphism of ξ_(G_n), not an abstract family on sets of points. Its inverse is also a morphism because it is the inverse of a specified isomorphism. Composition of representatives is compared with the representative of gh only after restricting to a common étale neighborhood. Their nth jets agree by algebra substitution, so the stated locality hypothesis applies exactly. This establishes the multiplication law without silently assuming that a truncation lifts to a global polynomial automorphism.

### 5.2 Centering at the universal point

For q:U→A^d_T, the map Q(x,z)=q(z)−q(x) on U×_T U is étale over U: it is the base change of q followed by translation. Its diagonal section is sent to zero. The source value along the diagonal is F_(U/T), by the given base-change and restriction comparisons; the target value is ξ_U. Therefore θ_q is a map over U itself.

For another chart r, the frame equality p_r=p_q g is exactly the equality of nth pointed maps between R(x,z)=r(z)−r(x) and φ_g(Q(x,z)). Both have the same source, target, and section. Their pointed comparisons give

\[
 \theta_r=a(g)^{-1}\theta_q.
\]

This is the entire reason the weak-looking pointed hypothesis controls the global bundle. It uses a universal parameter scheme that is already available in the allowed base-change class. No reconstruction from values on closed points is attempted.

### 5.3 Gluing and triple overlaps

If p_r=p_q g and p_s=p_r h, then p_s=p_q(gh). The two-step change of trivialization is

\[
 \theta_s=a(h)^{-1}a(g)^{-1}\theta_q
          =a(gh)^{-1}\theta_q.
\]

Thus the inverse transition matrices satisfy the cocycle in the required order. The map [p_q,v]↦θ_q^(-1)(v) respects the relation (p g,v)~(p,a(g)v). These checks validate both the local descent data and the global isomorphism.

For an étale f:X→Y, choosing a target chart r and source chart r∘f reduces the compatibility assertion to the stated composition and interchange laws on their centered diagrams. In those trivializations both constructions give the same identity comparison on ξ. Arbitrary base changes pull back those diagrams. Consequently the reconstructed isomorphism is natural for the entire specified class of maps, not just for chart changes.

### 5.4 Morphisms and the inverse functors

For a natural transformation u, evaluating its commutative square at the universal pointed map gives C' u=u C. Inverting C and C' yields a' u=u a without inverting u itself. Thus this works for noninvertible morphisms and later for ordinary categorical fibres.

Centering a chart shows the whole transformation is uniquely recovered from its value on ξ. Conversely equivariant maps glue. Finally, on an associated bundle the comparison at φ_g sends the standard frame to p_0g^(-1), so it acts on ξ by a(g)^(-1). Inversion in the reconstruction recovers the original a. This verifies the full equivalence, including its convention-sensitive inverse, rather than only its object classification.

As a quick consistency check, in dimension one the natural cotangent comparison for t↦at is multiplication by a^(-1) in the chosen source-to-pulled-target direction. The recovered left action is multiplication by a, exactly the weight-one action used in the P^1 example.

## 6. The categorical target

Every gluing used in B takes place on a Zariski chart cover of X. Local objects are pullbacks of ξ, and all gluing arrows come from its universal action. Effective object descent produces the object; descent for morphisms makes maps unique and permits the local verifications to imply global equalities. No step asks for a quotient object in Φ or for effective descent along G_n→S.

The category need not be a groupoid. Comparison and action arrows are isomorphisms, but a natural transformation can be arbitrary. The intertwining argument in §5.4 remains valid for such arrows. The effective-descent hypothesis must include the ordinary uniqueness and gluing assertions for morphisms, not only existence of objects in isolation; this is precisely the formulation supplied in the packet.

The affine finite-type category used for the strengthened C has the required Zariski descent: affine objects descend via quasi-coherent algebras, and the property of being of finite type is checked locally on the target. This is a legitimate instance of B and does not retain the finite-presentation restriction from A by accident.

## 7. Formal locality and the finite-type lemma

### 7.1 Why the formal action is algebraic

The hypothesis includes every parameter scheme T/S. In particular it includes T=G_∞ and its universal formal automorphism. The functor therefore supplies an automorphism over G_∞, which is by definition an algebraic family of automorphisms of the standard-disk value ξ. Base-change compatibility identifies every tested formal coordinate change with its pullback. This would not follow merely from a collection of actions on geometric fibres or from an assumption restricted to a smaller class of parameter schemes.

The value ξ agrees with 0*F_(A^d_S/S): centered coordinates identify the diagonal completion of affine space with the standard formal disk over affine space, and restriction to zero supplies the identification. This also aligns the action from formal locality with the action reconstructed in A whenever a finite order is available.

### 7.2 Finite generation versus finite presentation

The original's strengthening is valid. Over Spec A, take B=A[b_1,…,b_r] with a possibly infinitely generated relation ideal. A coaction sends each b_i to an element of H_∞⊗_A B. Only finitely many group variables occur in this finite list, so there is one stage n containing every image.

The possible infinite relation set is the point requiring care. The map

\[
 H_n\otimes_A B\longrightarrow H_\infty\otimes_A B
\]

is injective even if B is not flat: the algebra retraction obtained by zeroing higher coefficients tensors to a retraction. Therefore every relation vanishing at infinity already vanishes at stage n. All relations descend simultaneously, without selecting a finite generating subset. This is stronger than a general limit theorem for finitely presented targets and uses the specific split coefficient system.

One can see that the strengthening has nonvacuous scope on nonnoetherian bases. Let A=Q[x_1,x_2,…] and B=A[z]/(x_i z:i≥1). The algebra B is of finite type but not finitely presented over A: the displayed ideal cannot be generated by finitely many of its elements, because those elements involve only finitely many x_i and a fresh x_jz survives after those finitely many variables are set to zero. Scaling z by the linear coefficient gives an action that factors through G_1 despite the infinite relations. This example is an additional illustration reconstructed during the audit; it is not needed for the proof or attributed to the target source.

### 7.3 Descent of the action equations

Factoring a morphism is not by itself enough; it must still be an action. The original checks the unit at the identity section. For multiplication it pulls the two proposed maps back along q_n×q_n×id. There they agree by the G_∞ action law and the fact that q_n is a group homomorphism. Equality descends because this map has a scheme section. The section itself need not preserve multiplication. This cleanly separates the two roles and validates the original argument.

No finite-presentation approximation theorem, no noetherian limit theorem, and no quasi-separated global descent theorem are required.

### 7.4 Local and global orders

Every affine open in an arbitrary S supports one finite stage by the lemma. On quasi-compact S a finite affine cover gives a maximum. After promoting the actions to that stage, they agree on every overlap because pullback along the same split projection detects equality there. The overlap can be non-quasi-compact. Ordinary Zariski gluing then constructs the global action.

This verifies the claimed absence of a quasi-separatedness hypothesis. Quasi-compactness is used only for a finite maximum, and the disjoint-component counterexample shows that this use cannot generally be suppressed.

### 7.5 Recovering pointed locality

The pullback of the diagonal formal disk along a section x is the formal completion along x, because the finite principal-parts algebras pull back correctly at every order. Formal-disk compatibility identifies its value with x*F_X and its arrows with the prescribed pointed comparisons.

After choosing formal coordinates locally on the parameter base, two pointed étale maps with the same nth jet differ by a formal automorphism in ker(G_∞→G_n). The factored action kills that entire group functor, including nilpotent-valued elements. Therefore the comparisons are equal as morphisms, and the equality glues. This establishes exactly the required locality after every base change.

The proof only needs standard disks and completions of smooth schemes along sections, all of which have local centered coordinates. Thus it does not hide a noetherian interpretation of formal schemes; it can be read in terms of their compatible nilpotent thickening systems over arbitrary schemes.

### 7.6 Linear values

For a finite locally free module, an affine trivializing open gives finitely many action-matrix entries. They lie in a common stage, and the equations descend by the same split injection. Linearity is retained directly in the matrix construction. A finite trivializing cover exists on a quasi-compact base, while arbitrary bases give local orders. No globally fixed module rank is needed by the supplied statement.

## 8. Boundary counterexamples independently checked

### 8.1 The unaugmented dual numbers

Over characteristic two, the universal unaugmented automorphism has v↦av+b, a invertible, b²=0. The geometric group law is (a,b)(c,e)=(ac,ae+b), while the algebra-composition law is (ac,e+cb). These laws are different, despite agreeing on the one-dimensional augmented subgroup.

For the geometric convention, the two actions av+b and av restrict identically to G_m. On α_2 the second is trivial and the first is translation. An equivariant isomorphism would allow cancellation and force the first α_2-action to be identity. Its universal pullback sends v to v+b over k[b]/b², so this is impossible. The test uses nonreduced parameters and detects a distinction invisible in geometric points.

For complete consistency with the **actual** unaugmented algebra-frame torsor, take H with algebra composition and use the inverse affine actions a^(-1)(v−b) and a^(-1)v. The inclusion of the augmented algebra group is then literal, and the unaugmented frame torsor is its extension of structure group. Alternatively, using geometric H requires inverting the augmented inclusion when one identifies this extension with the geometrically interpreted frame torsor. Either convention yields the same loss of fullness because the two restrictions still coincide. This elaborates, rather than repairs, the algebra-composition variant already written in the original.

The identification (P×^G H)×^H V≅P×^G(V|G) shows exactly what is lost: the identity morphism between the two restricted objects is present after association but is not H-equivariant before association. It is a failure of full faithfulness, not merely a difference in terminology.

### 8.2 Failure of effective descent on P^1

The weight-one action associates the coframe torsor to Tot(Ω^1_X), because [p,v] maps to v p(t). On the two standard charts of P^1, ds=−t^(-2)dt, so the line is nontrivial. A basis would require nonzero constant units on both affine charts, incompatible with that transition.

The argument using normal bundles rules out an X-isomorphism of its total space with A^1_X even if zero sections are not prescribed. Every section of A^1_X has trivial conormal and normal line; the zero section of Tot(Ω^1_X) has normal Ω^1_X. This avoids the unjustified shortcut that an isomorphism of total spaces must preserve their distinguished origins.

The fibred full category of trivial affine lines is closed under pullback but not effective Zariski descent. The proposed object has a genuine local descent datum whose unique scheme descent is outside that subcategory.

### 8.3 Infinite frames

Compatible chart trivializations identify the inverse limit with Spec O_U[a_1,a_1^(-1),a_2,…]. Thus representability and affineness are established independently of a formal ind-object interpretation. It is not of finite type: finite generator candidates involve only finitely many independent variables.

For each n≥1, the automorphism t+εt^(n+1) over Q[ε]/ε² has the exact inverse t−εt^(n+1), agrees with identity modulo t^(n+1), and changes the (n+1)st frame coefficient by −εa_1. For n=0, (1+ε)t changes the first coefficient by −εa_1. These differences are nonzero in the actual coordinate ring. The natural comparison uses inverse pullback on frames, so the sign agrees with the original convention. This establishes failure of every finite order, including on tests whose geometric reductions cannot see the perturbation.

The formal-disk extension is the continuous-coordinate frame torsor, locally represented by the same affine group. It recovers the inverse-limit frame bundle on diagonal completions and is compatible with parameter changes.

### 8.4 Non-quasi-compact base, with genuinely finitely presented values

On the disjoint union of rational points indexed by m, assigning order m componentwise is compatible with all base changes over S. Each formal-disk value is a finite-order coordinate-frame object on its component.

The global map to each X is affine and locally finitely presented, so it is quasi-compact, quasi-separated, and locally finitely presented; therefore it is finitely presented. This is the standard definition, including the quasi-separated condition (The Stacks Project Authors, n.d.-c, Definition 29.22.1). Equivalently, an affine open in X meets only finitely many of the disjoint open components, so its local coefficient orders have a finite bound. A bound need not exist across all affines of the non-quasi-compact X or S.

For any proposed n, a component m>n retains the nonzero coefficient of the same nilpotent perturbation. Thus the example really contradicts a uniform-order conclusion without a global boundedness hypothesis while satisfying the finite-presentation condition.

The original's linear version, using R_(1,m) or the corresponding principal-parts module on component m, is valid as an **optional independently reconstructed consequence**. Its locally finite rank is m+1 and its order is unbounded. This observation is not presumed to have been present in any target text.

## 9. Exact calculation record

The preserved source script is `VOL_III_D_SCHEMES_13_exact_checks.py`. Its full machine-readable output is `VOL_III_D_SCHEMES_13_exact_checks_results.json`. The run completed at **2026-11-29T23:12:53.701985Z** using SymPy 1.14.0.

There are **38 checks: 35 mathematical/sign/coefficient checks and 3 preservation/integrity checks**. All passed. The three integrity checks are the original hash before computation, the absence of write bits, and the original hash afterward.

The 35 mathematical checks comprise:

| Family | Count | Input and exact assertion |
|---|---:|---|
| Nilpotent pointed substitutions, n=1,…,6 | 24 | Both inverse compositions for t±εt^(n+1), identity nth jets, and the exact coefficient a_(n+1)−εa_1 |
| Zero-order boundary | 2 | Inverse of (1+ε)t and its nontrivial linear coefficient |
| Noncommuting two-variable substitutions | 3 | g=(x+y²,y), h=(x,y+x²), total degree at most 3; correct algebra/geometric order and its two coordinates |
| Noncommuting matrix inversion | 2 | (GH)^(-1)=H^(-1)G^(-1), while the reversed product differs |
| Characteristic-two unaugmented actions | 4 | Correct geometric action law, failure under the algebra law without inversion, nonzero α_2 translation, and preservation of the dual-number relation |

The two-variable calculation gives

\[
 (g\circ h)(x,y)=(x+y^2,\;y+x^2+2xy^2)\pmod{(x,y)^4},
\]

where algebra composition means substituting g into the images of h. Reversing the composition gives (x+y²+2x²y,y+x²). This is an exact noncommuting check of the convention, not a one-dimensional test where some errors could be hidden by commutativity.

For the unaugmented formulas, the discrepancy between naïvely using av+b as a left action and algebra composition is, in characteristic two,

\[
 (a+1)e+(c+1)b.
\]

It is not zero in the universal coefficient ring. The inverse formulas in the original eliminate this discrepancy.

These finite computations test signs, order, and explicit witnesses. They are not claimed to prove the general classification, descent, representability, or finite-type factorization; those conclusions rest on the arguments audited above. No additional mathematical tests were run after these checks passed.

Artifact SHA-256 values recorded before audit sealing:

- Script: `f01748022e57b0e1e1f37f7323e814aeaa1e9dec1aeba57b0b010744103b6370`.
- Results: `58483480774434e86c7d02abf188c881ffeaf5c6663ca3f4aa2b15fef8e97782`.
- Source-exposure log: `7fddbdd02e3f505551d41b839c4e5a5e096f3e4c014f06bea751c44d41ff2779`.

## 10. Complete post-preservation external-source exposure

The machine-readable record is `VOL_III_D_SCHEMES_13_post_seal_source_exposure.json`. It preserves the exact search strings, returned source identifiers, URLs, which items were opened, returned line windows, and the purpose of each source. All web operations occurred after the original was sealed and reported to the parent, and before the local clock reading 2026-11-29T23:11:26Z. Per-call UTC timestamps were not captured, so only this actual interval is recorded.

There was **one batched search operation**, using three queries restricted by their text to the Stacks Project:

1. `site:stacks.math.columbia.edu diagonal morphism schemes immersion locally closed diagonal locally separated`
2. `site:stacks.math.columbia.edu affine morphism locally finite presentation finite presentation quasi compact quasi separated`
3. `site:stacks.math.columbia.edu smooth morphism etale affine space coordinates formally etale infinitesimal`

That operation exposed snippets from these ten pages:

| Tag | Returned title | Subsequent use |
|---|---|---|
| [04XQ](https://stacks.math.columbia.edu/tag/04XQ) | Properties of diagonals | Incidental snippet only; not relied upon |
| [02X3](https://stacks.math.columbia.edu/tag/02X3) | Separation conditions on algebraic spaces | Incidental snippet only; not relied upon |
| [01KH](https://stacks.math.columbia.edu/tag/01KH) | Separation axioms | Opened to check the scheme-diagonal fact |
| [01TO](https://stacks.math.columbia.edu/tag/01TO) | Morphisms of finite presentation | Opened to check the definition and local/base-change facts |
| [07SP](https://stacks.math.columbia.edu/tag/07SP) | Finite type closed in finite presentation | Incidental snippet only; not relied upon |
| [03XO](https://stacks.math.columbia.edu/tag/03XO) | Morphisms of finite presentation, algebraic spaces | Incidental snippet only; not relied upon |
| [081R](https://stacks.math.columbia.edu/tag/081R) | Lemma 38.31.1 | Incidental snippet only; not relied upon |
| [049R](https://stacks.math.columbia.edu/tag/049R) | Formally smooth morphisms | Incidental snippet only; not relied upon |
| [054L](https://stacks.math.columbia.edu/tag/054L) | Lemma 29.37.21 | Opened to check the precise coordinate-chart statement |
| [02HF](https://stacks.math.columbia.edu/tag/02HF) | Formally étale morphisms | Opened to check arbitrary infinitesimal test schemes |

There was then **one batched open operation** for 01KH, 01TO, 054L, and 02HF. The returned excerpts were respectively lines 0–62, 0–54, 0–83, and 0–73 of those retrieved pages. They included standard-fact proofs. The 054L excerpt also included two comments about phrasing the coordinate lemma. No links in those pages were clicked, and no later web operations occurred.

This disclosure includes incidental snippets that were not used, rather than reporting only the four cited sources. The remaining exposure consisted of my own records, the parent's non-proof status messages, and local symbolic computation. Python and SymPy source code or documentation were not opened.

## 11. References in APA form

The Stacks Project Authors. (n.d.-a). *Formally étale morphisms* (Tag 02HF). In *The Stacks Project*. Retrieved November 29, 2026, from https://stacks.math.columbia.edu/tag/02HF

The Stacks Project Authors. (n.d.-b). *Lemma 29.37.21* (Tag 054L). In *The Stacks Project*. Retrieved November 29, 2026, from https://stacks.math.columbia.edu/tag/054L

The Stacks Project Authors. (n.d.-c). *Morphisms of finite presentation* (Tag 01TO). In *The Stacks Project*. Retrieved November 29, 2026, from https://stacks.math.columbia.edu/tag/01TO

The Stacks Project Authors. (n.d.-d). *Separation axioms* (Tag 01KH). In *The Stacks Project*. Retrieved November 29, 2026, from https://stacks.math.columbia.edu/tag/01KH

## 12. Final audit disposition

The sealed original is mathematically intact. No original paragraph, equation, or conclusion was changed after preservation. The audit's additions are explicit detail, scope clarification, and independent verification. The main strengthening—affine finite type with local order on arbitrary bases and one order on quasi-compact bases—was already proved in the original before any external source was consulted.

The exact symbolic checks confirm the sensitive convention and nilpotent calculations. The external sources verify only standard supporting facts; they neither supply nor replace the reconstructed classification or finite-order argument. The optional module-valued non-quasi-compact observation and the audit's illustrative finite-type/non-finitely-presented algebra remain labeled as independently reconstructed additions, without any claim about their presence in a target source.

**End of separate self-audit.** The audit, its exposure log, and the calculation inputs and results are to be hashed and marked read-only together. The original's hash must be checked once more as an integrity operation during that sealing step.
