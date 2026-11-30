# Paper V: complete expert and newcomer readings

**Date:** 29 November 2026.  
**Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; agent ega_audit.  
**Manuscript:** papers/05_sga2_depth/VOL_III_D_SCHEMES_05_sga2_depth.tex.  
**Outcome:** both complete readings found no blocking mathematical or credit error. Three small precision/clarity changes and two optional definitions were sent to the parent.

## Coverage and source versions

The expert pass read the entire manuscript from title and abstract through the closing method statement, followed by every bibliography entry. The source SHA-256 for that pass was 0a554d3937cbf74c53fc91019b33f62364f8504566fd3f56404bfa3561f44b69; the bibliography SHA-256 was 4b513fb5efc7fd1698ba646d962a62e1966d7fdd8c3b7e302c32e64762ec5718. Read ranges were 1–220, 220–440, and 440–end, plus the bibliography.

The newcomer pass reread the whole manuscript in separate ranges 1–210, 211–420, and 421–end, followed by the whole bibliography. During this stage the parent had added the cote 66 reminder and clarified the historical credit paragraph. The source SHA-256 was 33be852a3e6805d775abdc14025d4f98e49b9be9430f22343b39f115ddd2dd03, and the bibliography SHA-256 was 0044a026ce271a12ec97ba20aa8855b70169c99fdabce892faee255ad344b3e7. Those changed passages also received targeted expert confirmation. The original image of cote 66 scan 004 was directly viewed; its printed page 3 locator and the limited content of the SGA 1962 reminder agree with the text.

This record distinguishes the two full readings from targeted confirmation of edits between versions. It does not claim two additional complete readings of every later revision. The parent owns the build and all final PDF page-image checks.

## Expert reading: mathematical and attribution findings

### Historical scope and local invariants

The original SGA 2 XIII §6 Conjecture A was directly reopened after the independent event had been preserved. It concerns a topological pair, with local triangulability contemplated as a regularity hypothesis; no complex analytic realization is necessary for the finite counterexample. Its hypotheses include vanishing of the local fundamental groups. The manuscript correctly preserves this hypothesis rather than offering a nonsimply-connected homology sphere.

The editorial note explicitly credits Hamm–Lê Example 3.1.3 and points to their corrected Theorem 3.1.4. The manuscript attributes this information through the source actually opened. It does not present an unopened Hamm–Lê theorem as a dependency or claim priority for refuting the conjecture.

The conical-neighborhood calculation is correct. Compactness supplies uniform truncated cones cofinal among vertex neighborhoods. The punctured cones retract onto the link; compatible radial basepoints give a stable homotopy system. Contractibility of each cone and constant-sheaf/singular comparison give the shifted local cohomology. The distinction between the local-cohomology sheaf, its stalk, and the support group on one neighborhood is maintained. The groups vanish away from the vertex, so the asserted whole-sheaf vanishings follow.

The index conventions agree: local homotopy degree \(i\) is link homotopy degree \(i-1\); local cohomology degree \(i\) is reduced link cohomology degree \(i-1\); depth at least \(n\) corresponds to \((n-2)\)-connectivity of a nonempty connected link. The relative pair is already one-connected under these hypotheses.

One wording change is advisable: arbitrary basepoint changes produce compatible isomorphisms after choices, not a canonical identification of all groups. The vanishing assertions are independent of the choices, which is all the theorem needs.

### The explicit finite complex

The ten triangles contain every edge of the complete graph on six vertices. The five chosen tree edges give a legitimate integral cycle-coordinate basis. Each of the ten boundary expressions was checked against its oriented triangle. The first five relations remove the five stated coordinates; the remaining relations leave one generator with relation \(2d=0\). The exhibited map to \(\mathbb Z/2\) proves that the remaining class is nonzero.

The rank argument proving that the two-cycle group vanishes is valid over the integers: a finite-cokernel map between free groups of equal rank is injective after tensoring with \(\mathbb Q\), and its integral kernel embeds into that rational kernel. The proof therefore establishes the needed homology directly, without relying on a surface classification or an unproved identification with \(\mathbb{RP}^2\).

Suspension makes the link simply connected and shifts its sole reduced homology group into degree two. Hurewicz and universal coefficients then give exactly \(\pi_2=\mathbb Z/2\), \(H^2=0\), and \(H^3=\mathbb Z/2\). The cone has dimension four and the claimed local invariants. The code is supplementary: the explicit integral elimination supplies the proof independently of the reported Smith-normal-form calculation.

### The finite-cone equivalence

The forward implication uses connectivity to kill homology through degree \(n-2\). The resulting \(H^{n-1}\) is an integral Hom group and is torsion-free.

For the converse, the proof uses both the Hom and Ext terms for each lower homology degree. In the last potentially nonzero degree, finite generation turns the group into finite torsion, and its Ext group injects into the torsion-free next cohomology group. The conclusion that this last homology group vanishes is correct. Hurewicz is then applied inductively from the separately assumed simple connectedness.

The proof handles \(n=3\) explicitly. It has no hidden upper bound on \(n\) relative to the dimension of the link. The independent record separately checked large \(n\) and showed where finite generation is needed; these checks support the universal statement without requiring another ancillary theorem in the paper. The reformulation using the next local-cohomology stalk is exact.

### Eyral and comparison sources

Eyral's conventions, Proposition 1.9, Definition 2.1, Proposition 2.2, Theorem 2.4, and Theorem 3.11 were reopened to check the statement. The paper retains combinatorial local finiteness, closedness of the subcomplex, and the countable-base hypothesis. It correctly separates Eyral's valid local-homotopy hypothesis from the insufficient cohomological hypothesis refuted by Theorem A.

Eyral assumes Hausdorffness globally. The first sentence of the theorem retains it, but the analytic application should state it explicitly as well, so that this sentence is safe to quote on its own.

Petersen's Theorem 1.2 was reopened at its precise hypothesis of cohomological local connectedness. Locally contractible polyhedral neighborhoods satisfy that hypothesis. The full published-proof opening is recorded by the parent; this review does not claim an additional full rereading of that proof or of Eyral's lengthy first proof.

### Cofiniteness and parafactoriality

The complete Hartshorne Section 3 source audit and the polynomial proof review are separately recorded in VOL_III_D_SCHEMES_PAPER05_COFINITENESS_PARAFACTORIALITY_AUDIT.md. The four annihilation identities, toric injection, Laurent-monomial independence, and Noetherian socle argument all pass, including \(n=0\) and characteristic two. The current paragraph accurately distinguishes the polynomial example from Hartshorne's original power-series example and gives historical credit.

SGA 2 XIII 1.1 imposes no completion hypothesis, so the polynomial regular base is an actual instance of the conjecture. The corrected DOI BF01404554 is supported directly by the publisher and the original article metadata. The bibliography's pending verification field should now be replaced by the completed opening information supplied to the parent.

The parafactoriality definition correctly uses all module homomorphisms. It is equivalent to depth at least two and trivial Picard group of the punctured spectrum. The DVR example now distinguishes the nonextendable automorphism \(t\) from the nonextendable module homomorphism \(t^{-1}\), so it proves failure of fullness in the stated category.

The factorial dimension boundary and the two complete-intersection assertions have their exact established SGA 2 scopes. In particular, the localization condition is \(\dim B_{\mathfrak p}\le3\), and no normality, excellence, characteristic, or residue-field condition is silently added. The known parafactoriality theorem is cited rather than re-proved.

## Newcomer reading: concrete requests

The proof overview, credit table, and separation of the three kinds of question make the paper readable for a mathematical reader entering this topic. The introduction explains the degree shift before the calculation, and the toric argument is complete enough to follow without a completion comparison. No reorganization is needed.

| Priority | Location | Requested adjustment |
|---|---|---|
| Standalone hypothesis | Analytic application in the Eyral theorem | Write “second-countable Hausdorff finite-dimensional complex analytic space.” Hausdorffness is explicit in the source conventions and should not depend on a reader importing the first sentence's assumptions. |
| Precision | Introduction, following the inverse-limit definition | Replace “no … basepoint-choice ambiguity” by wording that says the vanishing assertions are independent of the compatible choices. No canonical arbitrary-basepoint identification is needed. |
| Terminology | First paragraph of Section 1 | Replace “whether the first annihilator … is finite” by “whether the \(I\)-annihilator … is finitely generated.” This prevents confusion with a finite underlying set and names the actual module being tested. |
| Optional definition | First use of connectedness of pairs | A short reminder may say that a \(q\)-connected pair meets every path component and has trivial relative homotopy through degree \(q\). This helps readers track the one-degree difference between relative and link connectivity. |
| Optional definition | Cofiniteness proposition or its proof | Name the maximal-ideal annihilator as the socle when it first appears. The proof already gives the necessary algebraic description. |

## Verification boundary

The two main conclusions were independently reconstructed from the statement-only packet before the earlier target proof was opened. The final manuscript was then read separately as a mathematical exposition; the Hartshorne polynomial calculation is a source-exposed proof review, not another independent event. These are same-model checks and do not establish novelty or replace a human referee.

The bibliographical claims in the paper are supported by the parent's primary-source openings together with the fresh Hartshorne/SGA 2 audit. The added cote 66 reminder supplies motivation only: its handwritten heading does not identify either chosen conjecture, and the manuscript now says so.

## Targeted confirmation of the final edits

At 17:56 UTC on 29 November 2026, the revised source SHA-256 is **0426599b221e06b4ae87d6efb0355f4f9b321bdabcd353a3141bcde8ad00ade0**, and the bibliography SHA-256 is **49104ad71524eb19555df18da1e1d8e8534fa200444377b8bb894cb6b76b6200**.

All three requested adjustments are implemented correctly: the analytic application explicitly retains Hausdorffness, the basepoint sentence concerns choice-independent vanishing, and the opening finiteness question names finite generation of the \(I\)-annihilator. Both optional definitions are now present. The pair-connectivity reminder explicitly uses path components and relative homotopy vanishing, avoiding the mistaken suggestion that the degree-one relative object must be a group. The maximal-ideal annihilator is named as the socle.

The Hartshorne bibliography entry now records the completed original-page inspection, and the undated cote 66 entry has an explicit n.d. year for the author–year style. These fields were directly reread.

The mathematical and source-credit review gate passes for this source. No unresolved proof defect remains from either full reading or the targeted checks. This is confirmation of the listed edits, not a third full reading. The parent's fresh build and final PDF page inspections remain separate publication checks.
