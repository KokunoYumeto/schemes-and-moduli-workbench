# Final correction referee: first paper, prepared version 5

## Verdict and scope

**The revised mathematical wording passes this targeted nonauthor referee check.** All three required mathematical corrections M1–M3 and the citation/credit corrections C1–C2 are present and accurate. I found no additional mandatory mathematical correction in the revised source. This verdict applies to the exact source hash recorded below; it does not certify publication, a build, rendered pages, or completion of the wider project.

Reviewer: the separate `/root/trace_foundations_reproof` instance, GPT-6 Astra Pro (OpenAI), in the collaborative ChatGPT Work session. The exact effort setting was not exposed. This is same-model review, following this instance's earlier statement-only reconstruction of Theorem A and subsequent whole-source review. It is not human, different-model, or formal verification. This instance did not write the manuscript or the revised TeX.

Fresh local verification completed on 6 December 2026, approximately 23:50 UTC. The parent prepares and checks the build and pages. No TeX was edited by this reviewer.

## Artifacts actually inspected

I read all 705 physical lines of the revised TeX, all 154 lines of the unified diff, and all 303 lines of CHANGES.md. Immediately beforehand I had reread the recovered record, the complete restored original source, CHECK_HISTORY.md, and the prior review; that separate fresh comparison is recorded in `records/TRACE_RECOVERY_REVALIDATION.md` at the project root.

| Artifact | SHA-256 freshly computed |
|---|---|
| Restored original TeX, 44,511 bytes, 665 physical lines | `e8baf5986113a60cc02fca79d4c17823836660a73c2a685ca6959936ff707764` |
| Revised TeX, 46,913 bytes, 705 physical lines | `de738ad07de3b808336ea4707ab06452d7959915598163487f9a85624954140a` |
| next_version.diff, 10,508 bytes | `745ec9b7c70eb9dd6cb19dcf785f8e78d86ae4269e09c491ccc0e11bb7292297` |
| CHANGES.md, 10,788 bytes | `a13912448bb37000227bf252aa54575f576b5d2fff2af3cf246e4f4a41df038f` |

The original is under `/tmp/complexity_joint_inputs/PART_A/AUDIT/papers/01_2611.01497v4/source/`. The revised source, diff, and change log are under `/workspace/scratch/c80dffcaa5c0/COMPLEXITY_JOINT/PART_A/AUDIT/papers/01_2611.01497v4/`, with the revised TeX in `next_version/`. Both TeX files are named `lidskiis_trace_formula_and_the_fuglede_kadison_determinant.tex`.

A newly generated unified diff from these exact original and revised files equals the supplied next_version.diff byte for byte. All three lettered theorem environments, both known-theorem environments, both propositions, both lemmas, all five proof environments, and all five examples are textually unchanged. Thus the revision has not silently enlarged a theorem hypothesis or conclusion or replaced a proof. The changes concern explanatory text, source credit, locators, and provenance. The two new bibliography entries have distinct keys; every citation key used in the revised source has a matching entry.

## Correction-by-correction determination

| Item | Original location | Revised location | Determination |
|---|---|---|---|
| M1: normalized logarithm and scalar subtraction | 164–169, especially 166–167 | 182–192 | Correct exact identities and correct treatment of infinite traces. |
| M2: universal exclusion of other limits | 386–387 | 409–411 | Correctly restricted to the discontinuity example and the limits actually proved in Theorem B. |
| M3: universal exclusion of larger domains | 498–500 | 522–529 | Correctly restricted to the five assertions of Theorem C and the questions formulated in this paper. |
| C1: HKS page locator | 117–118 | 117–118 | Correctly changed to pp. 204–205; primary-page verification is attributed to the parent/source reviewer, not newly performed here. |
| C2: topology comparison and semicontinuity credit | 164–165 and 524 | 164–180 and 548 | Exact topology maps are supplied; earlier reported work is acknowledged; the unverified Brown topology is expressly preserved; collective novelty wording is removed. |

### M1: domain and logarithm identities

For the positive bounded C in Theorem B and epsilon greater than zero, the revised identity

\[
\frac{C+\epsilon1}{1+\epsilon}-1
=\frac{C-1}{1+\epsilon}\in\mathcal J
\]

proves that the regularized operator remains in the same affine domain. Scalar functional calculus on the spectrum of C gives exactly

\[
\log\!\left(\frac{C+\epsilon1}{1+\epsilon}\right)
=\log(C+\epsilon1)-\log(1+\epsilon)1.
\]

The subtracted scalar is log(1+epsilon), as now printed. Since the regularized logarithm vanishes at the scalar 1 and has scalar derivative bounded by epsilon inverse on the nonnegative axis, its absolute value is bounded by epsilon inverse times |C−1|. The operator difference is therefore trace class. At C=1 and infinite trace, the two terms on the right each have trace positive infinity, whereas their operator difference is zero. This explicitly verifies the revised warning against separately tracing and then subtracting the terms. No infinity-minus-infinity operation enters the proof.

The literal text contains no stronger assertion about unregularized logarithms or arbitrary elements outside the stated positive affine cone.

### C2: exact topology maps and their limits

Write J for the bounded trace ideal in the paper. The identity map

\[
\mathrm{id}:(J,\|\cdot\|+\|\cdot\|_1)
\longrightarrow (J,\|\cdot\|_1)
\]

is continuous because its target norm is at most its source norm. Its inverse, as a set map, has the same formula. In the commutative finite algebra L-infinity(0,1), take

\[
K_n=n\mathbf1_{(0,n^{-2})},\qquad C_n=1+K_n.
\]

Then C_n is positive and bounded for each n, |K_n| has integral 1/n, and its essential supremum is n. Consequently K_n converges to zero in trace norm while its sum norm equals n+1/n. This proves the claimed failure of continuity of the inverse on J, and the translated sequence proves it on the positive affine cone. The paper's sentence about what Azamov's stated topology alone supplies is an assertion about this missing topological implication; it does not assert that Theorem B is false or unavailable by another argument.

For the second comparison, define the map on the precise cone

\[
P=\{C\in\mathcal M:C\geq0,\ C-1\in J\},\qquad
\Phi:P\longrightarrow\mathcal L_{\log},\quad\Phi(C)=C-1.
\]

It is well defined because

\[
\tau\log(1+|C-1|)\leq\tau|C-1|<\infty.
\]

Its image consists of bounded self-adjoint T in J with T at least −1; the inverse on that image is T mapped to 1+T. Hence it is an actual injection with the displayed inverse, rather than an identification of unrelated domains. For C,A in P,

\[
d_{\log}(\Phi(C),\Phi(A))
=\tau\log(1+|C-A|)
\leq\|C-A\|_1.
\]

This proves continuity into the stated logarithmic metric directly. Since 1+Phi(C)=C and C is positive,

\[
\Delta_\tau(1+\Phi(C))
=\exp\tau\log|C|
=\exp\ell(C),
\]

including the value zero when ell(C) is negative infinity. These deductions hold with the paper's faithful normal semifinite trace; no type-II restriction is needed for these particular identities and estimates.

The new paragraph attributes the earlier semicontinuity report to Dykema–Kalton in their type-II-infinity factor setting. It then identifies the explicit metric used by Dykema–Sukochev–Zanin and states the estimates just proved. Crucially, it says that Brown's original topology has not been checked against this metric. That missing source comparison is not filled by the displayed inequality, and the revised text does not claim otherwise. It makes no priority claim for the semicontinuity statement and proves the arbitrary semifinite result directly.

The preliminary inference, made during the earlier investigation, that Brown's natural topology had been identified with the later explicit metric was withdrawn before the recovered final verdict. The present source correctly reflects the qualified final position, not that preliminary inference. This referee does not certify a Brown-to-Theorem-B implication through an unverified topology identification, nor a historical arbitrary-semifinite theorem from the inspected type-II-infinity report.

### M2: the stated discontinuity and proved paths

The revised Section 5 introduction now says that the example shows failure of determinant convergence under trace-norm convergence alone. This is literally supported by the unchanged example: the positive invertible a_n has trace distance (1−exp(−n))/n from 1, while its determinant is exp(−1) and the determinant of 1 is 1. Thus the replacement remains valid although its wording uses the determinant rather than the logarithmic trace. Theorem B's logarithmic convergence also implies its determinant convergence, including the negative-infinity endpoint, by continuity of the exponential with exp(−infinity)=0.

The replacement makes no assertion excluding other valid regularizations. The spectral-floor construction recorded in CHANGES.md is a correct reason to remove the original universal sentence: for 0<delta<1, C_delta=max(C,delta1) stays in the positive affine cone, has trace-class regularized logarithm, satisfies

\[
\|C_\delta-C\|_1\leq\frac{\delta}{1-\delta}\|C-1\|_1,
\]

and has logarithmic trace tending to ell(C), by monotone convergence of the negative logarithmic parts while the positive parts stay fixed. No additional assertion about that construction was inserted into a theorem.

### M3: concluding scope

The actual revised sentence is slightly different in syntax from the earlier literal draft sent for checking, but has the same mathematically restricted scope. It explicitly refers to the particular extensions and continuity assertions in Theorem C's five parts and to the mathematical questions formulated in this paper. It does not claim maximality of 1+J or exclude all multiplicative extensions.

The prior obstruction to the universal sentence remains valid: the set E={zA: |z|=1, A in 1+J} is closed under multiplication, |zA|=|A|, and (zA)(wB)=zwAB. The known product law therefore defines the same multiplicative spectral-logarithm determinant there. For infinite trace, z1 with z different from 1 belongs to E and lies outside 1+J, since the trace norm of (z−1)1 is infinite. This is compatible with every stated part of Theorem C, particularly its obstruction to a total scalar-plus-compact extension agreeing with all positive scalars. The revised conclusion no longer conflicts with this explicit extension.

The adjoining historical paragraph retains the limitation to inspected evidence and the need for a first-printing collation. The introductory reference to the remaining historical question is read within this same expressly stated scope; it does not reintroduce a maximal-domain theorem.

## Carryover of the earlier mathematical referee

The full revised-source read and exact environment comparison preserve the earlier conclusions: the coefficient-domination and three-sector arguments, Theorem A including the quotient by the closed span of all nonzero primary spaces, Theorem B including its negative-infinity case, the faithful separable-representation reduction for the product law, and the five examples retain their checked arguments. No new mathematical gap was found.

The small outline correction at lines 149–150 now says “closed span,” consistent with the actual proof. The scope of algebraic multiplicity, the need for the quotient, and the trace-class restriction/compression have not changed. The earlier blind proof remains a separate statement-only reconstruction; this subsequent source read does not retroactively alter its status.

The historical deductions are unchanged. This reviewer does not convert the unchanged historical-source assertions into newly verified primary-source readings: the recovery addendum and source-audit records specify which documents were actually opened by which reviewer.

## References, provenance, and limits of this check

- The revised HKS locator is pp. 204–205: Definition 7.4 on p. 204 and Propositions 7.5–7.6 on p. 205. The parent/source reviewer checked those primary pages. This role checked the literal correction and its consistency with that supplied result; it did not reopen the published HKS pages.
- The new Dykema–Kalton reference gives the article in Annales de l'Institut Fourier 55(3), 931–971 (2005), DOI 10.5802/aif.2118, and cites Section 6, p. 958. This matches the primary PDF read during the pre-interruption literature check, as documented in the recovered record. That report is indirect evidence about Brown's original Appendix; Brown's original was not opened.
- The new Dykema–Sukochev–Zanin reference explicitly identifies arXiv:1509.03360v1 (2015) and cites its Section 4, Proposition 4.7, pp. 7–9. This matches the preprint version read in the earlier check. It does not silently substitute page numbers from the later published article, whose PDF this role did not inspect.
- No fresh external source fetch was performed in this final local referee. Freshly verified evidence here is the restored and revised local text, their hashes and diff, the exact mathematical maps and estimates, and the absence of changes to the theorem/proof/example environments. Earlier primary-source readings and source-worker results remain separately attributed.
- The version-4 authorship wording has been preserved as history rather than reassigned to version 5. The added audit sentence properly states that the current exact effort setting was not exposed. This role directly verifies its own blind reconstruction of A and this separate wording review; the joint records supply the attribution of the other instances' B and C reconstructions. The model family has not been relabeled as different-model verification.
- I did not independently verify the parent's client-timezone/date metadata, rebuild the document, inspect rendered pages, repair external links, submit a version, or inspect a later paper. Those activities are outside this referee record.

**Completed gate:** final mathematical and literal referee of the revised source at the recorded hash, with no further mandatory correction identified. **Remaining outside this gate:** the parent's build, rendered-page, source-link, and release checks, and any primary-source comparisons explicitly retained as unverified. The paper is not declared finished by this record.
