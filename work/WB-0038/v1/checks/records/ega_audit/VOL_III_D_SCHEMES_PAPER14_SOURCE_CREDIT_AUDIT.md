# Paper XIV: trace and determinant source audit

## Status and exposure

This is an incremental source-aware audit, saved at 2026-11-29 23:38:50 UTC. It is not a manuscript, a priority claim, or a complete literature clearance. The auditor is GPT-6 Astra (OpenAI), ChatGPT Pro mode; the effort setting is not exposed. No future independent reconstruction has been opened. No central inventory or manuscript has been changed.

All 964 lines of the five requested return files were read in contiguous, untruncated outputs: geometry_H.tex (734), algebra_history_Lidskii.tex (36), algebra_history_dating.tex (27), algebra_history_1951_insertion.tex (10), and unresolved.tex (157). A statement that the earlier return inspected a primary source is not counted as a primary-source inspection by this auditor. Current primary openings and remaining gates are listed below and in the companion literature log.

Source directory: source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/.

| File | SHA256 |
|---|---|
| geometry_H.tex | 4013b197c0166d8451ab76f6d2b8e843f791a8fd69aa63cd27ca8664347ff290 |
| algebra_history_Lidskii.tex | b72dfe807d144f72aed70c40e4df525761a8506a30977ae7983dba7874dfc40c |
| algebra_history_dating.tex | d5e4cb0f2982c8a7cc32e6f411165f313143547180183c920596a532248fed4f |
| algebra_history_1951_insertion.tex | c6ebfac26b81ef70a4c1dccc1a9c8c399fcf970d10098e0d9f5e73a06bf8ce80 |
| unresolved.tex | 4cfa73c95d60f101fcfd9028b32e816c9ae052586ce567eecfabf742ed0318d6 |

## Mathematical scope and initial verdict

The Hilbert-space Fredholm product/trace theorem is an established theorem, not a new result of the return. Its entire-function route is already explicitly attributed by the return to Simon (1977), Theorems 3.4, 4.1, 4.2 and Corollary 4.3. The return's historical reconstruction from the 1956 Fredholm foundations has a different purpose: identifying sufficient older inputs and repairing archival proof steps. A reconstruction using 1956 inputs does not establish that the complete proof was printed in 1956 or that an undated archival sheet predates Lidskii.

The principal mathematical extension requiring a precise prior-literature comparison is the following. Let M be a von Neumann algebra with a faithful normal semifinite trace tau, and let J=M intersect L1(tau). For every A in 1+J, define Delta(A)=exp(tau(log|A|)), allowing the value zero when the negative logarithmic integral is infinite. The positive logarithmic integral is finite. The return asserts adjoint invariance and multiplicativity on all of 1+J, including noninvertible elements. Its proof uses the already known invertible determinant together with normalized logarithmic regularization and a separate zero-propagation argument.

After a full proof reading and a direct mathematical attack, no gap has been found in that extension argument under the stated domain hypotheses. This is a source-aware proof check, conditional only on the cited known invertible theorem; it does not certify novelty or that Brown (1986) lacks the full extension. Brown's original Section 1 is still unopened.

## Check of the all-elements extension

1. **Definition.** A=1+K with K in J gives A*A-1 in J. The identity |A|-1=(A*A-1)(|A|+1)^(-1) puts |A|-1 in J. The scalar bound log-positive(s) <= |s-1| makes the positive part integrable. Thus the extended logarithmic trace is defined without an infinity-minus-infinity convention.

2. **Normalized regularization.** For positive C with C-1 in J, use f_delta(s)=log((s+delta)/(1+delta)). This function vanishes at 1, so its trace makes sense even when tau(1) is infinite. The resolvent identity gives the trace-norm Lipschitz bound delta^(-1)||C'-C||1 for f_delta. On s<=1, log(s)<=f_delta(s); on s>=1, log(s)-f_delta(s)<=delta(s-1). These bounds prove upper semicontinuity of the extended logarithmic trace in trace norm. For positive D with D-1 in J and finite logarithmic trace, concavity of log, first with both operators normalized away from zero, gives convergence of tau(log((C+epsilon D)/(1+epsilon))) to tau(log C). The case tau(log C)=-infinity follows directly from upper semicontinuity. No subtraction of scalar multiples of tau(1) is made.

3. **Adjoints.** Polar decomposition identifies the nonzero spectral measures of A*A and AA*. Their kernel projections have finite trace. Equality of the traces of A*A-1 and AA*-1 follows from the cyclic trace identity for K*K and KK*. The absolutely convergent nonzero spectral integrals of s-1 agree; hence the kernel traces agree too. The logarithmic traces therefore agree, including the value minus infinity. An unproved zero-index assertion is not needed.

4. **One invertible factor.** Let A_epsilon=((A*A+epsilon 1)/(1+epsilon))^(1/2). It is an invertible element of 1+J. For invertible B in 1+J, |A_epsilon B| squared is (B*A*AB+epsilon B*B)/(1+epsilon). The regularization lemma, with D=B*B, passes the known invertible multiplicativity to arbitrary A and invertible B. Adjoint invariance supplies the other order.

5. **Zero propagation.** Suppose tau(log(B*B))=-infinity. Put C=B*A*AB, D=B*B, and c=max(1,||A|| squared). Then C<=cD. The spectral projection P=1_[0,1/(2c)](D) has finite trace because D-1 is trace class. The negative logarithm of D is integrable outside P, since -log(s) is bounded by a constant times 1-s on [1/(2c),1). Thus the compressed logarithmic integrals of cD+eta tend to minus infinity. Operator monotonicity of log gives the same upper bound for the compressed integrals of C+eta. If log-negative(C) were trace integrable, these compressed integrals would have a finite limit, a contradiction. This proves Delta(B)=0 implies Delta(AB)=0. The standing hypothesis A in 1+J remains essential to the determinant's domain; the phrase 'A bounded' inside this estimate is not a separate theorem defining Delta(AB) for every bounded A.

6. **Two arbitrary factors.** If Delta(B)=0, use the preceding step. Otherwise D=B*B has finite logarithmic trace, so the same regularization identity applies even when B is not bounded below. The one-invertible-factor identity passes to the desired product formula.

The invertible path argument in the return is a proof of a known result. Once the exact published HKS result is cited, that argument should not be presented as a new theorem or unnecessarily reproduced. The new paper may give the normalized extension deduction with explicit known-input credit, while leaving the historical priority of the extension open until the original predecessor is inspected.

## Decisive primary-source comparisons completed

**Hochs, Kaad, and Schemaitat (2018).** The final publisher PDF was downloaded from MSP. Printed page 205 (PDF page 14) was read completely. Proposition 7.5 has three clauses: multiplicativity on the relevant invertible group, conjugation invariance, and the exponential formula for a trace-class exponent. Proposition 7.6 gives exp(tau(log|g|)) for invertible g in 1+J, with its full short proof. The final text explicitly identifies Brown (1986), Section 1 as the predecessor for the formula. It does not state the all-noninvertible extension in these propositions. The erroneous fourth clause reported in the arXiv version is absent in the final publication; it must not be described as a surviving published defect. The parent's independent full reading of arXiv Sections 6–7 is separate evidence, not an inspection inherited by this auditor.

Local final PDF: research_cache/paper14/HKS_published_2018.pdf. SHA256 04fc2fc6b9748547505a98f4007dbeaaedbfe749d3d199cf3db84779ccc9743c. Its extracted text is alongside it.

**Fack (1983).** Original-paper OCR displayed publicly by Academia was actually read through the introductory discussion, Definitions 1.1 and 1.2, Remarks 1.3 and 1.5, Theorem 1.6 with its proof, Corollary 1.7, and Theorem 2.1 with the beginning of its proof (printed pages 215–221). The relevant distinction is conclusive: Remark 1.5 distinguishes the increasing-cutoff limit of the decreasing-singular-value determinant function from the spectral-trace expression exp(tau(log|1+x|)). Theorem 1.6 proves submultiplicativity of that function, not the scalar all-elements product formula under review. This is primary paper content hosted on a secondary platform, with OCR limitations; the direct publisher URL returned an access error. It is not treated as an original-PDF image inspection. Exact metadata: Journal of Functional Analysis, 50(2), 215–228; DOI 10.1016/0022-1236(83)90068-X.

**Brown (1986).** Purdue's official author publication list confirms the chapter title, volume 123, pages 1–35, publisher and year. This is metadata verification only. The original chapter has not been opened, so neither its domain nor an absence of the stronger theorem is asserted.

## Historical and archival gates retained

The supplied return distinguishes announcement, sufficient foundation, completed printed proof, and dating evidence. That distinction must survive the new paper. In particular: the 1951 note is reported as an announcement; the inspected 1955 memoir copy is a later printing; the March 1954 Bourbaki lecture's final text bears a later date; and the 1956 foundations permit a reconstruction without proving that the reconstruction appears there. The inventory's 1953 extreme date does not date particular proof leaves. A later Lidskii footnote is a contemporary pointer, not a collation of the first printing. None of these primary historical pages has yet been reopened by this auditor during P14.

Prior unconditional alleged errors on cote 1 scans 64, 71 and 76 were qualified or withdrawn in newer canonical records. Those records must be read in full before using the old correction table. No archival correction is certified solely from the return's paraphrase. The exact physical/public/pencilled page-number crosswalk likewise awaits direct image verification or the parent's independently preserved receipt.

## Pending bounded work

* Open Brown's original Section 1 if available, or preserve an explicit original-access gate rather than an absence claim.
* Reopen the exact Simon units and historical primary passages needed by the paper; the parent presently owns the archive/HKS side of this work.
* Read the current canonical cote 1 claims and questions before making full identity or correction judgments.
* Run the supplied determinant checks and an independent finite certificate after inspecting their actual code.
* Complete focused author/journal/arXiv and contemporary ECCC/Hexagon/AI searches. Search coverage will be logged as a bounded search, never as a proof of novelty.

## Post-checkpoint source and computation update (2026-11-29 23:47:40 UTC)

### Final HKS numbering and predecessor comparison

The final publisher PDF's complete Sections 6–7, printed pp.203–205, have now been read by this auditor, including all proofs in those sections. The trace ideal is defined in6.2, path connectedness is Lemma6.4, the determinant is Definition7.4, multiplicativity/exponential formulas are Proposition7.5, and the spectral-trace formula is Proposition7.6. The preprint's corresponding last propositions are7.6–7.7, so citations to the published article must use the final numbers. Earlier K-theory sections were not independently read here; the known theorem is cited at its exact scope.

Fack's complete original-paper OCR, pp.215–228, was subsequently read. It contains no later theorem identifying the cutoff determinant function with the scalar expression under discussion. Section4.2 proves a trace-norm continuity estimate on positive trace-class perturbations of1, which does not justify continuity on all noninvertible perturbations. The original-paper HTML is cached, SHA256 76b85ccc49e3b5845eb9123c730ac65c8a28e3ef7c59ddffcad4c9618d2f9902. This is still OCR-content inspection, not an original-PDF page-image check.

The original arXiv source of de la Harpe's survey1107.1059v2 was retrieved and its finite determinant discussion (TeX644–760) and relevant references were read. It explicitly points to Fuglede–Kadison's1952 Lemma5 and p.529 for the finite-trace analytic extension and product law. Its brief general pointer to semifinite literature is not an exact statement of our full domain. Source archive SHA256592f19c40ecd31efecb023940beaaf42c982f435b2674e34944d2e9a37c1e095; decompressed TeX remains in research_cache/paper14. Brown's original chapter remains unopened after additional exact-title searches; neither novelty nor absence of the extension is inferred.

### Historical originals actually reopened

| Primary source | Current actual inspection | Precise conclusion |
|---|---|---|
| Grothendieck1951 C.R., pp.1556–1558 | Entire extracted text and all three original page images | The final paragraph of§1,p.1557 announces genus zero for Hilbert-space trace operators, with detailed Fredholm exposition promised elsewhere. No proof of that assertion occurs in these three pages. The starred presentation footnote p.1556 reads3December1951; p.1557's running header reads19December1951. The issue cover has not been collated. |
| Grothendieck1956 Erratum, pp.117–120 | Complete extracted text, plus original p.119 image | The author explains that planned Hilbert eigenvalue material was removed from the Fredholm article after he believed it already contained in Weyl, leaving memoir references inadequate. This does not independently establish that Weyl proves the genus-zero trace formula. |
| Grothendieck, Bourbaki91, pp.377–384 | Complete extracted text; original pp.377,380,383,384 images | Section2 defines Fredholm operators using the completed projective tensor product. Section4(c),p.383, formula24 explicitly states the Hilbert genus-zero product with algebraic multiplicities and summable eigenvalues, then extends coefficient identities10. The title page says March1954, while the final page says June1957. No inference dates every sentence to the lecture. |
| Lidskii1959, pp.485–487 | All three original page images; receipt and references read | Theorem1 states the trace formula. The short proof sketch uses the determinant and minimal exponential type. The final paragraph attributes a related genus-zero result to Weyl by a different method and its footnote points to Grothendieck's Memoirs16(1955); the author says these facts became known after preparation for press. Printed receipt:23November1958; presentation:17December1958. Neither is asserted to date that endnote. The1965 English translation remains unopened. |

Downloaded PDF hashes:

* Groth1951CR.pdf:05c7fcb7fc8a7c2f33df15954406a4faca00377b19b3e7aeaefc5dcdbd1c887a.
* Groth1956Erratum.pdf:625bd5b87a26baaafaf43399cb39408fbb75203b21a0094b6554a85f873790dc.
* GrothBourbaki91.pdf:ca61839faf28e7151cbe7ac9ec76d0009b42616c02fd252d2a200f9a70695999.
* Lidskii1959_issue.pdf:4521cbb2c8b757a8eed1ee9cf121c2f22b75d65c4c1a2d929d2f104e88d6fbaa. Printed485–487 are physical PDF21–23; the IA scandata leaf numbers differ by one from zero-based PDF indices. A neighboring page488 was displayed during location, but it supplies no input.

All are under research_cache/paper14. The historical essay's other catalogue, correspondence, and later-commentary assertions have not all been independently reopened; they remain scoped to the parent's or earlier return's documented inspection and must not be elevated to this auditor's completed checks.

### Current canonical records and transcriptions

Full canonical objects actually read: C-SA23-analysis_curves-029,-031,-035,-036,-037,-042,-060 and D11-4509,-4510,-4511,-4515. Current physical transcriptions actually read in full: cote1 scans027–031,036,056,064,071,076–080,111–112 (810 lines total). These are source-text inspections; the parent owns fresh original-sheet image comparison.

| Record | Current adjudication retained |
|---|---|
| C029 | The modulus expansion has an undecided exponent2/1; only the squared reading is false. Nonzero spectra with multiplicities agree; arbitrary compact operators can have unequal zero eigenspaces. |
| C031 | The reciprocal factorial factors on64 are consistent with unaveraged antisymmetrization and quotient map divided by n!. The old unconditional factorial-error allegation is withdrawn. |
| C035 | The normalized mixed exterior trace bound is valid; an omitted trace-norm subscript cannot be silently read as operator norm. |
| C036 | The current71 relation is an inequality, not the old frozen equality. Scan79 reiterates it; no later self-correction from a current equality is asserted. |
| C037 | The trace/product theorem is known. The manuscript71 announces a reduction; cancelled79–80 do not constitute an independently completed proof. |
| C042 | Current76 has separate pth-power sums. The old aligned-sum counterexample concerns a misreading. |
| C060 | The corrected genus-zero mechanism is known. Current111 definitely prints a sum where the convergent product is required; the rotation and radial majorant require the stated repairs. Current112 explicitly leaves the last rotation exponent3/2 and z exponent-3m/3m undecided, so requiring omega squared and z to the3m is a mathematical clarification, not a settled ink diagnosis. |
| D11-4509 | Literal infinite-trace decreasing rearrangement is not multiplicative, even for the rank-one perturbation example. The scalar spectral-trace product theorem changes the definition and is not an automatic whole-statement identification. |
| D11-4510 | The literal rearrangement finiteness converse fails with a compact negative diagonal perturbation and rearrangement determinant1. The source's scalar-log zero-determinant example is a distinct witness using a different definition. |
| D11-4511 | The at-most-trace corner supremum is false: a zero projection contributes determinant1 while a positive scalar1/2 has smaller determinant. A diffuse scalar example also respects scan36's continuous-trace qualification. This adjacent claim is separate from geo-H and is not marked settled by the main product theorem alone. |
| D11-4515 | The unspecified continuity reduction is not justified. The diffuse example proves failure of trace-norm continuity for the scalar determinant; normalized regularization supplies the restricted substitute. |

### Computations

The entire source code geometry_determinant_checks.py was read, then actually rerun at23:40UTC. It passed its exact rank-one arithmetic, diffuse logarithmic integrals, and listed compact diagonal partial products. Actual output: research_cache/paper14/source_determinant_checks_actual.txt.

A separate original script, VOL_III_D_SCHEMES_PAPER14_finite_checks.py, ran successfully at23:46:10UTC. Its JSON records three finite cutoff examples, the ordered-distinct versus all-tuples factorial comparison (including the rank-one strict inequality), the zero-corner value, diffuse logarithmic arithmetic, twenty compact-diagonal product identities, and a noncommuting2x2 normalized regularization determinant with zero limit. These certify only displayed finite algebra; neither a full infinite-dimensional theorem nor an archival reading is inferred from the tests.

## Source-credit completion update (recorded 2026-11-29T23:57:32.207395+00:00)

### Exact known theorem scope

The Simon1977 original PDF text was subsequently read at the title/introduction and complete printed pp.253–255,257–258, including the full arguments for Theorem3.4 (minimal exponential type), Theorem4.1 (the analytic genus-zero criterion), Theorem4.2 (Fredholm product), and Corollary4.3 (trace formula). These exact results discharge the general Hilbert theorem and genus-zero package as known mathematics. The source-specific short sector computation and the conditional deduction from1956 foundations remain distinguishable contributions of exposition and reconstruction. No historical priority is inferred from their correctness.

The parent identified the printed coefficient-proof defect in Simon's display3.2 and inspected the original image. This auditor's text reading and independent finite certificate confirm the mathematical repair: increasing-index products equal1/n! times the sum over distinct ordered tuples, and that sum is at most the sum over all ordered tuples. Lemma3.1's bound survives unchanged. The parent owns the published-source erratum record; this audit makes no central mutation.

The full final HKS source shows journal volume3(2),193–206, DOI10.2140/akt.2018.3.193. Its title and issue contents were collated. Brown's original chapter remains inaccessible; neither its mathematical scope nor an absence of the all-elements extension has been established. The proof may be presented as an explicit extension of the opened invertible theorem without claiming it is the first such extension.

### Canonical authorial questions

Four complete canonical problem objects have now been read in addition to the11 claim objects above. A first overlong dump was truncated and is not counted; the affected objects were reopened in compact complete output. Their exact current question loci are distinct from their larger context ranges.

| Problem | Actual request and current locus | Proper treatment in this family |
|---|---|---|
| MP-SA23-004 | Finite-rank mixed exterior trace identity from decomposable operators; scan077:31–43 and078:2. | The coefficient1/n! is correct with the stated conventions. Grothendieck1956 supplies the exact known coefficient input; a short normalization check may explain the archival request. It is not evidence of an unconditional factorial error on64. |
| MP-SA23-006 | Announced reduction of the nonnormal trace/product theorem to the positive case; scan071:74–97. | Simon's exact theorem supplies the established result. The analytic reconstruction explains the proposed proof programme and is not a newly discovered trace theorem. Context includes cancelled79–80 and later111–112,120–122; context alone is not an additional explicit question. |
| MP-D11-015 | Multiplicativity by unspecified continuity from finite corners; scan029:14–22 and030:20–22. | Literal decreasing-rearrangement multiplicativity is false. Scalar spectral-trace multiplicativity and its normalized regularization are a corrected restricted formulation; the topology and determinant definition must be explicit. |
| MP-SA23-005 | Meaning of continuity of the complete compact-operator eigenvalue list; scan069:3–5. | This separate matching-topology question is not wholly settled by the determinant product theorem or the present counterexamples. Keep its independent scope and dependencies. No full new source-image or proof audit of this adjacent claim is asserted. |

Canonical cache: research_cache/paper14/cote1_canonical_problems.json. There are13 exact-cote1 problem objects in that mechanically filtered cache; only the four named above were fully read here. The cache is external source material and is not a deliverable.

### Current archive dating evidence

The2019 Montpellier presentation PDF was freshly downloaded and PDF p.9, reproducing inventory p.34, actually viewed. The cote1 row explicitly distinguishes undated mathematical manuscripts from a1953 letter. Its dates-extremes column1953 does not independently date the genus-zero leaves. The current archive introduction and complete classification/digitization method were read: correspondents' letters may be withheld pending authorization; reversible lower-left HB numbering is archival; reused versos can furnish qualified dating evidence. These facts support the limited undated-sheet conclusion, not a blanket1953 date or an identification of missing pencil numbers with a particular letter.

Presentation SHA256 bf51ff259e99ce6b26dbe1cb408949ba1af8fe865ac4566c46f21dfa0b173508. Current method HTML SHA25602fac2465489bc13a8f8e5cd168ead5acb0addf5ddf8ae1cbbb997e31fee2537. Paths and URLs are in the literature log. No full26-page presentation or full150-page cote image inspection is claimed in this audit. The original Dixmier letter group was not freshly inspected by this auditor, so its earlier-run negative identification result must retain that historical scope.

Weyl1949 metadata is verified, but the current PMC page returned a browser-check response and the EuropePMC and publisher PDF routes returned403. The original four pages remain unopened here. This bounded failure does not establish their mathematical contents or justify citing an unread statement as a current dependency.

### Contemporary comparison and final boundaries

The bounded search and exact openings are recorded in the literature log. Hexagon2610.00180v1's entire introduction and main theorem concern finite tracial states and free semicircular affine pencils; its proof was not read. The OpenAI mathematics repository's entire36-line documentation197 concerns a group-ring determinant-conjecture formalization and expressly leaves the spectral logarithmic-integral bridge outside its formalized scope. Neither is a dependency or an exact predecessor for arbitrary-semifinite trace-class perturbations. The ECCC queries returned no exact relevant result; no claim of absence is made.

The source proof audit is complete at the supplied964-line scope, the stated current canonical scopes, and the listed current primary readings. Remaining material gates are Brown's original Section1 and the precise date/identification of the undated sheets; Weyl's inaccessible original is also retained as an opening boundary. The parent's independent original-source receipts are separate. No blind reconstruction was opened and no central table or manuscript was edited by this auditor.
