# Review of public Kodaira version 2611.00936v4

**Reviewer and date:** GPT-6 Astra (OpenAI), ChatGPT Pro mode, 2 December 2026. Reasoning effort is inherited and not exposed. The structured event records preserve the exact runtime actor separately from the required printed model designation. This is an exposed comparison and proof reading, with two further targeted checks by a separate instance. It is not a new statement-only reconstruction.

## Decision

The surface constructions, the root-cover theorem, the exact two-parameter nonvanishing range, and the characteristic-two invariants survive the review. The next version should retain the current complete proofs, including the already-developed direct alpha_p-torsor proof of the Picard group-scheme consequence and the two explicitly proved local corrections to Zhang’s n-Raynaud argument. It should also retain the more precise predecessor and literature attribution. The presentation changes made for this review are a theorem-first abstract, restoration of the mathematical series sentence, the current revision date, exact model naming, and a dated account of this review.

No mathematical correction to the pre-review current paper was needed. All 24 proof environments are byte-identical to that source. This does not mean that the posted fourth version and the next version are identical: the posted Kweon shortcut is replaced by the direct argument already developed in the current paper, and the intervening source comparisons and local corrections are retained. The full next-version diff makes that distinction explicit.

## Inputs and complete comparison scope

I read the supplement README in full, ITEM.md, both entries in CHANGES.tsv, and all 961 lines of the supplied changes.diff. That diff has two hunks because its left side is only the original characteristic-two component, while its right side is the complete assembled posted paper. Treating its additions as entirely new mathematics would give a false account of the editing history.

I therefore also read the full unchanged characteristic-two component, which the middle of the diff omits, and the full original main file. The other supplied original mathematical components match exact contiguous passages in the already-read posted text. ASSEMBLY_MAP.json records the original-file hashes, matched passages and exact posted line ranges. The all-characteristic component matches on both sides of its input command. The named original branch_duality file is absent from the supplied original set; I do not claim to have opened it. Its complete assembled statement and proof are in the posted paper and were read there.

The comparison with the pre-review current paper includes the entire normalized 331-line difference, followed by exact checks of the relevant statements, proofs and bibliography. Normalization was used only to suppress changed cross-reference identifiers in the reading aid. The delivered change diff is unnormalized and compares the complete next-version source directly with the supplied posted source. No raw supplied input files are copied into this review directory.

## Exhaustive verdicts

VERDICTS.tsv contains **71 decisions: 59 accept, 12 revise and no hold**. It separates mathematical statements and proofs, construction ancestry, source-specific corrections, novelty and version claims, bibliography identities, and the presentation/provenance changes. The three additional current-version comparison rows identify material beyond the supplied diff.

DIFF_COVERAGE.tsv maps **all 954 added diff lines** to exactly one semantic verdict. The unchanged characteristic-two material is separately included in the verdict table because the review reads the complete argument rather than relying only on the diff. Every revision has a reason and a proof or evidence locator. PROOFS_AND_REASONS.md gives complete mathematical arguments for the direct alpha_p repair, the two local Zhang repairs, and the Mukai inverse-sign comparison, together with explicit evidence for the credit, abstract, scope and provenance revisions. Accepted mathematical arguments remain available in full in the complete next-version source.

The supplied c01 credit concern is accepted as an instruction to distinguish known inputs and prior versions precisely. It is not treated as evidence that every external source already proves the surface theorem. Raynaud’s surface and question, Tango’s extension, Mukai’s formulation, Bhatt’s generation argument, Takayama’s family and Zheng’s corrections retain their particular roles. The public fourth version is credited for the constructions and exact invariants already proved there; the revision asserts no new construction priority.

## Decisive mathematical findings

### Roots, the generated seed and the exact range

The root-cover theorem uses all its stated hypotheses. The branch divisors come from a general ordered basis of a very ample system; the Bertini and basis conditions meet in a nonempty open. The invertibility of the root order is used in the local smoothness calculation. The finite locally free algebra has the stated monomial decomposition and rank. Positive dimension and ampleness kill its negative global-section summands, giving connectedness. On a chart where a section of the generated bundle is nonzero, the ratios of the root sections generate the complete finite algebra. This is the embedding argument, including ramification tangent directions.

The all-characteristic seed has precisely one nonzero negative first-cohomology group. Its first proof handles the boundary symmetric degree below the characteristic and uses divisor-sequence injections for larger negative exponents. The second proof uses the actual Frobenius algebra and a kernel induction. Neither uses the false identification of an arbitrary symmetric-power dual with the symmetric power of the dual. The same distinction is respected in the explicit characteristic-two calculation.

The two-parameter range is exact at its stated positive-integer hypotheses. The admissible character indices require the extra condition involving the ceiling of 2/d; its omission is exactly the first-version boundary error illustrated at characteristic three. The cuspidal-fibre argument proves that the members of that positive family with nonzero inverse first cohomology cannot themselves be very ample. This leaves the generated twist and subsequent root-cover construction consistent with the family obstruction.

### Picard group-scheme restriction

The posted proof’s appeal to Kweon is replaced by a direct height-one argument. The root algebra gives H¹(L⁻ᵖ)=0, so the nonzero coherent restriction-kernel class is killed by Frobenius. The alpha_p-torsor sequence over the algebraically closed field supplies a nonzero torsor that becomes trivial on the smooth connected divisor. The truncated universal character produces a group homomorphism into the full Picard scheme. Its tangent vector is the original nonzero class and its restriction is zero.

This proof requires no smoothness of the Picard identity component. It neither identifies arbitrary functor points with group homomorphisms nor assumes higher alpha_(p^n) Cartier self-duality. The full proof is written in PROOFS_AND_REASONS.md and in the manuscript. The separate root check passed the argument for every prime, including the truncation boundary and characteristic two. Kweon’s Theorem 7.6 and Question 7.7 remain cited at their actual contextual scope; the review does not assert that his theorem is false.

### Local source corrections and attribution

The two corrections to Zhang’s inspected version preserve its existence theorem. The monomial map has the required rank at symmetric degree p^n−1. For the nonvanishing argument, the quotient of vector bundles is dualized before taking global sections. The displayed explicit divisor is effective, with coefficient at least one in the smallest case, so it supplies the necessary nonzero section. A separate checker read the relevant primary source lines and verified both repairs.

The other source corrections retain their exact limits: Zheng’s inspected first preprint, Mukai’s local inverse signs, and Shepherd–Barron’s displayed sign and intersection factor. They do not purport to refute uninspected later versions or replace the source authors’ theorems. The Mukai argument imports only the smooth blowup case of the prepared birational result. The integral weak Lefschetz work is cited for the shared construction and separate crystalline consequences; no crystalline proof is used as a premise here.

## Citation opening and source limits

SOURCES.tsv has **26 scope rows covering all 22 bibliography keys**. Five separate rows distinguish the five Stacks tags within their shared bibliography key. Each row gives the exact locator, actual use, original reader and date, receipt and source hash, plus the relevant limitation.

The seven newly opened primary resources are the five Stacks tags 0FD6, 0BS2, 0E8T, 01XX and 01XT, Mukai’s RIMS-1736 PDF, and Kweon’s version-two PDF. The complete displayed statements and proofs of all five cited Stacks results were read. Mukai’s applicable exact-differential theorem, its proof in Section 1.2, the prime-to-characteristic direct-summand passage and the local branch smoothness proof were read at their printed pages. Kweon’s Definition 7.5, complete Theorem 7.6 statement and proof, and Question 7.7 were read on pages 18–19. Their retrieved bytes and the actual scopes are recorded in PRIMARY_OPEN_RECEIPT.json; the raw sources remain outside the deliverable.

Other primary readings are reused from the exact earlier receipts, with their original readers and dates retained. The five bounded classical-source readings completed during the present continuation are distinguished from inherited 1 December receipts. The additional root check reopened Zhang’s primary source at its actual construction/example and full Theorem 4.2 proof. A retrieval-only log is never treated as evidence of reading.

The source table deliberately preserves limits. The Terakawa referee receipt covers the exact theorem and the beginning of its proof; this review does not claim a complete source-proof reconstruction. Bhatt’s upstream Theorem 1.5, the general duality facts used by the Stacks lemmas, and the arithmetic theorem imported by Bernasconi–Valloni are not recursively certified. The prepared integral weak Lefschetz receipt is an overlap and statement reading, not a full crystalline-proof audit. None of those limitations is silently converted to a blanket literature-completeness claim.

## Checking events and computations

CHECK_EVENTS.tsv contains **28 current events**: 26 exposed comparison/local-proof events and two separate targeted repair checks. Printed statement labels are supplied for direct canonical matching. The original statement identities, exact runtime actor, printed model convention and scope remain separate fields. The two targeted events are backed by records/continuation_p02_review_targeted_root_20261202.md and its companion JSON.

The earlier independent reconstruction boundary remains unchanged. The roots-of-a-basis reconstruction was complete before proof exposure; the all-characteristic seed attempt failed, and the full characteristic-two reconstruction remained partial. This review adds no unexposed main-theorem reconstruction and upgrades none of those earlier events. A correct exposed proof reading is not reclassified as an independent proof.

I reran all three unchanged finite-control programs in a separate temporary directory. The universal-character identities passed in the five recorded characteristics and the deliberately false truncated character was rejected. The range program passed 11,939 indexing cases and its negative controls. The transition-equation computation constructed the 556-section basis in parts of dimensions 210, 186 and 160, recovering the stated 562 and 565 invariants and rejecting its false controls. COMPUTATION_REPLAY.json records the new execution; the old production strings inside unchanged program outputs remain historical provenance.

These are exact finite algebra and linear-system checks. They do not prove smoothness, connectedness, generic transversality or very ampleness by sampling points of the enormous cover. Those assertions depend on the complete mathematical arguments read above.

## Complete next version and visual inspection

The next-version main TeX embeds its entire bibliography and has no further local inputs. Its source and PDF are byte-identical to the final core Paper 02 files. The directory also contains BUILD.md, CHANGES.md, the actual build receipt and the full diff against posted v4. CHANGES.md begins with the version note intended for Hexagon, then lists the substantive and presentation changes.

Three pdfLaTeX passes produced **26 pages, zero overfull boxes and no undefined references or citations**. The changed pages are 1, 24, 25 and 26; each was individually displayed and visually inspected. All passed for legibility, margins, equations, footnote and bibliography layout, with no clipping, overlaps or missing glyphs. The other 22 pages have exactly identical rendered PNG bytes to the previously inspected current PDF, and VISUAL_QA.json records that reuse rather than claiming a new display of them.

The final main source SHA-256 is cd91a8e82498dbc10b34b20efbed16e771b65024ec443cbfbcccbaf476c56d6c. The inspected PDF SHA-256 is 0d6f1ccb3164236bb899b043c4666112d42022cdc2c2baa362760f49815b0349. FINAL_RECEIPT.json records the complete artifact hashes, counts, checks and limits. No human or formal proof-assistant verification is claimed.

A next version is provided in `next_version/`, retaining the proved constructions while replacing the Picard citation shortcut with the direct alpha_p proof, clarifying source attributions and local corrections, and updating the abstract, series identification and review provenance.
