# Paper XVIII — complete Stacks statement comparisons

Pinned source a04446e. These are 27 whole mathematical units, with their standing setups, not keyword candidates. No proposed new tag is minted. Three local source-proof or notation corrections are kept in a separate staged errata file. The all-topos convention in the paper and selected Q39 source is **Grothendieck topos**; no elementary-topos strengthening is inferred.

## 06XN — derived-lemma-find-existence-computes

`source/stacks/source/derived.tex:5091-5127`; file SHA `a9b8db97c916374012e2ee8dc0ad45d91ff66fd4623feed45058d56b2e913cf9`.

**Full statement scope.** In the triangulated localization situation, F is exact and S a compatible saturated multiplicative system. A class P with an S-arrow into each object (left-derived orientation), on which F sends S-arrows to isomorphisms, yields an everywhere-defined total left derived functor computed on P; the source also gives the dual right-derived criterion.

**Whole comparison.** Known existence criterion used after specific adaptedness is proved. A does not state the abstract dual criterion, and 06XN does not prove the sheaf/free-bar/RHom hypotheses. No whole equality or whole-source generalization.

**Printed units:** theorem-derived ; proposition-derived-decalage ; proposition-derived-paths. **Read setup/proof:** derived.tex:4518-4530 and5091-5127.

## 05T7 — derived-lemma-subcategory-left-resolution

`source/stacks/source/derived.tex:5301-5384`; file SHA `a9b8db97c916374012e2ee8dc0ad45d91ff66fd4623feed45058d56b2e913cf9`.

**Full statement scope.** For an abelian category and a full class P containing zero such that every object is a quotient of an object of P, every bounded-above complex admits a quasi-isomorphic P-term complex with the same upper bound and termwise-surjective map. The source also treats a complex with bounded-above cohomology after truncation.

**Whole comparison.** Known construction of resolutions, invoked only after free-on-object generation. Does not supply exactness of u! on the resulting arbitrary-differential complexes.

**Printed units:** lemma-derived-free ; theorem-derived ; proposition-derived-decalage. **Read setup/proof:** derived.tex:5301-5384.

## 0FND — derived-lemma-pre-derived-adjoint-functors-general

`source/stacks/source/derived.tex:9516-9567`; file SHA `a9b8db97c916374012e2ee8dc0ad45d91ff66fd4623feed45058d56b2e913cf9`.

**Full statement scope.** For exact triangulated functors F right adjoint to G with the saturated multiplicative systems in the stated localization setup, whenever RF at K and LG at M are defined, the localized Hom groups have the natural adjunction bijection between maps M to RF(K) and maps LG(M) to K, functorially on their domains of definition.

**Whole comparison.** Group-valued localized adjunction only. The printed enriched result has a D(Ab)-valued RHom assertion and boundedness/Ext-acyclicity argument; neither is the complete general triangulated statement.

**Printed units:** proposition-derived-enriched. **Read setup/proof:** derived.tex:9474-9588.

## 0DVC — derived-lemma-pre-derived-adjoint-functors

`source/stacks/source/derived.tex:9569-9588`; file SHA `a9b8db97c916374012e2ee8dc0ad45d91ff66fd4623feed45058d56b2e913cf9`.

**Full statement scope.** For adjoint additive functors between abelian categories, with the indicated one-sided derived functors defined at the objects, there is the corresponding natural derived-category Hom-group adjunction; this is the abelian specialization of the preceding general localization lemma.

**Whole comparison.** Known Hom-group input. It does not assert a complex-valued RHom isomorphism and does not justify treating u* of a target injective resolution as K-injective.

**Printed units:** proposition-derived-enriched. **Read setup/proof:** derived.tex:9516-9588.

## 070J — derived-lemma-bounded-below-injectives-K-injective

`source/stacks/source/derived.tex:9687-9697`; file SHA `a9b8db97c916374012e2ee8dc0ad45d91ff66fd4623feed45058d56b2e913cf9`.

**Full statement scope.** A bounded-below complex of injective objects in an abelian category is K-injective: Hom from every acyclic complex vanishes up to homotopy, equivalently maps in the homotopy and derived categories into it agree.

**Whole comparison.** Known target-resolution input. The paper retains bounded-below K and bounded-above source resolving complex, and separately proves the necessary acyclicity after u*.

**Printed units:** proposition-derived-enriched. **Read setup/proof:** derived.tex:9631-9697; morphism lemma6540-6568.

## 08NC — simplicial-lemma-standard-simplicial

`source/stacks/source/simplicial.tex:6674-6720`; file SHA `62bfddf6957739afe668d3b81a82ab2e66193b6fdb0d348aa88060d3c8f2a4fa`.

**Full statement scope.** For an adjoint pair U:C to D, V:D to C with unit eta and counit epsilon, the functors (UV)^(n+1), faces inserting epsilon and degeneracies inserting U eta V form an augmented simplicial endofunctor X of D.

**Whole comparison.** Known bar construction; the specific collapsed-composite and flatness assertions are additional. The proof has a duplicated s-symbol, separately staged as a local notation correction.

**Printed units:** lemma-derived-composites ; lemma-derived-split ; proposition-derived-fork. **Read setup/proof:** simplicial.tex:6613-6742.

## 08ND — simplicial-lemma-standard-simplicial-homotopy

`source/stacks/source/simplicial.tex:6728-6775`; file SHA `62bfddf6957739afe668d3b81a82ab2e66193b6fdb0d348aa88060d3c8f2a4fa`.

**Full statement scope.** For that general adjunction standard simplicial functor, V composed with X to V and X composed with U to U are homotopy equivalences of simplicial objects, with natural extra degeneracies giving inverse sections.

**Whole comparison.** Known general simplicial fact. The paper uses its additive chain specialization and finite-diagonal argument for arbitrary-differential induced-term complexes. The old Q27b general fact is kept as background, not equated to the specialized printed lemma. Both homotopy expressions in the source proof have the opposite composition order typed, staged separately.

**Printed units:** lemma-derived-split ; theorem-derived ; proposition-derived-decalage. **Read setup/proof:** simplicial.tex:6613-6775.

## 019A — simplicial-lemma-decompose-associated-complexes

`source/stacks/source/simplicial.tex:3815-3896`; file SHA `62bfddf6957739afe668d3b81a82ab2e66193b6fdb0d348aa88060d3c8f2a4fa`.

**Full statement scope.** For any simplicial object U of an abelian category, its normalized chain complex is a functorial direct summand of the associated unnormalized complex: s(U)=N(U) direct-sum D(U), where D is functorial.

**Whole comparison.** Known normalization input for the fork and finite category chains. It is not a claim about the exact comparison map in the fork. The proof factor psi has an incorrect domain, separately staged; the theorem remains valid.

**Printed units:** proposition-derived-fork ; example-derived-integral-sphere. **Read setup/proof:** simplicial.tex:3815-3896.

## 0FKI — simplicial-remark-degenerate-subcomplex

`source/stacks/source/simplicial.tex:3898-3915`; file SHA `62bfddf6957739afe668d3b81a82ab2e66193b6fdb0d348aa88060d3c8f2a4fa`.

**Full statement scope.** In that decomposition, D(U)_n is also the image of the sum of U_m over all surjections [n] to [m] with m<n. For simplicial abelian groups its elements are exactly sums of degenerate simplices.

**Whole comparison.** Known identification used when reducing the standard bar to its normalized chains. Does not compute the fork cohomology or the primitive doubled-simplex generator.

**Printed units:** proposition-derived-fork ; example-derived-integral-sphere. **Read setup/proof:** simplicial.tex:3898-3916.

## 019C — simplicial-lemma-quasi-isomorphism

`source/stacks/source/simplicial.tex:3927-3985`; file SHA `62bfddf6957739afe668d3b81a82ab2e66193b6fdb0d348aa88060d3c8f2a4fa`.

**Full statement scope.** For every simplicial object V in an abelian category, the canonical N(V) to s(V) map is a quasi-isomorphism; equivalently the degenerate summand D(V) is acyclic.

**Whole comparison.** Known normalization theorem. Neither the singular carrier argument nor any finite Smith computation is identified with this source statement.

**Printed units:** proposition-derived-fork ; theorem-star ; example-derived-integral-sphere. **Read setup/proof:** simplicial.tex:3918-3986.

## 015Z — homology-lemma-adjoint-preserve-injectives

`source/stacks/source/homology.tex:7269-7312`; file SHA `c230150f2d30193a92879ac49b19ce04d32fe2ce19304b2c2b4a009b0d6037d8`.

**Full statement scope.** For additive functors u:A to B and v:B to A with u right adjoint to v, preservation of monomorphisms by v is equivalent to exactness of v, and implies that u preserves injective objects. If A has enough injectives, all three conditions are equivalent.

**Whole comparison.** The star proof uses the relevant adjoint orientation: vertex inverse image is a right adjoint to exact evaluation at the terminal star object and therefore preserves injectives. Only that implication is needed; the full source criterion is not the full star theorem.

**Printed units:** theorem-star. **Read setup/proof:** homology.tex:7269-7312.

## 03ES — sites-modules-lemma-flatness-presheaves

`source/stacks/source/sites-modules.tex:4279-4290`; file SHA `0d27cd521ec4704308b0c360f5d152fa7ee070a8ffb929a040eaf203aeb0de89`.

**Full statement scope.** A presheaf of modules on a category whose value at each object is flat over the value ring is flat as a presheaf of modules.

**Whole comparison.** Known pointwise flatness input. The printed arbitrary ringed-topos free-object argument is not a mere equality of these statements.

**Printed units:** lemma-derived-free ; lemma-derived-stars. **Read setup/proof:** sites-modules.tex:4260-4310.

## 03ET — sites-modules-lemma-flatness-sheafification

`source/stacks/source/sites-modules.tex:4292-4303`; file SHA `0d27cd521ec4704308b0c360f5d152fa7ee070a8ffb929a040eaf203aeb0de89`.

**Full statement scope.** For a site C, a presheaf of rings O and a flat presheaf F of O-modules, the sheafification F-sharp is flat over the sheafification O-sharp.

**Whole comparison.** Known sheafification input. The pinned proof explicitly leaves the indicated verification to the reader; no complete printed proof is claimed to have been supplied by the source.

**Printed units:** lemma-derived-free. **Read setup/proof:** sites-modules.tex:4260-4332.

## 03EV — sites-modules-lemma-j-shriek-flat

`source/stacks/source/sites-modules.tex:4388-4419`; file SHA `0d27cd521ec4704308b0c360f5d152fa7ee070a8ffb929a040eaf203aeb0de89`.

**Full statement scope.** For a category with presheaf ring O and object U, extension by zero j_U! O_U is a flat presheaf; for a site and sheaf ring the analogous sheaf is flat.

**Whole comparison.** Known localization-free-object case, compared in both presheaf and sheaf scopes. The target module-adjoint lemma adds arbitrary essential a, scalar change and total generation; no whole same.

**Printed units:** lemma-derived-free. **Read setup/proof:** sites-modules.tex:4385-4420.

## 03EW — sites-modules-lemma-module-quotient-flat

`source/stacks/source/sites-modules.tex:4421-4454`; file SHA `0d27cd521ec4704308b0c360f5d152fa7ee070a8ffb929a040eaf203aeb0de89`.

**Full statement scope.** For a presheaf ring on a category, every module presheaf is a quotient of a direct sum of j_U!O_U and hence of a flat presheaf. For a site and sheaf ring, the analogous two assertions hold for sheaves.

**Whole comparison.** Known enough-flat-generators input with all four clauses retained. It is neither the constructed second-total adaptedness theorem nor a proof that arbitrary transition adjoints preserve all flats.

**Printed units:** lemma-derived-free ; theorem-derived ; proposition-derived-decalage. **Read setup/proof:** sites-modules.tex:4421-4455.

## 03EX — sites-modules-lemma-flat-tor-zero

`source/stacks/source/sites-modules.tex:4456-4519`; file SHA `0d27cd521ec4704308b0c360f5d152fa7ee070a8ffb929a040eaf203aeb0de89`.

**Full statement scope.** A short exact sequence of module presheaves with flat quotient stays exact after tensoring with any module; the same statement holds for sheaves on a ringed site.

**Whole comparison.** Known tensor exactness used in the kernel/flat-cycle argument. Paper rings may be noncommutative, so its left/right formulation is given explicitly rather than falsely labeling the commutative source identical.

**Printed units:** lemma-derived-acyclic-bars. **Read setup/proof:** sites-modules.tex:4456-4528.

## 03EY — sites-modules-lemma-flat-ses

`source/stacks/source/sites-modules.tex:4521-4556`; file SHA `0d27cd521ec4704308b0c360f5d152fa7ee070a8ffb929a040eaf203aeb0de89`.

**Full statement scope.** For a short exact sequence F2 to F1 to F0 of module presheaves, flat F2 and F0 imply flat F1, and flat F1 and F0 imply flat F2. Both assertions also hold for sheaves on a ringed site.

**Whole comparison.** Known extension and kernel flatness. Descending bounded-above induction supplies the printed flat-cycle consequence; it is only a component of acyclicity after collapse.

**Printed units:** lemma-derived-acyclic-bars ; proposition-derived-decalage. **Read setup/proof:** sites-modules.tex:4529-4565.

## 03DI — sites-modules-lemma-extension-by-zero

`source/stacks/source/sites-modules.tex:2057-2143`; file SHA `0d27cd521ec4704308b0c360f5d152fa7ee070a8ffb929a040eaf203aeb0de89`.

**Full statement scope.** For localization j_U of a ringed site at an object U with restricted ring, the sheafified sum over arrows into U defines extension by zero j_U!, left adjoint to restriction on modules, with the stated presheaf and sheaf constructions.

**Whole comparison.** Known special essential morphism. It does not assert the full arbitrary-square base-change iff of the slice lemma or the general scalar-change adjoint formula.

**Printed units:** lemma-derived-free ; lemma-derived-slices. **Read setup/proof:** sites-modules.tex:1990-2157.

## 03DJ — sites-modules-lemma-extension-by-zero-exact

`source/stacks/source/sites-modules.tex:2159-2190`; file SHA `0d27cd521ec4704308b0c360f5d152fa7ee070a8ffb929a040eaf203aeb0de89`.

**Full statement scope.** Extension by zero j_U! for a localization of a ringed site with the restricted ring is exact on modules.

**Whole comparison.** Known localization input; exactness alone is not the geometric detection of a cartesian square, nor does it make the constructed star topoi localizations.

**Printed units:** theorem-localization ; lemma-derived-slices. **Read setup/proof:** sites-modules.tex:2158-2191.

## 08PG — sites-cohomology-example-left-derived-colimits

`source/stacks/source/sites-cohomology.tex:10043-10114`; file SHA `aacf806e8f5a576b0b157003b5ce804f643e57db0eff1e690c59aabfeb8487fa`.

**Full statement scope.** For a small category C with chaotic topology and an abelian presheaf F on C, the complex with degree n sum of F(U0) over chains Un to ... to U0, and the specified coefficient face, computes L_n colim over C-opposite for every n>=0.

**Whole comparison.** A precise full special case of the printed punctual corollary: take I=C-opposite, all A_i=B=Z, M=F in degree zero. Every outer functor is identity, so the nonflat all-module clause applies. The resulting chain order is the stated opposite-category order. The general comma proposition and A also include this case. This is a known special case, not a new priority assertion.

**Printed units:** corollary-derived-punctual ; proposition-derived-comma ; theorem-derived. **Read setup/proof:** sites-cohomology.tex:10015-10120.

## 07AC — sites-cohomology-lemma-existence-derived-lower-shriek

`source/stacks/source/sites-cohomology.tex:9309-9433`; file SHA `aacf806e8f5a576b0b157003b5ce804f643e57db0eff1e690c59aabfeb8487fa`.

**Full statement scope.** For a continuous and cocontinuous site functor u:C to D, with ring on C pulled back from a ring on D, the exact inverse-image functor has an unbounded total left derived adjoint Lg!:D(O_C) to D(O_D); on j_U!O_U it takes the value j_u(U)!O_D.

**Whole comparison.** This known result has geometric pulled-back-ring hypotheses and an unbounded conclusion. A has more varied ring maps and explicit bounded-above H hypotheses, but does not state this whole unbounded conclusion; neither whole equality nor an automatic generalization is recorded.

**Printed units:** theorem-derived. **Read setup/proof:** sites-cohomology.tex:9278-9434.

## 08PC — sites-cohomology-lemma-properties-lower-shriek-fibred-category

`source/stacks/source/sites-cohomology.tex:9828-9928`; file SHA `aacf806e8f5a576b0b157003b5ce804f643e57db0eff1e690c59aabfeb8487fa`.

**Full statement scope.** For a morphism of fibred categories over a common ringed site, with inherited topologies and pulled-back rings, the induced topos map has ordinary module and abelian-sheaf left adjoints commuting with forgetful functors, and unbounded derived left adjoints with the corresponding forgetful compatibility.

**Whole comparison.** All four clauses are retained in the comparison. The arbitrary good fibred-topos bounded H setup of A is different; no claim that A re-proves or generalizes the entire unbounded fibred-site statement.

**Printed units:** theorem-derived ; lemma-derived-composites. **Read setup/proof:** sites-cohomology.tex:9699-9931.

## 08PI — sites-cohomology-lemma-compute-left-derived-pi-shriek-pre

`source/stacks/source/sites-cohomology.tex:10525-10612`; file SHA `aacf806e8f5a576b0b157003b5ce804f643e57db0eff1e690c59aabfeb8487fa`.

**Full statement scope.** In the fibred-category site setup, for an abelian presheaf F and n>=0, define L_n(F) as the sheaf associated to V mapped to H_n(C_V,F restricted to C_V), with the specified restriction maps. Then L_n(F)=L_n(F-sharp).

**Whole comparison.** The exact result is invariance under sheafification of an abelian presheaf, not yet the identification with a derived shriek and not an arbitrary ring-module theorem. Its proof leaves surjectivity as a stated omitted verification. Related to, but not identical with, the bounded-complex arbitrary-topos comma formula.

**Printed units:** proposition-derived-comma. **Read setup/proof:** sites-cohomology.tex:10526-10615.

## 08PJ — sites-cohomology-lemma-compute-left-derived-pi-shriek

`source/stacks/source/sites-cohomology.tex:10614-10675`; file SHA `aacf806e8f5a576b0b157003b5ce804f643e57db0eff1e690c59aabfeb8487fa`.

**Full statement scope.** In the fibred-category site setup, for an abelian sheaf F and n>=0, the sheaf L_n pi!(F) equals the sheaf associated to V mapped to H_n(C_V,F restricted to C_V), with the preceding restriction maps.

**Whole comparison.** Known sheafified degree-n version. The target is a different full bounded-complex statement with explicit H and coefficient transports; no whole same.

**Printed units:** proposition-derived-comma. **Read setup/proof:** sites-cohomology.tex:10616-10675.

## 08PK — sites-cohomology-lemma-compute-left-derived-g-shriek

`source/stacks/source/sites-cohomology.tex:10677-10732`; file SHA `aacf806e8f5a576b0b157003b5ce804f643e57db0eff1e690c59aabfeb8487fa`.

**Full statement scope.** For a morphism of fibred categories over a site, an abelian sheaf F-prime on C-prime, and n>=0, L_n g!(F-prime) is the sheaf associated to U mapped to H_n(I_U,F-prime_U). Objects of I_U are (U-prime,phi:U to u(U-prime)) with phi over the identity of the base object; F-prime_U evaluates at U-prime.

**Whole comparison.** The comma orientation and sheafification hypotheses are retained. The source is not a theorem that the particular one-sided pseudo-category nerve comparison is always a derived isomorphism.

**Printed units:** proposition-derived-comma ; proposition-derived-decalage. **Read setup/proof:** sites-cohomology.tex:10676-10734.

## 0D9Z — spaces-simplicial-lemma-hypercovering-descent-modules

`source/stacks/source/spaces-simplicial.tex:4474-4490`; file SHA `85a26b9c747915ca957699aec766c455cc53173df74bf1d0425c4d1aa38ac755`.

**Full statement scope.** For a site C with equalizers and fibre products, a sheaf of rings O_C and a hypercovering K, the augmentation a from the associated total site with pulled-back ring has a* fully faithful on modules with essential image the cartesian modules; a_* is a quasi-inverse on that image.

**Whole comparison.** A genuine hypercover is required. The star examples only satisfy the stated one-sided pseudo-category conditions and do not refute this theorem. The broader source section tag 0D9Y is refined to this unit without calling the section obsolete.

**Printed units:** theorem-nerve ; theorem-star. **Read setup/proof:** spaces-simplicial.tex:4380-4490, including complete ambient setup.

## 0DA0 — spaces-simplicial-lemma-hypercovering-descent-bounded-modules

`source/stacks/source/spaces-simplicial.tex:4492-4512`; file SHA `85a26b9c747915ca957699aec766c455cc53173df74bf1d0425c4d1aa38ac755`.

**Full statement scope.** For the same ringed site with equalizers/fibre products and hypercover K, for every E in the unbounded D(O_C), the unit E to Ra_* La*E is an isomorphism; the ring is a^-1O_C and therefore La*=a^-1.

**Whole comparison.** The label contains bounded but the actual statement is unbounded. The required hypercover and constant-pullback conditions are retained. No implication from merely one-sided pseudo-category plus (I) is asserted.

**Printed units:** theorem-nerve ; theorem-star. **Read setup/proof:** spaces-simplicial.tex:4380-4512, including complete ambient setup.

