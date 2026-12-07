# Audit review — hexagon:2611.01497v4

**Model:** GPT-6 Astra Pro (OpenAI), as identified by the session instructions. **Environment:** ChatGPT Work. **Runtime mode and exact reasoning-effort selector:** not separately exposed. **Review assembly and fresh local source reading:** 7 December 2026, Europe/Berlin; the earlier checks were recorded on 6 December 2026 without retained individual wall-clock timestamps. **Worker:** /root/prompt_requirements, consolidating the separately attributed workers below.

**Paper and version checked:** hexagon:2611.01497v4, *Lidskii's trace formula follows from Grothendieck's 1956 theory of Fredholm determinants*. The deposited v4 source is the baseline even though its historical repository directory is named v3 and CHECK_HISTORY reports that Hexagon still served v2. The current served page was not queried in this assembly pass.

**State:** all 15 numbered statements have been checked in printed order. Their mathematical assertions are retained; Theorem 1.2's source-use qualification is corrected by C3, and Proposition 6.1's cited passages are now freshly verified with the three source-scope clarifications documented below. New findings: **3 mathematics, 3 credit and citation, and 1 presentation**. Known v2 topology finding K1 is separate. All mathematical, citation-source, computation, nonauthor-referee, build and visual gates are complete at the source-specific scopes below. The final source/PDF pair is identified below; parent package/schema/hash reconciliation has passed, as recorded in records/PAPER_CLOSURE.json. The corrected next version is ready. Brown's original topology, Fack's scan/OCR limits, the uncollated first PTT printing, and the dating/partly overwritten ink of the archive leaves remain explicit evidence limits, not unresolved dependencies of the proved results.

**Working title:** the existing title above states the main finding and is retained for the RESULTS row and the prepared next version, in accordance with telegram 004.

## Evidence and version control

The actual baseline read in this pass was:

/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/01_2611.01497v4/source/lidskiis_trace_formula_and_the_fuglede_kadison_determinant.tex

Its freshly computed SHA-256 is e8baf5986113a60cc02fca79d4c17823836660a73c2a685ca6959936ff707764. It is the same 44,511-byte source previously identified by the workers. The line references below refer to that original v4 TeX, not to the longer prepared v5 source. Printed numbering was obtained from its theorem counters and checked against the supplied statement list; it was not inferred from repository version labels.

The records below were read in full during assembly and reconciliation. The original recovery records preserve the blind-proof chronology. Fresh source records supersede their earlier access limits and the incorrect literal matching of Azamov's zero clause.

| Evidence key | Record | Use and provenance |
|---|---|---|
| A-R | [RECOVERED_trace_foundations_reproof.md](../../../../records/RECOVERED_trace_foundations_reproof.md) | Blind Theorem A proof; subsequent whole-v4 mathematical review; M3; bounded literature check. Pre-recovery observations retain their recovered status. |
| B-R | [RECOVERED_prompt_requirements.md](../../../../records/RECOVERED_prompt_requirements.md), Parts III–V | Blind Theorem B proof, boundary controls, later M1/M2 checks and the exact affine comparison with the logarithmic metric. |
| C-R | [RECOVERED_trace_failures_blind.md](../../../../records/RECOVERED_trace_failures_blind.md) | Statement-only proof of Theorem C's five parts. Alternate witnesses are distinguished from the printed examples. |
| S-R | [RECOVERED_trace_source_audit.md](../../../../records/RECOVERED_trace_source_audit.md) | Original 18-reference audit and prior attempts. Earlier pending source statuses and the literal Azamov-definition assessment are superseded by the fresh records below. |
| A-F | [TRACE_RECOVERY_REVALIDATION.md](../../../../records/TRACE_RECOVERY_REVALIDATION.md) | Fresh baseline identity and mathematical-anchor verification after recovery. |
| AH-F | [FRESH_SOURCE_REVALIDATION_AZAMOV_HKS_HARPE.md](records/FRESH_SOURCE_REVALIDATION_AZAMOV_HKS_HARPE.md) | Fresh Azamov/HKS primary pages and de la Harpe v2 TeX/PDF. Establishes C3 with exact counterexamples and a complete repaired definition/continuity/product chain; confirms C1 and finite-trace normalization. |
| SF-F | [FRESH_SOURCE_REVALIDATION_SIMON_FACK.md](records/FRESH_SOURCE_REVALIDATION_SIMON_FACK.md) | Fresh Simon PDF and visual equation check; fresh identified Fack original-article transcription. Preserves Fack's publisher-PDF and OCR limitations. |
| H-F | [PRIMARY_SOURCE_FOLLOWUP.md](records/PRIMARY_SOURCE_FOLLOWUP.md) | Fresh PTT fourth-printing II13–22, original Résumé pp.53–54/77, Bourbaki (10), original Lidskii pp.485–487 and selected cote1 leaves. Exact page mappings, image checks and surviving historical/ink limits. |
| M-F | [FRESH_SOURCE_REVALIDATION_MISC.md](records/FRESH_SOURCE_REVALIDATION_MISC.md) | Fresh 1951 note, 1956 erratum, complete 1961 trace note, catalogue image, Yin deposited TeX/cited statements and exact OpenAI Markdown blob. |
| G-F | [GROTH1956_WHOLE_SOURCE_CHECK.md](records/GROTH1956_WHOLE_SOURCE_CHECK.md) | Continuous read of the complete 1956 article, cover and pp.319–384, plus six visual checks. Supports the specific proof attribution while retaining trace-related deductions actually printed there. |
| DK-F | [FRESH_SOURCE_REVALIDATION_DK_DSZ.md](records/FRESH_SOURCE_REVALIDATION_DK_DSZ.md) | Fresh DK pp.931/958 and versioned DSZ TeX/HTML. Confirms qualified C2 antecedent/metric credit; Brown's original topology remains uninspected. |
| V5 | [Corrected TeX](next_version/lidskiis_trace_formula_and_the_fuglede_kadison_determinant.tex), [CHANGES.md](CHANGES.md), [next_version.diff](next_version.diff) | Current source after C3 and the final layout change: SHA-256 c7fd96a3ba60902d29b2b2399d8d01255b039eb5a2c50994911bce1c3d47b1f4, 50,694 bytes. |
| V5-F | [FINAL_CORRECTION_REFEREE.md](records/FINAL_CORRECTION_REFEREE.md) | Whole initial v5 source/diff/CHANGES referee at de738ad07de3b808336ea4707ab06452d7959915598163487f9a85624954140a; accepted M1–M3 and C1–C2. Later qualifications are separately reviewed. |
| SC-F | [FINAL_SOURCE_CLARIFICATION_REFEREE.md](records/FINAL_SOURCE_CLARIFICATION_REFEREE.md), [three-edit diff](records/FINAL_SOURCE_CLARIFICATIONS.diff) | Exact later clarification of the 1956 attribution, the PTT displayed derivation and Lidskii's endnote wording, at source fd6f1dd147b7fa2039faf7ec93b489e37852ac7e0e5b7e86062914764d7f4373. |
| C3-F | [INDEPENDENT_NONINVERTIBLE_CITATION_REPAIR.md](records/INDEPENDENT_NONINVERTIBLE_CITATION_REPAIR.md), [Azamov correction diff](records/AZAMOV_CORRECTION.diff) | Separate same-model nonauthor reconstruction and literal check of C3, including domains, both cutoffs, zero cases, adjoints, general factors and the noncircular arbitrary-semifinite transfer. Accepts mathematical source 82cf431a3e50644fe135f8f06d038fa6ecd736840c42e76e130e60e36e55fc83. |
| LAYOUT | [FINAL_LAYOUT_SOURCE_RELATION.json](records/FINAL_LAYOUT_SOURCE_RELATION.json) | Reversing only the seven-byte mbox change around A–C reproduces the mathematically refereed source exactly. Mathematical/citation content is unchanged. |
| BUILD / PAGES | [BUILD_RESULT.json](records/BUILD_RESULT.json), [PAGE_REVIEW.json](records/PAGE_REVIEW.json) | Final matching source/PDF receipts. Earlier stages are preserved under records/first_v5_build, records/source_clarification_build and records/c3_first_build. |
| PROGRAM | [ORIGINAL_PROGRAM_RUN.json](checks/ORIGINAL_PROGRAM_RUN.json), [ORIGINAL_PROGRAM_STDOUT.json](checks/ORIGINAL_PROGRAM_STDOUT.json) | Parent's fresh-directory rerun of the exact 3,533-byte historical program; ten groups pass. Historical model text in unchanged output is not current runtime metadata. |
| CMP | [Independent computational README](checks/independent_exact_nv2m1y50/README.md), [STATUS.json](checks/independent_exact_nv2m1y50/STATUS.json) | Independent checker: seven groups, 160 exact checks including 28 rejected false equalities; additional unchanged original checker: 44 checks, 41 mathematical plus three integrity. |
| URLS | [Corrected SOURCES.tsv](records/SOURCES.tsv), [SOURCES.diff](records/SOURCES.diff) | Exact three-row URL repair. Subsequent source access is evidenced separately. |
| HISTORY | [Pre-reconciliation REVIEW](records/history/REVIEW_pre_reconciliation_20261207.md) | Preserves prior 46,829-byte review, SHA-256 64a57ecdb9a0a7eecb3f133ea34f24bdbbd82ece725a409f75b803b649b685f6. |

“Recovered” denotes the documented pre-restoration observation. “Fresh source check” denotes the primary-source reading by the worker named in the linked fresh record. This assembler read those records and directly performed G-F and M-F; it does not claim to have personally repeated every other worker's retrieval, execution or image inspection. The event log preserves earlier observations chronologically and appends their explicit supersession.

All blind reconstructions were by separate instances of the same model with the manuscript proof withheld at that stage. Later source-aware checks are separately identified. No different-model, human or formal verification is asserted.

## Numbered statements, in printed order

The table retains the 15 original numbered claims in their printed order. Mathematical statements and source-use corrections are distinguished. Proposition 6.1 now has fresh primary-source checks. Surviving scope limits are stated explicitly rather than carried as unresolved access gates.

| Printed number | What was checked: proof steps, computations, citations | Verdict | Finding, correction, and remaining gate |
|---|---|---|---|
| **Theorem 1.1** — known Hilbert trace/product theorem, lines 83–94 | Algebraic multiplicities and absolute eigenvalue sum; local uniform convergence of the product; trace identity; reduction to the separable reducing space generated by the ranges of T and T*. A-R proves the trace identity from the stated determinant foundations and verifies the reduction. S-R records direct reading of Simon Theorem 2.3 p.251, Theorem 3.4 p.254, and Theorems 4.1–4.2 / Corollary 4.3 pp.257–258. | **Correct as printed**. | Fresh SF-F checks Simon at all cited loci; H-F reads Lidskii’s original pp.485–487. The original separable setting is extended by the manuscript’s explicit reducing-subspace argument. The original-attribution access gate is closed. |
| **Theorem 1.2** — known spectral-logarithm determinant, lines 104–123; reduction and consequences 366–382 | Domain 1+J and positive logarithmic integrability; noninvertible values and zero convention; adjoint invariance and multiplicativity; product identity for B* A* A B; finite-trace domain. S-R read Azamov Definition 1.7.9 and Lemma 1.7.11 pp.57–58, Proposition 1.7.19 pp.63–64, and separability convention §1.1.1. A-R and A-F check the arbitrary-semifinite reduction: finite support projections, restricted semifinite trace, faithful normal state, separable faithful normal GNS representation, transported original trace, and zero logarithmic contribution of the identity complement. | **Correct as printed (statement); citation corrected**. | C1 repairs the HKS locator. C3 qualifies the formerly unqualified Azamov definition/proof citation and supplies the repaired completed-L1, cutoff, limiting and product arguments; AH-F and C3-F check the full chain and exact maps. The theorem statement is unchanged. Brown credit remains indirect. |
| **Theorem A** — Lidskii from the stated 1956 foundations, lines 133–152 and 287–332 | A-R supplies a blind re-proof: exact nonseparable transfer; diagonal trace estimate; finite invariant primary spaces for absolute eigenvalue summability; finite-rank/tail multilinear majorant; zero-free logarithm and vanishing linear coefficient; explicit resolvent/reduced inverse on the quotient by the closed nonzero root-space span; trace-class restriction/compression and trace decomposition. Printed proof checked against that construction, including Schwarz/Borel–Carathéodory derivative estimate and both nonzero quotient-resolvent cases. Adverse cases: Jordan blocks, empty eigenvalue list, and nonzero trace-class quasinilpotent V². S-R read Grothendieck 1956 p.327 rank vanishing, p.328 equations (1)–(4), pp.346–348 coefficient extension/Hilbert constant, pp.354–355 zero theorem, pp.359–361 multiplicity/splitting. | **Correct as printed**. | G-F freshly reads the complete 1956 article and supports the scope-explicit attribution of this three-step proof; actual printed finite-rank trace deductions are retained. The outline’s closed-span clarification matches the existing proof. CMP and both historical program reruns are complete; finite controls do not replace the proof. |
| **Theorem B** — normalized positive-cone regularization, lines 154–169 and 339–364 | B-R supplies a blind re-proof using a nonnegative logarithmic defect and finite trace-norm-continuous approximants; A-R/A-F also check the printed resolvent proof. Verified log-positive integrability; f_delta(1)=0 and trace-class bound; resolvent Lipschitz estimate; boundedness of trace-norm distances; monotone convergence below 1 and domination above 1; upper semicontinuity at minus infinity; exact normalized D-path; operator concavity for noncommuting endpoints; normalized regularization before tracing; finite lower bound only when both endpoint logarithmic traces are finite. Controls include kernels, injective C with infinite negative logarithmic trace, noncommuting matrices, and trace-norm convergence with unbounded operator norms. | **Correct as printed**. | M1 corrects the explanation, and C2 qualifies antecedent credit. DK-F supports the exact affine metric comparison while retaining the unread Brown-topology bridge. CMP checks the noncommuting normalized matrix path and scalar normalization. C3’s repaired external sum-norm proof is separate from this direct trace-norm proof. |
| **Theorem C** — five failures, lines 171–188 | C-R independently constructed witnesses for all five parts without manuscript access. Fresh local comparison verifies that the printed examples establish the same assertions: rearrangement/product failure; inconsistent values for one proposed 0·infinity rule; trace-norm discontinuity among invertibles; finite determinant value outside trace class; corner supremum failure. A-R/A-F separately checked the printed witnesses. The alternative blind witness in part (iv) and its nonzero-value unitary control are distinguished from the printed diagonal sequence. | **Correct as printed**. | M2/M3 restrict surrounding conclusions to the five actual assertions. H-F freshly verifies the cited archive formulas and continuity invocation; it does not claim a complete transcription of cancelled or difficult prose. The finite controls and original programs are complete. |
| **Proposition 2.1** — coefficient/eigenvalue estimates, lines 201–213 | Exterior-power trace norm equals the elementary symmetric sum of singular values; absolute trace bounded by trace norm; ordered distinct tuples give the factorial estimate; finite head/summable tail give minimal exponential type. Finite invariant primary spaces and finite triangularization give the eigenvalue bound with algebraic multiplicity, without using the desired trace identity. S-R read Simon Lemma 3.1 p.253, Theorem 3.4 p.254, Theorem 2.3 p.251. | **Correct as printed**. | SF-F freshly verifies all Simon loci. CMP supplies exact exterior-coefficient controls with boundaries and false-equality checks. The external printed calculation issue remains isolated in Remark 2.2. |
| **Remark 2.2** — Simon's printed calculation, lines 215–225 | Each increasing n-tuple has exactly n! ordered distinct permutations; inclusion of repeated tuples gives an inequality. Rank-one n=2 gives zero on the elementary-symmetric side and a positive unrestricted-power bound. S-R records inspection of Simon Lemma 3.1, equation (3.2), p.253, confirming the printed-line issue; the valid lemma statement remains used. | **Correct as printed**. | SF-F freshly verifies Simon p.253 visually and checks the exact counting correction. CMP rejects both false equalities with explicit rank-one/rank-two controls. This is a cited-source calculation repaired already in v4, not a new error in v4. |
| **Lemma 2.3** — coefficient domination, lines 231–248 | Coefficient bound evaluated at absolute radius; finite head plus summable nonnegative tail; absorption of the polynomial factor; division by the first nonzero coefficient and z^m; entire bounded extension on the unit disc; summable reciprocal zeros; application of Simon Theorem 4.1 pp.257–258. Complex coefficient variant follows by coefficientwise absolute values of the locally uniformly convergent product. S-R records direct reading of that analytic theorem. | **Correct as printed**. | SF-F freshly verifies Simon Theorem 4.1. H-F checks the archive’s coefficient-majorant/product passage on PDF111. The scalar counterexample 1 versus 1+z at z=-1 is an exact control; no broader claim about every manuscript leaf is made. |
| **Lemma 2.4** — three sectors, lines 250–266 | Rotation z↦conjugate(a)z/absolute(a); sector half-width pi/3; decay from Re z≥absolute(z)/2; sufficiently small global minimal-type bounds on the other two rotated factors; sector coverage; bounded-entire/Liouville contradiction; exact identity (1-w)(1-omega w)(1-omega²w)=1-w³; factor omega^(3m)=1; local uniform convergence. A-R/A-F check the constants and product grouping. | **Correct as printed**. | CMP verifies the cyclotomic polynomial identity exactly. H-F checks the rotation and sector passages on PDF111–112. Two overwritten exponents on PDF112 remain uncertain as ink; the mathematical values follow from the checked identity and argument. |
| **Example 5.1** — rearrangement product failure, lines 389–398 | A=1-P/2, B=1+P, AB=1; bounded positive invertibility and rank-one trace-class perturbations. Every finite-rank removed projection leaves a unit vector in the infinite identity complement, giving the lower bound in the actual generalized-singular-value infimum. For B, rank-one deletion gives mu=1 after t=1 and mu=2 before; for A, mu is identically 1. Rearrangement values 1,2,1 differ from spectral values 1/2,2,1. C-R and A-R give direct calculations. | **Correct as printed**. | H-F freshly checks the rearrangement/product-law passages on PDF027–030. CMP supplies finite cutoff/full-product controls, including the empty-cutoff endpoint. The infinite-complement infimum calculation remains the proof given in this row. |
| **Example 5.2** — unrestricted scalar extension, lines 400–407 | Scalar pairs (2,1/2), (2,1/4), (2,3/4) have the same individual values infinity and zero but product values 1,0,infinity. Thus one multiplication value at that pair cannot work. For 2I-2P, the infinite complement contributes positive infinite logarithmic integral and the kernel contributes negative infinite integral, so the trace logarithm is undefined. C-R proves the obstruction with equivalent explicit scalar pairs; A-R checks the exact printed pairs. | **Correct as printed**. | The obstruction concerns the specified unrestricted scalar-plus-compact prescription. M3’s explicit phase-scalar enlargement and proved multiplication map preserve that scope. No remaining source or computation gate is assigned to this example. |
| **Example 5.3** — trace-norm discontinuity, lines 409–414 | Each a_n has bounded inverse exp(n) on its exceptional interval; its trace-norm distance is (1-exp(-n))/n; logarithmic trace is exactly -1; determinant is exp(-1), while the identity determinant is 1. Endpoint sets have zero measure. C-R gives the exact integral proof and A-R verifies the printed form. | **Correct as printed**. | The example establishes discontinuity consistently with upper semicontinuity. M2 limits the lead-in to that conclusion. Fresh unchanged-program runs include the stated scalar integral/limit controls; this assembler read their receipts rather than rerunning them. |
| **Example 5.4** — finite value outside trace class, lines 416–423 | Printed K=-diag(1/(2n)) has norm-convergent finite-rank truncations, divergent absolute trace, and positive invertible 1+K≥1/2. The bound log(1-x)≤-x forces logarithmic trace minus infinity and determinant zero. Infinite-dimensional high-diagonal tail subspaces survive finite-rank deletion, so the singular-value infimum is 1 and the rearrangement value is 1. A-R checks this exact sequence. C-R supplies separate telescoping and unitary witnesses for the general claim. | **Correct as printed**. | Zero is a finite determinant value; the logarithmic trace is minus infinity. CMP verifies the binomial product for N=0 through 20 and rejects the unrelated telescoping formula. Infinite-product divergence and non-trace-class membership follow from the separate proof. |
| **Example 5.5** — corner supremum, lines 425–435 | With inherited, unnormalized corner trace, scalar a gives a^s in trace-s corners and 1 in the zero corner. Diffuseness realizes every s in [0,t]; maximizing gives max(1,a^t), whereas the integral gives a^t for 0≤t≤1. Checked a<1, a=1, a>1, t=0, endpoint t=1, strict trace inequality with arbitrarily small nonzero corners, and exact-trace variant. C-R extends the boundary calculation beyond total trace and A-R checks the printed formula. | **Correct as printed**. | H-F directly checks the trace-at-most display on PDF031/footer30 and the strict variant on PDF036/footer35. The finite zero-corner control also passed. The source-formula access gate is closed. |
| **Proposition 6.1** — published assertions, lines 441–488 | Mathematical deductions checked: coefficient of z in a normalized genus-zero product; absolute-sum difference bounded by the l1 matching distance of padded unordered eigenvalue lists; finite-rank approximation then transfers the trace identity. S-R directly checked the 1951 announcement/date, 1956 erratum, Bourbaki product assertion and final date, and 1961 trace note to the extents recorded below. | **Correct as printed (proposition); source comparison clarified**. | H-F directly checks PTT fourth-printing II13–22, original Lidskii pp.485–487 and Bourbaki (10); M-F checks the 1951/erratum/1961 passages. G-F supports the 1956 proof-attribution wording. The three source clarifications are recorded in SC-F and do not add findings. First-printing wording, leaf dates and the endnote’s timing remain bounded by the evidence. |

The fifteen numbered claims above exhaust the numbered theorem/proposition/lemma/remark/example environments of v4. The unnumbered reduction, displayed consequences, definitions, source comparisons, title, abstract, links, and explanatory claims are covered below.

## Unnumbered findings and corrections

### K1 — known v2 topology overstatement, already corrected in v4

**Kind:** mathematics, known source-topology overstatement. **Known-finding status:** identified in KNOWN_FINDINGS.md and CHECK_HISTORY; it is not counted among the three new v4 mathematical findings.

The earlier v2 attribution said that Azamov Proposition 1.7.18 used trace norm alone. The checked source uses the bounded ideal's sum of operator norm and L1 norm (§1.3.6 p.18; Proposition 1.7.18 pp.62–63). The restored v4 lines 119–120 explicitly give the sum norm, and lines 164–165 distinguish its stated hypothesis from the manuscript's trace-norm proof. S-R records the earlier source check; AH-F freshly confirms the actual p.18 convention and pp.62–63 proposition. This assembly checked the v4 wording and the prior review’s precise finding. C3 concerns different errors in the same source and does not change this known-finding classification.

The topological comparison is made through the identity map: ||K||1≤||K||+||K||1 makes the map from the sum-norm space to the trace-norm space continuous. On L-infinity(0,1), C_n=1+n1_(0,n^-2) has trace-norm distance 1/n and operator-norm distance n. Thus the inverse identity map is not continuous in general. This exact example occurs in the older review and was rechecked in A-R/A-F; it is not a new example of the present audit. V4's direct positive-cone proof supplies the statement it needs. C2 below concerns the additional antecedent/novelty wording.

### M1 — incorrect scalar explanation of normalization

**Location:** v4 lines 165–169, substantive error lines 166–167. **Kind:** mathematics. **Status:** new finding; repair accepted in V5-F and retained in the final checked v5. Fresh CMP scalar controls also pass.

The explanatory text assigns epsilon times tau(1) to logarithmic normalization. Functional calculus gives instead

\[
 \log\!\left(\frac{C+\varepsilon1}{1+\varepsilon}\right)
 =\log(C+\varepsilon1)-\log(1+\varepsilon)1,
 \qquad
 \frac{C+\varepsilon1}{1+\varepsilon}-1
 =\frac{C-1}{1+\varepsilon}.
\]

The second identity preserves 1+J. In infinite trace, the unnormalized C+epsilon1 leaves 1+J, since subtracting C-1 would otherwise put epsilon1 in J. At C=1, the normalized logarithm is zero whereas separately tracing the two terms on the right gives two positive infinities. At finite trace one and epsilon=1, the wrong scalar coefficient gives log(2)-1 instead of zero.

**Correction:** state the two operator identities, and take the trace after subtracting the operators. The prepared v5 does so and explains the possible infinite individual traces.

**Check:** B-R §4.1 and A-R §6.1 independently check the identities and boundary case; A-F and this assembly freshly match the error and repair anchors. Theorem B's proof already uses the correct normalization and requires no theorem-level change. Refined statement ID: **2611.01497v5:paper**.

### M2 — universal claim against every alternative limiting argument

**Location:** v4 lines 386–387. **Kind:** mathematics. **Status:** new finding; restricted wording accepted in V5-F and retained in the final checked v5.

The section lead says that no limiting argument can replace normalized regularization. The exact counterpoint is the spectral floor C_delta=max(C,delta1), 0<delta<1. Functional calculus gives

\[
 |C_\delta-1|\leq|C-1|,\qquad
 |\log C_\delta|\leq\delta^{-1}|C-1|,\qquad
 \|C_\delta-C\|_1
 \leq\frac{\delta}{1-\delta}\|C-1\|_1.
\]

Thus C_delta lies in the same positive affine ideal, has integrable logarithm, and converges in trace norm. Its positive logarithmic part is unchanged, and its negative logarithmic part increases to log-minus(C). Monotone convergence proves ell(C_delta)→ell(C), including minus infinity.

**Correction:** the prepared v5 says that Example 5.3 disproves inference of determinant convergence from trace-norm convergence alone and that convergence along Theorem B's paths follows from that theorem's proof.

**Check:** B-R §4.2 supplies the full cutoff argument; A-R §6.2 and A-F check the restricted repair; fresh source comparison confirms the prepared wording. No claim is made that arbitrary approximating paths work. Refined statement ID: **2611.01497v5:paper**.

### M3 — overbroad claim that extensions beyond the stated domains are refuted

**Location:** v4 lines 498–500. **Kind:** mathematics. **Status:** new finding; restricted closing wording accepted in V5-F and retained in the final checked v5.

The universal wording exceeds Theorem C's five counterexamples. For tau(1)=infinity, set

\[
 \mathcal E=\{zA:|z|=1,\ A\in1+\mathcal J\}.
\]

The explicit map (z,A)↦zA obeys (zA)(wB)=zwAB and |zA|=|A|. The known product law on 1+J therefore proves the same spectral-logarithm product law on E. Moreover, z(1+K)=w(1+L) implies (z-w)1=wL-zK in J, which in infinite trace forces z=w. A phase scalar z1 with z≠1 lies in E and outside 1+J. This proves an actual strictly larger multiplicative domain.

**Correction:** limit the negative statement to “the particular extensions and continuity assertions specified in [Theorem C's] five parts,” and limit the answered mathematical questions to those formulated in the paper. The historical question is retained without a priority claim.

**Check:** A-R §6.3 gives the domain, exact multiplication map, and strict enlargement; §8 checks the parent's literal restricted closing text; A-F revalidates it. This assembly checked the same restriction in the prepared v5 passage. Refined statement ID: **2611.01497v5:paper**.

### C1 — HKS page locator

**Location:** v4 lines 117–118. **Kind:** credit and citation. **Status:** new finding; pp.204–205 present in inspected v5.

The original single-page locator p.205 omits the beginning of Definition 7.4 on printed p.204. Propositions 7.5–7.6 are on p.205. Correct the combined citation to **pp.204–205**.

**Check:** AH-F freshly reads the publisher PDF at Definition 2.4 p.196, the unitization discussion p.203, Definition 7.4 p.204 and Propositions 7.5–7.6 p.205, confirming the corrected locator and invertible scope. The assembler checked the original/revised strings. The exact ideal/unitization map sends (1,j) to 1+j; ambient invertibility gives g^-1-1=-g^-1j in J. Taking matrix size one in Propositions 7.5–7.6 supplies the invertible input used in C3.

### C2 — incomplete antecedent credit and overstatement of novelty positioning

**Location:** v4 lines 164–165 and closing line 524; related discussion lines 114–120. **Kind:** credit and citation. **Status:** new finding; conservative credit and wording present in inspected v5.

The comparison with Azamov's sum-norm statement is correct, but it does not settle novelty. Dykema–Kalton §6 p.958 reports Brown's upper semicontinuity on L_log in its “natural topology,” in the type II-infinity factor setting with separable-predual standing assumptions. Dykema–Sukochev–Zanin §4 explicitly equips the logarithmic ideal with d_log(S,T)=tau(log(1+|S-T|)).

The exact map used for comparison is iota(C)=C-1, whose inverse on its image is T↦1+T. It satisfies

\[
 d_{\log}(\iota(C),\iota(A))
 \leq\|C-A\|_1,\qquad
 \Delta(1+\iota(C))=\exp\ell(C).
\]

The first inequality follows from log(1+s)≤s; the second includes zero determinant. B-R additionally proves the singular-value/spectral-integral correspondence by the generalized-inverse distribution relation and Tonelli.

**Correction:** credit the reported antecedent with its source and scope; state that Brown's original topology has not been checked against the explicit DSZ metric; make no priority claim for semicontinuity; retain the direct arbitrary-semifinite proof; replace the collective “new results” with “results proved here.”

**Check:** DK-F freshly verifies DK pp.931/958 and actual versioned DSZ TeX §4 lines538–592 and Proposition4.7 lines680–701, with versioned HTML numbering. It retains the exact algebra scopes and the proved affine map above. A-R’s earlier provisional identification of Brown’s topology with the DSZ metric was withdrawn; it remains **unverified** and is not a dependency of Theorem B. The final v5 makes no priority claim. Neither inspected passage is credited with the normalized D-path formula.

### C3 — unqualified Azamov definition/proof citation

**Location:** original v4 lines 114–120 and the use of the cited noninvertible product argument in Section 4. **Kind:** credit and citation. **Status:** new finding from the fresh primary reading; qualified citation and explicit repaired argument are present in final v5 and pass C3-F. The mathematical defects described here occur in the cited source. Theorem 1.2's mathematical statement remains true and unchanged; this finding is not added to the three new mathematics findings in v4.

The recovered source note had treated Definition 1.7.9 as a literal match. AH-F's fresh p.18/p.57 image and glyph checks establish that its zero clause actually tests the negative logarithm in the bounded ideal $J=\mathcal M\cap L^1$. The intended integrability test uses completed $L^1$. The inclusion $J\hookrightarrow L^1$ is the identity on its domain. In $L^\infty(0,1)$ with integral trace, $A(x)=x$ satisfies $A-1\in J$, is injective, and has

\[
 \int_0^1\log x\,dx=-1,\qquad \log A\in L^1,
 \qquad \log A\notin L^\infty.
\]

Thus the spectral determinant is $e^{-1}$ whereas the literal bounded-ideal zero clause assigns zero. The corrected test is absolute integrability of the negative logarithm in the completion, retaining the zero-kernel convention. The source's signed negative-part convention and the usual nonnegative negative part have the same absolute-integrability test.

AH-F also identifies the exact proof repairs. In Proposition 1.7.18(B), use $B_\delta=\max(|A|,\delta1)\in1+J$; the printed cutoff of unrestricted $A$ and its membership in $J$ are inadequate. Both inequalities on p.63 must retain $\lim_{\epsilon\downarrow0}f_\epsilon(A)$ on the left. For scalar $A=2$, the omitted limit would assert an upper bound contradicted by $f_\epsilon(2)=\frac12\log(4+\epsilon)>\log2$. Lemma 1.7.17's kernel case has determinant zero and logarithm minus infinity.

**Correction and complete mathematical check.** Final v5 explicitly qualifies the introduction citation and adds the repaired chain. For $A=1+K$, it uses

\[
 X_\epsilon=A^*A+\epsilon K^*K
 =(1+\epsilon)\bigl(K+(1+\epsilon)^{-1}1\bigr)^*
 \bigl(K+(1+\epsilon)^{-1}1\bigr)
 +\frac{\epsilon}{1+\epsilon}1.
\]

Hence $X_\epsilon-1\in J$, it has the stated positive lower bound, and $f_\epsilon=\frac12\tau\log X_\epsilon$ is finite and sum-norm continuous by the trace-norm resolvent estimate. The identities $|A|-1=(A^*A-1)(|A|+1)^{-1}$ and $|B_\delta-1|\leq||A|-1|$ prove the required affine-ideal domains. Order comparison gives

\[
 \log\Delta(A)\leq f_\epsilon(A)
 \leq\frac12\tau\log(B_\delta^2+\epsilon K^*K).
\]

Take epsilon to zero first with lower bound $\delta^2$, then delta to zero by monotone negative logarithmic parts. This proves $\log\Delta(A)=\inf_{\epsilon>0}f_\epsilon(A)$ and sum-norm upper semicontinuity, including minus infinity.

For the product argument, positive floors $S_n=\max(S,n^{-1}1)$ remain invertible in $1+J$, obey the printed operator/trace-norm estimates, and have convergent determinants. With positive invertible $T$, the ordered operators $TS_n^2T$ give the first noninvertible limit. For arbitrary positive $T$, the second limit uses $ST_n^2S$ and already established adjoint invariance. C3-F checks this exact ordering and all zero cases. Finally,

\[
 \Delta(ST)=\Delta(|S|T)=\Delta(T^*|S|)
 =\Delta(|T^*||S|)=\Delta(T)\Delta(S).
\]

The equality of the relevant squared moduli and the affine-ideal domains are proved in AH-F/C3-F. Their separate resolvent-commutator calculation proves adjoint invariance without requiring an extra polar-extension premise. The HKS input is used only for invertible factors; the subsequent limits and general-factor reduction are explicit. The unchanged finite-support/GNS transfer is checked for noncircularity and transports the original trace.

**Verification and classification:** AH-F supplies actual source evidence, counterexamples and a complete repair. C3-F independently reconstructs the two-floor argument before reading that repair, then checks the actual inserted TeX and every dependency, accepting source 82cf431a3e50644fe135f8f06d038fa6ecd736840c42e76e130e60e36e55fc83. The final layout relation preserves this mathematical text byte for byte. The earlier unqualified recovered source-match assessment is superseded. Refined statement ID: **2611.01497v5:paper**.

### P1 — three damaged source-record URLs

**Location:** original records/SOURCES.tsv, rows Groth1951CR, GrothPTT1955, GrothTrace1961. **Kind:** presentation. **Status:** new grouped finding; parent-applied correction present in records/SOURCES.tsv and its exact diff, freshly read in this assembly.

Each original address cell contained only https://webusers.imj-prg.fr/, and each corresponding original citation string had a space where the literal tilde should be. The manuscript bibliography contains the complete addresses:

| Key | Required literal address |
|---|---|
| Groth1951CR | https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/AG/AG-5.pdf |
| GrothPTT1955 | https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/PTT.pdf |
| GrothTrace1961 | https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/AG/AG-Trace-ope.pdf |

**Correction:** restore these full literal URLs in both affected fields, preserving other row data. The generator responsible has not been identified; no generator repair is claimed.

**Check:** S-R first found the defect by comparing retrieved actual files. This assembly freshly read the restored TSV and TeX and confirmed all three damaged cells. During assembly the parent completed the repair; records/SOURCES.diff was then read and confirms replacement of only the address/citation fields in the three identified rows. The earlier pending note has been superseded by that actual diff. Restoring a URL did not by itself close an access failure. H-F and M-F subsequently retrieved the actual cited sources and supply those separate fresh-access checks.

## Other unnumbered proof and explanatory checks

**Arbitrary semifinite reduction, lines 366–376.** For K,L in bounded L1, each threshold support projection has finite trace by the L1 bound; the finite join is finite-trace and lies in the generated corner algebra. Their increasing supremum supports K,L on both sides. For positive x, x^(1/2)e_n x^(1/2) increases to x and has trace bounded by ||x||tau(e_n), proving semifiniteness of the restricted trace. The weighted compression functionals produce a faithful normal state. Its GNS representation is faithful, normal and separable through the countably generated C*-algebra, Kaplansky density and normality. The original trace is transported; it is not replaced by the normalized state. The identity complement contributes zero logarithmic trace. A-R/A-F check every step; the fresh source reading matches it.

**Product identity and polar calculation, lines 378–382.** B* A* A B=(AB)*(AB) and known multiplicativity/adjoint invariance give the displayed identity, including zero factors. For B=UL, the exact expression is L U* H0 U L. The coordinate-swap example gives diag(2,1) and diag(1,2) for the compared operators, so equality of their determinants does not license equality of the operators.

**Analytic notes, lines 268–281.** The product-majorant counterexample 1 versus 1+z at z=-1, conjugate rotation and three-sector coverage are verified mathematically and have exact finite controls where applicable. H-F freshly reads the corresponding PDF111–112 passages. The third rotated factor's exponent and leading monomial exponent on PDF112 remain overwritten/uncertain; the mathematical values follow from the proved identities, not from resolving that ink.

**Historical deductions, lines 451–494.** Comparing the linear coefficient of the stated genus-zero product gives the trace formula. The l1 matching distance of zero-padded eigenvalue lists bounds the difference of their sums and transfers the finite-rank formula under the asserted continuity. H-F now verifies the actual fourth-printing PTT premises, including the p-summable target at p=1, and the original Bourbaki and Lidskii pages. G-F reads the complete 1956 article. M-F freshly checks the dated 1951/erratum/1961 sources. These source gates are closed at those loci.

**Abstract, title, and provenance.** The title agrees with Theorem A's proved deduction. The abstract's mathematical assertions map to the checked statements/examples; its local archive references now have H-F's direct source inspection. No leaf date or exhaustive priority conclusion is inferred. The final v5 preserves earlier author/model attributions as history and identifies this run without inventing a reasoning selector.

**Source-scope and other clarifications.** The three separately checked source edits make the 1956 attribution refer to this particular proof, distinguish the PTT displayed derivation from its separately asserted Hilbert genus zero, and describe Lidskii's endnote as reporting when the relevant facts became known to him. These are clarified attributions, not additional mathematical findings. “Closed span” in the outline agrees with the existing proof; finite determinant values in C(iv)/Example5.4 include zero. The final seven-byte mbox change keeps A–C together across the page boundary and changes no mathematical or citation content.

## Literature and citation checks, with exact access limits

Every source use below has a fresh check at the specified access level. The original source audit S-R remains linked as historical evidence. The fresh records, rather than remembered access alone, support the present source verdicts. The checks concern the cited claims and the paper's bounded literature comparison; they are not whole-work proof audits unless explicitly stated.

| Reference and route | Fresh locus / evidence | Outcome and surviving limit |
|---|---|---|
| [Azamov institutional thesis](https://flex.flinders.edu.au/file/0227a48c-074d-4a1c-90fd-d0af44fa0c98/1/Thesis-Azamov-2008.pdf) | AH-F: introduction xv; §§1.1.1/1.3.6 pp.1/18; §1.7 pp.53,56–64 at the exact listed lemmas/propositions | Separable convention and sum norm confirmed. C3 corrects the bounded-ideal zero clause and the explicit proof defects; AH-F and C3-F prove the valid intended chain. The earlier literal-match assessment is withdrawn. |
| Brown 1986 | Indirect attribution freshly checked through Azamov and DK | Original proof/Appendix and original topology remain unread. The missing identification with the later explicit metric is neither asserted nor used as a proof input. |
| [de la Harpe v2](https://arxiv.org/src/1107.1059v2) | AH-F: actual TeX lines632–658/708–742; matching PDF §3 pp.8–10 | Finite normalized-trace spectral formula, extension and product law confirmed. For c=tau(1)>0, tau0=tau/c gives Delta_tau=Delta_tau0^c, including 0; finite trace also gives J=M. No PNAS-version collation claimed. |
| [Fack original-article transcription](https://www.academia.edu/23652640/Proof_of_the_conjecture_of_A_Grothendieck_on_the_Fuglede_Kadison_determinant) | SF-F: Definition1.2/Remark1.3 p.218; Remark1.5 pp.218–219; Theorem1.6 pp.219–220 | Fresh article-body transcription confirms finite-cutoff formula and unitized tau-compact factors in submultiplicativity. Publisher PDF returned403. Some ideal subscripts and symbols remain OCR-degraded; no scan-level symbol collation is claimed. |
| [Grothendieck 1951](https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/AG/AG-5.pdf) | M-F: complete pp.1556–1558; images1556–1557 | Hilbert genus-zero announcement without normality qualifier and presentation footnote3December1951 confirmed. No detailed proof of that announcement occurs in this note. |
| [Bourbaki exposé91](https://www.numdam.org/article/SB_1951-1954__2__377_0.pdf) | H-F: original pp.377,378,383,384 visually inspected | Formula(10) and the extended coefficient identity now checked directly; degree one is the trace formula. A printed index inconsistency does not affect that degree. Lecture March1954/final text June1957 verified; no dating of every sentence to the lecture. |
| [PTT fourth printing](https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/PTT.pdf) | H-F: printing page and every II pp.13–22 | Copyright1955/fourth printing1966, Hilbert genus-zero assertion, proof dependencies and actual p-summable continuity target confirmed. The first printing is uncollated; no all-printings claim. |
| [1956 erratum](https://www.numdam.org/article/AIF_1956__6__117_0.pdf) | M-F: endp.118 and p.119, primary image | Editorial account about omitted Hilbert eigenvalue material and inadequate memoir references matches. It does not itself collate other publications. |
| [1956 Fredholm article](https://www.numdam.org/article/BSMF_1956__84__319_0.pdf) | G-F: complete cover and pp.319–384; six critical-page images | Exact A premises and the whole-article attribution check completed. Actual finite-dimensional and integral trace deductions are retained. The final sentence attributes this three-step proof precisely. |
| [1961 trace article](https://webusers.imj-prg.fr/~leila.schneps/grothendieckcircle/AG/AG-Trace-ope.pdf) | M-F: all pp.141–143 read from two primary scan sheets | Proposition(2)(a), cyclic conclusion, receipt20June1960 and Cartier February1961 reference marked added in proof verified. Alternate ICM/DOI access failed but did not block the complete primary-scan read. |
| [Metric Résumé original facsimile](https://revistas.usp.br/resenhasimeusp/pt_BR/article/download/74836/78406) | H-F: original pp.53,54,77 directly viewed | Modulus-defined rho, Hermitian characterization, arbitrary-operator modulus statement and note8bis matched. No global exclusion of further deductions is inferred from these local passages. |
| [Montpellier cote1](https://grothendieck.umontpellier.fr/1.pdf) | H-F: PDF027–031,036,071,079–080,111–112; PDF113 for boundary | Source access is closed for these leaves. Scan means one-based PDF page; archive footer=PDFpage−1. Two overwritten exponents on PDF112 and some cancelled/difficult prose retain ink limits. Leaf dates/circulation remain undetermined. |
| [HKS publisher PDF](https://msp.org/akt/2018/3-2/akt-v3-n2-p02-p.pdf) | AH-F: Definition2.4 p.196, unitization p.203, Definition7.4 p.204, Propositions7.5–7.6 p.205 | Corrected pp.204–205 locator and invertible spectral formula/product law verified; exact unitization/ambient inverse map supplied. No noninvertible conclusion assigned to HKS alone. |
| [Lidskii original issue](https://archive.org/download/rossiiskaya-akademiya-nauk-doklady_1959-03-21_125_3/rossiiskaya-akademiya-nauk-doklady_1959-03-21_125_3.pdf) | H-F: original pp.485–487, PDF21–23, all viewed | Theorem1 in separable Hilbert space, determinant argument, endnote, references11/12 and receipt23XI1958 verified. The note dates learning relevant facts after press preparation; the receipt does not date the endnote or archive leaves. |
| [OpenAI problem197 explanatory note](https://github.com/openai/math/blob/main/lean/docs/197.md) | M-F: all36Markdown lines; exact blob4fea1727a756f9d11ae5470f840000ce1bf70cf2 | Group-ring/left-regular setting and stated formalization scope match. No mathematical inequivalence of trace-log/integral expressions or Lean compilation is asserted. |
| [Simon1977](https://math.caltech.edu/SimonPapers/74.pdf) | SF-F: primary images pp.251,253,254,257,258 | Theorem2.3, Lemma3.1/(3.2), Theorems3.4/4.1/4.2 and Corollary4.3 confirmed. The printed combinatorial defect and valid repaired bound are explicit. DOI metadata separately confirmed. |
| [Montpellier2019 presentation](https://www.cirm-math.fr/RepOrga/2095/Slides/DIAPORAMA_V2_RNBM_Groth_nov19.pptx.pdf) | M-F: title/date and presentationp.9 image of inventoryp.34 | Cote1 row explicitly lists undated notes and a1953letter. Its date column supplies no date for each mathematical leaf. |
| [Yin2610.00180v1](https://hexagonmath.org/2610.00180v1) | M-F: deposited introduction.tex lines33–157; PDFpp.1–3 | Setting, Definition1.2 p.2 and Theorem1.3 p.3 match the finite faithful tracial-state/free-semicircular-pencil description. Citation-only check, with no later-paper proof audit. |
| [Dykema–Kalton2005](https://numdam.org/item/10.5802/aif.2118.pdf) | DK-F: fresh primary pp.931/958; locally downloaded/hash-identified PDF | TypeII-infinity/separable-predual scope and Brown natural-topology semicontinuity report confirmed. No original Brown-topology metric identified. |
| [Dykema–Sukochev–Zanin arXivv1](https://arxiv.org/src/1509.03360v1) | DK-F: actual TeX§4 lines538–592 and Proposition4.7 lines680–701; matching HTML numbering | Explicit logarithmic metric and L1 bound verified in the source's diffuse finite/semifinite setting. The manuscript's affine map and determinant equality are directly proved; no broader source theorem is imported. |

### Literature-overlap conclusion at the checked scope

The bounded review covers the cited journal, arXiv, Hexagon, institutional/author and archive sources. It found the semicontinuity antecedent requiring C2 and the literal Azamov defects requiring C3. Classical trace/product laws remain credited as known. This is not an exhaustive novelty or priority result.

For A, the exact 1956 foundations and the complete article have now been read. For B, the affine injection C↦C−1, its inverse on the image, the trace-norm/metric inequality and the determinant expression are explicit; the original Brown-topology bridge remains unverified. For C, the exact counterexamples and their cited local archive formulas are checked, with two ink readings and leaf dates retained as limits. A failed access route is never treated as evidence that a mathematical assertion is false or absent.

## Prior-review reconciliation

The supplied prior REVIEW is explicitly a 2 December 2026 review of v1/v2 with a proposed v3 successor. Its per-hunk VERDICTS were read. The current source's v4 header, hash, and CHECK_HISTORY control which manuscript is audited.

| Prior review point | V4 reconciliation and present evidence |
|---|---|
| Known noninvertible multiplicativity and exact citation | Theorem1.2 remains valid. AH-F exposed the formerly unqualified source-use problem C3; final v5 now states the definition/proof repairs, and C3-F independently verifies the full product chain and representation reduction. |
| Azamov topology correction | Present at lines 119–120; K1 confirmed. It is not a new v4 defect. |
| Indirect Brown attribution | Explicit at lines 115–116; retained. C2 adds the separately located semicontinuity report without upgrading original-source access. |
| Positive-cone trace-norm proof | Present as Theorem B with proof lines 339–364; new run includes blind B-R reconstruction. |
| Nonseparable scope reduction | Present lines 366–376 and checked in A-R/A-F. |
| Yin locator changed from1.1 to1.3 | Present in v4 and freshly checked from actual deposited TeX/PDF in M-F. |
| Simon counting qualification | Present as Remark 2.2; source and combinatorial identity checked. |
| HKS locator carried as p.205 | Still present in v4 and repaired now by C1. |
| Title footnote, CC0, bibliography and prior checking history | Preserved as historical provenance; not counted as current checks. |
| Prior layout/build assertions and aggregate check score | Not reused as build, page-inspection, computation, or referee evidence for prepared v5. |

## Computation, referee, and final artifact gates

The computation gate is complete. The parent reran the original 3,533-byte program, Git blob30c8e7ba53cdc3c725799019da4ac257cee76d03, SHA-256 d1111f0e6a05283846b3ba49daf51effc62944a6652872a80fbd254622ca352e, from a fresh directory; all ten groups passed. The separate worker wrote and first executed the independent checker before reading either historical checker. It passed seven groups and 160 exact checks, including 28 rejected false equalities; the source hash is 8c6ccad360698de93abf5a03679398ebc41d6a52bf58d9da3d8b9c2731a9cff5. Its explicit scalar analytical control proves 2/e<4/5<1 using the positive exponential series.

The independent groups cover rank-one cutoffs/full products (48 checks), exterior coefficients (27), the original compact diagonal's finite products (43), nilpotent/Jordan multiplicity controls (11), the exact cyclotomic identity (6), noncommuting normalized positive matrices (20), and scalar normalization (5). These totals include the adverse controls. The additional unchanged 6,534-byte historical program, blob2f74d6145088e2d237b1fd0e208da1dc0262319f and SHA-25626ca6145905144e0566be7c07e06fc0a4d02e8dfb39905ce068be216f83b4a0c, passed44checks (41mathematical and3integrity) with its exact read-only fixture. The untruncated60-entry inventory identifies two unique substantive historical programs; both were run. All three processes exited0. The mathematical scope remains the explicit finite and scalar expressions; arbitrary infinite-dimensional conclusions come from the proofs.

The corrected-source review has a documented chain: V5-F reads the whole first corrected source; SC-F checks the three later source clarifications; C3-F reconstructs and checks the new noninvertible repair, with a byte-verified closing-history update; LAYOUT records the final seven-byte typesetting change and its exact reversal to the accepted mathematical source. No earlier review is silently extended to a changed hash.

| Final artifact / check | Exact identity and result |
|---|---|
| Final source | 50,694bytes; SHA-256 c7fd96a3ba60902d29b2b2399d8d01255b039eb5a2c50994911bce1c3d47b1f4 |
| Mathematical C3 referee source | 82cf431a3e50644fe135f8f06d038fa6ecd736840c42e76e130e60e36e55fc83; exact final layout reversal recorded in LAYOUT |
| Final PDF | 13pages,418,735bytes; SHA-2565d7fb68071b888bf4a4cf92e8632f62f2c78e14fb20fbedce926127e8915fec5 |
| Build | Final source-specific receipt: three exit-0 passes; no undefined references/citations; maximum horizontal overfull0.99664pt, below2pt; no overfullvbox |
| Visual review | All13final pages rendered anew at150dpi. Pages1–10/13 match exact PNG bytes from the immediately preceding directly viewed13page build; changed11/12 directly viewed again. No open visual finding. The earlier12page build is not used to certify this artifact. |
| Earlier stage receipts | Initial corrected stage: records/first_v5_build; source-clarification stage: records/source_clarification_build; first C3 stage: records/c3_first_build. These retain the historical build/page checks at their original hashes. |

| Gate | Final reconciled state |
|---|---|
| Baseline identity and all15numbered rows | Complete; original v4 hash/printed order retained. |
| Blind main A/B/C reconstructions and whole-v4 mathematical read | Complete, with recovered chronology and later fresh mathematical-anchor checks clearly distinguished. |
| M1–M3, C1–C3 and P1 | Corrections present and checked; counts3mathematics/3credit-and-citation/1presentation. K1 remains known and excluded from new counts. |
| Fresh primary/source recovery checks | Complete at AH-F/SF-F/H-F/M-F/G-F/DK-F's exact scopes. Earlier access-pending statements are superseded. |
| Independent and both original computational checks | Complete, with source hashes, fresh-directory metadata, adverse controls and execution receipts. |
| Complete corrected-source/nonauthor checking chain | Complete through C3-F and the final exact layout relation. |
| Three-pass build and every-page visual coverage | Complete for the exact final source/PDF pair above. |
| Brown original topology; Fack scan/OCR; PTT first printing; archive dates/two ink exponents | Retained evidence limits. The manuscript makes no unverified bridge, whole-printing or leaf-date claim and its proofs do not depend on resolving them. |
| Final audit-record/schema/package reconciliation | Complete: parent verified exact source/PDF/build/page/referee identities, the unified diff, all 15 numbered rows, the event schema, finding counts and every local evidence link. See records/PAPER_CLOSURE.json. Corrected next version ready. |

CHECK_EVENTS.tsv retains the five required columns. Original numbered claims use the v4 identifier and printed number; repaired unnumbered claims use v5:paper. Earlier events remain chronological observations, including their then-pending states. New fresh events explicitly supersede those states and the unqualified Azamov assessment; old build/page references point to preserved matching receipts. Dates do not invent unavailable individual timestamps. No published or externally posted version is asserted by this review.

This review covers only the first audit paper. No later-paper mathematical work was undertaken in preparing it.
