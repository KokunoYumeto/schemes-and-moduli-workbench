# First paper: complete newcomer and editorial reading

Reader: GPT-6 Astra (OpenAI), ChatGPT Pro mode, 29 November 2026. The runtime did not expose an effort setting. This is a current, exposed editorial reading by the worker who also edited the arbitrary-field section. It is neither a statement-only independent proof attempt nor a human review. It does not inherit a historical PASS, and it does not replace the separate full exposed mathematical reading by the coordinating worker.

## 1. Reading scope and conclusion

I read the entire assembled main source and every included mathematical section, including every displayed theorem, lemma, proposition, corollary, example, remark, proof and transition. I also read the assembled bibliography. The initial source snapshot was taken at `2026-11-29T16:06:55.436056+00:00`; its complete hashes and line counts are in `tmp/scope_editorial_snapshot/versions.json`. The main source and bibliography were reread after the coordinator added the earlier-work discussion and comparison table. The final source receipts below record the state following the editorial corrections described here; they do not attribute later edits to this read.

The paper has a coherent mathematical narrative: regular-target comparison requires finite subgroup schemes; one geometric generic curve controls all original-field modifications; this gives actual finite-group-scheme bounds; alterations convert those bounds into stabilization; and imperfect-field examples explain why stabilization above a model is weaker than a constant cofinal system. The arbitrary-field proof preserves that distinction throughout.

No new unresolved mathematical gap was identified in this reading. That conclusion has a specific scope: I checked exposition, assumptions, quantifiers, the role and logical fit of each proof, and selected delicate transitions. I had already performed the separate full exposed B.2q–u proof audit recorded in `VOL_III_C_PICARD_B2_arbitrary_fields_audit.md`. I did not independently reconstruct every earlier proof from its statement during this editorial pass, and I did not recursively reprove every cited external theorem. The coordinator's expert read, the fresh worker's statement-only attempts, computation reruns, source comparisons and this editorial pass remain separate records.

The concrete corrections below have been applied to the manuscript. PDF rendering and page-by-page visual inspection belong to the coordinator; this report makes no claim about the final rendered layout.

## 2. Main source: definitions, theorem statements and motivation

File: `papers/paper_01/VOL_III_C_PICARD_01.tex`.

The volume introduction explains why the Picard, vanishing, fundamental-group and abelian-variety questions belong together without treating the planned later papers as premises. The first paragraph of conventions now defines a marked model and the direction of a modification. A further paragraph defines a regular field extension, an upper cone, domination-cofinality and scheme-theoretic order of a finite group scheme. The latter is necessary: the later bounds include infinitesimal finite group schemes, whose order is not their number of geometric points.

The original introductory phrase “reduced proper identity component” was insufficiently precise over imperfect fields. It now states the correct maximal-abelian-subvariety formulation for a proper geometrically integral variety, with Achter–Casalaina-Martin–Vial, Theorem 3.2 and Remark 3.3. This agrees with the arbitrary-field proof and avoids suggesting that reduction of a connected Picard scheme is automatically a suitable abelian variety over the original field.

Theorem A clearly requires positive characteristic, a normal source and a regular target, and does not silently upgrade regularity to smoothness or normality to geometric normality. The surrounding attribution correctly separates Moret–Bailly/Marrama purity, Raynaud duality, the application made here, and Li–Wang's perfect-field smooth-target result. The Ishii–Yoshida vanishing theorem is credited as known rather than claimed as a new proof.

Theorem B's curve statement is over algebraically closed `k`. Its second paragraph originally reused `k` without resetting the first paragraph's hypothesis, even though the uniform bound is intended over every field. It now starts “More generally, for every field k of positive characteristic…”. The paragraph immediately following the theorem explains that the curve tests models defined over `k`, not every model over the enlarged parameter field `E`. This is essential and is correctly repeated where the curve is used.

Theorem C states the allowed category and the conclusion above one given model. Its perfect-field addition and the explanation of “essentially constant” make the cofinality distinction understandable before the technical argument starts. The new definition of domination-cofinality makes the direction of domination explicit.

Theorem D originally wrote a Picard scheme over `kbar` for a scheme denoted only `W`; this is corrected to the Picard scheme of `W_kbar` over `kbar`. The first counterexample excludes a constant domination-cofinal collection; the separate rational example excludes common geometrically normal refinements. The theorem does not conflate these conclusions.

The four-paragraph proof overview is useful and accurately orders the mechanisms. The earlier-work discussion and comparison table distinguish known results, applications, new arguments and related methods. The final scope paragraph originally suggested that geometric normality could not be omitted as a theorem-level assertion. The argument only establishes a limitation of the present method and scope; the paragraph now says precisely that the paper does not establish stabilization for all normal models over an imperfect field.

## 3. Birational comparison and infinitesimal structure

File: `papers/paper_01/VOL_III_C_PICARD_01_foundations.tex`, initial lines 1–219.

| Units read | Editorial and logical assessment |
|---|---|
| `ex:infinitesimal` | The alpha-p inclusion makes the exact failure of equal points plus equal tangent spaces visible. It motivates the later finite-subgroup test rather than functioning as an unrelated warning. |
| `lem:finite-subgroup-detection` | The proof distinguishes formal identity-neighbourhood control from the finite component quotient. All Frobenius kernels, Krull intersection and the finite supplement have identifiable roles. The Brion input is stated with the needed finite-type/nonreduced scope. |
| `lem:torsor-purity` | The codimension condition, regularity and the class of finite flat torsors are explicit. The reference is to the actual purity theorem, not to an informal extension principle. |
| `thm:regular-target` | The proof explains the isomorphism locus, the source restriction argument, relative Picard–torsor duality, the need for a point after separable extension, and the final scheme-theoretic test. It does not identify absolute torsor classes with a Hom group without accounting for the base. |
| `thm:regular-r1` | Theorem attribution is explicit. The known statement is not presented as a newly proved result. Its all-characteristic scope is kept distinct from the positive-characteristic purity proof. |
| `lem:formal-picard` | The H1 isomorphism/H2 injection hypotheses visibly match the small-extension deformation and obstruction steps. Formal equality is not equated with equality of the entire Picard scheme. |
| `cor:surface-rationality` and the smooth-source paragraph | The surface consequence and the separate higher-derived-pushforward result have distinct hypotheses and credits. |

The notation and local-to-global transitions are sufficiently explained for a reader familiar with fppf sheaves, infinitesimal deformations and Cartier duality. There is no claim that torsor purity alone proves equality of all Picard components: the finite-subgroup detection lemma performs that additional step.

## 4. One curve for every original-field modification

File: `papers/paper_01/VOL_III_C_PICARD_01_curve.tex`, initial lines 1–334.

`lem:generic-curve` supplies three different tests: differential restriction, codimension-two avoidance, and geometric irreducibility of inverse images in finite covers. The parameter-space construction explains how the same geometric generic point works for every object defined over the original field. It does not assert an original-field point in an infinite intersection of opens. The distinction between geometric irreducibility and reducedness is preserved; this matters for inseparable covers.

The differential embedding and complete-intersection degree inequality have a visible purpose in `lem:curve-h1`. The Frobenius-nilpotent part is treated through exact differentials and normality; the Frobenius-bijective part is treated through Artin–Schreier torsors. The paper does not claim that one of these tests handles both kinds of classes. The normality/Hartogs transition and the use of the original algebraically closed field are visible in the proof.

`thm:h1-bound` explains the passage from one projective comparison model to arbitrary proper geometrically normal models, and then handles finite constants. It does not invoke a geometrically normal common refinement over the imperfect original field. The bound applies to coherent H1, so it is stronger than a bound only for the dimension of the reduced Picard variety.

`cor:tangent-stabilization` makes clear that stabilization of coherent H1 does not itself give equality of nonreduced Picard schemes. Its alpha-p discussion is mathematically useful. As a stylistic option, the smooth-target consequence and the explanatory alpha-p paragraph could be moved into adjacent remarks, but neither change is necessary for correctness or comprehension.

`thm:curve-picard` explains the transition from the tangent calculation to a finite étale kernel and then removes its prime-order points by two distinct arguments. Properness is invoked to obtain a closed immersion in the Jacobian after the kernel calculation. The proof does not rely on a dimension-only comparison. The final `cor:picard-dimension` is a correctly scoped consequence.

A reader unfamiliar with the cited Bertini form may pause at the iterative finite-cover argument. The current statement and exact Stacks reference specify the relevant hypothesis; an additional explanatory sentence about the pullback linear system's image dimension would be optional, not a repair of a missing step.

## 5. Perfect fields

File: `papers/paper_01/VOL_III_C_PICARD_01_perfect.tex`, initial lines 1–201.

`prop:finite-quotient-stabilization` has three distinct ingredients: finite character kernels, descent of multiples of invariant divisors, and maximal order of finite quotients in the fixed Jacobian. The proof does not pretend that an invariant divisor immediately descends as a Cartier divisor; the decomposition-group and ramification multiplicities account for the necessary multiple. The newly supplied definition of finite group-scheme order makes its maximization argument unambiguous.

`prop:purely-inseparable-descent` keeps the purely inseparable fixed-field step from the Galois alteration. Its Frobenius power and Jacobian torsion bound have the correct direction and type. No separable fixed-field identification is substituted for de Jong's actual conclusion.

`thm:algebraically-closed-stabilization` has a short proof because the two preceding propositions do the work; the references to them are intelligible. `thm:perfect-stabilization` explains finite descent of a chosen model and then uses conjugates and a normal common graph. Perfectness is used where normality of that graph must imply geometric normality. The paper does not carry that step into the arbitrary-field proof.

## 6. Alteration kernels and finite constants

File: `papers/paper_01/VOL_III_C_PICARD_01_alterations.tex`, initial lines 1–279, with boundary-case additions recorded below.

`lem:alteration-degree` states the actual killed-kernel conclusion, not an image-stabilization conclusion. Its proof takes Stein factorization, obtains a finite locally free locus outside codimension two, uses the norm there, and then explains extension across the complement for arbitrary parameter schemes. That last all-parameter point is important for a group-scheme statement and is included.

`cor:fixed-alteration-kernel` gives the consequence needed for varying models. `rem:alteration-image` clearly separates this kernel control from the still-needed image control, preventing an attractive but invalid shortcut from bounded kernel to stabilization.

`prop:finite-constant-stabilization` and `rem:constant-descent` keep the finite purely inseparable extension in view rather than silently descending a model that is available only after extending the constants. The remark states what remains to be proved over the original field.

`prop:alteration-constants` uses the full relative Picard sheaf to define the fixed ambient group; it does not assert that the torsion open subgroup commutes with arbitrary inseparable restriction of scalars. Its finite-kernel conclusion and its bounded-rank conclusion have separate justifications. The rank proof previously invoked the fixed-curve result without mentioning dimensions zero and one. It now treats dimension zero by the trivial Picard group, dimension one by the unique proper normal curve and its geometric Jacobian, and invokes the generic-curve theorem only in dimension at least two. This is a boundary-case repair, not a weakening of the proposition.

`rem:relative-constants` correctly preserves the distinction between working over the original field and over an algebraic closure. It makes the later arbitrary-field section's additional work necessary and understandable.

## 7. Direct surface argument

File: `papers/paper_01/VOL_III_C_PICARD_01_surfaces.tex`, initial lines 1–137.

The section now explicitly says that its argument works in every characteristic. The propositions themselves already had that scope; this sentence prevents a reader from importing the surrounding paper's positive-characteristic hypotheses unnecessarily.

`prop:surface-rational-step` separates formal equality at the identity from geometric-point surjectivity. Lipman's numerical criterion supplies the latter by descending a numerically trivial invertible sheaf; the formal Picard lemma supplies the former. The translation argument then proves scheme-theoretic equality. During this read I reopened Lipman (1969), Theorem 12.1(i), including its proof, at `tmp/primary/Lipman1969.txt:1232–1287` (printed pp. 220–221). The actual theorem assumes a proper map with fibres of dimension at most one and vanishing H1 over the local base; it does not impose an omitted regularity hypothesis on the total space. Its hypotheses match the paper's use.

`thm:surface-stabilization` uses the finite total length of R1 on a fixed regular resolution, its invariance under further regular resolutions, and maximal length among allowed models. Its common regular resolutions are auxiliary; they are not incorrectly declared geometrically normal over the imperfect field. The final low-dimensional remark also retains this distinction.

The proof could cite the earlier Ishii–Yoshida theorem directly for regular-target R1 vanishing, but retaining Lipman's original surface result gives a self-contained historical route with the same scope. This is not duplicate new mathematics and is accurately attributed.

## 8. Counterexamples and the rank formula

File: `papers/paper_01/VOL_III_C_PICARD_01_counterexamples.tex`, initial lines 1–577, with the corrections below.

`ex:nonfiltered` preserves the markings on the two rational models. Its divisorial local-ring calculation distinguishes a regular local ring over the original field from its nonnormal purely inseparable base change. The contradiction excludes a common geometrically normal dominating model, while allowing an ordinary normal common graph.

`prop:elliptic-graph` is explicit about the six other singular points and does not overstate regularity of the entire graph. The cusp computation identifies a nonnormal codimension-one ring after algebraic closure. Its final graph-factorization argument uses the proper birational isomorphism near a codimension-one point of a normal target.

`rem:graph-obstruction` originally retained an internal reference claiming that the abelian graph construction could not “close” the already-proved H1 bound. That statement was removed. The remark now states its actual conclusion: even an abelian target does not ensure that the normalized graph is geometrically normal over the original imperfect field. The surface stabilization theorem is correctly described as compatible with this counterexample.

`thm:noncofinal` is the longest explicit example, but its internal headings make the construction followable: two elliptic factors, a cone and triple cover, a normal graph with one bad divisor, two geometrically normal partial graphs, Picard calculations, and persistence along each permitted upper cone. Every heading corresponds to a logical task. The source phrase “Away from P, the cone is smooth” used a point on the cover in place of the cone's vertex; it is corrected to “Away from its vertex o, the cone C is smooth.”

The same proof's Albanese citation now uses published pages 807–808 of Achter–Casalaina-Martin–Vial, matching the bibliography, instead of the author manuscript's pages 12–13. The proof uses the maximal abelian subvariety and a finite separable extension for compatible origins. It does not remove the bad divisor by that extension. The conclusion concerns the geometric reduced identity component; it does not claim that every later Picard identity component has no infinitesimal structure.

The polynomial certificates and the geometric arguments remain separated. The earlier current exposed audit checked the global proof, and the documented current reruns checked the exact algebraic identities. Their successful finite calculations are not being used here as a substitute for normality, Albanese factorization or the cofinality argument.

`prop:tate-rank` retains the condition ell unequal to the characteristic. The final supersingular example explains exactly why a prime-to-characteristic formula cannot be reused for p-primary torsion. The Tate twist is acknowledged and does not affect the asserted ranks or dimensions.

## 9. Arbitrary fields

File: `papers/paper_01/VOL_III_C_PICARD_01_arbitrary_fields.tex`, initial lines 1–809; the detailed mathematical inspection is separately recorded in the B.2q–u audit.

`lem:no-torus-exponent` is a proposition with three logically distinct conclusions. The proof first excludes tori, then compares maximal abelian dimensions after extension, then obtains a finite exponent once the remaining abelian dimension vanishes. The explanatory references avoid pretending that Chevalley decomposition has the same form over every imperfect field. The use of the maximal abelian subvariety is consistent with the main introduction after the correction there.

`lem:finite-algebra-generators` had initially included a direct generator-open proof. The inventory worker identified a stronger standard result, and I read its complete statement and proof at `base/stacks/source/divisors.tex:3616–3653`: Stacks Project, Lemma 31.18.1, Tag 0BUT, `lemma-finite-trivialize-invertible-upstairs`. The manuscript now cites that result and gives only the short passage from a Zariski open covering to the required smooth surjective covering. The displayed finite-locally-free case is a strict special case of the finite-morphism theorem and is credited as such.

`lem:finite-constants-picard` distinguishes the full Picard sheaf from its torsion part and explains why inseparable finite constants and nonreduced parameters are allowed. Its use of a smooth open and a restriction-of-scalars cover supplies representatives without assuming a rational point over the original field.

`lem:equivariant-alteration` keeps the finite constant field, its semilinear group action and its purely inseparable invariant subfield. `lem:invariant-abelian-realization` explicitly separates the subgroup acting trivially on constants, its translations, the multiplication that kills those translations, Galois descent and the q-power map. The domains and codomains of the Frobenius map are written down; the realized scheme-theoretic image is the whole desired abelian subgroup. A stray double comma in this passage and two incorrect accent commands were corrected during the read.

`lem:coefficient-kernel` states a largest closed k-subgroup with an all-test-scheme universal property. It does not assert that an arbitrary subgroup over a transcendental field extension descends to k. `lem:bad-divisorial-valuation` explains why geometric S2 is available and why a failure of geometric normality must therefore be visible in codimension one. The Stacks commutative-algebra inputs were already read in the separate exposed audit.

`thm:upper-cone` now treats transcendence degrees zero and one before using the fixed-Jacobian construction. The long proof keeps separate the maximal source abelian variety and its isogenous ambient image, the extra abelian direction, its bad graph divisor, maximization of the valuation-centre dimension, and the coefficient-kernel cut. The fibre D_F is the generic fibre over the centre, rather than the whole divisor after an unrelated base extension. Every later Picard image satisfies the cut, and an excessive abelian subgroup does not; therefore each cut decreases an integer dimension. The final exponent is dN, which includes the alteration kernel. Maximizing the length of the finite quotient then gives constancy without any assumption that the permitted model category is filtered.

`thm:regular-model-cone` is intentionally a proposition giving direct ambient control when a regular birational model is available, not a second copy of the general stabilization theorem. The text explains the different direct argument. I also inserted its transcendence-degree-zero/one case explicitly, so its use of the generic-fibre dimension comparison begins only in dimension at least two. The final remark preserves the perfect-field/arbitrary-field distinction and the conditional nature of existence of a geometrically normal model.

The arbitrary-field section is long because it supplies the imperfect-field descent and the all-parameter subgroup arguments in full. The introductory proof overview already gives the reader a useful map; shortening it by replacing these steps with informal “descent” language would obscure actual mathematical work.

## 10. Corrections applied and remaining editorial items

| Item | Action and status |
|---|---|
| Main theorem D Picard base | Corrected to `Pic_{W_kbar/kbar}`. |
| Main theorem B quantifier | Explicit arbitrary-field restart added. |
| Regular extension, upper cone, cofinality, finite order | Definitions added to the opening conventions. |
| Introductory Albanese statement | Replaced by the maximal-abelian-subvariety formulation and cited. |
| Low dimensions in alteration rank bound | Separate dimension-zero/one cases inserted. |
| Low dimensions in upper-cone and direct regular-model proofs | Separate cases inserted before generic-curve/positive-dimensional-fibre arguments. |
| Finite algebra trivialization | Credited as a strict special case of Stacks Lemma 31.18.1, Tag 0BUT; redundant proof shortened. |
| Wrong graph-to-H1 theorem reference | Removed; replaced by the exact geometric-normality obstruction. |
| Cone vertex P/o | Corrected. |
| ACMV page numbering | Standardized to published pp. 807–808. |
| Surface characteristic scope | Explicit all-characteristic introductory sentence added. |
| Final all-normal scope claim | Qualified to the actual limit of the proof; no unsupported impossibility claim. |
| Minor arbitrary-field typography | Double comma and accent commands corrected. |

One factual publication-status item was sent to the coordinator: the method/licence paragraph says the current programs and scoped records “are available through” the GitHub workbench. This worker has not seen evidence of an upload. The canonical repository and registry addresses may of course be retained, but a claim that these particular current files are already available should be checked or phrased as their designated destination. I have not altered that paragraph because the coordinator may have publication context unavailable to this worker.

Optional presentation changes, not unresolved mathematical defects: place the smooth-target consequence of tangent stabilization in an adjacent remark; add one sentence unpacking the finite-cover Bertini image-dimension condition; cite the general known R1 theorem as well as Lipman's older surface route. None is needed to preserve the stated conclusions.

No layout changes were made as part of this pass. No second paper was started. No inventory row was promoted from historical checking or from this editorial reading to a statement-only independent proof.

## 11. Check-record boundaries

The initial snapshot contains the exact versions fully read before the coordinator's later introductory additions. Those additions were reread in full. The bibliography was read as an editorial object and compared for the locators used in this report; reading its entries is not a claim that this worker opened every work listed there. The detailed primary-source read receipts for the arbitrary-field argument remain in `VOL_III_C_PICARD_B2_arbitrary_fields_audit.md`. Lipman's targeted match and Stacks Tag 0BUT are the additional source reopenings made for this pass.

The latest source receipts for this pass are in `VOL_III_C_PICARD_01_newcomer_read_versions.json`. These record source bytes, not PDF appearance. Any subsequent changes need their own reading or a narrow stated follow-up check. The coordinator owns the assembled build and final visual review.

## 12. Follow-up: the added generic-curve proof

After the initial complete read, the coordinator added the argument headed “A second argument through the generic curve” to the proof of `thm:noncofinal`, then at `VOL_III_C_PICARD_01_counterexamples.tex:495–555`. I read that entire addition and its transitions on both sides. This is an exposed check of a newly supplied argument, not this worker's independent reconstruction.

The generic plane cubic over `F=k(A)` is regular over F: its affine derivative is nonzero and its point at infinity is the regular divisorial point already computed. Its geometric normalization is the projective line. A rational map from the regular proper curve to an abelian variety extends, and constancy after its geometric normalization descends to an F-point because the curve is geometrically integral with global functions F. Thus the rational Albanese map factors through A. Weil extension and rigidity make the resulting map a homomorphism followed by translation. I added one explanatory sentence: its translated abelian image contains the pointed Albanese image and hence the origin, so it is a subgroup; generation by the Albanese image then gives surjectivity.

In dimension two the map from A is finite. The generic section of the finite pullback over W extends because W is normal: every image of an element of the finite algebra is integral over the affine normal coordinate ring and therefore lies in it. This would extend the prohibited map to A and retain the bad graph divisor. Hence the Albanese dimension is at most one. On the branch over E_i, the function field shows geometric integrality of the generic fibre; Stein factorization makes pullback from E_i a closed immersion. The two dimension bounds identify the geometric reduced identity component with E_i dual. No regular resolution or full Picard calculation is needed for this second dimension argument, while the paper retains the distinct original full Picard calculation.

I also opened the primary text `tmp/primary/MilneAV2008.txt`: Chapter I, Theorem 3.2 with its Lemma 3.3 proof, Corollary 3.7 and Proposition 3.9 with proofs, printed pp. 17–20. The rational-map extension and no-rational-curve claims match the use in the addition. The normal source in the finite lifting argument is W; no smoothness of W is assumed for that step. No gap was found. The new bibliography entry `MilneAV2008` was read and its scope is accurate.
