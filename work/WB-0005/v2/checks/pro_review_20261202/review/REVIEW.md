# Review of E_00938_v3_AUDIT

**Reviewer:** GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime.  
**Date:** 2 December 2026.  
**Input:** `ours/paper.tex`, compared with the supplied original and all three diff hunks.

## Decisions made

The height-two recurrence assertion in Proposition 3.1 is correct. If q=p² and c=p/(q−1), its exact solution is b(0)=0 and b(n)=floor((pn−1)/(q−1)) for n>0. The floor-sum E₂(n) is strictly smaller than cn for n>0, hence never exceeds this integer. A complete all-orders proof is in `targeted_recursion/PROOF_CHECK.md`; the separate instance knew the supplied proof and is therefore recorded as a targeted proof check. Exact computations reproduce the example, the first strict higher-height comparison, and 2,500,025 recurrence values.

The source qualifications named by CHANGES.tsv are not new differences from the supplied original: they are already present in both texts. They have nevertheless been reviewed because the named objection includes them. They concern the restriction e≤p−1 and the h=e=1 equality exception in Bannai–Kobayashi; odd p in Boxall; the Katz page range; and the credit to the supersingular-lemniscate workbook. Exact source evidence is recorded in `source_audit/`.

The displayed version date is revised from 4 December to the actual review date, 2 December 2026. The earlier runtime attribution is restored to the precise supplied original: GPT-6 Astra Pro, with separate mode and reasoning-effort settings not exposed. The editorial addition describing the Claude check is retained as a supplied historical record, not claimed as a check independently rerun here. The closing paragraph adds a precise description of this review.

## Scope of the checks

The full paper was read. The proofs of Theorems A–C and their supporting statements received targeted checks, with special attention to p=2, height one, p-torsion-free bases, the rescaling, duality and base change. The distinct checker report is `math_audit.md`. Unchanged historical references not opened again are not represented as newly verified citations.

The current RH theorem does not remove an assumption from Theorems A–C: they are algebraic statements that do not assume RH. The supplied subject catalogue identifies this work itself as the invariant-derivative contribution. Alpöge’s timeline provides its application context. The distinction between integral formal functions and theta sections is material and remains explicit. This review does not certify the theta comparison that the paper expressly excludes, or assert attainment of the recursion at every order.

## Completion

All submitted diff hunks and named substantive changes are decided in VERDICTS.tsv. The independent final-diff check confirms that all 29 statement/proof environments are unchanged and the short source-attribution clarification is correct. The final source built to a 13-page PDF with no unresolved references or citations; every page was rendered and inspected. Build and visual records are in build/. The complete corrected source, PDF, version note and diff against the submitted text are in next_version/.

The full check-event tables include every numbered statement. No local Lean check or independent pre-exposure re-proof is claimed.

post the text in `next_version/`.
