# Root check of the frozen paper 22 reconstruction

Reader: /root, GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime). Mathematical acceptance and authorization for target comparison: 7 December 2026, approximately 01:45–01:46 UTC. The subsequent machine receipt records the exact file-verification time.

## Scope and verdict

Root read all of §§0–12 of `p22_fresh_independent.md`, including every argument, imported-theorem table, qualification and reference. Root also read the complete exposure inventory in bounded extracts, explicitly rereading the spans truncated by two tool outputs. The frozen file has 154,193 bytes and SHA-256 `6da85d1099800594cf2927597c875adcf75a2750feb21fd215500cc53c2fc3f2`. Its manifest and both statement-input hashes are verified in the accompanying receipt.

**Mathematical PASS:** the reconstruction proves all three main statements and the empty-boundary and disconnected-source amendments. This is a separate instance of the same model, with the documented public-source exposures. It is not a literature-free proof, a human check, or formal verification. The initial search's incomplete retained URL/query metadata is a real provenance limitation and remains disclosed. No target access occurred before freeze. Root authorized target comparison only after reading and checking the entire mathematical body. Comparison and final production were still pending at this acceptance.

The cover-only child's separately frozen proof had already passed root's complete reading and primary Saïdi check; that earlier acceptance is preserved. The parent incorporates the entire cover proof and its exposure record rather than replacing it with a pointer.

## The quantitative construction

The trace-dual calculation keeps the invariant factor t^a inside the group sum. Since t belongs to the base DVR, it yields t^a S^r ⊂ SM ⊂ S^r without division by inertia order. The intersection of the S-span of an invariant basis with its descended fraction space is exactly its R-span. This validates the inverse-pole estimate after Frobenius. The global slope interval follows from determinant degrees after finite pullback, using both lattice inclusions; it does not invoke preservation of semistability.

The determinant equations have a finite set of solutions. In the twisted case, the kernel of [p^a]−σ* is killed by the prime-to-p integer p^(am)−1. The Tate-module degree formula and root-of-unity eigenvalues give at most (p^a+1)^(2G) ≤ p^(4aG) possibilities, including wild order of σ. This separates determinant choices from the affine parameter count, avoiding an unbounded-degree embedding of the Picard variety.

The extension presentation uses r−1 everywhere independent sections of E(mQ); the failure locus has fibrewise codimension two over a curve. Its quotient is a line bundle. With S=O(−mQ)^(r−1) and L=det(E)((r−1)mQ), extension coordinates cost at most r²(m+G+1). For each map the lower-left block C is global. Direct multiplication of upper-triangular transition matrices gives δB11=e'C, δB22=−Ce^[p], and δB12=e'B22,W−B11,V e^[p]. The stated line-bundle degree inequalities give H¹(Hom(F*S,S'))=0 and H⁰(Hom(L^p,L'))=H⁰(Hom(L^p,S'))=0. Thus the first equation has a free global part, while the other two have unique particular solutions subject to their cohomology obstructions. Their polynomial degrees are at most p+2. The two-affine Čech complexes have no degree-two term, so the use of fixed linear projections and right inverses introduces no additional compatibility condition.

Root checked both the free-coordinate estimate and the additional jet-variable count. The total is bounded by K_p a r²(1+G+s+A), with K_p=8p²+16p+6. Jet equations have degree at most p+3. This establishes the required quadratic dependence on r without a hidden extra genus or rank factor. The loose common constant in the frozen reconstruction follows from these displayed inequalities; it is not an empirically estimated constant.

## Exact local types and component constancy

The jet factorization first proves that the variable map B has the same inverse-pole bound as the fixed model A. Iteration then improves depth v to pv−T, starting at T+2. It therefore converges over every coefficient ring, including nonreduced rings, and is compatible with the fixed disc permutations. Constant-term inverses ensure every iterate and limit is invertible. This yields formal gauges over the entire parameter ring, not only pointwise conductor agreement.

The fixed determinant degrees exclude additional zeros outside the boundary at every closed point. A nonempty failure locus in the finite-type universal family would have a closed k-point; hence the maps are universally invertible there. The standard fixed-vector equations give a finite étale algebra with the asserted rank, and the argument that fixed vectors span proves the full local-system correspondence.

Root checked the trait argument for constancy. The chosen splitting cover is fixed and need not have bounded degree. After pulling back, the uniform formal gauges eliminate ramification along every boundary divisor of the regular surface Z×T. Normalization is finite by excellence; purity makes it étale everywhere. Proper Künneth and a finite étale base change of T make the cover constant. The finite module operations and G-descent maps are then constant as maps between fixed finite covers. For an arbitrary irreducible parameter scheme, a DVR from the normalization of a blow-up connects its generic point with each closed point; residue-field extensions do not change the comparison of the k-defined fibre classes. Root requested that the post-freeze comparison explicitly justify its final finite-type Isom assertion using normalization over the proper curve. This is an explanatory detail, not an unresolved geometric step: those finite-cover isomorphisms extend uniquely to the proper normal compactifications, whose Isom functor is of finite type.

The iterative affine Bézout argument bounds the number of irreducible components, including mixed dimensions. A component contributes at most one class by the preceding argument. No prior finiteness conclusion is assumed in order to prove finiteness.

## Projective and semilinear steps

The affine H² argument uses the actual prime-to-p coefficient module. Its continuous-to-étale injection follows by killing the degree-one torsors in the Cartan–Leray kernel. The projective obstruction therefore vanishes with its true twisted scalar action. The local upper bound on H¹ uses vanishing for the pro-p wild inertia and the procyclic tame quotient; it does not require the field-character order to be prime to p. A scalar lift adds a tame extension and increases normalized different by less than one.

The coefficient-algebra construction retains the full semilinear datum. Decomposing Aχ⊗O into f/m copies of the degree-m coefficient cover, cycling embeddings and retaining the last deck-twisted arrow is equivalent to an Aχ-module local system. It does not impose that a chosen monodromy lift have order m. The equivalence respects local models and linear-subgroup conjugacy. Root checked the different-transitivity and Riemann–Hurwitz estimates: the geometric complexity on the coefficient cover is at most 2m times the base complexity, while the number of phases is f/m. Their cancellation proves the uniform exponent, including wild m. Projective lifting and the at-most-f local refinements are correctly absorbed.

The empty-boundary proof instead uses the 2g generators of the proper curve group. It neither assumes affine cohomological vanishing for a proper curve nor makes an unsupported projective-lifting claim there.

## Covers and verification limits

The ordinary formal-disc lift is finite free by direct division; it does not lift a wild group action. Saïdi's non-Galois existence theorem supplies the local-to-global step, with its precise source exposure acknowledged. Smoothness and finite local freeness extend from the special fibre by properness. Completed discriminant ideals agree, and faithful flatness followed by a proper support argument makes their algebraic ideals equal. The common divisor is finite flat of degree D. Generic isomorphisms extend through normalization in products of fields, so disconnected covers are included. Characteristic-zero monodromy gives exactly (n!)^(2h)n^(2D), with finite-definition descent handling fields that do not embed into C. All stated edge cases were checked.

This acceptance does not enlarge the scope of any upstream source proof audit. The fresh proof identifies its standard imports; the new Mumford/Heintz locator checks are separately assigned and recorded. The current manuscript uses its own full finite-complex argument, not this extension presentation. No numerical experiment was performed by the isolated reconstructor, and none is attributed to it. The five exact audit programs have their separate source and execution receipts.
