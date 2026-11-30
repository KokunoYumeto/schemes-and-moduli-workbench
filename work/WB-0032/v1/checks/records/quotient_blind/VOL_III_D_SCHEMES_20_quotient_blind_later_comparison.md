# Paper XX — later comparison of the sealed reconstruction with V1, sources, and V2

## Decision and independence boundary

**Decision: accept final V2 Theorems A–D, including both scopes within B. No unresolved main-proof gap was found.** This document records exactly four main comparison events: A, B, C, and D. Source-context observations, examples, terminology checks, PDF inspection, and V2 transfer checks are supporting work, not additional main-check events.

Worker: `/root/quotient_blind`. Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode; runtime effort is not exposed. This is same-model mathematical review, not human verification or formal proof.

The statement-only original was closed and sealed before any target/source exposure. Root subsequently reported complete reading and independent hash/mode verification of all four original records, with its acceptance receipt timestamped 2026-11-30 09:17:05 UTC. Only after that report did root authorize the present comparison. The receipt itself and other workers' reviews were not opened. None of the original four records has been modified.

### Inputs and actual reading

| Input | SHA-256 | Actual exposure/read coverage |
|---|---|---|
| Frozen V1 TeX | `d6400c20564481c8eca4fde98d5ee5a6c9ebd3c41bb30790dd4679d7ae8324d7` | First target-proof byte read: `2026-11-30T09:18:24.243016+00:00`; all 839 lines read. The first tool output truncated its middle; omitted lines 343–693 and boundary lines 339–346 were explicitly re-read. |
| Frozen V1 PDF | `c4432ebc46eb7ca766b580e231107b00a448bcc15d3a0da85b18e133f70d1a42` | First byte read: `2026-11-30T09:18:56.767519+00:00`; all 11 rendered pages directly inspected. Completion recorded before V2 exposure. |
| Current `geometry_K.tex` | `76af80534038a00e2d42b3b39020efcf787a848dcb7ae5920e3325b364df2a1e` | First source-proof byte read: `2026-11-30T09:18:24.245986+00:00`; semantic reading restricted to Ka 15–45, Kc 126–166, Kd 170–190, Kf 284–317, Kg 320–387. No checkpoint/history copy was read. |
| Frozen V2 TeX | `036f547c6999486b037f7ef2b66e8c559e5da9689d7ffff37d8e903e14637ddd` | First byte read: `2026-11-30T09:23:20.019443+00:00`; complete exact V1→V2 diff and all four final theorem blocks read. All 11 proof environments are byte-identical to V1. |
| Frozen V2 PDF | `51ed35ce1060c34b1e2b397bcf279aba70026c870dd5fe3dac81249979090db5` | First byte read: `2026-11-30T09:23:20.022625+00:00`; pages 1–4, containing the revised conventions and all final A–D statements, directly read; completion recorded at `09:25:28.768050+00:00`. No claim of visual inspection of V2 pages 5–11 is made. |

The full paths and more detailed chronology are in the accompanying later exposure log. PDF workflow instructions were used as tool guidance; no external mathematical reference page was opened. The Stacks, Hall–Rydh, and Heinloth–Schmitt references below remain inputs as granted or quoted, rather than separately verified external sources in this review.

## Main comparison A — homogeneous quotient and flatness

**Accepted.** V1 statement: lines 107–123; structure-group lemma and proof: 304–347; main proof and finite example: 349–403. V2 preserves the statement and all proof text. Source counterpart: Kc, with Kd as surrounding free-action context.

The target's left action of H on Q, together with the equivariance condition f(eh)=h⁻¹f(e), is precisely the convention used in the sealed reconstruction after converting to the right action q·h=h⁻¹q. There is no discrepancy in action direction. The contracted product relation (p,h)·g=(pg,g⁻¹h) makes f([p,h])=h⁻¹G independent of its representative. Reduction takes the fiber over the identity coset. A local lift f(e₀)=hG puts e₀h in that fiber; the stabilizer computation forces the unique transporter between two fiber points to lie in G. Both composites and their behavior on arrows/base change are present in the target.

This establishes the equivalence with BG before flatness is known. The forward implication uses the free flat quotient theorem. The reverse implication uses the exact classifying-stack criterion granted in the statement packet, after algebraicity of [Q/H]. Neither proof treats an epimorphism of fppf sheaves as an fppf morphism of schemes. The source Kc argument and the independently sealed argument use the same valid dependency, now expanded in the target.

The dual-number example checks the Hopf relations, closed matrix embedding, and nonflatness. The target uses the valid elementary fact that a finite flat module over the local Artinian ring A is free, contradicting its odd dimension over F₂. The sealed proof independently gives a tensor-injectivity witness. These establish the same obstruction; no computational claim is needed for the proof.

## Main comparison B — arbitrary-site rigidity and finite Galois descent

**Accepted as one main comparison, including both authorized supplements.** V1 statement: 133–151; proofs: 457–516. V2 leaves these unchanged. Source counterpart: Ka.

The general-site statement retains the necessary slice-site automorphism-sheaf hypothesis and assumes exactly the fiber products used. Local isomorphisms agree because their ratio is an automorphism of a pullback of ξ. The Isom sheaf glues them; uniqueness on the triple intersection supplies the cocycle and uniqueness on the diagonal gives normalization. The stack axioms supply effectivity and full faithfulness. The marked descent groupoid is nonempty with a unique arrow between any two objects, hence equivalent to the terminal groupoid. Pullback to U×ₛT and sheaf separation prove triviality of the entire descended automorphism sheaf. No representability or subcanonicality hypothesis has been inserted or silently used.

For the finite Galois clause, the displayed map a⊗b ↦ (aσ(b)) identifies the double intersection with copies of Spec L, with the stated two projection pullbacks. Triple intersections have the same field-component form. Ordinary Aut over L therefore supplies precisely the uniqueness needed on those components. The target correctly concludes trivial automorphisms over k and does not claim universal rigidity under this weaker premise. Its marked uniqueness assertion matches the supplement.

Source Ka's finite-Galois wording refers to geometric automorphisms. The final paper avoids relying on an ambiguous geometric-point formulation: it states the sufficient condition Aut over L explicitly. Its αₚ example correctly distinguishes geometric-field automorphisms from the full automorphism sheaf, and explicitly does not present that distinction as a refutation of the bounded finite-Galois conclusion. The arbitrary-site scope and the absence of a least-field claim are both preserved.

## Main comparison C — finite locally free Hopf torsors

**Accepted; V2 makes the algebra category fully explicit.** V1 statement: 160–186; proof: 577–635. V2 statement begins at 162, and its unchanged proof begins at 581. Source counterpart: Kg; the cocycle context in Kf is compatible.

Affine descent over Spec R produces C from a torsor; finite local freeness and faithful flatness descend from the local model. The pullback of (p,g) ↦ (p,pg) is exactly β(c⊗d)=(c⊗1)ρ(d). This is the correct order for a right action. Conversely, finite local freeness gives finite algebra presentation, faithful flatness makes Spec C an fppf cover, and β identifies the base change with the trivial torsor through the diagonal section. The trivialization is equivariant by action associativity. Algebra arrows correspond contravariantly, and equivariant torsor maps are isomorphisms.

The fiber-rank calculation m²=mq is valid because faithful flatness gives m>0. The invariant calculation uses the faithfully flat equalizer, identified under β; this is exactly the equalizer proved in full in the sealed original. Base change preserves all defining conditions. For arbitrary schemes, compatibility on overlaps can be checked on affine covers of those overlaps, so no separatedness or affine-intersection hypothesis is needed for gluing quasi-coherent algebras and relative spectra.

V1 already said “algebra coaction.” V2 additionally specifies a unital R-algebra homomorphism and an R-algebra isomorphism for β. This removes the merely-linear misreading tested in the sealed original. It is clarification of the intended category, not a changed proof. The zero-algebra warning explicitly concerns a nonzero base ring and is compatible with the zero-ring edge case. Nothing extends the finite locally free criterion to nonflat groups.

## Main comparison D — complete αₚ groupoid

**Accepted.** V1 statement: 194–214; proof: 653–713. V2 retains the mathematics, explains the meaning of H¹ in the statement, and leaves the proof byte-identical. Source counterpart: the αₚ part of Kg.

The explicit canonical-map inverse t ↦ w−z respects the relations in characteristic p. The resulting Tₐ are finite free faithfully flat torsors. Essential surjectivity is proved by the same extension-to-Gₐ argument used in the sealed reconstruction, expressed through local sections. The signs check exactly: sⱼ=sᵢ+cᵢⱼ, cᵢⱼ=bⱼ−bᵢ, and the local coordinate of sᵢ+c is bᵢ+c. On overlaps, bᵢ+cᵢⱼ+c=bⱼ+c. Thus the local maps glue in the asserted direction. Vanishing of H¹(Gₐ) yields the bᵢ on the chosen cover by comparison with a global section of the extended torsor; the target explicitly explains this, avoiding an unjustified passage from derived cohomology to a Čech coboundary.

For arrows, the pullback is Cₐ′→Cₐ. Equivariance makes the difference of generators invariant, hence a unique b in R; injectivity of R→Cₐ gives a′=a+bᵖ in R itself. The converse, inverse −b, and composition b+c are correct. The automorphism kernel, additive quotient, and perfect-field monomial basis follow. Perfectness is used exactly to identify k[u]ᵖ with the k-vector subspace k[uᵖ]. Nilpotents and the empty base introduce no exception.

## Supporting observations and exact V2 transfer

The complete V1 reading also included the cocycle proposition, free-action corollary, fixed-point example, bundle propositions, scope discussion, method note, and references. The cocycle gauge equation and the map sᵢ↦sᵢ′hᵢ⁻¹ have matching orientations. The free-action and Gₘ examples preserve the distinction between freeness and absence of a common fixed point. The bundle propositions apply the hypotheses of the results as quoted in the paper/source; this review does not claim an independent reading of those external papers. None of these supporting observations is an extra main comparison event.

One actual V1 convention error was already identified by root: an affine group over a nonaffine base need not have torsors with affine total scheme. For example, the trivial group over P¹ has the identity torsor P¹→P¹. The correct assertion is affineness over the base. V2 makes exactly that repair. It does not alter the affine-base argument in C.

The complete exact diff is saved separately. Its changes are limited to: defining αₚ in the abstract; replacing absolute by relative affineness; defining BG on first use; naming the Hopf structure maps; explicitly requiring unital algebra coactions and an algebra isomorphism; explaining H¹ for the commutative group αₚ; and replacing “refines” by a more neutral description of the groupoid exposition. There are 11 proof environments in each version, and all corresponding environments are byte-identical. A and B theorem blocks are unchanged. C and D changes are the stated clarifications, with no weakened hypothesis or strengthened conclusion.

All V1 PDF pages were read and found legible, with no mathematical rendering omission. V2's final statements and corrected conventions were directly checked on pages 1–4. The table moves to page 4 after reflow; this does not alter its content or the proofs. The transfer of the remaining mathematical text rests on the complete exact source diff, not an invented claim to have visually read additional V2 pages.

## Final disposition

There are exactly four accepted main comparison results: A, B, C, and D. Both B supplements are included within B. The known convention correction and the algebra-category clarification are present in V2. No further mathematical repair is requested. External theorem verification is limited to the originally granted or subsequently quoted scope, as explicitly disclosed above.

The original reconstruction remains the sole statement-only record. This later comparison, its exposure log, exact diff, machine-readable receipt, and seal manifest are separate records. No central paper, source file, other worker record, or native unit was modified or exported by this worker.
