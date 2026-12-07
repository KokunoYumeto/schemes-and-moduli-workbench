# Grothendieck 1956: whole-article check of the attribution sentence

## Decision

**The targeted source gate passes within the exact article examined.** A continuous read of the complete article supports treating the manuscript's particular three-step argument as an argument supplied by the manuscript. I did not identify that three-step proof, or a displayed general trace-class Hilbert trace/eigenvalue-sum theorem, anywhere in the article. This is a report of what was inspected and found, not a claim about every Grothendieck publication, printing, manuscript, or possible deduction from his results.

No additional mathematical error in paper 1 is established by this check. The original sentence is defensible when “the deduction” refers to the three steps immediately following it. Making that referent explicit would improve its historical precision. The article does contain trace-related deductions, recorded below; its contents must not be summarized as having no trace formula or no deduction involving traces.

## Responsibility and scope

- Worker: `/root/prompt_requirements`.
- Model: GPT-6 Astra Pro. The environment is ChatGPT Work; a separate product mode and the exact reasoning selector are not exposed to this worker.
- Record date: 2026-12-07, Europe/Berlin. Closure clock observed at 2026-12-07 00:03:15 UTC (01:03:15 Europe/Berlin).
- Check type: fresh primary-source read and targeted attribution/dependency check. It is not a recovered-memory-only check.
- Paper: `hexagon:2611.01497v4`; target `v4:paper`, with the source dependencies of Theorem A relevant.
- Requested target: original TeX line 145 and the nearby explanatory argument; the related sentence at original lines 479–480 was also compared.
- No manuscript was edited, no later paper was opened, and no other worker's files were modified.

The original source inspected for the target sentence is
`/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/01_2611.01497v4/source/lidskiis_trace_formula_and_the_fuglede_kadison_determinant.tex`.
Its established SHA-256 is `e8baf5986113a60cc02fca79d4c17823836660a73c2a685ca6959936ff707764`.

## Primary-source identity and access

A. Grothendieck, *La théorie de Fredholm*, Bulletin de la Société Mathématique de France **84** (1956), 319–384.

Primary URL: <https://www.numdam.org/article/BSMF_1956__84__319_0.pdf>.

The PDF was downloaded from this URL to `/tmp/trace_groth1956_source/BSMF_1956__84__319_0.pdf`. The local text was extracted with `pdftotext -layout`; this was the text read continuously. A separate web PDF extraction was used for supplemental concordance, not as a substitute for the full read. No full article text or page image is included in this deliverable.

| Item | Exact observation |
|---|---|
| PDF bytes | 5,639,843 |
| PDF SHA-256 | `ed38ba04cb7b00848a9e4fa73860efaae76b64873c15aa8a26cd5715d713f9f1` |
| PDF extent | 67 pages: one NUMDAM cover plus printed pp. 319–384 |
| Extracted text | `/tmp/trace_groth1956_source/BSMF_1956__84__319_0.layout.txt` |
| Text bytes / whitespace words | 162,918 / 24,653 |
| Text SHA-256 | `4db8fe9827f803e9625111c7da26283ff568bf298fc11cee45899fcd217cb631` |
| Page mapping | Printed page = one-based PDF page + 317, for PDF pages 2–67 |

The PDF has a machine-readable OCR layer. That layer has spelling and formula-recognition defects. The read therefore supports a whole-article textual finding, supplemented by the visual checks below; it does not claim that every scanned symbol on all 66 article pages was separately transcribed and verified. `pdfinfo` identified the expected 67-page, unencrypted PDF; its annotation-destination warning did not prevent extraction or rendering.

## Exact continuous read coverage

Every nonempty extracted page was read, including the cover, footnotes and bibliography. The following completed ranges partition the PDF. An initially truncated attempt at pp. 359–366 was not counted; those pages were subsequently read in the two complete four-page ranges shown here.

| Printed range | One-based PDF range | Read method |
|---|---:|---|
| Cover; 319–326 | 1–9 | Complete local extracted text |
| 327–334 | 10–17 | Complete local extracted text |
| 335–342 | 18–25 | Complete local extracted text |
| 343–350 | 26–33 | Complete local extracted text |
| 351–358 | 34–41 | Complete local extracted text |
| 359–362 | 42–45 | Complete local extracted text |
| 363–366 | 46–49 | Complete local extracted text |
| 367–370 | 50–53 | Complete local extracted text |
| 371–374 | 54–57 | Complete local extracted text |
| 375–378 | 58–61 | Complete local extracted text |
| 379–382 | 62–65 | Complete local extracted text |
| 383–384 | 66–67 | Complete local extracted text |

Supplemental text searches covered trace, eigenvalues, sums/products, nilpotence, minimal type, genus and Lidskii-related spellings. Search absence was not used as the basis for the conclusion. Formula-rich passages at pp. 331, 347–348, 350, 375 and 383 were reread in extracted text and inspected as rendered primary-page images at 125 dpi.

## Positive findings that constrain the attribution

| Printed locus | Material actually present |
|---|---|
| I §1–§3, pp. 327–331 | Rank vanishing, trace normalization, finite-dimensional eigenvalue coefficient identity (6), and finite-rank restriction. |
| II §2, pp. 346–348 | Continuous coefficient/minor extensions, coefficient bounds, and the Hilbert constant `k_n=1`. |
| II §3, pp. 350–353 | Determinant/exponential-trace identity (2), local logarithm formula (3), square-zero lemma, and invariant-block trace/determinant identities. |
| II §4, pp. 354–363 | Invertibility/zeros, algebraic multiplicity, local spectral splitting, and resolvent calculations. |
| II §5, p. 369 | Zero/multiplicity statement in the locally convex setting. |
| III §1–§2, pp. 373–375 | Integral determinant coefficients. |
| III §3, p. 383 | Order-zero determinant assertion for nuclear spaces, referred to the memoir. |

Two exact specializations identify actual trace deductions. At p. 331, taking `n=1` in (6) and using `a_1=Tr` gives the finite-dimensional trace/eigenvalue identity. At p. 375, taking `n=1` in (4) gives `a_1(K)=∫K(s,s)dμ(s)`, hence the kernel diagonal trace identity under that section's assumptions.

These observations preserve the positive content of the primary source. No claim is made here that the order-zero assertion on p. 383 has no further consequences; its referred proof in the memoir is outside this particular source check.

## Exact interpretation of the manuscript's sentence

The source sentence under review is the user-supplied manuscript's:

> These inputs are all printed in 1956; the deduction from them is not, and we do not attribute it to the article.

Its immediate referent is the subsequent argument: finite-rank tail control yielding arbitrarily small exponential growth, the zero-free logarithm argument for a quasinilpotent operator, and passage through the closed span of the nonzero generalized eigenspaces and the resulting quotient. The complete read found the cited ingredients and other trace calculations, but did not find this composite proof printed in the article.

There is a point requiring care in interpreting the source. Pages 347–348 extend the coefficient/minor identities of Chapter I by continuity. The finite-dimensional hypothesis immediately preceding I §3 (6), p. 331, remains visible in the original page. The inspected text does not display a passage from that finite eigenvalue sum to an absolutely convergent sum over every trace-class Hilbert operator, nor does it display the three-step route just described. This observation does not deny any valid implication between the source's identities and the manuscript's conclusion.

For the finite-rank restriction mentioned above, the exact elementary map is as follows. For a finite-rank operator `T`, set `F=ran(T)`. This is a finite-dimensional invariant subspace. With a linear complement, the operator has block form `[[T|F, B],[0,0]]`. Its finite-rank trace is the trace of the finite block. For a nonzero scalar `λ`, the complementary block of `T−λI` is invertible, so the nonzero generalized eigenvalue data are those of `T|F`. Thus the finite-dimensional specialization does apply to the finite-rank case; no unproved identification of the two cases is needed.

The scope of this conclusion is the particular NUMDAM article, printed pp. 319–384. It does not date a proof in another source, decide a priority question, or infer what Grothendieck knew. The source worker's separate historical retrievals are outside the work certified here.

## Manuscript handling and adopted wording

**No new mandatory mathematical correction is requested.** The original v4 sentence was defensible with the documented referent above. The parent adopted the following scope-explicit wording in final v5; I have now checked its exact text against the actual TeX at lines 145–146:

> These inputs appear in the 1956 Fredholm article. The three-step proof that follows is supplied here; we do not attribute that proof to the article.

The adopted sentence identifies the exact article and proof while avoiding a possible reading about everything printed during the calendar year 1956. It is a wording clarification, not an additional mathematical finding or a claim that the theorem has no antecedent. The actual final TeX was freshly hashed as `fd6f1dd147b7fa2039faf7ec93b489e37852ac7e0e5b7e86062914764d7f4373` (47,068 bytes). The corresponding hunk in `FINAL_SOURCE_CLARIFICATIONS.diff` was read and agrees with this text.

The related original sentence at lines 479–480 already names the finite-rank tail, zero-free logarithm and quotient step. Its source-scope claim is supported by this full read. The parent made the manuscript amendment. This worker's fresh confirmation covers the attribution sentence and its primary-source basis; the separate final literal referee and PDF review are recorded by the responsible source worker.

## Visual inspection receipts

All six images below were actually opened and visually inspected. They remain temporary source material in `/tmp/trace_groth1956_source`; they are not included in the paper deliverable.

| Printed page | PNG bytes | PNG SHA-256 |
|---:|---:|---|
| 331 | 174,619 | `4db26781ff5bfcbd6b0b34dd950782596b580dc7dc9cedf9efafafcbd0cf98c9` |
| 347 | 165,510 | `0990474444ddb19d8335f1a8da4c2f9959ec31685e9a0e6131287b927edfa33f` |
| 348 | 185,665 | `5a71fa94d605655d7080f224cb4a593bf204e8a3ee86989539dd0fef866de715` |
| 350 | 166,409 | `0a636790a4947394d20ff20f63a215593fb638ff72a651762fa25f9aba087ec0` |
| 375 | 175,324 | `bc2f71041e8480dabc2422e29acc28daa22a5296ab126aeaf4616ecb61212455` |
| 383 | 230,748 | `f9dea71a4411f088d8938df0859cba40c3297ee8bfdb72baa651afa00e89831c` |

The inspected formulas and qualifiers agree with the readings recorded above. The screenshots establish the decisive finite-dimensional qualifier, the continuity language, the Hilbert constant, the determinant/trace identities, the integral coefficient, and the scope of the final order-zero assertion. They do not constitute a visual check of the manuscript PDF or of other historical sources.

## Suggested audit event

For parent consolidation, the applicable event has statement `v4:paper`, date `2026-12-07`, who `/root/prompt_requirements; GPT-6 Astra Pro; mode/reasoning selector not exposed`, and type `used and rechecked in this run`. Its outcome should state that all printed pp. 319–384 were read from the exact primary PDF, the specific three-step-proof attribution is supported within that article, and actual trace-related source deductions were retained. The final v5 attribution wording was also freshly checked at the final TeX hash recorded above. This record itself does not change `CHECK_EVENTS.tsv`, `REVIEW.md`, manuscript source, or closure status.
