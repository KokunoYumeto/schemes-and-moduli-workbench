# TRACE_DET: Alpöge exports and Masullo spectral-density inputs

Recorded 2026-11-30 00:44:44 UTC, with later additions separately dated below.
Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode. The effort setting is not exposed.
This is a source-aware audit, not an independent reconstruction of either announced RH argument.

## Results and exact limits

The original Alpöge export states RH and GRH for Dirichlet L-functions, with no mathematical hypotheses in the five top-level theorem types. The small original files inspected here agree with the descriptions in the Waterloo and MIT verification reports. Those reports record completed external compilation, axiom, kernel, and statement-comparison checks. The Lean FRO and Mathlib Initiative additionally issued an explicit certification of the RH statement and proof on 21 November 2026. No Lean compilation, elaboration, kernel replay, or audit of the full transitive proof closure was performed in this task. The external formal theorem is a citable input; its verification must not be represented as this auditor's computation.

DET-09's inspected endpoint is scalar. The original definitions and displayed call sites use finite weighted character sums, one-sided power-window bounds, and a scalar meromorphic Laplace transform. Neither positivity of the character weights nor positivity of residues at real poles supplies an operator identity or a positivity theorem for the scalar function itself.

Masullo's original 20 November draft is available and was read at the exact scopes below. The boundary-jet count needs a strict inequality. Its strip-density theorem reduces to an approximate-unit assertion whose printed proof reverses inclusion of intersections of kernels. Replacing those intersections by their orthogonal complements does not by itself repair the ambient identity claim. The needed quotient-density equality remains a distinct mathematical input. This audit does not infer that the intended density conclusion is false. MAS-10 and consequences depending on that input must retain the explicit spectral-annihilator-density hypothesis.

No central inventory, crosswalk, ledger, manuscript, or future blind reconstruction was changed or opened.

## Source identity and retrieval

All downloaded external material is in `research_cache/trace_det/`, outside deliverables. Download receipts there are `initial_downloads.json`, `source_downloads.json`, `source_downloads_supplement.json`, `endpoint_bridge_download.json`, `final_primary_downloads.json`, and `det18_downloads.json`. The supplied source-record cache is `work/ledger_cache/TRACE_DET_source_records.jsonl`; it has 58 records. The present audit reads only the specified source-dependent clauses, not all 58 mathematical proofs.

The immutable original-source mirror is the `as-published` tag of `homeowmorphism/riemann-hypothesis-original`. Its annotated tag is `cbdb66f1fd0979dccf369583ff322895124e4c86` and target commit is **`40e56bab026552e089d7afcfeff08d2defb9c005`**. The mirror's README states that this tag preserves the author's initial archive. That provenance statement and Sutherland's archive comparisons were read; this auditor did not independently download and compare the complete 239 MB original archive. Per-file local SHA256 values are preserved in the receipts and accompanying source table.

The current `Deicyde/riemann-hypothesis` URL redirects to `leanprover-community/riemann-hypothesis`. Its main branch now contains the shortened development. It is not a stable citation for the original DET-09 paths. Use the pinned original commit above.

Masullo's original PDF:

- URL: <https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf>.
- Local file: `research_cache/trace_det/masullo_20261120.pdf`.
- Size: 6,756,996 bytes; 940 PDF pages.
- SHA256: `e039d3f6cf0a4b14f03c7edb85097752dd65c0a2fe543c76fe992be234f97bf5`.
- At the passages inspected, printed page numbers equal one-based physical PDF pages.
- The author's current site identifies its retained original as unchanged and awaiting revision. Vakil's updated announcement expressly declines a correctness claim. These source-status statements are distinct from the mathematical findings below.

The author's separate five-page statement, dated 22 November by its hosting page, was downloaded from the embedded Google Drive link; SHA256 `2a47dbddded601d443caa481f73fcd566fce79bc823fd56f31d2e0c89546d4ac`. Pages 1 and 4 and the references on page 5 were read; the middle pages were only partially displayed and are not counted as a complete reading. It is contextual, not a proof dependency.

## Actual primary openings

| Source | Actual reading | Outcome and limit |
|---|---|---|
| Alpöge, `https://alpo.ge/remark.pdf` | All four pages via web PDF extraction | Announcement and timeline read. Direct local download returned HTTP 403; no local original-PDF hash asserted. |
| Rubinstein, Waterloo landing page | Complete page | Original and shortened proof reports distinguished; guide documents explicitly do not prove all major analytic inputs. |
| Rubinstein, original verification report | Complete report and dated log | Reports external completed checks; five theorem types and permitted axioms inspected. |
| Rubinstein, compact verification report | Complete report and dated log | Reports 794 modules and paranoid comparator acceptance; cluster run explicitly lacked the comparator sandbox. |
| Sutherland, original MIT report | Full substantive sections, including checks, theorem definitions, provenance, and caveats | Reports sandboxed rebuild and multiple independent checkers. Download instructions read; final navigation/footer not material. No checker logs independently rerun. |
| Sutherland, shortened MIT report | Full substantive sections through source hashes; the final checking-instruction/footer tail is not counted | Reports both editions and memory-limited incomplete run separately. The lower Mathlib definition closures are not claimed formally equivalent across versions. |
| Lean FRO and Mathlib Initiative joint statement | Complete page, dated 21 November 13:55 | Primary institutional certification of the RH statement and formal proof; not our verification event. |
| Masullo original PDF | Front matter and exact text scopes: pp.416–418, 425–427, 439–447, 453–455; Corollary 9.2.2.5 statement on p.414 | Whole requested theorem/proof reduction and neighboring approximation proof read. No whole-book verification. |
| Masullo original PDF page images | All of pp.417, 426, 446, 454 visually read | Confirmed norm, intersection sign, count brackets, theorem hypotheses, and proof references against the actual pages. |
| Masullo current author home/original-post pages | Complete rendered page text | Original-version identity and provisional status established. |
| Vakil announcement, updated 22 November | Complete post text | Publication circumstances and explicit non-certification read. |

The companion literature log gives the stable source URLs; the source table gives local hashes and exact read scopes. Session-specific retrieval identifiers are not used as bibliographic locators.

## Original Lean exports and mathematical scope

All paths in this section are relative to the pinned original `src/`.

| File | Actual read scope | Relevant content |
|---|---|---|
| `Main.lean` | Full, 12 lines | Five closed theorem exports. |
| `Statements.lean` | Full, 16 lines | Four expanded predicates; imports Mathlib only. |
| `Supplements/Kernels/MainTheorems.lean` | Full, 16 lines | `allChi`, `rhOfAll`, primitive critical-line result, combined claim. |
| `Supplements/Kernels/MainTheoremsAll.lean` | Full, 2 lines | Import layer only. |
| `Development/AutomorphicArithmetic/CharacterBoxes/MainConclusion.lean` | Full, 14 lines | `everyCharacter` supplied by the arithmetic row theorem; no hypothesis left in that declaration. |
| `Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean` | Full, 18 lines | Predicate definition and `plugWin`/`plugAll` interface. |
| `Development/AutomorphicArithmetic/CharacterBoxes/RiemannHypothesisOfEveryCharacter.lean` | Lines 207–231 only, plus isolated import names | Explicit zeta specialization and reflection proof. The 206-line import preamble was not fully read. |
| `Formalism/GammaFactorNonvanishing/CritLine.lean` | Full, 32 lines | Primitive-character reflection and zeta specialization. |
| `Development/AutomorphicArithmetic/ThetaCorrespondence/ThetaPairLifts/ThirdPlaceSeries/EveryCharacterOfLiteratureOfVWin.lean` | Lines 177–207 and 810–814; other excerpts partially displayed only | Final theorem call inspected; no audit of its many upstream input constructions. |
| `Development/AutomorphicArithmetic/ThetaCorrespondence/FockModels/EveryCharacterE.lean` | Full, 88 lines | `everyE₂` calls `plugAll`; local interface read, not all imported arithmetic proofs. |
| Mathlib `NumberTheory/LSeries/RiemannZeta.lean`, revision `0df444a3` | Lines 181–193 | Actual `RiemannHypothesis` definition at 185–186. |

`EveryCharacter` ranges over every positive modulus and every complex Dirichlet character, primitive or not. It excludes zeros in `Re(s)>1/2`, with the trivial-character pole at 1 explicitly excluded. `riemannHypothesis` uses Mathlib's usual nontrivial-zero predicate, excluding negative even zeros and the conventional value assigned at the pole. This is not a theorem about all Hecke characters of arbitrary number fields or all automorphic L-functions.

The original verification report pins Lean 4.33.1 / Mathlib `0df444a3`; the shortened release uses Lean 4.35.0 / Mathlib `56a00585`. Sutherland reports identical top-level predicates and identical named top-level analytic definitions across the two exports, but explicitly does not claim formal equivalence of their entire changed lower-level definition closures. Use the original source for original endpoint claims.

## DET-09: scalar endpoint comparison

The following units were read in full: `Formalism/StatementOC.lean` (73 lines); `CharacterBoxes/ZeroFreeAllOfTopG.lean` (38); `PrimitiveCosets/CoreGm.lean` (74); `PrimitiveCosets/Imports.lean` (19); `TotientGaloisClasses/TopWin.lean` (140); `TotientGaloisClasses/Window.lean` (50); `DedekindLFunctions/CharFamily.lean` (49); `LandauZeroFreeCriterion.lean` (66); `LandauTheorems/ZeroFreeOfRpowWindow.lean` (18); and `LandauTheorems/lemmaL.lean` (26).

Additional exact read ranges are `TotientGaloisClasses/Analytic.lean:1–58`, `ExplicitFormulaErrorOfHostConditions.lean:1–60`, and `LandauTheorems/poleData.lean:1–40,120–150,240–270,330–404`. A large combined tool display was truncated; the missing residue range was subsequently reopened separately. No full reading of `poleData.lean` or of the imported Landau window theorem is claimed.

The local comparisons agree with DET-09:

1. `StatementOC.lean:11–13` defines the smoothed real von Mangoldt function with the exact linear correction in DET-09.
2. `Analytic.lean:18–24` distinguishes the trivial-character correction from the nontrivial logarithmic-derivative correction.
3. `ExplicitFormulaErrorOfHostConditions.lean:32–38` defines the finite nontrivial retained set, its positive weights, and the real weighted scalar function.
4. `CoreGm.lean:12–15` has a one-sided real upper bound, under its explicit arithmetic hypotheses. `TopWin.lean:23–32,68–93` supplies the small-exponent/window interface. The local small-epsilon argument was inspected.
5. `Imports.lean:8–19` passes that family to `zeroFree_of_rpow_window`; `lemmaL.lean:13–22` uses the scalar `PoleData` and Landau-window theorem.
6. `LandauZeroFreeCriterion.lean:15–23` gives a scalar complex Laplace transform and local pole expansions. The data are not an operator trace.

At a pole rho, the inspected residue calculation (`poleData.lean:336–383`) is

\[
 S_\rho=\sum_i\frac{a_i}{2}(m_i+m_i'),\qquad
 c_\rho=\frac{S_\rho}{\rho(1-\rho)}.
\]

All weights are strictly positive and multiplicities are nonnegative. Pole membership supplies at least one nonzero multiplicity, so the finite numerator is strictly positive. The exclusions rho=0,1 make the residue nonzero. Real poles in (0,1) have positive real residue. There is no real-order positivity assertion for a general nonreal residue. This finite algebraic deduction was checked here; the complete analytic construction of the meromorphic continuation was not re-proved.

The audit establishes exact source statements and local endpoint interfaces, not an exhaustive traversal of every upstream call from the exported theorem. In particular, no absence theorem about all possible operator constructions in the 17-million-line source follows from it.

## DET-18: retained characters, inverse symmetry, and conversion

The five requested additional files were downloaded at the same original commit and read completely: `TotientGaloisClasses/PrimePairSizeCondition.lean` (132 lines), `PrimitiveCosets/LevelFamily.lean` (52), and `LandauTheorems/mellinGchiOfNeOne.lean` (146), `mellinGchiModOne.lean` (203), `GchiConj.lean` (55).

`PChar` includes a positive modulus and a primitive character. `KSet` has a finite retained set containing the unit and closed under inverse; its distinguished optional character, when present, is retained, odd, and real (`PrimePairSizeCondition:7–24,39–45`). The distinguished real character is self-inverse: inverse equals complex conjugation pointwise, including value zero on nonunits, and its values are real. Involution then shows that a nondistinguished inverse pair cannot acquire the distinguished weight on just one side. Thus the weight assignment in `ExplicitFormulaErrorOfHostConditions:36` is invariant under inverse.

`LevelFamily:9–25` sets the unit weight to 1, proves all weights positive, and proves that a primitive trivial character necessarily has modulus one. `LevelFamily:27–52` identifies the sum exactly and constructs a `CharFamily` with the same scalar function and the same zero-free predicate. The general `CharFamily` structure requires positivity and admissibility, but not primitive characters or inverse closure. Those are additional facts of the level-derived family and must not be silently attributed to every `CharFamily`.

`GchiConj:38–50` gives the complex-conjugation identity for inverse characters. The two Mellin formulas hold for `Re(s)>1`, not merely the smaller half-plane used in `PoleData`. The exact final statements are `mellinGchiOfNeOne:116–119` and `mellinGchiModOne:115–118`. The latter retains the zeta pole and Euler-constant correction. No normalization mismatch was found in these five units. Their imported analytic-number-theory and integration results were not recursively rechecked.

## Masullo: boundary norm, corrected count, and scope

The norm formula (9.2.2.34), p.417, is not refuted. It is the input that exposes the incorrect endpoint in the later boundary counts. The reciprocal-weight dual norm is (9.2.2.40)–(9.2.2.41), on the same page. The affected cap appears in Corollary 9.2.2.5, p.414, Theorem 10.2.2.1 equation (10.2.2.5), p.446, and Theorem 10.3.2.1 equation (10.3.2.4), p.454.

Here is the complete local calculation. In logarithmic coordinate u, on a fixed compact-character sector with compact Haar factor of mass one, write

\[
 H=L^2(\mathbb R,w(u)du),\qquad
 w(u)=e^{2\alpha|u|}(1+u^2)^{s/2}.
\]

The jet with real exponent b, imaginary exponent t, and order m is represented in the bilinear integral pairing by `exp((b+it)u)u^m`. Its squared dual norm is

\[
 \int_{\mathbb R}e^{2bu-2\alpha|u|}|u|^{2m}(1+u^2)^{-s/2}\,du.
\]

If |b|<alpha, exponential decay on both tails makes every finite-order jet continuous. If b=alpha (respectively b=-alpha), the positive (respectively negative) tail has power order `|u|^(2m-s)`. Hence boundary membership is equivalent to the strict inequality

\[
 2m<s-1.
\]

For alpha=0 the same power test applies on both tails. Outside the strip there is exponential divergence on one tail. There is no local singularity at zero for an integer m>=0.

For multiplicity N the correct number of admissible boundary derivatives is therefore

\[
 \min\{N,\max(0,\lceil(s-1)/2\rceil)\}.
\]

For s>=0 the maximum with zero is redundant but harmless. The printed floor of `(s-1)/2+1` is one too large at odd integer s. At s=3,m=1 the offending tail integral is

\[
 \int_1^R\frac{u^2}{(1+u^2)^{3/2}}du
 =\operatorname{arsinh}R-\frac R{\sqrt{1+R^2}}
  -\operatorname{arsinh}1+\frac1{\sqrt2},
\]

which diverges logarithmically. This is a proof of the functional endpoint failure. It does not assume the existence of a multiple zeta zero. A claim that this particular m=1 spectral mode occurs would need an actual multiplicity input. The universal functional cap is already incorrect without such an input.

Boundedness is an exact criterion, not just a failed Cauchy–Schwarz estimate. If the displayed dual norm diverges, truncate the conjugate jet divided by w to an expanding finite interval and normalize it in H. The corresponding functional values are the square roots of the diverging truncated integrals. Smooth compactly supported approximation gives the same unboundedness on the dense test space.

MAS-10 uses center 1/2, width 1/2, and only nontrivial zeta zeros, which are strictly interior by its separate classical hypotheses. Thus this boundary correction does not remove or refute MAS-10's interior spectral-density assumption.

## Masullo: the projection error and why complements do not finish the repair

Theorem 9.3.2.6, p.426, defines a subspace by intersecting kernels of the jets with ordinate bounded by T. Whenever the listed jets are continuous, increasing T adds constraints. Thus the subspaces decrease. The printed proof says they increase and concludes that their orthogonal projectors converge to the identity. Both the definition and the reversed inclusion were confirmed on the original page image.

Let H be the relevant Hilbert space and let `W_T` be those intersections. Their orthogonal complements `V_T=W_T^perp` increase and are the spans of the Riesz representatives of the retained jets. Put `V=closure(union V_T)`. The projections onto `V_T` converge strongly to the projection onto V: on V approximate a vector by a vector in one `V_T`, use the contraction property of projections, and note that every projection vanishes on `V^perp`. Therefore their limit is the identity on H if and only if the jets are total in H. Merely complementing the subspaces does not prove totality.

There is an explicit counterexample to both versions of the ambient identity assertion within the surrounding single-character setup. Take G=R_{>0}, u=log t, I=[-1,1], any s>=0, trivial compact character, and

\[
 \phi(t)=u e^{-u^2/4}.
\]

This is in the exponentially decaying Schwartz test space. Its Mellin transform is

\[
 \int_{\mathbb R}u e^{-u^2/4}e^{zu}du
 =4\sqrt\pi\,z e^{z^2},
\]

so its only zero is the simple zero at zero, strictly inside the strip. The associated functional `ell(f)=integral f(u)du` is nonzero and continuous on H, because the reciprocal weight is integrable. For every T>0, the printed `W_T` is the same proper closed hyperplane `ker ell`. Its projector is never the identity. The complemented `V_T` is the same one-dimensional space for all T, so its projector is also never the identity on the infinite-dimensional H. This example does not require RH or any unknown zero multiplicity.

For the intended quotient H/J, with J the closed geometric or convolution subspace, the requisite additional assertion is

\[
 J=\bigcap_{\text{all admissible jets }\ell}\ker\ell.
\]

When the jets annihilate J, this equality is equivalent to the norm density of their Riesz representatives in `J^perp`, hence to the complemented projections tending to identity on the quotient. Correcting inclusion and complements provides a valid conditional Hilbert-space argument, but establishing this equality is a weighted spectral-synthesis/approximation problem. Density for a finer Schwartz topology is not automatically density for the dual of the coarser Hilbert completion.

Theorem 10.2.2.1, p.446, has only a short proof referring to the complete proof of Theorem 10.2.1.1 (pp.441–443), with 9.3.2.6 substituted for 9.3.2.1. Those displayed arguments were read at that scope. This audit identifies a missing step in the written strip-density proof, not a disproof of the intended corrected strip-density assertion. No attempt to supply a global spectral-synthesis theorem is claimed.

Theorem 10.3.2.1, pp.453–455, separately asserts trace-class continuity and trace formulas. Its complete displayed theorem and proof were read, but its reliance on the preceding spectral-basis and a-line nuclearity arguments was not fully discharged. It remains a distinct conditional input where used, for example MAS-08. MAS-10 explicitly avoids relying on that nuclearity theorem.

## Recommended dependency decisions

| Entry or use | Present source status | Reusable formulation |
|---|---|---|
| `E:alpoge-2026:everyCharacter` | Exact original declaration and predicate opened; external formal checks reported | Cite Alpöge's pinned original source, with current verification reports separately attributed. Restrict scope to Dirichlet L-functions. |
| `E:alpoge-2026:riemannHypothesis` | Exact export and Mathlib definition opened; institutional certification read | Known external formal RH input; no claim of our own kernel verification. |
| `E:TRACE_DET:DET-09` | Exact scalar definitions and local endpoint interfaces compared | A bounded source description; not a proof audit of the entire RH development or an operator-identification theorem. |
| DET-18 level-derived weights | Complete requested local source units opened | Primitive, finite, positive, inverse-symmetric weights with unit weight 1; general CharFamily has weaker structural requirements. |
| `E:masullo-draft:eq-9.2.2.34` | Norm and subsequent endpoint cap distinguished | Keep the norm formula; correct the boundary count at its actual later locators. Avoid saying equation (9.2.2.34) itself is false. |
| `E:masullo-draft:thm-10.2.2.1` | Exact statement, proof reduction, and faulty approximation input opened | Full spectral-annihilator density remains an explicit hypothesis for the intended interior specialization. |
| MAS-10–12 insofar as they use density | No new unconditional settlement | Preserve the precise density hypothesis independently of whether RH is available externally. |
| MAS-08's trace-norm continuity input | Exact asserted theorem opened, dependencies not discharged | State the additional nuclearity/continuity assumption explicitly. |


## Sealed source-audit boundary

This audit and its companion literature log, bibliography recommendations, source-read table, and check-event table were sealed at 2026-11-30 00:55:41 UTC. The source table has 44 entries, including 28 original Lean files with explicit full or partial scopes. All 38 available download-receipt hashes were recomputed and matched. Fourteen events distinguish primary reading, external verification-report review, original local mathematical checks, dependency gates, and file integrity. Their timestamps record actual completion bounds; no per-file start times have been invented.

The source caches remain outside deliverables. The seal manifest hashes the five deliverable files without hashing itself. No primary source content has been copied into deliverables, no central tables have been modified, and no blind-worker record has been opened. Subsequent manuscript readings should be recorded separately and should not be retroactively counted as additional original-source verification.
