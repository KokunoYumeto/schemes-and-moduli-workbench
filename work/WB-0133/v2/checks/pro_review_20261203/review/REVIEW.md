# Review of hexagon:2612.00161v1

3 December 2026. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode, stage 2, worker `review_s6_45_aut`.

## Verdict

The posted proofs support the stated conclusions, with the named inputs at their stated scopes. The principal improvement is a stronger hypothesis: Theorems 1 and 2 hold for every **compact connected complex threefold with b₂(X)=0, e(X)>0 and a(X)>0**. Integral vanishing of H² is unnecessary. Poincaré duality gives e=2−2b₁−b₃, and the alternating middle pairing makes b₃ even; positivity therefore gives b₁=b₃=0 and e=2. Every remaining use is rational, including the component count and the obstruction to an effective divisor on a Kähler torus. This strengthening is proved in the next version, not inferred from a search result.

The fixed-point lemma also admits a stronger and shorter form: a compact connected complex torus acting on a connected reduced complex space acts trivially if it fixes one point. Compactness puts all nearby orbits inside a single coordinate neighbourhood. Their coordinate functions are constant on the compact connected torus, so the fixed locus is open as well as closed. Normality, a smooth fixed point, and the unlocated appeal to Cartan linearization can all be removed. The stronger lemma simplifies the normalized root-cover argument in Theorem 2.

The rest of the revision makes three steps explicit: first kill the Chern-class torsion by divisibility and only then choose the sufficiently positive base twist; obtain one anticanonical power on the Hopf branch by countability and analytic semicontinuity; and obtain the orders 2, 3, 4, 6 of the nontrivial unit eigenvalue from its integral quadratic polynomial. It also supplies a proof overview and states the actual scope of this stage's checks in the closing paragraph. The title, empty author line, CC0 dedication and both records addresses are preserved.

## Whole-paper review

This paper has no GPT original against which a mathematical diff can be reviewed. All nine numbered statements, their proofs, equation (1), the numerical assertions, and the cited uses were therefore checked. `VERDICTS.tsv` covers all three supplied change-register rows and the individual statements. `PROOF_AUDIT.md` records the proof by steps, including the complete reasoning for the stronger hypotheses and lemma. The full proofs are printed in `next_version/paper.tex` and its seven-page PDF.

The two substantial external mathematical inputs specific to this argument remain S6 II, Proposition 6.18 (the torus/Hopf alternative) and Proposition 21.3 (the sign with trivial rational torus monodromy). Their attached statements and proofs were opened at the permanent labels, and their hypotheses were compared with the strengthened theorem. This review does not certify every statement in the 787-page source paper. CDP20 Theorem 2.1 is used only for a **nonholomorphic** meromorphic map; its holomorphic-fibration Theorem 2.2 and Corollary 2.3 are not used as valid obstructions. HKP's nonhomogeneity result is used only in algebraic dimension zero, as expressly formulated in LRS Theorem 5.2.

The source analysis confirms the stated limitation of HKP Corollary 1.3. Its coefficients of dependent vector fields are meromorphic and become constants only after using a(X)=0. The comb value h⁰(T)=2m+1 comes from S6 II Proposition 23.4, not directly from Viaclovsky's existence theorem. At m=12 it is 25, so the unconditional bound h⁰(T)≤2 fails. This is a source comparison and a checked consequence of the cited comb calculation; this stage did not construct new six-spheres.

## Separate checks and limits

A separate worker of the same model independently reconstructed the Betti reduction, the component count, and the initial automorphism reduction from their statements, then read the posted proof and made a targeted check of its eigenbundle argument. That worker separately checked the two substantive improvements before they were finalized. A further worker, without reading AUT, recovered the fixed elliptic subtorus from the moving-base monodromy but stopped at the extension issue. These are recorded at their actual scopes. **No complete independent re-proof of the negative-degree argument is claimed.** The completed whole-paper check is a targeted proof check, with the two corrections separately checked as required by the review supplement.

The numerical program was written from Chern roots, Betti vectors and quadratic polynomials. It verifies the Riemann–Roch expansion, finite cases of the Betti reduction, allowed eigenvalue orders, endpoint-weight arithmetic, and the elementary comb section count. It rejects the deliberately false controls obtained by dropping b₂=0, compactness of the acting group, or its connectedness. These finite computations are not certificates of the analytic arguments or of the imported surface classification.

All seven PDF pages were rendered and visually inspected. A clean-directory build using only delivered source and code completed three passes, with zero overfull boxes and zero undefined references. The numerical output and revision reconstruction matched exactly. `BUILD_AND_VISUAL_QA.json` records those facts and the source/PDF hashes. The generator can reproduce the revision from the delivered diff without returning an unchanged copy of the posted paper.

Historical statements in the closing provenance paragraph about checks and searches on 1 December are retained as historical attribution; none is entered as a fresh event in this stage. `CHECK_EVENTS.tsv`, `CITATIONS.tsv`, and `LITERATURE.md` describe only work done on 3 December 2026. No external source or unchanged attached paper is included in this package.

next_version/: weakens Theorems 1–2 and Remark 7 to b₂=0 with connectedness explicit, strengthens Lemma 8 to connected reduced spaces, and supplies explicit torsion, semicontinuity and eigenvalue steps, with checked source, PDF and diff.
