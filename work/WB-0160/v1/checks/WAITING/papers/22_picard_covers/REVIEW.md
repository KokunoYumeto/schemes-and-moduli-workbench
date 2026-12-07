# Paper 22 review — checks complete

Model: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime). Date: 7 December 2026 UTC. Texts checked: message006 intake and the revised complete paper, with exact hashes below.

State: **posting-ready; all checks and release assembly complete**. Papers 01, 08 and 05 are complete. No later paper has begun.

## Intake, working version and review scope

The authorized message 006 source is pinned by `records/p22_source_intake.json`. Root and the nonediting whole-paper referee each read the entire incoming source. Its inventory contains **24 formal items, 20 proof environments, 73 displays (19 numbered and 54 unnumbered), 21 citation commands/key occurrences, and 7 bibliography keys**. The inventory records exact labels, locations and hashes.

The revision has **25 formal items and 21 proof environments, each with a motivating outline**. All three main theorems remain in Section 1. The original full proofs remain in the paper, together with the added reduction and source-correction proof. The current source snapshot is SHA-256 `578f4d6284aca0ccfe9d06fb2153c3f64c2fc83f0b7249dea1722cadb1a62be9`, with **11 used bibliography keys and 29 citation occurrences**. It includes the Kumar–Parameswaran qualitative predecessor, the completed-reconstruction provenance, the discriminant-glyph correction, and the alphabetized reference list. This is the exact approved source in posting_ready.

The nonediting referee read the complete intake, then the revision diff, all 21 outlines, and the full new proposition at source SHA-256 `7a28c12c0096c467a0990556db07c3700f720df7dfad70278158435fea922832`. Root applied the requested precision edits, made the henselian/completed-field comparison explicit, and added Saïdi’s credit. The subsequent mathematical review covered source `c2bd3eacb7f1cbf8ef490423e92643f726cf3ac81d9ce455f5d59da483dff884`; the Kumar–Parameswaran paragraph and final provenance were reviewed separately before insertion. Root has now accepted the exact corrected source, the complete frozen comparison, and the final PDF’s build and page appearances. Release assembly is complete.

The December 1 author/referee readings and partial statement-only attempts remain historical evidence with their original limits. They are not retrospectively described as complete independent proofs. The complete reconstruction described below was produced during the December 6–7 audit.

## Mathematical and production gates

| Gate | Current evidence and status |
|---|---|
| Theorem 1.1: linear/projective representation counts | **Mathematical PASS.** Root read the complete frozen reconstruction. The manuscript referee then read its complete mathematical body and performed a post-freeze comparison, finding no remaining gap. |
| Theorem 1.2: fixed field-character count | **Mathematical PASS.** The same complete reviews checked the coefficient-cover construction, actual twisted scalar action, wild field-image order, and degree/phase cancellation. |
| Theorem 1.3: complete-local-algebra cover count | **Mathematical PASS.** The earlier complete cover-only reconstruction was accepted by root; the complete parent reconstruction incorporates its argument and exposure record. Both the parent proof and the referee comparison include disconnected sources. |
| Amendments | **PASS.** Both complete reviews cover empty boundary and disconnected source. The fresh empty-boundary proof uses the proper-curve generator bound, while the manuscript uses its added-point reduction. |
| Reconstructor’s written post-freeze comparison | **PASS.** Root read all 418 lines and the entire manifest. The frozen comparison has 55,878 bytes, SHA-256 `847560a893b207ad61c9d8194f7c763556be58d5af15a545201dc2a29db8e973`. Its full structured-Isom argument is accepted. |
| Build and actual page inspection | **PASS.** The corrected 26-page PDF at source `578f4d62…` passed three builds with no final undefined-reference, undefined-citation, rerun, or overfull-box warnings. All 26 pages have actual visual coverage: root pp. 1–13 and referee pp. 14–26, with the corrected glyph and reference pages accepted. |
| Final production and release | All substantive mathematical, exact-version, build and visual checks are complete. The exact approved files and release records are assembled in posting_ready. Public posting has not occurred. |

The complete frozen reconstruction is 154,193 bytes, SHA-256 `6da85d1099800594cf2927597c875adcf75a2750feb21fd215500cc53c2fc3f2`. Root read all of its mathematical Sections 0–12 and the complete exposure inventory before authorizing target comparison at approximately 01:45–01:46 UTC. The referee subsequently read the full mathematical body and references, reread the critical construction, and supplied the explicit finite-type Isom explanation. The referee did not independently audit every exposure-log entry in Appendices A–B; its own access began only after freeze and authorization.

This is a separate instance of the same model with disclosed public-primary-source reading. Incomplete retained URL/query metadata from the first search remains an explicit provenance limitation. The cover portion uses Saïdi’s published proof with its precise scope disclosed. No target access before freeze, human checking, proof-assistant verification, or numerical work by the isolated reconstructor is claimed beyond the recorded evidence.

## Presentation decision

A single result paper with complete proofs inline is appropriate for the 26-page candidate. The representation count is the primary result; the complete-local-algebra count is the related secondary result. The revised title is **Fixed local types give quadratic rank exponents for curve representations**. Credit for the cover strategy remains explicit in the abstract and introduction. All 20 inherited proofs and the added source-correction proof have motivating outlines. No external record substitutes for a mathematical proof in the paper.

## Root statement inventory

The following numbers are those of the incoming source. Every listed item passed root’s stepwise check and the referee’s intake check. The later revision, reconstruction, and comparison reviews and their exact-version limits are described above.

| Incoming item | Identifier | Root | Referee, intake |
|---|---|---|---|
| Theorem 1.1 | `theorem-p11-linear` | PASS | PASS |
| Theorem 1.2 | `theorem-p11-semilinear` | PASS | PASS |
| Theorem 1.3 | `theorem-p11-covers` | PASS | PASS |
| Lemma 3.1 | `lemma-p11-lattice` | PASS | PASS |
| Lemma 3.2 | `lemma-p11-jets` | PASS | PASS |
| Example 3.3 | `example-p11-threshold` | PASS | PASS |
| Lemma 3.4 | `lemma-p11-slopes` | PASS | PASS |
| Lemma 4.1 | `lemma-p11-resolution` | PASS | PASS |
| Remark 4.2 | `remark-p11-equal` | PASS | PASS |
| Lemma 4.3 | `lemma-p11-transfer` | PASS | PASS |
| Proposition 4.4 | `proposition-p11-atlas` | PASS | PASS |
| Lemma 5.1 | `lemma-p11-open` | PASS | PASS |
| Lemma 5.2 | `lemma-p11-bezout` | PASS | PASS |
| Lemma 6.1 | `lemma-p11-twistedh2` | PASS | PASS |
| Lemma 6.2 | `lemma-p11-localh1` | PASS | PASS |
| Lemma 6.3 | `lemma-p11-scalardifferent` | PASS | PASS |
| Corollary 6.4 | `corollary-p11-localchoices` | PASS | PASS |
| Lemma 7.1 | `lemma-p11-skew` | PASS | PASS |
| Lemma 8.1 | `lemma-p11-charzero` | PASS | PASS |
| Lemma 8.2 | `lemma-p11-locallift` | PASS | PASS |
| Lemma 8.3 | `lemma-p11-patching` | PASS | PASS |
| Example 9.1 | `example-p11-as` | PASS | PASS |
| Example 9.2 | `example-p11-rankone` | PASS | PASS |
| Example 9.3 | `example-p11-wildfield` | PASS | PASS |

The added item is `proposition-p11-discriminant-correction`; root and referee checked its complete proof in the working revision. It was not part of the 24-item intake inventory.

## Findings and mathematical scope

There are **19 paper 22 findings: 9 mathematics, 5 credit/citation, and 5 presentation**. The first two mathematical entries strengthen statements that were already true. The remaining seven mathematical entries concern identified errors in external proof text; they are not seven false theorem statements in the submitted manuscript. The global table has 77 findings: 24 mathematics, 25 credit/citation, and 28 presentation.

**Removed hypotheses.** Theorems 1.1–1.2 now allow an empty boundary. Adding one point with trivial complete local type gives the reduction, with $2+g\leq 2(1+g)$; the proof does not misuse affine $H^2$ vanishing on a proper curve. Theorem 1.3 now allows a disconnected smooth projective source. Arbitrary permutation actions, normalization in products of function fields, and componentwise patching give the same total-degree bound. For genus zero and $D=0$, the sole degree-$n$ class consists of $n$ disjoint identity covers.

**Substantive source defect and strongest proved repairs.** For the tame cubic $t=s^3$ in characteristic 2, de Jong–Katz’s discriminant map has normalized discriminant

$$
(t-a_0)^2+\frac{4a_1^3}{27}.
$$

Its special origin fibre is $k[[a_0,a_1]]/(a_0^2)$, so the claimed finite map is not finite. The prescribed lift $D=t(t+2)$ has the correct special discriminant and is generically reduced, but coefficient comparison forces $a_0=-1$, contradicting reduction to $s^3$. The complete normalization argument treats an arbitrary power-series lift and persists after finite DVR extension. Thus the counterexample refutes the local fitting assertions in Lemmas 4.4–4.5. It does **not** refute the global statement of Proposition 4.2.

The new proposition proves the exact cubic criterion over $W(k)$, with $v(2)=1$: for $b_0,b_1\in 2W(k)$, a lift after finite extension exists exactly when $b_1\in 4W(k)$ and $b_0-b_1^2/4\in 8W(k)$. It also proves a general sufficient repair when $p$ exceeds every local factor degree; this need not require $p$ to exceed the sum of those degrees. The paper’s cover argument instead lifts fixed local algebras and uses the resulting common discriminant.

**Other source corrections.** The records distinguish the de Jong–Katz arrow/discriminant-label slips, Crainic’s three proof-text corrections, the free-generator index in Stacks 02HT, missing completion hats in 09EJ, and the Pappas–Rapoport Proposition 2.2 intermediate conjugation reversal. The Crainic p. 2 placement of a factor that is zero under the hypotheses is explicitly excluded from the false-identity count. These corrections do not refute the relevant lemma/proposition statements. A further displayed-identity correction in Viehmann–Wedhorn Theorem 6.31 is **audit-only**: the corrected factor preserves the required coset containment, and neither Theorem 6.31 nor Corollary 6.32 is refuted.

**Credits and comparison.** Harbater’s exact $p$-group count, as stated and reproved by Katz (1986, Theorem 2.1.4 and §§2.2–2.4), already gives the indicated quadratic-rank exponent for the $p$-group-image case. The one-Sylow-subgroup argument has no extra subgroup-counting factor and does not prove the arbitrary-image theorem. Pappas–Rapoport (2009, Proposition 2.2 and Lemma 2.3) receive credit for the Frobenius-contraction method, with the manuscript’s different conventions and prescribed-jet variant stated precisely. Saïdi (2004, Proposition 1.6) supplies the closest non-Galois local-to-global existence theorem; its uniqueness wording and any lifting of a prescribed local Galois action are not used. Luo’s pinned version 2 is cited at Theorem 1.3, with its odd cross-characteristic coefficient hypothesis and other scope restrictions. A bounded 34-query literature search found no matching full arbitrary-image quadratic theorem; it does not establish exhaustive novelty.

**Additional qualitative credit and scoped source correction.** Kumar and Parameswaran’s formal-orbifold finite-generation theorem already implies qualitative finiteness for a fixed finite target and fixed local kernel fields. The introduction now cites Definition 2.6(3) and Corollary 2.39 of arXiv:1512.03235v1, with the published 2019 bibliography identified separately from the preprint numbering. The finite bound $|H|^d$ does not supply the paper’s uniform quadratic rank exponent; the deduction also covers a fixed semilinear target. Root, the source worker, and the referee read the complete nearest finite-generation argument.

The same pinned v1 prints $d(2g(X,P)-1)$ in Theorem 2.20. The identity map of $\mathbf P^1$ with trivial data gives $-2=-1$ under that display. Replacing $-1$ by $-2$ gives the finite-separable-cover formula
$$
2g(Y,Q)-2=d(2g(X,P)-2)+\deg D.
$$
The complete repair follows from different transitivity, the definitions of orbifold genus and ramification divisor, and ordinary Riemann–Hurwitz. This unused typo does not affect Corollary 2.39 or the manuscript’s counting proofs. The published 2019 formula was not compared; the finding is restricted to v1.

**Final presentation corrections, P05.** Actual PDF inspection found four occurrences of `\mathcal\Delta` rendered as a centered dot. Root replaced them with `\Delta` and moved the Pappas–Rapoport bibliography entry after Mondal to restore alphabetical order. These notation and ordering edits do not change a mathematical statement. They extend the existing P05 presentation finding; no additional finding is counted. The corrected rendering and alphabetical reference order have passed final acceptance.

## Exact controls and their limits

Four core programs have clean isolated reruns, and the audit-only Viehmann–Wedhorn supplement has a separate clean rerun receipt. All use the Python standard library and no input files. The main definition program covers 48 trace cases, 48 strict-threshold jet cases, 42 actual cyclic scalar actions, and all 5,913 permutations through degree 7. Other controls compute the cubic trace discriminant and reject specific source identities. The Laurent implementation retains all terms and asserts a support bound; it does not silently truncate terms that later shifts could recover. The cotangent control differentiates $x^2$ before reducing the relation.

These are exact finite checks, not computer proofs of the geometric counting theorems. In particular, the partial-resolution control takes the geometric Ext range as input and checks the resulting degree arithmetic. Infinite-dimensional, deformation, slope, patching, and component-count arguments require the separate mathematical readings. No human or proof-assistant verification is claimed.

## Evidence and completed release

The principal mathematical receipts are `records/p22_source_inventory.json`, `records/REFEREE_picard_covers.md`, `records/p22_fresh_root_acceptance.md/.json`, `records/p22_referee_fresh_comparison.md/.json`, and the earlier `records/p22_cover_child_root_acceptance.md`. The reconstructor’s separate `records/p22_postfreeze_comparison.md` is complete as a written record and has passed root’s complete reading and acceptance. The frozen proofs were not edited during record consolidation.

The 19 findings and their counts are recorded in `records/p22_working_findings.json` and `WAITING/FINDINGS.tsv`. Exact source scopes are retained in the source receipts, novelty search, p-group comparison, and `records/p22_kumar_parameswaran_verification.md`. The fresh-proof literature supplement brings the global inventory to **167 bibliography entries, 166 literature rows, and 154 normalized works**: 132 manuscript-used keys and 35 audit-only keys. Mumford and Heintz are fresh-reconstruction inputs, not new manuscript citations. The Esnault–Shusterman–Srinivas and Hashemi–Heintz–Pardo–Solernó entries remain exploratory audit-only sources with their stated limits.

The exact finite-run receipts remain `code/picard_covers/clean_reruns.json` and `background_clean_rerun.json`. The earlier 26-page candidate is preserved in `records/p22_candidate_build.json`. The later pre-correction build, source SHA-256 `a7b7c3a9b3fb85b2ae9847548e8b5a5d5ac0b2dd4ff49eab25ad2319b55100ed` and PDF SHA-256 `046df8d79db7b755b3ec5537601c45a8266513b2d7e112ce6e4a42696214a5ef`, led to the actual visual corrections recorded in `records/p22_referee_visual_receipt.json` and `records/p22_visual_correction.json`. These are historical build identities, not the final artifact manifest.

Root’s complete comparison acceptance is recorded in `records/p22_postfreeze_root_acceptance.md/.json`. Section 4 supplies the full structured-Isom argument, including algebra structure, arbitrary coefficient base change, equivariance, the fixed quotient, and linear-subgroup conjugacy. The cubic source analysis in that comparison is correctly identified as post-freeze work. Optional alternate expositions were deliberately not adopted: they resolve no remaining mathematical defect and would reopen a completed editorial cycle.

The exact approved artifacts are the 95,702-byte source SHA-256 `578f4d6284aca0ccfe9d06fb2153c3f64c2fc83f0b7249dea1722cadb1a62be9` and the 589,186-byte, 26-page PDF SHA-256 `fb0a0f437eec561be3485972640878bdf828bb8c0d147edec190c50d2a2c7c6f`. `records/p22_release_build.json` identifies the three clean passes. Root’s release visual receipt covers pp. 1–13; the referee’s completed inspection covers pp. 14–26, including the corrected appearances. Root confirms that all substantive gates are closed. Exact approved files and release records are assembled in posting_ready; no public upload is claimed.

## Complete incoming display inventory

Each of the 73 incoming displays was read in its surrounding proof by root and the nonediting referee. The original source SHA and per-display hashes are pinned by records/p22_source_inventory.json. The table gives the incoming numbering; persistent labels identify the same equation after the new proposition shifts later equation numbers. Each row has its own existing computation/proof check event. Unnumbered displays are included so that displayed claims are not omitted.

| Incoming number | Stable identifier | Incoming source lines | Checked context | Verdict and evidence |
|---|---|---|---|---|
| unnumbered | `display_001` | 50–52 | `theorem-p11-linear` | Correct as printed; checked stepwise in context; `picard_covers:display_001`. |
| (1) | `equation-p11-mainlinear` | 54–56 | `theorem-p11-linear` | Correct as printed; checked stepwise in context; `picard_covers:display_002`. |
| unnumbered | `display_003` | 64–66 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_003`. |
| (2) | `equation-p11-mainsemilinear` | 68–70 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_004`. |
| (3) | `equation-p11-maincovers` | 82–84 | `theorem-p11-covers` | Correct as printed; checked stepwise in context; `picard_covers:display_005`. |
| unnumbered | `display_006` | 111–115 | `lemma-p11-lattice` | Correct as printed; checked stepwise in context; `picard_covers:display_006`. |
| unnumbered | `display_007` | 121–123 | `lemma-p11-lattice` | Correct as printed; checked stepwise in context; `picard_covers:display_007`. |
| (4) | `equation-p11-traceidentity` | 125–127 | `lemma-p11-lattice` | Correct as printed; checked stepwise in context; `picard_covers:display_008`. |
| (5) | `equation-p11-latticebounds` | 129–131 | `lemma-p11-lattice` | Correct as printed; checked stepwise in context; `picard_covers:display_009`. |
| unnumbered | `display_010` | 136–138 | `lemma-p11-lattice` | Correct as printed; checked stepwise in context; `picard_covers:display_010`. |
| (6) | `equation-p11-jetequation` | 144–146 | `lemma-p11-jets` | Correct as printed; checked stepwise in context; `picard_covers:display_011`. |
| (7) | `equation-p11-unitcomparison` | 148–150 | `lemma-p11-jets` | Correct as printed; checked stepwise in context; `picard_covers:display_012`. |
| unnumbered | `display_013` | 158–160 | `lemma-p11-jets` | Correct as printed; checked stepwise in context; `picard_covers:display_013`. |
| unnumbered | `display_014` | 166–168 | `example-p11-threshold` | Correct as printed; checked stepwise in context; `picard_covers:display_014`. |
| unnumbered | `display_015` | 174–176 | `lemma-p11-slopes` | Correct as printed; checked stepwise in context; `picard_covers:display_015`. |
| (8) | `equation-p11-arrows` | 178–181 | `lemma-p11-slopes` | Correct as printed; checked stepwise in context; `picard_covers:display_016`. |
| (9) | `equation-p11-slopes` | 183–185 | `lemma-p11-slopes` | Correct as printed; checked stepwise in context; `picard_covers:display_017`. |
| unnumbered | `display_018` | 191–193 | `lemma-p11-slopes` | Correct as printed; checked stepwise in context; `picard_covers:display_018`. |
| unnumbered | `display_019` | 197–199 | `lemma-p11-slopes` | Correct as printed; checked stepwise in context; `picard_covers:display_019`. |
| unnumbered | `display_020` | 201–203 | `lemma-p11-slopes` | Correct as printed; checked stepwise in context; `picard_covers:display_020`. |
| unnumbered | `display_021` | 213–215 | `lemma-p11-resolution` | Correct as printed; checked stepwise in context; `picard_covers:display_021`. |
| (10) | `equation-p11-fixedterms` | 217–220 | `lemma-p11-resolution` | Correct as printed; checked stepwise in context; `picard_covers:display_022`. |
| (11) | `equation-p11-separatedhom` | 224–227 | `lemma-p11-resolution` | Correct as printed; checked stepwise in context; `picard_covers:display_023`. |
| unnumbered | `display_024` | 235–237 | `lemma-p11-resolution` | Correct as printed; checked stepwise in context; `picard_covers:display_024`. |
| unnumbered | `display_025` | 239–242 | `lemma-p11-resolution` | Correct as printed; checked stepwise in context; `picard_covers:display_025`. |
| unnumbered | `display_026` | 248–251 | `lemma-p11-resolution` | Correct as printed; checked stepwise in context; `picard_covers:display_026`. |
| unnumbered | `display_027` | 255–257 | `lemma-p11-resolution` | Correct as printed; checked stepwise in context; `picard_covers:display_027`. |
| unnumbered | `display_028` | 267–269 | `lemma-p11-transfer` | Correct as printed; checked stepwise in context; `picard_covers:display_028`. |
| unnumbered | `display_029` | 275–278 | `lemma-p11-transfer` | Correct as printed; checked stepwise in context; `picard_covers:display_029`. |
| unnumbered | `display_030` | 282–285 | `lemma-p11-transfer` | Correct as printed; checked stepwise in context; `picard_covers:display_030`. |
| (12) | `equation-p11-transfer` | 287–292 | `lemma-p11-transfer` | Correct as printed; checked stepwise in context; `picard_covers:display_031`. |
| unnumbered | `display_032` | 294–297 | `lemma-p11-transfer` | Correct as printed; checked stepwise in context; `picard_covers:display_032`. |
| unnumbered | `display_033` | 299–302 | `lemma-p11-transfer` | Correct as printed; checked stepwise in context; `picard_covers:display_033`. |
| (13) | `equation-p11-linecoho` | 310–312 | `lemma-p11-transfer` | Correct as printed; checked stepwise in context; `picard_covers:display_034`. |
| (14) | `equation-p11-frames` | 318–320 | `lemma-p11-transfer` | Correct as printed; checked stepwise in context; `picard_covers:display_035`. |
| unnumbered | `display_036` | 326–328 | `proposition-p11-atlas` | Correct as printed; checked stepwise in context; `picard_covers:display_036`. |
| unnumbered | `display_037` | 334–336 | `proposition-p11-atlas` | Correct as printed; checked stepwise in context; `picard_covers:display_037`. |
| unnumbered | `display_038` | 340–343 | `proposition-p11-atlas` | Correct as printed; checked stepwise in context; `picard_covers:display_038`. |
| unnumbered | `display_039` | 373–375 | `lemma-p11-bezout` | Correct as printed; checked stepwise in context; `picard_covers:display_039`. |
| unnumbered | `display_040` | 387–390 | `theorem-p11-linear` | Correct as printed; checked stepwise in context; `picard_covers:display_040`. |
| unnumbered | `display_041` | 399–402 | `lemma-p11-twistedh2` | Correct as printed; checked stepwise in context; `picard_covers:display_041`. |
| unnumbered | `display_042` | 410–413 | `lemma-p11-twistedh2` | Correct as printed; checked stepwise in context; `picard_covers:display_042`. |
| unnumbered | `display_043` | 417–419 | `lemma-p11-twistedh2` | Correct as printed; checked stepwise in context; `picard_covers:display_043`. |
| unnumbered | `display_044` | 423–426 | `lemma-p11-twistedh2` | Correct as printed; checked stepwise in context; `picard_covers:display_044`. |
| (15) | `equation-p11-localh1` | 432–434 | `lemma-p11-localh1` | Correct as printed; checked stepwise in context; `picard_covers:display_045`. |
| unnumbered | `display_046` | 440–442 | `lemma-p11-localh1` | Correct as printed; checked stepwise in context; `picard_covers:display_046`. |
| unnumbered | `display_047` | 446–448 | `lemma-p11-localh1` | Correct as printed; checked stepwise in context; `picard_covers:display_047`. |
| unnumbered | `display_048` | 456–458 | `lemma-p11-scalardifferent` | Correct as printed; checked stepwise in context; `picard_covers:display_048`. |
| unnumbered | `display_049` | 464–466 | `lemma-p11-scalardifferent` | Correct as printed; checked stepwise in context; `picard_covers:display_049`. |
| unnumbered | `display_050` | 476–478 | `corollary-p11-localchoices` | Correct as printed; checked stepwise in context; `picard_covers:display_050`. |
| (16) | `equation-p11-skewmap` | 488–490 | `lemma-p11-skew` | Correct as printed; checked stepwise in context; `picard_covers:display_051`. |
| unnumbered | `display_052` | 496–498 | `lemma-p11-skew` | Correct as printed; checked stepwise in context; `picard_covers:display_052`. |
| unnumbered | `display_053` | 500–502 | `lemma-p11-skew` | Correct as printed; checked stepwise in context; `picard_covers:display_053`. |
| unnumbered | `display_054` | 514–516 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_054`. |
| unnumbered | `display_055` | 518–520 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_055`. |
| (17) | `equation-p11-fieldgenus` | 522–528 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_056`. |
| unnumbered | `display_057` | 531–535 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_057`. |
| unnumbered | `display_058` | 537–539 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_058`. |
| unnumbered | `display_059` | 541–543 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_059`. |
| (18) | `equation-p11-skewarrows` | 547–551 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_060`. |
| unnumbered | `display_061` | 555–558 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_061`. |
| unnumbered | `display_062` | 566–570 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_062`. |
| (19) | `equation-p11-cancellation` | 578–580 | `theorem-p11-semilinear` | Correct as printed; checked stepwise in context; `picard_covers:display_063`. |
| unnumbered | `display_064` | 595–598 | `lemma-p11-charzero` | Correct as printed; checked stepwise in context; `picard_covers:display_064`. |
| unnumbered | `display_065` | 602–604 | `lemma-p11-charzero` | Correct as printed; checked stepwise in context; `picard_covers:display_065`. |
| unnumbered | `display_066` | 610–613 | `lemma-p11-locallift` | Correct as printed; checked stepwise in context; `picard_covers:display_066`. |
| unnumbered | `display_067` | 619–621 | `lemma-p11-locallift` | Correct as printed; checked stepwise in context; `picard_covers:display_067`. |
| unnumbered | `display_068` | 651–653 | `theorem-p11-covers` | Correct as printed; checked stepwise in context; `picard_covers:display_068`. |
| unnumbered | `display_069` | 660–662 | `theorem-p11-covers` | Correct as printed; checked stepwise in context; `picard_covers:display_069`. |
| unnumbered | `display_070` | 679–681 | `example-p11-as` | Correct as printed; checked stepwise in context; `picard_covers:display_070`. |
| unnumbered | `display_071` | 683–686 | `example-p11-as` | Correct as printed; checked stepwise in context; `picard_covers:display_071`. |
| unnumbered | `display_072` | 688–691 | `example-p11-as` | Correct as printed; checked stepwise in context; `picard_covers:display_072`. |
| unnumbered | `display_073` | 705–707 | `example-p11-wildfield` | Correct as printed; checked stepwise in context; `picard_covers:display_073`. |

## Final release record

2026-12-07T02:14:11.028660+00:00: **posting-ready**. Exact approved TeX, PDF and BUILD.md are assembled. The final source inventory has25formal items,21proofs/outlines,80displays(20numbered,60unnumbered),11bibliography keys,29citations,52labels and83references. The paper has331check events. Final referee approval is records/p22_referee_exact_final.json; root read its complete readable inventory, the complete subsequent source deltas and the unconditional report addendum. No public upload is claimed.
