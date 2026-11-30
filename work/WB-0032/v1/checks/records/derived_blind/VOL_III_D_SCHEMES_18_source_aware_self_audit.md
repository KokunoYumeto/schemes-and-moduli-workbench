# Paper XVIII — separate source-aware comparison and self-audit

## 1. Exposure boundary and audited version

This is a later source-aware artifact. It does not replace, revise, or merge into the immutable statement-only original.

The original was sealed at 2026-11-30 05:25:54.918692 UTC with SHA256 `04e6388c5fe415225fd150e4b9ddd9605bb93a01bfd21413ac2c3f528fd2a3c1`. Root subsequently authorized this worker to read the complete target manuscript and compare its proofs with the sealed reconstruction. Before opening the proof body, this worker notified root and recorded the first exposure:

- **Time:** 2026-11-30 05:28:15.713723 UTC.
- **Target:** `papers/18_derived_adjoints/VOL_III_D_SCHEMES_18_derived_adjoints.tex`.
- **Snapshot SHA256:** `e1e5bb820afabbc0d10e6618a2a69490503fa4bd6ec8e45209d9eb381f3fbc68`.
- **Snapshot size:** 87,333 bytes, 2,184 lines.
- **Preserved audit snapshot:** `work/paper18_blind/source_aware_manuscript_first_exposure.tex`.

The full manuscript body was read. The first batched output was truncated in the middle; its missing overlap was recovered by reading lines 400–650, and lines 651–1100 were subsequently read in full again. The complete latter ranges 1101–1650 and 1651–2184 were read without truncation. Thus this audit is not based on excerpts or a sampled argument.

No external primary-source body, bibliography source, source-selection record, other worker's proof record, or existing certificate program was opened for this audit. No concrete mathematical discrepancy required such an opening. The cited literature's bibliographic accuracy and external theorem scope are therefore not newly certified by this artifact. The proof comparison below is between the target's complete mathematical body, the supplied statements, and this worker's sealed reconstruction.

This remains same-model review using the inherited OpenAI GPT-6 Astra runtime in the ChatGPT Pro context. It is not different-model or human verification. All six original sealed artifacts remain unchanged and read-only. The first-exposure record was separately created and made read-only.

## 2. Audit outcome

**No additional theorem-level defect, invalid proof step, missing hypothesis, or sign error was found in A–F.** The alternative target proof routes checked below establish the same conclusions as the original reconstruction. They do not require alterations to that original.

The first snapshot does contain several exposition or scope wordings which root had independently identified and reported it would correct. They are listed precisely in §10. The incorrect overview attribution of a comparison sign to cohomology groups should be corrected; the actual proof already obtains the sign from an explicit chain map. The remaining listed changes make definitions, quantifiers, rank consequences, subdivision orientation, finite-check scope, and provenance more explicit. No main theorem hypothesis or proof needs changing on their account.

This audit is bound to the first snapshot's hash. A subsequently revised manuscript must receive a separate bounded-delta check; it is not silently covered by this audit.

## 3. A — complete clause comparison

### A.1 Ordinary adjoints, coherent mates, and level induction

`lemma-derived-free` constructs the module adjoint by representing maps from internal free modules and then taking a cokernel presentation. The use of internal free objects is preserved: no replacement by external copies of the ring is made. The sheafification calculation of tensoring with A[S] correctly proves flatness, including over noncommutative rings with right modules testing flatness of left modules.

`lemma-derived-composites` obtains the mate isomorphism from equality of the full right-adjoint composites. Its transport on I/j has the correct source and target, namely the coherent identification followed by g!E_i→E_i′. The colimit formula is proved by its full adjunction, including target transition maps. The induction formula and the expanded bar agree with the sealed original.

### A.2 Adaptedness with arbitrary differentials

`lemma-derived-acyclic-bars` applies H to the *fully composed* functor indexed by f v(g_r)…v(g_1). It does not apply H after an unverified intermediate transition. The flat-cycle argument is valid because the acyclic complexes are bounded above: descending from the top shows that every cycle is flat.

`lemma-derived-split` contracts the augmented bar of an induced object with the signed extra degeneracy

\[
k_r=(-1)^{r+1}T^{r+1}F\eta_W.
\]

The manuscript explicitly avoids assuming that the separate contractions commute with the differential of a complex of induced terms. It uses horizontal exactness and the bounded-above finite-diagonal filtration. The other filtration proves acyclicity after applying u!. Closure under cones and shifts then gives the adapted computing class. This is the required argument for arbitrary differentials, not merely for maps induced from level families.

### A.3 Actual RHom objects: the target's alternative proof is valid

The target represents the comparison by the actual chain map

\[
\operatorname{Hom}_B^\bullet(u_!P,I)
\cong\operatorname{Hom}_A^\bullet(P,u^*I)
\longrightarrow\operatorname{Hom}_A^\bullet(P,J).
\]

Its proof differs from the sealed original's truncation argument but correctly handles the full D(Ab) assertion. The derived adjunction is initially used only for an induced free object C and an injective object V in degree zero. Both belong to the bounded-above setting, so this use does not silently require K∈D⁻. It gives Ext^k(C,u*V)=0 for k>0.

For Z=Cone(u*I→J), each term is Ext-acyclic from C. Starting below the lower bound, acyclicity of Z supplies short exact cycle sequences. Their long exact Ext sequences give

\[
\operatorname{Ext}^k(C,Z^{q+1}_{\mathrm{cyc}})
\cong\operatorname{Ext}^{k+1}(C,Z^q_{\mathrm{cyc}})=0
\quad(k>0),
\]

inductively. Hence Hom(C,Z) is acyclic. Taking C=P^p proves columnwise acyclicity. With P bounded above by N and Z bounded below by M, a fixed Hom degree t has indices M−t≤p≤N, so its diagonal is finite. Thus the Hom total is acyclic.

The cone convention agrees with Hom(P,Cone(f)): the second component of its differential is −d_I x−(−1)^t x d_P, which is exactly the negative Hom differential on the shifted component. No hidden sign is needed. This establishes the quasi-isomorphism of actual Hom complexes and does not assume that u*I is K-injective. The original's separate bounded-truncation proof and the manuscript's dimension-shifting proof are compatible alternatives.

### A.4–A.5 Bar formulas, levelwise specialization, and category colimits

The flat-input bar formula is obtained by comparing its bar with that of a computing resolution; intermediate bar objects are not declared flat. The stronger all-sequences version uses its explicitly stronger H. When v=id, the terminal comma object and flat level resolutions give Lu_i!(E_i) for arbitrary E∈D⁻.

`proposition-derived-comma` correctly reverses the comonad face order:

\[
d_a^{\mathrm{com}}=d_{r-a}^{\mathrm{cat}},\qquad
\partial_r^{\mathrm{com}}=(-1)^r\partial_r^{\mathrm{cat}}.
\]

The multiplier (−1)^{r(r+1)/2} intertwines the boundaries and leaves the internal differential unchanged. The module-valued category-bar justification proves adaptedness rather than merely citing a set-valued statement. The bounded-above restriction remains explicit.

### A ancillary clauses and additional corollary

Both C₂ rationalization variants have the correct *actual total adjoints*: levelwise rationalization for v=id and Q⊗E_b for the punctual target. The sign-module example separately violates preservation of flat objects and exactness on a flat short exact sequence.

The constant-Z C₀→C₁ example has left Kan values (V(a))_Z and V(t); its total adjoint is evaluation at object 1 of the last level. The circle example uses a flat, locally free rank-two local system and introduces no global-freeness or uniform-nilpotence assertion. Its additional field-coefficient noninjectivity argument is correct: a monodromy-compatible retraction would imply ρ(Te₂)−ρ(e₂)=ρ(e₁)=1 and simultaneously zero.

The extra punctual second-total corollary is also correct. An arbitrary right module B preserves a short exact sequence of left modules with flat quotient; flatness of B is only needed for the assertion on all exact sequences.

## 4. B — resolution, comparison sign, and repairs

The source geometry, ring maps, and first-total orientation produce precisely the tuple category in the packet. The level adjoints are evaluation at W and the identity, both exact. The total cokernel uses (α,−β), so identifying u!P with k by the sum of leaf coordinates is correct.

The projective resolution in `eq-fork-resolution` is exact at V and separately at both leaves. Its transformed differential matrices are the same as in the sealed original. The selected representatives

\[
(c,-c)\in D^{-2},\qquad (0,-d,d)\in D^{-1}
\]

define a quasi-isomorphism k[2]⊕k[1]→D in every characteristic. The comparison map to the normalized bar is explicitly lifted in the tuple category, and after u! is the z coordinate in degree −1. Therefore cσ is the projection with coefficient +1. This conclusion comes from the chain map, not from the dimensions of its two cohomology groups.

The noninvertible mate is correctly identified as α:k⊗_A V→W. Testing it on (A,0,0), as the manuscript does, is valid; the original used (k,0,0), which is another valid witness.

The repaired path condition retains every source path and every outer target arrow, including length zero. Its adaptedness proof uses arbitrary induced objects and arbitrary differentials, and the evaluated augmented bar is split. The additional sufficient cases—exact source inverse images, or invertible first-total mates together with exact outer functors—follow by composition or transport. The punctual tensor calculation is typed for noncommutative rings and retains arbitrary target J. No claim restricted to a one-point target index has been substituted.

## 5. C — full action proof, nerve maps, and contractions

### C.1 The coinduction splitting introduces no circularity

The target first constructs b uniquely from the dimension-one left base-change bijection and establishes its unit law. It then builds C(N)=s_*t*N independently of any action on N. Its action c is constructed by the first axiom; its associativity follows from the dimension-two evaluation bijection and the identity

\[
\varepsilon_{23}c_{12}c_{01}=\varepsilon_{03}
=\varepsilon_{23}c_{02}.
\]

For an already equivariant target, the intertwining property of the adjunct M→N uses only that target's action law and the characterizing equation for b; it does not assume b associative. Applying this to C(M) gives j:M→C(M). The degeneracy pullback r:C(M)→M satisfies rj=id by the t!⊣t* adjunction. Thus v₂*j is a split monomorphism, and cancellation transfers c's action law to b. This is a valid explicit alternative to the original's convolution-monad proof and uses no second-square hypothesis.

The final induction adjunction uses b s*ι=η and the unit law as stated. The only clarification needed is to declare the degeneracy symbol σ when first used; the mathematical map is unambiguous and root has listed that definition among its pending edits.

### C.2 All left-mate compatibilities

The displayed unit–commuting-square–counit formula for b′_β has the right direction. Transposition gives e₀,β(0)+1*η on one side and e₁,β(0)+1*b e₀₁*η on the other. Pullback of the defining action relation along (0,1,β(0)+1) proves equality, including repeated vertices. The second-total identification is levelwise, and no ψ_n is inverted here.

### C.3 Ordinary first-total identity

The bar expansion uses cartesianity of π*L to obtain the actual diagram G. Its first face is the coefficient map, without the second-total reversal. A cocone is determined at first vertices. The fact that the first axiom already gives ψ₁ invertible supplies exactly the edge action relations; no higher ψ_n is needed. The manuscript also checks the total transport e_{β(m),n}*b, so the levelwise colimit identification is indeed an isomorphism of first-total modules.

### C.4 Adaptedness and boundedness

In the cartesian-ring setting, all transition inverse images are exact and flat-preserving. Thus E_Y! and T_Y are exact and preserve levelwise flats. This stronger fact is legitimate here and was not imported into A. The flat-cycle, transformed-column, and termwise split-row arguments prove adaptedness for arbitrary differentials. The finite-diagonal bounded-above argument is used at each necessary point. Flat L then gives an adapted standard bar resolution of π*L.

### C.5–C.6 The suffix-section contraction and cone test

The suffix functor j:[n]→J_n satisfies pj=id and has τ:jp→id with pτ=id. Its prism H, with coefficient (−1)^k in the k-th insertion, has boundary id−JP. The terminal-object append homotopy has coefficient (−1)^{r+1}. Combining them gives

\[
K_r=H_r+Jk_rP,\qquad K_{-1}=Js.
\]

Directly at degree zero, ∂K₀+K₋₁ε=id, and at degree −1, εK₋₁=id. Thus the argument contracts the unnormalized augmented bar with the required signs. It is a valid alternative to the original's appended-simplex functor and two-prism construction.

The second-total isomorphism criterion is expressly for the canonical Ψ_L, detected by its ψ_n components. Full second base change implies this restricted test by applying its whole-adjunction conjugate to s*L. Without restricted base change the cone has differential (∂y+fx,−∂x), and the target augmentation is a chain-homotopy equivalence. Both the contractibility criterion and the acyclicity criterion follow. The manuscript correctly confines its contractions to individual levels and never infers a total-module contraction.

## 6. D — all-degree and integral checks

The star-category Kan formulas are correct and prove exactness and preservation of all flat objects for every transition. The first right base-change map is computed on a nonempty connected comma category with constant coefficients. A terminal object suffices in this calculation because the diagram is constant; no invalid claim about limits of arbitrary diagrams is made.

The vertex inverse image is right adjoint to exact evaluation at *, so it preserves injectives. The coefficients A_n(φ) are indexed by the admissible prepended labels and have the stated fold transports. At level d only x has two labels. The manuscript additionally proves failure of the *set* second base-change map by a diagonal Q(x)→Q(x)^2 on a two-element set. This correctly establishes failure of two-sidedness directly.

The nonlocalization argument is valid: a localization over Set would have U equal to the set left-adjoint image of the terminal object, hence U a singleton. But the star topos has 1+2^{d+2} subterminal objects rather than two.

For the derived calculation, the whole coefficient bar is the nerve chain complex of the opposite simplex category of two d-simplices glued along their boundary. The carrier functor and its natural transformation yield the stated chain-homotopy reduction to the finite face poset. This is an all-degree identification, not an extrapolation from a finite enumeration.

The face-union exact sequence is correct because each chain belongs to one maximal simplex. The boundary-poset induction also checks: U consists of nonempty subsets of {1,…,d}; W omits that full face. Any chain containing the omitted face lies in U, while every other chain lies in W. The contraction S→S∪{0}←{0} stays inside W. The intersection is B_{d−1}, and the reduced chain exact sequence gives the suspension shift. This proves the integral groups, with no rational-rank shortcut.

The primitive d=2 cycle agrees with the original certificate. With the manuscript's boundary cycle c,

\[
\partial U_i=-c,\qquad z=U_0-U_1,
\]

and the connecting homomorphism sends z to −c. The smaller cellular boundary matrices are correct. The standard subdivision orientation sends T₀−T₁ to −z; the snapshot's phrase “up to its stated orientation” should be replaced by that explicit sign as root plans. This is an orientation clarification, not a defect in the displayed nerve generator or its integral primitiveness.

The higher cohomology is supported only at x, and its arrow to * is zero; the target at * has no higher cohomology. The degree-zero augmentation is the constant module. Thus the derived object is abstractly nonisomorphic to the degree-zero nerve. Moreover the second-total objects are already abstractly nonisomorphic at x over Z and every field, by ranks two and one. The snapshot explicitly proves the failing canonical fold; adding the rank consequence makes this stronger statement unmistakable.

## 7. E — alternative all-degree arguments and the precise comma category

The boundary identities for x,y,z and the faces of ℓ(z)=(a,1,1) are consistent. Simplicial stability of the generated preorder follows from its all-operator definition. No new edge relation 1≤a is generated, so C₁ is indeed [a→1].

The target's first-axiom proof uses the correctly typed whole-adjunction conjugate e_last!d_last*P→s*v_n!P. The fiber at last edge a has terminal base word (1,…,1,a), whose last face is *. The fiber relevant at 1 is the whole category and has terminal *. The structure map and the comparison are the identity on P(*). Thus conjugating back proves the first axiom for every set diagram and in every degree.

The direct fiber-zigzag proof of uniform restricted base change is valid and shorter than the original classification proof. Its base cases are w≤s₀d₀w for a base word, x→*, and y←z→s₀x. Every arrow in these zigzags has identity first face. The degeneracy identities d₀s_j=s_{j−1}d₀ and s_js₀=s₀s_{j−1} propagate the assertion, while j=0 is immediate. Hence every object (w,h) of (d₀↓c) connects to (s₀c,id), proving nonemptiness and connectedness in all degrees.

The seven objects and their generating arrows in (d₀↓x) agree exactly with the original's exhaustive classification. Deleting y leaves a category with terminal s₀x. The value at z is zero, so restoring z→y imposes no relation between the two surviving Z summands. Both map positively to the target generator. This gives the actual fold (1,1), not merely a nonisomorphism inferred from cardinalities.

The contradiction to the full set axiom is justified: for the cartesian constant ring, an invertible set right base-change map induces an invertible module right base-change map, and whole-adjunction conjugation would make its module left mate invertible. Q disproves that implication's conclusion. The proof never asserts that every transition left adjoint in this example is exact.

## 8. F — full adjunction typing and Segal consequences

Both right-side composites are entire right adjoints:

\[
q^*h_!\dashv h^*q_*,\qquad g_!p^*\dashv p_*g^*.
\]

The conjugate therefore has type g!p*→q*h!:T/B→T/C. At E→B it is E×_B A→E×_D C, and evaluation at B→B gives A→B×_D C. Conversely all its values are pullbacks of that comparison. This proves the exact equivalence without points and does not use the invalid general rule that arbitrary partial mates preserve invertibility.

The right and left Segal factorizations through the adjacent-edge maps are correct and use only simplicial identities and associativity of fiber products. Thus the first pseudo-category axiom forces the second in the slice-localization case. The statement should explicitly put n≥1 on the adjacent-edge condition, as root plans, so that no empty-product convention is left implicit.

## 9. Original reconstruction self-audit after exposure

The original and the target agree on every asserted A–F conclusion, all coefficient diagrams, and all checked signs. The different routes are substantive alternatives:

| Topic | Sealed original route | Target route | Audit result |
|---|---|---|---|
| RHom for K∈D⁺ | Actual Hom-complex map; Hom adjunction extended by bounded truncation | Ext-acyclic cone and upward dimension shifting | Both valid; boundedness obligations met |
| Induced action | Convolution monad and canonical mate-pasting coherence | Coinduction action, split embedding, and cancellation | Both valid; only first axiom used |
| Target-bar contraction | Append-final-vertex endofunctor and two prisms | Suffix section and one prism plus terminal append | Both contract the actual augmented unnormalized bar |
| All-degree D homology | Relative simplex/boundary pair and support retraction | Two-face union and inductive boundary-poset contraction | Same integral groups and primitive cycle |
| E first axiom | Right-comma reflection to the base nerve | Whole-adjunction left-Kan conjugate | Both valid in all degrees |
| E restricted condition | Exhaustive simplex-type/comma classification | Fiber zigzags propagated through degeneracies | Same canonical folds and connected commas |
| F | Entire-adjunction conjugate tested at slice terminal object | Same categorical criterion | Types and directions agree |

No original assertion needs withdrawal, weakening, or correction on the evidence of this comparison. Its finite certificate remains an explicitly separate *part of the blind reconstruction process*, supporting only the finite d=2 calculation. Its all-degree arguments do not rely on that enumeration.

## 10. Precise first-snapshot wording corrections and later delta boundary

Root independently notified this worker of a pending batch of small corrections. The following are the relevant mathematical and provenance dispositions for this snapshot:

1. **Proof overview, first-total paragraph:** replace the assertion that the two cohomology groups determine the comparison sign. Correct formulation: the explicit lift to the normalized bar and its evaluation on the chosen cycles give coefficient +1. The proof at `eq-fork-sigma` and the subsequent cσ calculation is already correct.
2. **Abstract second-total failure in D:** add that evaluation at x gives rank-two versus rank-one free modules over Z, and dimensions two versus one over every field. This proves abstract nonisomorphism, beyond failure of the specified canonical fold. Keep C's necessary-and-sufficient BC_L statement expressly about its canonical comparison.
3. **Cellular subdivision orientation:** replace the vague “up to its stated orientation” wording by the exact relation that subdivision sends T₀−T₁ to −z under the displayed descending-chain convention. No change to ∂U_i=−c or the primitive generator is needed.
4. **Segal quantifier:** state n≥1 explicitly for the adjacent-edge maps. The proof uses σ₁=id and is correct for that range.
5. **Definitions:** declare σ as the degeneracy X₀→X₁ when first used, and make BG, essential, and punctual explicit. These are readability improvements, not new hypotheses.
6. **Finite-check scope:** specify the actually executed finite ranges and keep the d=2 certificate distinguished from the symbolic all-d proof. The all-degree claims have already been proved without enumeration. The stated count 113 of targets through degree five is consistent with the independent count 1+2+5+13+30+62, using |K_n|=2^n+binom(n,2)+2binom(n,3).
7. **Method wording:** the sentence that finite certificates were generated and checked “separately from those reconstructions” should acknowledge that this statement-only reconstruction itself authored and ran its own finite certificate. The valid distinction is between finite checks and all-degree proofs, with separately recorded programs and exposure boundaries; it is not separation from every reconstruction process.

No external source-body exposure was needed to reach these conclusions. The later patched hash, its exact diff, and acceptance or rejection of that bounded delta must be recorded in a separate follow-up audit. This document does not preapprove unseen edits.
