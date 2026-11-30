# Paper XX: complete pinned-source comparison, V2

Recorded 2026-11-30T09:35:24.331125+00:00; GPT-6 Astra (OpenAI); ChatGPT Pro mode; effort not exposed; /root/sa23_audit.

Twenty-four complete pinned units are compared. Eighteen were read in the initial source audit and six in the target pass; no inherited placement read is represented as a fresh read. The exact section03AG citation in the paper is resolved to definition03AH and its immediately following invertibility sentence, not a claimed new whole-section pass. No whole equality with a Stacks tag is asserted.

## 06PH — bootstrap-lemma-quotient-free-action

`source/stacks/source/bootstrap.tex`; statement 1984-2000; proof 2002-2024.

**Whole source scope.** S scheme, X→B algebraic spaces over S, G/B a group algebraic space, a free action G×_B X→X, G/B flat locally finitely presented. Then X/G is an algebraic space, X→X/G is surjective flat locally finitely presented, and X is an fppf G-torsor.

**Comparison.** Exact known general theorem containing geo-Kd as G=GL_n; proves the positive direction and torsor conclusion of printed main A. Does not supply the converse or the nonflat example.

## 06PL — criteria-lemma-BG-algebraic

`source/stacks/source/criteria.tex`; statement 3214-3225; proof 3227-3255.

**Whole source scope.** For a group algebraic space G/B, B an algebraic space over a scheme S, with the trivial action on B, [B/G] is algebraic iff G/B is flat and locally finitely presented.

**Comparison.** Known algebraicity criterion for BG. The converse in A additionally needs the verified equivalence [H/G / H]≃BG; that equivalence is not the conclusion of this source unit.

## 06FI — criteria-theorem-flat-groupoid-gives-algebraic-stack

`source/stacks/source/criteria.tex`; statement 3027-3033; proof 3035-3045.

**Whole source scope.** For a groupoid (U,R,s,t,c) in algebraic spaces over an allowed scheme S, flat locally finitely presented s and t imply [U/R] is algebraic.

**Comparison.** Applied to the smooth GL_n action on an assumed algebraic-space orbit sheaf. It does not assert algebraicity for nonflat groupoids.

## 06PK — criteria-lemma-group-quotient-algebraic

`source/stacks/source/criteria.tex`; statement 3167-3186; proof 3188-3212.

**Whole source scope.** For G/B acting on X/B, [X/G] is algebraic iff some X'→X has orbit-saturating G×_B X'→X surjective as a sheaf and both projections from triples (x1',g,x2') with φ(x1')=gφ(x2') are flat locally finitely presented.

**Comparison.** Full source unit read after root requested a bounded proof audit. Its two final displayed maps contain local projection defects; corrected maps and inverse-action identification are recorded separately. The statement is not refuted.

## 02ZI — stacks-definition-stack-in-groupoids

`source/stacks/source/stacks.tex`; statement 931-946; proof definition/remark; no separate proof.

**Whole source scope.** A stack in groupoids over a site is a category fibred in groupoids whose Isom presheaves are sheaves and all descent data on coverings are effective.

**Comparison.** These exact axioms supply uniqueness/gluing/effectivity in general rigid descent. The definition does not itself state the automatic unique-cocycle consequence or Galois application.

## 04US — examples-stacks-lemma-torsors-stack-in-groupoids

`source/stacks/source/examples-stacks.tex`; statement 1121-1130; proof 1132-1138.

**Whole source scope.** For B/S an algebraic space and G/B a group algebraic space, the category of fppf G-torsors over schemes mapping to B forms a stack in groupoids, up to the stated smallness replacement.

**Comparison.** Provides the torsor-stack framework for arbitrary G; it does not assert that this stack is algebraic without flatness and finite presentation.

## 04UT — examples-stacks-lemma-compare-torsors

`source/stacks/source/examples-stacks.tex`; statement 1140-1152; proof 1154-1163.

**Whole source scope.** For any group algebraic space G/B, the functor sending a representable fppf torsor to its fppf sheaf is an equivalence between the two indicated torsor stacks.

**Comparison.** No flatness hypothesis is imposed here. Affine G additionally makes torsors schemes by effective affine descent; that additional affineness assertion is a separate known input.

## 0CQJ — examples-stacks-lemma-classifying-stacks

`source/stacks/source/examples-stacks.tex`; statement 1458-1476; proof 1478-1508.

**Whole source scope.** For arbitrary G/B, [B/G], the explicitly defined quotient stack, representable fppf G-torsors, and sheaf torsors are canonically equivalent. With G/B flat locally finitely presented they also agree with the fpqc principal homogeneous-space category.

**Comparison.** This prevents substituting fpqc and fppf conventions silently. It provides BG identification, not a finite-flat Hopf algebra criterion or relative bundle-stack theorem.

## 03AJ — sites-cohomology-lemma-torsors-h1

`source/stacks/source/sites-cohomology.tex`; statement 290-296; proof 298-361.

**Whole source scope.** For a site C and an abelian sheaf H, H¹(C,H) is canonically in bijection with isomorphism classes of H-torsors.

**Comparison.** Use for commutative G and α_p. Noncommutative H¹ in geo-Kf is a pointed torsor-class set, not an application of this abelian derived-functor statement.

## 03P2 — etale-cohomology-theorem-zariski-fpqc-quasi-coherent

`source/stacks/source/etale-cohomology.tex`; statement 2279-2297; proof 2299-2375.

**Whole source scope.** For a scheme S and quasi-coherent O_S-module F, usual Zariski cohomology equals cohomology of F^a on the big fppf, syntomic, smooth, étale or Zariski site, or the small étale site, in every degree p≥0.

**Comparison.** Combined with 01XB this gives H¹_fppf(Spec R,G_a)=0. It does not state the Frobenius exact sequence, α_p class formula, or its complete morphism groupoid.

## 01XB — coherent-lemma-quasi-coherent-affine-cohomology-zero

`source/stacks/source/coherent.tex`; statement 145-155; proof 157-174.

**Whole source scope.** For any scheme X, quasi-coherent O_X-module F and affine open U⊂X, H^p(U,F)=0 for every p>0.

**Comparison.** Use with 03P2 for affine additive-group torsors. The full source is stronger in cohomological degree but has no α_p classification.

## 0BND — pione-theorem-fundamental-group

`source/stacks/source/pione.tex`; statement 1216-1249; proof 1251-1267.

**Whole source scope.** For connected X and geometric point x, finite étale X-schemes are equivalent via the fibre functor to finite continuous π₁(X,x)-sets. A change of point gives an isomorphism of groups well defined up to inner conjugacy; a morphism of connected schemes induces the compatible continuous homomorphism.

**Comparison.** The finite constant-group torsor clause follows by imposing simply transitive G-action and choosing a fibre point. This III.C comparison does not cover finite infinitesimal groups, general finite-flat Hopf algebras, or α_p.

## 0498 — groupoids-definition-pseudo-torsor

`source/stacks/source/groupoids.tex`; statement 2120-2135; proof definition/remark; no separate proof.

**Whole source scope.** For a group scheme G/S acting on X/S, a pseudo torsor means G×_S X→X×_S X is an isomorphism; a trivial pseudo torsor has an equivariant isomorphism with G.

**Comparison.** This is the geometric content of the Hopf canonical-map condition. It omits local nonemptiness, which faithful flatness supplies in C. C=0 demonstrates the missing condition.

## 0499 — groupoids-lemma-characterize-trivial-pseudo-torsors

`source/stacks/source/groupoids.tex`; statement 2142-2153; proof 2155-2157.

**Whole source scope.** A pseudo G-torsor is equivalently a scheme whose T-points are empty or a simply transitive G(T)-set for every T/S. Such a pseudo torsor is trivial iff X→S has a section.

**Comparison.** After the faithfully flat cover Spec C, the diagonal provides a section and trivializes the object of C.

## 049A — groupoids-definition-principal-homogeneous-space

`source/stacks/source/groupoids.tex`; statement 2159-2183; proof definition/remark; no separate proof.

**Whole source scope.** A principal homogeneous space is a pseudo torsor with local sections in the fpqc topology by default; a τ-torsor uses a specified Zariski, étale, smooth, syntomic or fppf covering. The terminology quasi-isotrivial and locally trivial denotes étale and Zariski torsors respectively.

**Comparison.** Paper XX's fppf convention must remain explicit, especially for arbitrary nonflat affine groups.

## 049B — groupoids-lemma-torsor

`source/stacks/source/groupoids.tex`; statement 2192-2201; proof 2203-2205.

**Whole source scope.** For a group scheme G/S acting on a scheme X/S and one of the stated topologies τ, X is a τ-torsor iff its represented sheaf is a torsor on the corresponding site.

**Comparison.** Identifies the algebraic criterion's represented torsor with the chosen fppf sheaf convention.

## 049C — groupoids-remark-fun-with-torsors

`source/stacks/source/groupoids.tex`; statement 2207-2231; proof definition/remark; no separate proof.

**Whole source scope.** The remark asks whether surjective pseudo torsors are torsors, whether fppf sheaf torsors are schemes, and whether fpqc torsors are torsors in finer topologies. General answers need extra conditions: over a field the first is positive; for affine G the second is positive by affine descent; for GL_n the third is positive, even Zariski locally.

**Comparison.** Records the precise affine representability input and warns against identifying a canonical isomorphism alone with a torsor under arbitrary nonflat G.

## 0DNP — stacks-morphisms-lemma-smooth-locally-finite-presentation

`source/stacks/source/stacks-morphisms.tex`; statement 7431-7434; proof 7436-7438.

**Whole source scope.** A smooth morphism of algebraic stacks is locally of finite presentation.

**Comparison.** Heinloth–Schmitt Proposition 2.1.1 prints locally finite type and smooth; this unit justifies the canonical lfp wording without pretending it is a literal quotation.

## 0245 — descent-lemma-affine

`source/stacks/source/descent.tex`; statement 9147-9156; proof 9158-9204.

**Whole source scope.** For a scheme S, an fpqc cover X_i→S and a descent datum V_i/X_i, if each V_i→X_i is affine then the datum is effective.

**Comparison.** Affine representability of torsor sheaves and descent of Hopf-coordinate algebras; the conclusion is relative affineness, not absolute affineness.

## 05B2 — descent-lemma-finite-locally-free-descends

`source/stacks/source/descent.tex`; statement 2004-2011; proof 2013-2021.

**Whole source scope.** For a scheme X, quasi-coherent module F and an fpqc cover f_i, finite local freeness of every f_i*F implies finite local freeness of F.

**Comparison.** Descent of C as a finite locally free R-module in C; does not by itself supply coactions, faithful flatness or the torsor canonical isomorphism.

## 022Z — groupoids-definition-action-group-scheme

`source/stacks/source/groupoids.tex`; statement 2025-2040; proof definition/remark; no separate proof.

**Whole source scope.** For a group scheme G/S, an action on X/S is an S-morphism G×X→X inducing a group action on every test-scheme point set; equivariance is required on all such point sets.

**Comparison.** The paper’s right-action convention is the opposite-side formulation of this definition. No classification theorem is stated here.

## 07S1 — groupoids-definition-free-action

`source/stacks/source/groupoids.tex`; statement 2071-2079; proof definition/remark; no separate proof.

**Whole source scope.** An action of a group scheme G/S on X/S is free if the action of G(T) on X(T) is free for every S-scheme T.

**Comparison.** Exact intended all-test-scheme definition; it is stronger than absence of a common fixed geometric point.

## 07S2 — groupoids-lemma-free-action

`source/stacks/source/groupoids.tex`; statement 2081-2089; proof 2091-2093.

**Whole source scope.** For an action as in07S1, freeness is equivalent to the map G×X→X×X, (g,x)↦(gx,x), being a monomorphism.

**Comparison.** Supports the stated stabilizer/freeness interpretation; the square-action example is a separate explicit counterexample to a weaker reading.

## 03AH — sites-cohomology-definition-torsor

`source/stacks/source/sites-cohomology.tex`; statement 241-272; proof definition/remark; no separate proof.

**Whole source scope.** For any site and any possibly noncommutative group sheaf, a pseudo-torsor is a sheaf whose nonempty sections are simply transitive sets; a torsor additionally has local sections on covers of every site object. Morphisms are equivariant sheaf maps.

**Comparison.** Used with the following untagged sentence at275 that every torsor morphism is invertible. This is the exact bounded content cited through section03AG in C; no full-section theorem equality is inferred.

