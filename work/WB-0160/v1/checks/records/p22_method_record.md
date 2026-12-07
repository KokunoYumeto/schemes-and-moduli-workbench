# Paper 22 method record — consolidation snapshot

Prepared by the record-consolidation worker for root to incorporate into the run record. Model: **GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by the runtime)**. This record summarizes the existing checked evidence; it does not add a mathematical review or an independent proof. The worker did not read or edit an isolated fresh-proof file and did not contact the isolated reconstruction worker.

## What was checked and what remains open

Root and the nonediting referee each read the complete incoming paper. The intake has 24 formal items, 20 proof environments, 73 displays (19 numbered), 21 citation commands/key occurrences, and 7 bibliography keys. The working revision adds one complete source-correction proposition and now has 25 formal items and 21 proof environments/outlines. All three main theorems remain in Section 1. The original full proofs, the added reduction, and the source correction remain in the paper.

The referee read the complete revision diff, all 21 outlines, and the full new proof, followed by the precision and credit updates at their recorded versions. The current source snapshot is SHA-256 `578f4d6284aca0ccfe9d06fb2153c3f64c2fc83f0b7249dea1722cadb1a62be9`, with 11 used bibliography keys and 29 citation occurrences. It includes Kumar–Parameswaran’s qualitative predecessor and the completed-reconstruction provenance, followed by the discriminant-glyph and bibliography-order corrections. Root has approved this exact source and its final PDF; release assembly is complete.

**The independent mathematical reconstruction gate for all three main theorems and both amendments has passed.** The complete frozen proof has 154,193 bytes and SHA-256 `6da85d1099800594cf2927597c875adcf75a2750feb21fd215500cc53c2fc3f2`. Root read its whole mathematical body and full exposure inventory before authorizing target comparison at approximately 01:45–01:46 UTC. The referee then read the complete mathematical body and performed a post-freeze comparison, including the finite-type Isom clarification, with no remaining mathematical gap found.

The fresh first-two-theorem proof uses determinant isogeny bounds and extensions of a line bundle by negative line bundles. Its triangular Čech equations yield bounded polynomial degree and a quadratic coordinate count. Exact local gauges, trait purity and proper Künneth establish constancy. The manuscript instead uses separated partial resolutions, homological perturbation and proper Isom spaces. The comparison checks the local trace and jet mechanisms, scalar obstruction with the actual action, and field-degree/phase cancellation in both routes. The fresh empty-boundary proof uses the proper-curve generator bound, while the manuscript uses its added-point reduction.

The complete parent proof incorporates the previously accepted cover-only child’s argument and exposure record. Both reviews include disconnected source covers, common discriminant, normalization and the characteristic-zero count. Public-primary-source exposure is disclosed, including Saïdi’s local-to-global proof. Incomplete retained URL/query metadata from the first search is an actual provenance limitation, not silently repaired. The referee read the mathematical body and the stated metadata qualification, but did not independently audit every exposure entry in Appendices A–B.

The reconstructor’s separate written post-freeze comparison has now passed root’s complete reading of all 418 lines and its entire manifest. The immutable 55,878-byte record has SHA-256 `847560a893b207ad61c9d8194f7c763556be58d5af15a545201dc2a29db8e973`. Its full structured-Isom construction handles arbitrary coefficient base change, finite algebras, equivariance, the fixed quotient, and linear-subgroup conjugacy. Root’s acceptance is distinct from the completed referee comparison. The exact source/PDF, clean build, and all 26 page appearances have passed; only release assembly is complete. The December 1 readings and earlier partial statement-only attempts retain their original historical scope. No human, proof-assistant, or unperformed numerical verification is claimed.

## Why the source correction is substantive

The nearest historical cover strategy is de Jong–Katz’s lifting and characteristic-zero count. Checking its precise local input exposed a failure stronger than a transcription slip. In residue characteristic 2, the special cover $t=s^3$ is tame. Its depressed cubic deformation has the form

$$
t=s^3+a_1s+a_0,
\qquad
\operatorname{disc}_{\mathrm{monic}}=(t-a_0)^2+\frac{4a_1^3}{27}.
$$

The resulting ring map sends $b_1\mapsto-2a_0$ and $b_0\mapsto a_0^2+4a_1^3/27$. Its special origin fibre is $k[[a_0,a_1]]/(a_0^2)$, with the $a_1$ direction free. Thus the finite-flat assertion of Lemma 4.4 fails. The discriminant lift $D=t(t+2)$ reduces correctly and is generically reduced, but its linear coefficient forces $a_0=-1$, incompatible with the required reduction. This also defeats the arbitrary-discriminant fitting assertion of Lemma 4.5, after any finite DVR extension.

The proof does not assume at the outset that every power-series lift is already a depressed cubic. It first identifies the underlying finite-flat algebra and performs successive $\pi$-adic coordinate changes, using the invertibility of 3 to eliminate higher terms. The final precision edit writes the stage error explicitly as $\pi^m g(s)$, then absorbs the constant and linear terms as $\pi^m c_0$ and $\pi^m c_1$. Distinguished-generator uniqueness then gives the coefficient contradiction. The root and referee independently checked that argument; the exact program independently constructs multiplication by $s$ and the trace Gram determinant.

The strongest repairs actually established are kept explicit. For $b_0,b_1\in 2W(k)$, with $v(2)=1$, a cubic lift exists after finite extension exactly when

$$
b_1\in4W(k),\qquad b_0-\frac{b_1^2}{4}\in8W(k).
$$

Here $a_0=-b_1/2$ and $a_1^3=27(b_0-a_0^2)/4$; the divisibility conditions express the required positive valuations, and a finite extension supplies the cube root. For general products, the proved sufficient condition is $p>e_i$ for every local factor degree $e_i$. It need not bound the sum of those degrees. The argument proves that the special discriminant-map fibre has finite length, obtains finiteness by complete Nakayama and flatness from the equal-dimensional regular/CM setting, factors the prescribed discriminant after finite extension, and applies the factorwise lift.

These results do not refute the global statement of de Jong–Katz Proposition 4.2. The current paper lifts the fixed local algebras and uses their resulting discriminants, rather than fitting an arbitrary chosen discriminant. Its new proposition separates the failed assertion, the sharp cubic criterion, the general sufficient repair, and the unaffected global claim. Source arrow and discriminant-label corrections are recorded separately and are not presented as remedies for the substantive failure.

## Credit that changes the novelty assessment

The source search found a classical part of the representation count that needed explicit attribution. Katz (1986, Theorem 2.1.4) credits Harbater and gives exactly $|G|^\gamma$ global extensions of fixed actual local homomorphisms to a finite $p$-group $G$, where $\gamma$ is the $p$-rank. Root, the source worker, and the referee read the complete nearest proof in §§2.2–2.4. Harbater’s original article was identified bibliographically, not independently read. Katz §1.4.8 gives the henselian/completed-field comparison used in the paper.

Conjugating any $p$-group image into one fixed upper-unitriangular Sylow subgroup of $\mathrm{GL}_r(\mathbf F_q)$, and allowing the actual local representatives, yields

$$
q^{|P|r^2+\gamma r(r-1)/2}
\leq q^{(|P|+g/2)r^2}.
$$

No additional Sylow-subgroup count is needed because the objects are already considered up to ambient conjugation. The empty-boundary case uses the free pro-$p$ quotient. This gives a known special case with a quadratic exponent and no different term; it does not settle the arbitrary finite-image or general field-semilinear theorem.

Pappas–Rapoport (2009, Proposition 2.2 and Lemma 2.3) receive credit for the nearest Frobenius-contraction method. Their coefficient convention keeps the coefficient ring fixed and raises the parameter to its $p$-th power, with depth improvement $\kappa\mapsto p\kappa-2m$. The paper’s one-sided inverse-pole condition gives $j\mapsto pj-c$, and its short proof still supplies the two-object, cyclic, prescribed-jet, and absolute-Frobenius formulation. The source’s intermediate conjugation reversal is recorded as a repairable proof-text error, not a false proposition.

Saïdi (2004, Proposition 1.6) supplies the directly relevant non-Galois local-to-global existence theorem over a proper flat base. Root, the source worker, and the isolated cover reconstructor read the complete proof on pp. 111–112 and the preceding patching setup. Only existence with chosen completed local covers is used; the source’s uniqueness wording and lifting of a prescribed local Galois action are not asserted. The target retains its full finite-algebra compatibility argument for the common discriminant.

Luo’s version 2 comparison is corrected to Theorem 1.3 and its odd cross-characteristic, finite-ground-field, semisimple-geometric, algebraically closed coefficient scope. The source worker read the complete Section 2 proof, while its imported upstream finiteness theorem was not re-audited. The bounded 34-query search found no exact match for the unrestricted quadratic representation bound; it does not prove that the literature is exhausted. Hjelle and Viehmann–Wedhorn remain audit-only neighbors, with their different Frobenius conventions and unreviewed upstream inputs stated in the literature record.

Kumar and Parameswaran’s formal-orbifold finite-generation theorem is now credited for qualitative finiteness with fixed complete local kernel fields and a fixed finite target. Definition 2.6(3) and Corollary 2.39 are read in arXiv:1512.03235v1; the published bibliography is the 2019 article. The local kernels define branch data, and the representation factors through a finitely generated profinite group, giving a finite $|H|^d$ bound. This also covers a fixed semilinear target. It gives no uniform generator estimate or quadratic rank exponent.

Root, the source worker, and the referee read the complete finite-generation chain and inspected the v1 orbifold Riemann–Hurwitz display. The unrelated Theorem 2.20 typo replaces the required $-2$ by $-1$. The identity of $\mathbf P^1$ with trivial data disproves the printed expression, and a complete direct proof from different transitivity gives $2g(Y,Q)-2=d(2g(X,P)-2)+\deg D$ for finite separable covers. This correction is M09; qualitative predecessor credit is C05. Corollary 2.39 and the manuscript proofs do not use the bad display. The published 2019 formula was not compared.

The fresh-proof literature supplement adds five normalized works and yields global totals of 167 bibliography entries, 166 literature rows and 154 normalized works. There are 132 manuscript-used keys and 35 audit-only keys. Mumford’s Tate-module degree theorem and Heintz’s geometric degree inequality support the independent reconstruction; they are not additional premises or citations of the current manuscript. Esnault–Shusterman–Srinivas and Hashemi–Heintz–Pardo–Solernó are retained as exploratory sources with their exact scope restrictions. The original 34-query search remains a bounded search record, augmented by these later source checks rather than relabelled exhaustive.

## Definition controls and evidence limits

Four core programs and one audit-only background supplement have clean isolated rerun receipts. Each runs with Python 3.12.16, standard-library modules, and no input files. The receipts give the exact program/output hashes, commands, zero exit statuses, empty standard error, and byte-for-byte expected-output matches. Root read the core programs; the nonediting referee independently read and reran the corrected definition program.

The main program derives 48 semilinear trace cases, 48 strict-threshold finite-jet cases, 42 actual cyclic-action cases, and all 5,913 permutations through degree 7. It also checks the Hom degree shifts, a field-image-order-2/element-order-4 example over $\mathbf F_9$, the wild Artin–Schreier different, and the cotangent relation obtained by differentiating $x^2$. The Laurent calculation now preserves every term and asserts a support bound; an earlier silent cap could have invalidated later downshifts even though the recorded test inputs were unaffected. The cotangent relation is derived, not hardcoded. These audit-code repairs are documented without treating them as mathematical manuscript errors.

The other core programs compute the cubic trace determinant, a rational Crainic deformation-retract countercontrol, and the Pappas–Rapoport intermediate orientation control. The separate Viehmann–Wedhorn program shows that the printed identity before (6.4.1) fails in $\mathbf F_2[z]/(z^7)$, while the corrected second factor $\phi(g)h_2\phi(g)^{-1}$ passes. The needed coset containment survives; neither Theorem 6.31 nor Corollary 6.32 is refuted. This supplement is not an input to the manuscript proofs.

No finite control proves arbitrary-ring deformation statements, the geometric Ext range, all slope bounds, patching, specialization, or the component count. The partial-resolution program checks degree arithmetic only after the Ext range is supplied. The infinite assertions rest on the checked mathematical arguments and precisely scoped primary inputs. In particular, complete reading of selected Mondal, Milne, SGA 1, or Stacks arguments is not described as an audit of every page or every upstream theorem in those works.

## Why the chosen layout stays inline

The 26-page candidate supports one coherent result paper: the representation theorem is primary, with the cover theorem as a related second application and the source correction made explicit. All three main statements remain in Section 1. Each of the 20 inherited proofs and the new source-correction proof has a motivating outline, followed by its full proof. The revised title identifies the quadratic rank exponent without attributing the distinct representation construction to the historical cover strategy. The 182-word abstract states both numerical bounds, their scope, and the cubic obstruction. Neither the full source repair nor a main proof has been moved out to an audit record.

The earlier candidate PDF SHA-256 `9670fe5f244e89eaca7213f03d253f6678158f874659dad0258b42605df37cba` belongs to source `7a28c12c…`. A later three-pass build of source `a7b7c3a9b3fb85b2ae9847548e8b5a5d5ac0b2dd4ff49eab25ad2319b55100ed` produced the 26-page PDF SHA-256 `046df8d79db7b755b3ec5537601c45a8266513b2d7e112ce6e4a42696214a5ef` with no final undefined-reference, undefined-citation, rerun or overfull-box warnings. These identify historical build snapshots, not the final released artifact.

Actual inspection of the later PDF revealed four `\mathcal\Delta` glyphs rendered as centered dots on pp. 23–24. The referee also noted that Pappas–Rapoport appeared before Kumar rather than in alphabetical order. Root replaced the four symbols by `\Delta` and moved that reference after Mondal, without changing mathematical content. Both changes extend P05 rather than adding a finding. The corrected build and appearances have passed. Root has approved source SHA-256 `578f4d6284aca0ccfe9d06fb2153c3f64c2fc83f0b7249dea1722cadb1a62be9` and PDF SHA-256 `fb0a0f437eec561be3485972640878bdf828bb8c0d147edec190c50d2a2c7c6f`. The final source has 95,702 bytes; the PDF has 589,186 bytes and 26 pages. Three clean passes are recorded in `records/p22_release_build.json`. Root actually inspected pp. 1–13, and the referee inspected pp. 14–26, including the corrected appearances. Optional alternative presentations in the comparison were deliberately not substituted for the fully checked proofs. Root owns final assembly and release.

## Record synchronization

The current 19 paper findings comprise 9 mathematics, 5 credit/citation, and 5 presentation entries. Global totals are 77: 24 mathematics, 25 credit/citation, and 28 presentation. Two mathematical entries strengthen true statements, and seven identify external proof-text errors. The two later additions are the scoped Kumar–Parameswaran correction and qualitative credit. The glyph and bibliography-order repairs extend P05.

The first consolidation synchronized the then-current 17 paper findings and preserved all earlier-paper rows, the earlier global-report prefix, and the original decisive-step record byte for byte. This later pass updates only the paper’s REVIEW, CHANGES and DEPOSIT records and this method record. The statement and 73-display verification tables are preserved. Root owns global findings/report synchronization, build and visual receipts, release and checkpoint assembly.

The deposit abstract is copied verbatim from the source with the locally defined `\FF` macro expanded to `\mathbf F` for standalone use. The classification-access limitation has been removed from the paste-ready deposit sheet and remains in `records/p22_deposit_classification.json`. Kumar and Parameswaran have been added to the deposit credit list. No author notification or public upload has been made.

This record remains a summary of supplied evidence. The consolidation worker read the root and referee acceptance records, not the full isolated proof, and made no manuscript, bibliography, source-review, frozen-proof, or posting-ready edit. The historical partial attempts remain partial. Root confirms that all substantive gates are closed. Exact approved files and release records are assembled in posting_ready; public upload is not claimed.

## Final release record

2026-12-07T02:14:11.028660+00:00: **posting-ready**. Exact approved TeX, PDF and BUILD.md are assembled. The final source inventory has25formal items,21proofs/outlines,80displays(20numbered,60unnumbered),11bibliography keys,29citations,52labels and83references. The paper has331check events. Final referee approval is records/p22_referee_exact_final.json; root read its complete readable inventory, the complete subsequent source deltas and the unconditional report addendum. No public upload is claimed.
