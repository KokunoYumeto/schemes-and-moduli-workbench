# Paper VII: complete unit readings, identity and scope review

Date: 2026-11-29. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; worker /root/sa23_audit.

Paper source SHA256: `e7ca19202806ea5e9b494f91ec768a8576ccee43b11d440c9be0a00583dab6d6`.

## Actual event boundaries

This worker read all fourteen generated standalone statements and complete proofs after reading the source material. These are source-exposed checks, not independent reconstructions. The first seven units were read before the final extraction corrections; the Ext unit's locally undefined B_n/P_n, the roman clause labels, and the long cotangent display were then corrected and their changed passages reread. Units eight through fourteen were read completely. The final-candidate abstract and disclosure changes do not alter any unit: every unit hash agrees with the already read and successfully built version.

The two full manuscript readings belong to `/root/ega_audit`. The final paper page review belongs to `/root`. Any independent attempt and subsequent reconstruction are separately preserved events with their original exposure boundaries; this record does not import their mathematical content as a check performed by this worker.

## Per-unit mathematical checks

| Unit | Exact checked point |
|---|---|
| `lemma-complete-adic-smooth-flat` | Geometric-series inversion places J in the Jacobson radical; local square-zero tests restrict and extend continuously, so the known local flatness theorem applies at every maximal ideal. |
| `lemma-adic-cotangent-quotient` | Arbitrary-rank differential projectivity follows from continuous split square-zero tests; completion and Tor-independent transitivity identify every residue fibre. Noetherian unbounded residue detection applies to the cone without finite-generation or boundedness assumptions. |
| `lemma-complete-coefficients-ext-vanishing` | All inherited hypotheses and B_n/P_n are explicit. Finite coefficient completeness, derived restriction-extension adjunction, surjectivity of the Hom tower, and countable Mittag-Leffler vanishing prove every positive Ext group is zero. |
| `proposition-known-tensor-product-criteria` | The two distinct known clauses are cited separately: finite-presentation tensor/product commutation over an arbitrary ring and product-flatness over a coherent ring. Neither is misattributed as a new theorem. |
| `corollary-countable-projective-tower-flat` | A countable cofinal subsystem can be made sequential. Each transition splits because its target is projective; the chosen product of projective kernels is flat over the coherent ring. No uncountable or canonical-splitting assertion is introduced. |
| `theorem-topological-projectivity-preservation` | Theorem B(i) uses the correct low-degree change-of-rings sequence and the Artin-Rees pro-zero Tor system for arbitrary coefficient modules. B(ii) uses complete quotients, arbitrary-rank projective lifts, a continuous product isomorphism, and both displayed inverse-continuity arguments. Roman clause markers were preserved on extraction. |
| `theorem-noetherian-adic-cohen-lifting` | The prescribed obstruction-kernel map is part of the extension problem. The finite kernel gives a Noetherian extension, the nilpotent criterion gives flatness, exact completion preserves it, and the I-filtration gives adic smoothness. Isomorphism classes and derivation automorphisms are distinct. Both module-preservation clauses remain conditional on the corresponding reduced property. |
| `lemma-nilpotent-flat-target-isomorphism` | The cokernel and then the kernel vanish by nilpotence; target flatness supplies the injection after reduction. No finite-generation Nakayama hypothesis is used. |
| `proposition-complete-adic-flat-target-comparison` | Closed extended ideals recover every component of a possibly noncountable base system from an auxiliary Cauchy sequence. Algebraic bijectivity plus the reduced homeomorphism gives inverse continuity. Finite associated-graded filtrations and the flat TARGET criterion yield the other equivalent formulations. |
| `example-archive-cohen-comparison-source-target` | The dual-number quotient has identity reduction and nonzero kernel; discrete completeness, closed ideals, source flatness/formal smoothness and both explicit source-module conditions all hold. It refutes the literal implication without identifying the missing historical symbol P. |
| `example-flat-smooth-not-topologically-projective` | Localization is flat and formally etale. Every map Q to Z is zero, so Q cannot embed in a free Z-module; arbitrary-rank projectivity is handled by the known direct-summand criterion. |
| `example-cohen-base-change-nonnoetherian` | The rational-function field is formally smooth and free over Q. The tensor-product topology is discrete. Each dual-number derivative map is balanced and multiplicative, kills the first n diagonal differences, and detects the next, yielding a strict ascending ideal chain. |
| `corollary-cohen-base-change-noetherian-fibre` | The raw tensor need not be Noetherian. Its finitely generated adic ideal and Noetherian quotient give Noetherian completion; the completion quotient proves necessity. Base change and completion preserve adic smoothness and both explicit module properties, and the flatness lemma then applies. |
| `corollary-artinian-base-regular-sequence-projective-quotients` | Powers of the fibre regular sequence remain regular; flat fibre-regular quotients are free over the Artinian local base, at arbitrary rank. The nilpotent maximal-base extension and explicit cofinality inclusions identify the maximal-adic topology. The empty sequence is valid. |

The individual events and exact hashes are in `VOL_III_D_SCHEMES_paper07_unit_checks.tsv`. Definitions of formal smoothness, both module conditions, adic completeness and the ordinary cotangent complex were expanded where needed. Each file contains its entire assertion and proof or exact known-result citation. A self-reference to the main theorem is descriptive, not a circular mathematical dependency.

## Full identity comparison

Twenty-nine source identities are retained separately, together with eleven exclusions, two qualified note occurrences, and one rejected erroneous source link. The only five whole-same candidates are SA23-A-14, SA23-A-15 after expanding its referenced hypotheses, SA23-A-16, the exact Polish paper04 theorem, and the contextual dual-number example SA23-127. The combined Theorem B has old A18 as clause (i) and A19 as clause (ii); neither old statement equals the combined theorem.

The full mathematical comparison on scan010 includes closed base-ideal extensions, quotient bijections, reduced topology, the associated-graded equivalent formulation, and the flatness condition on target quotients. Its missing opening is not reconstructed as an archival fact. C017 combines more than the false literal implication, and the undefined property P remains a documentary limitation. Its elementary counterexample and its precise flat-target repair therefore remain separate conclusions.

The tensor/product and countable-tower assertions are known or short deductions from known coherent-ring results. The coherent-ring formulation broadens the original page's Noetherian scope. No uncountable inverse-limit or canonical splitting is asserted.

The unrestricted completed-base-change slogan SA23-129 is false: the diagonal-ideal example is recorded as its counterexample. The separate positive theorem imposes the exact necessary and sufficient Noetherian closed-quotient tensor condition. No equality is entered between the slogan and its corrected formulation. SA23-131 is handled by its own regular-parameter quotient corollary, under broader explicit hypotheses, and is not silently inferred from A19.

The source questions about infinite-tower effectivity, noncomplete local lifting, unrestricted all-fibres regularity, and the other branches of SA23-104 remain separately scoped. The known local closed-fibre criterion is not promoted to an arbitrary all-fibres theorem. The exact Polish paper04 identity is not the unrelated paper03 `thm:adic@main`; its bad outgoing SA17 crosswalk is rejected. Likewise the local sweep3 label SA23-17 names a Cohen packet, whereas canonical dossier SA23-17 names a Chern-ring item.

## Exact Stacks readings and homes

The twenty-six full attached statements and displayed proofs read in this run are 00IN, 00MA, 00MB, 0321, 04EG, 051C, 051G, 059K, 05CY, 05CZ, 05GG, 05GH, 07DV, 00MG, 07ED, 07EG, 07LV, 07NP, 07NQ, 07NR, 07PM, 08QQ, 08QX, 08SF, 08SP and 091D, at pinned Stacks commit a04446e. Exact line locators, full statements and comparisons are retained in `VOL_III_D_SCHEMES_paper07_Stacks_comparisons.tsv`. Displayed references to preceding proofs or omitted details remain references or omissions; no recursive reproof of the Stacks corpus is claimed.

Known local complete lifting, complete-local regularity and obstruction classification are proper inputs with different scopes from the whole nonlocal square-zero theorem. The composite tensor/product proposition also does not equal one individual Stacks assertion. Consequently unmatched whole statements receive relation `none` and empty target fields; known inputs remain explicit dependencies. 08SM and 07PK are valid section tags refined to numbered results 08SP and 07PM, not obsolete or erroneous tags.

Two minor proof typos were checked both in the attached source and on the current official pages: 08SP reverses A/A' in one naive-cotangent/truncation expression; 051C drops I from the tensor base R/I. Their exact replacements and reasoning are in `VOL_III_D_SCHEMES_paper07_Stacks_errata_audit.tsv`. Neither invalidates a theorem statement, and no external correction was posted.

## Primary-source exposure and credit

The entire original root_A3.tex statements and proofs A14-A19 were read. This worker read the full relevant English EGA translation clauses, including 19.2.5 and the actual field-fibre definition in 19.8.1; the original French and archive-image openings belong to root and ega_audit. The full available Polish ledger statement was read, but the original physical Polish proof was not available and is not claimed freshly read.

Blickle-Fink arXiv2501.09437v1 Theorem2.10 and its relevant Noetherian scope were opened: the result is not restricted to F-finite rings. Its attribution to Andre is retained, while Andre's original book was not opened by this worker. Neeman's full Lemma2.12 proof and unbounded Noetherian context were read in the original-paper text; the exact printed page527 was visually checked by the other workers, not newly by this worker.

Perez Rodriguez arXiv0801.2846v1 definitions, Proposition4.1, Theorem4.2 statement and Corollary4.3 proof were read. The full Theorem4.2 proof was read by the parent/ega worker; this worker does not claim that additional reading. Its smooth formal schemes include pseudo finite type, so the result is not a whole-statement identity with arbitrary Noetherian adic lifting.

Magarian-Mott (1972), especially p235, was opened in the full original-paper text and supplies an older positive-characteristic example of a non-Noetherian tensor product of fields. The characteristic-zero chain printed here is an explicit witness; the phenomenon is not claimed new. Tabaa arXiv2002.02727v1 Lemma3.3, source lines255-263, was opened in full, including its short proof: for local Noetherian algebras over a field the completed tensor is Noetherian exactly when the residue-field tensor is Noetherian. That is an analogous known result, not the same complete arbitrary-base corollary. Vámos (1978) access remained unavailable and it is not a proof dependency. The original Chase article was not freshly opened by this worker; the exact theorem is used through the opened Stacks formulation, with Chase credit retained.

## Build and remaining integration gate

The first combined standalone build produced one 19.73334pt overfull box in an introductory cotangent formula. Moving that formula to a display removed the issue. The subsequent actual task-local build exited zero, with no overfull boxes and no unresolved reference or citation. Its output is recorded in `VOL_III_D_SCHEMES_paper07_unit_build.json`. This is a build check, not a claim to have visually reviewed every harness page.

At preparation, central integration is deliberately pending the parent's final publication and checkpoint gates. Integration must reread the inventory after the 1113-record dossier routing overlay and preserve those routes and all prior publication/check states. No historical stamp, routing row, absent Stacks match or repeated source excerpt is promoted to a new proof event or priority claim.

## Final integration confirmation

2026-11-29 19:22 UTC: the parent publication gate and checkpoint release were received, and central integration is complete. The initial preparation paragraph above records the earlier pending state. The exact summary and validation receipts confirm14 units,101 P7 events, and preserved dossier routing. For importing independent-worker events, this integrator opened the complete event table and the original/completed exposure logs, supplied statements and initial proof excerpts; the parent owns the complete independent-proof review. The two additional after-exposure root main-proof checks are imported once each.
