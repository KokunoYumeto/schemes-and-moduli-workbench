# Paper 22: independent reconstruction of the complete-local-algebra cover bound

## Scope, identity, and exposure boundary

**Model:** GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime). This is a same-model independent mathematical reconstruction, not a human referee report and not a formal verification.

**Task:** Reconstruct or refute only the third theorem in the isolated statement input, namely the bound

\[
N(E,B,(A_b),n)\leq(n!)^{2h}n^{2D},\qquad D=\sum_{b\in B}d_b.
\]

The statement was supplied in the inherited isolated context from `/workspace/scratch/26bba572f9b0/audit_work/records/p22_statement_only_input.tex`, identified there as 4,237 bytes and SHA256 `e74d64f01b7a90c58444621043075f54d2ebd6e3e5ccca151996dd94b706410b`. I did not independently recompute that input hash. Before freezing, I also read the explicitly authorized amendment `/workspace/scratch/26bba572f9b0/audit_work/records/p22_statement_only_amendment.md`, supplied as 1,301 bytes, SHA256 `273e35a654f1f88b0f945fae920931c2b4793c3c5645d0c3934b3186719df50e`; its relevant addition is to allow a possibly disconnected smooth projective source C with the same bound. I did not independently recompute that amendment hash. I did not open the target manuscript, its PDF, source, abstract, overview, prior referee material, sibling notes, or the parent's reconstruction file. I did not inspect any other paper or any agent-status listing. The complete web-exposure log below records the searches and retrieved texts, including irrelevant snippets and the one unusable PDF extraction. No computational experiment was used.

**Conclusion:** The cover theorem and the amendment allowing disconnected C are both true with exactly the displayed bound. The following proof treats the stronger form and includes arbitrary wild ramification. As usual, a smooth projective curve is of pure dimension one, so every component of a finite map to the connected curve E has positive degree. The principal imported ingredient is the non-Galois local–global lifting proposition of Saïdi (2004, Proposition 1.6). I read that proposition and its proof, and therefore explicitly acknowledge nearest-proof reliance on its formal-patching mechanism. The proof of the counting bound, the common-discriminant argument, and the injectivity of geometric generic specialization below are reconstructed here.

## 1. Imported results and exact hypotheses

The argument uses the following three substantive external results.

1. **Lifting the base curve.** SGA 1, Exposé III, Theorem 7.3 and Corollary 7.4: a smooth proper curve over the residue field of a complete local ring lifts to a smooth proper curve over that ring. In our projective situation Theorem 7.3 supplies a projective lift, since the two degree-two coherent-cohomology obstruction groups vanish for a curve. Apply this with the perfect field \(k\) of characteristic \(p>0\) and the Witt DVR \(R=W(k)\). Verified in the official retypeset SGA 1, arXiv `math/0206203v2`, PDF page 85 (printed page 70; original pagination 85–86), lines 3846–3858 in the browser extraction.

2. **Lifting a cover from prescribed local lifts.** Saïdi (2004, Proposition 1.6, pp. 111–112): let \(R\) be a complete DVR, \(\mathcal X\) a proper flat algebraic or formal \(R\)-curve, and \(Z\) a finite set of closed points of its special fibre. A finite generically separable cover of the special fibre, branched only in \(Z\), lifts to \(\mathcal X\) if its completed covers above \(Z\) have compatible lifts over the corresponding completed local rings. The conclusion prescribes those local lifts. The assertion includes non-Galois covers; the parentheses around “Galois” in the source are substantive. Only existence is used here, not the source's uniqueness wording. The proof uses étale lifting on the complement, formal patching (its Proposition 1.2), and formal GAGA. Verified in the author's published PDF at `https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf`, pp. 110–112, particularly extraction lines 157–199.

3. **Riemann existence.** SGA 1, Exposé XII, Theorem 5.1: for a complex scheme locally of finite type, finite étale algebraic covers and finite étale analytic covers form equivalent categories under analytification. Applied to a smooth projective complex curve with finitely many points removed. Verified in the same SGA 1 PDF, page 266 (printed page 251), extraction lines 14050–14052. Ordinary covering-space monodromy and the polygon presentation of a punctured orientable surface then give the permutation tuples written below.

For genus constancy we use the elementary flat-family Euler-characteristic theorem in its precise official statement: Stacks Project, Lemma 36.32.2, Tag `0B9T`: if \(f:X\to S\) is proper of finite presentation and \(\mathcal F\) is a finitely presented \(\mathcal O_X\)-module flat over \(S\), then \(s\mapsto\chi(X_s,\mathcal F_s)\) is locally constant and commutes with base change. Here \(\mathcal F=\mathcal O_X\), and the base is the connected spectrum of a DVR. The other algebraic steps are proved below or are elementary facts about finite locally free algebras, normalizations, complete DVRs, and proper morphisms. In particular, although a search for Weierstrass division was made, the final proof does **not** import Weierstrass preparation or division: the needed local finite-freeness is shown directly.

## 2. A local lift without any Galois-action lifting problem

Assume for now that \(\operatorname{char}k=p>0\), and set \(R=W(k)\), with fraction field \(K\). The algebraically closed field \(k\) is perfect, so \(R\) is a complete DVR with uniformizer \(p\), residue field \(k\), and fraction field of characteristic zero.

Write each prescribed local algebra as

\[
A_b=\prod_{j=1}^{m_b}A_{b,j}.
\]

Each \(A_{b,j}\) is a complete DVR containing its given coefficient field \(k\), with residue field \(k\); choose a uniformizer \(s_{b,j}\). Expansion in powers of that uniformizer identifies it with \(k[[s_{b,j}]]\). Under this identification the prescribed structure map is

\[
t_b\longmapsto F_{b,j}(s_{b,j}),\qquad
F_{b,j}(s)=\sum_{\nu\ge e_{b,j}}a_\nu s^\nu,
\quad a_{e_{b,j}}\ne0.
\]

Here \(e_{b,j}\) is the degree of the corresponding totally ramified fraction-field extension, and \(\sum_j e_{b,j}=n\). Choose one lift \(\widetilde a_\nu\in R\) of every coefficient, keeping the coefficients below \(e_{b,j}\) exactly zero. Define

\[
\widetilde F_{b,j}(S)=\sum_{\nu\ge e_{b,j}}\widetilde a_\nu S^\nu
=S^{e_{b,j}}U_{b,j}(S),\qquad U_{b,j}(0)\in R^\times.
\]

This gives an \(R[[T_b]]\)-algebra

\[
\mathcal A_b=\prod_j R[[S_{b,j}]],
\qquad T_b\longmapsto\widetilde F_{b,j}(S_{b,j}),
\]

reducing to the given \(A_b\).

Here is a direct proof that a factor is finite free of the required rank. For \(F(S)=S^eU(S)\), with \(U\) a unit, every \(H(S)\in R[[S]]\) has an expansion

\[
H(S)=P_0(S)+F(S)H_1(S),\qquad \deg P_0<e,
\]

obtained by taking \(P_0\) to be the first \(e\) coefficients and dividing the remainder by \(S^eU(S)\). Iterating, and using \(F\)-adic completeness (the ideals \((F)\) and \((S^e)\) agree), gives

\[
H(S)=\sum_{a\ge0}F(S)^aP_a(S)
=\sum_{i=0}^{e-1}h_i(F(S))S^i,
\quad h_i(T)\in R[[T]].
\]

Uniqueness follows first modulo \(F\), and then by division by \(F\) and iteration. Thus \(1,S,\ldots,S^{e-1}\) is a free basis. Consequently \(\mathcal A_b\) is finite free of rank \(n\).

Its source factors are smooth one-dimensional formal \(R\)-discs. Its boundary restriction, obtained by passing from \(R[[T_b]]\) to the \(p\)-adic completion of \(R[[T_b]][T_b^{-1}]\), is étale: its reduction is the étale algebra prescribed by \(A_b\otimes_{k[[t_b]]}k((t_b))\), and the boundary ring is complete with respect to \(p\). Equivalently, the finite module of relative differentials vanishes modulo \(p\), hence vanishes by Nakayama there. This is the compatibility needed for patching to the uniquely lifted étale cover on the complement.

This construction does not lift a group action. In particular it works for arbitrary wildly ramified local algebras, even when their Galois closures or their automorphism actions have lifting obstructions. It is crucial that the theorem counts ordinary degree-\(n\) covers.

## 3. Lift all covers over one fixed base

Use SGA 1 III.7.4 to choose one smooth projective \(R\)-curve \(\mathcal E\) whose special fibre is \(E\). For each \(b\in B\), choose a lift \(T_b\) of the specified parameter \(t_b\) in the completed local ring. Smoothness identifies that ring with \(R[[T_b]]\), compatibly with the prescribed reduction. One way to see the last assertion is to use the map \(R[[T_b]]\to\widehat{\mathcal O}_{\mathcal E,b}\); it reduces to the isomorphism \(k[[t_b]]\to\widehat{\mathcal O}_{E,b}\), and successive lifting modulo powers of \(p\), flatness, and separated completeness give an isomorphism.

For every cover \(f:C\to E\) counted in the theorem, choose isomorphisms between its completed local algebras and the prescribed \(A_b\). Apply Saïdi's non-Galois local–global proposition to the fixed base \(\mathcal E\), the finite set \(B\), and the fixed local lifts \(\mathcal A_b\). It gives a finite cover

\[
\mathcal f:\mathcal C\longrightarrow\mathcal E
\]

whose special fibre is \(f\), whose completed local algebra above each \(b\) is \(\mathcal A_b\), and which is étale on the formal complement of \(B\).

The cover is finite locally free of rank \(n\). This holds after completion at each point of the special fibre, by the explicit bases just constructed and by étaleness elsewhere. The nonflat locus of the finite morphism is closed; its image in the proper \(R\)-scheme \(\mathcal E\) is closed and does not meet the special fibre, so it is empty. The same properness argument applied to the nonsmooth locus of \(\mathcal C/R\) shows that \(\mathcal C\) is smooth over \(R\): it is formally smooth at every special-fibre point, by the local discs and by the étale lifting on the complement. It is projective because it is finite over \(\mathcal E\).

The fixed base has geometrically connected generic fibre. Indeed, after any finite extension \(R'/R\) of complete DVRs, \(\mathcal E_{R'}\) remains smooth, hence regular and flat. A regular noetherian scheme has disjoint irreducible components. Every such component dominates the DVR by flatness and meets the special fibre by properness; that fibre is the connected smooth curve \(E\), since the residue extension is still \(k\). Therefore there is only one component. Passing through all finite fraction-field extensions proves geometric connectedness. Constancy of \(\chi(\mathcal O)\) therefore gives genus \(h\) for \(\mathcal E_{\overline K}\). The source \(\mathcal C\) may be disconnected; nothing in this construction requires otherwise. Its components all dominate the base, and its normal total ring of rational functions is a finite product of fields.

If \(B=\varnothing\), this step is simply lifting the finite étale cover through the infinitesimal thickenings of \(\mathcal E\), followed by formal GAGA; it is also the empty-local-data case of the patching argument. Thus the absence of punctures presents no extra gate.

## 4. A common generic discriminant divisor of degree exactly \(D\)

For a finite locally free algebra, the determinant of its trace pairing gives its discriminant ideal. Formation of the trace matrix, its determinant, and this ideal commutes with every base change. Let \(\Delta_f\) be the discriminant divisor of \(\mathcal f\).

At \(b\), its ideal in \(R[[T_b]]\) is the discriminant ideal of the single fixed algebra \(\mathcal A_b\). Reducing this ideal modulo \(p\) gives

\[
(t_b^{d_b})\subset k[[t_b]],
\]

up to a unit. At every special-fibre point outside \(B\), the discriminant is a unit. In particular, the determinant is nonzero and is not divisible by \(p\) at the generic point of the special fibre. It is a nonzerodivisor on the regular integral surface \(\mathcal E\), so \(\Delta_f\) is an effective Cartier divisor.

The divisor is flat over \(R\). Locally at a special-fibre point, if \(\delta\) is its equation, then \(\bar\delta\) is a nonzero element of the regular one-dimensional local ring of \(E\). Thus \(p,\delta\) form a regular sequence; equivalently, \(p\) is a nonzerodivisor modulo \(\delta\). Away from the special fibre flatness over a DVR is automatic. Both fibres of \(\Delta_f\to\operatorname{Spec}R\) are zero-dimensional; the map is proper, so it is finite. A finite flat module over a DVR is free, and its rank is its special-fibre length. Therefore

\[
\deg(\Delta_{f,\overline K})
=\operatorname{length}_k\Delta_{f,k}
=\sum_{b\in B}d_b=D.
\]

More is true: \(\Delta_f\) is independent of \(f\). Any two covers have the same completed discriminant ideal at every \(b\), because they have the identical fixed local lifted algebra \(\mathcal A_b\); away from \(B\) their completed ideals are both the unit ideal. Equality after faithfully flat local completion gives equality of the two ideal sheaves at every point of the special fibre. For coherent ideals \(I,J\subset\mathcal O_{\mathcal E}\), the coherent quotients \((I+J)/I\) and \((I+J)/J\) consequently have support disjoint from the special fibre. A nonempty closed subset of a proper \(R\)-scheme meets the special fibre, so both quotients vanish. Hence \(I=J\).

If the set of covers is nonempty, use any one cover to name the resulting common divisor \(\Delta\). If the set is empty, the claimed inequality already holds. Thus every lifted generic cover has one and the same discriminant divisor

\[
\Delta_{\overline K}=\sum_{i=1}^{s}d_i z_i,
\qquad \sum_i d_i=D.
\]

No assertion that the generic branching is simple is needed. The individual \(d_i\) may be larger than one, and multiple ramification points may lie over one \(z_i\).

## 5. Distinct special covers give distinct geometric generic covers

Choose one lifting as above for each special cover. Suppose two chosen generic covers become isomorphic over \(\overline K\), as covers of the fixed \(\mathcal E_{\overline K}\). The isomorphism is defined over some finite extension \(K'/K\). Let \(R'\) be the integral closure of \(R\) in \(K'\); because \(R\) is a complete DVR, this is a finite complete DVR after selecting the extension of its valuation. Its residue field is \(k\), because \(k\) is algebraically closed.

Both base-changed total spaces \(\mathcal C_{1,R'}\) and \(\mathcal C_{2,R'}\) are smooth over \(R'\), hence normal, and finite over \(\mathcal E_{R'}\). A finite normal scheme all of whose components dominate a normal integral base is the normalization of that base in the finite product of its generic function fields: on an affine chart its ring is integral over the base, and any further element integral over the base is also integral over this normal ring, hence belongs to it. This argument works component by component and does not require connectedness. The generic isomorphism identifies those finite product algebras over the function field of \(\mathcal E_{R'}\), so uniqueness of normalization extends it to an isomorphism of the two total covers. Reducing modulo the maximal ideal of \(R'\) gives an \(E\)-isomorphism of the original special covers.

Thus arbitrary choices of lifts induce an injection on isomorphism classes into the geometric characteristic-zero covers with fixed base \(\mathcal E_{\overline K}\), degree \(n\), and fixed discriminant divisor \(\Delta_{\overline K}\). No uniqueness of the lifting is asserted or needed, and no counting of arithmetic forms over \(K\) is required.

## 6. Characteristic-zero count with fixed discriminant

First suppose the algebraically closed characteristic-zero field is \(\mathbf C\). Let the base have genus \(h\), and let its prescribed discriminant divisor be \(\sum_{i=1}^s d_i z_i\). The topological fundamental group of the complement has the presentation

\[
\left\langle a_1,b_1,\ldots,a_h,b_h,c_1,\ldots,c_s\;\middle|\;
\prod_{j=1}^h[a_j,b_j]\prod_{i=1}^s c_i=1\right\rangle.
\]

By Riemann existence and ordinary monodromy, degree-\(n\) covers give homomorphisms to \(S_n\), modulo simultaneous conjugation; connectedness corresponds to transitivity, and is not imposed in the amended theorem. The smooth complete cover is uniquely recovered by normalizing the complete base in the product of function fields of its restriction to the punctured curve.

The local monodromy \(\sigma_i\) around \(z_i\) has cycle lengths equal to the ramification indices above \(z_i\). In characteristic zero a completed local map of index \(e\) has a coordinate form \(t=s^e\): take an \(e\)-th root of the unit in \(t=s^e u(s)\). Its different, and hence discriminant contribution because the residue field is algebraically closed, is \(e-1\). Summing over the cycles yields

\[
d_i=n-\#\{\text{cycles of }\sigma_i\}
=:\operatorname{ind}(\sigma_i).
\]

Every permutation of index \(d\) is a product of exactly \(d\) transpositions: a cycle of length \(\ell\) is a product of \(\ell-1\) transpositions, and disjoint cycles may be treated separately. It follows that

\[
\#\{\sigma\in S_n:\operatorname{ind}\sigma=d\}
\leq\binom n2^d\leq n^{2d}.
\]

For \(d=0\), this is the statement that only the identity has index zero. If any \(d_i>n-1\), no cover with that local contribution exists, which only helps the bound.

The images of the \(2h\) handle generators have at most \((n!)^{2h}\) choices, and the puncture generators have at most \(\prod_i n^{2d_i}\) choices. Ignoring the product relation and simultaneous-conjugacy identification only enlarges the count. This counts all sources, connected or disconnected; imposing transitivity would only reduce it. Hence

\[
N\leq(n!)^{2h}\prod_i n^{2d_i}
=(n!)^{2h}n^{2D}.
\]

The same estimate holds over every algebraically closed characteristic-zero field without any field-of-definition condition. One can avoid importing a base-change theorem for geometric fundamental groups: take any finite collection of pairwise nonisomorphic covers together with the base, maps, and discriminant divisor. All this finite-type data descends to a finitely generated field \(L/\mathbf Q\), which embeds in \(\mathbf C\). Nonisomorphism over the original algebraically closed field persists after this embedding. Indeed, the isomorphism functor for two finite covers of a projective curve is represented by a finite-type scheme: an \(\mathcal O_E\)-linear map between their finite locally free algebras lies in a finite-dimensional space of global homomorphisms, and the unit, multiplication, and inverse conditions are polynomial equations after introducing inverse variables. If these equations have a complex point, they have a point over an algebraic closure of \(L\), and hence over the original algebraically closed field. Thus the finite collection stays pairwise nonisomorphic over \(\mathbf C\), so its size is bounded by the same number. Since every finite subcollection obeys the bound, the entire set does as well.

Combining this count with the injection of Section 5 proves the theorem in positive characteristic. In characteristic zero the argument in this section applies directly, with the originally prescribed discriminant divisor \(\sum_b d_b b\).

## 7. Edge cases and exact scope

* **Degree one:** every component of a finite map between pure one-dimensional projective curves has positive degree, so total degree one forces connectedness. The finite generically étale degree-one morphism is then a finite birational morphism to a normal curve, hence an isomorphism. A finite free unital rank-one local algebra is the base ring, so the prescribed local data admit exactly the identity cover. The value is one, as stated.
* **No marked points:** \(D=0\), and the proof gives the bound \((n!)^{2h}\) for all finite étale covers of total degree n. For \(h=0\), there is exactly one in the amended theorem: the disjoint union of n identity covers. In the original connected theorem there are none for n greater than one; its upper bound one remains valid.
* **Redundant marked points:** if \(d_b=0\), the local algebra is étale and, since \(k\) is algebraically closed, is a product of \(n\) copies of \(k[[t_b]]\). Such a point imposes no new branch contribution and adds no factor.
* **Wild ramification:** only the special-fibre algebra is wild. Its arbitrary non-Galois local lift preserves the total discriminant degree; new generic branch points may appear within its formal disc. Their total contribution is exactly \(d_b\). There is no cyclicity, tame-group, or local Galois-liftability assumption.
* **No finite-field descent:** neither the curve nor any local power-series coefficient is required to descend to a finite field. Witt vectors and formal patching apply to the given algebraically closed field, and the characteristic-zero count uses descent of each finite collection only to a finitely generated characteristic-zero field.
* **Asymptotic conclusion:** for \(n\ge2\), \(n!\le n^n\). If \(D\le cn\), the exact bound gives \((n!)^{2h}n^{2D}\le n^{(2h+2c)n}\), which is the claimed \(n^{O_{h,c}(n)}\).

This method does not give the first or second theorem's \(q^{O(r^2)}\) bound. Applied to a regular cover with group \(G=\mathrm{GL}_r(\mathbf F_q)\), the degree is \(|G|\) and the total discriminant is \(|G|\sum_x\delta_x/e_x\), producing an exponentially larger estimate. A faithful permutation representation of degree about \(q^r\) remains too large. No implication for those two statements is claimed in this note.

## 8. References

Grothendieck, A. (Dir.). (1971/2003). *Revêtements étales et groupe fondamental (SGA 1)* (Lecture Notes in Mathematics, Vol. 224; retypeset edition, Documents Mathématiques, Vol. 3). Springer / Société Mathématique de France. https://arxiv.org/abs/math/0206203 . Used: III.7.3–7.4 and XII.5.1.

Saïdi, M. (2004). Wild ramification and a vanishing cycles formula. *Journal of Algebra, 273*(1), 108–128. https://doi.org/10.1016/S0021-8693(03)00288-6 . Used: Proposition 1.6, with its supporting Proposition 1.2 and proof; author-hosted published PDF: https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf . The 2001 preprint at https://arxiv.org/abs/math/0106248 was also opened; the final argument relies on the published statement.

The Stacks Project Authors. (2026). *The Stacks Project*, Lemma 36.32.2, Tag 0B9T. https://stacks.math.columbia.edu/tag/0B9T . Used only for constancy of fibre Euler characteristic in the specified proper flat setting.

## 9. Complete exposure log

All exposures below occurred in this child reconstruction on 2026-12-07. Search-engine results displayed snippets even for irrelevant or secondary pages. Those are logged as exposure, not cited as mathematical authority. I relied only on the primary/official texts identified above. No target-paper search was made. No search result was intentionally opened except where explicitly recorded. The result IDs are audit locators, not citations in the mathematical proof.

### E1: initial system-2 search, result family `turn753348407`

Queries: `lifting finite covers curves prescribed local lift characteristic zero formal patching finite separable morphism`; `Harbater lifting covers curves local global principle formal patching mixed characteristic`.

Snippet exposures (all returned entries):

* `search0`: https://doi.org/10.4171/cmh/317 — Harbater–Hartmann–Krashen cohomology patching; irrelevant to the proof.
* `search19`: https://www.numdam.org/item/10.24033/asens.2150.pdf#page=12 — Chinburg–Guralnick–Harbater local lifting and Galois local–global snippets.
* `search20`: https://www2.math.upenn.edu/~harbater/cghlifting.pdf#page=4 — Galois local–global argument snippet.
* `search21`: https://repository.upenn.edu/bitstreams/7249c93a-ff9a-40ff-8e38-e3bd5e66ff3d/download#page=22 — local–global lifting reference snippet.
* `search22`: https://www2.math.upenn.edu/~harbater/ksdh9707c.pdf#page=1 — Harbater–Stevenson formal-patching abstract.
* `search1`: https://doi.org/10.1112/S0010437X19007632 — Berkovich patching abstract, irrelevant.
* `search23`: https://www2.math.upenn.edu/~harbater/locallift.pdf#page=1 — local lifting/KGB abstract.
* `search2`: https://www.cambridge.org/core/journals/compositio-mathematica/article/abs/patching-over-berkovich-curves-and-quadratic-forms/EC6721043EEA984CE215DE203A821F7A — “Patching over Berkovich curves and quadratic forms”; unused.
* `search3`: https://shamra-academia.com/en/show/3a43abff381530 — local-to-global extension abstract, unused.
* `search4`: https://doi.org/10.4171/cmh/276 — homogeneous-space patching, irrelevant.
* `search5`: https://math.nyu.edu/dynamic/calendars/seminars/algebraic-geometry-seminar/875/ — seminar snippet, unused.
* `search24`: https://ahgt.math.cnrs.fr/assets/pdf/AGA%20Summer%202023%20program.pdf#page=1 — workshop program, unused.
* `search6`: https://www.cambridge.org/core/books/abs/galois-groups-and-fundamental-groups/patching-and-galois-theory/96D29C067A61D1C341B4086ED4CE97E5 — Harbater chapter overview.
* `search7`: https://www.sciencedirect.com/science/article/abs/pii/S0021869324005040 — elementary abelian lifting abstract, unused.
* `search8`: https://www.researchgate.net/publication/314237474_Lifting_of_curves_with_automorphisms — Galois local–global snippet.
* `search9`: https://openmaths.org/courses/AG-LCL/lefschetz-for-finite-etale-covers.html — unverified secondary exposition, not relied on.
* `search10`: https://amathew.wordpress.com/2011/06/18/lifting-smooth-curves-to-characteristic-zero/ — base-lifting exposition, not relied on.
* `search11`: https://www.academia.edu/165011673/Oort_groups_and_lifting_problems — Galois lifting snippet.
* `search12`: https://www.researchgate.net/publication/376705836_LOCAL_SECTIONS_OF_ARITHMETIC_FUNDAMENTAL_GROUPS_OFp-ADIC_CURVES — patching snippet, unused.
* `search13`: https://www.researchgate.net/publication/2122137_On_a_compactification_of_a_Hurwitz_space_in_the_wild_case — deformation snippet, unused.
* `search14`: https://www.researchgate.net/publication/264535200_Abhyankar%27s_conjectures_in_Galois_theory_Current_status_and_future_directions — survey snippet, unused.
* `search15`: https://openmaths.org/courses/AG-FSE/AG-FSE-06.html — unverified exposition, not relied on.
* `search16`: https://www.academia.edu/2350987/The_liftability_of_elliptic_surfaces — separable-cover local–global snippet, unused.
* `search17`: https://www.researchgate.net/publication/410887589_Simply_branched_covers_of_curves_and_wild_conductor_exponents — deformation snippet, unused.
* `search18`: https://amathew.wordpress.com/tag/lifting-to-characteristic-zero/ — base-lifting exposition, unused.
* `academia27`: https://arxiv.org/abs/1105.1530 — local lifting survey abstract, unused.
* `academia28`: https://arxiv.org/abs/0903.0293 — KGB local lifting abstract, unused.
* `academia29`: https://arxiv.org/abs/1703.01191 — lifting automorphisms abstract, unused.
* `academia30`: https://arxiv.org/abs/2002.10000 — low-gonal lifting abstract, unused.
* `search31`: https://en.wikipedia.org/wiki/Formally_smooth_map — incidental definition snippet, unused.
* `search32`: https://en.wikipedia.org/wiki/Valuative_criterion — incidental definition snippet, unused.
* `search33`: https://en.wikipedia.org/wiki/Unramified_morphism — incidental definition snippet, unused.
* `search34`: https://en.wikipedia.org/wiki/Morphism_of_schemes — incidental definition snippet, unused.
* `search35`: https://en.wikipedia.org/wiki/H_topology — incidental snippet, unused.
* `search36`: https://en.wikipedia.org/wiki/Lift_(mathematics) — incidental snippet, unused.

### E2: system-1 verification search, family `turn449921967`

Queries: `"finite morphisms" "lifting" "curves" "formal patching"`; `"separable" "cover" "lifting" "local-global" "Harbater" "non-Galois"`; `Harbater patching formal covers theorem finite covers equivalence categories`.

* `search4`: https://library.slmath.org/books/Book41/files/harbater.pdf#page=1 — chapter abstract and contents.
* `search5`: same PDF, `#page=41` — Theorem 3.2.4 finite-algebra/cover patching statement snippet.
* `search0`: https://www.researchgate.net/publication/2099306_Wild_ramification_and_a_vanishing_cycles_formula — snippet included Saïdi Proposition 1.6, including non-Galois scope; this led to primary-source verification.
* `search1`: https://www.researchgate.net/publication/314237474_Lifting_of_curves_with_automorphisms — longer Galois lifting/local–global snippets, unused.
* `search2`: https://www.researchgate.net/publication/2116515_Stable_reduction_of_finite_covers_of_curves — lifting/reduction abstract snippets, unused.
* `search6`: Harbater PDF above, `#page=12` — Riemann existence overview snippet.
* `search7`: https://www2.math.upenn.edu/~harbater/ksdh9707c.pdf#page=1 — formal thickening theorem overview, unused.
* `search3`: https://paperzz.com/doc/7133878/wild-ramification-and-a-vanishing-cycles-formula — secondary mirror snippet, not relied on.

### E3: locating Saïdi's primary text and opening Harbater, family `turn302387474`

Queries: `Mohamed Saidi "Wild ramification and a vanishing cycles formula" arxiv`; `Saidi "Wild ramification and a vanishing cycles formula" 1.6`.

* `academia12`: https://arxiv.org/abs/math/0106248 — title, author, date, and abstract snippet.
* `search0`: https://www.sciencedirect.com/science/article/pii/S0021869303002886 — publication metadata and abstract.
* `search14`: https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf#page=1 — author-hosted published primary PDF located.
* `search1`: ResearchGate Saïdi locator from E2 — abstract and introduction snippet.
* `search2`: Paperzz locator from E2 — abstract snippet.
* `search3`: https://groups.google.com/g/sci.math.research/c/f-eyBAp35jE — historical arXiv listing, unused.
* `search4`: https://scirate.com/search?q=au%3ASaidi_M+in%3Amath — bibliographic snippet, unused.
* `search5`: https://archive.mpim-bonn.mpg.de/view/creators/Saidi%3D3AM%3D2E%3D3A%3D3A.default.html — bibliographic snippet.
* `search19`: https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/okayama.pdf#page=26 — bibliography snippet, unused.
* `search6`: https://archive.mpim-bonn.mpg.de/view/divisions/res%3D5Fpre/2001.html — bibliography snippet.
* `search20`: https://www.math.okayama-u.ac.jp/mjou/mjou49/_07_Saidi.pdf#page=26 — bibliography snippet, unused.
* `search7`: https://link.springer.com/article/10.1186/s40687-014-0019-0 — harmonic-morphism citation snippet, unused.
* `search8`: https://www.researchgate.net/publication/283247163_On_the_existence_of_a_torsor_structure_for_Galois_covers_over_a_complete_discrete_valuation_ring — bibliography snippet, unused.
* `search9`: https://www.researchgate.net/publication/304350603_Galois_covers_of_type_pp_vanishing_cycles_formula_and_the_existence_of_torsor_structures — bibliography snippet, unused.
* `search22`: https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1521-3.pdf#page=6 — bibliography snippet, unused.
* `search10`: https://www.researchgate.net/publication/340140877_On_etale_fundamental_groups_of_formal_fibres_of_p-adic_curves — bibliography snippet, unused.
* `search26`: https://empslocal.ex.ac.uk/people/staff/ms220/Site/Manuscripts_files/witt.pdf#page=54 — bibliography snippet, unused.
* `search11`: https://www.numdam.org/articles/10.24033/asens.1586/ — bibliography snippet, unused.
* `search27`: https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/publRIMS1.pdf#page=24 — bibliography snippet, unused.
* **Open `view0`:** https://library.slmath.org/books/Book41/files/harbater.pdf — 112-page PDF, extraction returned garbled text (30,545 lines indexed). Only the displayed garbled opening extraction was exposed. This was an unusable text extraction, not a verified reading of the chapter; its search snippets above were readable but were not used as the main patching authority.

### E4–E5: primary Saïdi full-text section reads

* `turn777779941view0`: opened the published author PDF from E3; initial extraction exposed pages 108–110, including setup and Proposition 1.2.
* `turn777779941view1`: opened https://arxiv.org/pdf/math/0106248 ; initial extraction exposed preprint pages 1–4, including Proposition 1.6.
* `turn483618738view0`: opened the published PDF at extraction line 150; exposed pp. 111–112, Proposition 1.6 and its proof, plus adjacent page-113 opening. This is the nearest-proof exposure relied on.
* `turn483618738view1`: opened the preprint at line 168; exposed preprint pp. 3–5, Proposition 1.6 and its proof.
* `turn483618738view2`: opened the published PDF at line 970 to read references; returned pp. 127–128, including adjacent variation-of-different material and the bibliography. The adjacent mathematical material was not used.

### E6: locating a primary base-lifting statement, family `turn849236262`

Queries: `site.stacks.math.columbia.edu smooth proper curve lift complete discrete valuation ring characteristic zero`; `site.stacks.math.columbia.edu deformation smooth curve obstruction H2 lifting`; `SGA 1 Exposé III Corollaire 7.4 courbes relèvement caractéristique zero`.

* `search0`: https://stacks.math.columbia.edu/tag/0CDI — good reduction/minimal model lemma snippet, unused.
* `search1`: https://stacks.math.columbia.edu/tag/0DZT — smooth locus of curve stack/deformations snippet, unused.
* `search2`: https://stacks.math.columbia.edu/tag/0CDB — semistable reduction snippets, unused.
* `search3`: https://grothendiecksga.com/read/sga4/fr/XVIII-1.html — SGA1 III7.4 citation in an unverified rehosted exposition; used only to locate the original theorem, not as authority.
* `search6`: https://sites.math.washington.edu/~jarod/moduli-versions/moduli-1-5-26.pdf#page=156 — deformation obstruction snippet, unused.
* `search7`: https://indico.ictp.it/event/a0255/session/14/contribution/9/material/0/0.pdf#page=45 — curve-lifting exposition snippet, unused.
* `search8`: https://math.uchicago.edu/~amathew/pi1.pdf#page=7 — curve-lifting exposition snippet, unused.
* `search4`: Academia Oort-groups locator from E1 — explicit SGA1 III7.4 citation snippet.
* `search5`: https://grothendiecksga.com/read/sga1/fr/III-2.html — unverified rehosted formal-smoothness text, not relied on.

### E7: SGA 1 primary edition, family `turn459972132`

Queries: `SGA 1 "Corollaire 7.4" "courbe"`; `SGA1 III 7.4 Revêtements étales groupe fondamental pdf`.

* `search24`: https://nzdr.ru/data/media/biblio/kolxoz/M/MA/MAg/EGA-SGA/Grothendieck%20A.%2C%20et%20al.%20SGA%201..%20Revetements%20etales%20et%20groupe%20fondamental%20%28fr%29%28free%20web%20version%2C%202002%29%28343s%29_MAg_.pdf#page=86 — mirror snippet of III7.4, not opened.
* `search0`: https://link.springer.com/book/10.1007/BFb0058656 — publisher metadata.
* `search1`: https://library.slmath.org/nonmsri/sga/sga/ps/index.html — archive index snippet.
* `search2`: https://books.google.com/books/about/Rev%C3%AAtements_%C3%A9tales_et_groupe_fondament.html?id=69lUAAAAYAAJ — metadata snippet.
* `search3`: https://wstein.org/sga/sga/ps/index.html — archive index snippet.
* `search4`: https://wstein.org/sga/ — archive index snippet.
* `search5`: https://stacks.math.columbia.edu/bibliography/SGA1 — bibliography snippet.
* `search6`: https://jcreinhold.github.io/sga/i/00-title-preface.html — unverified translation preface snippet, unused.
* `search7`: https://smf.emath.fr/publications/revetements-etales-et-groupe-fondamental-sga-1-seminaire-de-geometrie-algebrique-du — publisher metadata.
* `search8`: https://fr.scribd.com/document/746087845/SGA-1-par-A-Grothendieck — incidental mirror snippet, unused.
* `search9`: https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/bibliography/SGA1 — bibliography mirror snippet.
* `search25`: https://denisevellachemla.eu/AG-bibliotex.pdf#page=6 — bibliography snippet, unused.
* `search10`: https://books.google.com/books/about/Revetements_etales_et_groupe_fondamental.html?id=gFtayQEACAAJ — metadata snippet.
* `search26`: https://pi.math.cornell.edu/~dkmiller/bin/sga1.pdf#page=3 — retypeset edition preface snippet.
* `search11`: https://wstein.org/sga/index.html — archive index snippet.
* `search12`: https://doi.org/10.48550/arxiv.math/0206203 — primary edition metadata.
* `search27`: https://imag.umontpellier.fr/~romagny/etudiants/Savel.pdf#page=2 — thesis summary snippet, unused.
* `search28`: https://www.numdam.org/item/10.24033/bsmf.2563.pdf#page=29 — bibliography snippet, unused.
* `search29`: https://theses.md.univ-paris-diderot.fr/Desjardins_julie_1_va_20161118.pdf#page=88 — irrelevant corollary-number snippet.
* `search13`: https://grothendiecksga.com/glossary.html — unverified index snippet, unused.
* **Open `view0`:** https://arxiv.org/pdf/math/0206203 — 343-page primary retypeset edition, extraction exposed opening preface/introduction (pages 0–6). Loading/indexing the PDF is distinguished here from reading all 343 pages; only later requested locations were substantively read.

### E8: SGA 1 targeted finds, family `turn453250592`

* `view0`, find `Toute courbe lisse`: exposed III7.3–7.4 at PDF page 85, used.
* `view1`, find `caract´eristique nulle`: returned multiple surrounding locations, PDF pages 211, 224, 232, 235–236, 316–317. These concern exact sequences, curve fundamental groups/specialization, unirational varieties, and relative constructibility. They were exposed but not imported into the proof.
* `view2`, find `Théorème 5.1`: returned many unrelated theorem-number matches at PDF pages 20–22, 58–61, 205–206, 266–268, 270, 325, 330, 332. The relevant match was XII5.1 at p.266; other matches were incidental and not relied on.

### E9: locating genus constancy, family `turn996802106`

Queries: `site.stacks.math.columbia.edu genus proper smooth curve locally constant arithmetic genus flat projective`; `site.stacks.math.columbia.edu "Euler characteristic" "proper" "locally constant" flat`.

* `search24`: https://stacks.math.columbia.edu/download/curves.pdf#page=23 — geometric genus definitions.
* `search0`: https://stacks.math.columbia.edu/tag/0BY6 — genus definitions.
* `search25`: https://math.stanford.edu/~vakil/216blog/FOAGjul2724public.pdf#page=717 — flat-family Euler-characteristic snippet, unused.
* `search1`: https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/0BYE — genus mirror snippet.
* `search2`: https://www.math.columbia.edu/~chaoli/docs/AbelianVarieties.html — cohomology/base-change exposition, unused.
* `search3`: https://stacks.math.columbia.edu/tag/0BYE — geometric genus definitions.
* `search4`: https://www.math.columbia.edu/~dejong/courses/schemes-spring-2022.html — suggested tag `0D4J`, later found not to be the desired Euler-characteristic statement.
* `search5`: https://alphabetamath.cc/item/cor-euler-characteristic-locally-constant-flat-proper-family — unverified exposition that pointed to `0B9T`; not relied on as authority.
* `search6`: https://kokunoyumeto.github.io/open-math-courses-public/courses/LG-GAL/compatible-systems-and-global-l-functions.html — unverified exposition, unused.
* `search7`: https://kokunoyumeto.github.io/stacks-zh-hans-cn/en/curves.html — explicitly unofficial AI-integrated snapshot, not relied on.
* `search26`: https://stacks.math.columbia.edu/download/moduli-curves.pdf#page=17 — moduli-of-curves snippet, unused.
* `search27`: https://blog.poormansmath.net/docs/algebraic_stacks.pdf#page=51 — arithmetic genus in families snippet, unused.
* `search8`: https://studyres.com/doc/16854760/my-notes---harvard-mathematics-department — lecture-note mirror snippet, unused.
* `search9`: https://trough.jackmccarthy.org/roadmap/stacks/schemes/36-derived-categories-of-schemes/part-04/index.html — unreviewed formalization index, not relied on.
* `search10`: https://github.com/chris-dare-dev/derived-alg-geo-lean/issues/1683 — unreviewed formalization issue, not relied on.
* `search11`: https://doi.org/10.1090%2Fnoti2335 — arithmetic-curves snippet, unused.
* `search28`: https://digital.ub.uni-paderborn.de/hsx/download/pdf/497309#page=34 — proper-flat Euler-characteristic snippet, unused.
* `search12`: https://kokunoyumeto.github.io/open-math-courses-public/courses/AG-GS/prerequisites/AG-HP/the-picard-functor-and-the-picard-scheme-of-a-curve.html — unverified exposition, unused.
* `search13`: https://www.aimath.org/WWN/modspacecurves/glossary/node2.html — arithmetic-genus glossary, unused.
* `search14`: https://openmaths.org/courses/AG-LCL/specialization-and-tame-ramification.html — unverified exposition including a surface-presentation snippet, not relied on.
* `search29`: https://www.math.ens.psl.eu/~obenoist/refs/Perrin.pdf#page=163 — genus terminology snippet, unused.
* `search15`: https://mclf.readthedocs.io/en/latest/smooth_projective_curves.html — software documentation snippet, unused.
* `search16`: https://www.math.columbia.edu/~dejong/wordpress/?p=1117 — flat/proper blog snippet, unused.
* `search17`: https://www.edgepedia.org/genus-of-a-curve — unverified encyclopedia snippet, unused.
* `search18`: https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/0C2R — model-definition mirror snippet, unused.
* `search19`: https://doi.org/10.1090/noti3280 — moduli-of-curves snippet, unused.
* `search20`: https://riemann.tamnd.com/learn/commutative-algebra/ — unverified exposition, unused.
* `search21`: https://kiwix.presumenothing.net/content/stacks.math.columbia.edu_en_all_2024-12/stacks.math.columbia.edu/tag/0FH4 — cycle-theory mirror snippet, unused.
* `search22`: https://centipedia.org/articles/base-change-theorems — unverified encyclopedia snippet, unused.
* `search23`: https://alphabetamath.cc/item/lem-hilbert-relative-regularity-and-base-change — unverified exposition, unused.
* `search30`: https://en.wikipedia.org/wiki/Projective_variety — incidental snippet, unused.
* `search31`: https://en.wikipedia.org/wiki/Arithmetic_genus — incidental snippet, unused.
* `search32`: https://en.wikipedia.org/wiki/Riemann%E2%80%93Roch_theorem — incidental snippet, unused.
* `search33`: https://en.wikipedia.org/wiki/Complete_algebraic_curve — incidental snippet, unused.
* `search34`: https://en.wikipedia.org/wiki/Geometric_genus — incidental snippet, unused.
* `search35`: https://en.wikipedia.org/wiki/Genus%E2%80%93degree_formula — incidental snippet, unused.
* `academia36`: https://arxiv.org/abs/2610.24986 — section-conjecture abstract, irrelevant.
* `youtube37`: https://www.youtube.com/watch?v=xej8yCUnEVU — stacky-curves lecture metadata, irrelevant.
* `academia38`: https://arxiv.org/abs/2501.00809 — genus/initial-ideals abstract, irrelevant.
* `youtube39`: https://www.youtube.com/watch?v=boKHv4AXqwA — genus-four lecture metadata, irrelevant.
* `academia40`: https://arxiv.org/abs/math/0302053 — ribbons abstract, irrelevant.
* `academia41`: https://arxiv.org/abs/2303.05415 — moving-curves abstract, irrelevant.

### E10: final primary checks, family `turn941350397`

* `view0`: opened https://stacks.math.columbia.edu/tag/0B9T ; read entire short page including Lemma 36.32.2 and its proof. Used for Euler-characteristic constancy.
* `view1`: opened https://stacks.math.columbia.edu/tag/0D4J ; read entire short page. It states local constancy of fibre dimension for proper flat finitely presented morphisms, not Euler characteristic. Not used.
* `view2`: opened SGA1 at line 14050; exposed XII4.5–4.6 and XII5.1 with the beginning of its proof, pp.265–268. XII5.1 used.
* `view3`: opened SGA1 at line 3820; exposed the local obstruction/algebraization discussion, III7.1–7.4, and the start of Exposé IV, pp.84–86. III7.3–7.4 used.

### E11: unused Weierstrass search, family `turn296368472`

Query: `site.stacks.math.columbia.edu "Weierstrass" "power series" "division"`.

* `search0`: https://stacks.math.columbia.edu/tag/0AKZ — restricted power-series definitions, unused.
* `search1`: https://leanprover-community.github.io/mathlib4_docs/Mathlib/RingTheory/PowerSeries/WeierstrassPreparation.html — formalized division statements, unused; no formalization was run or claimed.
* `search2`: https://stacks.math.columbia.edu/tag/072T — elliptic-Weierstrass moduli lemma, irrelevant.
* `search3`: https://stacks.math.columbia.edu/tag/05JJ — nonuniversal purity example, unused.
* `search6`: https://www.math.columbia.edu/~scheffelin/chapter_2_notes.pdf#page=8 — rigid-analytic division theorem snippet, unused.
* `search7`: https://www.math.uni-hamburg.debookchap03.pdf#page=6 — division/preparation statements, unused.
* `search8`: https://www.ed.math.lmu.de/m/~wehler/20190530_Stein_Manifolds_script.pdf#page=122 — complex analytic division theorem snippet, unused.
* `search9`: https://www.mathi.uni-heidelberg.de/~freitag/skripten/complexspaces.pdf#page=10 — complex analytic preparation snippet, unused.
* `search4`: https://pmc.ncbi.nlm.nih.gov/articles/PMC3587377/ — formal-series division article excerpt, unused.
* `search5`: https://math.stackexchange.com/questions/4674591/on-the-weierstrass-preparation-theorem-and-weierstrass-division-theorem — question snippet, unused.

### E12: explicitly authorized statement-only amendment

After the mathematical note had been drafted but before freezing, the parent supplied a new statement-only strengthening request and explicitly authorized reading `/workspace/scratch/26bba572f9b0/audit_work/records/p22_statement_only_amendment.md`. I read that file with `cat`. The full 1,301-byte text requested (i) allowing empty P for the first two theorems, outside this child's task, and (ii) allowing disconnected C in the cover theorem, with the same exact bound. No proof material was included. Sections 3, 5, 6, and 7 above were checked and adjusted to treat the finite product of generic function fields and arbitrary permutation actions. The strengthening is proved, not merely assumed.

**Failed or partial access disclosure:** no tool access request was denied. The Harbater chapter open in E3 returned unusable garbled text. The `0D4J` lookup succeeded but was not the theorem sought. Searches exposed numerous unverified secondary snippets; the proof does not rely on their mathematical assertions. No target content was accessed at any time.
