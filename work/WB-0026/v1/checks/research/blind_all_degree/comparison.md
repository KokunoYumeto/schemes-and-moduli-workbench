# Post-freeze comparison of the two all-degree Hasse proofs

Reviewer: GPT-6 Astra Pro, `/root/blind_block`; same-model review, no human or formal validation claim.

## 1. Freeze and first new exposures

The independent reconstruction was frozen at **2026-11-27 09:34:32 UTC**, before either author proof below was opened.

- Frozen report SHA-256: `0cc68b2011d714c1755d4730481606c7db340e59a2d83dbdc27d88ca4ec16398`.
- Freeze manifest SHA-256: `b900c094a78d3e52791946896b5afac63eee5614557549592bae920fc307c1d1`.

After the parent expressly authorized comparison, the following files were read in full:

1. `return/research/block/ALL_DEGREE_HASSE_CANDIDATE.md`, SHA-256 `dd9f9d6b4b2b847787fd718d4e3f77d24589a5e320c2c5994deec22202d9ad02`. First new exposure recorded at **09:35:09 UTC**.
2. `return/workbench/papers/monodromy/all_degree_hasse.tex`, SHA-256 `9351e906c2da590ded8a31d3cf4282cfa23cb8542c6d8b44d89209516872958a`, read immediately afterward.

The hashes of these author versions were checked again at 09:41:17 UTC. All frozen report, exposure, and attempt bytes were also verified unchanged. This separate note records the comparison; it does not amend the independent freeze.

No `all_degree_image.tex`, final image synthesis, or other new image-proof material was opened. The previously unexposed synthesis boundary is preserved. The referenced `higher_degree.tex` and `BOUNDARY_RESTRICTION.md` were not opened in this comparison either; the restriction needed here was checked directly from the summary in the candidate and the underlying exact sequences.

## 2. Overall verdict

**No mathematical defect was found in either proof.** The author argument and the independent reconstruction use substantially different ways of closing the higher-degree irreducibility problem.

The independent proof uses the two-factor boundary, a Cartier-based simple-tangency lemma, unequal bidegrees, and a four-block argument in degree two. The author proof uses a fixed cubic slice, three irreducible families over varying Picard twists, and explicit regroupings at smooth points of the full Hasse divisor. Its more general simple-contact construction works for any smooth ample curve of the stated class, whereas the frozen reconstruction only needs a smooth ordinary cubic curve.

The comparison below checks the author's additional geometric arguments rather than inferring their validity from the separate theorem proof or the parent's targeted check.

## 3. The theta-product simple-contact construction

### Indecomposable polarization

The smooth ordinary genus-two theta input is valid. A singular irreducible principal theta curve on an abelian surface would have normalization of genus at most one; there are no rational curves, and a genus-one image would be an elliptic translate with self-intersection zero, contradicting theta's self-intersection two. Its divisor sequence identifies its first structure-sheaf cohomology with the ambient one, giving ordinarity.

A constant invariant tangent direction would lift a nonzero invariant vector field to a nowhere-zero section of the curve's tangent bundle. This contradicts its negative degree. Hence the theta Gauss map is nonconstant. For the auxiliary smooth ample curve `E`, the difference map `E × Theta -> A` is generically étale because the two tangent directions can differ. It is finite: `E` cannot equal any translate of theta, by their different numerical classes. Thus a general theta translate meets `E` transversely everywhere. The irreducible through-point incidence then gives the asserted general choice through a general point `x` of `E`.

On `(x-Theta)^2`, the sum of the two parameters is dominant. The first two translates can therefore be made transverse at `x`, with their other intersection `y=a_1+a_2-x` outside `E`; the third parameter can simultaneously be made transverse to `E` and avoid `x`.

The cross-intersection avoidance is genuine. Fixing general `a_1`, each point `z` of its finite intersection with `E` forbids a translate curve of possible third parameters. That forbidden curve can equal the actual moving third-parameter curve only if `z=s-a_1-x`. This exceptional point ranges along a theta translate and cannot lie on `E` identically, since `E` is irreducible of a different class. The remaining exclusions are finite on the second theta-parameter curve. Interchanging the two parameters gives the other cross avoidance. Each defines a nonempty open of the same irreducible parameter surface, so these conditions may be combined.

The added nodality conditions are also nonempty opens. The map giving the first-third parameter difference has image a translate of `[2]Theta+Theta`, which is all of `A`: otherwise all translates of theta by an entire curve would coincide, contradicting its trivial translation stabilizer. The second-third pair is the same. The only potential triple points are `x` and `y`; the latter condition is the inverse image of theta under the dominant map `[2](a_1+a_2)`. Thus the simultaneous avoidance argument does not presume separability of `[2]`.

The resulting three-theta union has ordinary normalization components and only nodes, so its coherent Frobenius is bijective. Its restriction to `E` has precisely one double zero and all other zeros simple.

### Product polarization

Both projections of a smooth ample curve of genus greater than one to the elliptic factors are separable. A zero differential would again give a fixed tangent direction and a nowhere-zero tangent vector field. The branch sets are therefore finite.

With one coordinate fixed, a degree-three elliptic divisor of prescribed sum has one free parameter; its other two coordinates are related by an automorphism. Every branch or repetition condition is proper, including a repetition expressed using the finite multiplication-by-two map. Cross-grid conditions with one fixed coordinate exclude finitely many choices. For two moving coordinates, the two independent elliptic parameters map dominantly to the product surface. Hence all grid incidences except the designated one can be avoided simultaneously. The resulting ordinary nodal grid has exactly the required double zero on the auxiliary curve.

## 4. Intersection determinant, slice formula, and multiplicities

For a smooth cubic `E`, the first-jet incidence is a `P^6`-bundle over `E`. It is irreducible, and the explicit simple-contact point proves its image is a divisor. The finite-intersection determinant has line bundle `O(27)`: in the restriction sequence on the genus-ten curve, the relevant negative line bundle has first cohomology dimension `18+10-1=27`. The omitted point `[E]` has codimension eight and introduces no divisorial component.

At the one-double-point intersection, a local rank-two algebra has equation `z^2+a z+b`. Its linearized Frobenius determinant is `a`. Varying the section through a direction with zero value and nonzero first derivative makes `a` vanish to order exactly one. The other reduced points contribute units. Thus the irreducible support occurs once. This is the correct characteristic-two multiplicity; the usual quadratic discriminant would instead be `a^2`.

The cone assertion is valid: the restricted section depends only on its class modulo the defining section of `E`. The determinant therefore comes from the quotient section space, so vanishes at the vertex `[E]`. Evaluating the other polynomial at `[E]` distinguishes two transverse cubic intersection factors.

The fixed-residual slice formula was checked independently as follows. Let `R` be the union of `m=d-1` smooth ordinary cubics, with only pairwise transverse intersections and no triple points. Its coherent Frobenius is bijective. For the varying cubic `C`, the union sequence expresses the Hasse determinant of `C+R` as the determinant for `C` times the Frobenius determinant of `O_(C intersect R)`; the fixed residual determinant is a nonzero scalar.

Away from the nodes of `R`, normalization gives the product of the individual degree-twenty-seven intersection determinants. If `C` passes through a node of `R`, but is transverse to both branches, its local intersection with `R` has length two. In coordinates `R:xy=0`, varying the value of the cubic equation gives a rank-two algebra with Frobenius determinant a unit times that value. The two normalized branch intersections remain reduced. Each residual-node hyperplane consequently appears exactly once.

There are `18 binom(m,2)=9m(m-1)` such nodes. The total slice degree is

`9 + 27m + 9m(m-1) = 9d^2`,

matching the Euler determinant line. The only excluded common-component points of the cubic slice are the finitely many `[D_j]`, so no additional divisor can be hidden there. This verifies the formula including its node factors and multiplicities, without relying on an unread proposition.

All slice factors are distinct. A positive-degree global factor restricts to a nonzero homogeneous polynomial of the same positive degree because the full restriction is nonzero. Therefore every global component contributes a slice factor, and a repeated global factor is impossible. A general point of each reduced slice factor has nonzero derivative along the slice and is a smooth point of the full Hasse divisor. These conclusions do not assume that a general global member is smooth as a curve.

## 5. The three incidence families and exhaustion

The Picard-twist parameter space and projective multiplication map are well-defined. Ample vanishing gives rank-nine section bundles; normalized Poincaré bundles make the product line bundle the fixed `L^d`, up to a line bundle from the base, which disappears after projectivization. Products of nonzero sections are nonzero on the integral surface, so the multiplication morphism has no indeterminacy.

For type A, pulling back the relative cubic Hasse family by the surjective translation isogeny identifies its projectivized family with the product of the translation base and the integral cubic divisor. Its image is therefore irreducible. The remaining section factors are projective bundles, including the factor whose twist is determined by the others.

For type B, over the point-and-direction base the value and directional derivative impose two independent linear conditions on each selected section. The asserted `P^6`-bundles and their irreducibility are correct. For type C, the three value conditions give `P^7`-bundles. Its open of nonzero, distinct branch directions is nonempty by first-jet surjectivity. In both cases the proper finite-intersection open is nonempty and dense; the union exact sequence proves determinant vanishing there, and closedness extends it to all incidence parameters.

Each irreducible incidence image contains one of the smooth global points supplied by the squarefree slice. This identifies a unique global component containing the entire image, even if that image is smaller than the global component. Permuting the ordered cubics acts on the fixed-product Picard parameter space, so the identified components do not depend on indices.

Exhaustion is valid: every global factor contributes at least one of the cubic, tangency, or node factors of the slice, and its general smooth slice point belongs to the corresponding incidence image. No component supported on singular or nonreduced members can evade this argument.

## 6. Stable corank one and smoothness of the Hasse hypersurface

The conductor calculations are correct. At a two-branch contact of order two, the normalization quotient is the difference of two branch functions modulo `z^2`, giving one invertible constant direction and one Frobenius-zero linear direction. At an ordinary triple point, coordinates straighten the three branches to `x=0`, `y=0`, `x+y=0`. The quotient has two constant-difference directions and one linear direction; all degree-two terms already belong to the local ring. Squaring kills the linear quotient and is bijective on the constant quotient.

Componentwise global constants remove only invertible constant directions. The normalization cohomology is bijective under Frobenius. In the resulting extension, any kernel vector lies in the conductor term. If a kernel vector had a Frobenius preimage, that preimage would also lie in the conductor term, since the normalization quotient is bijective. The one-dimensional kernel there is disjoint from the image. Hence the full system has stable corank one, not just numerical corank one or a specified p-rank.

The derivative calculation also checks. The general Cartier product is symmetric in its two inputs and satisfies `beta(s,s)=s^[2]`; its contraction matrix need not itself be symmetric. This distinction causes no problem in the displayed argument. With right and left kernels `v,alpha` of `M`, the middle Frobenius `M^t` followed by squaring has kernel `k alpha^[1/2]` and image `ker(v^t)`. Stable corank one is exactly `alpha^t v^[2] != 0`. Therefore

`d(det M)_s(v) = c alpha^t M(v)v = c alpha^t v^[2] != 0`.

The ordinary ambient block and ordinary quotient Euler line preserve this stable-corank condition. Thus the specific singular curves constructed by the author really are smooth points of the full coherent Hasse hypersurface.

## 7. The indecomposable regroupings

For the pair join, `Theta_a` and `Theta_(a+2q)` are distinct when `2q != 0`. They meet at `a+q` with equal invariant tangent directions, by inversion symmetry. Their total intersection number is two, so the contact has length exactly two and is their unique intersection.

After imposing the fixed total sum on six parameters, every other pair difference remains dominant. For every triple not containing both members of the special pair, the three parameters vary dominantly in `A^3`; a remaining free parameter absorbs the sum constraint with coefficient one. Triples containing the special pair are excluded by moving the third translate off their unique intersection. The common-point incidence for three independent theta translates has dimension at most five in `A^3`, which has dimension six. Thus the simultaneous open choices asserted in the text are available, also in characteristic two.

The two groupings place the unique contact first within a cubic and then across two ordinary nodal cubics. Each group is a genuine cubic algebraic twist, and the total line bundle remains fixed. The full curve has stable corank one and is smooth on the Hasse divisor. It belongs to both tagged incidence images, which proves the pair of components coincide.

For the triple join, the distinct Gauss directions at `q_1,q_2,q_3` make the three branches transverse at the designated point. The calculation

`Theta intersect (q_1+q_2+Theta) = {q_1,q_2}`

is valid with reduced intersections: inversion identifies the other tangent direction, and the chosen directions differ. Therefore the third translate cannot also pass through the other intersection of the first two. The remaining six translates provide five free surface parameters; every new pair condition is proper, triples with two old components require avoiding finitely many points, and triples with fewer old components are excluded by the same dimension count. The two groupings place the unique triple point within one cubic or across three ordinary nodal cubics. This proves the type-A/type-C join at a smooth Hasse point.

Adding general ordinary cubics preserves the single exceptional singularity and keeps all new intersections nodal and away from existing singularities, so both joins persist in higher degree.

## 8. The product regroupings

The auxiliary smooth ordinary curve in `|2Theta|` exists. Each elliptic `|2·0|` map is separable of degree two because its nontrivial deck transformation is inversion, also in characteristic two. Moving their finite branch sets apart makes the fiber product smooth: one of the two maps is étale at every fiber-product point. Ample vanishing makes the resulting divisor connected, hence irreducible. Separately, the system contains an ordinary nodal two-by-two grid. The smooth and coherent-Frobenius-bijective opens are both nonempty in the same irreducible `P^3`, so they meet.

Both projections of the chosen genus-five curve `Q` are separable. Their nonzero invariant differentials pull back to nonzero canonical sections of degree eight, so ramification occurs. A ramified fiber has intersection length exactly two because the map has degree two.

For the pair join, fixing the ramified vertical fiber leaves two free vertical elliptic parameters and three horizontal ones after the prescribed sums. Each remaining coordinate is dominant; two varying coordinates in different factors vary independently. Branch, repetition, and unwanted grid-on-`Q` conditions are therefore proper. The special contact point is avoided by all horizontal fibers. The two displayed groupings have bidegree `(3,3)`, retain the fixed total line bundle, and move the one contact from within a cubic to across two cubics. All other singularities are nodes.

For the triple join, a point where both projections are unramified gives three distinct tangent directions for `Q` and the two designated fibers. The six additional fibers in each direction leave five free parameters in each elliptic factor after prescribing sums. The same finite exclusions and dominant cross-coordinate maps avoid every unwanted grid point on `Q`, while retaining the designated one. The displayed regrouping puts its three branches in three different ordinary nodal cubic groups. The total class is `(9,9)` in both groupings. Thus the product joins are valid at smooth points of the full Hasse divisor.

## 9. Comparison conclusion and preserved frontier

The author's proof establishes the claimed component joins, reducedness, and nonvanishing with the full coherent definition, and the independent frozen proof establishes the same theorem through a different induction and degree-two obstruction. No correction to either mathematical argument was required by this comparison.

The review is still a same-model reconstruction followed by a same-model comparison. It does not certify unrelated referenced manuscripts that were not opened. In particular, the all-degree geometric/arithmetic image synthesis remains unexposed for the next statement-only task.
