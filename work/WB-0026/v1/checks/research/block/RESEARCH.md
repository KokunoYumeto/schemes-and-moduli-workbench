# Natural-block and full-image research — 27 November 2026

## Scope check

The supplied theorem `E:POLISH_CRISTAUX:thm:natural-block` is a source-isogeny theorem, not an all-surfaces degree-one theorem: an ordinary principally polarized source B whose |3Θ_B| relative image is GL8, with an incoming odd multiplier-n isogeny B→A, gives a natural GL8 block only for d≥n+1. The supplied `cor:uniform-block` gives an eventual threshold n=ℓ^(2R), not n=1.

The exact statement `E:POLISH_CRISTAUX:cor:full-image-reduction` additionally requires irreducibility of W, the common kernel of invariant covectors. Its last sentence explicitly declines to assert it. Producing a block for d≥2 would close one gate, but would not make the full-image assertion unconditional. This observation corrects the task's informal implication; it does not refute the geometric conjecture.

## Targeted checks already performed

1. Read the statements and proofs of natural-module H1 vanishing and the translation lemma in Paper21 lines 1920–1973. The commuting elementary-transvection calculation is valid for n≥4. The translation-kernel argument uses all rows of a stable matrix subspace, and the cohomological fixed-lift contradiction is valid.
2. Read the complete full-image criterion and proof, lines 2522–2578. It is valid conditional on McLaughlin's classification as stated. Opened/downloaded Kantor–Seress, *Black box classical groups*, author manuscript, Theorem 3.6, printed p.22. Its four alternatives are SL, Sp, characteristic-two orthogonal groups, and the two even-dimensional symmetric permutation modules. All proper alternatives preserve a nondegenerate alternating form. The natural GL(U) block makes such a form degenerate.
3. Read the complete natural-block proof, lines 2284–2507, including source-node ordering, the odd-isogeny norm family, the attachment symmetric group, the module extension, and the dense-open passage. No defect found in the elementary group extraction. The geometric simple-contact argument and the proof of the incoming uniform multiplier remain background dependencies rather than completed independent checks.
4. Read the SA15 all-degree induction proof. Before its primitive-prime-divisor step it establishes transitivity on nonzero vectors using the theta-orbit theorem. The primitive-prime elements are then used in a classification of transitive linear groups. That transitivity input has no established analogue in the abelian-surface setting here.

## Approaches attempted and exact obstacles

### A. Direct transfer of the plane-curve endgame

Producing elements with irreducible blocks of consecutive dimensions greater than half of dim W is insufficient without transitivity. General parabolics have all these elements and the natural GL8 subgroup, zero invariant vectors, prescribed invariant covectors, and scalar commuting endomorphisms, but W remains reducible. A complete proof is in Proposition 5.1 of the manuscript, and the exact prime/order certificate is in the workbench. This obstructs the proposed inference, not a geometric theorem.

### B. Theta group orbits of the Hasse components

The one-orbit shear lemma in the supplied paper makes W absolutely irreducible for the extended monodromy group whenever the theta translations are transitive on Hasse components. A refinement replaces its sufficient condition ℓ>dim V by gcd(|Gtilde/G|,dim W)=1; see the manuscript. For odd d, N=(3d)^2, W has dimension N−1, and every prime dividing the theta group order divides 3d, so this numerical obstruction disappears. The remaining gate is one theta orbit of Hasse components, not established for the composite polarization type (3d,3d).

For degree one, the degree-nine determinant and the (Z/3)^4 theta group do not themselves imply one orbit: the central-character argument permits lower-degree invariant factors. No irreducibility proof has been obtained from this argument.

### C. Frobenius-stable subsheaves of the Euler bundle

A proper monodromy subspace extends to a saturated Frobenius-stable subsheaf of Ω^1 on coefficient projective space. Stability bounds its first Chern class but does not exclude all possibilities. The local inertia action on exterior powers may acquire integral-lattice poles when a wedge contains the shear directions, so the extension argument for single fixed vectors does not establish irreducibility. No assertion beyond this obstruction is claimed.

### D. Generic local inertia rank

At a reduced stable-corank-one Hasse component, inertia is a common-hyperplane shear group. Its rank is the dimension of the span of the Artin–Schreier classes c_i/a². The supplied proof establishes nonzero rank. Proving a maximal direction space could settle irreducibility, but no general proof that these classes have all required independent relations has been obtained.

## Current geometric gate

For every ordinary principally polarized abelian surface and every d≥2, prove existence of a natural GL8 block at that degree AND prove irreducibility of W, or find a replacement geometric argument implying the full pointwise stabilizer. Existing eventual-block results do not remove the second condition. No abelian-surface counterexample or unconditional all-degree full-image theorem is established here.

## E. Universal-deformation monodromy

Tian's theorem on monodromy of universal deformations of connected HW-cyclic Barsotti–Tate groups is a possible comparison theorem. It applies to a universal deformation space. No proof has been found that the family of Jacobians of curves in the fixed surface system maps versally to the required local deformation space. Without that input the theorem does not determine this monodromy.

## Checks of the written deductions

The proof of the coprime one-orbit theorem was read again from beginning to end. The span of all shear directions is stable under every generator; normality preserves W. Over an algebraic closure, the sum of translates of a simple G-submodule is semisimple and equals W. The number of isotypic components divides both the quotient order and dim W. A rank-one generator then forces multiplicity one. No independent statement-only re-proof has yet been performed.

The odd-theta corollary is a conditional implication with every geometric hypothesis displayed. The order calculation is gcd((3d)^4,(3d)^2−1)=1; this removes a numerical obstruction but does not establish a single theta orbit of Hasse components.

The parabolic construction was checked on all edge cases q=0 and t=2 as well as in general. Diagonal transvections and off-diagonal matrix units generate the group. Independent diagonal actions kill off-diagonal commuting endomorphisms; the X and Y blocks identify all scalar diagonal terms. Fixed vectors vanish and fixed covectors are precisely Q dual. The ppd certificate verifies only primality and orders, while the finite-field multiplication proof in the paper constructs the required elements.

The complete manuscript was read as a mathematical proof and again for exposition. A fresh project copy was compiled twice with pdfLaTeX; seven pages were rendered and visually inspected. No overfull boxes or undefined references/citations were found. This checks the conditional text and presentation, not the unresolved geometric hypotheses.

## Exact natural-block input and next geometric attacks

The available construction needs, for each A and degree d, an ordinary source B with full cubic-theta image GL8 and an incoming polarized odd isogeny of multiplier n≤d−1. The supplied uniform theorem finds such sources only with a bounded noneffective multiplier n=ell^(2R), hence only eventually in d. For d=2 the construction forces n=1, so it would suffice to prove full degree-one relative image on every A and use the identity isogeny. That universal degree-one assertion is not proved here; the existence of good sources in odd-isogeny orbits is a background dependency of the eventual theorem, not a new result of this branch.

Further geometric attacks remain appropriate: (1) prove full degree-one image directly, separating product and indecomposable principally polarized surfaces; (2) analyze irreducible factors and theta orbits of the degree-nine Hasse determinant, with explicit checks on a product of ordinary elliptic curves; (3) establish enough independence of the local Artin–Schreier classes to force large inertia direction spaces; (4) test whether a suitable restricted universal-deformation theorem can apply, first checking its parameter-dimension and tangent-map requirements. The conditional manuscript does not close the ongoing geometric task.

## Degree-nine theta orbit: a smaller geometric gate closed

The universal normalized theta tensor on T indexed by F3² has four off-diagonal parameters and matrix M(x)_(r,j)=a_(r−j)x_(−r−j), diagonal x_r. A complete hand proof in theta_orbits.tex shows that its reduced degree-nine determinant has one theta orbit of irreducible components for EVERY choice of the four parameters. A three-coordinate restriction gives (abcd)²(X³+Y³+Z³)³+c⁶X³Y³Z³. Its ten matching terms are enumerated by the Python-standard-library certificate theta_plane_certificate.py, independently also checked initially with python-flint. This excludes any invariant cubic factor after Fourier normalization. Degree counting plus the inversion involution reduces every multiple-orbit possibility to such a factor.

Mumford's irreducible theta representation and Cartier equivariance put every ordinary ppav cubic system into this universal family. Thus the previously unproved theta-orbit condition is established in degree d=1. The theorem is stronger than a generic-parameter computation; it includes product and indecomposable surfaces. The frozen statement packet has been sent for independent statement-only review.

For ordinary products, the existing explicit Cartier contraction block matrix gives the stronger minimum rank four, by a short block-matrix argument. A transverse-direction argument is being checked to turn scalar contraction rank≥3 into an inertia group of rank≥2, which would exclude all form-preserving irreducible transvection groups. This is the current full-image endgame; it has not yet been recorded as finished.

## Independent theta proof and local rank theorem

At 06:20:18 UTC the separate same-model reviewer froze a statement-only re-proof of the universal theta determinant. Its differential identity R∇D=Dx, with R=M^[2], makes a theta-stable orbit factor F determine a constant matrix A_F via R∇F=F A_F x. Covariance forces A_F scalar; coprimality then forces the complementary factor to have zero derivatives, contradicting reducedness unless it is constant. The authoring branch read the full frozen proof after notification and checked every step. This shorter proof is now in the main paper; the original invariant-cubic proof is preserved in theta_cubic_alternative.tex. The geometric identification was not part of that statement-only review and remains separately identified.

The local rank theorem is written in inertia_rank.tex: generic component inertia rank is at least the maximum scalar-contraction rank minus one. Its proof chooses the point on the dense open where geometric stabilizers in the finite Galois normalization equal the generic inertia; it then chooses a transverse direction whose translation column avoids the finite union of smaller F2-defined subspaces. This prevents an unjustified specialization from an exceptional point. The Euler unit quotient splits on the trait and contributes no extra inertia.

Every nonzero product contraction has rank≥4 for all ordinary elliptic parameters q,r≠0. The paper proves this by principal block ranks. Thus the local rank theorem gives inertia rank≥3, conditional on the explicitly stated generic stable-corank hypotheses. The frozen rank statement packet is under separate review. Together with the separately established irreducibility inputs, this excludes all proper form-preserving irreducible transvection groups and yields full GL8 for ordinary products. No bound≥3 for arbitrary geometric theta contractions, and no all-degree W irreducibility, is asserted.

Next universal approach: classify rank≤2 contractions in the four-parameter theta tensor, or show that their occurrence forces extra invariant covectors. The degenerate unrestricted one-direction tensors can have rank-two contractions and decomposed blocks, so the geometric theta constants or invariant-covector theorem must enter. A second approach is the kernel-map geometry of D: its image dimension is contraction rank minus one. A rank-two generic contraction would put the kernel image on a curve, but no contradiction from that geometry has yet been proved.

## 07:07 UTC: a geometric simplicity criterion strengthens the orbit theorem

For every factor F of the reduced determinant, the earlier differential identity yields R gradient(F)=F A_F x. Differentiating its logarithmic form makes R^{-1}A_F symmetric, hence A_F R=R A_F^t. Entrywise square roots and full trilinear symmetry turn A_F into a self-adjoint endomorphism of the Cartier tensor. Global generation of F_*3Theta descends every such map to its bundle. Oda Theorem1.2(i), p45, makes that bundle simple: lambda_3Theta is injective on kerF. Thus A_F is scalar and the complementary factor is constant. The full degree-nine Hasse divisor is consequently geometrically integral for every ordinary ppav surface, with no genericity or product restriction. The full proof is in hasse_irreducible.tex; algebraic and geometric statements were frozen before independent review. No independent review of those new statements has yet returned.

The cubic Frobenius-generation argument from Paper19:687–752 was read completely and rewritten self-contained: product elliptic length-two fibres; otherwise the genus-two theta Gauss map and triple theta products separate second jets, hence length-four Frobenius fibres. The EGM Jacobian locators and Oda primary theorem were opened, with exact source hashes in SOURCES.tsv.

The independent rank report froze at 06:46:36 UTC, SHA e4167aa65d674bd96175b94f3ac017189ecd012d8920302ea9792907cc8a7be5. Both rank statements were proved from their statement packet. The authoring branch read the entire report, checked it, and adopted its shorter generic Artin–Schreier/residue-differential proof. Our original proof remains in inertia_trait_alternative.tex. The product bound is sharp: A=(1,0,r), B=0, C=qA gives rank exactly four.

Paper21:700–781 has also been reread: the derivation-power chain proves generic tangent injectivity and stable corank one on every determinant component for all normalized symmetric input tensors. This does not make M(s) itself symmetric in general. Exponent three remains essential to the present determinant integrality argument. The all-surface higher-rank contraction bound and higher-degree W irreducibility remain active gates.

## 07:24 UTC: Hasse theorem independently re-proved; cubic monodromy follows

The same-model statement-first reviewer froze irreducible_report.md at07:21:59, SHA9368c30db90f19f74c3f1263502fb56980986484ec44ebb400ddfa39f2667d7c. It confirms both the scalar tensor criterion and geometric Hasse integrality. The authoring branch then read all348lines and checked the proof. The independent generation argument uses the four line summands of ordinary F_*O: twist a doubled theta by a variable Pic0 point so all four theta sections are nonzero at a given base point, and choose the complementary theta factor nonzero on its Frobenius support. This supplies all four fibre values. Our stronger generation lemma, valid without ordinariness, is retained with its separate genus-two proof.

The new cubic_monodromy.tex proves absolute irreducibility of the relative rank-eight system on every ordinary ppav surface, and full GL8 for every product principal polarization on a product of ordinary elliptic curves. It separately proves V^G=0 using the local nontrivial shear's fixed integral hyperplane and H0(Omega)=0. For invariant covectors, regularity follows from the Frobenius square equation; dual Euler lifting and a scalar Artin–Schreier adjustment make the lift Ds self-adjoint, hence scalar. Generic stable corank, purity and projective simple connectedness are explicitly supplied. The follow-on statement packet is frozen, SHA2ed58c646cb73edefe3605248cab2b50c4c765b133bdddfa6e3e0d4fc4da7673; independent review is underway.

For the remaining all-surface full image, an invariant alternating form extends globally by valuation comparison. Absolute irreducibility makes its invariant line theta-stable. This reduces to twenty invariant quadratic bivector coefficients and four Frobenius-defect coefficients. The exact own program theta_bivector_equations.py produces220 coefficient equations and200 odd-exponent linear rows. Exact GF16 specializations give linear rank24 at (2,3,4,5),(2,3,6,6),(2,4,8,3), and rank20 at the two degenerate parameter tuples zero and allones. These are algebraic exploratory witnesses, not claims that those tuples are geometric. The universal rank-drop locus is not yet classified.

## 2026-11-27 07:47 UTC — universal cubic full image

The complete hand proof in workbench/papers/monodromy/bivector_full.tex proves the odd-coefficient obstruction for every irreducible normalized theta determinant. Eight explicit coefficient identities, checked by a new standard-library-only program, force every potential nonzero solution into the cube class (1,P,P,P). Quadratic theta phases reduce this to (1,h,h,h), whose Fourier splitting gives three cubic determinant factors. The contradiction excludes invariant alternating forms and proves full GL8 for every ordinary ppav cubic system. The frozen statement-only review is still underway.

The entire cubic_report.md, frozen 07:36:00 with SHA256 e3e3f383ce3d8d81f3f1605dd9dc537a2d1ab763e9b77fd1a2a24113875bb, has now been read after freeze; no defect was found. Its generic-stable-corank proof is distinct and shorter. The geometric all-degree block construction now has an identity-isogeny route, but its full proof must still be audited. W irreducibility in d>=2 remains a separate unresolved gate.

## 2026-11-27 08:33 UTC — higher-degree frontier and shorter natural-block proof

Read the entire frozen natural-block reconstruction (SHA256 07e9a06149ac3b93519177ae3474e8eb8e1b6d3b392e3a72c7c5bd7be35092a4; frozen 08:12:36) and entire frozen bivector report after their respective freezes. No defect found. Replaced the Entin-based natural-block proof with the independently reconstructed d-cubic route, retaining all subgroup and specialization details; the author alternative is preserved in natural_block_ent_in_alternative.tex. The new proof uses separate degree18 node covers and a further 2-group cover, with a complete elementary simplicity/127 argument.

HIGHER_DEGREE.md records a valid normal-generation criterion, irreducibility of the scalar-contraction determinant for every odd degree, the exact remaining incidence dimension gap, and an explicit normalized tensor counterexample to confusing the contraction and Frobenius determinants. The latter has scalar trace self-adjoint algebra, irreducible contraction determinant, and reducible Frobenius determinant; it is not a geometric counterexample. Higher-degree full monodromy remains unproved.


## 2026-11-27 09:38 UTC — all-degree closure

The manuscript now proves the full coherent Hasse divisor geometrically integral in every degree, by squarefree slice exhaustion and algebraically twisted component joins. Its final section derives absolute irreducibility of W and the exact geometric/arithmetic images, using the separately proved natural GL8 subgroup and the inherited Paper19 invariant calculation. The independent all-degree Hasse reconstruction froze09:34:32 and was read completely afterward; its different (1,b)-boundary/four-block proof checks. Exact comparison: ALL_DEGREE_INDEPENDENT_COMPARISON.md. The strict rank-stratum problem remains a separate optional question and is no longer a gate to the stated image theorem.


## 2026-11-27 10:20 UTC — independent final-image closure

The complete final geometric/arithmetic synthesis now has a statement-first same-model reconstruction frozen09:59:19UTC, followed by a separate full author-proof comparison. All reports and provenance were read completely and their hashes verified. Details: FINAL_IMAGE_INDEPENDENT_COMPARISON.md. The existing normal-generation question is settled by the new Corollary15.4: a natural block gives the entire Levi in its normal closure, and explicit commutators give every translation. This is a consequence of the already established full image. The separate contraction-rank-stratum question has not been reopened.
