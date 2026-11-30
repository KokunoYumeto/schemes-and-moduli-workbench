# Paper XIII: complete manuscript readings

GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `ega_audit`; effort setting not exposed. All readings below are source-aware same-model review. No `jets_blind` reconstruction or eventual independent proof has been opened. This record is distinct from the source-credit audit and from the parent's PDF page inspection. No human or formal verification is claimed. The auditor has not edited the manuscript or its bibliography.

## Expert pass1: complete initial manuscript

Actual reading began at **23:08:24 UTC** on29 November2026 and reached the final bibliography and closing at the **23:10:21 UTC** clock check. All679 lines of the TeX and all28 lines of the bibliography were read, in contiguous untruncated chunks. Hashes before and after were identical:

- TeX: `9ebb05606e3ea1888dfaf5e3cd2130f48b39e98e42a95e8d9541dea6b39e32ae`.
- Bibliography: `1cd33dcefc560a647c60d5fce19c47d6366d7da75ac6cee9b65dc74424f9489a`.

The complete argument was checked against the conventions and source audit. In particular: the augmented coordinate group and positive-order transition rings; arbitrary/nonreduced parameter schemes; principal-parts gluing without a globally closed diagonal; universal translation as a whole-scheme isomorphism; the opposite geometric composition and resulting left action; common pointed étale neighborhoods on overlaps; the cases `n=0` and `d=0`; object and morphism descent in the general fibred target; finite-type rather than finite-presentation coefficient descent; quasi-compact global bounds without quasi-separatedness; all four examples; source authorship and the restricted full-smooth-category answer; and the provisional verification disclosure.

Two concrete repairs were sent to the parent:

1. **Required dimensional hypothesis in the last example.** The non-quasi-compact example must specify relative dimension one (or a fixed positive dimension). The standing `d>=0` otherwise includes `d=0`, in which every order-m frame group is trivial and the claimed unboundedness fails. The printed one-variable proof is correct in dimension one.
2. **Coaction orientation.** A left action naturally has coaction `B -> H_infinity tensor B`. The printed `B -> B tensor H_infinity` should either be reordered or explicitly attached to the inverse right action. Its finite-stage argument is valid with that convention: every transition ring is a Hopf subalgebra, and inversion also respects the finite levels. This is a precision repair, not a counterexample to the lemma.

No other mathematical failure was found in that version. In particular the overlap transition `theta_v=theta_u rho(g)` matches `p_v=p_u g`, and the associated-bundle convention gives the cotangent line in the ineffective-descent example. The non-quasi-compact example's finite-presentation claim is valid once its dimension is fixed: the morphism is affine and locally of finite presentation, hence quasi-compact, quasi-separated and finitely presented.

The parent subsequently added the opened holomorphic comparison, an EGA citation and the normal-neighborhood transition correction with its short proof. Those additions are not represented as part of this earlier reading. A full revised expert pass and a distinct newcomer pass are recorded below when actually completed.

## Revised expert pass

The entire revised717-line TeX and complete bibliography were reread in contiguous untruncated chunks, from **23:12:17 UTC** through the **23:12:56 UTC** clock check. These were stable before and after the read:

- TeX: `9d88b82d327fc7eafb2f23aa04ae2dbada76dcb7cdcca7f0910a58fb30564f00`.
- Bibliography: `760b629e49f8dce35638287f5aff767101614f039258d306594887b3c003841a`.

**Mathematical outcome: PASS.** All11 numbered units were read: Theorems A–C, Remark1.1, Lemmas3.1,3.2,5.1 and Examples6.1–6.4, with every printed proof and all surrounding text. The dimension-one hypothesis and left-coaction tensors were corrected consistently. The finite-type version of C concludes the associated construction without asserting finite presentation; A retains finite presentation, and B has no such finiteness restriction. The proofs of both zero cases remain complete.

The new Lemma3.2 exactly corrects the original printed transition description. Its quotient-ideal identity and the `k[t], n=m=1` counterexample were checked against the independently opened original p.6. This is a scoped published-source correction, not an issue with the other principal-parts inputs. The added EGA citation supports nonseparated-scheme locality. The added holomorphic paragraph matches the opened original arXiv definitions and equivalence proofs; final journal theorem numbering was separately verified by the parent, not falsely attributed to this auditor. The centered-chart sentence agrees with the universal translation construction and the sign of the overlap equation.

The abstract and closing still accurately describe source-aware same-model review and a not-yet-completed independent reconstruction. They do not claim completed blind verification. The eventual independent proof remains unopened by this auditor.

## Newcomer pass

A separate complete reading was made of the built PDF's extracted text, rather than merely rereading selected source patches. Extraction and version check occurred at **23:13:52.270329 UTC**. All543 lines were then read in four untruncated contiguous chunks, including title, abstract, every definition, statement, proof, scope paragraph, method disclosure and all references, finishing at the **23:15:50 UTC** clock check.

- PDF: `f5db312631d3808a623d0d37fc45531949a34082ad43cc7cb9a038091b795965`,10pages; hash unchanged at the end.
- Complete extracted text: `work/paper13_ega_newcomer_text.txt`, SHA `d04c489ca785114ee62f0b7fa6265ce7e24d44a9a6d63a4e8ee840e19294d37b`.

The reading treated the reader as a postgraduate algebraic geometer approaching this construction for the first time. The roles of fixed order, formal locality, finite type, quasi-compactness, augmented coordinates and effective descent are separately stated and exemplified. The action convention is introduced before its use; the proof explains why an étale chart is not inverted on a Zariski neighborhood. The archive's selected-category scope and unsigned hand are preserved. All new EGA and holomorphic-comparison material was included in this pass.

**Exposition outcome: PASS with one small wording repair.** In Example6.1, the sentence immediately after an algebra endomorphism is introduced says "Its square is zero". The intended subject is the image `b+at`, not the endomorphism under composition. The parent was asked to write explicitly that the image `b+at` has square zero. This resolves a pronoun ambiguity without changing the argument. An optional clarification was also suggested: describe the formal completion in the formal-locality definition as the inverse system of augmented principal-parts neighborhoods, to make its already valid nonseparated meaning immediate.

This is a complete **PDF text** reading. The auditor has not inspected all paper page images and does not claim the parent's visual-layout check. No new mathematical failure was found.

## Final targeted confirmation

At the **23:23:32 UTC** clock check, the final targeted source candidate was
`67ea5c51711909bda24cac968686f46590a3f7697e6d969a50b3bfc4bb6e82e7`, with unchanged bibliography
`760b629e49f8dce35638287f5aff767101614f039258d306594887b3c003841a`.
The formal-locality definition, complete revised augmentation example/proof, abstract and complete method/availability paragraph were read.

The explicit square-zero wording is correct. The additional inverse affine actions also have the correct variance for algebra composition: if the algebra substitutions are `(a,b)` and `(c,d)`, their product has coefficients `(ac,d+cb)`. The maps `v -> a^(-1)(v-b)` compose in that order to the inverse affine action for this product. The inverse linear action has the same augmented restriction, and the translation subgroup still acts nontrivially only in the first action. Extension of structure group therefore applies literally to the algebra-frame torsor. No new computation is necessary; the general formula checks the convention, and the earlier dual-number certificate remains consistent.

The final verification disclosure distinguishes the original statement-only reconstruction from its later source-supported audit. The parent reported having read the entire sealed578-line original and separate318-line audit, together with their exposure manifest and computations. This auditor checked the wording against that reported status but did **not** inspect either sealed proof file. The disclosure makes no claim of human or formal verification, and the abstract remains consistent with it.

One last small correction was requested to the optional completion explanation: it should say that the completion is **encoded by the inverse system of augmented principal-parts algebras**. The corresponding closed neighborhoods as schemes have the opposite transition direction. This refines the auditor's earlier optional wording and introduces no new mathematical hypothesis. Confirmation at the corrected final hash follows when observed.


At **23:24:51 UTC**, the corrected sentence was actually reread and the final source hash independently measured as `deec4c88e54c9139a8a7bcbdd3146226620614a02a0d5b8d6d6068f3fff6ac13`. The bibliography remained `760b629e49f8dce35638287f5aff767101614f039258d306594887b3c003841a`. The inverse-system wording now names the algebras and has the correct variance. **Final targeted outcome: PASS, no remaining reviewer correction.** This confirmation covers the listed source changes after both whole readings; it is not a new whole-PDF or page-image inspection. Final build and page inspection remain the parent's separate records. No blind proof was opened and no next manuscript was begun.
