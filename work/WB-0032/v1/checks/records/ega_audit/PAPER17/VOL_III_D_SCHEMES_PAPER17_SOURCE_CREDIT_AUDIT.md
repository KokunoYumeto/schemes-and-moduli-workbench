# Paper XVII: theta quotients, spectral jets, and trace-class gates

## Scope and outcome

This is a source-aware audit by GPT-6 Astra (OpenAI), ChatGPT Pro mode; the effort setting is not exposed. It covers the twelve requested TRACE ledger bodies, the exact original Masullo passages on which they depend, selected later repair statements and proofs, and bounded classical inputs. It is not a blind reconstruction, a manuscript review, a full review of the 940-page book, or an independently executed Lean check. No central record or manuscript was edited.

The principal distinction is between the actual weighted closure of the polar-free theta image and the common kernel of the retained Mellin jets. Their equality is a substantial spectral-synthesis theorem. Reversing the erroneous monotonicity in the original projection proof does not prove that equality. A later public formalization now states precisely the missing equality for the actual theta image, with the strict boundary cutoff, and supplies an alternative proof. Its author-reported build and axiom checks are recorded separately from the bounded source reading performed here. The present paper can safely retain the annihilator equality as an explicit hypothesis while accurately crediting this later repair.

The fixed-character Green-operator argument gives a direct conditional route to trace-class compact-test and heat operators. Consequently, the original book's separate nuclearity argument need not be used to establish those fixed-sector conclusions. This does not assert nuclearity after summing all compact characters.

## Source identity and earlier work reused

The original is Alessandro Maria Masullo, *The Music of the Primes*, draft of 20 November 2026, 940 pages, at <https://math216.wordpress.com/wp-content/uploads/2026/11/the-music-of-the-primes.pdf>. The cached file is `research_cache/trace_det/masullo_20261120.pdf`, SHA256 `e039d3f6cf0a4b14f03c7edb85097752dd65c0a2fe543c76fe992be234f97bf5`. The hash was rechecked during this audit. Printed and physical PDF page numbers agree for the cited passages.

The earlier immutable audit `VOL_III_D_SCHEMES_TRACE_DET_PRIMARY_SOURCE_AUDIT.md` and its source/check tables remain the evidence for the earlier reading and four original-page images, particularly pages 417, 426, 446, and 454. Those old events are reused, not relabelled as new image inspections. The entire earlier audit was reread before the additional work. This audit's new full-page text readings are recorded in the accompanying source table. A context-truncated attempt to read pages 702–705 and 500 was discarded; those pages were subsequently opened successfully in bounded, untruncated calls.

The author's current home and original-post pages were opened again. A bounded search did not locate author-supplied TeX. A later repository has a machine-readable transcription, but its own complete transcription README calls it a reading aid and keeps the original PDF as reference; it is not author TeX. Its reported automated and model-assisted comparisons have not been rerun here.

## Requested ledger-body coverage

The cache is `work/ledger_cache/TRACE_DET_source_records.jsonl`; indices below are zero-based. All twelve selected bodies were read completely. The supplied cache has no separate `proof_text` field. Source extracts remain in `research_cache/paper17_ega/`, outside deliverables.

| Index | Existing identity | Actual supplied body | Assessment and exact boundary |
|---|---|---|---|
| 15 | `E:TRACE_DET:eq:masactualXi` | 16 lines, statement | The equation is part of MAS-10; do not count it as a separately supplied proof. |
| 16 | `E:TRACE_DET:eq:MasCharacterFull` | 14 lines, statement | The equation is part of MAS-11; full character proof is in index 50. |
| 17 | `E:TRACE_DET:proposition-2d54e718` | 5 lines, statement | The no-similarity assertion is proved in the full MAS-12 body, index 51. |
| 43 | `E:TRACE_DET:MAS-01` | 7 lines | Standard trace-class determinant/logarithm application; conditional on membership in the trace ideal, already known in the volume's Fredholm framework. |
| 44 | `E:TRACE_DET:MAS-02` | 2 lines | The zero test and scalar rescaling refute identification of an entire linear test family with one fixed nonconstant determinant. Elementary and correct. |
| 45 | `E:TRACE_DET:MAS-06` | 3 lines, statement | Nonzero compact smooth convolution on the full weighted line is not compact. A direct translated-bump check is given below; the original source proof is not present in this body. |
| 46 | `E:TRACE_DET:MAS-10` | 197 lines including full proof | Sector/trace-ideal/finite-flag route survives as a conditional theorem on the actual theta quotient. Exact norm-dense jet annihilator and finite independence remain hypotheses; no self-adjointness is inferred. |
| 47 | `E:TRACE_DET:MAS-07` | 2 lines, statement | Compact smooth Mellin multipliers have rapid vertical decay, incompatible with reciprocal-square values at unbounded zeros. Direct local check below; no inaccessible original proof credited as read. |
| 48 | `E:TRACE_DET:MAS-08` | 25 lines | The supplied statement separately assumes trace-norm continuity of the compact-test map. The Green factorization below discharges this assumption in the fixed sector once its trace-class Green operator is established. |
| 49 | `E:TRACE_DET:MAS-09` | 6 lines, statement | Strict positivity of the inverse-weight Fourier kernel follows from a positive Gaussian mixture and the Cauchy Fourier transform. Direct verification below. |
| 50 | `E:TRACE_DET:MAS-11` | 156 lines including full proof | Central Riesz removal, contragredient pairing, parity, and normalized determinant all retain the exact annihilator hypothesis. Standard completed Hecke inputs must use one consistent completion convention. |
| 51 | `E:TRACE_DET:MAS-12` | 133 lines including full proof | Conditional metric obstruction survives all spectral cases: off-axis nonreal eigenvalues, noncentral Jordan chains, or coalescing normalized eigenvectors at distinct real eigenvalues. It neither assumes GRH nor supplies the annihilator theorem. |

The old ledger's historical comments were read only as provenance. They were not converted into new proof checks. No blind-worker record was opened.

## Original norm and boundary jets

Masullo's compact-interval norm in Definition 9.2.2.9, Lemma 9.2.2.10, and equation (9.2.2.34), pp. 416–417, is not the error. Proposition 9.2.2.11, pp. 417–418, gives the reciprocal-weight dual description. In log coordinates the relevant squared dual norm is, up to the fixed compact-character factor,

\[
\int_{\mathbb R}e^{2bu-2\alpha|u|}|u|^{2m}(1+u^2)^{-s/2}\,du.
\]

All orders are admitted for \(|b|<\alpha\). At a boundary, integrability is exactly \(2m<s-1\); outside the strip it fails. With a zero of multiplicity \(N\), the number of retained boundary jets is

\[
\min\{N,\max(0,\lceil(s-1)/2\rceil)\}.
\]

The floor-plus-one formulation in Corollary 9.2.2.5, p. 414, and its later uses admit the divergent equality endpoint when \((s-1)/2\) is an integer. Equations (10.2.2.5), p. 446, and (10.3.2.4), p. 454, inherit that issue. In contrast, the original Proposition 9.1.2.5, p. 402, states and proves the strict inequality correctly. This is a correction to the universal functional criterion, not a claim that a particular zeta zero has multiple order.

## What the original density argument does and does not establish

The entire statement and proof of Theorem 9.3.2.6, p. 426, were read. Its spaces are intersections of kernels with more constraints as the height increases, so they decrease. Their orthogonal projectors converge strongly to the projector onto their intersection. Replacing them by their orthogonal complements gives an increasing family converging to the projector onto the closed span of the retained representers. That limit is the identity only on that closed span, unless a separate density theorem is available.

The earlier explicit counterexample remains decisive at precisely this level. For the positive multiplicative group, in the log coordinate \(u\), take the Gaussian derivative \(u e^{-u^2/4}\). Its bilateral Mellin transform is \(4\sqrt\pi z e^{z^2}\), with only the simple zero at zero. The kernel intersection then stays one proper hyperplane; its orthogonal complement stays one-dimensional. Neither family exhausts an infinite-dimensional ambient weighted Hilbert space. This example was already given in the Goyal and Naslund audits and in Refine Technologies' report; those exact primary passages have now been opened, so the credit does not rest only on the later project's index. Goyal's `paper/preprint.tex`, lines 275–278, Naslund's `review/trace-formula-obstructions.tex`, Appendix A, lines 318–319 (also `review/proof-audit.tex`, line 326), and Refine's `report.tex`, Issue 4, lines 187–193, all give the single-zero Gaussian example. The primary repositories are pinned in the source table. No relative priority among those reports is claimed.

The public index identifies Dev Goyal and Eric Naslund as the organizers of their respective audits. Their own READMEs disclose the model-generated material and human direction/prompting; Goyal's preprint has no personal author byline. Refine's title page credits Refine Technologies, Inc. and its review harness, while the outside index associates Ben Golub with the report. The bibliography therefore identifies the projects and source versions without converting project direction into a signed human proof. Only the exact local projection passages, plus the stated provenance passages, were read; the remaining reports were not audited here.

The actual theta quotient is defined in (10.2.2.1)–(10.2.2.2), p. 445. The proof of Theorem 10.2.2.1 on p. 446 reduces to the a-line argument on pp. 441–443 and Theorem 9.3.2.6. The a-line proof does not establish that the range of a finite-band projection on the actual annihilator is spanned by the listed zero jets. Injection into a larger Schwartz dual and finite linear independence do not supply this missing reverse inclusion. The stronger Schwartz-topology claims in Lemmas 9.3.2.4–5, pp. 425–426, do not automatically give density in the Hilbert dual norm.

Thus the original proof reduction does not by itself establish

\[
\overline{\Theta(\mathcal S_0)}=\bigcap_{\rho,m}\ker\ell_{\rho,m}
\]

in the stated weighted Hilbert topology. This identifies a proof gap. It is not a refutation of that equality or of Theorem 10.2.2.1's corrected intended conclusion.

## Later actual-theta synthesis repair

The current primary repository snapshot read here is `mccorvie/riemann-masullo`, commit `85e42e505b586f0fffe95572225664a8565b4724`, timestamp 2026-11-30T01:20:26Z. All recommendations below are pinned to that commit, not to a moving `main` branch.

### Definitions and exact public theorem

In `RiemannMasullo/Ch10_TraceSpectral/Sec1.lean`, lines 624–645, `existsUnique_globalThetaSobolevEmbedding` identifies the embedding with the weighted polar-free theta function almost everywhere; `globalThetaSobolev` is the topological closure of the image of that embedding. The surrounding notation identifies the input with the actual polar-free adelic theta space. These definitions do not manufacture the space by intersecting spectral kernels.

In `Sec2.lean`, `spectralBoundaryMultiplicity` at lines 733–742 uses the natural-number ceiling; `spectralStripMultiplicity` and `SpectralStripJetIndex` at lines 2090–2120 keep all interior orders and the strict boundary orders. `IsSpectralBasepointChoice`, lines 644–645, means that each unitary character extends the indicated norm-one character. `JetKernel`, lines 888–893, expresses the actual theta-membership/common-kernel equivalence.

The public `spectralStripJet_commonKernel`, lines 6600–6611, asserts precisely that equivalence for any number field, real center, half-width \(\alpha\ge0\), and Sobolev order \(s\ge0\), with the stated choice of unitary extensions. Its full displayed proof was read. The intermediate `spectralStripJet_approximation`, lines 6582–6594, constructs approximation by actual polar-free theta classes. The reverse-synthesis proof and the generic analytic synthesis theorem were opened in the exact ranges listed in the source table. `spectralStripJet_denseInterpolants`, lines 6644–6676, and `spectralStripMarkushevichBasis`, lines 8436–8445, supply the separate primal-density and biorthogonality conclusions. Totality of the dual functionals alone would not imply primal density.

The route uses wider-strip Blaschke multipliers, weighted Mellin–Plancherel convergence, and finite-dimensional divisor duality tested against polar-free generators. The generic synthesis theorem does not assume its desired density conclusion, but the analytic inputs supplying its hypotheses were not all recursively read. There are unrelated `sorry` occurrences later in `Sec2.lean`; the dependency closure of the cited declarations was not independently computed here.

### Historical repair and verification provenance

PR 6465, *Prove weighted theta spectral synthesis and the Hecke strip basis*, by contributor handle `sergmister`, was created 23 November 2026 at 12:19:54Z and merged at 22:19:31Z, merge commit `da5df0d492609d1a79b410cc9545d373eb340fa6`. Its full body was read. It identifies earlier inputs in PRs 6270 and 6379, reports build/lint/signature checks, and reports only `propext`, `Classical.choice`, and `Quot.sound` for the named synthesis, basis, and conditional trace declarations. Its successful full build used a separately described Chapter 1 repair on top of the parent; that detail is retained, not silently converted into a build of an untouched revision.

These are the contributor's reported checks. No Lean compiler, external kernel, paranoid comparator, or full dependency audit was executed in this audit. The current source interfaces and selected proof bodies are opened primary evidence, and the PR is primary evidence of reported verification; neither is described as our own replay. A citation may accurately describe a later exact formal repair while leaving this paper's main theorems conditional.

The separately pinned Hassana Labs repository, `leochlon/music-of-the-primes-lean`, commit `65c57c6c8974431cc9b88a1877879e0d567f336b` of 24 November 2026, explicitly leaves its analogous conclusion conditional on residue exhaustion. Its `ISSUES.md` Results 4–6 and issue 10 distinguish jet annihilation, reverse density, and primal-density assumptions. It should not be cited as a second unconditional verification of the equality.

## Nuclearity, continuity, and summation order

The full original proofs of Theorems 10.3.1.1 and 10.3.2.1, pp. 448–455, were read. A normalized dual Markushevich sequence does not itself bound the norms of the biorthogonal primal sequence. The a-line proof uses such a bound without establishing it. In the strip proof the displayed estimates end with scalar convergence for \(p>1\), while the needed trace-class endpoint is \(p=1\); the high-jet integration-by-parts estimate also requires factors depending on the jet order that are not controlled by the fixed Sobolev weight. Consequently those passages do not discharge trace-class membership or trace-norm continuity as written. This is a scoped proof audit, not an assertion that every nuclearity statement is false.

The later pinned repository has a distinct exact result in `Sec3_TraceClass.lean`, lines 1218–1262: `spectralStripConvolution_nuclear_of_summable_clusterTraceNorms` and the line analogue assert nuclearity for every number field, compact Bruhat test, real center, \(\alpha\ge0\), and \(s\ge0\). Despite the declaration name, the public theorem takes no summable-cluster hypothesis; its proof obtains the cluster data internally. The full terminal proofs and statement interfaces were read, with the introductory dependency description and the preceding all-basepoint cluster theorem.

PR 7535, by `szmikler`, was created 25 November 2026 and merged 26 November at 15:44:45Z, merge `1f2773c11e6d14b89c369bb6744e34e54a6358f5`. Its entire body was read. It reports compilation and the three standard axioms, and says explicitly that it does not prove convergence of arbitrary partial sums over individual zeros, a trace-norm bound, or uniformity in the test or parameters. It groups nearby zeros into finite clusters with summable trace norms. The old rectangular/single-zero trace-Cauchy gap 7241 remains separate. Its account says some older continuity declarations still pass through that old dependency chain. No current full dependency traversal was performed here.

The correct distinction is therefore:

| Claim | Evidence read here | Safe status for this paper |
|---|---|---|
| Actual theta-image/common-kernel equality | Original gap; later exact repaired declaration and selected proofs; external PR receipts | Explicit hypothesis, with precise later-source credit |
| Every compact Bruhat test acts trace-class on the full quotient | Later exact cluster theorem and terminal proof; external PR receipt | Reported formal repair; not our independent whole-proof verification |
| Arbitrarily ordered single-zero block sums converge in trace norm | Not supplied by the cluster theorem; PR explicitly separates it | Do not infer |
| Fixed-sector compact-test map is continuous into \(S_1\) | Green factorization below from the conditional trace-class Green theorem | Direct deduction under the paper's explicit hypothesis |
| Unrestricted character-summed continuity/uniform estimates | Not established by the fixed-sector argument | Outside that deduction's scope |

## Direct checks of the ancillary supplied claims

### Full weighted convolution is not compact

For \(w(u)=e^{2\alpha|u|}(1+u^2)^{s/2}\), choose a compactly supported smooth \(f\) for which \(h*f\ne0\). Translate \(f\) to a sequence of disjoint intervals tending to positive infinity and divide the translate by \(\sqrt{w(n)}\). On every fixed compact set in the translated coordinate, \(w(n+v)/w(n)\to e^{2\alpha v}\). Thus the input norms stay bounded and the output norms tend to a positive constant. Both supports escape to infinity, so the inputs converge weakly to zero. A compact operator would send that bounded weakly null sequence to a norm-null sequence. The value \(h(0)=0\) does not change the argument. This confirms MAS-06 without asserting that its absent original proof was read.

### No compact smooth reciprocal-square multiplier

For a compact smooth radial test, repeated integration by parts gives rapid decay of its bilateral Laplace transform as the imaginary part tends to infinity, uniformly for the real part in the fixed closed critical strip. The prescribed values \(-z^{-2}\), or \((c^2-z^2)^{-1}\) for fixed \(c\), have magnitude comparable to \(|\operatorname{Im}z|^{-2}\) along sufficiently high zeros. The zero set is unbounded. Taking a vertical-decay exponent larger than two gives the contradiction. This checks MAS-07 and requires neither RH nor a spacing hypothesis.

### Positive inverse-weight Fourier kernel

For the weights used in MAS-09 and MAS-12, write the polynomial reciprocal factor as a positive Gamma integral of Gaussians. The Fourier transform of \(e^{-2\alpha|u|}\) is a strictly positive Cauchy density when \(\alpha>0\); multiplication by a Gaussian corresponds to convolution with a strictly positive Gaussian density. Integrating those positive transforms proves strict positivity. Integrability of the reciprocal weight justifies Fubini; ordinary Fourier theory supplies continuity, evenness, reality, and decay. At zero width the Gaussian mixture itself supplies strict positivity when the reciprocal weight is integrable. The later no-similarity proof needs only positivity at zero, continuity, and decay, not pointwise positivity at every frequency.

### Green factorization and the heat boundary

In one fixed character sector let \(T_v\) be the strongly continuous quotient group with \(\|T_v\|\le e^{B|v|}\), and write \(A(h)=\int h(v)T_v\,dv\) as a strong integral. For \(\mu>B\), put \(g_\mu(v)=e^{-\mu|v|}/(2\mu)\) and suppose the already established conditional Green theorem gives \(K_\mu=A(g_\mu)\in S_1\). The distributional identity \((\mu^2-\partial_v^2)g_\mu=\delta_0\), with ordinary convolution and integration by parts, gives

\[
A(h)=K_\mu A(\mu^2h-h''),\qquad
\|A(h)\|_1\le\|K_\mu\|_1\int e^{B|v|}|\mu^2h(v)-h''(v)|\,dv.
\]

This proves trace-norm continuity on every compact-support test-function space and hence the usual strict inductive-limit test topology. The same identity applies to Gaussian kernels and their derivatives, using weighted \(L^1\) approximation or direct convolution. It proves \(H_t\in S_1\) and trace-norm continuity on compact subintervals of \(t>0\), with no independent invocation of the original nuclearity theorem.

Under RH after removal of the central block, the compact heat operator \(H_1\) has spectral radius strictly below one by the exact finite-flag spectrum and the zero-free neighborhood of the removed point. The semigroup law and boundedness for \(0<t\le1\) then give exponential large-time operator-norm decay; composing with a fixed trace-class \(H_\delta\) gives large-time trace-norm decay. Near zero, a trace-norm improper integral can be proved using the integrated Green identity and strong approximate-identity convergence multiplied by \(K_\mu\). This does not assert absolute integrability of \(\|H_t\|_1\) at zero. The signs and central-removal conventions must be fixed in the eventual manuscript before identifying the limit with \(R\).

## Compression and metric boundaries

The original definitions and proofs in §§10.4.1–10.4.2 were opened through p. 464. Theta invariance gives \(PA=PAP\) for the orthogonal projector \(P\) onto its complement. It does not give \(AP=PA\). Identifying the quotient with the orthogonal complement makes \(PA\) trace-class whenever the quotient operator is trace-class; it does not control the off-diagonal block in \(AP\).

For an already trace-class operator, the strong-cutoff limit is standard and is proved in the original Proposition C.3.6.5, pp. 705–707, which correctly imposes self-adjointness on the right multipliers. Corollary C.3.5.5, pp. 702–703, gives the increasing-projection case. These were read completely. This justifies projection-after-convolution limits once trace-class membership is supplied. The proof of Theorem 10.4.2.8, pp. 463–464, instead appeals to the unsupported uniform biorthogonal bounds and the earlier nuclearity estimate; it does not follow merely by commuting the projection and convolution. Its final incomplete-proof note was observed.

No general self-adjointness theorem is extracted from these passages. In particular, the sentence on p. 500 invokes self-adjointness only after a reduction to a positive nuclear operator; that specific invocation is legitimate. The actual weighted translation group is generally not unitary. A symmetric formula for an integral kernel must be evaluated with the correct measure and conjugation; a Fredholm determinant or real eigenvalues alone do not imply self-adjointness.

MAS-12 correctly uses \(\ker P_0=(\operatorname{Ran}P_0^*)^\perp\), and the orthogonal projection deleting the central adjoint-jet space is generally different from the Riesz projection \(I-P_0\). The possible finite set of real-axis zeros is retained in its all-axis growth argument, so the case split does not confuse a negative real eigenvalue with a nonreal one. The argument on the even exchange sector is unitary graph identification; internal parity is asserted only for a globally self-dual character.

## Classical completion and growth inputs

Masullo's pp. 122–124, Definition 3.2.1.2 and Proposition 3.2.1.3, already include the archimedean gamma factors in the notation \(L(s,\chi)\). They do not include the usual conductor exponential. The arbitrary norm-character poles are shifted: for \(\chi=|\cdot|^{-it_0}\), the poles are \(it_0\) and \(1+it_0\). The original spectral discussion on pp. 326–327 was also opened. One must not apply finite-L gamma completion twice or silently replace shifted pole factors by \(s(s-1)\).

Rajan's original 1998 paper, §1 pp. 280–283, was opened in full. It gives the unitary archimedean parameters, conductor completion, contragredient functional equation, normalized principal-character exception, entire order-one completion, and Hadamard factorization. Its local zero-count estimate on p. 282 gives \(O(\log(|t|+2))\) for a fixed character. The arbitrary imaginary norm twist is recovered by a vertical translation. This is an exact known-source citation, not a new proof of the classical Hecke theory.

Ramakrishnan and Valenza's original *Fourier Analysis on Number Fields* (1999), §7.4, pp. 276–280, was also read completely, including Lemma 7-18 and Theorem 7-19 with their displayed proofs. It separates the finite Euler product from the archimedean factors, proves nonvanishing in the absolute-convergence region, and gives meromorphic continuation, the functional equation, and the two shifted poles for a unitary norm character. The cited earlier global zeta-integral theorems are used as known inputs; their full earlier proof chapters were not read in this audit. The institutional-mirror PDF hash and exact text range are in the source table.

McMullen's 30 November 2023 author-hosted *Advanced Complex Analysis*, Theorem 3.10 and proof, pp. 77–78, and Theorem 3.15 with its surrounding canonical-product/minimum-modulus proof, pp. 79–82, were opened. They supply Jensen and Hadamard at precise locators. NIST DLMF §5.11(i), equation (5.11.1), supplies the sectorial logarithmic Stirling expansion. Together these justify the fixed-character order/growth and summability deductions with the actual gamma parameters. They do not provide a uniform conductor estimate unless such uniformity is separately retained.

## Remaining limits and handoff

The companion `VOL_III_D_SCHEMES_PAPER17_ANALYTIC_GATE_NOTE.md` gives an original source-aware proof of the one-generator regularization step and weighted strong multiplier convergence under explicit wider-strip and decay assumptions. It verifies that the cutoff rates can be chosen and that a bounded zero-free factor may contain singular boundary factors. It does not complete the arithmetic minimum-order identification, every weighted jet comparison, or all-character assembly. Those are the smallest remaining unverified dependencies of the full actual-theta application within this audit's scope.

The audit does not replay any later Lean build, certify all imported definitions, or establish the book's GRH conclusion. It does not turn the failed original projection proof into a refutation of spectral synthesis. No public-file absence or priority claim follows from the bounded search. No original source extract has been copied into deliverables; this report contains original analysis, exact locators, and short declaration identifiers. The accompanying source and event tables distinguish complete local units, partial proof-chain reading, externally reported verification, and reused earlier evidence.
