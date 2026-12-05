# Nonauthor referee: Henselian boundary reductions

**Verdict: PASS for every proved reduction in the frozen report.** There is no proof of the unrestricted comparison implication and no separated Noetherian counterexample in that report. A later source-aware inspection strengthens its componentwise theorem and minimal-integral-counterexample reduction to **all Noetherian schemes, without separatedness**. The finite-degree criterion remains separately valid for **quasi-compact schemes with affine diagonal**.

Review completed at 2026-12-03T03:48:34.162745+00:00 by **GPT-6 Astra (OpenAI), ChatGPT Pro mode**, source-aware nonauthor referee additional_comparison_finish. The entire mathematical report, complete route/source report, exposure log and freeze were read. The complete current affine-closed-fibre corollary and proof, the exact finite-type theorem and proof, and the surrounding supported-cohomology and cyclic-torsor propositions were read to match the established inputs. This does not claim a new rereading of every untouched manuscript page.

## 1. Provenance and exact evidence

The mathematical report is research/stage2/henselian_boundary_continue/boundary_reductions.md, SHA-256 **214115d27698497cbae0cebae58e570f9afd62dbbf9e1f1065998939c4fbff1b**, frozen **2026-12-03T03:30:36Z**. Its manifest SHA-256 is **5cc533273fdc4ec759bf86e1b8353ca055f4fe2c329189b30ab851d5d99192ac**; exposure-log SHA-256 is **b70e1a72b8bd2b22133aae61fbeb2872778ba8b4be4a317ea0b8f9661b3b0ffa**. The route/source report SHA-256 is **f000299e05eddba5025f6f8fe9ef41b38ba7e5b15881ba9e136d7fdee59a4fac**.

This was source-aware research from its declared accidental target-domain search-snippet exposure. The worker did not open the target manuscript, but the two disclosed snippets prevent treating the work as an unexposed statement-only reconstruction. The supplied affine-Z input and corrected closed-fibre scope of the finite-type input were known before freezing. The latter input was not used in these reductions. The present referee is a distinct later role; the broader Noetherian scope and proposed exposition are later source-aware deductions, not retroactive changes to the frozen derivation. No human or formal proof-assistant verification is asserted.

The reviewed manuscript input snapshot is the Henselian source SHA-256 **d15b84a2fbeda10c334c252db32041b157e866a24537fcfff67c76ee3604e21a**. Its exact statement/proof environments are saved in CURRENT_INPUT_SNAPSHOT.json. The affine-closed-fibre corollary has statement SHA-256 **0da257ed9f241c105ee6dc7b17afc9d76dc00164283ccb3fcfcf24a9d0513368** and complete proof SHA-256 **6779fb6d6e686a5f366e8990ab85726ea690c7c2aa97e6ce245015e80d9b27d8**.

## 2. Matching the actual supplied theorem

The operative manuscript result is corollary-proper-or-affine-closed-fibre, part (2): for quasi-separated X and affine closed Z satisfying universal H0, X is affine and all torsion comparisons hold. The report uses only its comparison conclusion. The printed proof obtains an affine etale neighbourhood from the credited AHHR theorem, extends its section by H0, and identifies X as a closed subscheme of an affine scheme. Its final comparison input is the existing affine henselian theorem. This referee checked the complete printed corollary and its hypotheses; it does not claim a new full reading of AHHR or Gabber's original articles.

Theorem A requires X separated and finite type over a Noetherian affine base, with Z the pullback of an ideal of that base. The frozen report correctly excludes that theorem from its proof and does not rewrite an arbitrary closed immersion as such a closed fibre. Removing separatedness from the new componentwise deductions is justified by the affine-Z corollary, not by an extension of Theorem A.

Universal H0 concerns every etale sheaf of sets. It is not replaced by a closed-point test, finite-etale full faithfulness, a representable-scheme-only test, or a condition on arbitrary affine open restrictions.

## 3. Audit of every reduction

| Frozen section | Assertion | Verdict and scope |
|---|---|---|
| Section 2, Lemma 2.1 | H0 inherited by finite maps | PASS for every finite morphism and all sheaves of sets. |
| Section 2, additional assertion | Torsion comparison inherited by finite maps | PASS; finite direct images remain torsion and are exact. This is inheritance, not descent from an arbitrary finite cover. |
| Section 3.1 | Every nonempty closed subset meets Z | PASS; the represented open complement supplies the contradiction. |
| Section 3.2 | Degree-one injectivity for abelian coefficients | PASS without a torsion assumption; an underlying torsor section lifts by H0. |
| Section 3.3 | Jacobson positive case | PASS; closed-point density and topological invariance give comparison even for arbitrary abelian coefficients. |
| Section 4 | Finite closed-cover descent | PASS on all finite intersections, including nonreduced intersections; no separatedness needed. |
| Section 5 | Componentwise affine-Z theorem | PASS. Later scope check removes separatedness: any Noetherian X suffices. |
| Section 5.2 | Dimension at most one | PASS for every Noetherian scheme, including nonseparated ones. |
| Section 6 | Integral minimal counterexample | PASS; later scope check removes separatedness. No normality reduction is proved. |
| Section 7 | Full comparison equivalent to restricted-injective vanishing and finite-range constructible surjectivity | PASS for qc X with affine diagonal and a finite affine cover of size r; degrees exactly 1 through r−1. |
| Section 7.2 | Low-degree witnesses | PASS; the constructible and injective witnesses may occur in different degrees within the range. |
| Section 8 | Finite Cech complex computes the remaining obstruction | PASS. Positive exactness is still an extra condition, not a consequence proved from H0 alone. |

### Finite inheritance and the closed-cover complex

For finite f:Y→X and W=Y×_X Z, finite base change is canonical on **sets**, not just torsion abelian sheaves. Apply H0 to f_*G and its global-section adjunction to obtain precisely the restriction map for (Y,W). The fresh input is Stacks [0959](https://stacks.math.columbia.edu/tag/0959). For abelian coefficients, [03QP](https://stacks.math.columbia.edu/tag/03QP) gives exactness and finite sums of geometric stalks, establishing torsion preservation and the cohomology identities.

For a finite closed cover, let S_x be the nonempty set of members containing a geometric point x. At that point, every nonzero restriction/pushforward term is canonically F_x. The augmented complex is the simplex complex on S_x and is contractible. This works when scheme-theoretic intersections are nonreduced and when the cover is only an equality of underlying spaces.

The finite complex gives the spectral sequence after derived global sections. Closed pushforward has no higher direct images. Its first index is bounded by m−1, so E1 comparison gives every abutment without an unbounded-convergence assumption. Base change identifies the restriction with the analogous closed cover of Z. All intersections are required; control only on individual components was not substituted.

### Componentwise positivity and dimension

Use the finitely many reduced irreducible components of Noetherian X. A reduced component supported in Z factors through Z because the defining ideal has zero image in its reduced structure sheaf. Every intersection involving it also factors through Z, and its comparison is the identity. Otherwise Z_J is closed in an affine Z_C and is affine. Finite inheritance gives H0, and the intersection is Noetherian, hence quasi-separated. The actual affine-Z corollary applies.

This uses no separation property of X or its intersections. The proposed componentwise assertion consequently holds for **arbitrary Noetherian X**. This is a later source-aware strengthening; the original report's separatedness convention is not edited.

A proper closed subscheme of an integral Noetherian component of dimension at most one is zero-dimensional. The full primary statement/proof [0AAX](https://stacks.math.columbia.edu/tag/0AAX) makes it a disjoint union of Artinian local spectra; Noetherian quasi-compactness makes the union finite and affine. Neither separatedness nor a finite-type-over-a-field hypothesis enters. Empty intersections are harmless.

For Jacobson X, H0 puts its dense closed points in Z. Full support makes the closed immersion a universal homeomorphism and [03SI](https://stacks.math.columbia.edu/tag/03SI) gives comparison. The stronger all-abelian conclusion is correctly limited to this topological-invariance situation.

### Minimal integral counterexample

Reduction of X and its base change on Z are universal homeomorphisms, so failure transfers to X_red. Noetherianity supplies a minimal closed support among failures on reduced closed schemes. All such pairs retain H0 by finite inheritance.

If the minimal reduced Y were reducible, each irreducible component and the reduction of every finite component intersection would be a proper closed subset. Minimality gives comparison for every torsion sheaf on these schemes. Base-changed reduction on their closed parts is a universal homeomorphism, so comparison transfers to the unreduced intersections. Closed-cover descent then contradicts failure on Y. Thus Y is integral.

H0 rules out empty W. Full support or affineness of W would give comparison by topological invariance or the affine-Z corollary. The dimension-one and Jacobson cases give dim Y≥2 and non-Jacobson Y. No step uses separatedness. Finiteness of normalization is not automatic for general Noetherian schemes, so a normal Y is not claimed.

### The finite-range criterion

A Λ=Z/nZ-module injective need not be injective as an abelian sheaf. The required ordinary-etale acyclicity and equality of module/abelian cohomology are supplied by [03FD](https://stacks.math.columbia.edu/tag/03FD), whose complete printed proof was read.

Constructible surjectivity implies injective vanishing element by element. [03SA](https://stacks.math.columbia.edu/tag/03SA) applies because Λ is Noetherian and X is qcqs. A class on Z for i*I is represented at a constructible stage by [03Q5](https://stacks.math.columbia.edu/tag/03Q5). Surjectivity lifts that class on X; its image in H^p(X,I) vanishes. Naturality kills the original class on Z. The constructible stages need not embed into I.

Conversely [0A51](https://stacks.math.columbia.edu/tag/0A51), with its n+1 opens replaced by r, gives q>r−1, precisely q≥r. Combining this with vanishing in 1≤q<r makes every restricted term of a Λ-injective resolution acyclic. Exact inverse image gives an acyclic resolution on Z, and H0 identifies its global-section complex with that on X. This proves all-degree comparison for coefficients killed by n. Colimits of F[m!] and 03Q5 on both X and Z then give arbitrary torsion coefficients.

Only **surjectivity** for constructible torsion sheaves in the indicated low degrees is needed. There is no requirement of their full isomorphism, a uniform exponent for all torsion sheaves, or a cohomological-dimension bound for arbitrary coefficients. For r=1, 0A51 supplies every positive degree and the tests are empty. For r=2 only constructible degree-one surjectivity remains. The two contrapositive witnesses need not have the same degree.

### Finite Cech obstruction

For affine-diagonal X, an intersection of affine opens is a base change of the affine diagonal to a product of affines. Separatedness is a sufficient special case, recorded precisely at [01KP](https://stacks.math.columbia.edu/tag/01KP).

Etale-open restriction preserves module injectivity by [03F3](https://stacks.math.columbia.edu/tag/03F3). Applying the affine case of 0A51 on each intersection gives acyclicity after its closed restriction. The Cech-to-cohomology spectral sequence then computes H*(Z,i*I) by the finite complex in the report. H0 identifies the degree-zero kernel with Γ(X,I). Positive-degree exactness is exactly the extra condition. The argument never assumes H0 on the affine pieces.

## 4. Fresh source verification and priority limits

SOURCE_CHECKS.tsv records ten exact primary checks: 0A51, 03SA, 0959, 03Q5, 03QP, 03SI, 01KP, 03F3, 0AAX and 03FD. All printed statements and proofs, or the expressly identified printed proof sketches, were read. Subsidiary references were not all recursively reread. In particular, 03Q5 prints a sketch referring to a more general continuity theorem; 03SI omits a covering-correspondence verification. Those limitations remain explicit.

The route report's Rydh, Hall–Rydh, Pippi, Schroeer and historical SGA discussions were read as provenance and failed-route documentation, not freshly reopened and verified here. No exploratory result from those discussions enters the proposed proofs beyond the previously established affine-Z input. The reductions are deductions from known inputs, without a first-result or literature-open assertion.

All proposed new primary citations use the manuscript's existing Stacks bibliography key. No new bibliography entry is needed.

## 5. Incorporation and evidence classification

PROPOSED_INSERTION.tex has SHA-256 **fae7fb3d2468f4a992af3d62e852f12a37b07d0badf310f023fb46ffbce782e0**. Its three complete results are lemma-henselian-finite-closed-descent, proposition-henselian-noetherian-reductions, and proposition-henselian-finite-degree-criterion. Exact normalized statements and complete proof hashes are in SOURCE_BINDING.json. The final Cech paragraph is a proved consequence with the same explicit inputs.

All three census entries should be **DERIVED_CONSEQUENCE**, with the original source-aware report/freeze/exposure, this later referee and known inputs identified. They are not clean reconstructions. The original report is immutable; the stronger Noetherian scope belongs to the later source-aware comparison.

PROPOSED_SCOPE_EDITS.md supplies a concise conclusion correction and one optional abstract sentence. No claim that the unrestricted separated or Noetherian implication is settled should be added. At this review freeze the records bind the input snapshot and proposed insertion. A separate insertion/source-binding record is required after authorized incorporation. No old mathematical statement or proof is altered by this review.

## References

The Stacks Project Authors. (2026). *The Stacks Project*. Specific statements, exact reading extents, stable tags and retrieval references are in SOURCE_CHECKS.tsv and linked above.

Henselian boundary continuation worker. (2026, December 3, UTC). *Henselian comparison at the separated Noetherian boundary: proved reductions* [Source-aware frozen research report]. Exact hash/freeze are in Section 1; the supplied model identity is GPT-6 Astra (OpenAI), ChatGPT Pro mode. This internal source is not independent literature corroboration.


## Root final-artifact acceptance, 3 December 2026

The three statements and their complete proofs were integrated without altering any of the earlier 27 statements or 25 proof environments. The later method-only addition discloses their source-aware origin and separate full referee. The final source SHA256 is aceda55d948d2887efd5bec9caf43ac7655ccdcdf7be77b2ede3f21471c32d13; PDF SHA256 407408621a1a07330bdd14a8e590603d13b294ce64894d7aa4109ed07ddc560d. The 26-page build has zero overfull boxes and no unresolved references. The root actually viewed all seven page sheets (pages 1–26); the exact observation receipt is research/stage2/root_checks/HENSELIAN_BOUNDARY_FINAL_VISUAL.json. These are artifact/layout checks, not new proof reconstructions. Final binding: research/stage2/henselian_boundary_referee/FINAL_PRINTED_BINDING.json.
