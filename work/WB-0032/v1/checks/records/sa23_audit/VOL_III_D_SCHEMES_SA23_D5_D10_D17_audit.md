# SA23 D5–D10 and D17: exact proof, credit, and scope audit

Date: 2026-11-29. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime. These are targeted checks after reading the source proofs, not blind re-proofs. No computation or formal certificate is claimed. Final papers are drafted by the main worker.

## Findings that change the publication

1. D5 is the published Deligne implication in EGA IV 19.5.5, with his credit explicitly printed in the footnote on p. 207. Neither a grading on the coefficient ring nor homogeneity of the elements is assumed. The previous audit-table shorthand suggesting such hypotheses was wrong and has been replaced.
2. The polynomial sequence in D6 is already the exact example in Stacks Tag 00LG. Its application to the wording of EGA IV 19.5.6(ii) must be distinguished from the known example. The separated-successive-quotient repair is already EGA 0_IV 15.1.9. No priority is claimed for either the example or the repair.
3. The positive statements of D9 are the final published EGA IV 16.1.5–16.1.6. The disjoint-union criticism is in Deligne's letter of **15 December 1966**, scan 23/056; the source's description as an October letter is incorrect. The kernel question is its continuation, scan 23/057.
4. D17 is the polynomial-test equivalence already stated in EGA 0_IV 19.5.5, with the hypotheses inherited from 19.5.4. Its proof does not need separatedness, but its finite-dimensional conormal hypothesis must remain.
5. D7 identifies an inconsistency in the first replacement in Err_IV 12, while confirming that either overall sign gives a universal derivation. D8 is standard localization of differentials, with the removal of normality already published in Err_IV 14.

The table `VOL_III_D_SCHEMES_SA23_items.tsv` now contains the revised assessments for all 120 SA23 ledger rows, including all 104 selector rows. Counts remain: III.D 81, II 12, III.B 17, III.C 10. Of the selected 104: III.D 72, II 12, III.B 14, III.C 6. Existing links were preserved as inherited evidence and were not automatically recertified or converted to duplicate merges.

## D5: the filtered implication

**Exact statement.** Let R be a ring and let M=F_0M contain F_1M contain F_2M and so on, with each term an R-submodule. For f_1,...,f_r in R put I=(f_1,...,f_r), G_nM=sum_{i=0}^n I^iF_{n-i}M, and X=gr_F M. If the canonical map

\[
(X/IX)[T_1,\ldots,T_r]\longrightarrow\operatorname{gr}_G M,
\qquad [m]T^\alpha\longmapsto[f^\alpha m],
\]

is an isomorphism for total degree deg([m])+|alpha|, then f is X-quasiregular. There is no separation assumption. The coefficient ring R is not assumed graded; the elements f_i are not assumed homogeneous.

**Proof check.** Injectivity of the displayed map detects each coefficient modulo F_{p+1}M+IF_pM in a relation of total degree p+q. The induction

\[
I^qF_pM\cap F_{p+1}M
\subseteq\sum_{i=1}^q I^{q-i}F_{p+i}M
\]

is valid. Its q=1 case is immediate from the left-hand intersection. At the next step, an element of I^{q+1}F_pM is first written using the induction hypothesis for I^qF_pM; its membership in G_{p+q+1}M forces each resulting coefficient one step deeper, modulo I. A relation proving quasiregularity may first be modified by coefficients in IF_pM to remove I^{q+1}F_pM, and the induction gives injectivity in every F-degree. No infinite passage or completeness is used.

**Credit and source.** This is EGA IV 19.5.5(b⇒c), pp. 206–209. The p. 207 footnote explicitly credits Deligne and says his demonstration is reproduced. The statement, definitions, and complete proof were read in `latex_sources/EGA_FR/source/source_aligned/ega4-19.tex`, especially 19.5.4–19.5.5. The attached letter scan `his_text/23/23_scan059.tex` discusses precisely this implication without separation. The known theorem should be cited, not presented as a new result or reproved wholesale.

## D6: positive components do not replace homogeneity

**The printed claim.** EGA IV 19.5.6(ii), p. 209, permits f_i with no degree-zero homogeneous component in a nonnegatively graded ring and a graded module bounded below. It then asserts the successive-quotient separatedness needed by 0_IV 15.1.9, and hence quasiregular implies regular. This wording was read in full in `source_aligned/ega4-19.tex:1075–1083`.

**Counterexample.** For any field k, set R=M=k[x,y,z], with ordinary total grading, and take

\[
((1-x)y,(1-x)z,x).
\]

Every element has only positive-degree components. The generated ideal is m=(x,y,z). The first element is a nonzerodivisor, but the nonzero class of y in R/((1-x)y) is annihilated by the second element. The class cannot be zero, because cancellation would make 1-x a unit in R. Thus the sequence is not regular, and the final quotient is k, so the convention requiring a nonzero final quotient does not affect the example.

The associated graded map for m is an isomorphism: the three initial forms are y,z,x, which are a permutation of the polynomial generators of gr_m R. This directly proves quasiregularity, with no generator-invariance theorem required. For the Koszul assertion, D(x) and D(1-x) cover Spec R. On D(x) one Koszul element is invertible, so the complex is contractible. On D(1-x), the sequence is obtained from y,z,x by multiplying its first two terms by units, so it is regular and its positive Koszul homology vanishes. Localization of homology and the cover give global vanishing. These are complete targeted checks of the asserted extra properties.

**Existing example.** Stacks Tag 00LG, `algebra.tex:16620–16625`, already gives the regular order x,y(1-x),z(1-x) and the nonregular order y(1-x),z(1-x),x over an arbitrary field. Its whole statement was opened in the attached source and publicly at https://stacks.math.columbia.edu/tag/00LG. Therefore the polynomial construction is known. Its application to the particular EGA wording and the proof of the additional Koszul/quasiregular properties may be explained, with the construction attributed to the Stacks Project. A single `same` relation for the entire compound D6 statement would be inaccurate, since 00LG does not state the EGA application or all the repair clauses.

**Valid repair.** Require every f_i to be homogeneous of positive degree. Then each successive quotient remains graded and bounded below, and I^n raises the lower degree bound by at least n. This proves the required separation without finite generation. More generally, separation of M and M/(f_1,...,f_j)M for j<r suffices. This exact general criterion is EGA 0_IV 15.1.9, pp. 15–16, whose full proof was read in `ega4/ega0-15-fr.tex:275–337`. Stacks 061S is a useful local Noetherian finite-module consequence, not the full general criterion. Stacks 061R separately gives quasiregularity of the truncated quotient sequence.

**Two stronger claims that fail.** Even homogeneous positive generators do not make arbitrary ungraded subquotients separated: k[T]/(T-1) is nonzero and equal to its T-multiple. Relative Noetherian finiteness does not make arbitrary A-subquotients separated either: for A=k[x]_(x), B=A[[T]], the A-submodule A[T] has quotient A[T]/(xT-1)=k(x), on which x is invertible. Restricting to finite B-subquotients, with IB in the Jacobson radical, gives separation by Noetherian Krull intersection. Deligne raises the first distinction on 29 October 1966, scan 23/058, and the latter on 15 December 1966, scan 23/056.

## D7: the differential sign and the erratum's own reversal

For A→B and J=ker(B⊗_A B→B), the convention compatible with the first structural map b↦b⊗1 and the canonical split square-zero algebra is

\[
db=1\otimes b-b\otimes1\pmod{J^2}.
\]

The map b⊗c↦b δ(c), for an A-derivation δ, kills J² and gives the universal property. Its negative gives the opposite universal convention equally well. The canonical isomorphism from principal parts to B⋉J/J², required to be the identity on J/J², is z↦(μz,z-p_1μz). It sends p_2(b) to (b,p_2(b)-p_1(b)), which fixes the sign once that identification is fixed.

The original 0_IV 20.4.6 formula is p_1-p_2. The first substitution in Err_IV 12 says to replace the opposite expression by this original one; its old and new terms are reversed. The next substitution of Err_IV 12 and Err_IV 13 both instead require p_2-p_1. These exact clauses were read in `ega4/ega4-errata-addenda-list3-fr.tex:318–341`, alongside the full construction and proof in `ega4/ega0-20-fr.tex:771–910` and the letter scan 23/065. The outcome is a consistency correction, not a failure of the original universal property.

Stacks 00RW gives the same canonical differential-diagonal formula. Its full statement and both proofs were read at `algebra.tex:34241–34304`. The historical claim about the EGA substitutions is a separate statement with no matching Stacks tag.

## D8: torsion differentials for inclusions of domains

For domains A⊂B and fraction fields K⊂L, localization gives L⊗_B Ω_(B/A)=Ω_(L/K). Consequently Ω_(B/A) is a torsion B-module exactly when Ω_(L/K)=0. Algebraic separability of L/K suffices: differentiate a minimal polynomial of each a in L and use its nonzero derivative. Neither normality of A nor integrality of B/A is required for this conclusion under the field condition.

This proof is valid in arbitrary characteristic and for infinitely generated algebraic separable extensions. It does not assert that vanishing differentials implies algebraic separability for arbitrary field extensions. In particular, no unrestricted converse should be introduced.

The original EGA 0_IV 20.4.13(iv), p. 127, assumes normal A, integral B/A, and separable fraction-field extension. Err_IV 14, p. 348, already removes normality by clearing the denominators of the minimal polynomial. Both were read, as was scan 23/065. The broader localization formula is the immediate fraction-field specialization of Stacks 00RT, whose full proof was read. Stacks 090W equates vanishing differentials and finite separability only for finitely generated field extensions; the arbitrary algebraic separable case also follows using the colimit formula 031G. Tag 031X concerns injectivity on absolute differentials in positive characteristic and is not the needed vanishing theorem.

## D9: the final immersion statement survives the draft criticism

For an immersion Y→X, the conormal graded algebra is quasi-coherent, every finite infinitesimal neighborhood is a scheme immersed in X, and a section of the augmentation gives the stated quasi-coherent O_Y-algebra structures and the canonical actions on graded pieces. If the immersion is locally of finite presentation, every graded piece has finite type. These are precisely the positive conclusions of final EGA IV 16.1.5–16.1.6, pp. 6–7.

The source proof was checked: locally write a closed immersion with ideal I. The neighborhood is cut out by I^(n+1), and the graded pieces are I^q/I^(q+1). A section supplies the O_Y-action; different lifts differ by I, which annihilates each graded quotient. The finite filtration and closure of quasi-coherent modules under extensions prove the assertion about the thickening. Locally finite presentation makes I finite type, and Sym^q(I/I²) surjects onto I^q/I^(q+1), proving finite type. No uncontrolled inverse limit occurs.

The full final statements and proofs were read in `ega4/ega4-16-fr.tex:135–187`. Deligne's example A¹ disjoint union a point mapping to A¹ has two points over the origin and is not an immersion. It therefore cannot refute the final printed hypotheses. The attached criticism is dated 15 December 1966, scan 23/056; the source's October date is corrected here. Stacks 0630–0633, 01R2–01R3, 04EY, 04F0, and 01TV were opened in full. None alone is the entire compound D9 statement; the exact clause comparisons are in the comparison TSV.

## D10: finite presentation and the kernel

Put A=k[x]⋉M, where M is an infinite direct sum of copies of k, x acts as zero, and M²=0. The algebra map A→A[1/x] is presented by one variable and one equation xT-1. Its target is k[x,x^(-1)] and its kernel is precisely M: the polynomial component has no x-power torsion, whereas every element of M is killed by x. An ideal generated by finitely many elements of M is only their k-linear span, because the A-action factors through A→k. Thus the kernel is not finitely generated.

All parts of this elementary proof were checked. It answers the auxiliary question in scan 23/057 without refuting the positive closed-immersion statement. A surjective finitely presented ring map does have finitely generated kernel; this is the zero-variable specialization of Stacks 00R2. Its full statement/proof was read in `algebra.tex:565–581` and on the public page. The finite literature searches recorded separately did not locate an exact earlier publication of this square-zero localization construction. That outcome is not a claim of novelty or priority.

## D17: the known finite conormal test

Let A be a topological ring, B a topological A-algebra with its J-preadic topology, J maximal, C=B/J discrete formally smooth over A, and J/J² finite dimensional over C. Formal smoothness of B is equivalent to the following test: for every finite polynomial algebra E=C[T_1,...,T_r], n=(T_1,...,T_r), q≥1, n^q⊂b⊂n, and augmented A-map B→E/b, there is an A-lift B→E/n^q. No separatedness is assumed.

The proof was checked completely. Formal smoothness gives the test through a nilpotent extension; augmentation ensures continuity. Conversely, split B/J^q→C using formal smoothness of C and lift a basis of J/J². This gives a filtered surjection E/n^q→B/J^q. Applying the test to its kernel gives a section. The induced composite on E/n^q is the identity in graded degrees zero and one and therefore in every degree, forcing the canonical symmetric-algebra map to gr_J B to be an isomorphism. The finite polynomial presentation is then an isomorphism at every truncation. For an arbitrary square-zero lifting problem killed by J^m, choose q=2m, lift the coefficient-field map, and lift the finitely many variables. Products of m variable images lie in the square-zero ideal; products of 2m vanish. This gives the continuous lift. No passage to the separated completion is needed.

The original 0_IV 19.5.4 hypotheses and complete 19.5.5 statement/proof were read in `ega4/ega0-19-fr.tex:1919–1941,2105–2142`. The original remark also equates the associated-graded and completed symmetric-algebra criteria, so the exact equality for D17 is with its (a)⇔(d) clause, not with every conclusion of the longer remark. This is a known result and should be cited. The polynomial test is not the lifting theorem of Stacks 07NJ, and no `same` relation to that tag is justified.

## References and source provenance

Grothendieck, A. (with the collaboration of J. Dieudonné). (1964). Éléments de géométrie algébrique IV: Étude locale des schémas et des morphismes de schémas, première partie. *Publications Mathématiques de l'IHÉS, 20*, 5–259. https://doi.org/10.1007/BF02684747. Numdam metadata opened 2026-11-29; the cited numbered statements and proofs were read in the attached transcription.

Grothendieck, A. (with the collaboration of J. Dieudonné). (1967). Éléments de géométrie algébrique IV: Étude locale des schémas et des morphismes de schémas, quatrième partie. *Publications Mathématiques de l'IHÉS, 32*, 5–361. https://doi.org/10.1007/BF02732123. Numdam metadata opened 2026-11-29; the cited numbered statements, proofs, and errata were read in the attached transcription.

The Stacks Project Authors. (2026). *The Stacks Project*. Attached commit a04446e; exact tags and line ranges in `VOL_III_D_SCHEMES_SA23_Stacks_comparisons.tsv`. Public pages 00LG, 00R2, and 090W also opened on 2026-11-29. The tag, not a potentially changing section number, is the stable locator.

Deligne, P. (1966). Letters to A. Grothendieck, 29 October and 15 December, plus the attached associated sheets. Montpellier archive cote 23; transcription locators 056–059 and 065 as specified above. A date is asserted only where the attached sheet supplies it.

No external article or unchanged transcription is included in this record. The attached source paths identify the user's originals. The only deliverables here are this run's assessments, comparison maps, and check/search records.
