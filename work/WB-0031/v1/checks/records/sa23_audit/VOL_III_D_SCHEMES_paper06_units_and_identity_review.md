# Paper VI: standalone units and exact identity review

Date: 29 November 2026. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime; worker `/root/sa23_audit`.

Final manuscript: `paper/VOL_III_D_SCHEMES_06_power_series.tex`, SHA-256 `b9b9219ee40244a01c82cd721e3936f485412301a4e8dbe16713b09aa025c05f`. The parent passed the publication gate at 18:23:55 UTC. Final PDF SHA-256: `c28adf153e0f66e2d4000e725be3bdcafbc55e9c831fe6181b601e6470f80825`.

## Actual readings and limits

This worker read the complete attached `root_A12.tex`, including A01–A09, every proof, the A05 interpretation remark, and the cited-source qualifications. The complete transcriptions of cote22 scans020 and022–025, the full indexed scan022, and the qualified sweep3 note SA23-19/H0D7 were read. The relevant full dossier statements, hypotheses, source-versus-reconstruction fields, questions, and historical relations were compared. The current original archive images were visually inspected by the parent and ega_audit; this record does not claim another image reading by this worker. In particular the uncertain sign on scan023 remains uncertain.

The current manuscript was read for coverage, with a further targeted reading of the final A09 variable-only p-basis clause. This worker subsequently read every generated standalone statement and proof in full. The extraction changes then received targeted checks: explicit field hypotheses were restored where the paper used local context; the relative-lifting corollary names its coefficient map rather than leaving an undefined `phi`; the completion example defines its direct sum and completion; the perfect-base alternative expressly has characteristic p; published dependencies have exact citations inside the extracted units. These are context restoration and citation changes, not changes to the mathematical scope of the accepted paper.

The two complete expert/newcomer manuscript passes are ega_audit's events, with targeted final confirmation at the final hash. All ten final-page inspections are the parent's event. The two statement-only independent reconstructions are the separate `/root/power_series_blind` worker's events. This worker did not see that packet until its preservation and the parent's publication gate; the packet was opened afterward only to inspect the exposure record, exact supplied statements, initial proof excerpt, and event table for integration. No independent reconstruction is claimed for the source-exposed readings in this report.

## Per-unit mathematical checks

| Unit | Checked point |
|---|---|
| Algebra retract | Precompose with the retraction and postcompose the lift with the inclusion. Every square-zero test remains an R-algebra test. |
| Principal-adic separation | A split embedding in a possibly infinite free module detects every coordinate; no finite-generation assumption is introduced. |
| Coefficient-map injection and splitting | Coordinate derivations extend coefficientwise to the power-series ring. They detect injectivity, assemble into a direct-sum-valued map exactly in finite dimension, and the infinite case gives a finite-support contradiction after recursively avoiding previous supports. |
| Relative lifting obstruction | The twisted coefficient map into the split square-zero algebra is a ring map; its restriction to k is the ordinary one. A K-section is exactly a derivation extending the coefficient universal derivation and would split the coefficient map. |
| Completed-vector example | The finite partial sums are Cauchy in every quotient, and the compatible coordinate sequence has infinite support. The direct-sum map into its completion is injective because the ring is t-adically separated. |
| Infinite coefficient nonprojectivity | A split free embedding remains injective after reduction modulo the maximal ideal. Infinite coefficient directions yield infinitely many distinct coordinates whose leading coefficients are units. This argument is distinct from nonsplitting. |
| Exponential transcendence | Minimal-polynomial differentiation gives a nonzero rational function satisfying a'=da for positive integer d in characteristic zero, contradicted by polynomial degrees. |
| Characteristic-zero obstruction | Finite Taylor remainders show infinite divisibility. Algebraic independence and extension of derivations across a separable algebraic field extension detect a nonzero differential. The projective separation lemma then applies. |
| Frobenius coefficient obstruction | Both inclusions in the finite-coefficient compositum formula hold; infinitely many independent coefficients prevent membership. The field p-basis kernel formula detects nonzero df, while finite truncations give divisibility by all powers. |
| Coefficient-field adjustment | The difference of coefficient maps is a derivation into the square-zero kernel with the induced A-action. Composing with the left inverse extends it, and adding the derivation has the correct sign and gives a K-algebra lift. |
| Relative Tanimoto criterion | Necessity uses a coefficient retract, finite differential dimension, finite coefficient splitting, and lift adjustment before applying the known same-field theorem. Sufficiency uses composition. The finite Frobenius expansion proves both relative Frobenius injectivity and the asserted ordinary differential basis. |
| Imperfect-base boundary | Infinite absolute degree and empty relative basis coexist. The nonzero differential survives the multivariable retract and is killed by every coordinate partial, so the variables cannot form a relative p-basis. The perfect-base iff retains both positive and negative cases. |
| Inseparable free-differential example | The two absolute p-basis elements give free ordinary differentials even though the coefficient-field retract is inseparable. This does not reverse the necessary projectivity condition for formal smoothness. |
| Zero-variable boundary | Exactly Cohen's known field criterion plus freeness of a vector space. Characteristic zero is a special case; no finite absolute p-degree restriction remains when n=0. |

These are targeted proof checks after source exposure. They are not numerical computations, formal verification, human review, or independent-model review. Their exact unit hashes and individual event scopes are in `VOL_III_D_SCHEMES_paper06_unit_checks.tsv`.

## Identity decisions

The identity map preserves 32 existing identities, with 13 explicit exclusions and two separately qualified note occurrences. The six old A02, A03, A04, A06, A07, A09 statements have exact complete mathematical counterparts. The completion construction SA23-141 also has the same statement in its explicitly read power-series context. These seven are the only whole-same candidates.

A01 has two clauses: known differential projectivity and the algebra-retract lemma. It is covered across a citation and a unit, not merged with either one. A05 has a positive-dimensional interpretation and a zero-variable boundary, covered across two units. A08 has the exact same classification clause; the new theorem additionally makes existence of the extending absolute p-basis explicit, whereas the old displayed basis conclusion was conditional on such an extension. The record conservatively uses a strengthening rather than whole equality.

The coefficient-map proposition strengthens C-SA23-ega-023 and the nonsplitting clause of SA23-140 by adding injectivity and the finite-dimensional converse. The relative-to-k lifting statement is independently realized by a square-zero extension. A06 nonprojectivity is not used as a formal implication proving nonsplitting. The old Q[[t]] example SA23-142 remains a proper instance of the arbitrary-coefficient characteristic-zero theorem and retains its distinct older fibre-rank proof.

The broad adic/discrete question, the four-question omnibus, universal regularity, localization, and regular/flat-locus openness are not marked wholly solved. The perfect-base and inserted imperfect-base readings of scan022 remain distinct; canceled text stays canceled. The finite-support selection problem has its mathematical gate closed, while its uncertain transcription superscript remains a documentary limitation.

Bare `SA23-19` in the sweep3 note and its check targets has no corresponding canonical `E:RESEARCH_SA23:SA23-19` in the attached ledger. `E:DOSSIER_EGA_SGA:SA23-19` and its root019 claim variants concern induction from C3 to S3 on cote2. They are explicitly excluded; no cross-run identity is invented from the bare local string.

## Exact Stacks and literature scope

Eight attached Stacks units were read completely: Definition00TI and results031H,031J,031K,0321,0322,07P2,05CF. For031H the source explicitly omits the proof with a diagram hint; that omission is preserved in the reading scope. Their full statements, locators, and precise relationships appear in `VOL_III_D_SCHEMES_paper06_Stacks_comparisons.tsv`.

No full P6 statement is asserted to equal or specialize one of these eight source statements. In particular, the inherited whole A01 placement at031J and A02 placement at05CF overstate their literal conclusion maps: the source supplies a proper clause or a proof input. The new placement decisions retain dependencies and use `none` for the unmatched whole statements. Tags00TH and031U are valid section locators, refined to exact numbered results rather than branded erroneous or obsolete.

Two actual source errors were found and checked against both the attached source and the current official pages: Tag031J's proof tensors the naive cotangent complex over R where the displayed base change must be over P; Tag07P2's proof has z^p-x where x is explicitly outside L and x^p is in L, so the quotient must use z^p-x^p. Their exact local lines, current-source receipts, and corrections are in the two existing `STACKS_ERRATA.tsv` rows. Neither error changes the stated theorem. No external comment was posted.

This worker read Tanimoto's definition and the relevant Theorem2.1 context, and the complete Theorem3.2 statement and proof in the original-PDF text. Original p170 was additionally visually opened, confirming n>=1. Theorem3.2 treats arbitrary Noetherian coefficient rings; P6's relative formulation is a credited deduction, not an uncredited new same-ring classification. No claim is made here to have rechecked every dependency of Tanimoto's proof, including his earlier paper [16]. The parent/ega records own the current full EGA21.2.5/21.2.7 openings and Datta–Olander arXiv-v3 source/PDF checks. Their exact version numbers are Lemma3.31, Remark3.32, and Example4.11; publisher numbering is not substituted for v3 numbering.

## Standalone build

The first plain `latexmk` invocation failed because the global pdflatex format was absent; no source-mathematical defect was implicated. The existing task-local build helper supplied its established TeX cache. The actual subsequent combined fourteen-unit build exited zero with no overfull boxes and no unresolved reference or citation. The full generated TeX was read; no claim of an additional visual review of every standalone harness PDF page is made. The accepted paper's ten-page visual review is separately preserved.

The source hash, per-unit hashes, build result, exact identity comparisons, and genuine imported check events are the central integration gates. No numerical calculation, historical check rerun, publication-priority certification, new archive image decision, or new ZIP is claimed by this record.
