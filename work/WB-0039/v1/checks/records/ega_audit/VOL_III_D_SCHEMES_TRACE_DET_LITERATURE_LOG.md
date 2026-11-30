# TRACE_DET primary literature and source-locator log

Recorded on 30 November 2026. Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting unavailable. This log distinguishes reading primary reports from performing the reported verification. Exact local file hashes and read ranges are in `VOL_III_D_SCHEMES_TRACE_DET_SOURCE_READS.tsv`. The full mathematical findings are in `VOL_III_D_SCHEMES_TRACE_DET_PRIMARY_SOURCE_AUDIT.md`.

## Original Alpöge development

### Author announcement

- Primary URL: <https://alpo.ge/remark.pdf>.
- Actual opening: all four pages through web PDF extraction. A separate local download returned HTTP 403; no local PDF hash is claimed.
- Scope: the author's announcement, mathematical claim, Lean archive description, use of Claude, and dated development narrative. The file has no independently established formal publication title; a descriptive bracketed bibliographic title is appropriate.
- Recommended credit: Levent Alpöge, original release of 20 November 2026, with the role of Claude attributed as the author describes it. Do not turn the announcement into an independently reviewed journal article.

### Original immutable source

- Repository: <https://github.com/homeowmorphism/riemann-hypothesis-original>.
- Immutable commit: `40e56bab026552e089d7afcfeff08d2defb9c005`.
- Annotated `as-published` tag: `cbdb66f1fd0979dccf369583ff322895124e4c86`.
- Original source prefix: <https://github.com/homeowmorphism/riemann-hypothesis-original/tree/40e56bab026552e089d7afcfeff08d2defb9c005/src>.
- Actual reading: the mirror's relevant provenance README and the exact 28 cached Lean files at the full or partial scopes in the source table. The whole 175,187-file archive was not independently compared or compiled here.
- Export locators: `Main.lean`, `Statements.lean`, `Supplements/Kernels/MainTheorems.lean`; for the explicit predicate, `Development/AutomorphicArithmetic/CharacterBoxes/EveryCharacter.lean`.
- Scope decision: RH and GRH for all complex Dirichlet characters of positive integral modulus. Do not describe this as a theorem covering all Hecke characters or all automorphic L-functions.
- Provenance caveat: the repository's statement that `as-published` preserves the original archive was opened. The full original-archive comparison remains an external reported check, not our own computation.

### Waterloo reports

- Landing page: <https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/>; complete page read.
- Original verification: Michael Rubinstein, *An independent check of the Lean proof of RH and GRH*, <https://mrubinst.github.io/grh-lean-verification/>; complete report and log read.
- Compact verification: Michael Rubinstein, *An independent check of the short Lean proof of RH and GRH*, <https://mrubinst.github.io/grh-lean-compact-check/>; complete report and log read.
- Exact reported versions: original Lean 4.33.1 / Mathlib `0df444a3`; shortened Lean 4.35.0 / Mathlib `56a00585`. The original report describes 175,187 source files; the compact report describes 794 modules.
- Scope decision: report compilation, axiom audit, kernel replay, independent checker acceptance, and comparator results as Rubinstein's recorded checks. This audit did none of those computations. The compact report explicitly distinguishes its cluster's unsandboxed comparator invocation from sandboxed operation elsewhere.
- Guide caveat: the landing page states remaining unproved inputs in the human-readable guides. A guide is not the certified formal export or a full independently read proof.

### MIT reports

- Andrew V. Sutherland, *Verification files for the Lean proof of the Riemann Hypothesis*, <https://math.mit.edu/~drew/grh/>. All substantive sections through the source/provenance discussion were read; final navigation/footer is not counted.
- Andrew V. Sutherland, *Verification files for the shorter Lean proof of RH and of GRH for Dirichlet L-functions*, <https://math.mit.edu/~drew/shortgrh/>. All substantive sections through source hashes were read; final checking-instruction/footer tail is not counted.
- The original report was updated 27 November 2026 and records sandboxed rebuilds and several independently implemented checker runs. The short report distinguishes accepted runs from a memory-limited unfinished run. An unfinished run is not a rejection of the proof.
- Precise comparison limit: original and shortened top-level predicates and selected analytic definitions match as reported, but the changed lower-level Mathlib definition closures were not proved formally equivalent by the report. Cite the original pinned sources for original endpoint paths.
- External archive SHA256 reported by Waterloo/MIT: `9631b4f020199e580ba86178cb56c6e9b09f690c2369a80dc4334aa93f49c7fc`. This is not a hash independently recomputed from the complete archive in this task.

### Joint Lean FRO / Mathlib statement

- Corporate author: Lean FRO and Mathlib Initiative.
- Exact title: *Lean verification of the Riemann Hypothesis*.
- Date displayed: 21 November 2026, 13:55.
- URL: <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>.
- Actual opening: complete page, including its statement-validation and proof-checking criteria.
- Use: a primary institutional certification of the RH statement and proof, separately attributed. It supports treating the formal RH theorem as a known external input; it is not a record of a verification performed by this manuscript team.

## Exact scalar endpoint and weighted-family locators

All paths below refer to the original immutable commit. The full source table distinguishes complete file readings from bounded excerpts.

| Use | Exact source units | Scope decision |
|---|---|---|
| Scalar smoothed arithmetic functions | `Formalism/StatementOC.lean:11–13`; `TotientGaloisClasses/Analytic.lean:18–24` | Exact linear/logarithmic corrections; no operator identity. |
| Retained family and weights | `PrimePairSizeCondition.lean:7–24,39–45`; `ExplicitFormulaErrorOfHostConditions.lean:32–38` | Primitive finite inverse-closed retained set; optional exceptional real character is self-inverse. |
| Passage to `CharFamily` | `PrimitiveCosets/LevelFamily.lean:9–52`; `DedekindLFunctions/CharFamily.lean:24–32` | Unit weight 1, positivity, exact scalar-function and zero-free-predicate correspondence. General `CharFamily` does not require inverse closure. |
| Conjugation | `LandauTheorems/GchiConj.lean:38–50` | Complex conjugation equals the inverse-character function. |
| Mellin formulas | `mellinGchiOfNeOne.lean:116–119`; `mellinGchiModOne.lean:115–118` | Both formulas are stated for Re(s)>1, with the trivial-character correction retained. |
| Scalar power window | `CoreGm.lean:12–15`; `TopWin.lean:23–32,68–93`; `Window.lean:7–8,30–33` | One-sided upper bounds and arbitrarily distant windows. |
| Landau endpoint | `Imports.lean:8–19`; `ZeroFreeOfRpowWindow.lean:11–14`; `lemmaL.lean:13–22` | Scalar pole-data argument, not a trace reconstruction. |
| Residue data | `LandauZeroFreeCriterion.lean:15–23`; `poleData.lean:336–383` | Positive numerator gives a nonzero complex residue; real positivity is confined to real poles in (0,1). |

The audit does not trace every call from the final exported theorem through all upstream arithmetic constructions. The local conclusions are exact source comparisons, not a global proof audit or an absence claim about all 17 million lines.

## Masullo original draft and status

### Original text and current author pages

- Alessandro Maria Masullo, *The Music of the Primes*, original draft posted 20 November 2026, 940 pages.
- Original PDF: <https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf>.
- SHA256: `e039d3f6cf0a4b14f03c7edb85097752dd65c0a2fe543c76fe992be234f97bf5`.
- Current author home: <https://sites.google.com/view/tmotp/home>; original-version page: <https://sites.google.com/view/tmotp/original-post>; statements page: <https://sites.google.com/view/tmotp/statements>. Complete page texts were read. The original-version page identifies the unchanged original; no later repaired complete proof was retrieved or certified here.
- Author's separate statement: embedded PDF <https://drive.google.com/uc?export=download&id=1IeXAs1jGyr5xx5i4RcrNAYj_Lr0jlFi->; pages 1 and 4 plus references on p.5 read. Do not claim a complete reading of its middle pages.
- Ravi Vakil, *Hurried announcement: Alessandro Masullo GRH*, posted 20 November and updated 22 November 2026: <https://math216.wordpress.com/2026/11/20/hurried-announcement-alessandro-masullo-grh/>. Complete post read. It reports revision and explicitly declines to certify the proposed proof.

### Exact mathematical locators actually opened

| Locator | Actual opening | Finding |
|---|---|---|
| Corollary 9.2.2.5, p.414 | Statement and its proof-reference context | Later endpoint count is too large at odd integral Sobolev indices. |
| Equations (9.2.2.34), (9.2.2.40)–(9.2.2.41), p.417 | Complete surrounding pp.416–418; p.417 image | Weighted norm is retained; the strict boundary criterion follows directly from it. |
| Lemma 9.3.2.5 and Theorem 9.3.2.6, pp.425–426 | Complete displayed statements/proofs in pp.425–427; p.426 image | Intersections of jet kernels decrease, contrary to the proof's displayed direction. Complements alone do not give ambient totality. |
| Theorem 10.2.1.1, pp.440–443 | Complete statement and printed proof, within pp.439–447 | Read as the cited proof pattern; earlier analytic dependencies not all discharged. |
| Theorem 10.2.2.1, p.446; quotient setup p.445 | Complete statement and proof; p.446 image | Proof substitutes 9.3.2.6 into the earlier proof pattern. Full spectral-annihilator density remains a hypothesis. |
| Theorem 10.3.2.1, pp.453–455, especially (10.3.2.4), p.454 | Complete displayed statement/proof; p.454 image | Same endpoint count issue; trace-norm/nuclearity input remains a separate undischarged dependency. |

The local original proofs in the accompanying audit establish: the corrected strict boundary count; unboundedness at the excluded endpoint; the correct strong limit of the complemented projections; and the Gaussian-derivative counterexample to the ambient identity assertion. They do not disprove a correctly formulated quotient spectral-synthesis theorem or Theorem 10.2.2.1 after all needed repairs.

## Discovery-only material and search limits

The Masullo atlas at <https://rlankenau.github.io/rh/masullo/> and search results from secondary discussion were used to locate original pages. They are not proof dependencies. Search results about independent gap catalogues were not upgraded to full readings or verification events. The exact original PDF, author pages, and primary institutional Lean reports replace those discovery snippets as citations.

No new ECCC, Hexagon, or journal claim is inferred from a negative search result here. The parent task separately owns the classical xi-function and spectral references used for Paper XV; this audit deliberately does not duplicate those source-opening events.

## Recommended publication language

For the formal arithmetic theorem, cite the original source and attribute the independent verification reports and institutional certification explicitly; disclose that the present work did not rerun Lean. For DET-09, describe the inspected scalar endpoint with the pinned paths. For Masullo-dependent Hilbert-space constructions, retain the full spectral-annihilator-density hypothesis and any separate trace-norm continuity hypothesis. State the boundary correction at the later cap formulas, rather than calling the original weighted norm formula false.
