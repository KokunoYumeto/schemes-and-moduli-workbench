# Paper VII: adic Cohen lifting — source and proof audit

Date: 2026-11-29. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime; agent ega_audit.

This is a proof review after exposure to the submitted proofs, together with direct primary-source comparison. It is not an independent statement-only reconstruction. The reviewer did not read the other worker's independent reconstruction record. The additional coordinate-lifting argument was subsequently read in the paper and checked as a targeted addition.

## Material actually read

The entire submitted source, source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/root_A3.tex, was read, including all statements and proofs. SHA256: a27fd00f82311990911a0b4fbf000810a04914a99a2d5005d8b84c907eeddc82.

The initial complete Paper VII draft was read for proof comparison, and the stabilized 908-line manuscript with SHA256 0c8af266e683e4c8f4afde96a86f93964fbe3e9ac9a308417184f089214ba3ec received a complete expert pass. A separate complete newcomer pass followed; additions encountered during that pass and subsequent changes were checked separately. The reading-event boundaries and final hashes are recorded in VOL_III_D_SCHEMES_PAPER07_TWO_PASS_REVIEW.md.

The cote 22 transcriptions for scans 010–016 were read in full. All seven corresponding images in the original institutional PDF were subsequently viewed. Their printed leaf numbers are 9–15; the manuscript's upper-right numbering is 24–30. The original PDF is https://grothendieck.umontpellier.fr/22.pdf, SHA256 4c0c0da024b937aafffc727d6fe192e42042d28ba6c42b3cad31e08ea8444c7b. It is cached outside the deliverables in research_cache/paper06_sources/Grothendieck_cote22.pdf; the present image extracts remain in research_cache/paper07/.

No external article text or source-file copies are included in this audit deliverable. The explanations below are original audit reasoning.

## Exact primary-source scope

| Source opened | Exact assertion used | Scope distinction |
|---|---|---|
| Grothendieck and Dieudonné (1964), EGA $0_{\mathrm{IV}}$ 19.2.1–19.2.5, attached French primary TeX | Definitions of formal and strict formal projectivity; preservation under tensor product and completion | For a discrete base these become exactly the two explicit module conditions in the paper. Their definitions are not silently identified. |
| EGA $0_{\mathrm{IV}}$ 19.7.2, printed pp.108–109, complete statement and proof | Lifting of a complete Noetherian local formally smooth algebra over a quotient of a Noetherian local base | The ideal in the base is not restricted to square zero. The theorem has locality and maximal-adic completeness hypotheses. It is neither identical to nor simply weaker than the paper's nonlocal square-zero theorem. |
| EGA 19.7.3, complete remark | A distinct lifting question without target maximal-adic completeness | Not settled by the present complete-adic coefficient argument. |
| EGA 19.8.1–19.8.2, definitions and proofs | The published Cohen-algebra definition requires completeness, flatness, and a closed fibre that is a separable field extension | A mere separable residue extension would not reproduce the definition. The manuscript now states the full distinction. |
| Blickle and Fink (2025), arXiv:2501.09437v1, conventions and Theorem 2.10 | A map of Noetherian rings is regular iff its cotangent complex is its flat differential module in degree zero | No global $F$-finiteness condition applies to this theorem. It is credited there to André, Supplement Theorem 30. The theorem statement and surrounding conventions were opened; André's original book was not opened by this reviewer. |
| Neeman (1992), §2 conventions and Lemmas 2.9–2.12, especially p.527 | All derived residue-field fibres detect zero in $D(R)$ for Noetherian $R$ | The derived category is unbounded. No finite-generation, perfectness, or compactness hypothesis is available or needed. The printed p.527 was visually inspected. |
| Pérez Rodríguez (2008), arXiv:0801.2846v1, §1.3, Proposition 4.1, Theorem 4.2 and Corollary 4.3, relevant complete proofs | An affine smooth Noetherian formal scheme lifts across the stated square-zero base thickening | Her smoothness definition includes pseudo finite type. Corollary 4.3 is an existence result in that scope, not the arbitrary-Noetherian-algebra theorem asserted here. The exact v1 number 4.3 was confirmed in the PDF text. |
| Magarian and Mott (1972), §1, p.235 | An explicit classical positive-characteristic field-tensor example is non-Noetherian | This gives historical credit for the phenomenon. It does not replace the manuscript's characteristic-zero derivative calculation. The original article and p.235 image were opened. |
| Tabaâ (2020), arXiv:2002.02727v1, Lemma 3.3 and full proof | For two Noetherian local algebras over a field, their completed tensor product is Noetherian iff the tensor product of their residue fields is Noetherian | This is an analogous local-field-base criterion. The manuscript's arbitrary-discrete-Noetherian-base condition follows directly from the general completion lemmas. |

### Stacks units

The attached source snapshot is stacks@a04446e. The following complete unit statements and their printed proofs were opened during this audit, either in the attached primary TeX or on the official Stacks site:

- 08SP: square-zero ring-map deformation obstruction, isomorphism classes and automorphisms. Its preceding setup, including the prescribed map from the base kernel, was also read.
- 08QQ, 08QX and 08SF: Tor-independent base change, transitivity and localization of the cotangent complex.
- 07ED and 07EG: formal smoothness under completion and adic base change. The completion lemma requires finitely generated defining ideals; these are present in each use.
- 07NP, 07NQ and 07PM: Noetherian local adic smoothness, flatness, the fibre criterion, and regularity for complete local rings.
- 07LV: projective modules lift across nilpotent ideals without a rank restriction.
- 059K and 05CZ: tensoring a finitely presented module commutes with arbitrary products; products of flat modules over a coherent ring are flat. The latter unit explicitly credits Chase.
- 00MA and 00MB: exactness of completion on finite modules over a Noetherian ring and flatness of completion.
- 051C: nilpotent flatness from flatness modulo the ideal and vanishing of the first Tor group.
- 091D: derived inverse limits of countable module systems. Its setup and complete unit proof were opened; the proof points to the preceding corresponding inverse-limit construction.
- 05GG and 05GH: completeness and exact reduction modulo a finitely generated completion ideal; Noetherianness of the completion when its first quotient is Noetherian.
- 07DV, 00MG and 051F–051G: positive powers preserve regularity, a fibre regular sequence gives flat successive quotients, and flat modules over a local ring with nilpotent maximal ideal are free. The immediate fibre-injection proof dependencies 00MF and 00ME were also opened.

These are source-reading events at the stated units, not a claim to have independently reconstructed their complete dependency graph. Basic background such as Artin–Rees and formal étaleness of localization is used at the exact cited locators in the manuscript; the root reviewer separately checked the complete bibliography's Stacks inventory.

## Proof audit: A14, the adic cotangent quotient

The statement retains arbitrary projective rank and does not require completeness of $B$. The proof was checked at the following steps.

For $B_n=B/J^n$ and any $B_n$-module $N$, every derivation $B\to N$ kills $J^{n+1}$. This follows from the Leibniz expansion of a product of $n+1$ elements of $J$. Thus its map into the split square-zero algebra $B_n\ltimes N$ is continuous. A surjection of arbitrary $B_n$-modules yields a square-zero algebra surjection, so formal smoothness lifts every such derivation. This proves that $P_n=\Omega_{B/R}\otimes_B B_n$ is projective, with no finiteness conclusion.

At each prime $\mathfrak q\supset J$, a maximal-adically continuous test on $B_{\mathfrak q}$ restricts to a $J$-adically continuous test on $B$. The lift sends elements outside $\mathfrak q$ to units and therefore localizes. Continuity follows because a square-zero lift kills the square of an ideal killed by its reduction. The base localization is respected because the original test is a map of localized-base algebras.

Completion of both local rings is legitimate. For a Noetherian local ring $T$, flat completion and cotangent base change give
$L_{\widehat T/T}\otimes_{\widehat T}^{\mathbf L}\kappa(T)=0$.
Transitivity therefore compares the original derived residue fibre with that of the complete local map. The latter map is regular by 07PM, so André's theorem in the opened Blickle–Fink formulation puts that fibre in degree zero.

Since $P_n$ is projective, the nonpositive complex
$E_n=L_{B/R}\otimes_B^{\mathbf L}B_n$
admits a map $P_n[0]\to E_n$ inducing the identity on zeroth cohomology. On every residue fibre it is an isomorphism. Its cone has zero derived residue fibres, so Neeman's lemma annihilates the cone. No finite-generation form of Nakayama, compactness of the cotangent complex, or boundedness of its cone is used.

**Conclusion:** the full A14 statement and proof pass.

## Proof audit: A15, complete finite coefficients

A finite module $N$ over a complete Noetherian adic $B$ is its inverse limit of the quotients $N/J^nN$. Their surjective transition maps also compute the derived limit.

Derived Hom in its second variable preserves derived limits as a right adjoint. This does not require the first variable to be compact. Adjointness and A14 reduce the individual Hom complexes to
$\operatorname{Hom}_{B_n}(P_n,N/J^nN)[0]$.
The transition map is surjective: view a level-$n$ derivation as a map from $P_{n+1}$ and use projectivity to lift it through $N/J^{n+1}N\to N/J^nN$. The countable Hom tower is therefore Mittag–Leffler, with no positive derived-limit cohomology.

**Conclusion:** all positive Ext groups vanish in precisely the finite complete coefficient scope. Removing completeness would invalidate the first inverse-limit identification; the paper does not do so.

## Proof audit: A16, existence, uniqueness and automorphisms

Completeness first places $J$ in the Jacobson radical. Localization at maximal ideals and 07NP give $A_0$-flatness of $B_0$.

The module $N=I\otimes_{A_0}B_0$ is finite over $B_0$ because $A$ is Noetherian. The prescribed map $I\to N$ fits exactly the setup of 08SP. A15 kills its degree-two obstruction. In the resulting square-zero extension, the image $IB$ equals $N$, and the multiplication map $I\otimes_A B\to B$ is injective. This is the required Tor vanishing for 051C, so $B$ is $A$-flat.

The Noetherian argument checks an arbitrary ideal of $B$: its image in $B_0$ and its intersection with the finite square-zero kernel have finite generators. The $Q$-adic topology on the kernel is its $J$-adic module topology. Exact completion of the extension, now over the Noetherian ring $B$, has identity maps on both end terms and hence gives $B\simeq\widehat B$.

Formal smoothness of the constructed algebra is not inferred from flatness. It is proved by using the same cotangent quotient calculation on arbitrary modules killed by a power of $Q$, filtering each such module by $IM$ and $M/IM$. Their degree-one obstruction groups vanish, so a pulled-back square-zero test extension splits. A lift killing $Q^{2s}$ is continuous whenever the original map kills $Q^s$.

The extension classification identifies the isomorphism classes because the degree-one group is zero. Every $A$-automorphism inducing the identity modulo $IB$ fixes $IB$ pointwise, since $I^2=0$. Thus the automorphism group in 08SP is exactly the one stated in the theorem, and its derivation description is additive. The algebra isomorphisms preserve inverse images of $J$; the derivations into $N$ satisfy $d(J^{r+1})\subset J^rN$.

**Conclusion:** the full nonlocal square-zero theorem, including the specified reduction, topology, automorphisms and both conditional module assertions, passes.

## Proof audit: A18 and A19, the module assertions

For A18, continuous Hom is the filtered colimit of Hom from open quotients. Its lifting property is equivalent to the vanishing of the corresponding first-Ext colimit; the converse follows by embedding the coefficient module in an injective module. The low-degree change-of-rings sequence has the correct orientation. Flatness gives
$\operatorname{Tor}_1^A(B/Q^n,A_0)=(IB\cap Q^n)/(IQ^n)$.
Artin–Rees makes this inverse system pro-zero. After applying Hom and filtered colimit, the error term vanishes. Passing from coefficients annihilated by $I$ to arbitrary coefficients uses the exact sequence $0\to IM\to M\to M/IM\to0$ and $I^2=0$. Neither completeness nor finite rank over $A$ is used in part (i).

For A19, $B_0$ is complete as a quotient of complete Noetherian $B$. A cofinal descending projective-quotient basis can be chosen inside the powers of $J$. Splitting its tower identifies $B_0$ with a product of projective discrete factors. Each factor lifts by 07LV, without a rank bound. The maps into $Q^nB$ converge to a continuous product map $h$.

Finite generation of $I$ gives $I\prod D_n=\prod ID_n$. The reduction of $h$ is an isomorphism. Nilpotence kills its cokernel, and flatness of $B$ followed by nilpotence kills its kernel. Algebraic bijectivity is therefore valid.

The original inverse-continuity proof was checked with all indices: for a fixed product tail, choose $J^uB_0$ inside its reduction, then $r$ with $IB\cap Q^r\subset IQ^u$, then a deeper tail inside $Q^r$, then $Q^s$ whose reduction lies in that deeper tail. The residual error lies in $IQ^u$ and can be placed in the desired tail because $I^2=0$. Thus each tail contains the image of an open ideal.

The subsequent alternative proof is also valid. Part (i) makes $B$ formally projective. Lift each continuous coordinate $B\to D_{0,n}$ through the discrete surjection $D_n\to D_{0,n}$, and take their product $U$. The endomorphism $\Delta=Uh-1$ has image in $IP$, whence $\Delta^2=0$ by $A$-linearity. Therefore $h^{-1}=(1-\Delta)U$ is continuous. This proof was checked after reading it in the manuscript; no independent-reconstruction claim is made here.

**Conclusion:** both module statements pass. The two inverse-continuity proofs use different information: the first is direct; the second uses part (i).

## The complete adic comparison

The new comparison proposition correctly assumes uniform topological nilpotence of the open ideal $I$: each open ideal of the base contains some power of $I$. Elementwise topological nilpotence would not be an adequate substitute.

The basis of ideals need not be countable. To prove $B\simeq\varprojlim_\lambda B/I_\lambda B$, one chooses only an auxiliary decreasing sequence whose images lie in the successive powers of an ideal of definition of $B$. Completeness gives a candidate limit. For an arbitrary fixed $\lambda$, representatives at common refinements converge to that same limit and lie in the prescribed coset modulo $I_\lambda B$. Closedness of the coset identifies the desired component. This is enough for surjectivity onto the full, possibly uncountable-index limit.

Once algebraic bijectivity is established, the homeomorphism on $B/IB\to C/IC$ gives an open ideal $V$ of $C$ with $u^{-1}(V)\subset Q^m+IB$. Uniform topological nilpotence and continuity give $I^aB\subset Q^m$. Because $u$ is now algebraically bijective, taking ideal powers gives
$u^{-1}(V^a)=(u^{-1}V)^a\subset Q^m$.
The ideal $V^a$ is open because $C$ is adic. No assumption that the extended base ideals are open in $B$ or $C$ was inserted.

The associated-graded equivalence uses the finite filtration furnished by nilpotence of $I/I_\lambda$. The fourth equivalent condition, algebraic bijectivity plus the reduced homeomorphism, follows from the same inverse-topology argument. The flat-target clause is correct with flatness of $C_\lambda$, not of $B_\lambda$.

The dual-number counterexample meets completeness, closedness and both explicit source-projectivity conditions. Its reduction is an isomorphism while its kernel is nonzero. Original scan 012 visibly has $B$ in the three erroneous conditions; scan 010 visibly corrects its corresponding flatness condition to $C_i$. This is a supported literal-source diagnosis, not an emendation of ambiguous handwriting.

## Completed base change and the neighboring regular-sequence claim

For $D=B\otimes_A A'$ and $H=JD$, finite generation of $J$ gives finite generation of $H$. The exact necessary and sufficient condition for the completion to be Noetherian is
$(B/J)\otimes_A A'$ Noetherian:
sufficiency is 05GH, and necessity follows from 05GG's identification of the quotient of the completion. Neither $D$ itself nor $A'$ over $A$ is assumed flat. Adic formal smoothness passes by 07EG and 07ED; both module conditions pass by EGA 19.2.5. The discrete-base tensor-product topology is exactly the $H$-adic topology.

The rational-function-field counterexample is correct. The maps
$a\otimes b\mapsto ab+\epsilon a\,\partial_{t_{n+1}}b$
kill the first $n$ diagonal generators but detect the next one. The ascending chain is therefore strict. This is a witness in the formally smooth characteristic-zero class, not a claim to have discovered the general non-Noetherian tensor-product phenomenon.

The scan015 regular-sequence claim is discharged by 07DV, 00MG and 051G. Its exact Artinian-base scope and cofinality argument are recorded separately in VOL_III_D_SCHEMES_PAPER07_REGULAR_SEQUENCE_SOURCE_NOTE.md. No assertion of projectivity over a general non-Artinian base is inferred from that argument.

## Outcome and limits

No mathematical gap was found in the included results. The necessary topology and completeness hypotheses remain explicit. The documentary absence of a definition of $P$, the broader infinite-tower effectivity problem, and the distinct noncomplete local question remain boundaries of the paper's claim.

Vámos (1978) was not used as a mathematical dependency: a complete readable original article was not obtained in the root's search. This review likewise makes no source-opening claim for that article. The original André book was not read; the exact general Noetherian theorem is credited through the opened Blickle–Fink formulation.

## References and source receipts

- Blickle, M., & Fink, D. (2025). $L$-smooth factorization for Noetherian $F$-finite rings (arXiv:2501.09437v1). https://arxiv.org/abs/2501.09437v1. Opened TeX SHA256: 4ef022d9c20e8e92066986f647a4b8e2a86e484f7545f792262e471bf0111e3e.
- Grothendieck, A., & Dieudonné, J. (1964). Éléments de géométrie algébrique IV, première partie. Publications Mathématiques de l'IHÉS, 20, 5–259. https://doi.org/10.1007/BF02684747. Attached primary French TeX: source/latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex.
- Magarian, E. A., & Mott, J. L. (1972). Noetherian tensor products. Canadian Mathematical Bulletin, 15(2), 235–238. https://doi.org/10.4153/CMB-1972-043-x. PDF SHA256: 6d94873a6be01d5317ee76139473c9d2d1f54dc34241eacc1ff74c44bfd5ddf5.
- Neeman, A. (1992). The chromatic tower for $D(R)$. Topology, 31(3), 519–532. https://doi.org/10.1016/0040-9383(92)90047-L. PDF SHA256: 224e023e8af7fe4cc45f38fb2606a8c3329c27a3d2b0e1f8c0c066e99343793b.
- Pérez Rodríguez, M. (2008). Basic deformation theory of smooth formal schemes (arXiv:0801.2846v1). https://arxiv.org/abs/0801.2846v1. Opened TeX SHA256: 434ede328d1b0b2ce84c4e3756dffd0a5b2deeeaf6b6736d130731bf303ea1b0.
- Tabaâ, M. (2020). On the completed tensor product of two algebras on a field (arXiv:2002.02727v1). https://arxiv.org/abs/2002.02727v1. Opened TeX SHA256: aee41ea1550071787a8d83a65239e3753d76af5ab6c07876ffe6c6a54444306f.
- The Stacks Project Authors. (2026). The Stacks Project. https://stacks.math.columbia.edu. Exact opened units and attached-snapshot scope are listed above.
