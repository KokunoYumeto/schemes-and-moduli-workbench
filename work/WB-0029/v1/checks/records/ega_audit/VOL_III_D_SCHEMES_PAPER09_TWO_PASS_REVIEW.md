# Paper IX: two complete readings

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; agent ega_audit. Date: 29 November 2026. This is an after-exposure mathematical and editorial review, not a source-free reconstruction. The reviewer had read the supplied B1/B2 proofs and the exact published inputs. The separate independent worker's preserved proof was not opened. These are same-model checks, not formal or human verification.

## Candidate and actual scope

Manuscript: paper/VOL_III_D_SCHEMES_09_deligne_local_algebra.tex, 612 lines.

Source SHA256: e49dff528c76e8fe56502bdb75953fb108dde675b4d9d9b86fb29745b924b2e1.

PDF SHA256: b2f8961cae33bb88312d97cba89cf68880c1abaff3a39d5aa747357e5a976216; eight pages.

Both hashes were rechecked after the readings at20:13UTC and were unchanged. The first pass read the whole TeX source from title and abstract through the end, the entire BibTeX file, and the generated bibliography. The second pass separately read the complete rendered text, including every reference, and actually viewed all eight page images. The original first190lines seen before the CHW revision were only orientation and are not counted as a complete reading.

## Expert pass

Completed by20:12UTC. All ten printed units pass mathematically, with the precise scopes below.

| Printed unit | Checked mathematical point | Result |
|---|---|---|
| Theorem A, pro-Tor comparison | Any source ideal; M finite only over B; the canonical map factors through the quotient; complete factorization, fixed-degree finite homology comparison, and faithfully flat descent preserve the same map. | Pass. No bounded resolution, finite flat dimension, separability, or A-finiteness of M is assumed. |
| Theorem B, arbitrary Artinian lifts | The presentation is chosen before A and before the lifted equations; arbitrary nilpotent-coefficient terms may use later variables; no cardinality or inseparability restriction. | Pass. Flatness and freeness hold for the full quotient, not just finite subquotients. |
| Proposition3.1, known minimal factorization | NSW Fact2.6(a) gives existence. Flat dimension and regularity identify minimality with the degree-zero and degree-one closed-fibre assertions. | Pass. Cohen factorization is not confused with the separately named Cohen homomorphism requiring separability. |
| Lemma3.2, known homology comparison | Stacks0EGU applies to the three terms around any fixed homological degree. | Pass. The complete resolution may be unbounded. The known proof is cited rather than reproduced. |
| Lemma3.3, faithfully flat descent | Exact CHW strict-morphism criterion, levelwise kernel/cokernel base change, and reflection of each eventually zero transition map. | Pass. No tensor/inverse-limit interchange is used. |
| Corollary3.4, direct positive vanishing | Apply0921 over both A and B; the two ordinary finite free Koszul tensors agree; use0911 over B and the cofinal componentwise-power ideals. | Pass. Cases a=0 and a=A are explicitly handled. The resulting maps retain their B-action. |
| Example3.5, non-level comparison | Resolution of A/(t^r); transition in degree one is multiplication by t^{s-r}. | Pass. Every positive-level Tor module is k, while all transitions between distinct levels vanish. |
| Lemma4.1, finite lifted relations | Descend residual regularity to the actual finite support, apply00MG at primes containing the relations, use the unit homotopy at the other primes, and then add the remaining variables. | Pass. No infinite polynomial ring is treated as Noetherian. Freeness051G is used without a finite-generation restriction. |
| Lemma4.2, triangular presentation | The induction uses the truncated variable ring at each ordinal; limit stages and polynomial coefficients have finite support; finite selected relations are monic in successive independent variables. | Pass. Every intermediate quotient remains nonzero via its map to K. |
| Example4.3, nontriangular lift | Eliminate Y from Y+epsilon X^p and use epsilon squared zero; the resulting monic degree-p quotient has the displayed free basis. | Pass. The first lifted equation really introduces the later variable. |

The complete-target proof of A uses the B-action on Tor, not an asserted B-module structure on the chosen C-resolution. Since C surjects onto B, the canonical C-linear comparison and its pro-inverse on these homology modules are B-linear. The general-target proof identifies the comparison after flat completion using a free A-resolution and descends its actual kernel and cokernel transitions. This preserves canonicity.

For the new direct corollary, the functors used in0921 can be followed by derived tensor and homology at the pro-object level; a functor preserves the inverse and both inverse identities. This is stronger and more appropriate than any assertion about the inverse limit alone. Cofinality follows from a^{d(r−1)+1} contained in (x_i^r) contained in a^r, with the same inclusions after extension to B. Tag0911 is applied only where its finite-module hypothesis is satisfied, namely over B. The statement deliberately retains the paper's local ambient hypotheses, though the proof of this corollary does not need locality.

The source credit is accurate. The letter's assertions retain Deligne's attribution. Minimal Cohen factorization is credited through the actually opened NSW formulation of Avramov–Foxby–Herzog. The general Artin–Rees, pro-category, regular-sequence, and flat-to-free inputs are cited at exact opened units. No priority claim is made for the constructions. The target-adic comparison earlier on scan065 is correctly separated from the source-ideal theorem.

No mathematical repair or new source gate was found. The review does not certify the separate independent reconstruction; the parent reports having read it. The manuscript's disclosure identifies the same model and does not claim formal or human verification.

## Newcomer pass

Completed by20:13UTC. Read all eight rendered pages from the title through the five references; viewed every page image in work/paper09_candidate_pages. This is a second full reading, not a second label on the first pass.

The exposition provides the essential conventions before the main statements: finite means finitely generated, completion is the inverse limit without assumed separatedness, and pro-zero means eventual vanishing of the transition into each fixed level. The worked Tor example explains why levelwise isomorphism is too strong. The second theorem states its quantifiers clearly, and the finite-support lemma explains why later variables in arbitrary lifts do not invalidate the Noetherian local criterion. The explicit nilpotent example demonstrates that quantifier. The credit table and proof overview correctly distinguish established inputs from the deductions.

The following concrete clarity/layout suggestions were sent to the parent. They do not change the mathematics.

1. Replace “M can be infinite as an A-module” by “M need not be finitely generated over A”; cardinality is not the relevant distinction.
2. Replace “zero strict transition maps” by “all transition maps between distinct levels are zero”; this avoids confusion with the separate strict-morphism terminology of pro-categories.
3. Define the regular-sequence convention explicitly: successive nonzerodivisors and nonzero final quotient. Lemma4.1 uses the final nonzero-quotient clause.
4. Keep Theorem A's statement together if the layout permits. In the reviewed candidate its displayed map is on page1 and its conclusion starts page2.
5. Use ragged-right table cells or protected words to avoid the observed “S-tacks” and “Fac-t” breaks in the credit table. A further “Fac-t” break occurs in the minimal-factorization citation.
6. Protect October in the archival bibliography title; the reviewed entry prints a lower-case month inside the title and repeats the month in the date field.
7. Keep the first bibliography entry together, or begin References on page8. It is split between pages7 and8 in the reviewed candidate.

The eight pages had no clipped mathematical expression, overlapping text, missing reference, or unreadable symbol. The suggestions above concern reading flow and avoidable word/page breaks. Root owns the final publication layout and all final-page inspection.

## Final status of this candidate

Mathematical and source-credit review: pass. Complete expert reading: performed. Complete newcomer reading: performed. All eight candidate pages: actually viewed. Editorial suggestions: sent to root; targeted confirmation of any resulting revision remains a separate event and must record its new hash. No final-revision reading is claimed here in advance.

## Targeted final-revision confirmation

Final candidate source SHA256: efc611c0493b393a72d55a04211ced9497fce27933b36d7aa9938fc2228cbb24. The revised passages and bibliography fields were actually reopened and checked after the parent applied the suggestions.

The source now says that M need not be finitely generated over A, and the example states that all transition maps between distinct levels vanish. The regular-sequence convention explicitly includes successive nonzerodivisors and a nonzero final quotient. The two main statements are enclosed in same-page blocks; the credit table uses ragged-right columns and protected Stacks/Fact labels. The archival title protects October, its duplicate month field is removed, and the generated bibliography reflects the correction. References begin after a clear page break. The archival verification field now correctly records actual openings of060–063 and065. These changes preserve all hypotheses, conclusions, and proof arguments.

The final method paragraph retains the accurate same-model reconstruction disclosure and the absence of formal or human verification. The independent proof remains unopened by this reviewer. The mathematical and source-credit pass therefore carries to the revised source. This is a targeted confirmation of identified revisions, not a third complete reading.

The rebuilt PDF hash observed during this confirmation is2770d0b9477e8414c4a62f24db90d9cdc0c344fe4c7ff790f21a57349a6b5202. This reviewer has not claimed to view every page of that rebuilt PDF; the full eight-page visual reading above belongs to the prior candidate, and root owns the final-page inspection. The current build log search returned no overfull-box or undefined-reference warning.
