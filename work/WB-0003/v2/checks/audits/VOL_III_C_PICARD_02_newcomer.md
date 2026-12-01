# Paper 02: complete newcomer reading

## 1. Result and exact status

**Result:** the complete assembled TeX source and bibliography were read in their manuscript order, including every proof and the newly inserted second cohomology argument from the smooth inseparable branch. No remaining substantive mathematical gap was found in the final snapshot recorded below. The concrete notation and order-of-exposition issues reported during the reading were corrected by the authoring agent, and the changed passages were then read again.

This is an **EXPOSED newcomer-style reading**, not a statement-only reconstruction. The reader had previously prepared the primary-source comparison and had already seen parts of the family and all-characteristic arguments. “Newcomer” here records the requested complete, sequential reading for accessibility, notation and logical dependencies; it does not claim lack of prior exposure. It must not be counted again as an independent proof.

Runtime: **GPT-6 Astra (OpenAI), ChatGPT Pro mode; a separate effort value is not exposed.** No human check or formal proof-assistant check occurred. No manuscript source was edited by this reader. PDF page-by-page visual review and the final build are being handled separately by the parent; this receipt does not claim that work.

## 2. Ordered reading receipt

The reading followed the actual input order, not a search of theorem statements alone:

1. Main file: preamble, abstract, conventions, all three introductory theorems, attribution and scope, comparison table, and proof overview.
2. `roots.tex`: the entire finite-flat algebra, general-basis choice, smoothness, connectedness, cohomology and affine-chart embedding proof, plus the diagonal-root-of-unity remark.
3. `embedding.tex`: both criteria and both proofs, including the length-two subscheme argument over the base curve.
4. `family.tex`: the connection lemma and equality case, the geometric family hypotheses, the eigensheaf formula, ampleness, both directions of the exact nonvanishing range, exclusion of very ample nonvanishing in this family, and the explicit characteristic-three boundary.
5. `allp.tex` through the proof of the seed proposition: the Artin–Schreier curve, differential and genus calculations, Tango extension and local branch gluing, smooth cyclic cover, global generation, exact cohomology and explicit very ample power.
6. The nested `branch_duality.tex`: the complete second argument, including restriction to the branch curve, adjunction, the two uses of curve duality, the large-degree induction and every exponent in the resulting cohomology calculation.
7. The rest of `allp.tex`: the proof of the main theorem and the Picard tangent/alpha-p assertion, including the subsequently added FGA citation.
8. `two.tex`: every explicit coordinate calculation, bundle transition, branch equation, all five cohomological counts, ninth-power embedding, final root cover, finite-field descent and Picard restriction; the added early verification of the extension hypotheses was re-read in its final position.
9. `restrictions.tex`: the surface-reduction argument, Frobenius-nilpotence bound, embedding-dimension consequence, general-type and numerical restrictions, lifting obstruction, the seed’s Kodaira dimension, and the explicit symmetric-dual counterexample.
10. `source_corrections.tex`: the complete characteristic-five counterexample, exponent diagnosis, inverse-line-bundle correction and canonical-sign correction, including all their proofs.
11. The main file’s concluding open questions and method/availability section.
12. Every entry in `references.bib`, including version-specific notes and verification-scope fields. The final bibliography was read again after the added FGA entry.

The absolute file paths, line counts, byte counts and SHA-256 values of the final read snapshot are recorded in section 7. The nested branch input is included explicitly. No TeX input in the paper directory was omitted.

## 3. Mathematical and dependency checks

### 3.1 The roots theorem

The covering algebra really is the tensor product of independent root algebras; its rank is `m^r`. The summand exponents are sums of the individual indices. The proof does not confuse this cover with the projective Kummer quotient of degree `m^{r-1}`.

The simultaneous Bertini conditions are compatible with forming a basis: each is a nonempty open condition in the irreducible parameter space, and there are only finitely many intersections to control. At a common branch point, the relevant equations are roots of part of a regular system of parameters; all other equations are étale. This establishes smoothness even at intersections of branch components. Connectedness uses the vanishing of sections of negative powers of the ample `Q`, and the positive-dimension hypothesis is present. Smoothness and connectedness over the algebraically closed field then give integrality.

The affine-chart proof of very ampleness includes tangent directions. On the chart `u ≠ 0`, the coordinate ring of the embedded base is generated by the ratios `s_i/u^m`. In the cover these are powers of `t_i/u`, so the root ratios generate the whole ring. The chart argument gives an immersion, and properness gives a closed immersion. The extra sections pulled back from `Q` are retained; omitting them would leave the diagonal root-of-unity identification described in the remark. The cohomology formula follows from the actual finite algebra, not from a trace assertion about a possibly different cover.

### 3.2 The two embedding criteria

The filtration of `Sym^a(V)` has precisely the stated line quotients. After removing a subscheme of length one or two, the degree bounds give the required `H^1` vanishing. The argument with the scheme-theoretic image `W` of a length-two `Z` is valid: when `W` has length two, the finite algebra injection has equal lengths and `Z → W` is an isomorphism. A section of the projective bundle over the Artinian base is then separated by the relative `O(a)`.

For the finite-cover criterion, module generation by sections of `B ⊗ M` on an affine `B`-chart implies algebra generation after adjoining the base coordinate functions. The proof uses all those sections as ratios of sections of the pulled-back bundle. It therefore proves the claimed embedding of the whole finite cover, including ramification.

### 3.3 The exact family range and its applicability

The connection argument uses the nonsplit hypothesis at exactly the needed point: the off-diagonal connection term cannot vanish, or Cartier descent would split the original extension. The scalar `j` used in the descending component induction is invertible only because `n < p`. The equality case is stated for the actual line bundle `T^n`, not merely any line bundle of the same degree. Subtracting a scalar multiple of the canonical quotient uses perfection of the field, which is available.

At `a = ℓ`, every contributing symmetric degree is below `p`, and the degree deficit is `−(i+b) deg(N)`. The later vanishing for `a ≥ ℓ` is propagated by the divisor sequence; the proof never applies the connection lemma in unproved large degree. For `0 < a < ℓ`, the index restrictions are exactly

```text
i ≥ a,   id ≥ 2,   i ≤ ℓ−b.
```

If such an index exists, choosing `i = ℓ−b` makes the target line exactly `T^{id-2}`, so the equality clause proves nonvanishing. If none exists, all eligible terms have the strict degree deficit. Thus both directions of the stated range are established. The exceptional endpoint when `d = 1` is isolated correctly.

The family’s geometric assumptions are explicit: `N` has positive degree, the extension is nonsplit and Frobenius-split, and the inseparable multisection is smooth and disjoint from the positive section. Global generation of `N` is not a hypothesis of the general family lemma. This matters in the later characteristic-five example, where `N = O_C(∞)` is used only through its positive degree.

The fiber restriction argument excludes very ample nonvanishing only on this cyclic seed and within the stated positive two-parameter family. The later root cover changes the surface, so there is no conflict between the exclusion and the main theorem.

### 3.4 The all-characteristic seed and the second proof

The Artin–Schreier pole calculation proves irreducibility and the unique point at infinity. The local relation `v + wv^c = w^p` gives the stated order of `dx`, and the numerical choices make `d_0/ℓ` both positive and divisible by `p`. Thus the two displayed sections really generate `N`.

The equality `T^p = Ω_C^1` is used to obtain nonvanishing local differentials, not merely an inequality of their divisors. This is what makes the inseparable branch smooth. The branch transition equations agree with the extension transitions, and the branch is disjoint from the distinguished section. The tame cyclic algebra therefore gives the claimed smooth connected surface.

The two summands generating `Q` have the stated behavior away from and along the ramification section; the second has valuation `1−ℓ = −p`, exactly what is needed for `O_S(pE)`. In the first cohomology proof, all indices below `p` vanish by strict degree, and the last has a one-dimensional Hom space. Higher negative powers use the already proved family vanishing. The explicit very ample power uses the two embedding criteria with a strict margin in the base degree bound.

The branch-duality proof is a genuinely different calculation within the printed argument. The local monomials give an injection `Sym^a(V) → F_*O_G` for `a < p`, and an isomorphism at `a = p−1`. For larger degrees the divisor sequence has kernel `T^p ⊗ Sym^{a−p}(V)`. Applying Serre duality twice gives the displayed Hom formula; adjunction makes its line bundle `F^*N^{c−(p−1)ℓ}`. The induction preserves both strict inequalities. The identification of a symmetric power with a dual twist is used only below `p`, where the factorial is invertible. Both the `r = 1` equality summand and the `r ≥ 2` inequalities check out.

The proof of the main theorem then uses the direct-sum root formula. Exactly the zero multi-index contributes to negative `H^1`. The divisor sequence identifies that space with the tangent kernel because both spaces of constants are `k`. The use of Kweon supplies the alpha-p homomorphism while the paper explicitly keeps geometric-point injectivity separate.

### 3.5 The characteristic-two formulas and the order of the proofs

The coordinate identities for `t = y/x^8`, the divisor of `t`, the equality `dt = x^6 dx`, and the valuation of `dx` agree. The affine coordinate ring and pole orders give the asserted bases of `H^0(N)` and `H^0(N^3)`.

The explicit quadratic branch has the required transition and nonzero differential, including at infinity. In the final text, the Frobenius-splitting and nonsplitting of the displayed extension are verified immediately here, before the general family formula is invoked. The quadratic expression gives a line subbundle of `F_C^*V` mapping isomorphically to `N^6`. Restriction to the smooth inseparable branch identifies `V` with its degree-two pushforward; its single global section rules out splitting. This removes the earlier forward hypothesis concern.

The corrected ramification divisor is `E` throughout. The negative direct images use `(Sym^a(V))^∨`, and the filtration of this actual dual has the required negative line quotients. The resulting values are

```text
h^0(Q) = 6;  h^1(Q^{−1}) = 1;  H^1(Q^{−r}) = 0 for r ≥ 2;  h^1(O_S) = 9.
```

The three ninth-power counts are `210, 186, 160`, summing to `556`. The final direct sums then give `6+556 = 562` sections and `9+556 = 565` for the irregularity. No enumeration of the huge covering is required for these calculations.

One forward reference remains intentionally: the characteristic-two seed proposition proves ampleness by citing the later ninth-power embedding proposition. This is not circular. The latter uses the two elementary embedding criteria and the explicit vector-bundle degree bounds; it does not require the prior ampleness of `Q`. The main all-characteristic theorem has already been proved before this separate explicit calculation.

The finite-field descent paragraph is now explicit. The equations and vector spaces descend to `F_2`, the open set of good bases is nonempty over its algebraic closure, and a point has finitely many algebraic coordinates. The resulting example therefore descends to a finite extension before base change to any indicated `k`.

### 3.6 Restrictions, symmetric duals and source corrections

The surface-reduction exact sequence uses a largest nonvanishing negative power and is valid in the claimed dimension. The Enokizono contrapositive gives the integer inequality `q_nil ≥ h^0(L)`, with the correct nilpotent part and all stated field and positivity assumptions. The small embedding-dimension exclusion uses only projective-space cohomology. The quasi-elliptic case in the general-type argument uses degree at least three on an integral arithmetic-genus-one fiber, so it meets both corrected Zhang thresholds. The minimal-model inequalities match Terakawa’s strict vanishing bounds, and Langer’s strict inequality is valid also for `p = 2`.

The identification of the characteristic-two `V` with `F_*O_C` is checked by the displayed transition matrices, with coefficients acting through their squares. The multiplication splitting `Sym^2(V) → V` gives the claimed line kernel and both different section dimensions. This proves the asserted failure of interchange of symmetric power and dual in the example, without making such an interchange in the earlier cohomology proofs.

For the characteristic-five counterexample, the differential computation, `E^2 = E·F = 1`, the canonical class `18E+11F`, ampleness and minimality all align. The quotient to `T^3` produces a global section of the corrected sheaf summand, so the nonvanishing is established on a surface satisfying every hypothesis of the quoted v1 corollary. The exponent, missing inverse and local sign discussions distinguish substantive scope failure from typographical errors. They remain explicitly tied to the inspected primary versions.

## 4. Concrete issues raised and final disposition

| Finding during the reading | Suggested correction | Final snapshot |
|---|---|---|
| The root algebra was indexed by `a_i` but its exponent used undefined `r_i`. | Use `Q^{−(a_1+…+a_r)}`. | Corrected; the entire display was read again. |
| Five numeric divisor occurrences in the characteristic-two section still used `T` after the ramification section was named `E`. | Change `3T`, three occurrences of `2T`, and `18T` to the corresponding `E` expressions. | All five corrected and re-read. |
| The explicit characteristic-two extension’s nonsplit and Frobenius-split hypotheses were established only later, although the family framework had already been invoked. | Give a short direct verification after constructing the smooth branch. | Added there; the verification was read and checked. |
| A first-direct-image sheaf summand was written as a global Hom space. | Keep the dual-tensor sheaf notation and then describe its global section. | Corrected at the characteristic-five `i = 5` summand. |
| The final sentence about dual symmetric powers spoke of repairing an unspecified error, potentially suggesting one in the already corrected current public v3. | State the correct filtration consequence directly. | Historical implication removed; final sentence re-read. |
| The tangent-space assertion and finite-field descent benefited from explicit support. | Add the FGA tangent citation and spell out finite coordinates of a good basis. | Both present and read in the final text. |

No unresolved issue from this list remains. No additional manuscript edit is requested by this reading.

## 5. Bibliography, source scope and references

Every bibliography entry was read. The use of preprint rather than journal page numbers is explicitly declared for Mukai, Kweon, Lauritzen–Rao, Zhang and Zheng where required. The 2023 publication years for Enokizono and Zhang are not silently replaced by their legacy key years. The two Zheng counterexample claims are confined to arXiv v1, and the Mukai inverse correction is confined to RIMS-1736. The Bernasconi–Valloni comparison keeps nonvanishing for the original bundle separate from generation of its pth power. The paper does not present mirrors of the earlier AI note as independent corroboration or claim priority.

The prior source-comparison audit and receipts record the exact primary passages personally read for this work. In this newcomer pass I additionally reopened the official Stacks pages for [Tag 0E8T](https://stacks.math.columbia.edu/tag/0E8T), [Tag 0BS2](https://stacks.math.columbia.edu/tag/0BS2), and [Tag 01XT](https://stacks.math.columbia.edu/tag/01XT). I read the corresponding original TeX at `varieties.tex`, lines 4385–4409 (complete length-two criterion and proof), `curves.tex`, lines 578–644 (complete curve-duality lemma and proof), and `coherent.tex`, lines 1602–1623 (projective-space cohomology statement), with the initial Čech setup also read. These have the hypotheses needed here.

The additional Lazarsfeld, FGA and paper-one bibliography entries were read as entries and checked for alignment with their use in the manuscript. Their full external source proofs were not newly read in this newcomer pass; their separate source verification belongs to the parent’s record. In particular I did not reopen the closed paper-one manuscript or other reconstruction workers’ reports to check its numerical theorem cross-references. This limit does not affect the elementary blow-up calculation checked here. The final PDF assembly must retain the correct cross-paper numbers.

The label and citation inventory below is a narrow consistency check, not mathematical testing. The actual mathematical verification is the complete reading described above.

```json
{
  "unresolved_internal_labels": [],
  "duplicate_labels": [],
  "unresolved_bibliography_keys": [],
  "tex_files_in_directory_not_read": []
}
```

## 6. Remaining scope limits

The conclusion is “no gap found in this exposed complete reading,” not a formal proof certificate or human endorsement. It does not certify every theorem in every cited article, novelty, minimum covering degree, or the separate geometric-point restriction question. It also does not certify publication of the named code file at a particular public repository revision; availability and the PDF’s every-page visual check are separate completion tasks.

The source-format and version limits in the frozen Kodaira source register remain in force. The corrected manuscript does not depend on an uninspected version of the disputed source statements. The bibliography and proof order make clear which computations are original to this assembled AI text and which published inputs are being applied.

## 7. Final read snapshot

Snapshot recorded at **2026-11-29T19:15:09.543465+00:00**. Every file below was read completely; later corrections were read again before this receipt was written.

```json
[
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02.tex",
    "read_scope": "complete; final changed passages re-read",
    "lines": 140,
    "bytes": 14236,
    "sha256": "825f9f0ec56cdd3d94e8ea8fb3b4091c8432b677b09f5ce6f2350a965da6028b"
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_roots.tex",
    "read_scope": "complete; final changed passages re-read",
    "lines": 64,
    "bytes": 4497,
    "sha256": "5e32444d9a5312b170fa469428b4678523606cfd4288467762049e92ad249786"
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_embedding.tex",
    "read_scope": "complete; final changed passages re-read",
    "lines": 25,
    "bytes": 2997,
    "sha256": "310b8666e1c05697e8abdbfddcfcab6207e9ef375644061b17657f768716f33d"
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_family.tex",
    "read_scope": "complete; final changed passages re-read",
    "lines": 143,
    "bytes": 10453,
    "sha256": "b31b4311a4b502a5b27004cc6569184e198d3e8ff6233683feaaa4b914477876"
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_allp.tex",
    "read_scope": "complete; final changed passages re-read",
    "lines": 109,
    "bytes": 8114,
    "sha256": "4cc6949263c560ae6dd6782be4fcb7001e7e110727ac7a86f048c2617043f600"
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_branch_duality.tex",
    "read_scope": "complete; final changed passages re-read",
    "lines": 70,
    "bytes": 3763,
    "sha256": "1092b8c6dc68183b3c442e29030a8f174db6915f0bb291a9ccc15239e6df2cc3"
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_two.tex",
    "read_scope": "complete; final changed passages re-read",
    "lines": 166,
    "bytes": 11660,
    "sha256": "e7bdfcdb91e3cfdc978370264845f82e23cb21a947239f231ad7ab384f042cc9"
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_restrictions.tex",
    "read_scope": "complete; final changed passages re-read",
    "lines": 102,
    "bytes": 7924,
    "sha256": "0c783b5d2117a485c10e35759cfe141c3e1e8362a6952b2bd43c8bf5c7471235"
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_source_corrections.tex",
    "read_scope": "complete; final changed passages re-read",
    "lines": 108,
    "bytes": 7487,
    "sha256": "5add523aa4ecdbef66682d8b4f2bc3707368c650bbe5870f33ffa168dff7a5b8"
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_references.bib",
    "read_scope": "complete; final changed passages re-read",
    "lines": 311,
    "bytes": 13831,
    "sha256": "6a107c4cba8ea5923465d37a157f68363a5b65c86b5e970a42252b362c5374a4"
  }
]
```


## 8. Dated delta supplement: cuspidal linear systems and the index calculation

**Date:** 2026-11-29T19:30:05.580534+00:00. **Scope:** the two specified mathematical additions, their surrounding text and references, the updated bibliography fields, and the final three presentation edits. This remains an exposed newcomer/source comparison. No later paper was begun.

### 8.1 Preservation and report-format repair

Sections 1–7 retain their substantive content and their original manuscript snapshot. Their mathematical notation has been repaired after escaped-string corruption was identified: missing command backslashes, a vertical-tab character in the dual symbol, and a newline inside the nonvanishing-chart condition were replaced by readable inline code or plain mathematical notation. Eighty-six inline occurrences and two displays were repaired. No mathematical finding or earlier manuscript hash was changed; equality of the historical source-snapshot JSON was checked directly.

The exact pre-repair report had SHA-256 `9e1392caf86c7e0169352143c8e08a5ec74e9361b511165ddaf00a8c6eafdd6a`. Its original bytes are preserved at `/workspace/scratch/35bab0295b9e/tmp/newcomer/VOL_III_C_PICARD_02_newcomer_20261129_before_format_repair.md`. That archive records the formatting defect rather than replacing the corrected user-facing report. This report repair did not alter any manuscript source.

### 8.2 General cuspidal-curve lemma and its application

The full revised family source was read, including the new lemma labelled kodaira:cuspidal-fibre, its complete proof, and the shortened proof of kodaira:family-no-embedding. The new lemma is correctly stated for every integer ℓ ≥ 2 prime to p; it does not need ℓ to divide p+1. Its stated curve has affine coordinate ring k[t^p,t^ℓ], normalization P¹, and a smooth point at infinity.

For 0 ≤ a < ℓ, the global sections of O_F(a∞) are exactly the semigroup monomials of pole order at most a. Distinct powers of t have distinct pole orders, so cancellation cannot create an additional allowed section. A nonnegative semigroup exponent smaller than ℓ must be divisible by p. Thus, on the dense affine chart where the constant section is nonzero, every coordinate function of the complete system is a polynomial in t^p. Its differential vanishes on the dense smooth locus.

This covers a = 0 and any other case in which the complete system is constant. It does not presume generation at infinity. For a subsystem, coordinate ratios lie in k(t^p) on the open where a denominator is nonzero, so their differentials vanish as well. An ambient very ample bundle therefore cannot restrict to this bundle on a closed curve: the ambient embedding would supply a subsystem separating the curve’s tangent directions. The last assertion is consequently proved, not merely the failure of the complete system.

The family application retains the already established vanishing for a ≥ ℓ and applies the new lemma only for 0 < a < ℓ. Its fiber and ramification-point description match the lemma’s hypotheses. The reference occurs after the lemma, and the former duplicate argument is replaced without losing a case. **No gap or scope error was found.**

### 8.3 Shepherd–Barron Lemma 16: source and Hodge-index proof

The complete new proposition labelled kodaira:shepherd-index and its proof were read. The original printed p. 256, physical PDF p. 15 of the GDZ scan, was viewed again. The source’s preceding second-Chern-class equation is

    0 = Δ·(p^n D − Δ) + deg(Z).

After setting G = p^n D, this gives Δ·(G−Δ) ≤ 0. The source’s penultimate display instead prints G as the first factor. The manuscript corrects exactly that factor; it does not alter the lemma’s conclusion or its fixed-exponent construction.

The expanded arithmetic is correct. Put d = G² > 0 and x = G·Δ ≥ 0. The other source inequality gives d > 2x, and the corrected factor gives Δ² ≥ x. Hodge index gives Δ² ≤ x²/d. If x > 0, these imply x ≥ d, contradicting d > 2x. Hence x = 0 and Δ² = 0. Negative definiteness on the orthogonal complement of G, modulo numerical equivalence, forces Δ to be numerically trivial. Since Δ is effective, intersection with an ample divisor then gives Δ = 0.

The proof uses the positive-square version of Hodge index, so G need only be nef and big, as it is in the source. It does not silently assume that G is ample. The relevant primary PDF remains:

https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0106/LOG_0024.pdf

Its SHA-256 is 985de21cf8fc4bff00e56a9f702c8d08e7fa43008e2613ac4db2c950a3d21f44. The correction agrees with the local typo already recorded in section 17.3 of the frozen source audit. **No gap was found in the new short proof.**

### 8.4 Bibliography metadata and presentation changes

The changed verification-scope fields were read for Mukai Proposition 3.2, Zheng Corollary 4.4, the three additional Stacks tags, the paper-one theorem numbers, Shepherd–Barron Lemma 16, and the FGA erratum. They preserve the distinctions between primary versions and the boundaries of this reader’s work. The FGA erratum and the closed paper-one manuscript were not newly read by this reviewer; those updated metadata fields record the parent’s separate completed source reads. No new theorem was inferred merely from a bibliography field.

The final presentation edits were also read in place:

- A page break now precedes the first main theorem; its statement is unchanged.
- The restrictions section is titled “Restrictions and symmetric duals”; the proof text is unchanged.
- Duplicate URLs were removed from bibliography note fields. The URL fields and substantive version notes remain. The revised bibliography has 299 lines.

These changes do not alter the mathematical dependency order. This supplement checks their source form; it does not claim the parent’s separate every-page PDF review.

### 8.5 Final delta receipt

Comparison with section 7 found changes only in the two specified mathematical input files, the main file’s page break, the restrictions heading, and the bibliography. The other five manuscript-source hashes in that historical snapshot remain unchanged. The original source snapshot remains in section 7; the five superseding hashes are:


```json
[
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02.tex",
    "previous_sha256": "825f9f0ec56cdd3d94e8ea8fb3b4091c8432b677b09f5ce6f2350a965da6028b",
    "current_sha256": "f41ad2fefab3ace2917ae96b79dc347eda62bd82c511bac528c71746ffab7568",
    "bytes": 14245,
    "lines": 141
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_family.tex",
    "previous_sha256": "b31b4311a4b502a5b27004cc6569184e198d3e8ff6233683feaaa4b914477876",
    "current_sha256": "1caf13b96833fbf6aed744e7d5f2a818381dca71a41c7d19f8b6992f13f26830",
    "bytes": 11751,
    "lines": 154
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_restrictions.tex",
    "previous_sha256": "0c783b5d2117a485c10e35759cfe141c3e1e8362a6952b2bd43c8bf5c7471235",
    "current_sha256": "bffdfa70ae4688c15fd247b1709b10a83166120944aab5b01bb2de889f92c93c",
    "bytes": 7890,
    "lines": 102
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_source_corrections.tex",
    "previous_sha256": "5add523aa4ecdbef66682d8b4f2bc3707368c650bbe5870f33ffa168dff7a5b8",
    "current_sha256": "08c4289ec9d83c00a36f7ad028f28b40d9c753d67a27558bf5aef0d3168c6795",
    "bytes": 8837,
    "lines": 127
  },
  {
    "path": "/workspace/scratch/35bab0295b9e/VOL_III_C_PICARD/papers/paper_02/VOL_III_C_PICARD_02_references.bib",
    "previous_sha256": "6a107c4cba8ea5923465d37a157f68363a5b65c86b5e970a42252b362c5374a4",
    "current_sha256": "f4d2be8dbad54891438310da53a6a148cddc92be4287512781d7290914d7f8b8",
    "bytes": 13236,
    "lines": 299
  }
]
```

The new labels and references also pass the narrow inventory check:

```json
{
  "unresolved_labels": [],
  "duplicate_labels": [],
  "unresolved_citation_keys": []
}
```

**Delta conclusion:** both mathematical additions, their applications and the final presentation changes are accepted at the scope of this exposed reading. No further manuscript correction is requested. The original full-read conclusion, its source snapshot and its limitations remain preserved above.
