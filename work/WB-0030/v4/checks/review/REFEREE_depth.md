# Separate referee report: local homotopical depth

**Referee:** GPT-6 Astra (OpenAI), ChatGPT Pro mode, root mathematical reviewer.  
**Date:** 2 December 2026.  
**Exposure:** the reviewer did not write the antecedent paper. The two main assertions were reconstructed from their statements before its proofs were opened; the fixed reconstruction and exposure boundary are in `INDEPENDENT_DEPTH.md`. This report is the subsequent whole-manuscript referee reading. The referee's own textual responses do not become additional independent checks.

## Recommendation and scope

Accept the mathematical arguments after the credit, first-sentence and method responses below. The paper gives a finite-link description of the integral obstruction, its value on the specified Brieskorn family, and an explicit realization of Grothendieck's separate module example. It must not present the refutation or correction of Conjecture A as a first answer: Hamm and Lê already supplied those. The complete Hamm–Lê chapter remains an access limitation, explicitly distinguished from the opened publisher abstract and the annotated SGA 2's exact locators. Neither the current proof nor any claim of priority depends on an unread statement of that chapter.

The useful audience is a reader applying local homotopical depth to a triangulated pair or the specified singularities. The finite generation of the link homology is a real hypothesis, and the statement does not extend to arbitrary shrinking systems of neighborhoods. The nonempty local-complement condition is handled by degree-zero supported cohomology rather than silently assumed. No global countability hypothesis is imposed: the proof obtains countability on each connected component from combinatorial local finiteness.

## Whole-proof findings

| Statement | Decisive points inspected | Verdict |
|---|---|---|
| `lem-vsd-transverse` | Coordinates on the interior of the supporting simplex, cofinal contractible neighborhoods, the empty-link case, barycentric deletion and normalization onto the order complex, natural supported-cohomology shift, and based inverse homotopy system. | PASS. The complement is not assumed compact; its explicitly constructed finite deformation retract is what supplies finite generation. |
| `thm-vsd-pair` | Both implications; the basis-independence argument by factoring between two stable standard neighborhoods; degree-zero and degree-one conditions; the n=3 endpoint; the two consecutive universal-coefficient terms; successive Hurewicz applications; the natural character-dual identification; componentwise use of Eyral. | PASS. For n≥4 the first possible homotopy group is finite. The torsion term in the next cohomological degree is exactly its character dual. For n=3 simple connectivity already gives the needed bound and torsion-freeness. |
| `rem-vsd-epi` | Relative homotopy exact sequence and the pair consisting of Euclidean n-space and the complement of the origin. | PASS. The endpoint is a surjection; the printed monomorphism is contradicted by Z→0. The correction is localized to the displayed endpoint, not attributed to a larger theorem. |
| `thm-vsd-brieskorn` | Isolated critical point, weighted radial identification, link connectivity, the integral monodromy lattice, Wang/Alexander/Poincaré indexing, h³=−1, the root-of-unity multiplicity count, determinant, elementary divisors and Hurewicz endpoint. | PASS. The exponent-two argument is integral and precedes the order calculation; a determinant alone would not determine the group. The least parameter N=4 gives (Z/2)², and the exponent is positive for every stated N. |
| `ex-vsd-six` | Ten facets of the six-vertex projective-plane triangulation; suspension and cone vertex counts; van Kampen, Mayer–Vietoris, integral Hurewicz and universal coefficients. | PASS. Six vertices become eight on suspension and nine on coning. The dimension is four, and the first homotopy torsion is detected one degree later by cohomology. |
| `rem-vsd-regularpair` | Presentation in A_f/A by highest-index reduction; the use of g's injectivity modulo f; every annihilator layer; quotient and Ext calculation; finite-stage presentation and transition maps; polynomial and power-series coefficient models. | PASS. No Noetherian hypothesis is used by this explicit construction. C≠0 is necessary for the infinite quotient to witness failure of finite generation. The Hom condition is kept separate from Hartshorne's stronger Ext definition. |

The entire source, including the introductory attribution, proof overview, final scope discussion and references, was read again after the initial reconstructions. The main mathematical proof does not need a repair. The ordinary group-theoretic and homological inputs have the exact ranges used in the argument. The relative homotopy proof handles components and basepoints explicitly rather than replacing low-degree sets by abelian groups.

## Literature and source review repeated for this report

Fresh web searches on 2 December used “rectified homotopical depth”, “local Hurewicz”, “Grothendieck conjectures”, “Brieskorn torsion”, and the named authors, including a recent-results search and a separate search for the full Hamm–Lê chapter. The returned current Hexagon version was compared with the supplied version sequence. Search absence is not evidence of novelty.

* **Eyral (2000):** the primary Numdam PDF was reopened. Definition 2.1, Proposition 2.2 and Theorem 2.4 on p. 828 were checked, and the proof in §4 was read through its finite-intersection induction and compact-image passage. Its second-countability hypothesis is satisfied separately on every connected component in the current paper. Eyral's local-to-global theorem is credited, not claimed as a new consequence independent of his work.
* **Milnor (1968):** the retrieved full text was read at Theorem 5.2 and its proof, Lemma 8.4 and the proof of Theorem 8.5, and Theorem 9.1/Lemma 9.2 through the integral join construction and monodromy on pp. 72–75. This verifies the actual lattice action as well as the eigenvalues. The direct local HTML response did not contain the book, so no hash of that response is represented as a book-source hash.
* **Annotated SGA 2:** the machine-readable source was reopened at XIII §6, including the endpoint sentence, Conjecture A and editorial note 23. The note gives Hamm–Lê Example 3.1.3 and Theorem 3.1.4 and the precise hypersurface family. These exact locators support the historical comparison.
* **Hamm and Lê (1990):** the publisher's chapter abstract and metadata were opened. The abstract itself says Conjecture A is false and corrected. Both DOI and direct-PDF access were attempted; the latter returned HTML. The complete chapter has not been read, and no assertion that the present criterion is absent from it is made.
* **Petersen (2022):** the supplied author TeX was read at Theorem 1.2 and its proof, together with the hypersheaf proposition used there. Local contractibility in the present setting supplies its cohomological local-connectedness condition. The naturality needed for the neighborhood systems is preserved.
* **Singh (2004 author version):** §1 was reread in TeX. The polynomial hypersurface and displayed socle generators are already there. Renaming variables and translating the direct-limit representative into the Čech quotient gives the family used in the predecessor; the present text properly credits it.
* **Hochster and Yao (2013):** the primary author PDF's Example 5.1 was reread, including its monomial realization and independent socle family. Its completed-ring statement is distinguished from Singh's polynomial version.

The earlier Stage 2 geometry review separately documents the opened Hartshorne §3, Balagopalan slides, Boyer–Galicki example, the relevant Hatcher statements, the manuscript leaves and Hua's pinned transcription. Those are current worker readings, not inherited first-session receipts. This report does not relabel them as additional independent full-source readings by the root reviewer.

## Requests and implemented responses

| Place | Request | Response |
|---|---|---|
| Abstract first sentence | Begin with the source question and the earlier correction. | Now names Grothendieck's proposal and Hamm–Lê's refutation/correction before stating the integral obstruction. |
| Section 1 | Prevent an implication of priority for correcting Conjecture A. | Explicitly disclaims that priority and cites the exact annotated SGA 2 locators. |
| Hurewicz endpoint | Keep the printed error narrowly identified. | The remark retains the relative-sequence proof and the Euclidean counterexample. No broader error is inferred. |
| Analytic proof | Establish the group, not just its order. | The existing integral relation h³=−1 and its consequence 2·coker(1−h)=0 were checked; the determinant then determines the number of Z/2 factors. |
| Final method paragraph | Separate today's reconstructive, referee and finite computation work from historical checks; state the source-access boundary. | The dated paragraph now does so, including the inaccessible full Hamm–Lê chapter and the finite scope of computation. |

## Adverse cases and computations

The fixed independent proof checks empty local complements, n=3, a simply connected link with first finite homology, and an ordinary sphere link. The separate executable `stage2_depth_monodromy.py` builds the reduced point-set action from the definition and computes Smith normal forms for N=4 through 8. All stated cases pass. Replacing the quadratic factor's rotation by the identity is the failing sign control. The simplicial computation independently rebuilds the projective-plane, suspension and cone boundary matrices; a contractible replacement tests the absence of torsion. These finite checks do not prove the general formula, the all-pairs criterion, or the ordinary Hurewicz theorem.

No additional stronger theorem is claimed from this review. The existing proof already avoids a global second-countability assumption by reducing to open connected components. Outside combinatorially locally finite pairs, finite generation and stable local homotopy are not available and remain exact limits of the argument.

## References used in this report

Eyral, C. (2000). Profondeur homotopique et conjecture de Grothendieck. *Annales scientifiques de l'École Normale Supérieure, 33*(6), 823–836. https://doi.org/10.1016/S0012-9593(00)01054-5

Grothendieck, A. (2005). *Cohomologie locale des faisceaux cohérents et théorèmes de Lefschetz locaux et globaux (SGA 2)*. Société Mathématique de France. https://arxiv.org/abs/math/0511279

Hamm, H. A., & Lê, D. T. (1990). Rectified homotopical depth and Grothendieck conjectures. In *The Grothendieck Festschrift* (Vol. II, pp. 311–351). Birkhäuser. https://doi.org/10.1007/978-0-8176-4575-5_7

Hochster, M., & Yao, Y. (2013). Local cohomology with support in a parameter ideal. *Journal of Pure and Applied Algebra, 217*, 664–671.

Milnor, J. (1968). *Singular points of complex hypersurfaces*. Princeton University Press.

Petersen, D. (2022). A remark on singular cohomology and sheaf cohomology. *Mathematica Scandinavica, 128*, 229–238. https://arxiv.org/abs/2102.06927

Singh, A. K. (2004). *Associated primes of local cohomology modules* (expanded author version). https://arxiv.org/abs/math/0406356
