# Paper XI: identity and source-scope reconciliation

**Status: staging only.** The parent publication gate has not yet been supplied. The manuscript remains under the parent's control. This audit does not change the central inventory, indexes, check tables, Stacks homes or errata. It creates no new archive identity and imports no historical check as a present event.

Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode, `/root/sa23_audit`; the effort setting is not exposed by the runtime. Date: 29 November 2026. All readings here are after exposure to the sources and manuscript. The statement-only worker's proof has not been opened by this auditor.

The accompanying generator is `checks/code/VOL_III_D_SCHEMES_paper11_sa23_mapping_stage.py`. Its versioned summary records the precise draft hash it compared. The draft at the initial completed staging pass had SHA-256 `6fbc44fe469fccb2cf4051f32e3eb3339671c56df2f61e804dddb4918813952b`. It contains fourteen numbered units. A later final source must be synchronized before extraction.

## 1. Full mathematical sources read

The entire `source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/algebra_G.tex` was read, including G1–G4, every proof and the documentary qualifications. Its SHA-256 is `cd5c8e5ea28870974de668b01335ef09f1836b824253516f7996aa521ba15b2a`.

The complete supplied transcriptions of cote 23 scans 064, 065 and 096–099 were read. These supply the exact topology statement, the finite target-module hypothesis, the section diagram, the degree-one margin, the three flatness questions and the polynomial final corollary. The present auditor has not claimed a new image opening: the parent's and source auditor's separately recorded original-image readings remain their own events.

The mathematical clauses of the canonical records ega060, ega078–082, MP048, MP049, SA23-1310 and D11-10020 were compared in full, including their corrected formulations, literal assertions, proof summaries and source cues. Their ledger locators are preserved in the identity TSV. The original dossier filesystem locator is unresolved in some inherited rows; the actually opened ledger record and attached transcription are given instead of fabricating a physical JSON location.

The complete relevant paragraphs of the sweep reading and both intake records were read. The first sweep's sentence that the diagram itself imposes the augmentation equation is not adopted. The supplied transcription does not write that equation. The older intake's source-access and computation limitations remain historical facts; its claimed checks are not new checks by this auditor.

No standalone `E:grothendieck-cote23:scan096`, `scan097`, `scan098` or `scan099` entry exists in the full ENTRIES table. These pages are genuine physical source witnesses, but inventing corresponding ledger IDs would be wrong. G1–G4 already retain their qualified `POLISH_ALGEBRAIC_GEOMETRY` aliases within their existing entries; the aliases are not additional canonical results.

## 2. Exact identity outcomes

| Existing identity | Complete comparison |
|---|---|
| G1 | Proper clauses of Theorem A. The new theorem additionally states injectivity, componentwise flatness and finite projectivity. No whole `same` link. |
| G2 | Same complete mathematical counterexample as the four-element dual-number example, including its maps, grading and failed quotient flatness. |
| G3 | Proper clauses of Theorem B. The new theorem additionally prints the inequality, both equality directions and the local closed-point test. No whole `same` link. |
| G4 | Joint coverage by three separate finite examples and the source-scope discussion. The coarse CSV-only historical locator is repaired by the complete remark in `algebra_G.tex`. |
| ega060 | Same mathematical theorem as Theorem C: the exact local Noetherian and finite-target-module hypotheses, with the target maximal-adic topology on the module. |
| ega078 | The repaired kernel criterion, the degree-one margin and the missing-augmentation failure are separate clauses. |
| ega079 | Joint injectivity/component properties, section independence under the added equation, and failure without it. |
| ega080 | Joint positive Hilbert criterion and two insufficient-hypothesis failures. Different historical witnesses are not equated with the present finite examples. |
| ega081 | The literal false arrow is refuted; the valid arrows are strengthened to equivalences without the extra augmentation hypothesis appearing in a later canonical correction. |
| ega082 | Joint augmented polynomial-extension theorem and normalized-lift construction; the literal unnormalized parameterization is false. |
| MP048 | The original section-independence question is answered by both the positive repaired theorem and the counterexample under the literal assumptions. |
| MP049 | Contains the three flatness questions **and** the polynomial special case. Joint coverage is required. |
| SA23-1310 | A scans096–099 container. All specified mathematical clauses are covered; the unspecified regular-immersion comparison work-list cue is not promoted to a theorem or a completed general programme. |
| D11-10020 | The target-adic proper clause is covered. Prime avoidance, the cancelled proof note and the source-adic direct pro-Tor request remain distinct. |

Only G2 and the mathematical assertion in ega060 support proposed whole-result `same` links. The strict-projectivity corollary is stronger than ega060, and the nilpotent-base cofinal-quotient lemma has further scope not asserted in Deligne's displayed proposition. They therefore receive their own identities.

## 3. The scan099 clause that initially escaped the short packet

The archive's polynomial corollary assumes finitely many homogeneous generators of strictly positive degrees. Its standard quotient diagram requires `phi psi(A_+)=0`. The existing polynomial section-dependence example already shows that the literal good conditions alone do not imply this diagram: in `K[x,t] -> K[t]`, both `x` and `t` map to `t`, although one comparison map is bijective.

The last bracket also distinguishes two different kinds of choice. A genuine algebra section of the polynomial quotient determines the expected presentation. A graded linear right inverse of the map to indecomposables need not itself give such a section. In the exact example `B=C=K[x,y]`, with weights 1 and 2 and quotient map the identity, the lift `x -> x`, `y -> y+x^2` is a valid lift of indecomposable classes but does not induce the identity after applying the quotient.

The manuscript now supplies the complete normalization. Every induced endomorphism sends a positive-weight generator to itself plus a decomposable polynomial in strictly lower-weight generators. Degree induction gives a triangular inverse over an arbitrary coefficient ring. Composing with it produces an algebra section. The two lifts just described and the standard lift normalize to the same section, so normalization is not injective as a function of the initial lift. The proposition's hypotheses and this negative clause were checked from the public draft; no blind reconstruction claim is made.

## 4. The target topology and the stronger construction

EGA 0_IV 19.2.1–19.2.5 were opened in full in the attached French source, lines 734–875. The lifting definition quantifies over every open ideal J of the source and arbitrary discrete A/J-modules. It is not merely a test on finite modules, nor a test on a module that is only elementwise killed by varying powers of the maximal ideal.

Theorem C uses the m-adic topology on A and the n-adic topology on M. Its proof reduces through every A/m^s, then uses arbitrary residue-field vector spaces as coefficient targets. The identity class at each entire Tor space gives a transition killing that whole space. The Artin–Rees complex is finite over B and uses the ideal n in B. This does not follow by identifying the two topologies or by importing a source-adic inverse-limit equality from Paper IX. The finite B-module H then vanishes by Nakayama. Completeness and regularity of the closed fibre are unused.

The new cofinal-quotient lemma was read with its whole proof. Its source base is any local ring R with nilpotent maximal ideal; Noetherianity of R is not required. The Noetherian local ring is S, and N is finite over S and flat over R. Artin–Rees applied over S supplies one bound for the intersection with the finite S-submodule aN. A basis of N/aN adapted to a finite flag lifts, by 051F, to an arbitrary-rank R-basis. The chosen projection kills a sufficiently high power of the target maximal ideal. Its kernel is R-linear, and need not be S-linear.

The strict-projectivity corollary applies this lemma to `A/m^q`, `B/m^qB` and `M/m^qM`. For every q>=r>=1 it supplies an open A-submodule W containing m^qM, contained in n^rM, and with M/W free over A/m^q. These paired neighborhoods satisfy the exact EGA 19.2.3 definition. No compatibility of the independently chosen bases as q varies is necessary or asserted. This is a separate stronger result, not a rewrite of Deligne's ordinary-projectivity statement.

## 5. Stacks comparisons and placement

Sixteen complete pinned units were read: 00HC, 00HI, 05CF, 00NX, 00M6, 00MK, 0523, 0EGU, 0GMT, 05PX, 0G2X, 00DV, 00IN, 051F, 0EKB and 07Z4. For each lemma, its complete immediate proof was read; the three remarks were read in full, including their own arguments. The full pro-category context between 05PX and 0G2X, including the inverse-system example, was also read. The exact locators and hypothesis comparisons are in the TSV. These are actual present source readings, not a claim that every dependency cited by each proof was re-proved.

The full graded-ring section and the start of the Noetherian graded-ring section were opened for placement. The finite-module graded Nakayama theorem 0EKB cannot by itself replace the no-finiteness degree argument in A. The algebra-generation equivalence 07Z4 explains the degree-one margin but does not contain the whole comparison theorem. A natural home is a connected graded decomposition subsection adjacent to the existing graded-ring material, with the standard flat/projective facts cited. The local topology results belong with Artin–Rees and local flatness, and require the explicitly stated topological definitions.

No equal or covering whole Stacks theorem was established for A, B, C, the polynomial corollary, the normalized-lift proposition, the cofinal-quotient lemma or the strict corollary. This is a bounded comparison with the actual opened units, not a claim of literature-wide absence. The pro-zero vector-space lemma is `special_case_of` 0G2X: it is its zero-object specialization, with the same identity-class test.

The inherited placement contains G1 and G2 only as undecided More-on-Flatness buckets, while G3 has a decided `none` relation. The current comparison resolves the first two bounded placement gates as `none` and confirms the third. A bucket, a representative relation or a source alias is not a proof or a Stacks equality.

The current official pages establish that 00H9 and 00NV are valid section locators, and 027W is the Hilbert-functions exercise section. Their absence from the theorem-unit TSV is intentional. The exact needed inputs are refined to 00HC/00HI, 05CF/00NX and the explicitly proved comparison argument. No new erratum is created; the previously recorded 0EGU proof-text issue remains under its existing identity.

## 6. Deliberate exclusions and documentary limits

MP044 asks the simpler direct source-adic pro-Tor vanishing proof. It was answered in Paper IX. Its link to ega060 supplies context and does not turn the target-adic theorem into the same question. MP045 and ega061 instead concern the proposed weakening and proof simplification in EGA 19.4.6–19.4.7. Their extension-class/Hochschild step is not settled by Theorem C or its strict corollary.

The Cohen-algebra claim ega018 and MP031 include definitions, lifting, compatible-isomorphism uniqueness and fibre smoothness. Their powered regular-parameter quotient argument is a special construction, distinct from the present general submodule quotients. The exact SA23-131 parameter-ideal assertion remains associated with Paper VII. The unrelated canonical SA23-27 concerns a Chern-class sign; it must not be confused with the sweep's local alias `SA23-27(H0DG)`.

The source auditor's Suzuki1966/Suzuki1968 searches produced metadata but no opened original theorem statements or proofs. This record does not convert that access failure into a verified citation, a nonoverlap conclusion or a novelty claim. The present proof depends on the opened EGA/Stacks forms. Root and source-auditor check records remain separate from this source-identity reading.

## References actually used for this comparison

Grothendieck, A., & Dieudonné, J. (1964). *Éléments de géométrie algébrique IV: Étude locale des schémas et des morphismes de schémas, première partie*. Publications Mathématiques de l'IHÉS, 20, 5–259. Exact definition and implications: 0_IV 19.2.1–19.2.5; attached French source locator above.

Deligne, P. (1966, October 17). Letter to A. Grothendieck. Montpellier archive, cote23, scans064–065. The supplied complete transcription is the source used for the proposition, proof outline and neighboring distinct requests.

The Stacks Project Authors. (2026). *The Stacks Project*. Pinned attached source at a04446e; exact units and locators in `VOL_III_D_SCHEMES_paper11_Stacks_comparisons.tsv`. Current official section headers and mathematical content checked at https://stacks.math.columbia.edu/tag/00H9, https://stacks.math.columbia.edu/tag/00NV and https://stacks.math.columbia.edu/tag/027W on 29 November 2026.


## Final synchronization and exposure addendum

The initial staging state above is retained as history. On29November2026, the comparison map was synchronized to final manuscript SHA256 6674a7152c6293051a9504a621f358ea7c036a4dc51eea75647cb463696481b2 and bibliography SHA256 3ddf5ea5bc1f83c830999d1eb93edc53f1fc542498d86ca6e0b3effe21fbbabd. The parent publication gate passed at22:02:15UTC. The graded source is unsigned notes in the Grothendieck archive, with working hand unconfirmed; this supersedes any unqualified personal attribution inherited in canonical metadata. Deligne's dated-letter attribution remains separate.

After the final source-aware unit reading, this integrator opened the preserved reconstruction's Lemmas5.4–5.5 and the full preserved internal audit to verify imported event scope. The earlier statement that it had not been opened describes the staging pass, not this later import review. No independent-reproof event by this integrator is created. The final14 unit hashes and extraction corrections are in the separate final unit review.

The later adjacent canonical problem MP-D11-2024 was read in full from source/RESULTS_LEDGER_20261128/results/OTHER_other_sources_notes_papers_outside_results.tex:432176–432184. It concerns a partial normal-flatness nested induction and remains excluded. Its metadata attribution to EGAIV4 19.7.1 is not promoted into a new original-source opening by this integrator. No new equality or question-resolution link is created.
