# Separate referee report: henselian comparison

Date: 2 December 2026 (UTC). Referee: GPT-6 Astra (OpenAI), ChatGPT Pro mode, root instance. Verdict: accept the mathematical statements at their printed hypotheses; the bibliographic and provenance responses below are incorporated. This report is a whole-proof reading, distinct from the pre-exposure reconstructions and from historical checks.

## What was read and what is being certified

The entire current manuscript, including the two main theorems, all auxiliary proofs, the coefficient examples, the final scope discussion and references, was read. All twenty-five labelled statement environments were checked. Before that target-proof reading, both main theorems were reconstructed from their literal statements and definitions. The initial and final reconstruction stages, an abandoned localization approach, the exact exposure declaration and the Nagata correction are retained in `INDEPENDENT_HENSELIAN.md` and its fixed pre-exposure snapshot. The negative construction was then separately checked in `geometry/REFEREE_HENSELIAN_NAGATA_VARIANT.md`. These records certify separate same-model reasoning, not independence of model family and not kernel verification.

Theorem A proves the claimed comparison for separated finite-type schemes over a Noetherian affine base when the closed subscheme is a base-ideal fibre and the all-sheaves degree-zero condition holds. Theorem B supplies a normal integral qcqs counterexample to the unrestricted assertion, with a principal effective Cartier divisor, trivial fundamental group upstairs and a split procyclic quotient downstairs. It is both nonseparated and non-Noetherian. Neither statement is enlarged to all separated pairs or all Noetherian pairs.

## Whole-proof verdicts

| Label | Decisive check and verdict |
|---|---|
| `theorem-noetherian-henselian-comparison` | PASS. Unique étale-neighbourhood sections factor the structure morphism through the henselized base; the same finite algebra generators still work. Local curve avoidance removes the boundary of every horizontal component. The finite closed covering by the proper horizontal part and the closed fibre gives a homotopy pullback, checked on conservative geometric stalks for truncated objects. HHW Corollary 2.34 then gives the section-space comparison. |
| `corollary-closed-point-criterion` | PASS. A missing closed point is detected by an open subterminal or its supported two-element abelian sheaf. The reverse implication for all sheaves of sets uses the same proper closed covering; it is not inferred merely from constant coefficients. |
| `theorem-torsion-comparison-counterexample` | PASS. The manuscript's corrected Nagata input and its normal local overring construction give the required disconnected closed overlap. Strict henselization preserves a normal domain and the necessary nonzero primes. The finite-cover calculation proves the split procyclic quotient, not just one nontrivial cyclic cover. |
| `proposition-known-henselian-criteria` | PASS. Affine rigidity is credited to Gabber and the cited Stacks statements. Testing finite pushforwards of the constant two-element vector-space sheaf detects every finite clopen map. The SGA printed arrow-direction correction is geometrically forced and is separated from any new theorem. |
| `proposition-proper-henselian-comparison` | PASS. The actual proper henselian result is HHW Corollary 2.34. For unbounded torsion exponents, the constructible filtered-colimit argument for Eilenberg–Mac Lane sheaves is explicitly supplied. |
| `proposition-pippi-proper-pair` | PASS. Pippi's factorization is used at Corollary 1 and the proof of Lemma 7, with Lemma 8 for global functions. Proper comparison after henselization is then HHW Corollary 2.34, not an unnamed affine-to-proper inference. |
| `corollary-proper-or-affine-closed-fibre` | PASS. The proper open-and-closed neighbourhood has to be the whole scheme by the section hypothesis. For an affine closed fibre, AHHR Theorem 1.2 produces an affine étale neighbourhood; its section is closed because an affine source has closed absolute diagonal. No separatedness of the original target is silently inserted. |
| `lemma-local-curve-avoidance` | PASS. A parameter ideal in B/(h), the height theorem and the principal ideal theorem give a one-dimensional domain quotient avoiding h. No catenarity or excellence assumption is used. |
| `proposition-horizontal-properness` | PASS. A closed boundary point exists over the closed base fibre; the local curve's closed fibre has an isolated clopen point. Proper henselian connectedness forces that fibre to consist of this point, leaving a nonempty closed subset of the original scheme disjoint from its closed fibre, a contradiction. |
| `corollary-flat-local-properness` | PASS. Flatness controls the generic points relative to the positive-dimensional local base; the resulting horizontal components are exactly those covered by the properness argument. Its Artinian boundary example is retained. |
| `lemma-nagata-fractions` | PASS. Both the original construction and the 1955 correction are required. Close numerator/denominator root pairs must first be removed as valuation units; the corrected denominator-selection argument then propagates the zero interval. The primary source is not cited as if its uncorrected 1952 proof sufficed. |
| `lemma-normal-overring-two-branches` | PASS. The birational graph construction, proper fibres, passage to normalization and selection of local centres preserve the fraction field and retain two different branches. The argument does not assume finite normalization of the original non-Noetherian ring. |
| `proposition-goldman-double` | PASS. Inverting the distinguished nonzero element gives a field. The overlap is connected, whereas its closed fibre has the specified clopen partition. Strictly local charts supply section comparison and trivial finite étale covers. |
| `proposition-jacobson-overlap-double` | PASS. The equality locus of two sheaf sections is open. Its closed complement must meet V(f) when f is in the Jacobson radical of the overlap. This proves the all-sheaves equalizer assertion; constant-sheaf connectedness alone would not suffice. |
| `proposition-henselian-double-finite-covers` | PASS. Covers are finite sets on two strictly local charts with locally constant gluing permutations. Normalizing one overlap value removes one edge, and finite clopen partitions give the resulting inverse system of graph groups. Two disjoint nonempty clopen pieces yield the split procyclic quotient. |
| `corollary-dimension-two-goldman-input` | PASS as a sufficient-input result. It is not an assertion that the manuscript's constructed local ring, or the independent endpoint variant, has dimension exactly two. |
| `proposition-supported-cohomology-obstruction` | PASS. The exact localization sequence and the degree-zero hypothesis identify the obstruction in supported cohomology and prove full faithfulness and H1 injectivity. Higher vanishing is an additional requirement. |
| `proposition-cyclic-torsor-test` | PASS. The SGA cyclic test is used at its all-primes n=1 scope. Injective sheaves have surjective multiplication on sections; their finite-torsion kernels are acyclic, and filtered colimits produce an acyclic torsion embedding. Constructible sheaves embed in finite pushforwards, giving the finite-presentation refinement. |
| `proposition-henselized-affine-cover` | PASS. Every point specializes into the closed subset by the subterminal test. Flatness lifts these generalizations to the affine henselizations, giving an fpqc cover. A dominating valuation proves the v-cover condition. Bhatt–Mathew's actual v-descent statement then applies. |
| `proposition-henselized-cech-obstruction` | PASS. For u²−u=t/x, the difference in the tensor square produces the explicit nonzero idempotent e=(u1−u2)/(2u1−1), reducing to zero modulo t. The odd valuation of the discriminant proves nontriviality. Its lost component proves that rehensenlizing the intersection is neither a v-cover nor an arc-cover. |
| `example-one-sheaf-kummer` | PASS. The punctured line has the usual Kummer class, whereas its strictly local closed point does not. Agreement for one coefficient sheaf is correctly distinguished from the hypothesis for every sheaf of sets. |
| `proposition-nodal-integer-counterexample` | PASS. The completion is regular and connected, hence integral; normality kills constant-integer H1 upstairs. The explicit normalization has two points over the node. The diagonal/difference sequence gives precisely Z downstairs. This is the Česnavičius example reported in AHHR, with the group computed here. |
| `proposition-additive-inverse-image-counterexample` | PASS. The coefficient is the étale inverse image of the additive structure sheaf, not the closed fibre's structure sheaf. Ind-étale strict-stalk comparison identifies the sections on the two opens with their henselized rings. Gongyo–Kato–Uchiba Theorem 3.2 gives a nonzero Čech quotient class, including mixed residue characteristic. |
| `theorem-punctured-henselian-completion` | PASS as the credited Fujiwara–Gabber theorem, in the form proved by Bhatt–Mathew Theorem 6.11. The ideal is finitely generated, the ring need not be Noetherian, and no common torsion exponent is required. |
| `theorem-known-nonabelian-henselian-comparisons` | PASS as credited HHW Corollaries 2.34 and 2.36. The arbitrary-open extension is justified by a quasi-compact cover containing D(I), whose finite intersections remain quasi-compact. Profinite shapes follow by testing constant pi-finite spaces. |

## Fresh primary-source reading and credit

The referee re-read the exact dependency passages, not just abstracts: Nagata's 1952 construction and his entire 1955 correction; Hall–Rydh Propositions 5.2–5.4, Definition 5.5, Lemma 5.6, Remark 5.7 and Theorem 6.4; HHW's strict-local argument, the geometric-stalk comparison, proper nonabelian base change and the proofs of Corollaries 2.34 and 2.36; Bhatt–Mathew Lemma 5.1, Proposition 5.2, Theorem 5.4 and Theorem 6.11; Devadas's affine and global h-étale equivalence (including Proposition 5.3.3), its strict-stalk interpretation, and the earlier GAGA comparison passage; Gongyo–Kato–Uchiba Definition 1.3 and the full proof of Theorem 3.2; AHHR Theorem 1.2, its complete three-step proof and Example 3.1. Machine-readable sources were used where available, with the published HHW PDF checked to settle numbering. Exact file identities and locators accompany this report in the source-reading record. The standalone source states and proves the new deductions itself.

Fresh searches on 2 December 2026 used the phrases “henselian pairs Noetherian cohomology conjecture”, “henselian pair separated SGA cohomology”, “SGA 4 6.13 henselian comparison”, and the title of the recent Gongyo–Kato–Uchiba paper. They recovered the predecessor deposit and the primary sources above. Search silence is not a novelty proof. The Gongyo–Kato–Uchiba result concerns coherent structure-sheaf cohomology on henselian schemes, not a counterexample to torsion étale rigidity on an affine ordinary scheme. The manuscript maintains this distinction.

The principal references are:

Alper, J., Hall, J., Halpern-Leistner, D., & Rydh, D. (2024). Artin algebraization for pairs with applications to the local structure of stacks and Ferrand pushouts. *Forum of Mathematics, Sigma, 12*, e20. Theorem 1.2 and Example 3.1.

Bhatt, B., & Mathew, A. (2021). The arc-topology. *Duke Mathematical Journal, 170*(9), 1899–1988. https://arxiv.org/abs/1807.04725v4. Lemma 5.1, Proposition 5.2, Theorems 5.4 and 6.11.

Devadas, S. (2025). GAGA for henselian schemes. *Journal of the Institute of Mathematics of Jussieu*. https://arxiv.org/abs/2306.01722. Lemma 2.5, Remark 2.6 and the discussion following Theorem 2.7 in the supplied source version.

Devadas, S. (2026). Henselian schemes in positive characteristic. *Journal of Algebra*. https://arxiv.org/abs/2212.08644. Proposition 5.3.3 and its affine predecessor; the strict-stalk comparison.

Gongyo, Y., Kato, F., & Uchiba, T. (2026). *Non-vanishing of the structure-sheaf cohomology of affine henselian schemes and henselian affinoids* (arXiv:2609.30851v2). https://arxiv.org/abs/2609.30851v2. Definition 1.3 and Theorem 3.2.

Haine, P. J., Holzschuh, T., & Wolf, S. (2024). Nonabelian basechange theorems and étale homotopy theory. *Journal of Topology, 17*(4), e70009. https://doi.org/10.1112/topo.70009. Corollaries 2.34 and 2.36, published p.24; their proper-base-change prerequisites.

Hall, J., & Rydh, D. (2023). Mayer–Vietoris squares in algebraic geometry. *Journal of the London Mathematical Society, 107*(5), 1583–1612. https://doi.org/10.1112/jlms.12575. Section 5 and Theorem 6.4.

Nagata, M. (1952). On Krull's conjecture concerning valuation rings. *Nagoya Mathematical Journal, 4*, 29–33. https://doi.org/10.1017/S0027763000022959.

Nagata, M. (1955). Corrections to my paper “On Krull's conjecture concerning valuation rings”. *Nagoya Mathematical Journal, 9*, 209–212. https://doi.org/10.1017/S0027763000023436.

Pippi, M. (2017). *Proper base change over henselian pairs* (arXiv:1710.01908v1). https://arxiv.org/abs/1710.01908v1. Lemmas 7–8, Corollary 1, Theorem 3 and Remark 3.

## Referee requests and responses

1. **State the predecessor question before the new conclusion in the abstract.** Implemented: the opening now identifies Grothendieck's henselian comparison question and its all-sheaves quantifier. The body already records the editorial qualification concerning the insertion of SGA 4 XII 6.13.
2. **Separate dated production, independent reconstruction and visible-proof review.** Implemented in the abstract and closing note. Historical contributions and the Claude Opus 5.5 (Anthropic), effort max, reading remain dated as recorded. The current separate instances are all GPT-6 Astra (OpenAI), ChatGPT Pro mode. No human check or formal certificate is claimed.
3. **Keep the negative construction's exact scope.** Confirmed. The independent variant proves neither a two-dimensional ring nor height-one endpoint centres. Those unnecessary assertions are absent. The manuscript's dimension-two proposition remains conditional.
4. **Pin published proper-base-change numbering and the Pippi factorization.** Confirmed after source re-reading. The prior stage's correction is retained and is not counted as a newly discovered error here.
5. **Keep computation and proof evidence separate.** Confirmed. Finite permutation and endpoint calculations test the displayed finite cases and deliberate controls. They do not certify the valuation construction, compactification, normalization or arbitrary sheaf comparisons.

## Further approaches to the remaining question

The all-separated and all-Noetherian pair questions remain open in this manuscript. I examined replacing the base-fibre assumption by local affine henselizations and by absolute Noetherian approximation. The affine henselization cover is valid, but its intersections need not be henselian; the explicit idempotent example already shows that replacing them by their henselizations loses a component and is not a covering operation. Noetherian approximation alone does not descend the all-sheaves degree-zero property to a finite stage or make the closed ideal globally generated by base elements. Thus neither approach closes or strictly reduces that gate.

I also checked the tempting Noetherian version of the two-chart normal-domain double. If its principal overlap had the required Jacobson-radical condition, the proved horizontal-properness theorem would force that open horizontal component to be proper over the local base. In the connected normal-domain situation this defeats the intended proper dense overlap. This rules out that particular transplantation, not every Noetherian counterexample. No general positive theorem is inferred.

The positive proof, the reconstructed negative input and the finite-cover classification pass. The final PDF must be built and every page visually inspected after these textual responses; the build and image-review JSON identify the precise final source and PDF hashes.
