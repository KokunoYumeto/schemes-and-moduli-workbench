# Fresh primary-source follow-up — paper 01, hexagon:2611.01497 v4

Worker: `/root/trace_source_audit`. This record concerns only the first audit paper, *Lidskii’s trace formula follows from Grothendieck’s 1956 theory of Fredholm determinants*. Fresh retrieval occurred on 2026-12-06 at 23:53:34–23:53:49 UTC; direct page inspection and this record continued into 2026-12-07. Exact runtime model, mode and reasoning-effort metadata are not exposed by the worker tools. No manuscript file was modified by this worker.

## Result and evidence status

The five previously inaccessible or incompletely extracted primary witnesses were freshly downloaded, opened as PDFs, and checked at the requested passages. The checks below use actual rendered pages. Prior repository receipts supplied URLs and hashes only; neither those receipts nor the recovered review served as mathematical evidence. No new mathematical error in the corrected paper was established in this pass. This closes the five access/locator gaps listed below, with the stated scope. It does not declare the paper or its complete bibliography finished.

| Earlier source gate | Fresh result | Exact surviving limit |
|---|---|---|
| PTT Chapter II pp.13–22 inaccessible | Closed for the inspected fourth printing: all ten pages and the copyright/printing page inspected | The 1955 first printing has not been collated. No assertion about every page of every printing is supported by this pass. |
| Metric Résumé original pp.53–54,77 inaccessible | Closed: the original-page facsimile images inspected | Only the cited local passages were checked here; no claim about the entire work follows. |
| Montpellier cote1 target leaves unavailable | Closed for PDF pages027–031,036,071,079–080,111–112 | Two overwritten exponents on PDF112 remain uncertain; the reconstruction does not settle the ink. These images do not date the mathematical leaves. |
| Lidskii1959 original pp.485–487/endnote inaccessible | Closed: all three original pages inspected | The receipt date does not date the added endnote. Its statement concerns when the cited facts became known to the author. |
| Bourbaki91 formula(10) lost in extraction | Closed: original p.378 formula inspected, with pp.377,383,384 context | Final text bears June1957; its wording cannot all be dated to the March1954 lecture from these pages alone. |
| Brown original proof/topology | Unchanged: not retrieved or read in this pass | Original-source topology remains explicitly unverified. Any prior indirect support must retain its indirect status. |

## Retrieval provenance and output hygiene

A filename/metadata search found 39 PDFs among restored inputs under `/tmp/complexity_joint_inputs`; no target original was found there. Targeted searches of available text/Markdown/JSON/HTML likewise found no provenance-bearing transcription of the requested passages. This was not a full content review of all39PDFs. No later audit paper was opened for mathematical review.

GitHub download receipts were freshly fetched from `KokunoYumeto/schemes-and-moduli-workbench`, `work/WB-0038/v1/checks/records/`:

| Receipt | Git blob | Metadata used |
|---|---|---|
| `VOL_III_D_SCHEMES_14_Groth1955_PTT_1966_download.json` | `3cd86893653ed85aff6e94510d8933cb9a9a5ceb` | PTT URL and earlier hash |
| `VOL_III_D_SCHEMES_14_Groth_metric_Resume_download.json` | `5688f731ce727b316825facf510f42890cd74eb9` | Résumé resolved URL with `/pt_BR/` and earlier hash |
| `VOL_III_D_SCHEMES_14_cote1_download.json` | `42b2df168645dbb518913cf9b506d0ab1c5c1e84` | Montpellier URL and earlier hash |

The first runner stopped at an unavailable Python `requests` import before making a network request. This is recorded in `primary_source_followup/runner_preflight.json`; it is not an HTTP-access failure. Standard-library urllib streaming retrieval then succeeded for all five PDFs with status200 and PDF magic. The first three fresh hashes exactly match the repository receipts.

| Source key | Fresh requested URL | Bytes | SHA256 |
|---|---|---:|---|
| `ptt` | <https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/PTT.pdf> | 14828598 | `85b3ba9324fbadcd41c55090a20e7fdf3e886318c838aff2311ea78755ea2802` |
| `resume` | <https://revistas.usp.br/resenhasimeusp/pt_BR/article/download/74836/78406> | 10335265 | `0df8f46ce6e78cb363cc94008aef6e0ee0bb83d52b3d4a938d64bdc8531e9ca2` |
| `cote1` | <https://grothendieck.umontpellier.fr/1.pdf> | 84267714 | `38a9610e2a9227201f1bc162a28f2a2ac20951406bba7c9ccf507553f53e71e3` |
| `bourbaki91` | <https://www.numdam.org/article/SB_1951-1954__2__377_0.pdf> | 719114 | `ca61839faf28e7151cbe7ac9ec76d0009b42616c02fd252d2a200f9a70695999` |
| `lidskii1959` | <https://archive.org/download/rossiiskaya-akademiya-nauk-doklady_1959-03-21_125_3/rossiiskaya-akademiya-nauk-doklady_1959-03-21_125_3.pdf> | 17991972 | `4521cbb2c8b757a8eed1ee9cf121c2f22b75d65c4c1a2d929d2f104e88d6fbaa` |

The Lidskii request resolved to <https://ia600500.us.archive.org/9/items/rossiiskaya-akademiya-nauk-doklady_1959-03-21_125_3/rossiiskaya-akademiya-nauk-doklady_1959-03-21_125_3.pdf>. The other four resolved to their requested URLs. Per-source JSON receipts and `access_round_01.json` contain timestamps, byte counts, status, requested/resolved URLs and hashes. No new search-service citation IDs were issued for the executor downloads; the URLs and receipt hashes identify this fresh evidence.

All external PDFs, source-page extracts, rendered images and extracted external text are under `/tmp/paper1_primary_followup/` only. Output contains the worker’s own notes, receipt metadata and `checked_page_manifest.json`, not copied external pages or source text. The manifest records hashes and the exact original-PDF-page selection for temporary extracts. Temporary extract paths are evidence-working paths, not promised delivered files.

## PTT — exact fresh checks

The downloaded PDF has382pages. Its title page is PDF2; PDF3 identifies copyright1955 and fourth printing1966. Original Chapter II p13 is PDF214, and pp13–22 map consecutively to PDF214–223. Each of these ten pages was visually inspected. PDF230/original29 and PDF240/original39 were additionally viewed while establishing the offset; they are not used to extend the claim below.

| Original locator | Freshly read content and manuscript applicability |
|---|---|
| II §1 no4 p13 | The determinant expansion has linear coefficient minus the nuclear trace; the zero/eigenvalue correspondence includes multiplicity. The Hilbert assertion gives order at mostp and genus zero forp≤1. This directly supports the manuscript’s description of a printed Hilbert genus-zero assertion. |
| p14 | The corollary invokes the preceding Hilbert result. The subsequent lemma proof controls the appropriate Schatten power through a matrix factorization. The page then starts Proposition1 on compositions. |
| pp15–16 | Proposition1 factors the composite through Hilbert-space matrices and uses the preceding Hilbert conclusion. Its first corollary states genus zero and the trace identity for the composite; the proof explicitly compares the determinant’s linear coefficient with its zeros. |
| pp16–17 | Theorem4 states the general locally convex p-summability result and the genus-zero conclusion forp≤2/3. Its proof uses determinant coefficient estimates and the preceding matrix lemma. |
| p18 | Formula(7) retains the linear exponential containing the nuclear trace. Under summable eigenvalues the next display writes the residual exponent as the difference between nuclear trace and eigenvalue sum. Thus this displayed general canonical product does not itself remove that residual term for all trace-class Hilbert operators. |
| p19 | The corollaries give the product and trace identity in the stated2/3-summable setting, then discuss zero-spectrum and faster-decay cases. |
| p20 | The open question concerns the general situation with summable eigenvalues, in the surrounding general Banach/locally convex discussion. Remark4 begins its definition of unordered eigenvalue sequences. |
| p21 | Remark4 defines the unordered p-summable metric space and separately the intersection over larger exponents. The Hilbert continuity assertion targets the p-summable space itself. In particular its stated range includesp=1. The Banach-space continuity discussion reduces to this Hilbert assertion; no proof of that Hilbert assertion is supplied on this page. |
| p22 | The opening lines finish Remark4; the page then begins no5 on magnitude. |

**Assessment:** the corrected manuscript’s local account of the printed assertions and proof dependencies is supported. In the p=1 metric, the elementary estimate on differences of sums used in the manuscript applies to the actual asserted target, rather than only to an intersection of weaker summability spaces. This source check establishes what these pages assert and how their local proofs depend on earlier assertions. It does not certify the full proof history, first-printing wording, or any uninspected portion of the memoir.

## Metric Résumé — original pagination

The PDF has80pages. PDF54 bears original page53, PDF55 bears54, and PDF78 bears77. These three pages were visually inspected.

| Original locator | Fresh check |
|---|---|
| §3 no6 p53 | The sequence denoted rho is defined by the decreasing eigenvalues of the positive modulus `(u* u)^(1/2)`, with multiplicities and zero-padding. The displayed norm description therefore uses those singular values. |
| Theorem5 p54 | Part1 concerns Hermitian operators and characterizes nuclearity by compactness and summable eigenvalues, with the corresponding norm formula. Part2 treats an arbitrary operator through its modulus. The page then gives the Hilbert–Schmidt norm/trace identities and the estimate for a product of two Hilbert–Schmidt operators. |
| Note8bis p77 | The displayed inequality compares the sum of singular values of a product with the paired singular-value sum of its factors. The text discusses Hilbert-space duality, Weyl’s convexity method and a possible use for traces on more general involutive algebras. |

**Assessment:** the manuscript’s exact descriptions of these local results are supported. These pages display the stated modulus, Hermitian and singular-value results; no full trace formula for an arbitrary nonnormal trace-class operator is proved in the inspected passage. This is a bounded reading of the passage and makes no assertion excluding further mathematical deductions using additional arguments.

## Bourbaki91 — formula(10) directly inspected

The PDF has9pages. Original pp377,378,383,384 are PDF2,3,8,9 respectively; all four were inspected. Formula(4) on p377 identifies the first determinant coefficient with the trace. Formula(10) on p378 identifies the determinant coefficients with elementary symmetric eigenvalue expressions. Section4(c), p383, states the Hilbert genus-zero product, includes eigenvalue multiplicities and summability, and expressly extends formula(10). Consequently its degree-one identity is precisely the trace identity described by the manuscript.

The image of formula(10) visibly uses `alpha_k` on the left while the last index on the right is typeset with `n`. The surrounding coefficient expansion and the first coefficient identification determine the intended elementary-symmetric indexing; this source typographical inconsistency does not affect the degree-one identity relied on by the paper. No correction to the manuscript’s mathematical claim is required on that account.

The opening page bears March1954; the last page bears June1957. The local historical statement about the final text is supported. Dating every sentence to the lecture would go beyond the evidence.

## Lidskii1959 — original three-page note

The downloaded issue has236PDFpages. Printed485–487 are PDF21–23, verified from the page images. All three pages were inspected.

Page485 sets the discussion in a separable Hilbert space, defines the trace class through the complex span of trace-class self-adjoint operators, and states Theorem1 for the trace/eigenvalue identity without a normality restriction on the operator. Page486 describes the determinant’s reciprocal-eigenvalue zeros with multiplicities and a minimal exponential type argument yielding genus zero. The corrected paper supplies its own reduction from a general Hilbert space to the separable reducing subspace, so the extension beyond the original separable setting is not being assigned verbatim to Lidskii’s printed statement.

On p487 the final mathematical discussion points to Weyl’s work in reference11; its footnote directs the reader to Grothendieck’s memoir in reference12. The next sentence states that the relevant facts became known to the author after the work was prepared for press. The receipt line reads23XI1958. Reference11 is Weyl, PNAS35(1949); reference12 is Grothendieck, MemoirsAMS16(1955).

**Assessment:** the manuscript’s contemporary-pointer claim is supported. For maximum literal precision, the endnote concerns the author’s knowledge of the facts, rather than explicitly narrating when he acquired or read each cited work. The receipt line does not establish a date for the endnote, and neither paragraph identifies the Montpellier leaves or a particular proof in the memoir.

## Montpellier cote1 — page convention and exact inspection scope

The PDF has150pages, comprising a cover and149numbered archive pages. In the manuscript the word “scan” matches the **one-based PDF page number**, not the archive footer: scan111 is PDF111/footer110; scan112 is PDF112/footer111. The corner formulas likewise occur at PDF31/footer30 and PDF36/footer35. The numbering convention should be retained explicitly in the review record.

Directly inspected requested PDFpages:027,028,029,030,031,036,071,079,080,111,112. PDF113 was additionally inspected to establish that the following page begins a different sequence-growth discussion. Larger rendered crops of the reduction on071 and the majorant/rotation/sector/product expressions on111–112 were also inspected. The following is the worker’s reading of selected mathematical content, not a diplomatic transcription of every difficult or cancelled word.

| PDF scan / archive footer | Fresh observed content | Applicability and limit |
|---|---|---|
| 027 /26 | Projection-infimum formulas for decreasing singular-value/rearrangement data, followed by corollaries | Establishes the rearrangement setting of the subsequent determinant definitions. |
| 028 /27 | A determinant is written as an exponential integral of the logarithm of the decreasing singular-value function; surrounding adjoint/modulus and scalar formulas are visible | Supports the manuscript’s identification of the rearrangement formula. General infinite-trace readings remain mathematical interpretations tested by its explicit examples. |
| 029 /28 | Scalar cases and a displayed Proposition8 with adjoint invariance, multiplicativity and the value at1; finite-corner discussion follows | Supports the identified product-law claim and finite-corner argument. Numerous cancellations are visible and are not silently restored. |
| 030 /29 | Proposition8 is restated; the proof invokes continuity to pass to finite-corner support; lower polar-decomposition calculations contain cancellations | The continuity invocation is visible. This worker does not claim that every nearby handwritten topology qualification was legibly resolved. The manuscript’s trace-norm counterexample independently tests the specific continuity claim it formulates. |
| 031 /30 | A corner-supremum formula is displayed with a trace-at-most constraint | Matches the formula tested by the paper’s positive-scalar example. |
| 036 /35 | A related corner-supremum display uses a strict trace constraint | Matches the strict-constraint variant tested in the paper. |
| 071 /70 | Hilbert determinant/eigenvalue and trace formulas are displayed; the following text proposes reduction to the positive Hermitian case | The reduction is announced on this page; its implementation is not written out there. This is a statement about this page, not every leaf of the archive. |
| 079 /78 and080 /79 | Preliminary determinant/eigenvalue calculations bear extensive crossings-out; upper material on079 also contains coefficient/determinant majorants | The manuscript’s description of cancelled working material is supported. Cancellation alone gives no mathematical verdict on the displayed assertion. |
| 111 /110 | A coefficient-majoration proposition, a literal summation sign where a genus-zero product is needed, a linear exponential factor, and a rotation written with beta divided by its modulus | Supports the source references for the manuscript’s reconstructed product-majorant and conjugate-rotation corrections. |
| 112 /111 | The sector half-width range visibly extends from pi/3 toward pi; a triple rotated product and a cubic-product expression follow | Supports the sector correction. The exponent in the third rotated factor and the exponent of the leading monomial are overwritten/uncertain; the mathematics requires the values stated in the paper, but this pass does not settle those two ink readings. |

**Assessment:** the cited leaf locations and the local calculations to which the manuscript responds are now directly checked. The coefficient counterexample, rotation identity, sector coverage and corner counterexamples were independently checked in the main mathematical audit; the present task adds primary-source applicability. It does not infer a date from the cover, interpret cancellation as falsity, or claim a complete transcription of all manuscript prose.

## Records available for parent integration

- This record: `records/PRIMARY_SOURCE_FOLLOWUP.md`.
- Fresh network evidence: `records/primary_source_followup/*_access_01.json` and `access_round_01.json`.
- Runner preflight: `records/primary_source_followup/runner_preflight.json`.
- Source and selected-page hashes/mappings: `records/primary_source_followup/checked_page_manifest.json`.
- Actual external files and temporary checked-page extracts: `/tmp/paper1_primary_followup/` only; excluded from output.

The parent’s review/source matrix can replace the five prior access/locator-pending statuses with the scoped fresh checks above. Brown’s original topology verification, first-printing collation and the dating/circulation of the undated cote1 mathematical leaves remain outside what this pass establishes. The two overwritten cote1 exponents retain explicit ink uncertainty. Source gates already supported by earlier direct checks were not redundantly reopened here.
