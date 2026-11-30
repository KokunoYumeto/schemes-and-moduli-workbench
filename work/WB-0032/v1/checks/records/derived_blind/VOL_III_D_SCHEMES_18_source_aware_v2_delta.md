# Paper XVIII — bounded V2 delta acceptance

## Exposure and scope

This document is a separate follow-up to the immutable first-snapshot source-aware audit. It changes neither that audit nor the original statement-only reconstruction.

- **Baseline TeX SHA256:** `e1e5bb820afabbc0d10e6618a2a69490503fa4bd6ec8e45209d9eb381f3fbc68`.
- **Baseline source-aware audit SHA256:** `6234189d482f119dd3f289c3bfef63a54e616c83339187957c68987b3d563854`.
- **V2 TeX SHA256:** `b3f067e792a708c2f8649dce4bd23425f388f6b7f1e9da96a03d2984601e05b9`.
- **V2 size:** 88,118 bytes, 2,198 lines.
- **V2 first exposure:** 2026-11-30 05:35:34.212617 UTC, after root explicitly authorized the bounded delta and after the first-snapshot audit was sealed.
- **Original reconstruction SHA256:** `04e6388c5fe415225fd150e4b9ddd9605bb93a01bfd21413ac2c3f528fd2a3c1`.

The complete unified diff between the preserved first snapshot and V2 was read. It contains ten hunks, all covered below. The worker did not open an external source body, another worker's proof record, or a pre-existing certificate program. This is a mathematical TeX delta review, not a new PDF rendering review. It retains the previously disclosed same-model limitation.

## Decision

**Accept V2's complete bounded delta.** Every correction is consistent with the previously verified proofs. No main theorem hypothesis, construction, or proof route changed. No further mathematical repair is required on this evidence.

The earlier first-snapshot audit remains true for its stated version, including its historical list of pending clarifications. This document records their disposition for V2 rather than editing that historical record.

## Hunk-by-hunk check

1. **Punctual and essential definitions.** “Punctual” is now explicitly equivalent to Set, and “essential” explicitly means that the geometric inverse image on sets has an additional left adjoint. These are the notions used throughout the arguments; no hypothesis has changed.

2. **Degeneracy symbol σ.** Declaring σ:X₀→X₁ resolves the notation used in the coinduction and induced-action proof. Its unit restrictions retain their original meaning.

3. **Segal range.** The adjacent-edge condition now explicitly quantifies over n≥1. This matches the proof beginning with σ₁=id and avoids an unstated convention for an empty iterated fiber product.

4. **Comparison-sign overview.** The overview now attributes the sign to the explicit lift to the normalized bar. This is correct: the chosen degree −1 cycle is (0,−d,d), and the actual comparison takes its z coordinate, giving +d. Cohomology ranks alone do not determine that sign.

5. **BG definition.** Identifying BG as the topos of G-sets is compatible with the coinvariant adjoint used in the C₂ examples.

6. **Abstract nonisomorphism.** The added rank argument in D is valid. Evaluating a hypothetical second-total isomorphism at x would identify Z² with Z, or k² with k. Their ranks or dimensions differ. This establishes abstract nonisomorphism as well as failure of the canonical fold; it does not alter C's specifically canonical comparison criterion.

7. **Cellular subdivision sign.** The new formulas send v_i to [v_i], an oriented edge ij to [e_ij,v_j]−[e_ij,v_i], and T_i to −U_i. For an edge, the boundary is [v_j]−[v_i]. For a triangle, the image of its cellular boundary is c, while ∂(−U_i)=c. Thus the formulas are a chain map, and subdivision sends T₀−T₁ to −z exactly as stated. The primitive nerve generator and connecting-map sign are unchanged.

8. **Sufficient path condition.** Replacing “the path composites must be controlled” by the explicit assertion that their exactness is a sufficient repair removes an unintended suggestion of necessity. Theorems A–F require no new hypothesis or proof change.

9. **Finite computation ranges and counts.** The star checks are now expressly at d=2; the input-degree, target-degree, and intermediate-degree ranges are distinguished. The exact counts are independently reproduced below from the displayed simplicial constructions. Their role remains finite verification accompanying the all-degree proofs, not an enumerative proof in all degrees.

10. **Method and provenance wording.** The new wording correctly distinguishes the source-aware certificate/verifier from the statement-only reconstruction's own independent finite calculation. It no longer incorrectly describes every finite calculation as occurring separately from every reconstruction. The original seal and the absence of pre-seal source exposure remain intact.

## Independent count check for the newly explicit numerical scope

The counts can be checked without opening the source-aware certificate program. A nondecreasing surjection [n]↠[r] is determined by its r cut positions, so there are binom(n,r) such maps.

For the d=2 star construction, the number of n-simplices, including the basepoint, is

\[
s_n=1+4\binom n2+\binom n3.
\]

The attached-cell construction has the base nerve's 2^n simplices, binom(n,2) degeneracies of x, and two families of binom(n,3) degeneracies of y,z:

\[
a_n=2^n+\binom n2+2\binom n3.
\]

For a fixed input n-simplex, the elementary simplicial identity families contribute

\[
w_n=\mathbf1_{n\ge2}\binom{n+1}{2}
       +\binom{n+2}{2}+(n+1)(n+2).
\]

The first term counts face–face identities only when both faces are defined, the second counts degeneracy–degeneracy identities, and the third counts face–degeneracy identities. Thus the relevant values are:

| Input degree n | Star s_n | Attached cells a_n | Identities per simplex w_n |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 3 |
| 1 | 1 | 2 | 9 |
| 2 | 5 | 5 | 21 |
| 3 | 14 | 13 | 36 |
| 4 | 29 | 30 | 55 |
| 5 | 51 | 62 | 78 |
| 6 | 81 | 119 | 105 |

A newly executed exact integer calculation gives

\[
\sum_{n=0}^{6}s_nw_n=14{,}699,\qquad
\sum_{n=0}^{6}a_nw_n=19{,}575,
\]

\[
\sum_{n=2}^{6}(s_n-1)=175,\qquad
\sum_{n=0}^{5}a_n=113.
\]

These are precisely the four newly stated counts. Two degeneracies on an input of degree six reach degree eight, so the stated intermediate-degree bound is also consistent. This check independently verifies the combinatorial counts and their scope; it does not claim a fresh re-execution of the other worker's entire certificate program.

## Preservation and final boundary

The original reconstruction and all entries in its SHA256 manifest were reverified unchanged and mode 0444 before this delta was finalized. The first-snapshot source-aware audit was also reverified against its recorded digest and read-only mode. The live TeX hash at finalization remained the V2 hash above.

There are no outstanding A–F proof repairs or source-body exposure requests from this worker. Any future change beyond this audited V2 must receive its own explicitly scoped check.
