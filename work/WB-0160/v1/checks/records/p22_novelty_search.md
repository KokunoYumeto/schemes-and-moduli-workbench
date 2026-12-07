# Paper 22: source inventory and bounded novelty search

Prepared on 7 December 2026 UTC. Model: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime). Role: source-aware support worker, not manuscript editor or isolated reconstructor.

## Outcome

This search found two substantive additions to the manuscript's credit discussion:

1. **The p-group-image case has a strong classical predecessor.** Harbater's exact local-to-global count, stated and reproved by Katz (1986, Theorem 2.1.4 and §§2.2–2.4), yields the quadratic-rank bound for that part of a representation fibre without a different term. The complete transition through local conjugacy, ambient conjugacy, and one fixed Sylow subgroup is written in `p22_known_p_group_case.md`. Root must check that deduction separately before using it.
2. **The finite-jet proof uses a classical Frobenius-contraction mechanism.** Pappas–Rapoport (2009, Proposition 2.2 and Lemma 2.3; arXiv:0811.1170v1, pp. 8–9) give the closely related straightening argument over arbitrary coefficient rings. Credit belongs in the outline of the target's jet-comparison proof. The target's short proof is still needed for its two-object, cyclic, prescribed-jet formulation, one-sided integral pole bound, absolute Frobenius on the coefficient ring, and disc permutations.

No retrieved primary source stated the full bound of paper 22 for arbitrary GL/PGL images, including the field-character variant uniformly when the field-image order is divisible by the geometric characteristic. This is a bounded-search result, **not an assertion that the literature has been exhausted or a proof of novelty**.

The cover theorem's acknowledged de Jong–Katz lifting-and-counting strategy is an appropriate historical comparison. However, the root and referee have reported a counterexample to the finite-flat assertion of that source's Lemma 4.4 and the ensuing arbitrary-discriminant lifting step in Lemma 4.5. Consequently **this record does not certify the proof of de Jong–Katz Proposition 4.2**. The target must distinguish the source's stated proposition and strategy from the direct fixed-algebra lifting proof actually used here. Root/referee own the detailed source correction and controls; this support worker has not independently repeated those new cubic calculations.

## Inventory and reading scope

All 746 lines of `incoming/22_picard_covers/paper.tex` were read. One initial combined tool output was truncated; the missing spans 180–240 and 241–380 were explicitly re-read. The initial build's AUX file was read in full. Machine-parsed inventory:

| Item | Count |
|---|---:|
| Formal theorem-like environments | 24 |
| Proof environments | 20 |
| Numbered displays | 19 |
| Unnumbered displays | 54 |
| All displays | 73 |
| Citation commands | 21 |
| Citation-key occurrences | 21 |
| Bibliography keys | 7 |

`p22_source_inventory.json` records exact labels, initial PDF numbers and pages, source-line endpoints, and individual content hashes. Initial source SHA256: `045e23ef8869573f77982bc9d25375dfd47dd3b14e98131cac9f4b3d3df91913`. The JSON inventory and intake manifest are the authoritative receipts. No target edits were made.

The inventory is an index, not a proof certificate. This worker did not read any isolated fresh-reproof file or communicate its findings to that worker.

## Closest primary sources and exact distinctions

### Katz and Harbater: a known special case

Katz (1986), Theorem 2.1.4, printed p. 93, credits Harbater and gives |G|^γ extensions for actual local maps to a finite p-group, with γ the p-rank. The definitions in §2.1 fix base points, paths, and the interpolation subgroup. The proof in §§2.2–2.4, pp. 94–98, was read completely; the theorem page was also viewed as an image. The henselian/completion bridge is explicit in §1.4.8, p. 82. Theorem 1.4.1 on special covers of the multiplicative group and Theorems 2.1.5–2.1.6 were inspected for scope, not re-audited in full.

The exact algebraic counting deduction for GL_r(F_q) is kept separately so that the passage from a fixed target group to varying p-group images does not silently introduce or omit a subgroup-counting factor. Harbater's original paper was identified through Katz's bibliography and the journal record, but was not read here. Credit can safely be given as “Harbater, as stated and reproved by Katz”.

### Pappas–Rapoport and Frobenius contraction

Pappas–Rapoport (2009), §2 setup, Theorem 2.1, Proposition 2.2, and Lemma 2.3 were opened from the primary preprint. The complete nearest proof on pp. 8–9 was read, as was the ensuing finite-type quotient construction. Its coefficient endomorphism is R-linear and sends u to u^p. Under (p−1)n>2m it improves the congruence depth by κ↦pκ−2m. The target makes a related argument with integral forward matrices and inverse pole c, hence depth j↦pj−c. That mechanism merits explicit credit even though the target's exact comparison statement is different.

The primary PDF p. 8 was visually inspected. Two sentences after the displayed definition of H⁻¹ reverse the orientation from g⁻¹Aφ(g) to gAφ(g)⁻¹ while keeping H fixed. This is a printed intermediate slip; the proposition's statement has the intended orientation. The exact countercontrol `p22_pappas_rapoport_control.py` checks p=2, m=0, n=1, A=1, g=1+u modulo u⁸: H⁻¹=1+u, whereas the swapped expression is (1+u)⁻¹ and differs at u². The corrected expression passes. This does not refute Proposition 2.2.

### Recent generalizations and a different Frobenius convention

Hjelle (2025), arXiv:2506.11910v1, §5.3, Lemmas 5.10–5.12 and Remark 5.13, pp. 71–72, was read from the primary PDF. It gives contraction/straightening for Breuil–Kisin objects with reductive-group descent data and explicitly relates Lemma 5.12 to Pappas–Rapoport Proposition 2.2. It is a useful recent neighbor, not an input to the paper's global counting theorem. The entire thesis and its group-scheme assumptions were not re-audited.

Viehmann–Wedhorn (2025), arXiv:2506.01740v1, Introduction (0.0.1), Theorem 6.31, Corollary 6.32, and the nearest proof with Lemma 6.35 were read in primary HTML. Their local-shtuka Frobenius fixes z and raises only coefficients. Their uniform cutoff compares isomorphism classes over algebraically closed fields. These differences prevent substitution for the target's specified-jet lifting over every coefficient ring with t↦t^p. External inputs to their proof were not re-proved, and their display analogue was not checked.

### Luo: correct locator and no implication claim

Luo (2026), arXiv:2606.31341v2, has **Remark 1.2** and **Theorem 1.3**. The target's citation to “Theorem 1.2” is therefore wrong for its pinned version. The curve theorem assumes an odd coefficient characteristic different from the finite ground characteristic, and semisimple geometric representations with algebraically closed discrete coefficients. The full Section 2 proof was read: Lemma 2.2 bounds the conductor and Theorem 2.1 imports Luo's global-function-field finiteness theorem. That imported theorem's proof was not re-audited here. None of these statements supplies a uniform defining-characteristic finite-coefficient quadratic count over an arbitrary algebraically closed geometric ground field.

### Finite-ground-field finiteness and arithmetic constraints

Hiranouchi (2017), arXiv:1512.02348v3, Theorem 3.4 and its complete proof, pp. 18–22, were read. The bounded-ramification fundamental group over a **finite** field is small. Its proof uses regular representations and Deligne's cross-characteristic finiteness. Definition 3.5 and Corollary 3.6 were also read for the meaning of geometricity and the solvable-image/characteristic-zero scope. The corollary's proof was not re-audited. The finite ground field is decisive; the result cannot be applied to all geometric covers over the target's algebraically closed k simply by retaining a numerical ramification bound.

Esnault–Kerz (2012), Theorems 2.1 and 2.4, the introductory proof discussion, and §9, printed pp. 30–31, were read in the author's primary PDF. The finiteness theorem concerns irreducible cross-characteristic lisse sheaves up to constant-field twist. The fixed-local-monodromy discussion further counts classes fixed by powers of geometric Frobenius. The proof of the whole finiteness theorem and later solutions of the counting conjecture were not re-audited. This is historical context, not a proof of the target bound.

Litt (2018 preprint), Definition 1.1.1, Theorem 1.1.3, Corollary 1.1.5, and Remarks 1.1.4–1.1.9, pp. 2–3, were read from arXiv. They impose arithmeticity and cross-characteristic adic coefficients, with a residual congruence or tameness condition in the stated cases. The source itself records a wild infinite-family caveat. Its main proof was not checked because it is not an input or a replacement for the theorem under review.

## Search protocol and limitations

Searches used two web engines. Engine 1 was used for authoritative-source recall and current Hexagon/AI-paper checks; engine 2 supplied one broader exploratory batch. Technical conclusions above rely only on primary papers, the authors' pages, or journal records. Third-party summaries and discussion forums were used only to discover titles or locators, and their claims were not treated as proofs.

The queries below were actually issued. The associated tool retrievals are recorded by batch so an absence statement is auditable.

| Batch | Engine | Queries | Retrieval |
|---|---|---|---|
| 1 | 1 | `"representations" "complete local" "quadratic" curves finite field`; `"counting representations" "local" curves "Frobenius"`; `site:arxiv.org "representations" "fixed local" "characteristic p" curves`; `site:hexagonmath.org "representations" "local types"` | turn504760741 |
| 2 | 2 | `finiteness representations geometric fundamental group curve fixed local monodromy finite field defining characteristic`; `Harbater Katz Gabber fixed local covers finite number covers curve prescribed local extensions`; `Deligne Esnault Kerz quantitative bound number representations ramification rank finite fields` | turn430787319 |
| 3 | 1 | `Katz "Local-to-global extensions of representations" pdf`; `representations curves "fixed local" "finitely many"`; `"Frobenius" "finite jets" "nonreduced"`; `site:hexagonmath.org "covers" "discriminant" "Katz"` (last query: past 365 days) | turn715887397 |
| 4 | 1 | `"finite" "local monodromy" "representations" "GL" "characteristic p" curve bound`; `"bounded" "Frobenius" "representations" "rank" "local" "counting" curve`; `"finite" "local types" "étale" covers`; `"finite" "Frobenius modules" "truncation" "isomorphism"` | turn629674471 |
| 5 | 1 | `"A finiteness theorem for Galois representations" "Esnault" "Kerz" arxiv`; `"Hermite" "Minkowski" "Hiranouchi" representations`; `"Frobenius modules" "truncation" "bounded height"`; `"local shtukas" "isomorphism" "truncated"` | turn611089843 |
| 6 | 1 | `Saidi "Proposition 1.6" lifting covers`; `"covers" "fixed" "local algebras" "count" curves`; `"representations" "rank" "quadratic" "ramification" "finite fields"`; `"finite" "jet" "Frobenius" "contraction"` | turn316907471 |
| 7 | 1 | `site:hexagonmath.org "representations" "curves" "finite"`; `site:hexagonmath.org "local" "semilinear"`; `site:arxiv.org "covers" "prescribed" "discriminant"`; `site:github.com/openai/math "representations" "curves" "local"` (queries 1,2,4: past 365 days) | turn425698286 |
| 8 | 1 | `"Frobenius modules" "p-1" "isomorphism"`; `"Kisin modules" "contraction"`; `"Harbater" "Moduli of p-covers of curves" "2.7"` | turn800177865 |
| 9 | 1 | `"2506.11910"`; `"Breuil-Kisin" "straightening"`; `"Frobenius" "contraction" "Pappas" "Rapoport"` | turn567736682 |
| 10 | 1 | `Pappas Rapoport "Phi-modules and coefficient spaces" "2.2"` | turn608880817 |

The 34 queries produced no matching exact general theorem. Hexagon searches returned broadly related or unrelated listings; this does not establish that no relevant unindexed Hexagon paper exists. An OpenAI paper on covers of p-adic curves with a prescribed exterior sheet was surfaced, but its primary GitHub page could not be opened by the web tool; no mathematical comparison or credit claim is based on the secondary summary. A newly found primary was pursued only when its statement or proof could materially alter the target's novelty/credit assessment.

Several primary opens failed in the web tool; Katz, Hiranouchi, Hjelle, and Pappas–Rapoport were then successfully retrieved directly from their primary PDF URLs. The fetch receipt records bytes and hashes. An erroneous exploratory open of arXiv:1208.0120 returned an unrelated operator-algebra paper and was discarded immediately; the correct Esnault–Kerz identifier is arXiv:1208.0128. No claim is based on that erroneous result.

## Primary bibliography for the audit

Esnault, H., & Kerz, M. (2012). A finiteness theorem for Galois representations of function fields over finite fields (after Deligne). *Acta Mathematica Vietnamica, 37*(4), 531–562. https://arxiv.org/abs/1208.0128 ; author's PDF https://page.mi.fu-berlin.de/esnault/preprints/helene/109-final.pdf

Harbater, D. (1980). Moduli of p-covers of curves. *Communications in Algebra, 8*(12), 1095–1122. https://doi.org/10.1080/00927878008822511

Hiranouchi, T. (2017). A Hermite–Minkowski type theorem of varieties over finite fields. *Journal of Number Theory, 176*, 473–499. https://arxiv.org/abs/1512.02348v3

Hjelle, E. O. (2025). *The moduli stack of Breuil–Kisin modules with descent data for reductive groups* [Preprint]. arXiv:2506.11910v1. https://arxiv.org/abs/2506.11910v1

Katz, N. M. (1986). Local-to-global extensions of representations of fundamental groups. *Annales de l'Institut Fourier, 36*(4), 69–106. https://doi.org/10.5802/aif.1069

Litt, D. (2018). *Arithmetic representations of fundamental groups II: Finiteness* [Preprint version read]. arXiv:1809.03524v1. https://arxiv.org/abs/1809.03524v1

Luo, Y. (2026). *On the finiteness of geometric representations for varieties over finite fields* [Preprint]. arXiv:2606.31341v2. https://arxiv.org/abs/2606.31341v2

Pappas, G., & Rapoport, M. (2009). Φ-modules and coefficient spaces. *Moscow Mathematical Journal, 9*(3), 625–663. Preprint version read: arXiv:0811.1170v1. https://arxiv.org/abs/0811.1170v1

Viehmann, E., & Wedhorn, T. (2025). *Moduli of truncated shtukas and displays* [Preprint]. arXiv:2506.01740v1. https://arxiv.org/abs/2506.01740v1

All summaries are scope-limited. No omitted primary proof is silently classified as independently verified, and no global novelty conclusion is inferred from search-engine nonretrieval.
