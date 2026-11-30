# Paper XVI source retrieval and literature log

## Scope and provenance

This was a bounded primary-source audit, not a general literature survey. The parent owns the finite Fourier and positive-kernel literature. All original source files were pinned to commit `40e56bab026552e089d7afcfeff08d2defb9c005`; the shortened current development was not substituted.

Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed. First recorded clock: 2026-11-30 01:48:45 UTC. Bounded source reading complete by 01:59:17 UTC. The seal records the later recording time. No local Lean execution.

## Actual retrieval and discovery

1. Read all nine selected TRACE bodies, at extraction indices 25–29, 31–33, 41. An earlier oversized output was truncated and was not counted; the bodies were then read in complete bounded chunks.
2. Tried the exact raw `MatrixOfBesselTwoSidedAction.lean` URL through web opening. The tool returned a disabled-fetch error. This was not counted as source access.
3. Direct immutable raw downloads succeeded for all 25 initially requested files. Followed a bounded set of explicit imports to the parameter definitions, Bessel proofs and quantum determinant definitions.
4. The guessed `Formalism/RealPlaceAnalysis/FinalE.lean` URL returned HTTP 404. A directory-level GitHub API listing pinned to the same commit showed the actual layout. The `RealPlaceTaylor` subtree listing was complete, with 35 entries, and located `QuantumDetHighestWeightHolds.lean`. Its entire 108 lines were read.
5. No full-repository traversal, current shortened branch, unbounded recursive search, or proof-checker run was used. There are 45 cached source files. The exact table marks three files as substantively unread and two as discovery only; some complete-read entries are import-only files and are labelled accordingly.
6. All successful cache hashes were rechecked against download receipts. Raw source and API replies remain in research_cache. Only hashes, URLs, scopes and original analysis enter deliverables.

## Exact reusable citation locators

Use `Alpoge2026OriginalLean`, the existing descriptive title and immutable commit. The earlier opened author announcement reports Claude assistance; no more specific model version is inferred. The reference key is intentionally shared with Paper XV, so root can merge it without treating this as a different work.

| Claim | Exact locator relative to original src |
|---|---|
| Signed scalar identity/nonnegativity | `Formalism/FormalDegreeBessel/StatementG.lean`165–172; `FinalG.lean`21–22. |
| Existing balanced-inertia proof | `Formalism/FormalDegreeBessel/FormalDegreeRatio/GNonneg.lean`302–397, especially316–374 and375–397. |
| Ordered quantum determinant | `Formalism/RealPlaceAnalysis/StatementE.lean`9–18. |
| Actual highest-weight theorem | `Formalism/RealPlaceAnalysis/RealPlaceTaylor/QuantumDetHighestWeightHolds.lean`68–106. |
| Highest-weight/commutator assumptions | Same top-level directory, `StatementB.lean`16–18 and `StatementA.lean`10–12. |
| Strict interlacing predicate | `Formalism/SharpRestriction/CuspSpanNormBounds/RelevantZeroGramTerms.lean`256–259. |
| Rank-one factorization | `Development/AbelianVarietyTheory/Definitions/Jets/SumIoPrAlt.lean`135–139. |
| Common finite family | Same definitions directory, `SideFam.lean`36–45. |
| Conditional family existence | `CompanionTheory/AutomorphicTheory/PieriRules/ThetaBesselIsometries/ExistsFamilyFunctionalsStatement.lean`17–18; implementation21–50. |
| Integrated normalization | Same directory, `FamilySetupBesselGrowthStatement.lean`16–17; implementation22–86. |
| Std/Decay/Side/IsEll | `Development/AbelianVarietyTheory/Definitions/SemilocalFrames/MatrixOfBesselTwoSidedAction.lean`15,40–62,106–121. |
| Formal degree | `Development/AbelianVarietyTheory/Proofs/FlagMeasures/BesselFormalDegreeEqOfSchurOrthogonality.lean`7–29. |
| Quotient mixed norm | Same proof directory, `NormIdentityBesselCoefficientQuotientStatement.lean`7–8; implementation19–100. |
| Actual convolution projector | Same proof directory, `BesselModelProjectorOnLineStatement.lean`7–8; implementation71–137. |
| Quotient integrability | Same proof directory, `WeilFormulaBesselUnitaryIntegrableStatement.lean`7–8; complete implementation. |
| Bessel functional kernel | Same proof directory, `BesselFunctionalStandardSide.lean`57–82. |
| Normalized map existence | Same proof directory, `ExistsBesselMapRankOneFactorisationTranslateSpanStatement.lean`7–8; implementation103–154. |

The companion TSV supplies every full path, URL, SHA and exact read range. In final prose, separate the path and line locator typographically so adjacent numbers cannot be mistaken for part of a filename.

## Known-input versus conditional status

The original `gNonneg_of` proof already contains balanced inertia. The highest-weight determinant evaluation, quotient norm formula, conditional map existence and projector formula have exact existing source theorems. Cite those inputs; restrict any new printed proof to additional deductions.

The family existence theorem retains `HypsG`, the complete parameter/place data, `Num` and `IsFamG`; integrated normalization retains `SetupG`, and equality requires `NzOn`. The Bessel projector retains `Std`, `Side`, quotient measure and `IsEll`; producing the latter needs the additional smoothness, multiplicity-one and nonvanishing assumptions. Their full imported analytic proof closure was not independently reconstructed here. A conditional theorem must not be promoted to a theorem about arbitrary unitary representations.

These source statements do not by themselves provide compatible varying targets, a trace bound for unspecified weights, an independent Xi spectral identification, or a historical identification of Grothendieck's determinant family. This is an exact statement-scope conclusion, not a global absence or novelty claim.

The earlier sealed `VOL_III_D_SCHEMES_TRACE_DET_LITERATURE_LOG.md` contains the opened primary author/institutional verification reports. Their compilation and kernel checks remain attributed to those reports; none was rerun in this audit.
